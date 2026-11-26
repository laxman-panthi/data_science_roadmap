"""Hybrid RAG (BM25 + TF-IDF RRF), bounded tool-calling agent, and eval harness."""

from __future__ import annotations

import math
import re
from collections import Counter, defaultdict
from dataclasses import dataclass, field
from typing import Any, Callable, Dict, Iterable, List, Optional, Protocol, Sequence, Tuple

_TOKEN_RE = re.compile(r"[a-z0-9]+")


def tokenize(text: str) -> List[str]:
    """Lowercase alphanumeric tokenizer."""
    return _TOKEN_RE.findall(text.lower())


@dataclass(frozen=True)
class Document:
    """Source document ingested into the knowledge base."""

    doc_id: str
    title: str
    content: str
    metadata: Dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class Chunk:
    """Indexed text chunk with provenance back to its source document."""

    chunk_id: str
    doc_id: str
    title: str
    text: str
    tokens: Tuple[str, ...]


@dataclass(frozen=True)
class RetrievalHit:
    """Ranked retrieval result with RRF and component scores."""

    chunk: Chunk
    rrf_score: float
    bm25_score: float
    tfidf_score: float


def chunk_document(doc: Document, chunk_words: int = 80, overlap_words: int = 20) -> List[Chunk]:
    """Splits a document into overlapping word windows while preserving provenance."""
    if chunk_words <= 0:
        raise ValueError("chunk_words must be positive")
    if overlap_words < 0 or overlap_words >= chunk_words:
        raise ValueError("overlap_words must satisfy 0 <= overlap_words < chunk_words")

    words = doc.content.split()
    if not words:
        return []

    step = chunk_words - overlap_words
    chunks: List[Chunk] = []
    for idx, start in enumerate(range(0, len(words), step)):
        window = words[start : start + chunk_words]
        text = " ".join(window)
        chunks.append(
            Chunk(
                chunk_id=f"{doc.doc_id}#chunk_{idx}",
                doc_id=doc.doc_id,
                title=doc.title,
                text=text,
                tokens=tuple(tokenize(text)),
            )
        )
        if start + chunk_words >= len(words):
            break
    return chunks


class HybridRetriever:
    """Combines BM25 and TF-IDF cosine similarity via Reciprocal Rank Fusion."""

    def __init__(
        self,
        chunks: Sequence[Chunk],
        k1: float = 1.5,
        b: float = 0.75,
        rrf_k: int = 60,
    ) -> None:
        self._chunks = list(chunks)
        self._k1 = k1
        self._b = b
        self._rrf_k = rrf_k
        self._n_docs = len(self._chunks)

        self._doc_freqs: Counter[str] = Counter()
        self._tf_maps: List[Counter[str]] = []
        self._doc_lens: List[int] = []

        for chunk in self._chunks:
            tf = Counter(chunk.tokens)
            self._tf_maps.append(tf)
            self._doc_lens.append(len(chunk.tokens))
            for term in tf:
                self._doc_freqs[term] += 1

        self._avg_dl = (sum(self._doc_lens) / self._n_docs) if self._n_docs else 0.0
        self._idf: Dict[str, float] = {}
        for term, df in self._doc_freqs.items():
            # Smoothed BM25-style IDF
            self._idf[term] = math.log(1.0 + (self._n_docs - df + 0.5) / (df + 0.5))

        self._tfidf_vectors: List[Dict[str, float]] = []
        self._tfidf_norms: List[float] = []
        for tf in self._tf_maps:
            vec: Dict[str, float] = {}
            norm_sq = 0.0
            for term, count in tf.items():
                weight = (1.0 + math.log(count)) * self._idf.get(term, 0.0)
                vec[term] = weight
                norm_sq += weight * weight
            self._tfidf_vectors.append(vec)
            self._tfidf_norms.append(math.sqrt(norm_sq))

    def _score_bm25(self, query_tokens: Sequence[str]) -> List[float]:
        scores = [0.0] * self._n_docs
        if self._n_docs == 0 or self._avg_dl == 0.0:
            return scores

        for idx, tf in enumerate(self._tf_maps):
            dl = self._doc_lens[idx]
            norm_factor = self._k1 * (1.0 - self._b + self._b * (dl / self._avg_dl))
            total = 0.0
            for term in query_tokens:
                freq = tf.get(term, 0)
                if freq == 0:
                    continue
                idf = self._idf.get(term, 0.0)
                total += idf * ((freq * (self._k1 + 1.0)) / (freq + norm_factor))
            scores[idx] = total
        return scores

    def _score_tfidf(self, query_tokens: Sequence[str]) -> List[float]:
        scores = [0.0] * self._n_docs
        if self._n_docs == 0 or not query_tokens:
            return scores

        q_tf = Counter(query_tokens)
        q_vec: Dict[str, float] = {}
        q_norm_sq = 0.0
        for term, count in q_tf.items():
            if term not in self._idf:
                continue
            w = (1.0 + math.log(count)) * self._idf[term]
            q_vec[term] = w
            q_norm_sq += w * w
        q_norm = math.sqrt(q_norm_sq)
        if q_norm == 0.0:
            return scores

        for idx, doc_vec in enumerate(self._tfidf_vectors):
            d_norm = self._tfidf_norms[idx]
            if d_norm == 0.0:
                continue
            dot = sum(q_w * doc_vec.get(term, 0.0) for term, q_w in q_vec.items())
            scores[idx] = dot / (q_norm * d_norm)
        return scores

    def search(self, query: str, top_k: int = 5) -> List[RetrievalHit]:
        """Retrieves top-k chunks ranked by Reciprocal Rank Fusion."""
        if top_k <= 0 or not self._chunks:
            return []

        q_tokens = tokenize(query)
        if not q_tokens:
            return []

        bm25_scores = self._score_bm25(q_tokens)
        tfidf_scores = self._score_tfidf(q_tokens)

        bm25_order = sorted(range(self._n_docs), key=lambda i: bm25_scores[i], reverse=True)
        tfidf_order = sorted(range(self._n_docs), key=lambda i: tfidf_scores[i], reverse=True)

        rrf_totals: Dict[int, float] = defaultdict(float)
        for rank, idx in enumerate(bm25_order, start=1):
            if bm25_scores[idx] > 0.0:
                rrf_totals[idx] += 1.0 / (self._rrf_k + rank)
        for rank, idx in enumerate(tfidf_order, start=1):
            if tfidf_scores[idx] > 0.0:
                rrf_totals[idx] += 1.0 / (self._rrf_k + rank)

        ranked_indices = sorted(rrf_totals.keys(), key=lambda i: rrf_totals[i], reverse=True)[:top_k]
        return [
            RetrievalHit(
                chunk=self._chunks[idx],
                rrf_score=round(rrf_totals[idx], 6),
                bm25_score=round(bm25_scores[idx], 6),
                tfidf_score=round(tfidf_scores[idx], 6),
            )
            for idx in ranked_indices
        ]


