"""SO-RSI detector tests (Q-V19/G38, arXiv:2610.05701 §4.1 anomalies)."""

from __future__ import annotations

import unittest

from hcsmath.so_rsi import detect_anomalies, error_signature


def rec(stmt: str, tactic: str, outcome: str, detail: str = "") -> dict:
    return {
        "statement_hash": stmt,
        "tactic": tactic,
        "outcome": outcome,
        "depth": 0,
        "detail": detail,
    }


class TestSoRsiDetectors(unittest.TestCase):
    def test_recurrence_triggers_without_success(self) -> None:
        records = [rec("s1", "simp", "error", "unknown identifier foo 123")] * 3
        out = detect_anomalies(records, min_repeat=3)
        kinds = [a["kind"] for a in out["anomalies"]]
        self.assertEqual(kinds, ["recurrence"])
        self.assertEqual(out["anomalies"][0]["count"], 3)
        self.assertFalse(out["formally_verified"])

    def test_recurrence_reset_by_closed(self) -> None:
        records = [
            rec("s1", "simp", "error", "boom"),
            rec("s1", "simp", "error", "boom"),
            rec("s1", "simp", "closed", "done"),
            rec("s1", "simp", "error", "boom"),
        ]
        out = detect_anomalies(records, min_repeat=3)
        self.assertEqual(out["totals"]["recurrence"], 0)

    def test_reversal_oscillation_detected(self) -> None:
        tactics = ["simp", "rw", "simp", "rw", "simp"]
        records = [rec("s1", t, "goals", "open") for t in tactics]
        out = detect_anomalies(records, min_reversals=2)
        reversals = [a for a in out["anomalies"] if a["kind"] == "reversal"]
        self.assertEqual(len(reversals), 1)
        self.assertGreaterEqual(reversals[0]["count"], 2)

    def test_expectation_mismatch_heuristic(self) -> None:
        records = [
            rec("s1", "simp", "error", "kernel_exit_0 verified"),
            rec("s2", "simp", "closed", "exception during elaboration"),
            rec("s3", "simp", "closed", "all good"),
        ]
        out = detect_anomalies(records)
        mism = [a for a in out["anomalies"] if a["kind"] == "expectation_mismatch"]
        self.assertEqual(len(mism), 2)
        self.assertTrue(all(a["heuristic"] for a in mism))

    def test_clean_trace_has_no_anomalies(self) -> None:
        records = [
            rec("s1", "simp", "goals", "leftover 1"),
            rec("s1", "simp", "closed", "done"),
            rec("s2", "rw", "closed", "done"),
        ]
        out = detect_anomalies(records)
        self.assertEqual(out["anomalies"], [])
        self.assertEqual(out["records_scanned"], 3)

    def test_empty_input(self) -> None:
        out = detect_anomalies([])
        self.assertEqual(out["records_scanned"], 0)
        self.assertEqual(out["anomalies"], [])

    def test_signature_normalizes_numbers_and_hex(self) -> None:
        a = error_signature("failed at goal 12 in abcdef0123456789", "error")
        b = error_signature("failed at goal 99 in 0011223344556677", "error")
        self.assertEqual(a, b)


class TestSoRsiToolRegistration(unittest.TestCase):
    """Q-V20-4: so_rsi_report registered in the single TOOL_REGISTRY."""

    def test_tool_call_detects_recurrence(self) -> None:
        from hcsmath.api import call_tool

        records = [rec("s1", "simp", "error", "boom 42")] * 3
        out = call_tool("so_rsi_report", {"records": records}, None)
        self.assertEqual(out["totals"]["recurrence"], 1)
        self.assertFalse(out["formally_verified"])
        self.assertEqual(out["summary"]["records"], 3)

    def test_tool_rejects_non_dict_record(self) -> None:
        from hcsmath.api import call_tool

        with self.assertRaises((ValueError, TypeError)):
            call_tool("so_rsi_report", {"records": [1, 2, 3]}, None)

    def test_tool_rejects_unknown_argument(self) -> None:
        from hcsmath.api import call_tool

        with self.assertRaises((ValueError, TypeError)):
            call_tool("so_rsi_report", {"records": [], "path": "/etc/passwd"}, None)


if __name__ == "__main__":
    unittest.main()
