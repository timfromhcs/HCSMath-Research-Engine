"""Bounded brute-force counterexample search over finite Nat ranges.

Finding no counterexample within the bound is NOT a proof; results are
labelled ``none_within_bound`` accordingly. Semantics match Lean ``Nat``:
subtraction is truncated (``a - b = max(0, a-b)``), ``a | b`` is
``exists k, b = a * k`` (so ``0 | 0`` holds, ``0 | b>0`` does not).
Quantifiers inside a statement are evaluated over the same bound.
"""
from __future__ import annotations
import itertools, math
from dataclasses import dataclass, field
from .ast_nodes import (And, BinOp, Divides, Eq, Exists, ForAll, Implies,
                        IntLit, Le, Lt, NatLit, Node, Not, Or, Powerful, Prime, Sum, Var,
                        free_variables)

@dataclass
class CounterexampleResult:
    status: str  # counterexample_found | none_within_bound
    bound: int
    counterexample: dict[str, int] | None = None
    checked: int = 0
    note: str = field(default="Bounded search only; absence of a counterexample "
                              "within the bound is not a proof.")

def _is_prime(n: int) -> bool:
    if n < 2: return False
    return all(n % d for d in range(2, math.isqrt(n) + 1))

def _is_powerful(n: int) -> bool:
    """Nat.Powerful n: every prime p with p | n satisfies p*p | n.
    n in {0, 1} vacuously true (no prime divisor obstruction)."""
    if n < 2: return True
    m = n
    p = 2
    while p * p <= m:
        if m % p == 0:
            exp = 0
            while m % p == 0:
                m //= p; exp += 1
            if exp < 2: return False
        p += 1 if p == 2 else 2
    # Any remainder m > 1 is a prime factor with exponent exactly 1.
    return m == 1

def evaluate(node: Node, env: dict[str, int], bound: int = 100) -> bool | int:
    if isinstance(node, Var):
        if node.name not in env:
            raise ValueError(f"unbound variable {node.name!r}")
        return env[node.name]
    if isinstance(node, (NatLit, IntLit)): return node.value
    if isinstance(node, BinOp):
        a, b = evaluate(node.left, env, bound), evaluate(node.right, env, bound)
        return {"+" : a + b, "*": a * b, "^": a ** b, "-": max(0, a - b)}[node.op]
    if isinstance(node, Sum):
        lo = int(evaluate(node.lower, env, bound))
        hi = int(evaluate(node.upper, env, bound))
        if hi - lo > 100_000:
            raise ValueError("sum range too large for bounded evaluation "
                             f"({hi - lo + 1} terms > 100001)")
        return sum(int(evaluate(node.body, {**env, node.var: v}, bound))
                   for v in range(lo, hi + 1))
    if isinstance(node, Eq): return evaluate(node.left, env, bound) == evaluate(node.right, env, bound)
    if isinstance(node, Le): return evaluate(node.left, env, bound) <= evaluate(node.right, env, bound)
    if isinstance(node, Lt): return evaluate(node.left, env, bound) < evaluate(node.right, env, bound)
    if isinstance(node, Divides):
        a, b = evaluate(node.left, env, bound), evaluate(node.right, env, bound)
        return b == 0 if a == 0 else b % a == 0
    if isinstance(node, Prime): return _is_prime(int(evaluate(node.expr, env, bound)))
    if isinstance(node, Powerful): return _is_powerful(int(evaluate(node.expr, env, bound)))
    if isinstance(node, ForAll):
        return all(evaluate(node.body, {**env, node.var: v}, bound)
                   for v in range(bound + 1))
    if isinstance(node, Exists):
        return any(evaluate(node.body, {**env, node.var: v}, bound)
                   for v in range(bound + 1))
    if isinstance(node, Implies):
        return (not evaluate(node.left, env, bound)) or bool(evaluate(node.right, env, bound))
    if isinstance(node, And):
        return bool(evaluate(node.left, env, bound)) and bool(evaluate(node.right, env, bound))
    if isinstance(node, Or):
        return bool(evaluate(node.left, env, bound)) or bool(evaluate(node.right, env, bound))
    if isinstance(node, Not): return not evaluate(node.body, env, bound)
    raise TypeError(f"unknown node: {node!r}")

def search_counterexample(stmt: Node, bound: int = 100) -> CounterexampleResult:
    """Search assignments (values 0..bound inclusive) to free variables --
    and, for a top-level ``forall``, to its bound variable -- that falsify
    the statement."""
    if bound < 0:
        raise ValueError("bound must be >= 0")
    target, names = stmt, sorted(free_variables(stmt))
    if isinstance(stmt, ForAll) and not names:
        target, names = stmt.body, [stmt.var]
    checked = 0
    for values in itertools.product(range(bound + 1), repeat=len(names)):
        env = dict(zip(names, values)); checked += 1
        if not evaluate(target, env, bound):
            return CounterexampleResult("counterexample_found", bound, env, checked)
    return CounterexampleResult("none_within_bound", bound, None, checked)
