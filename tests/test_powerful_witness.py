"""Independent checks for simple-prime-divisor certificates."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import powerful_witness  # noqa: E402


class PowerfulWitnessTests(unittest.TestCase):
    def test_exact_multiplicity(self) -> None:
        self.assertTrue(powerful_witness.verify_witness(2, 1, 2))
        self.assertFalse(powerful_witness.verify_witness(4, 1, 2))
        self.assertFalse(powerful_witness.verify_witness(6, 1, 6))
        self.assertFalse(powerful_witness.verify_witness(0, 1, 2))

    def test_missing_and_invalid_intervals(self) -> None:
        self.assertIsNone(powerful_witness.find_witness(4, 1))
        with self.assertRaises(ValueError):
            powerful_witness.find_witness(1, 0)

    def test_lengths_3_to_48_starts_1_to_180(self) -> None:
        for k in range(3, 49):
            for n in range(1, 181):
                p = powerful_witness.find_witness(n, k)
                self.assertIsNotNone(p, (n, k))
                self.assertTrue(powerful_witness.verify_witness(n, k, p), (n, k))
