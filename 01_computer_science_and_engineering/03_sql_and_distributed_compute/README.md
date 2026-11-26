# SQL & Distributed Compute Roadmap

This module bridges analytics SQL and large-scale distributed processing across the repository's existing artifacts and modern Lakehouse patterns.

## Existing Artifacts in This Repository

- **SQL over Spark (`sparklyr`)**: [`../../05_business_acumen_and_bi/01_bi_sql_and_tableau_case_study/MMO_BI_SQL.Rmd`](../../05_business_acumen_and_bi/01_bi_sql_and_tableau_case_study/MMO_BI_SQL.Rmd) — loads Excel tables into a local Spark session and executes analytical SQL queries.
- **Distributed Stream Processing (PySpark)**: [`../02_streaming_and_apis/Analyzer.ipynb`](../02_streaming_and_apis/Analyzer.ipynb) — multithreaded queue + Spark processing pipeline.
- **Columnar Vectorized ETL (Polars + Parquet)**: [`../../03_machine_learning/04_production_case_study_cohere_pets/cohere_pets_analysis.ipynb`](../../03_machine_learning/04_production_case_study_cohere_pets/cohere_pets_analysis.ipynb) — raw CSV ingestion transformed into intermediate Parquet tables (`data/02_intermediate/*.parquet`).

## Core Topics to Master

1. **Analytical SQL**: `QUALIFY`, window frames (`ROWS BETWEEN` vs `RANGE BETWEEN`), `LAG`/`LEAD` sessionization, cohort retention matrices, and skew-aware `JOIN`s.
2. **Query Execution & Storage**: Partition pruning, Z-ordering / clustering keys, Parquet row-group statistics, broadcast vs sort-merge joins.
3. **Lakehouse & Streaming**: Delta Lake / Apache Iceberg ACID transactions, schema evolution, CDC `MERGE INTO`, and Structured Streaming micro-batch state management.
