import unittest

from hcsmath.fidelity import check_fidelity
from hcsmath.translator import parse_natural_language, to_lean


class TestFidelity(unittest.TestCase):
    def setUp(self):
        self.ast = parse_natural_language("for all natural n, n + 0 = n")

    def test_ok(self):
        r = check_fidelity(self.ast, to_lean(self.ast))
        self.assertTrue(r.ok); self.assertEqual(r.original_hash, r.lean_hash)

    def test_operator_change_detected(self):
        r = check_fidelity(self.ast, "∀ n : Nat, n * 0 = n")
        self.assertFalse(r.ok); self.assertTrue(r.differences)

    def test_quantifier_change_detected(self):
        r = check_fidelity(self.ast, "∃ n : Nat, n + 0 = n")
        self.assertFalse(r.ok)

    def test_bound_change_detected(self):
        r = check_fidelity(self.ast, "∀ m : Nat, m + 0 = m")
        self.assertFalse(r.ok)  # alpha-renaming is an alteration here (strict)

    def test_unparseable(self):
        r = check_fidelity(self.ast, "theorem foo : True := trivial")
        self.assertFalse(r.ok); self.assertIsNotNone(r.error)

if __name__ == "__main__":
    unittest.main()
