"""Optional Z3 backend for counterexample search (plan §6, ADR-001).

Z3 is a *proposer*: if it returns a model, the assignment is
re-evaluated with the independent Python evaluator
(``counterexample.evaluate``) before anything is reported as a
counterexample. If Z3 proves UNSAT for the negation within the bound,
the result is ``none_within_bound`` — never "true". Unsupported
constructs (``Prime``, nested quantifiers, ``Sum``) and timeouts fail
closed to ``unknown``. Requires the optional ``z3-solver`` package
(requirements-dev.txt); the stdlib engine works without it.
"""
from __future__ import annotations

from dataclasses import dataclass

from .ast_nodes import (
    And,
    BinOp,
    Divides,
    Eq,
    Exists,
    ForAll,
    Implies,
    IntLit,
    Le,
    Lt,
    NatLit,
    Node,
    Not,
    Or,
    Powerful,
    Prime,
    Sum,
    Var,
    check_ast_limits,
    validate_ast_positions,
)
from .counterexample import evaluate

MAX_BOUND = 1000
MAX_TIMEOUT_MS = 60000
MAX_LITERAL_EXPONENT = 32


@dataclass
class Z3Result:
    status: str  # counterexample_found | none_within_bound | unknown
    bound: int
    counterexample: dict[str, int] | None = None
    reason: str = ""


def _import_z3():
    try:
        import z3
        return z3
    except ImportError as e:  # pragma: no cover - exercised via skip guards
        raise ImportError("z3-solver is not installed (optional dependency)") from e


def _encode(z3, node, env: dict, bound: int, bound_vars: set):
    """Encode an AST node as a Z3 formula over Int variables in 0..bound."""
    if isinstance(node, Var):
        if node.name not in env:
            v = z3.Int(node.name)
            env[node.name] = v
            bound_vars.add(node.name)
        return env[node.name]
    if isinstance(node, (NatLit, IntLit)):
        return z3.IntVal(node.value)
    if isinstance(node, BinOp):
        if node.op == "^":
            if not isinstance(node.right, (NatLit, IntLit)) or not (
                0 <= node.right.value <= MAX_LITERAL_EXPONENT
            ):
                raise ValueError(f"Z3 exponent must be a literal in 0..{MAX_LITERAL_EXPONENT}")
            base = _encode(z3, node.left, env, bound, bound_vars)
            result = z3.IntVal(1)
            for _ in range(node.right.value):
                result = result * base
            return result
        a = _encode(z3, node.left, env, bound, bound_vars)
        b = _encode(z3, node.right, env, bound, bound_vars)
        if node.op == "+":
            return a + b
        if node.op == "*":
            return a * b
        if node.op == "-":  # Nat truncated subtraction, not Int subtraction
            return z3.If(a >= b, a - b, 0)
    if isinstance(node, Eq):
        return _encode(z3, node.left, env, bound, bound_vars) == \
            _encode(z3, node.right, env, bound, bound_vars)
    if isinstance(node, Le):
        return _encode(z3, node.left, env, bound, bound_vars) <= \
            _encode(z3, node.right, env, bound, bound_vars)
    if isinstance(node, Lt):
        return _encode(z3, node.left, env, bound, bound_vars) < \
            _encode(z3, node.right, env, bound, bound_vars)
    if isinstance(node, Divides):
        a = _encode(z3, node.left, env, bound, bound_vars)
        b = _encode(z3, node.right, env, bound, bound_vars)
        # Lean Nat semantics: 0 | 0 holds, 0 | b>0 does not (see counterexample.py)
        return z3.If(a == 0, b == 0, b % a == 0)
    if isinstance(node, And):
        return z3.And(_encode(z3, node.left, env, bound, bound_vars),
                      _encode(z3, node.right, env, bound, bound_vars))
    if isinstance(node, Or):
        return z3.Or(_encode(z3, node.left, env, bound, bound_vars),
                     _encode(z3, node.right, env, bound, bound_vars))
    if isinstance(node, Implies):
        return z3.Implies(_encode(z3, node.left, env, bound, bound_vars),
                          _encode(z3, node.right, env, bound, bound_vars))
    if isinstance(node, Not):
        return z3.Not(_encode(z3, node.body, env, bound, bound_vars))
    raise ValueError(f"unsupported node for Z3 backend: {type(node).__name__}")


