import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from generate_powerful_lean import render  # noqa: E402


class GeneratePowerfulLean(unittest.TestCase):
    def test_length_47_reproduces_committed_source(self):
        expected = (ROOT / "lean/HCSMath/PowerfulFinite47.lean").read_text(encoding="utf-8")
        self.assertEqual(render(47, 180), expected)

    def test_length_46_reproduces_committed_source(self):
        expected = (ROOT / "lean/HCSMath/PowerfulFinite46.lean").read_text(encoding="utf-8")
        self.assertEqual(render(46, 180), expected)

    def test_length_49_reproduces_committed_source(self):
        expected = (ROOT / "lean/HCSMath/PowerfulFinite49.lean").read_text(encoding="utf-8")
        self.assertEqual(render(49, 180), expected)

    def test_length_50_reproduces_committed_source(self):
        expected = (ROOT / "lean/HCSMath/PowerfulFinite50.lean").read_text(encoding="utf-8")
        self.assertEqual(render(50, 180), expected)

    def test_rejects_out_of_scope_ranges(self):
        for length, starts in ((2, 1), (51, 1), (3, 0), (3, 181)):
            with self.assertRaises(ValueError):
                render(length, starts)
