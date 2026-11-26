# Production ML Engineering Starter

A zero-dependency reference implementation of production data engineering patterns for ML pipelines:

- **Explicit Schema Contracts** (`FeatureRecord` validation with typed error reasons)
- **Deterministic Idempotency Keys** (SHA-256 over canonical business keys to prevent duplicate feature writes)
- **Dead-Letter Queue (DLQ) Isolation** (malformed records are quarantined with structured diagnostics rather than crashing batch runs)
- **Structured JSON Logging** (observability-ready metrics: processed, deduplicated, quarantined, duration)
- **Atomic File Writes** (temp-file write + `os.replace` to avoid partial reads by downstream training jobs)

## Run Tests

```bash
python3 -m unittest discover -s 01_computer_science_and_engineering/04_production_ml_engineering_starter -p "test_*.py" -v
```
