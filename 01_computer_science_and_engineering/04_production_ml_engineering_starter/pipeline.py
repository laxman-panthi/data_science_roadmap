"""Schema-validated, idempotent feature ingestion pipeline."""

from __future__ import annotations

import hashlib
import json
import logging
import os
import tempfile
import time
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, Iterable, List, Optional, Tuple


class JsonLogFormatter(logging.Formatter):
    """Formats log records as single-line JSON for log aggregators."""

    def format(self, record: logging.LogRecord) -> str:
        payload: Dict[str, Any] = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }
        metrics = getattr(record, "metrics", None)
        if isinstance(metrics, dict):
            payload["metrics"] = metrics
        return json.dumps(payload, sort_keys=True)


def build_logger(name: str = "ml_feature_pipeline") -> logging.Logger:
    """Returns a logger configured with structured JSON formatting."""
    logger = logging.getLogger(name)
    if not logger.handlers:
        handler = logging.StreamHandler()
        handler.setFormatter(JsonLogFormatter())
        logger.addHandler(handler)
        logger.setLevel(logging.INFO)
        logger.propagate = False
    return logger


@dataclass(frozen=True)
class FeatureRecord:
    """Validated feature vector ready for model training or batch scoring."""

    entity_id: str
    event_timestamp: str
    claim_amount: float
    prior_approvals_90d: int
    service_category: str
    idempotency_key: str

    def to_dict(self) -> Dict[str, Any]:
        return asdict(self)


@dataclass(frozen=True)
class DeadLetterRecord:
    """Quarantined raw record with explicit validation failure context."""

    raw_payload: Dict[str, Any]
    reason: str
    quarantined_at: str


@dataclass(frozen=True)
class PipelineReport:
    """Operational summary emitted after a pipeline batch execution."""

    total_read: int
    written_count: int
    deduplicated_count: int
    quarantined_count: int
    duration_ms: float


def compute_idempotency_key(entity_id: str, event_timestamp: str, service_category: str) -> str:
    """Computes a deterministic SHA-256 key from canonical business identifiers."""
    canonical = f"{entity_id.strip().lower()}|{event_timestamp.strip()}|{service_category.strip().lower()}"
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def _parse_iso_timestamp(value: Any) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError("event_timestamp must be a non-empty ISO-8601 string")
    normalized = value.strip().replace("Z", "+00:00")
    datetime.fromisoformat(normalized)
    return value.strip()


def validate_record(raw: Dict[str, Any]) -> Tuple[Optional[FeatureRecord], Optional[DeadLetterRecord]]:
    """Validates a raw dictionary against the FeatureRecord contract."""
    if not isinstance(raw, dict):
        return None, DeadLetterRecord(
            raw_payload={"value": repr(raw)},
            reason="record must be a JSON object",
            quarantined_at=datetime.now(timezone.utc).isoformat(),
        )

    try:
        entity_id = raw.get("entity_id")
        if not isinstance(entity_id, str) or not entity_id.strip():
            raise ValueError("entity_id must be a non-empty string")

        event_ts = _parse_iso_timestamp(raw.get("event_timestamp"))

        raw_amount = raw.get("claim_amount")
        if isinstance(raw_amount, bool) or raw_amount is None:
            raise ValueError("claim_amount must be numeric")
        claim_amount = float(raw_amount)
        if claim_amount < 0.0:
            raise ValueError("claim_amount cannot be negative")

        raw_approvals = raw.get("prior_approvals_90d")
        if isinstance(raw_approvals, bool) or not isinstance(raw_approvals, int):
            raise ValueError("prior_approvals_90d must be an integer")
        if raw_approvals < 0:
            raise ValueError("prior_approvals_90d cannot be negative")

        service_category = raw.get("service_category")
        if not isinstance(service_category, str) or not service_category.strip():
            raise ValueError("service_category must be a non-empty string")

        key = compute_idempotency_key(entity_id, event_ts, service_category)
        return (
            FeatureRecord(
                entity_id=entity_id.strip(),
                event_timestamp=event_ts,
                claim_amount=round(claim_amount, 2),
                prior_approvals_90d=raw_approvals,
                service_category=service_category.strip().lower(),
                idempotency_key=key,
            ),
            None,
        )
    except (ValueError, TypeError) as exc:
        return None, DeadLetterRecord(
            raw_payload=raw,
            reason=str(exc),
            quarantined_at=datetime.now(timezone.utc).isoformat(),
        )


def atomic_write_jsonl(records: Iterable[Dict[str, Any]], output_path: Path) -> int:
    """Writes records atomically to a JSONL file using temp-file + os.replace."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    count = 0
    fd, tmp_name = tempfile.mkstemp(prefix=".tmp_", suffix=".jsonl", dir=str(output_path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            for item in records:
                handle.write(json.dumps(item, sort_keys=True) + "\n")
                count += 1
        os.replace(tmp_name, output_path)
    except Exception:
        if os.path.exists(tmp_name):
            os.unlink(tmp_name)
        raise
    return count


def run_batch_ingestion(
    raw_records: Iterable[Dict[str, Any]],
    feature_output_path: Path,
    dlq_output_path: Path,
    logger: Optional[logging.Logger] = None,
) -> PipelineReport:
    """Validates, deduplicates, quarantines invalid rows, and persists features atomically."""
    start = time.perf_counter()
    active_logger = logger or build_logger()

    seen_keys: set[str] = set()
    valid_records: List[Dict[str, Any]] = []
    dlq_records: List[Dict[str, Any]] = []

    total_read = 0
    deduplicated_count = 0

    for raw in raw_records:
        total_read += 1
        valid, invalid = validate_record(raw)
        if invalid is not None:
            dlq_records.append(asdict(invalid))
            continue

        assert valid is not None
        if valid.idempotency_key in seen_keys:
            deduplicated_count += 1
            continue

        seen_keys.add(valid.idempotency_key)
        valid_records.append(valid.to_dict())

    written_count = atomic_write_jsonl(valid_records, feature_output_path)
    atomic_write_jsonl(dlq_records, dlq_output_path)

    duration_ms = round((time.perf_counter() - start) * 1000.0, 3)
    report = PipelineReport(
        total_read=total_read,
        written_count=written_count,
        deduplicated_count=deduplicated_count,
        quarantined_count=len(dlq_records),
        duration_ms=duration_ms,
    )
    active_logger.info("Batch ingestion finished", extra={"metrics": asdict(report)})
    return report
