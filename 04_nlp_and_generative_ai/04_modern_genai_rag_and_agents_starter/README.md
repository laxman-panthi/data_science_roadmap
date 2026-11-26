# Modern Generative AI: Hybrid RAG, Evaluation & Tool-Calling Agent Starter

A zero-dependency, production-patterned reference architecture demonstrating modern GenAI system design:

- **Sliding-Window Document Chunker** (`chunk_text`): Preserves overlapping context windows with deterministic chunk IDs.
- **Hybrid Retriever (`HybridRetriever`)**: Combines sparse lexical **BM25** and **TF-IDF cosine similarity** via **Reciprocal Rank Fusion (RRF)**; swap in dense vector embeddings by implementing the `Scorer` interface.
- **Provider-Agnostic LLM Boundary (`LLMProvider` Protocol)**: Decouples orchestration from model vendors (includes a deterministic extractive responder for offline testing and CI).
- **Bounded ReAct Tool-Calling Agent (`ToolAgent`)**: Enforces explicit JSON-like argument validation, registered tool allowlists, step budgets (`max_steps`), and structured trace logs.
- **Automated Evaluation Harness (`evaluate_retrieval`)**: Computes **Recall@k**, **Mean Reciprocal Rank (MRR)**, and **Citation Groundedness Rate**.

## Run Tests

```bash
python3 04_nlp_and_generative_ai/04_modern_genai_rag_and_agents_starter/rag_agent.py
python3 -m unittest discover -s 04_nlp_and_generative_ai/04_modern_genai_rag_and_agents_starter -p "test_*.py" -v
```
