"""Tests for scripts/slice_gate.py (plan V12, gate G27)."""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import slice_gate  # noqa: E402

GOOD = """# Slice contract — Q-X-1: example

## Goal (one paragraph, testable)

Make `foo()` return 3 for negative input, observed by `tests/test_foo.py`.

## Non-goals (explicit)

- No API change.

## Invariants that must still hold

- [ ] Kernel evidence only upgrades a status (G1).

## Allowed files / dependencies

| Allowed paths | Not allowed |
|---|---|
| `src/hcsmath/foo.py` | `lean/` |

New dependencies: `none`.

## Risk lane

low — one pure function, fully covered by a new test.

## Required evidence

- [ ] `python -m unittest tests.test_foo` -> exit 0
- [ ] CI run on the exact commit

## Rollback

`git revert <sha>`.
"""


class Valid(unittest.TestCase):
    def test_good_contract_passes(self) -> None:
        self.assertEqual([], slice_gate.validate(GOOD))

    def test_template_is_incomplete_by_design(self) -> None:
        text = (ROOT / "templates/slice_contract.md").read_text(encoding="utf-8")
        failures = slice_gate.validate(text)
        self.assertTrue(failures, "the empty template must not validate")


class Missing(unittest.TestCase):
    def test_missing_section(self) -> None:
        text = GOOD.replace("## Rollback", "## Something else")
        self.assertTrue(any("Rollback" in f for f in slice_gate.validate(text)))

    def test_bad_risk_lane(self) -> None:
        text = GOOD.replace("low — one pure function", "spicy — unknown")
        self.assertTrue(any("risk lane" in f for f in slice_gate.validate(text)))

    def test_evidence_must_name_a_command(self) -> None:
        text = GOOD.replace("- [ ] `python -m unittest tests.test_foo` -> exit 0",
                            "- [ ] tests pass")
        text = text.replace("- [ ] CI run on the exact commit", "")
        failures = slice_gate.validate(text)
        self.assertTrue(any("command" in f for f in failures), failures)

    def test_no_evidence_boxes(self) -> None:
        text = GOOD.replace("- [ ] `python -m unittest tests.test_foo` -> exit 0\n"
                            "- [ ] CI run on the exact commit\n", "nothing\n")
        failures = slice_gate.validate(text)
        self.assertTrue(any("evidence" in f for f in failures), failures)

    def test_unfilled_placeholder(self) -> None:
        text = GOOD.replace("Make `foo()` return 3", "Make <the thing> work")
        failures = slice_gate.validate(text)
        self.assertTrue(any("placeholder" in f for f in failures), failures)


class Cli(unittest.TestCase):
    def test_missing_file_exit_2(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            code = slice_gate.main([str(Path(d) / "nope.md")])
            self.assertEqual(2, code)

    def test_good_file_exit_0(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "c.md"
            p.write_text(GOOD, encoding="utf-8")
            self.assertEqual(0, slice_gate.main([str(p)]))


if __name__ == "__main__":
    unittest.main()
