"""F-H653 regression: generation must reject identifiers it cannot reparse.

Finding F-H653 (SHWTY hunt229, 2026-12-18): `_expr_str`/`_stmt_str` interpolated
`Var.name`, the binder variable and `s.domain` verbatim into the emitted
statement. A programmatically built or deserialised AST with `var="sum"`,
`var="forall"`, a spaced or dotted name, or a crafted domain could therefore
emit text that reparses as a *different* statement while the AST hash still
describes the original (statement-fidelity break, and in Lean also syntax
injection). Generation now fails closed.
"""

from __future__ import annotations

import unittest

from hcsmath.ast_nodes import Eq, Exists, ForAll, NatLit, Powerful, Sum, Var
from hcsmath.translator import (
    to_latex,
    to_lean,
    to_natural_language,
)

GENERATORS = (to_lean, to_latex, to_natural_language)


class InvalidIdentifiersRejected(unittest.TestCase):
    def test_reserved_words_rejected(self) -> None:
        for name in ("forall", "exists", "not", "and", "or", "sum", "Nat",
                     "Prime", "Powerful", "fun", "match"):
            ast = Eq(Var(name), NatLit(1))
            for gen in GENERATORS:
                with self.subTest(name=name, gen=gen.__name__):
                    with self.assertRaises(ValueError):
                        gen(ast)

    def test_dotted_and_spaced_names_rejected(self) -> None:
        for name in ("a.b", "a b", "a-b", "a$b", "a'b"):
            ast = Eq(Var(name), NatLit(1))
            for gen in GENERATORS:
                with self.subTest(name=name, gen=gen.__name__):
                    with self.assertRaises(ValueError):
                        gen(ast)

    def test_sum_variable_validated(self) -> None:
        ast = Eq(Sum("sum", NatLit(0), NatLit(3), NatLit(1)), NatLit(3))
        for gen in GENERATORS:
            with self.subTest(gen=gen.__name__):
                with self.assertRaises(ValueError):
                    gen(ast)

    def test_binder_variable_validated(self) -> None:
        ast = ForAll("forall", Eq(NatLit(1), NatLit(1)))
        for gen in GENERATORS:
            with self.subTest(gen=gen.__name__):
                with self.assertRaises(ValueError):
                    gen(ast)

    def test_unknown_domain_rejected(self) -> None:
        ast = Exists("n", Powerful(Var("n")), domain="Int")
        for gen in GENERATORS:
            with self.subTest(gen=gen.__name__):
                with self.assertRaises(ValueError):
                    gen(ast)

    def test_plain_identifiers_still_generate(self) -> None:
        ast = ForAll("n", Eq(Var("n"), NatLit(1)))
        self.assertIn("n", to_lean(ast))
        self.assertIn("n", to_latex(ast))
        self.assertIn("n", to_natural_language(ast))


if __name__ == "__main__":
    unittest.main()
