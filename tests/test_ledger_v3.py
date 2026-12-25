"""Ledger v3 tests (plan V12 section 8, Q-V12-13): optional fields + analytics.

The v3 record grows *optionally* so existing logs stay readable. Enum-valued
fields are validated when present; analytics are measurements, never proof.
"""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from hcsmath.attempts import (
    AttemptRecord,
    append_attempts,
    read_attempts_tolerant,
    statement_hash,
    summarize_campaign,
)

D = statement_hash("theorem t : True")


class OptionalFields(unittest.TestCase):
    def test_legacy_record_still_writes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            self.assertEqual(1, append_attempts(p, [AttemptRecord(D, "omega", "closed", 1)]))
            rows, corrupt, present = read_attempts_tolerant(p)
            self.assertEqual((1, 0, True), (len(rows), corrupt, present))
            self.assertEqual("", rows[0]["loop"])

    def test_v3_record_roundtrips(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            rec = AttemptRecord(
                D, "decide", "closed", 0, source="pipeline", loop="A",
                prize_trace_id="erdos-406", eligibility="ineligible",
                source_snapshot_hash="b" * 64, capacity_peak_gb=2.5,
                duration_ms=1234, evidence_paths="%TEMP%/x.log")
            append_attempts(p, [rec])
            rows, _corrupt, _present = read_attempts_tolerant(p)
            self.assertEqual("A", rows[0]["loop"])
            self.assertEqual(2.5, rows[0]["capacity_peak_gb"])
            self.assertEqual(1234, rows[0]["duration_ms"])

    def test_unknown_loop_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord(D, "omega", "closed", 1, loop="Z")])

    def test_unknown_eligibility_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord(D, "omega", "closed", 1,
                                                  eligibility="maybe")])

    def test_bad_snapshot_hash_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord(D, "omega", "closed", 1,
                                                  source_snapshot_hash="xyz")])

    def test_negative_capacity_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord(D, "omega", "closed", 1,
                                                  capacity_peak_gb=-0.1)])

    def test_duration_sentinel_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            self.assertEqual(1, append_attempts(
                p, [AttemptRecord(D, "omega", "closed", 1, duration_ms=-1)]))


class Analytics(unittest.TestCase):
    def test_distributions_and_extremes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            append_attempts(p, [
                AttemptRecord(D, "omega", "closed", 1, loop="A",
                              capacity_peak_gb=1.5, duration_ms=100),
                AttemptRecord(D, "decide", "error", 2, loop="A",
                              capacity_peak_gb=3.0, duration_ms=300),
                AttemptRecord(D, "simp", "goals", 3, loop="B",
                              eligibility="ineligible", duration_ms=200),
            ])
            s = summarize_campaign(p)
            self.assertEqual({"A": 2, "B": 1}, s["by_loop"])
            self.assertEqual(3.0, s["max_capacity_gb"])
            self.assertEqual(200, s["median_duration_ms"])
            self.assertEqual(1, s["by_eligibility"].get("ineligible"))

    def test_no_v3_data_still_summarises(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            append_attempts(p, [AttemptRecord(D, "omega", "closed", 1)])
            s = summarize_campaign(p)
            self.assertIsNone(s["max_capacity_gb"])
            self.assertIsNone(s["median_duration_ms"])
            self.assertEqual({"1": 1}, s["by_depth"])


if __name__ == "__main__":
    unittest.main()
