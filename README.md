# Modern Data Scientist Learning Roadmap

A structured, end-to-end portfolio and curriculum consolidating coursework from **MBA (MIS 64037)** and **MS in Analytics (ANLY 530, 540, 545, 565)** alongside **production case studies** and **modern engineering & Generative AI starter architectures**.

The repository is organized around the **five core pillars** of a modern, full-stack Data Scientist:

1. **Computer Science & Data Engineering** — Python foundations, streaming/APIs, SQL/distributed compute, schema-validated production pipelines.
2. **Statistics, Econometrics & Time Series** — Exploratory analysis, missing-data imputation, linear/categorical GLMs, ARIMA/GARCH/VAR forecasting.
3. **Machine Learning & Predictive Modeling** — Supervised classification, clustering/PCA, end-to-end tabular modeling, and calibrated production ML.
4. **NLP & Modern Generative AI** — Lexicon mining, topic models (LSA/LDA), Word2Vec & deep learning, plus a runnable Hybrid RAG, Evaluation & Agentic starter architecture.
5. **Business Acumen, BI & Product Strategy** — SQL/Tableau executive analytics, threshold-to-dollar ROI modeling, and business impact storytelling.

---

## Learning Progression Matrix

| Stage | Pillar | Module | Core Artifacts & Capabilities |
| :--- | :--- | :--- | :--- |
| **0. Utilities** | 00 Shared Utils | [`doc_to_source_converter/`](00_utils/doc_to_source_converter) | Custom Python `doc-to-source` package converting PDFs, HTMLs, Excel, Word, and PowerPoint into `.md`, `.qmd`, `.csv`, and `.txt` |
| **1. Foundations** | 01 CS & Engineering | [`01_python_foundations/`](01_computer_science_and_engineering/01_python_foundations) | Python syntax, functions, BMR/ratio scripts, Jupyter basics |
| **2. Data & SQL** | 01 CS & Engineering | [`02_streaming_and_apis/`](01_computer_science_and_engineering/02_streaming_and_apis) | Socket streaming (`Scraper.ipynb`), threaded Spark/Word2Vec (`Analyzer.ipynb`) |
| **3. Distributed SQL** | 01 CS & Engineering | [`03_sql_and_distributed_compute/`](01_computer_science_and_engineering/03_sql_and_distributed_compute) | Window functions, CTEs, Lakehouse & Spark patterns (cross-linked to `MMO_BI_SQL.Rmd`) |
| **4. Production Eng.** | 01 CS & Engineering | [`04_production_ml_engineering_starter/`](01_computer_science_and_engineering/04_production_ml_engineering_starter) | Typed ETL pipeline, schema validation, idempotent JSONL writer, structured logging, `unittest` suite |
| **5. Exploratory Stats** | 02 Statistics | [`01_tidy_data_and_exploratory_stats/`](02_statistics_and_econometrics/01_tidy_data_and_exploratory_stats) | Baltimore Crime Data tidy summarization, variance, grouped aggregations (`HW1`) |
| **6. Regression & MICE** | 02 Statistics | [`02_linear_regression_and_imputation/`](02_statistics_and_econometrics/02_linear_regression_and_imputation) | College Scorecard graduate debt prediction, MICE imputation, assumption checks, PCA (`HW2`, `HW3`) |
| **7. Categorical & GLMs** | 02 Statistics | [`03_categorical_data_and_glms/`](02_statistics_and_econometrics/03_categorical_data_and_glms) | Contingency tables, odds ratios, mosaic plots, log-linear & logistic GLMs (`ANLY 545`) |
| **8. Time Series** | 02 Statistics | [`04_time_series_and_forecasting/`](02_statistics_and_econometrics/04_time_series_and_forecasting) | Seasonal decomposition, ARIMA/SARIMA, volatility (GARCH), macro VAR forecasting (`ANLY 565`) |
| **9. Supervised ML** | 03 Machine Learning | [`01_supervised_classification/`](03_machine_learning/01_supervised_classification) | Decision Trees (C5.0), KNN, Naive Bayes, `caret` benchmarking (`ANLY 530` Labs 1–2) |
| **10. Unsupervised ML** | 03 Machine Learning | [`02_unsupervised_clustering_and_pca/`](03_machine_learning/02_unsupervised_clustering_and_pca) | K-Means, hierarchical clustering, `NbClust`, PCA dimensionality reduction (`ANLY 530` Lab 3) |
| **11. Tabular Capstone** | 03 Machine Learning | [`03_end_to_end_absenteeism_project/`](03_machine_learning/03_end_to_end_absenteeism_project) | SVM, Random Forest, feature importance, executive report & slides (`ANLY 530` Final Project) |
| **12. Production ML** | 03 Machine Learning | [`04_production_case_study_cohere_pets/`](03_machine_learning/04_production_case_study_cohere_pets) | Polars + Parquet ETL, ROC/PR calibration, \$1.2M auto-approval ROI case study |
| **13. Classical NLP** | 04 NLP & GenAI | [`01_text_mining_and_sentiment/`](04_nlp_and_generative_ai/01_text_mining_and_sentiment) & [`02_statistical_nlp_and_topic_modeling/`](04_nlp_and_generative_ai/02_statistical_nlp_and_topic_modeling) | Lexicon sentiment, correspondence/factor analysis, LSA, LDA topic modeling, text networks (`ANLY 540`) |
| **14. Neural NLP** | 04 NLP & GenAI | [`03_embeddings_and_deep_learning/`](04_nlp_and_generative_ai/03_embeddings_and_deep_learning) | Word2Vec embeddings, deep learning classifiers, Reddit COVID score prediction (`ANLY 540` Capstone) |
| **15. Modern GenAI** | 04 NLP & GenAI | [`04_modern_genai_rag_and_agents_starter/`](04_nlp_and_generative_ai/04_modern_genai_rag_and_agents_starter) | Hybrid BM25+Vector RAG, LLM adapter protocol, ReAct tool-calling agent, Recall@k & faithfulness eval harness |
| **16. BI & SQL** | 05 Business Acumen | [`01_bi_sql_and_tableau_case_study/`](05_business_acumen_and_bi/01_bi_sql_and_tableau_case_study) | `sparklyr` SQL queries, Tableau workbook (`mmo_bi.twbx`), KPI interview deliverable |
| **17. ML ROI & Strategy** | 05 Business Acumen | [`02_ml_roi_and_executive_storytelling/`](05_business_acumen_and_bi/02_ml_roi_and_executive_storytelling) | Threshold-to-dollar ROI calculator (`roi_calculator.py`), executive case study framework |

