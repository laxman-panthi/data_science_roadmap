import json
import tempfile
import unittest
from pathlib import Path

from pipeline import (
    compute_idempotency_key,
    run_batch_ingestion,
    validate_record,
)


class TestProductionMLPipeline(unittest.TestCase):
    def test_valid_record_normalizes_fields_and_computes_deterministic_key(self) -> None:
        raw = {
            "entity_id": " PET-101 ",
            "event_timestamp": "2026-10-01T12:30:00Z",
            "claim_amount": 245.556,
            "prior_approvals_90d": 2,
            "service_category": "Diagnostics",
        }
        valid, dlq = validate_record(raw)
        self.assertIsNone(dlq)
        self.assertIsNotNone(valid)
        assert valid is not None
        self.assertEqual(valid.entity_id, "PET-101")
        self.assertEqual(valid.claim_amount, 245.56)
        self.assertEqual(valid.service_category, "diagnostics")
        self.assertEqual(
            valid.idempotency_key,
            compute_idempotency_key("pet-101", "2026-10-01T12:30:00Z", "DIAGNOSTICS"),
        )

    def test_invalid_records_are_quarantined_with_reason(self) -> None:
        bad_rows = [
            {"entity_id": "", "event_timestamp": "2026-10-01T12:30:00Z", "claim_amount": 10, "prior_approvals_90d": 1, "service_category": "lab"},
            {"entity_id": "P-1", "event_timestamp": "not-a-date", "claim_amount": 10, "prior_approvals_90d": 1, "service_category": "lab"},
            {"entity_id": "P-1", "event_timestamp": "2026-10-01T12:30:00Z", "claim_amount": -5, "prior_approvals_90d": 1, "service_category": "lab"},
            {"entity_id": "P-1", "event_timestamp": "2026-10-01T12:30:00Z", "claim_amount": True, "prior_approvals_90d": 1, "service_category": "lab"},
        ]
        for row in bad_rows:
            valid, dlq = validate_record(row)
            self.assertIsNone(valid)
            self.assertIsNotNone(dlq)
            assert dlq is not None
            self.assertTrue(len(dlq.reason) > 0)

    def test_batch_ingestion_deduplicates_and_writes_atomically(self) -> None:
        batch = [
            {
                "entity_id": "PET-001",
                "event_timestamp": "2026-11-01T09:00:00Z",
                "claim_amount": 120.0,
                "prior_approvals_90d": 1,
                "service_category": "Wellness",
            },
            {
                "entity_id": "pet-001",
                "event_timestamp": "2026-11-01T09:00:00Z",
                "claim_amount": 120.0,
                "prior_approvals_90d": 1,
                "service_category": "wellness",
            },
            {
                "entity_id": "PET-002",
                "event_timestamp": "2026-11-01T10:00:00Z",
                "claim_amount": -10.0,
                "prior_approvals_90d": 0,
                "service_category": "surgery",
            },
        ]
        with tempfile.TemporaryDirectory() as tmp:
            tmp_dir = Path(tmp)
            features_path = tmp_dir / "features.jsonl"
            dlq_path = tmp_dir / "dlq.jsonl"
            report = run_batch_ingestion(batch, features_path, dlq_path)

            self.assertEqual(report.total_read, 3)
            self.assertEqual(report.written_count, 1)
            self.assertEqual(report.deduplicated_count, 1)
            self.assertEqual(report.quarantined_count, 1)

            features_lines = [json.loads(line) for line in features_path.read_text().splitlines()]
            dlq_lines = [json.loads(line) for line in dlq_path.read_text().splitlines()]
            self.assertEqual(len(features_lines), 1)
            self.assertEqual(features_lines[0]["entity_id"], "PET-001")
            self.assertEqual(len(dlq_lines), 1)
            self.assertIn("negative", dlq_lines[0]["reason"])


if __name__ == "__main__":
    unittest.main()
