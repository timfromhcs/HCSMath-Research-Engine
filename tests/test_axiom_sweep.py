#!/usr/bin/env python3
"""Tests for the full axiom sweep (scripts/axiom_sweep.py).

These tests are Lean-free: they cover the output parser and the duplicate
detection that prevents a shadowed/redeclared theorem from slipping through.
The full kernel-backed sweep is run in CI and locally with
`python scripts/axiom_sweep.py`.
"""
from __future__ import annotations

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import axiom_sweep  # noqa: E402


class AxiomSweepParserTests(unittest.TestCase):
    def test_clean_and_dependent_declarations(self) -> None:
        output = (
            "'HCSMath.foo' does not depend on any axioms\n"
            "'HCSMath.bar' depends on axioms: [propext, Quot.sound]\n"
        )
        printed, _problems = axiom_sweep.parse_output(output)
        self.assertEqual(printed["HCSMath.foo"], set())
        self.assertEqual(printed["HCSMath.bar"], {"propext", "Quot.sound"})

    def test_duplicate_across_files_is_detected(self) -> None:
        entries = [
            ("Wave5.lean", "HCSMath.dvd_add_nat"),
            ("Wave6.lean", "HCSMath.dvd_add_nat"),
            ("Wave6.lean", "HCSMath.other"),
        ]
        self.assertEqual(
            axiom_sweep.find_duplicate_names(entries), ["HCSMath.dvd_add_nat"]
        )

    def test_no_duplicates_for_unique_names(self) -> None:
        entries = [("A.lean", "HCSMath.a"), ("B.lean", "HCSMath.b")]
        self.assertEqual(axiom_sweep.find_duplicate_names(entries), [])


if __name__ == "__main__":
    unittest.main()
