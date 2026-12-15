import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

import make_graphics as g
from hcsmath.adversarial import (bounded_counterexample_search,
                                  neutral_profile)


class GraphicsTests(unittest.TestCase):
    def test_collatz_real_data(self):
        self.assertEqual(g.collatz_steps(1), 0)
        self.assertEqual(g.collatz_steps(27), 111)

    def test_goldbach_real_data(self):
        self.assertEqual(g.goldbach_partitions(100), 6)
        self.assertTrue(g.is_prime(47))

    def test_svgs_wellformed(self):
        for svg in (g.corpus_growth_svg(), g.problem_map_svg(),
                    g.dependency_svg(), g.experiment_svg()):
            self.assertTrue(svg.startswith("<svg"))
            self.assertIn("</svg>", svg)

    def test_corpus_final_value(self):
        self.assertEqual(g.CORPUS[-1], ("W15", 159))


class AdversarialTests(unittest.TestCase):
    def test_clean_claim_stays_unverified(self):
        p = neutral_profile("forall n, n = n", "theorem t : True := trivial")
        self.assertEqual(p.verdict, "unverified_pending_kernel_check")
        self.assertFalse(p.fidelity_match)

    def test_sorry_rejected(self):
        p = neutral_profile("x", "theorem t : True := by sorry")
        self.assertEqual(p.verdict, "rejected_trust_boundary")
        self.assertIn("sorry", p.forbidden_hits)

    def test_oracle_phrase_rejected(self):
        p = neutral_profile("x", "the solver proved this")
        self.assertEqual(p.verdict, "rejected_trust_boundary")

    def test_bounded_search_finds_counterexample(self):
        # Goldbach-style trap: 91 looks prime, is not; search must
        # surface the exact failing element, not a verdict.
        r = bounded_counterexample_search(
            lambda n: n not in (91, 221), [89, 91, 97])
        self.assertEqual(r.counterexample, 91)
        self.assertEqual(r.checked, 2)

    def test_bounded_search_absence_is_not_proof(self):
        r = bounded_counterexample_search(lambda n: n % 2 == 0,
                                          [2, 4, 6])
        self.assertIsNone(r.counterexample)
        self.assertEqual(r.checked, 3)
        self.assertIn("not a proof", r.note)

    def test_assumptions_conditional(self):
        p = neutral_profile("x", "theorem t : True := trivial", ["RH"])
        self.assertEqual(p.verdict, "conditional_unverified")


if __name__ == "__main__":
    unittest.main()