---

## Repository Layout

```text
data_science_roadmap/
├── 00_utils/                              # Shared utility packages (doc_to_source_converter)
├── 01_computer_science_and_engineering/   # Python, streaming, SQL/Spark, production engineering starter
├── 02_statistics_and_econometrics/        # Tidy stats, MICE/OLS, categorical GLMs, time series/GARCH/VAR
├── 03_machine_learning/                   # Classification, clustering/PCA, absenteeism capstone, Cohere Pets ML
├── 04_nlp_and_generative_ai/              # Sentiment, LSA/LDA, Word2Vec/DL, RAG + Evals + Agents starter
└── 05_business_acumen_and_bi/             # SQL/Tableau BI case study, ML ROI & executive storytelling

```

---

## Quick Verification (Starter Engineering, Utilities & GenAI Modules)

The three roadmap starter modules use pure Python 3.9+ standard library with zero external runtime dependencies, while `00_utils/doc_to_source_converter` runs via `.venv`:

```bash
python3 -m unittest discover -s 01_computer_science_and_engineering/04_production_ml_engineering_starter -p "test_*.py" -v
.venv/bin/python -m unittest discover -s 00_utils/doc_to_source_converter/tests -p "test_*.py" -v
python3 -m unittest discover -s 04_nlp_and_generative_ai/04_modern_genai_rag_and_agents_starter -p "test_*.py" -v
python3 -m unittest discover -s 05_business_acumen_and_bi/02_ml_roi_and_executive_storytelling -p "test_*.py" -v
```