class LLMProvider(Protocol):
    """Vendor-agnostic interface for text generation or tool selection."""

    def generate(self, prompt: str, context_hits: Sequence[RetrievalHit]) -> str:
        ...


class DeterministicGroundedLLM:
    """Offline extractive responder that cites retrieved chunk IDs strictly."""

    def generate(self, prompt: str, context_hits: Sequence[RetrievalHit]) -> str:
        if not context_hits:
            return "Insufficient grounded context to answer the query."
        top_hit = context_hits[0]
        q_terms = set(tokenize(prompt))
        sentences = [s.strip() for s in re.split(r"(?<=[.!?])\s+", top_hit.chunk.text) if s.strip()]
        best_sentence = max(
            sentences,
            key=lambda s: len(q_terms.intersection(tokenize(s))),
            default=top_hit.chunk.text,
        )
        return f"{best_sentence} [{top_hit.chunk.chunk_id}]"


@dataclass(frozen=True)
class ToolSpec:
    """Registered tool with strict required-parameter enforcement."""

    name: str
    description: str
    required_args: Tuple[str, ...]
    handler: Callable[[Dict[str, Any]], str]


@dataclass(frozen=True)
class AgentStep:
    """Audit record for a single agent action or final response."""

    step_index: int
    action: str
    tool_name: Optional[str]
    tool_args: Optional[Dict[str, Any]]
    observation: str


@dataclass(frozen=True)
class AgentResponse:
    """Final agent output with execution trace and cited chunk IDs."""

    answer: str
    citations: Tuple[str, ...]
    steps: Tuple[AgentStep, ...]


