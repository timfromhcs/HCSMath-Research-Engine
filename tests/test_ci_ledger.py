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


class Hardening(unittest.TestCase):
    """F-H691: escaping, truncation, dedupe, statuses, timestamps, fetch marker."""

    def test_pipe_in_name_is_escaped(self) -> None:
        runs = [dict(RUNS[0], name="CI | injected")]
        rows = ci_ledger.render_rows(runs, {})
        self.assertIn("CI \\| injected", rows[0])

    def test_newline_in_name_is_flattened(self) -> None:
        runs = [dict(RUNS[0], name="CI\n| x | y |")]
        rows = ci_ledger.render_rows(runs, {})
        self.assertNotIn("\n", rows[0])

    def test_long_note_gets_truncation_marker(self) -> None:
        jobs = {"1": [{"name": "x" * 200, "conclusion": "failure"}]}
        rows = ci_ledger.render_rows([RUNS[0]], jobs)
        self.assertTrue(rows[0].rstrip().endswith("... |"))

    def test_duplicate_run_id_rendered_once(self) -> None:
        rows = ci_ledger.render_rows([RUNS[0], RUNS[0]], {})
        self.assertEqual(1, len(rows))

    def test_action_required_counts_as_failed(self) -> None:
        jobs = {"1": [{"name": "Deploy", "conclusion": "action_required"}]}
        rows = ci_ledger.render_rows([RUNS[0]], jobs)
        self.assertIn("Deploy=action_required", rows[0])

    def test_jobs_fetch_failure_is_visible(self) -> None:
        jobs = {"1": [{"name": "<jobs-fetch-failed>", "conclusion": "unknown"}]}
        rows = ci_ledger.render_rows([RUNS[0]], jobs)
        self.assertIn("jobs-fetch-failed", rows[0])

    def test_offset_and_fractional_timestamps(self) -> None:
        secs = ci_ledger._duration_seconds(
            "2026-12-18T10:00:00.250+00:00", "2026-12-18T10:01:00Z")
        self.assertEqual(59, secs)

    def test_run_without_id_is_skipped(self) -> None:
        self.assertEqual([], ci_ledger.render_rows([{"name": "CI"}], {}))

    def test_limit_validation(self) -> None:
        with self.assertRaises(ValueError):
            ci_ledger.fetch("x/y", 0)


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
