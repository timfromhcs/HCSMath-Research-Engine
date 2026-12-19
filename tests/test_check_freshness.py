"""Tests for scripts/check_freshness.py (plan V12, gate G22)."""

from __future__ import annotations

import datetime as dt
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_freshness  # noqa: E402

TODAY = dt.date(2026, 12, 18)


def write(tmp: Path, rel: str, text: str) -> None:
    p = tmp / rel
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text, encoding="utf-8")


class FileFreshness(unittest.TestCase):
    def test_fresh_file_passes(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "PRIZE_TRACKER.md", "checked 2026-12-18\n")
            failures, _ = check_freshness.run(root, TODAY, 14, False,
                                             watched=["PRIZE_TRACKER.md"])
            self.assertEqual([], failures)

    def test_stale_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "PRIZE_TRACKER.md", "checked 2026-11-01\n")
            failures, _ = check_freshness.run(root, TODAY, 14, False,
                                             watched=["PRIZE_TRACKER.md"])
            self.assertTrue(any("days old" in f for f in failures), failures)

    def test_file_without_date_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "PRIZE_TRACKER.md", "no dates here\n")
            failures, _ = check_freshness.run(root, TODAY, 14, False,
                                             watched=["PRIZE_TRACKER.md"])
            self.assertTrue(any("no ISO date" in f for f in failures), failures)

    def test_missing_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            failures, _ = check_freshness.run(Path(d), TODAY, 14, False,
                                             watched=["PRIZE_TRACKER.md"])
            self.assertTrue(any("missing" in f for f in failures), failures)


class RowFreshness(unittest.TestCase):
    def test_undated_row_is_warning_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "OPEN_PROBLEMS.md",
                  "checked 2026-12-18\n\n| Problem | Status |\n|---|---|\n| Foo | open |\n")
            failures, warnings = check_freshness.run(root, TODAY, 14, False,
                                                     watched=["OPEN_PROBLEMS.md"])
            self.assertEqual([], failures)
            self.assertTrue(any("table row" in w for w in warnings), warnings)

    def test_strict_rows_promotes_to_failure(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "OPEN_PROBLEMS.md",
                  "checked 2026-12-18\n\n| Problem | Status |\n|---|---|\n| Foo | open |\n")
            failures, _ = check_freshness.run(root, TODAY, 14, True,
                                              watched=["OPEN_PROBLEMS.md"])
            self.assertTrue(any("table row" in f for f in failures), failures)

    def test_dated_row_passes_strict(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "OPEN_PROBLEMS.md",
                  "| Problem | Checked |\n|---|---|\n| Foo | 2026-12-18 |\n")
            failures, _ = check_freshness.run(root, TODAY, 14, True,
                                              watched=["OPEN_PROBLEMS.md"])
            self.assertEqual([], failures)


class FreshnessHardening(unittest.TestCase):
    """F-H682/F-H690 (SHWTY T5/T7): future dates, timestamps, heading dates."""

    def test_future_date_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            write(root, "PRIZE_TRACKER.md", "checked 2027-01-01\n")
            failures, _ = check_freshness.run(root, TODAY, 14, False,
                                             watched=["PRIZE_TRACKER.md"])
            self.assertTrue(any("future" in f for f in failures), failures)

    def test_timestamp_counts_as_date(self) -> None:
        self.assertTrue(check_freshness.has_valid_date("edited 2026-12-17T11:26:56Z"))

    def test_invalid_calendar_date_does_not_count(self) -> None:
        self.assertFalse(check_freshness.has_valid_date("2026-13-40"))

    def test_invalid_date_row_is_undated(self) -> None:
        text = "| A | B |\n|---|---|\n| x | 2026-13-40 |\n"
        self.assertEqual([3], check_freshness.undated_rows(text))

    def test_section_heading_date_exempts_table(self) -> None:
        text = "### 2026-12-18T20:00Z — run\n\n| A | B |\n|---|---|\n| x | y |\n"
        self.assertEqual([], check_freshness.undated_rows(text))

    def test_default_watchlist_includes_web_rechecks(self) -> None:
        self.assertTrue(any("WEB_RECHECK" in pat for pat in check_freshness.WATCHED_GLOBS))


class FreshnessRemainder(unittest.TestCase):
    """F-H690 remainder: fences, pipe-less tables, stale header dates, CLI."""

    def test_table_inside_code_fence_ignored(self) -> None:
        text = "```\n| A | B |\n|---|---|\n| x | y |\n```\n"
        self.assertEqual([], check_freshness.undated_rows(text, TODAY, 14))

    def test_table_without_leading_pipe_detected(self) -> None:
        text = "A | B\n---|---\nx | y\n"
        self.assertEqual([3], check_freshness.undated_rows(text, TODAY, 14))

    def test_stale_header_date_stops_exempting(self) -> None:
        text = "| Problem | Status (2026-01-01) |\n|---|---|\n| Foo | open |\n"
        self.assertEqual([3], check_freshness.undated_rows(text, TODAY, 14))

    def test_fresh_header_date_exempts(self) -> None:
        text = "| Problem | Status (2026-12-18) |\n|---|---|\n| Foo | open |\n"
        self.assertEqual([], check_freshness.undated_rows(text, TODAY, 14))

    def test_dated_data_row_inside_table_passes(self) -> None:
        text = "A | B\n---|---\nx | 2026-12-18\ny | 2026-12-18\n"
        self.assertEqual([], check_freshness.undated_rows(text, TODAY, 14))

    def test_cli_rejects_bad_bounds(self) -> None:
        self.assertEqual(2, check_freshness.main(["--max-age-days", "0"]))
        self.assertEqual(2, check_freshness.main(["--today", "not-a-date"]))


if __name__ == "__main__":
    unittest.main()