class ToolAgent:
    """Bounded ReAct-style agent with tool allowlisting and step budgets."""

    def __init__(
        self,
        retriever: HybridRetriever,
        llm: Optional[LLMProvider] = None,
        tools: Optional[Sequence[ToolSpec]] = None,
        max_steps: int = 4,
    ) -> None:
        if max_steps <= 0:
            raise ValueError("max_steps must be positive")
        self._retriever = retriever
        self._llm = llm or DeterministicGroundedLLM()
        self._tools: Dict[str, ToolSpec] = {t.name: t for t in (tools or [])}
        self._max_steps = max_steps

    def call_tool(self, name: str, args: Dict[str, Any]) -> str:
        """Executes an allowlisted tool after validating required arguments."""
        if name not in self._tools:
            raise KeyError(f"Tool '{name}' is not registered")
        spec = self._tools[name]
        missing = [req for req in spec.required_args if req not in args]
        if missing:
            raise ValueError(f"Tool '{name}' missing required arguments: {missing}")
        return spec.handler(args)

    def run(
        self,
        query: str,
        planned_tool_calls: Optional[Sequence[Tuple[str, Dict[str, Any]]]] = None,
        top_k: int = 3,
    ) -> AgentResponse:
        """Runs optional bounded tool calls, retrieves grounded context, and synthesizes answer."""
        steps: List[AgentStep] = []
        tool_observations: List[str] = []

        for idx, (tool_name, tool_args) in enumerate(planned_tool_calls or [], start=1):
            if idx >= self._max_steps:
                raise RuntimeError(f"Agent exceeded max_steps budget ({self._max_steps})")
            obs = self.call_tool(tool_name, tool_args)
            tool_observations.append(obs)
            steps.append(
                AgentStep(
                    step_index=idx,
                    action="tool_call",
                    tool_name=tool_name,
                    tool_args=tool_args,
                    observation=obs,
                )
            )

        augmented_query = query if not tool_observations else f"{query} {' '.join(tool_observations)}"
        hits = self._retriever.search(augmented_query, top_k=top_k)
        answer = self._llm.generate(query, hits)
        citations = tuple(hit.chunk.chunk_id for hit in hits if hit.chunk.chunk_id in answer)
        steps.append(
            AgentStep(
                step_index=len(steps) + 1,
                action="final_answer",
                tool_name=None,
                tool_args=None,
                observation=answer,
            )
        )
        return AgentResponse(answer=answer, citations=citations, steps=tuple(steps))


@dataclass(frozen=True)
class EvalCase:
    """Labeled retrieval + groundedness evaluation test case."""

    query: str
    expected_doc_ids: Tuple[str, ...]


@dataclass(frozen=True)
class EvalMetrics:
    """Aggregate offline RAG benchmark metrics."""

    total_cases: int
    recall_at_k: float
    mrr: float
    citation_rate: float


def evaluate_rag(
    agent: ToolAgent,
    retriever: HybridRetriever,
    cases: Iterable[EvalCase],
    k: int = 3,
) -> EvalMetrics:
    """Evaluates Recall@k, MRR, and grounded citation rate over labeled cases."""
    case_list = list(cases)
    if not case_list:
        raise ValueError("cases cannot be empty")

    recall_hits = 0
    rr_sum = 0.0
    cited_count = 0

    for case in case_list:
        hits = retriever.search(case.query, top_k=k)
        expected = set(case.expected_doc_ids)
        retrieved_doc_ids = [h.chunk.doc_id for h in hits]

        if any(doc_id in expected for doc_id in retrieved_doc_ids):
            recall_hits += 1

        for rank, doc_id in enumerate(retrieved_doc_ids, start=1):
            if doc_id in expected:
                rr_sum += 1.0 / rank
                break

        resp = agent.run(case.query, top_k=k)
        if resp.citations:
            cited_count += 1

    n = len(case_list)
    return EvalMetrics(
        total_cases=n,
        recall_at_k=round(recall_hits / n, 4),
        mrr=round(rr_sum / n, 4),
        citation_rate=round(cited_count / n, 4),
    )


if __name__ == "__main__":
    docs = [
        Document(
            doc_id="cohere_case",
            title="Cohere Pets Auto-Approval ML",
            content=(
                "Manual prior authorization review costs 20 dollars per claim and takes 15 minutes. "
                "The ML classifier automates 80 percent of low-risk approvals with 87 percent accuracy, "
                "generating 1.2 million dollars in annual savings."
            ),
        ),
        Document(
            doc_id="time_series_garch",
            title="Volatility Forecasting with GARCH",
            content=(
                "ARIMA models capture conditional mean dynamics while GARCH models capture time-varying "
                "conditional volatility clustering in financial returns."
            ),
        ),
    ]
    all_chunks = [c for d in docs for c in chunk_document(d, chunk_words=40, overlap_words=10)]
    retriever = HybridRetriever(all_chunks)
    agent = ToolAgent(retriever=retriever)
    eval_results = evaluate_rag(
        agent,
        retriever,
        [
            EvalCase("What is the annual savings of prior authorization ML?", ("cohere_case",)),
            EvalCase("Which model captures conditional volatility clustering?", ("time_series_garch",)),
        ],
        k=2,
    )
    print(f"RAG Eval -> Recall@2={eval_results.recall_at_k}, MRR={eval_results.mrr}, CitationRate={eval_results.citation_rate}")