def _check_supported(node: Node, top_forall_var: str | None = None) -> None:
    if isinstance(node, (Prime, Powerful, Sum)):
        raise ValueError(f"unsupported node for Z3 backend: {type(node).__name__}")
    if isinstance(node, (ForAll, Exists)) and node.var != top_forall_var:
        raise ValueError("nested quantifiers unsupported by Z3 backend")
    for child in (getattr(node, "left", None), getattr(node, "right", None),
                  getattr(node, "body", None), getattr(node, "expr", None),
                  getattr(node, "lower", None), getattr(node, "upper", None)):
        if child is not None and hasattr(child, "__dataclass_fields__"):
            _check_supported(child, top_forall_var)


def z3_counterexample_search(stmt: Node, bound: int = 50, seed: int = 0,
                             timeout_ms: int = 10000) -> Z3Result:
    """Search for a falsifying assignment in 0..bound via Z3.

    Top-level ``ForAll`` is handled as its negation (exists a falsifying
    value in range); other top-level statements treat free variables as
    the search space. Every returned model is re-verified with
    ``counterexample.evaluate``.
    """
    z3 = _import_z3()
    if bound < 0 or bound > MAX_BOUND:
        raise ValueError(f"bound must be 0..{MAX_BOUND}")
    if type(timeout_ms) is not int or not 1 <= timeout_ms <= MAX_TIMEOUT_MS:
        raise ValueError(f"timeout_ms must be an integer in 1..{MAX_TIMEOUT_MS}")
    # F-H658: the Z3 path must apply the same fail-closed guards as the Python
    # engine. Without them an expression root (Var/BinOp/NatLit) reached
    # z3.Not(formula) as an Int term, and Prop-in-expression positions were
    # never validated, so a nonsense "counterexample" could be produced.
    check_ast_limits(stmt)
    validate_ast_positions(stmt)
    _STATEMENT_TYPES = (Eq, Le, Lt, Divides, Prime, Powerful, ForAll, Exists,
                        Implies, And, Or, Not)
    if not isinstance(stmt, _STATEMENT_TYPES):
        raise ValueError(
            "z3_counterexample_search expects a statement root, got "
            f"{type(stmt).__name__}")
    target, top_var = stmt, None
    if isinstance(stmt, ForAll):
        target, top_var = stmt.body, stmt.var
    _check_supported(target, top_var)
    env: dict[str, object] = {}
    bound_vars: set[str] = set()
    formula = _encode(z3, target, env, bound, bound_vars)
    solver = z3.Solver()
    solver.set("timeout", timeout_ms)
    try:
        solver.set("random_seed", int(seed))
    except Exception:
        pass
    for name, var in env.items():
        if name in bound_vars:
            solver.add(var >= 0, var <= bound)
    solver.add(z3.Not(formula))
    result = solver.check()
    if result == z3.unsat:
        return Z3Result("none_within_bound", bound, None,
                        "Z3 UNSAT for negation within bound (not a proof)")
    if result != z3.sat:
        return Z3Result("unknown", bound, None,
                        f"Z3 returned {result} (timeout/unknown)")
    model = solver.model()
    assignment: dict[str, int] = {}
    for name in sorted(bound_vars):
        val = model.eval(env[name], model_completion=True)
        try:
            assignment[name] = val.as_long()
        except Exception:
            return Z3Result("unknown", bound, None,
                            f"model value for {name} is not an integer: {val}")
    # Recompute with the independent evaluator — never trust the model.
    try:
        falsifies = not evaluate(target, assignment, bound)
    except Exception as e:
        return Z3Result("unknown", bound, None, f"re-evaluation failed: {e}")
    if not falsifies:
        return Z3Result("unknown", bound, None,
                        "Z3 model did not falsify under independent re-evaluation")
    return Z3Result("counterexample_found", bound, assignment,
                    "model re-verified with counterexample.evaluate")
