"""Regression tests for F-H672/F-H673 (axiom sweep must not lose declarations).

SHWTY T2 findings:
* F-H672 — `collect_theorems` used a non-recursive glob plus a read helper that
  returned "" on failure, so an unreadable file (or a future nested module dir)
  silently dropped declarations from the sweep.
* F-H673 — duplicate `#print axioms` lines overwrote each other in the result
  dict, so a duplicate plus full coverage still passed the count check.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import axiom_sweep  # noqa: E402


def make_lean_tree(tmp: Path, files: dict[str, str]) -> Path:
    d = tmp / "lean" / "HCSMath"
    d.mkdir(parents=True)
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    return tmp


class CollectTheorems(unittest.TestCase):
    def test_flat_tree_collects(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_lean_tree(Path(d), {
                "A.lean": "namespace X\ntheorem a : True := trivial\nend X\n"})
            found = axiom_sweep.collect_theorems(root)
            self.assertEqual([("A.lean", "X.a")], found)

    def test_nested_directory_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_lean_tree(Path(d), {
                "A.lean": "namespace X\ntheorem a : True := trivial\nend X\n"})
            (root / "lean" / "HCSMath" / "sub").mkdir()
            with self.assertRaises(ValueError) as ctx:
                axiom_sweep.collect_theorems(root)
            self.assertIn("nested", str(ctx.exception))

    def test_empty_tree_returns_empty(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_lean_tree(Path(d), {})
            self.assertEqual([], axiom_sweep.collect_theorems(root))


class ParseOutput(unittest.TestCase):
    def test_clean_lines(self) -> None:
        out = ("'X.a' does not depend on any axioms\n"
               "'X.b' depends on axioms: [propext]\n")
        printed, problems = axiom_sweep.parse_output(out)
        self.assertEqual({"X.a": set(), "X.b": {"propext"}}, printed)
        self.assertEqual([], problems)

    def test_duplicate_line_is_a_problem(self) -> None:
        out = ("'X.a' does not depend on any axioms\n"
               "'X.a' does not depend on any axioms\n")
        printed, problems = axiom_sweep.parse_output(out)
        self.assertEqual(1, len(printed))
        self.assertTrue(any("duplicate" in p for p in problems), problems)

    def test_duplicate_across_line_kinds(self) -> None:
        out = ("'X.a' does not depend on any axioms\n"
               "'X.a' depends on axioms: [propext]\n")
        _printed, problems = axiom_sweep.parse_output(out)
        self.assertTrue(any("duplicate" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
