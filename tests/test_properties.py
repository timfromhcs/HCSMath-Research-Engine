"""Property-based tests (Hypothesis): invariants over generated inputs.

Generators stay inside the translator's documented subset; a failure
shrinks to a minimal counterexample, which is then pinned as a regular
regression test. Dev-only dependency (requirements-dev.txt); CI installs
it explicitly in both Python jobs.
"""
import unittest

from hypothesis import given, settings
from hypothesis import strategies as st

from hcsmath.ast_nodes import (
    And,
    BinOp,
    Divides,
    Eq,
    Exists,
    ForAll,
    Implies,
    Le,
    Lt,
    NatLit,
    Not,
    Or,
    Prime,
    Var,
    from_json,
    proposition_hash,
    to_json,
)
from hcsmath.audit import audit_lean_source
from hcsmath.counterexample import evaluate, search_counterexample
from hcsmath.db import Status, TheoremDB
from hcsmath.translator import parse_lean, to_lean

# derandomize=True: reproducible example generation (pinned seed as
# evidence); a failure still shrinks and gets pinned as a regression test.
SETTINGS = settings(max_examples=60, deadline=None, derandomize=True)
VARS = st.sampled_from(["n", "m", "k"])
OPS = st.sampled_from(["+", "*", "-", "^"])
LITS = st.integers(min_value=0, max_value=9)


def exprs(depth=0):
    base = st.one_of(
        st.builds(Var, VARS),
        st.builds(NatLit, LITS),
    )
    if depth >= 1:
        return base
    with_var = st.builds(BinOp, OPS,
                         st.builds(Var, VARS),
                         st.builds(NatLit, LITS))
    return st.one_of(base, with_var)


def comparisons():
    return st.one_of(
        st.builds(Eq, exprs(), exprs()),
        st.builds(Le, exprs(), exprs()),
        st.builds(Lt, exprs(), exprs()),
        st.builds(Divides, st.builds(NatLit, st.integers(1, 9)), exprs()),
        st.builds(Prime, exprs()),
    )


def exprs_for(var: str):
    return st.one_of(
        st.just(Var(var)),
        st.builds(NatLit, LITS),
        st.builds(BinOp, OPS, st.just(Var(var)), st.builds(NatLit, LITS)),
    )


def comparisons_for(var: str):
    return st.one_of(
        st.builds(Eq, exprs_for(var), exprs_for(var)),
        st.builds(Le, exprs_for(var), exprs_for(var)),
        st.builds(Lt, exprs_for(var), exprs_for(var)),
        st.builds(Divides, st.builds(NatLit, st.integers(1, 9)), exprs_for(var)),
        st.builds(Prime, exprs_for(var)),
    )


def forall_single_var():
    return VARS.flatmap(
        lambda v: st.builds(ForAll, st.just(v), comparisons_for(v)))


def statements():
    flat = comparisons()
    quantified = st.one_of(
        st.builds(ForAll, VARS, comparisons()),
        st.builds(Exists, VARS, comparisons()),
    )
    combined = st.one_of(
        st.builds(And, comparisons(), comparisons()),
        st.builds(Or, comparisons(), comparisons()),
        st.builds(Implies, comparisons(), comparisons()),
        st.builds(Not, comparisons()),
    )
    return st.one_of(flat, quantified, combined)


class TestTranslatorProperties(unittest.TestCase):
    @given(statements())
    @SETTINGS
    def test_json_roundtrip_preserves_hash(self, stmt):
        clone = from_json(to_json(stmt))
        self.assertEqual(clone, stmt)
        self.assertEqual(proposition_hash(clone), proposition_hash(stmt))

    @given(statements())
    @SETTINGS
    def test_lean_roundtrip(self, stmt):
        self.assertEqual(parse_lean(to_lean(stmt)), stmt)


