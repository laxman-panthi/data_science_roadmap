import unittest

from rag_agent import (
    Document,
    EvalCase,
    HybridRetriever,
    ToolAgent,
    ToolSpec,
    chunk_document,
    evaluate_rag,
)


class TestHybridRAGAndAgent(unittest.TestCase):
    def setUp(self) -> None:
        self.docs = [
            Document(
                doc_id="doc_rag",
                title="Hybrid Retrieval",
                content=(
                    "Reciprocal Rank Fusion merges sparse BM25 lexical rankings with dense or TF-IDF "
                    "semantic similarity scores to improve recall across exact identifiers and paraphrases."
                ),
            ),
            Document(
                doc_id="doc_mlops",
                title="Schema Contracts",
                content=(
                    "Dead-letter queues isolate malformed feature records so batch scoring pipelines stay "
                    "resilient under upstream schema drift."
                ),
            ),
            Document(
                doc_id="doc_roi",
                title="Unit Economics",
                content=(
                    "Operating thresholds must balance true positive labor savings against false positive "
                    "auto-approval error costs."
                ),
            ),
        ]
        chunks = [c for d in self.docs for c in chunk_document(d, chunk_words=20, overlap_words=5)]
        self.retriever = HybridRetriever(chunks)

    def test_chunk_document_preserves_overlap_and_provenance(self) -> None:
        chunks = chunk_document(self.docs[0], chunk_words=10, overlap_words=3)
        self.assertGreaterEqual(len(chunks), 2)
        self.assertEqual(chunks[0].doc_id, "doc_rag")
        tail_words = chunks[0].text.split()[-3:]
        head_words = chunks[1].text.split()[:3]
        self.assertEqual(tail_words, head_words)

    def test_hybrid_retriever_ranks_relevant_document_first(self) -> None:
        hits = self.retriever.search("How does Reciprocal Rank Fusion improve BM25 recall?", top_k=2)
        self.assertEqual(len(hits), 2)
        self.assertEqual(hits[0].chunk.doc_id, "doc_rag")
        self.assertGreater(hits[0].rrf_score, 0.0)

    def test_tool_agent_executes_allowlisted_tool_and_cites_source(self) -> None:
        lookup_tool = ToolSpec(
            name="glossary_expand",
            description="Expands an acronym into search keywords",
            required_args=("acronym",),
            handler=lambda args: "Dead-letter queues schema drift" if args["acronym"] == "DLQ" else "",
        )
        agent = ToolAgent(retriever=self.retriever, tools=[lookup_tool], max_steps=3)
        resp = agent.run(
            query="How do pipelines handle malformed records?",
            planned_tool_calls=[("glossary_expand", {"acronym": "DLQ"})],
            top_k=2,
        )
        self.assertTrue(len(resp.citations) >= 1)
        self.assertTrue(resp.citations[0].startswith("doc_mlops#"))
        self.assertEqual(len(resp.steps), 2)

    def test_tool_agent_enforces_budget_and_unknown_tool_guards(self) -> None:
        echo_tool = ToolSpec(
            name="echo",
            description="Echoes text",
            required_args=("text",),
            handler=lambda args: str(args["text"]),
        )
        agent = ToolAgent(retriever=self.retriever, tools=[echo_tool], max_steps=2)
        with self.assertRaises(KeyError):
            agent.call_tool("unregistered", {})
        with self.assertRaises(ValueError):
            agent.call_tool("echo", {})
        with self.assertRaises(RuntimeError):
            agent.run("test", planned_tool_calls=[("echo", {"text": "a"}), ("echo", {"text": "b"})])

    def test_evaluate_rag_reports_perfect_metrics_on_clear_queries(self) -> None:
        agent = ToolAgent(retriever=self.retriever)
        metrics = evaluate_rag(
            agent,
            self.retriever,
            [
                EvalCase("Reciprocal Rank Fusion BM25", ("doc_rag",)),
                EvalCase("Dead-letter queues schema drift", ("doc_mlops",)),
                EvalCase("Operating thresholds labor savings", ("doc_roi",)),
            ],
            k=2,
        )
        self.assertEqual(metrics.recall_at_k, 1.0)
        self.assertEqual(metrics.mrr, 1.0)
        self.assertEqual(metrics.citation_rate, 1.0)


if __name__ == "__main__":
    unittest.main()
