# Pillar 4: NLP & Modern Generative AI

Traces the full arc of language modeling — from lexicon-based text mining and statistical topic modeling to dense embeddings, deep learning, and modern Retrieval-Augmented Generation (RAG), LLM evaluation, and tool-using agents.

## Modules

1. **[`01_text_mining_and_sentiment/`](01_text_mining_and_sentiment/)**
   - Origin: `R-text-mining-master`
   - Dictionary-based Twitter sentiment scoring (`positive-words.txt`, `negative-words.txt`, `twitter-sentiment-analysis-histogram.ipynb`).
2. **[`02_statistical_nlp_and_topic_modeling/`](02_statistical_nlp_and_topic_modeling/)**
   - Origin: `Natural_Language_Processing-main` (`ANLY 540`)
   - Psycholinguistic regression (`DLP_words.csv`), logistic classification, exploratory factor analysis (`liwc_house_conflict.csv`), correspondence analysis (`mca_data.csv`, `chinese_names.csv`), bigram similarity, clustering (`385pairs.csv`), Latent Semantic Analysis (`vector_space.Rmd`), LDA topic modeling (`topics.Rmd`), and text networks (`networks.Rmd`).
3. **[`03_embeddings_and_deep_learning/`](03_embeddings_and_deep_learning/)**
   - Origin: `Natural_Language_Processing-main` (`ANLY 540`)
   - Word2Vec embeddings (`word2vec_20.Rmd`), deep learning sentiment (`deep_learning.Rmd`, `stock_sentiments.csv`), tree/forest text models (`trees_forests.Rmd`), and the APA research capstone predicting Reddit `r/dataisbeautiful` scores (`anly540_final_project_apa.Rmd`).
4. **[`04_modern_genai_rag_and_agents_starter/`](04_modern_genai_rag_and_agents_starter/)**
   - Complete, runnable Python reference system implementing:
     - **Hybrid Retrieval**: BM25 + TF-IDF cosine fusion via Reciprocal Rank Fusion (RRF) with sliding-window chunking.
     - **Provider-Agnostic LLM Interface**: Typed `LLMClient` protocol with a deterministic local extractive responder (and drop-in adapter seam for Gemini / OpenAI).
     - **Tool-Calling Agent Loop**: Bounded ReAct-style dispatcher with JSON schema tool validation, step budgets, and citation tracking.
     - **Automated Eval Harness**: Recall@k, Mean Reciprocal Rank (MRR), groundedness/citation coverage, and unit tests.

## Modern GenAI Curriculum Checklist

- [ ] Hybrid retrieval (dense + sparse BM25 + RRF + cross-encoder reranking)
- [ ] Structured outputs & schema-constrained tool calling
- [ ] Offline/online LLM evaluation (retrieval Recall@k, faithfulness, answer relevance, latency/cost budgets)
- [ ] Guardrails, prompt injection boundaries, and multi-agent state handoffs