class TestEvaluatorProperties(unittest.TestCase):
    @given(st.builds(Var, VARS), OPS,
           st.builds(NatLit, LITS), st.integers(0, 50))
    @SETTINGS
    def test_binop_matches_python_semantics(self, var, op, lit, value):
        node = BinOp(op, var, lit)
        got = evaluate(node, {var.name: value})
        a, b = value, lit.value
        expected = {"+": a + b, "*": a * b, "^": a ** b,
                    "-": max(0, a - b)}[op]
        self.assertEqual(got, expected)

    @given(forall_single_var(),
           st.integers(min_value=0, max_value=6))
    @SETTINGS
    def test_counterexample_result_is_consistent(self, stmt, bound):
        result = search_counterexample(stmt, bound=bound)
        if result.status == "counterexample_found":
            self.assertFalse(evaluate(stmt.body,
                                      result.counterexample, bound))
        else:
            self.assertEqual(result.status, "none_within_bound")
            for v in range(bound + 1):
                self.assertTrue(
                    evaluate(stmt.body, {stmt.var: v}, bound),
                    f"missed falsifying value {v} for {stmt!r}")


class TestAuditProperties(unittest.TestCase):
    @given(st.text(alphabet="abcdefghij ", min_size=0, max_size=30)
           .filter(lambda s: "sorry" not in s and "\n" not in s))
    @SETTINGS
    def test_sorry_inside_comment_not_flagged(self, words):
        src = f"-- note: sorry {words}\ntheorem t : True := trivial\n"
        self.assertTrue(audit_lean_source(src).ok)

    @given(st.text(alphabet="abcdefghij ", min_size=0, max_size=30)
           .filter(lambda s: "sorry" not in s and '"' not in s))
    @SETTINGS
    def test_sorry_inside_string_not_flagged(self, words):
        src = f'def s : String := "sorry {words}"\ntheorem t : True := trivial\n'
        self.assertTrue(audit_lean_source(src).ok)


class TestDBGuardProperties(unittest.TestCase):
    @given(st.builds(ForAll, VARS, comparisons()),
           st.text(alphabet="0123456789abcdef", min_size=64, max_size=64))
    @SETTINGS
    def test_wrong_hash_never_admits_verified(self, stmt, fake_hash):
        with TheoremDB() as db:
            real = proposition_hash(stmt)
            assume_wrong = fake_hash != real
            if assume_wrong:
                with self.assertRaises(ValueError):
                    db.add("p", stmt, Status.FORMALLY_VERIFIED,
                           lean_kernel_checked=True,
                           proposition_hash_value=fake_hash)
            else:
                rec = db.add("p", stmt, Status.FORMALLY_VERIFIED,
                             lean_kernel_checked=True,
                             proposition_hash_value=real)
                self.assertEqual(rec.status, Status.FORMALLY_VERIFIED)


class TestLatexProperties(unittest.TestCase):
    """OQ-11: LaTeX parsing error paths and round-trip invariants."""

    def test_stray_dollar_rejected(self):
        from hcsmath.translator import parse_latex
        for bad in ["$x$ + $y$", "x$", "$x", "$$x$$"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_latex(bad)

    def test_wrapped_dollar_accepted(self):
        from hcsmath.translator import parse_latex
        # $...$ wrapping a single expression is accepted
        stmt = parse_latex("$n + 1 = 2$")
        self.assertIsNotNone(stmt)

    def test_unknown_latex_command_rejected(self):
        from hcsmath.translator import parse_latex
        for bad in [r"\forall n \in \mathbb{N}, n+1>0 \\\\foo",
                    r"\\unknowncmd x"]:
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    parse_latex(bad)

    def test_latex_roundtrip(self):
        """LaTeX → AST → Lean → parse → same AST (hash preserved)."""
        from hcsmath.translator import parse_latex, parse_lean, to_lean
        cases = [
            r"\forall n \in \mathbb{N}, n + 1 > 0",
            r"\exists n \in \mathbb{N}, n = 42",
            r"\sum_{i=0}^{10} i = 55",
        ]
        for latex in cases:
            with self.subTest(latex=latex):
                stmt = parse_latex(latex)
                lean = to_lean(stmt)
                reparsed = parse_lean(lean)
                from hcsmath.ast_nodes import proposition_hash
                self.assertEqual(proposition_hash(stmt),
                                 proposition_hash(reparsed))


if __name__ == "__main__":
    unittest.main()
