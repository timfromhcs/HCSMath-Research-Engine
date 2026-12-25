"""F-H652 regression: generation -> parse round-trip over every AST node.

Finding F-H652 (SHWTY hunt229, 2026-12-18): ``to_latex`` emitted
``\\operatorname{Powerful}(e)`` and ``to_natural_language`` emitted
``"e is powerful"``, but neither parser accepted those forms; NL also emitted
parenthesised ``(S) and (S)`` / ``(S) or (S)`` while the NL parser rejected any
``and``/``or``. Generated text that cannot be reparsed breaks the fidelity
pipeline (a "translation" that changes or destroys the statement).

The test is deliberately structural: it compares ``canonical_string`` of the
source AST and of the reparsed AST, so it fails on any semantic drift, not just
on exceptions.
"""

from __future__ import annotations

import unittest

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
    Powerful,
    Prime,
    Sum,
    Var,
    canonical_string,
)
from hcsmath.translator import (
    parse_latex,
    parse_lean,
    parse_natural_language,
    to_latex,
    to_lean,
    to_natural_language,
)

N = Var("n")
M = Var("m")
X = Var("x")

SAMPLES = {
    "eq": Eq(N, NatLit(1)),
    "le": Le(N, M),
    "lt": Lt(BinOp("+", N, NatLit(2)), M),
    "divides": Divides(N, BinOp("*", M, NatLit(3))),
    "prime": Prime(BinOp("+", N, NatLit(1))),
    "powerful": Powerful(BinOp("+", N, NatLit(1))),
    "forall": ForAll("n", Eq(N, N)),
    "forall_prime": ForAll("n", Prime(N)),
    "exists_powerful": Exists("n", Powerful(BinOp("+", N, NatLit(1)))),
    "and": And(Eq(N, NatLit(1)), Eq(M, NatLit(2))),
    "or": Or(Lt(N, M), Eq(BinOp("+", N, M), NatLit(0))),
    "nested_and_or": And(Or(Eq(N, NatLit(1)), Eq(M, NatLit(2))),
                         Eq(X, NatLit(3))),
    "implies": Implies(Eq(N, NatLit(1)), Eq(M, NatLit(2))),
    "not": Not(Eq(N, NatLit(1))),
    "sum": Eq(Sum("x", NatLit(0), N, BinOp("+", X, NatLit(1))), NatLit(9)),
    "sum_body_binop": Eq(BinOp("*", Sum("x", NatLit(0), N, X), NatLit(2)),
                         NatLit(4)),
}


class RoundTrip(unittest.TestCase):
    def _roundtrip(self, gen, parse) -> None:
        for name, ast in SAMPLES.items():
            with self.subTest(node=name):
                text = gen(ast)
                reparsed = parse(text)
                self.assertEqual(
                    canonical_string(ast), canonical_string(reparsed),
                    msg=f"round-trip drift for {name}: {text!r}")

    def test_lean_roundtrip(self) -> None:
        self._roundtrip(to_lean, parse_lean)

    def test_latex_roundtrip(self) -> None:
        self._roundtrip(to_latex, parse_latex)

    def test_nl_roundtrip(self) -> None:
        self._roundtrip(to_natural_language, parse_natural_language)


class GeneratedFormsAccepted(unittest.TestCase):
    """The exact strings the generators emit must parse (F-H652 core)."""

    def test_latex_powerful(self) -> None:
        self.assertEqual(
            canonical_string(Powerful(N)),
            canonical_string(parse_latex(to_latex(Powerful(N)))))

    def test_nl_powerful(self) -> None:
        self.assertEqual(
            canonical_string(Powerful(N)),
            canonical_string(parse_natural_language(to_natural_language(Powerful(N)))))

    def test_nl_parenthesised_and(self) -> None:
        ast = And(Eq(N, NatLit(1)), Eq(M, NatLit(2)))
        self.assertEqual(canonical_string(ast),
                         canonical_string(parse_natural_language(to_natural_language(ast))))

    def test_nl_parenthesised_or(self) -> None:
        ast = Or(Lt(N, M), Eq(N, NatLit(0)))
        self.assertEqual(canonical_string(ast),
                         canonical_string(parse_natural_language(to_natural_language(ast))))


class AmbiguityStillRejected(unittest.TestCase):
    """F-H652 must not open the door to unparenthesised English connectives."""

    def test_unparenthesised_and_still_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_natural_language("n is prime and m is prime")

    def test_unparenthesised_or_still_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_natural_language("n = 1 or m = 2")

    def test_bare_connective_between_relations_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_natural_language("(n = 1) and m = 2 and (n = 3)")

    def test_powerful_mid_sentence_rejected(self) -> None:
        with self.assertRaises(ValueError):
            parse_natural_language("n is powerful implies n = 1")


if __name__ == "__main__":
    unittest.main()
