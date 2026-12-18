"""Tests for scripts/prize_trace_gate.py (plan V12, gate G23)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import prize_trace_gate  # noqa: E402

GOOD = """# Prize trace — erdos-406

| Field | Value |
|---|---|
| Sponsor / program | `Erdos Problems` |
| Problem id and title | `406 — base-3 digits` |
| Primary URL (checked ISO date) | `https://erdosproblems.com/406` — checked 2026-12-18 |
| Mirror / secondary sources | none |
| Money at stake | none |

| Field | Value |
|---|---|
| Eligibility rules (verbatim summary + URL) | site rules, no bounty on this problem |
| Submission mechanics | community/referee; proof claims recorded on the page |
| Deadlines / waiting periods | none |
| Attribution requirements | cite Erdos original sources |
| Who decides | community/referee |

| Field | Value |
|---|---|
| What we have / plan to have | finite classification n <= 1152 in six Lean modules |
| What it does **not** do | does not solve the conjecture and makes no novelty claim |
| Kernel evidence | `lake build` exit 0; CI 50385845990 |
| Fidelity record | research/OPEN_PROBLEMS_DATA.md |
| Eligibility label (G25) | `ineligible` |
| Human approval status | not requested |

| Date | Decision | By |
|---|---|---|
| 2026-12-18 | trace opened; no submission without approval | human |
"""


class Valid(unittest.TestCase):
    def test_good_trace_passes(self) -> None:
        self.assertEqual([], prize_trace_gate.validate(GOOD))

    def test_repo_template_is_incomplete(self) -> None:
        text = (ROOT / "templates/prize_trace.md").read_text(encoding="utf-8")
        self.assertTrue(prize_trace_gate.validate(text))


class Missing(unittest.TestCase):
    def test_missing_row(self) -> None:
        text = GOOD.replace("| Submission mechanics | community/referee; proof claims recorded on the page |", "")
        self.assertTrue(any("missing row" in f for f in prize_trace_gate.validate(text)))

    def test_empty_row(self) -> None:
        text = GOOD.replace("| Submission mechanics | community/referee; proof claims recorded on the page |",
                            "| Submission mechanics |  |")
        self.assertTrue(any("empty row" in f for f in prize_trace_gate.validate(text)))

    def test_placeholder_left(self) -> None:
        text = GOOD.replace("finite classification n <= 1152 in six Lean modules",
                            "<exact statement>")
        self.assertTrue(any("placeholder" in f for f in prize_trace_gate.validate(text)))

    def test_url_without_date(self) -> None:
        text = GOOD.replace("`https://erdosproblems.com/406` — checked 2026-12-18",
                            "`https://erdosproblems.com/406`")
        self.assertTrue(any("checked date" in f for f in prize_trace_gate.validate(text)))

    def test_bad_eligibility_label(self) -> None:
        text = GOOD.replace("| Eligibility label (G25) | `ineligible` |",
                            "| Eligibility label (G25) | `probably fine` |")
        self.assertTrue(any("eligibility label" in f
                            for f in prize_trace_gate.validate(text)))

    def test_short_non_claims(self) -> None:
        text = GOOD.replace(
            "does not solve the conjecture and makes no novelty claim", "nope")
        self.assertTrue(any("non-claims" in f for f in prize_trace_gate.validate(text)))

    def test_approval_without_approver(self) -> None:
        text = GOOD.replace("| Human approval status | not requested |",
                            "| Human approval status | granted |")
        self.assertTrue(any("approver" in f for f in prize_trace_gate.validate(text)))


class Cli(unittest.TestCase):
    def test_missing_file_exit_2(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(2, prize_trace_gate.main([str(Path(d) / "x.md")]))

    def test_good_file_exit_0(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "t.md"
            p.write_text(GOOD, encoding="utf-8")
            self.assertEqual(0, prize_trace_gate.main([str(p)]))


if __name__ == "__main__":
    unittest.main()
