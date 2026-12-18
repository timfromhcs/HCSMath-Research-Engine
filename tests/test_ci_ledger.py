"""Tests for scripts/ci_ledger.py (plan V12, gates G19/G20)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import ci_ledger  # noqa: E402


RUNS = [
    {
        "databaseId": 1,
        "name": "CI",
        "status": "completed",
        "conclusion": "success",
        "headSha": "abcdef1234567",
        "createdAt": "2026-12-18T10:00:00Z",
        "updatedAt": "2026-12-18T10:12:30Z",
    },
    {
        "databaseId": 2,
        "name": "CI",
        "status": "completed",
        "conclusion": "failure",
        "headSha": "1234567890abc",
        "createdAt": "2026-12-18T11:00:00Z",
        "updatedAt": "2026-12-18T11:12:21Z",
    },
]

JOBS = {
    "1": [{"name": "Lean build", "conclusion": "success"}],
    "2": [{"name": "Lean build", "conclusion": "failure"},
          {"name": "Python tests", "conclusion": "success"}],
}


class RenderRows(unittest.TestCase):
    def test_row_per_run(self) -> None:
        rows = ci_ledger.render_rows(RUNS, JOBS)
        self.assertEqual(2, len(rows))
        self.assertIn("| 1 | CI | `abcdef1` | completed/success | 12m30s |", rows[0])
        self.assertIn("| 2 | CI | `1234567` | completed/failure | 12m21s |", rows[1])

    def test_failing_jobs_named(self) -> None:
        rows = ci_ledger.render_rows(RUNS, JOBS)
        self.assertIn("Lean build=failure", rows[1])
        self.assertNotIn("Python tests=success", rows[1])

    def test_missing_timestamps_render_dash(self) -> None:
        runs = [dict(RUNS[0], updatedAt="0001-01-01T00:00:00Z")]
        rows = ci_ledger.render_rows(runs, {})
        self.assertIn("| - |", rows[0])

    def test_in_progress_run_has_no_failing_job_note(self) -> None:
        runs = [dict(RUNS[0], status="in_progress", conclusion=None)]
        jobs = {"1": [{"name": "Lean build", "conclusion": None}]}
        rows = ci_ledger.render_rows(runs, jobs)
        self.assertIn("in_progress/-", rows[0])
        self.assertIn("|  |", rows[0])

    def test_empty_runs(self) -> None:
        self.assertEqual([], ci_ledger.render_rows([], {}))


class Duration(unittest.TestCase):
    def test_seconds(self) -> None:
        self.assertEqual(750, ci_ledger._duration_seconds(
            "2026-12-18T10:00:00Z", "2026-12-18T10:12:30Z"))

    def test_none_when_missing(self) -> None:
        self.assertIsNone(ci_ledger._duration_seconds(None, "2026-12-18T10:12:30Z"))
        self.assertIsNone(ci_ledger._duration_seconds(
            "2026-12-18T10:00:00Z", "0001-01-01T00:00:00Z"))


if __name__ == "__main__":
    unittest.main()
