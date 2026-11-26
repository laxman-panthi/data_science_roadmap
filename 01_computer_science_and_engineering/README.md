# Pillar 1: Computer Science & Data Engineering

A modern Data Scientist must bridge exploratory modeling and reliable software systems: typed code, streaming ingestion, distributed SQL, schema contracts, observability, and automated tests.

## Modules

1. **[`01_python_foundations/`](01_python_foundations/)**
   - Origin: `Python_Learning-master`
   - Covers core Python syntax, functions, interactive notebooks (`01_variables.ipynb`, `BMR.ipynb`, `Ratio Machine.ipynb`), and foundational scripts (`BMRfunction.py`, `Functions.py`, `hello.py`, `power.py`, `sagun.py`).
2. **[`02_streaming_and_apis/`](02_streaming_and_apis/)**
   - Origin: `Python_Learning-master` (`Scraper.ipynb`, `Analyzer.ipynb`)
   - Demonstrates socket-based Twitter stream ingestion, multithreaded queues, and Spark/Word2Vec stream processing.
3. **[`03_sql_and_distributed_compute/`](03_sql_and_distributed_compute/)**
   - Curriculum guide for SQL query optimization, window functions, Spark/Polars partitioning, and Lakehouse (Delta/Iceberg) patterns, cross-linking existing `sparklyr` and Polars artifacts.
4. **[`04_production_ml_engineering_starter/`](04_production_ml_engineering_starter/)**
   - Complete, runnable Python reference implementation of a schema-validated, idempotent feature ingestion pipeline with structured JSON logging, deterministic record hashing, dead-letter quarantine, and unit tests.
5. **[`00_utils/doc_to_source_converter/`](../00_utils/doc_to_source_converter/)** *(shared utility)*
   - Custom Python package (`doc-to-source`) with `pyproject.toml`, PyMuPDF font-aware PDF extractor, Reveal.js/HTML converter, Excel/Word/PowerPoint converters, CLI, and unit tests used to reconstruct plain-text sources across the repository.

## Recommended Mastery Checklist

- [ ] Complexity analysis (time/space) for ETL joins and feature lookups
- [ ] Idempotent batch & streaming ingestion (watermarking, deduplication keys, dead-letter queues)
- [ ] Schema enforcement & contract testing before model training/inference
- [ ] Packaging ML code with clean boundaries, typed interfaces, and CI unit tests
