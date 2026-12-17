"""Seeded fuzz for the documented Lean-statement subset (round-trip properties).

Property: parse_lean -> to_lean -> parse_lean is a fixpoint, and the AST
survives JSON serialization. Inputs are generated, never guessed at runtime.
"""
import json
import random
import unittest

from hcsmath.ast_nodes import from_json, to_json
from hcsmath.translator import parse_lean, to_lean

_VARS = ["n", "m", "i"]
_CONSTANTS = ["0", "1", "2", "3", "5", "10"]


def _expr(rng: random.Random, depth: int = 0) -> str:
    choices = ["var", "const"] if depth >= 2 else ["var", "const", "bin", "sum"]
    kind = rng.choice(choices)
    if kind == "var":
        return rng.choice(_VARS)
    if kind == "const":
        return rng.choice(_CONSTANTS)
    if kind == "bin":
        op = rng.choice(["+", "-", "*", "^"])
        left = _expr(rng, depth + 1)
        right = _expr(rng, depth + 1)
        return f"({left} {op} {right})"
    var = rng.choice(_VARS)
    lo = rng.choice(["0", "1", "2"])
    hi = rng.choice(["3", "5", "n", "m"])
    body = rng.choice([var, f"{var}*2", f"{var}^2", "1"])
    return f"(sum {var} = {lo} to {hi}, {body})"


def _stmt(rng: random.Random, depth: int = 0) -> str:
    choices = ["rel", "pred"] if depth >= 2 else ["rel", "pred", "quant", "not", "bin"]
    kind = rng.choice(choices)
    if kind == "rel":
        left, right = _expr(rng), _expr(rng)
        return f"{left} {rng.choice(['=', '<=', '<', '>=', '>', '|'])} {right}"
    if kind == "pred":
        pred = rng.choice(["Prime", "Powerful"])
        return f"{pred}({_expr(rng)})"
    if kind == "quant":
        q = rng.choice(["forall", "exists"])
        var = rng.choice(_VARS)
        return f"{q} {var} : Nat, {_stmt(rng, depth + 1)}"
    if kind == "not":
        return f"not {_stmt(rng, depth + 1)}"
    op = rng.choice(["and", "or", "->"])
    return f"({_stmt(rng, depth + 1)}) {op} ({_stmt(rng, depth + 1)})"


class FuzzRoundTripTests(unittest.TestCase):
    def test_parse_print_parse_fixpoint(self) -> None:
        rng = random.Random(0xC0FFEE)
        for _ in range(400):
            text = _stmt(rng)
            ast = parse_lean(text)
            printed = to_lean(ast)
            self.assertEqual(to_lean(parse_lean(printed)), printed, msg=text)
            # Auditor A14-6: AST equality, not only printed fixpoint
            # (printing must not silently lose node information).
            self.assertEqual(parse_lean(printed), ast, msg=text)

    def test_json_roundtrip_is_stable(self) -> None:
        rng = random.Random(0xF00D)
        for _ in range(300):
            ast = parse_lean(_stmt(rng))
            self.assertEqual(from_json(to_json(ast)), ast)

    def test_seeded_inputs_are_accepted(self) -> None:
        rng = random.Random(1234)
        for _ in range(200):
            parse_lean(_stmt(rng))  # must not raise


if __name__ == "__main__":
    unittest.main()