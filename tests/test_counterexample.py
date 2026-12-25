import unittest

from hcsmath.counterexample import EvaluationLimitError, evaluate, search_counterexample
from hcsmath.translator import parse_natural_language


class TestCounterexample(unittest.TestCase):
    def test_nested_quantifier_bound_coupling_warning(self):
        # F-H7 (helper hunt round 3): nested quantifiers must warn.
        from hcsmath.translator import parse_lean
        stmt = parse_lean(
            "∀ n : Nat, 2 < n → 2 ∣ n → ∃ p q : Nat, Nat.Prime p ∧ Nat.Prime q ∧ p + q = n")
        res = search_counterexample(stmt, bound=10)
        self.assertIsNotNone(res.bound_coupling_warning)
        self.assertIn("nested quantifiers", res.bound_coupling_warning)
        simple = parse_lean("∀ n : Nat, n = n")
        self.assertIsNone(search_counterexample(simple, bound=3).bound_coupling_warning)
        # F-H9 (helper hunt round 10): negated forall must warn.
        neg = parse_lean("¬ (∀ n : Nat, n ≤ 50)")
        res3 = search_counterexample(neg, bound=10)
        self.assertIsNotNone(res3.bound_coupling_warning)
        self.assertIn("F-H9", res3.bound_coupling_warning)
        # F-H10 (helper hunt round 11): forall in implication
        # antecedent (negative position) must also warn.
        ante = parse_lean("(∀ n : Nat, n ≤ 50) → 0 = 1")
        res4 = search_counterexample(ante, bound=10)
        self.assertIsNotNone(res4.bound_coupling_warning)
        self.assertIn("F-H9/F-H10", res4.bound_coupling_warning)
        # F-H11 (helper hunt round 12): negated exists warns with the
        # reversed-artefact text, distinct from positive F-H8.
        neg_ex = parse_lean("¬ (∃ k : Nat, k = 100)")
        res5 = search_counterexample(neg_ex, bound=10)
        self.assertIsNotNone(res5.bound_coupling_warning)
        self.assertIn("F-H11", res5.bound_coupling_warning)
        # F-H11 antecedent form (hunt round 13 target 1): exists under
        # Implies.left is negative position -> F-H11 text.
        ante_ex = parse_lean("(∃ k : Nat, k = 100) → 0 = 1")
        res6 = search_counterexample(ante_ex, bound=10)
        self.assertIn("F-H11", res6.bound_coupling_warning)
        # Double negation toggles back to positive (F-H8 text).
        dd = parse_lean("¬ ¬ (∃ k : Nat, k = 100)")
        res7 = search_counterexample(dd, bound=10)
        self.assertIn("F-H8", res7.bound_coupling_warning)
        self.assertNotIn("F-H11", res7.bound_coupling_warning)
        # F-H8: bare top-level exists must warn (helper hunt round 4).
        top = parse_lean("∃ n : Nat, Nat.Prime n ∧ Nat.Prime (n + 2) ∧ 100 < n")
        res2 = search_counterexample(top, bound=10)
        self.assertIsNotNone(res2.bound_coupling_warning)
        self.assertIn("F-H8", res2.bound_coupling_warning)
        # A13-2 / hunt15 target 4: both exists polarities named.
        both = parse_lean("(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)")
        resb = search_counterexample(both, bound=10)
        self.assertIn("F-H8", resb.bound_coupling_warning)
        self.assertIn("F-H11", resb.bound_coupling_warning)
        # A12-4 cross-family join (hunt15 targets 1+3) via search API.
        cross = parse_lean("(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100)")
        resc = search_counterexample(cross, bound=10)
        self.assertIn("F-H9/F-H10", resc.bound_coupling_warning)
        self.assertIn("F-H11", resc.bound_coupling_warning)
        triple = parse_lean("(¬ (∀ n : Nat, n ≤ 50)) ∧ ¬ (∃ k : Nat, k = 100) ∧ ∀ m : Nat, ∃ j : Nat, j = m + 100")
        rest = search_counterexample(triple, bound=10)
        for tag in ("F-H7", "F-H9/F-H10", "F-H11"):
            self.assertIn(tag, rest.bound_coupling_warning)
        # A14-1 (hunt16 t4): exists body scanned for opposite polarity.
        inner_ex = parse_lean(
            "∃ k : Nat, k = 0 ∧ ¬ (∃ j : Nat, j = 100)")
        resi = search_counterexample(inner_ex, bound=10)
        self.assertIn("F-H8", resi.bound_coupling_warning)
        self.assertIn("F-H11", resi.bound_coupling_warning)
        # A14-2 (hunt16 t5): forall body scanned for negated inner forall.
        inner_fa = parse_lean(
            "∀ m : Nat, ¬ (∀ n : Nat, n ≤ m + 50)")
        resf = search_counterexample(inner_fa, bound=10)
        self.assertIn("F-H9/F-H10", resf.bound_coupling_warning)
        self.assertEqual(resf.status, "counterexample_found")
        self.assertEqual(resf.counterexample, {"m": 0})
        # F-H12 (hunt17 t1/t1b): negated exists under forall named;
        # positive exists under forall (t2) stays F-H7 only.
        fh12 = parse_lean("∀ n : Nat, ¬ (∃ m : Nat, m = n + 11)")
        resh = search_counterexample(fh12, bound=10)
        self.assertIn("F-H12", resh.bound_coupling_warning)
        self.assertEqual(resh.status, "none_within_bound")
        fh12b = parse_lean("∀ n : Nat, (∃ m : Nat, m = n + 11) → 1 = 2")
        self.assertIn("F-H12", search_counterexample(
            fh12b, bound=10).bound_coupling_warning)
        pos = parse_lean("∀ n : Nat, ∃ m : Nat, m = n + 11")
        resp = search_counterexample(pos, bound=10)
        self.assertNotIn("F-H12", resp.bound_coupling_warning)
        # A15-5: depth>=2 collect-all shapes.
        deep = parse_lean(
            "∃ a : Nat, ∃ b : Nat, ¬ (∃ c : Nat, c = 100)")
        resd = search_counterexample(deep, bound=10)
        for tag in ("F-H7", "F-H8", "F-H11"):
            self.assertIn(tag, resd.bound_coupling_warning)
        under_not = parse_lean(
            "¬ (∀ n : Nat, ∃ m : Nat, m = n + 11)")
        resu = search_counterexample(under_not, bound=10)
        for tag in ("F-H7", "F-H9/F-H10", "F-H12"):
            self.assertIn(tag, resu.bound_coupling_warning)
        # F-H13 (hunt18 t1/t1b/t1c): positive forall under exists.
        for shape in (
                "∃ n : Nat, ∀ m : Nat, m ≤ n + 11",
                "∃ n : Nat, ¬¬ (∀ m : Nat, m ≤ n + 11)",
                "∃ n : Nat, ((∀ m : Nat, m ≤ n + 11) → 1 = 2) → 1 = 2"):
            res13 = search_counterexample(parse_lean(shape), bound=10)
            self.assertIn("F-H13", res13.bound_coupling_warning, shape)
            self.assertEqual(res13.status, "none_within_bound", shape)
        # Negative forall under exists (t2/t3) must NOT fire F-H13.
        neg13 = parse_lean("∃ n : Nat, ¬ (∀ m : Nat, m ≤ n)")
        self.assertNotIn("F-H13", search_counterexample(
            neg13, bound=10).bound_coupling_warning)
    def test_counterexample_found(self):
        ast = parse_natural_language("for all natural n, n + 1 = n")
        r = search_counterexample(ast, bound=10)
        self.assertEqual(r.status, "counterexample_found")
        self.assertEqual(r.counterexample, {"n": 0})

    def test_none_within_bound_is_not_proof(self):
        ast = parse_natural_language("for all natural n, n + 0 = n")
        r = search_counterexample(ast, bound=20)
        self.assertEqual(r.status, "none_within_bound")
        self.assertIn("not a proof", r.note)
        self.assertEqual(r.checked, 21)

    def test_free_vars_and_prime(self):
        ast = parse_natural_language("n is prime")
        r = search_counterexample(ast, bound=5)
        self.assertEqual(r.counterexample, {"n": 0})

    def test_nat_truncated_subtraction(self):
        ast = parse_natural_language("for all natural n, n - 1 <= n")
        self.assertEqual(search_counterexample(ast, 10).status, "none_within_bound")

    def test_semantics_divides_zero_and_truncated_subtraction(self):
        # Auditor A16-5: targeted semantics checks (Lean Nat semantics).
        from hcsmath.translator import parse_lean as _pl
        self.assertTrue(evaluate(_pl("0 ∣ 0"), {}))
        self.assertFalse(evaluate(_pl("0 ∣ 5"), {}))
        self.assertTrue(evaluate(_pl("3 ∣ 0"), {}))
        self.assertTrue(evaluate(_pl("2 - 5 = 0"), {}))
        self.assertTrue(evaluate(_pl("5 - 2 = 3"), {}))

    def test_global_work_budget_caps_repeated_work(self):
        # Auditor F-H17 (hunt21 h1/h2): nested repetition trips the
        # total-work budget even when per-operation caps pass.
        from hcsmath.translator import parse_lean as _pl
        nested = _pl("∀ a : Nat, ∀ b : Nat, ∀ c : Nat, ∀ d : Nat, "
                     "∀ e : Nat, ∀ f : Nat, 0 ≤ a + b + c + d + e + f")
        res = search_counterexample(nested, bound=20)
        self.assertEqual(res.status, "evaluation_limit")
        sums = _pl("(∑ i ∈ Finset.Icc 0 100000, "
                   "∑ j ∈ Finset.Icc 0 100000, 1) = 1")
        res2 = search_counterexample(sums, bound=10)
        self.assertEqual(res2.status, "evaluation_limit")

    def test_env_copy_and_depth_guards(self):
        # Auditor F-H22/F-H23/F-H24 (hunt23): env-copy charged in Sum
        # loops; deep left-chains rejected at parse; negative Sum
        # bounds (API-level ASTs) are evaluation limits.
        from hcsmath.ast_nodes import IntLit as _IL
        from hcsmath.ast_nodes import Sum as _Sum
        from hcsmath.ast_nodes import Var as _V
        from hcsmath.translator import parse_lean as _pl
        with self.assertRaises(ValueError):
            _pl(" + ".join(f"x{i}" for i in range(1000)) + " = 0")
        neg = _Sum("i", _IL(-5), _IL(0), _V("i"))
        with self.assertRaises(EvaluationLimitError):
            evaluate(neg, {}, bound=10)

    def test_evaluation_caps_raise_limit_error(self):
        # Auditor F-H16 (hunt20 f1-f4): work caps are EvaluationLimitError.
        from hcsmath.translator import parse_lean as _pl
        with self.assertRaises(EvaluationLimitError):
            evaluate(_pl("Nat.Prime (2 ^ 100000 + 1)"), {}, bound=10)
        with self.assertRaises(EvaluationLimitError):
            evaluate(_pl("(∑ i ∈ Finset.Icc 0 100000, 3 ^ 60000) = 1"),
                     {}, bound=10)
        big = _pl(" ∧ ".join(f"{v} = {v}" for v in "abcdefghijkl"))
        res = search_counterexample(big, bound=10)
        self.assertEqual(res.status, "evaluation_limit")
        self.assertEqual(res.checked, 0)

    def test_evaluate_divides_zero(self):
        from hcsmath.ast_nodes import Divides, NatLit
        self.assertTrue(evaluate(Divides(NatLit(0), NatLit(0)), {}))
        self.assertFalse(evaluate(Divides(NatLit(0), NatLit(3)), {}))

    def test_fh18_count_helpers_match_originals(self):
        # Auditor F-H18 (hunt22): the counting variants used for the
        # Prime/Powerful sub-budget must return identical results.
        from hcsmath.counterexample import (
            _is_powerful,
            _is_powerful_count,
            _is_prime,
            _is_prime_count,
        )
        for n in list(range(0, 500)) + [1099511627689, 618475290624,
                                        2147483647, 549755813881]:
            self.assertEqual(_is_prime_count(n)[0], _is_prime(n), n)
            self.assertEqual(_is_powerful_count(n)[0], _is_powerful(n), n)

    def test_powerful_budget_exhaustion_is_unknown(self):
        from hcsmath.counterexample import _is_powerful_count
        self.assertEqual(_is_powerful_count(223 ** 2, limit=2), (None, 2))
        self.assertEqual(_is_powerful_count(4, limit=1), (True, 1))
        self.assertEqual(_is_powerful_count(6, limit=1), (False, 1))
        self.assertEqual(_is_powerful_count(1, limit=0), (True, 0))
        with self.assertRaises(ValueError):
            _is_powerful_count(4, limit=-1)

    def test_powerful_bounded_results_match_exact_results(self):
        from hcsmath.counterexample import _is_powerful, _is_powerful_count
        for n in range(500):
            for limit in range(8):
                result, used = _is_powerful_count(n, limit)
                self.assertLessEqual(used, limit)
                if result is not None:
                    self.assertEqual(result, _is_powerful(n), (n, limit))

    def test_fh18_sub_budget_bounds_expensive_prime_and_powerful(self):
        # Auditor F-H18: a 40-bit prime/powerful eval must raise the
        # F-H18 sub-budget error when the pp budget is exhausted, while
        # the global (F-H17) budget behavior is unchanged.
        from hcsmath.translator import parse_lean as _pl
        with self.assertRaises(EvaluationLimitError) as cm:
            evaluate(_pl("Nat.Prime 1099511627689"), {}, bound=10,
                     _budget=[500_000, 1_000])
        self.assertIn("F-H18", str(cm.exception))
        with self.assertRaises(EvaluationLimitError) as cm2:
            evaluate(_pl("Nat.Powerful 1099511627689"), {}, bound=10,
                     _budget=[500_000, 1_000])
        self.assertIn("F-H18", str(cm2.exception))

    def test_fh18_small_prime_heavy_search_still_completes(self):
        # Auditor F-H18: small primes are cheap and must not be
        # over-aborted by the new sub-budget (h3-style guard).
        from hcsmath.translator import parse_lean as _pl
        res = search_counterexample(
            _pl("∀ n : Nat, Nat.Prime 2147483647"), bound=50)
        self.assertEqual(res.status, "none_within_bound")

if __name__ == "__main__":
    unittest.main()
