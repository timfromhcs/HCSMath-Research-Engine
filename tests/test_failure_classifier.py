"""Tests for scripts/failure_classifier.py (Q-V17-46)."""
from __future__ import annotations

import unittest

from scripts.failure_classifier import classify_row, parse_ledger


class TestClassifyRow(unittest.TestCase):
    def test_success(self):
        row = "| 51369370652 | CI | `2243330` | completed/success | 15m24s |"
        self.assertEqual(classify_row(row), "success")

    def test_cancelled(self):
        row = "| 50218720132 | CI | `4ba1860` | cancelled | superseded |"
        self.assertEqual(classify_row(row), "cancelled")

    def test_ci_infra_exit143(self):
        row = "| 50200292681 | CI | failure | exit 143 in the Lean job; runner restart"
        self.assertEqual(classify_row(row), "ci_infra")

    def test_ci_infra_connectivity(self):
        row = "| 50377807880 | Auto Release | failure | Connection timed out"
        self.assertEqual(classify_row(row), "ci_infra")

    def test_code_failure_wcag(self):
        row = "| 51382476353 | CI | failure | WCAG 2.2 AA audit failure"
        self.assertEqual(classify_row(row), "code_failure")

    def test_pending_in_progress(self):
        row = "| 51378414364 | CI | in_progress/- | 0m09s |"
        self.assertEqual(classify_row(row), "pending")

    def test_pending_in_progress_space(self):
        row = "| 50358045096 | CI | in progress | docs-only diff"
        self.assertEqual(classify_row(row), "pending")

    def test_skipped(self):
        row = "| 50220373495 | Auto Release | skipped | CI not green"
        self.assertEqual(classify_row(row), "skipped")

    def test_flake(self):
        # Row-level: elan download failure → ci_infra (the "flake" label
        # comes from the section header, not the row content)
        row = ("| 50376182499 | CI | failure | elan-init.sh could not reach "
               "github.com:443 (curl: (7) Failed to connect)")
        self.assertEqual(classify_row(row), "ci_infra")

    def test_flake_explicit(self):
        row = "| 12345678901 | CI | failure | transient 443 network"
        self.assertEqual(classify_row(row), "flake")


class TestParseLedger(unittest.TestCase):
    def test_dedup_by_run_id(self):
        text = (
            "| 51378414364 | CI | in_progress/- | 0m09s |\n"
            "| 51378414364 | CI | completed/success | 3m45s |\n"
        )
        records = parse_ledger(text)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["bucket"], "success")

    def test_date_suffix_in_run_id(self):
        text = "| 50200292681 (2026-12-18) | CI | `84d1b37` | failure |"
        records = parse_ledger(text)
        self.assertEqual(len(records), 1)
        self.assertEqual(records[0]["run_id"], "50200292681")

    def test_empty_input(self):
        self.assertEqual(parse_ledger(""), [])


if __name__ == "__main__":
    unittest.main()
