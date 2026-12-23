"""Mutation suite: every seeded mutant must be caught by a gate.

Gates under test: fidelity/hash, textual audit, DB verified-guard,
bounded counterexample search, kernel-evidence audit flag.
A mutant surviving all gates = CI failure (plan §8).
"""
import sys
import unittest

from hcsmath.ast_nodes import proposition_hash
from hcsmath.audit import audit_lean_source
from hcsmath.counterexample import search_counterexample
from hcsmath.db import Status, TheoremDB
from hcsmath.fidelity import check_fidelity
from hcsmath.kernel import kernel_check
from hcsmath.mutations import mutate
from hcsmath.translator import parse_natural_language, to_lean

STATEMENTS = [
    "for all natural n, n + 0 = n",
    "for all natural n, n < n + 1",
    "for all natural n, n <= n + 1",
    "there exists a natural n such that n = 0",
    "for all natural n, n = n",  # symmetric Eq: identity mutant regression
]


class TestFidelityCatchesMutants(unittest.TestCase):
    def test_every_mutant_changes_hash_and_fails_fidelity(self):
        total = 0
        for text in STATEMENTS:
            original = parse_natural_language(text)
            lean = to_lean(original)
            self.assertTrue(check_fidelity(original, lean).ok, text)
            for label, mutant in mutate(original):
                total += 1
                self.assertNotEqual(
                    proposition_hash(mutant), proposition_hash(original),
                    f"{text} mutant {label} kept the same hash")
                report = check_fidelity(mutant, lean)
                self.assertFalse(
                    report.ok,
                    f"{text} mutant {label} slipped through fidelity")
        self.assertGreater(total, 20)  # suite must actually be exercising


class TestNewMutantKinds(unittest.TestCase):
    def test_identity_mutants_skipped(self):
        from hcsmath.ast_nodes import Eq, Var
        node = Eq(Var("n"), Var("n"))
        labels = [label for label, m in mutate(node) if m == node]
        self.assertEqual(labels, [])
        self.assertNotIn("Eq-operands-swap",
                         [label for label, _ in mutate(node)])

    def test_prime_divides_var_domain_mutants_exist(self):
        from hcsmath.ast_nodes import Divides, ForAll, NatLit, Prime, Var
        prime_labels = {label for label, _ in mutate(Prime(Var("n")))}
        self.assertIn("Prime-arg+1", prime_labels)
        self.assertIn("Var-rename", prime_labels)
        div_labels = {label for label, _ in
                      mutate(Divides(NatLit(2), Var("n")))}
        self.assertIn("Divides-operands-swap", div_labels)
        fa_labels = {label for label, _ in mutate(
            ForAll("n", Prime(Var("n")), "Nat"))}
        self.assertIn("ForAll-domain-change", fa_labels)


class TestAuditCatchesMutants(unittest.TestCase):
    def test_injected_trust_boundary_constructs_flagged(self):
        clean = "theorem t : True := trivial\n"
        self.assertTrue(audit_lean_source(clean).ok)
        mutants = {
            "sorry": clean + "theorem u : True := by sorry\n",
            "admit": clean + "theorem u : True := by admit\n",
            "axiom": clean + "axiom sneaky : True\n",
            "unsafe": clean + "unsafe def f : Nat := 0\n",
            "native_decide": clean + "theorem u : True := by native_decide\n",
        }
        for kind, src in mutants.items():
            report = audit_lean_source(src)
            self.assertFalse(report.ok, f"audit mutant {kind} not flagged")
            self.assertIn(kind, {f.kind for f in report.findings})


class TestDBGuardCatchesMutants(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.addCleanup(self.db.close)
        self.ast = parse_natural_language("for all natural n, n + 0 = n")

    def test_verified_without_kernel_rejected(self):
        with self.assertRaises(ValueError):
            self.db.add("m", self.ast, Status.FORMALLY_VERIFIED,
                        lean_kernel_checked=False,
                        proposition_hash_value=proposition_hash(self.ast))

    def test_verified_with_wrong_hash_rejected(self):
        with self.assertRaises(ValueError):
            self.db.add("m", self.ast, Status.FORMALLY_VERIFIED,
                        lean_kernel_checked=True,
                        proposition_hash_value="0" * 64)

    def test_verified_with_exact_hash_and_kernel_accepted(self):
        rec = self.db.add("m", self.ast, Status.FORMALLY_VERIFIED,
                          lean_kernel_checked=True,
                          proposition_hash_value=proposition_hash(self.ast))
        self.assertEqual(rec.status, Status.FORMALLY_VERIFIED)


class TestCounterexampleCatchesFalseMutants(unittest.TestCase):
    def test_false_statement_mutant_refuted_within_bound(self):
        # original is true within bound; n+1=n mutant must be refuted
        true_stmt = parse_natural_language("for all natural n, n + 0 = n")
        self.assertEqual(search_counterexample(true_stmt, bound=10).status,
                         "none_within_bound")
        false_stmt = parse_natural_language("for all natural n, n + 1 = n")
        result = search_counterexample(false_stmt, bound=10)
        self.assertEqual(result.status, "counterexample_found")
        self.assertIsNotNone(result.counterexample)


class TestKernelToolCatchesSorryMutant(unittest.TestCase):
    def test_sorry_source_audit_flagged_even_if_kernel_stub_ok(self):
        # fake lean exits 0 silently; the audit gate must still flag sorry
        ev = kernel_check("theorem t : True := by sorry",
                          lean_cmd=[sys.executable, "-c", "import sys; sys.exit(0)"])
        self.assertFalse(ev["audit_ok"])
        self.assertFalse(ev["candidate_ok"])
        self.assertFalse(ev["formally_verified"])


if __name__ == "__main__":
    unittest.main()
