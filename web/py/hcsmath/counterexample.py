"""Bounded brute-force counterexample search over finite Nat ranges.

Finding no counterexample within the bound is NOT a proof; results are
labelled ``none_within_bound`` accordingly. Semantics match Lean ``Nat``:
subtraction is truncated (``a - b = max(0, a-b)``), ``a | b`` is
``exists k, b = a * k`` (so ``0 | 0`` holds, ``0 | b>0`` does not).
Quantifiers inside a statement are evaluated over the same bound.
"""
from __future__ import annotations

import itertools
import math
from dataclasses import dataclass, field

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
    free_variables,
    validate_ast_positions,
)


class EvaluationLimitError(ValueError):
    """Bounded-evaluation cap exceeded (auditor F-H14): a subclass of
    ValueError so existing ValueError handlers keep working, but
    callers can distinguish evaluation limits from parse errors."""


@dataclass
class CounterexampleResult:
    status: str  # counterexample_found | none_within_bound
    bound: int
    counterexample: dict[str, int] | None = None
    checked: int = 0
    note: str = field(default="Bounded search only; absence of a counterexample "
                              "within the bound is not a proof.")
    bound_coupling_warning: str | None = None  # F-H7, see _nested_quantifier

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


def _is_prime_count(n: int) -> tuple[bool, int]:
    """_is_prime plus the actual short-circuit iteration count (F-H18)."""
    if n < 2:
        return False, 0
    iters = 0
    for d in range(2, math.isqrt(n) + 1):
        iters += 1
        if n % d == 0:
            return False, iters
    return True, iters


def _is_powerful_count(n: int, limit: int | None = None) -> tuple[bool | None, int]:
    """Return the result and outer iterations, or None if the limit is reached.

    A missing limit preserves the exact, unrestricted calculation. Exhaustion
    never supplies a negative answer.
    """
    if limit is not None and limit < 0:
        raise ValueError("limit must be nonnegative")
    if n < 2:
        return True, 0
    iters = 0
    m = n
    p = 2
    while p * p <= m:
        if limit is not None and iters >= limit:
            return None, iters
        iters += 1
        if m % p == 0:
            exp = 0
            while m % p == 0:
                m //= p; exp += 1
            if exp < 2:
                return False, iters
        p += 1 if p == 2 else 2
    return m == 1, iters


def _contains_expensive(node, budget: list | None = None) -> bool:
    """True iff subtree contains ^ / Prime / Powerful (auditor F-H16).

    Iterative (no recursion on wide/deep bodies) and, when a budget is
    given, charges every visited node to it (auditor F-H28): the scan
    used to be full and uncharged on every large-range Sum evaluation,
    so short-circuit bodies made the scan the dominant, unbounded-by-
    budget work. Charging makes repeated scans hit the same total-work
    cap as evaluation itself.
    """
    visited = 0
    stack = [node]
    found = False
    while stack:
        cur = stack.pop()
        visited += 1
        if isinstance(cur, (Prime, Powerful)) or (
                isinstance(cur, BinOp) and cur.op == "^"):
            found = True
            break
        for attr in ("left", "right", "body", "expr", "lower", "upper"):
            child = getattr(cur, attr, None)
            if child is not None:
                stack.append(child)
    if budget is not None:
        _charge(budget, visited)
    return found


def _charge(budget: list, units: int = 1) -> None:
    """Auditor F-H17 (hunt21): global work budget — nested quantifiers,
    sums and repetition multiply per-operation costs; counting every
    evaluate() call (plus weighted expensive-op charges) bounds total
    work, not just single-operation size."""
    budget[0] -= units
    if budget[0] < 0:
        raise EvaluationLimitError(
            "evaluation work budget exceeded (total-work cap)")


# Auditor F-H18 (hunt22): Prime/Powerful charge by ACTUAL trial-division
# iterations in a separate budget (budget[1]); the global budget above keeps
# bounding eval count + ^/* (F-H17) unchanged. See research/FH18_FIX_DESIGN_2026-12-17.md.
PP_BUDGET = 150_000_000


def _charge_pp(budget: list, units: int) -> None:
    """Charge actual Prime/Powerful trial-iteration work to budget[1]."""
    while len(budget) < 2:
        budget.append(PP_BUDGET)
    budget[1] -= units
    if budget[1] < 0:
        raise EvaluationLimitError(
            "prime/powerful work budget exceeded (F-H18)")


def evaluate(node: Node, env: dict[str, int], bound: int = 100,
             _budget: list | None = None) -> bool | int:
    if _budget is None:
        _budget = [500_000, PP_BUDGET]
    elif len(_budget) == 1:
        _budget.append(PP_BUDGET)
    _charge(_budget)
    if isinstance(node, Var):
        if node.name not in env:
            raise ValueError(f"unbound variable {node.name!r}")
        return env[node.name]
    if isinstance(node, (NatLit, IntLit)): return node.value
    if isinstance(node, BinOp):
        a, b = evaluate(node.left, env, bound, _budget), evaluate(node.right, env, bound, _budget)
        if node.op == "^":
            # Auditor F-H15 (hunt19 e2): exponentiation was uncapped —
            # 9^9^9 hangs forever. Cap by estimated result bit-length.
            if b < 0 or b > 100_000 or (
                    abs(a) > 1 and b * max(1, abs(a).bit_length()) > 1_000_000):
                raise EvaluationLimitError(
                    "exponentiation too large for bounded evaluation")
            _charge(_budget, (b * max(1, abs(a).bit_length())) // 256 + 1)
            return a ** b
        if node.op == "*":
            # Auditor F-H16 (hunt20 f2): uncapped multiplication of
            # many large factors builds unbounded integers.
            if (isinstance(a, int) and isinstance(b, int)
                    and a.bit_length() + b.bit_length() > 1_000_000):
                raise EvaluationLimitError(
                    "multiplication result too large for bounded evaluation")
            if isinstance(a, int) and isinstance(b, int):
                _charge(_budget, (a.bit_length() + b.bit_length()) // 256 + 1)
            return a * b
        return {"+" : a + b, "-": max(0, a - b)}[node.op]
    if isinstance(node, Sum):
        lo = int(evaluate(node.lower, env, bound, _budget))
        hi = int(evaluate(node.upper, env, bound, _budget))
        if lo < 0 or hi < 0:
            # Auditor F-H24 (API-level JSON ASTs only; the parser
            # cannot produce negative bounds): Lean Nat Finset.Icc
            # has no negative bounds, so this is out of semantics.
            raise EvaluationLimitError(
                "negative sum bound (Nat Finset.Icc has no negatives)")
        if hi - lo > 100_000:
            # Auditor F-H15 (hunt19 e1): never interpolate the exact
            # term count — a huge bound (2^100000) would blow Python's
            # int->str digit limit inside the message and mistag the
            # cap as a parse error.
            raise EvaluationLimitError(
                "sum range too large for bounded evaluation "
                "(>100001 terms)")
        if hi - lo > 1_000 and _contains_expensive(node.body, _budget):
            # Auditor F-H16 (hunt20 f3): expensive body recomputed per
            # term is uncapped total work even when range passes.
            raise EvaluationLimitError(
                "sum body too expensive for bounded evaluation")
        # Auditor F-H22 (hunt23 n1): env copy per term costs O(|env|);
        # charge it so Sum range cannot amplify copy work for free.
        total = 0
        for v in range(lo, hi + 1):
            _charge(_budget, len(env) // 32 + 1)
            total += int(evaluate(node.body, {**env, node.var: v}, bound, _budget))
        return total
    if isinstance(node, Eq): return evaluate(node.left, env, bound, _budget) == evaluate(node.right, env, bound, _budget)
    if isinstance(node, Le): return evaluate(node.left, env, bound, _budget) <= evaluate(node.right, env, bound, _budget)
    if isinstance(node, Lt): return evaluate(node.left, env, bound, _budget) < evaluate(node.right, env, bound, _budget)
    if isinstance(node, Divides):
        a, b = evaluate(node.left, env, bound, _budget), evaluate(node.right, env, bound, _budget)
        return b == 0 if a == 0 else b % a == 0
    if isinstance(node, Prime):
        n = int(evaluate(node.expr, env, bound, _budget))
        # Auditor F-H16 (hunt20 f1): trial division to sqrt(n) is
        # infeasible for huge n; cap at 40 bits (~2^20 iterations).
        # Runner note: small factors are found fast, worst case
        # (prime near cap) is the hang this bound prevents.
        if n.bit_length() > 40:
            raise EvaluationLimitError(
                "primality input too large for bounded evaluation")
        _charge(_budget, min(2 ** (n.bit_length() // 2), 10_000_000) // 1000 + 1)
        ok, iters = _is_prime_count(n)
        _charge_pp(_budget, iters)
        return ok
    if isinstance(node, Powerful):
        n = int(evaluate(node.expr, env, bound, _budget))
        if n.bit_length() > 40:
            raise EvaluationLimitError(
                "powerful input too large for bounded evaluation")
        _charge(_budget, min(2 ** (n.bit_length() // 2), 10_000_000) // 1000 + 1)
        ok, iters = _is_powerful_count(n, limit=max(0, _budget[1]))
        # Charge one additional unit on exhaustion so the existing limit
        # exception reaches the caller instead of a Boolean result.
        _charge_pp(_budget, iters + int(ok is None))
        if ok is None:
            raise EvaluationLimitError("prime/powerful work budget exceeded (F-H18)")
        return ok
    if isinstance(node, ForAll):
        for v in range(bound + 1):
            _charge(_budget, len(env) // 32 + 1)  # F-H22 env-copy charge
            if not evaluate(node.body, {**env, node.var: v}, bound, _budget):
                return False
        return True
    if isinstance(node, Exists):
        for v in range(bound + 1):
            _charge(_budget, len(env) // 32 + 1)  # F-H22 env-copy charge
            if evaluate(node.body, {**env, node.var: v}, bound, _budget):
                return True
        return False
    if isinstance(node, Implies):
        return (not evaluate(node.left, env, bound, _budget)) or bool(evaluate(node.right, env, bound, _budget))
    if isinstance(node, And):
        return bool(evaluate(node.left, env, bound, _budget)) and bool(evaluate(node.right, env, bound, _budget))
    if isinstance(node, Or):
        return bool(evaluate(node.left, env, bound, _budget)) or bool(evaluate(node.right, env, bound, _budget))
    if isinstance(node, Not): return not evaluate(node.body, env, bound, _budget)
    raise TypeError(f"unknown node: {node!r}")

def _has_nested_quantifier(node, depth: int = 0) -> bool:
    """True if a ForAll/Exists occurs under another quantifier (F-H7):
    inner variables share the outer bound, which can manufacture
    spurious counterexamples or hide genuine inner witnesses."""
    if isinstance(node, (ForAll, Exists)):
        if depth >= 1:
            return True
        return _has_nested_quantifier(node.body, depth + 1)
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is not None and _has_nested_quantifier(child, depth):
            return True
    return False


def _exists_without_forall(node, under_forall: bool = False,
                           negative: bool = False) -> frozenset:
    """F-H8/F-H11: an Exists not enclosed by any ForAll has no searched
    outer variable, so witnesses above the bound are invisible.
    Positive position: a {} counterexample means 'no witness within
    bound', not falsity (F-H8). Negative position (under Not or an
    implication antecedent): the artefact direction reverses - the
    bounded evaluation can manufacture a spurious PASS (F-H11).
    Returns the frozenset of polarities present (auditor A13-2 /
    hunt15 target 4: both polarities must be named, no elif masking)."""
    if isinstance(node, Exists):
        # Auditor A14-1 (hunt16 t4): do not early-return — an inner
        # exists of the opposite polarity in the body must also be
        # named (collect-all within quantifier bodies too).
        own = frozenset() if under_forall else frozenset(
            {"neg" if negative else "pos"})
        return own | _exists_without_forall(node.body, under_forall, negative)
    if isinstance(node, ForAll):
        return _exists_without_forall(node.body, True, negative)
    if isinstance(node, Not):
        return _exists_without_forall(node.body, under_forall, not negative)
    if isinstance(node, Implies):
        return (_exists_without_forall(node.left, under_forall, not negative)
                | _exists_without_forall(node.right, under_forall, negative))
    found = frozenset()
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is None:
            continue
        found = found | _exists_without_forall(child, under_forall, negative)
    return found


def _forall_under_not(node, negative: bool = False) -> bool:
    """F-H9/F-H10: a ForAll in negative position (under Not, or in an
    Implies antecedent) evaluated over a bounded range can flip truth
    at the bound, manufacturing spurious counterexamples with no
    warning. Polarity flips at Not and at Implies.left."""
    if isinstance(node, ForAll):
        # Auditor A14-2 (hunt16 t5): do not early-return — an inner
        # negated forall in the body must also be named.
        return negative or _forall_under_not(node.body, negative)
    if isinstance(node, Not):
        return _forall_under_not(node.body, not negative)
    if isinstance(node, Implies):
        return (_forall_under_not(node.left, not negative)
                or _forall_under_not(node.right, negative))
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is not None and _forall_under_not(child, negative):
            return True
    return False


def _neg_exists_under_forall(node, under_forall: bool = False,
                             negative: bool = False) -> bool:
    """F-H12 (hunt17 t1/t1b): an Exists in NEGATIVE position enclosed
    by a ForAll. Its witnesses above the bound are invisible, so the
    negated exists evaluates true for bounded values — a spurious
    PASS direction generic F-H7 does not name. Positive exists under
    forall is F-H7's domain (spurious counterexample), not F-H12."""
    if isinstance(node, Exists):
        if under_forall and negative:
            return True
        return _neg_exists_under_forall(node.body, under_forall, negative)
    if isinstance(node, ForAll):
        return _neg_exists_under_forall(node.body, True, negative)
    if isinstance(node, Not):
        return _neg_exists_under_forall(node.body, under_forall, not negative)
    if isinstance(node, Implies):
        return (_neg_exists_under_forall(node.left, under_forall, not negative)
                or _neg_exists_under_forall(node.right, under_forall, negative))
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is not None and _neg_exists_under_forall(
                child, under_forall, negative):
            return True
    return False


def _pos_forall_under_forall(node, under_forall: bool = False,
                             negative: bool = False) -> bool:
    """F-H655: a ForAll in POSITIVE position enclosed by another positive
    ForAll. Truncation makes the inner forall *easier* to satisfy, so the risk
    is the opposite direction of the negated case: a spurious "none within
    bound" pass, because a witness above the bound falsifies the inner forall."""
    if isinstance(node, ForAll):
        if under_forall and not negative:
            return True
        return _pos_forall_under_forall(node.body, True, negative)
    if isinstance(node, Exists):
        return _pos_forall_under_forall(node.body, under_forall, negative)
    if isinstance(node, Not):
        return _pos_forall_under_forall(node.body, under_forall, not negative)
    if isinstance(node, Implies):
        return (_pos_forall_under_forall(node.left, under_forall, not negative)
                or _pos_forall_under_forall(node.right, under_forall, negative))
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is not None and _pos_forall_under_forall(
                child, under_forall, negative):
            return True
    return False


def _pos_forall_under_exists(node, under_exists: bool = False,
                             negative: bool = False) -> bool:
    """F-H13 (hunt18 t1/t1b/t1c): a ForAll in POSITIVE position enclosed
    by an Exists. The inner forall is evaluated only over 0..bound,
    so truncation can manufacture a witness for the outer exists — a
    spurious PASS direction neither F-H7 (counterexample wording) nor
    F-H8 ({}-counterexample wording) names. Negative forall under
    exists stays F-H9/F-H10's domain."""
    if isinstance(node, ForAll):
        if under_exists and not negative:
            return True
        return _pos_forall_under_exists(node.body, under_exists, negative)
    if isinstance(node, Exists):
        return _pos_forall_under_exists(node.body, True, negative)
    if isinstance(node, Not):
        return _pos_forall_under_exists(node.body, under_exists, not negative)
    if isinstance(node, Implies):
        return (_pos_forall_under_exists(node.left, under_exists, not negative)
                or _pos_forall_under_exists(node.right, under_exists, negative))
    for attr in ("left", "right", "body", "expr", "lower", "upper"):
        child = getattr(node, attr, None)
        if child is not None and _pos_forall_under_exists(
                child, under_exists, negative):
            return True
    return False


def search_counterexample(stmt: Node, bound: int = 100) -> CounterexampleResult:
    """Search assignments (values 0..bound inclusive) to free variables --
    and, for a top-level ``forall``, to its bound variable -- that falsify
    the statement."""
    # Auditor F-H27/F-H29: recursive evaluate/detectors would overflow
    # or do unbounded pre-scan work on deep/wide untrusted ASTs; fail
    # closed before any recursion, with the guard itself early-exiting
    # at the caps. F-H30: reject Prop-in-expression positions before
    # detectors/evaluate can coerce them into spurious results.
    check_ast_limits(stmt)
    validate_ast_positions(stmt)
    # F-H656: a valid *statement* root only. An expression root (Var/BinOp/
    # Sum/NatLit) used to be treated as a proposition by truthiness, so
    # `NatLit 0` "found a counterexample" and `x + 1` "had none within bound".
    _STATEMENT_TYPES = (Eq, Le, Lt, Divides, Prime, Powerful, ForAll, Exists,
                        Implies, And, Or, Not)
    if not isinstance(stmt, _STATEMENT_TYPES):
        raise ValueError(
            "search_counterexample expects a statement root, got "
            f"{type(stmt).__name__}")
    if bound < 0:
        raise ValueError("bound must be >= 0")
    target, names = stmt, sorted(free_variables(stmt))
    if isinstance(stmt, ForAll) and not names:
        target, names = stmt.body, [stmt.var]
    # Auditor A12-4: collect ALL applicable warnings (no elif masking);
    # downstream ingestion stays safe because warned => not "closed".
    _warnings: list[str] = []
    if _has_nested_quantifier(stmt):
        _warnings.append("nested quantifiers share the search bound: inner "
                         "witnesses above the bound are invisible and inner "
                         "ranges coupled to the bound can manufacture spurious "
                         "counterexamples (F-H7)")
    if _forall_under_not(stmt):
        _warnings.append("forall in negative position (under negation or an "
                         "implication antecedent) is bound-coupled: the inner "
                         "forall is evaluated only over 0..bound, so a bounded "
                         "counterexample can be a bound artefact, not a "
                         "falsification (F-H9/F-H10)")
    _pols = _exists_without_forall(stmt)
    # Auditor A13-2: append each polarity independently (collect-all
    # within the exists family too, not just across families).
    if "pos" in _pols:
        _warnings.append("top-level exists without an enclosing forall: "
                         "witnesses above the bound are invisible; an empty "
                         "{} counterexample means no witness within bound, "
                         "not falsity (F-H8)")
    if "neg" in _pols:
        _warnings.append("exists in negative position (under negation or "
                         "an implication antecedent) without an enclosing "
                         "forall: witnesses above the bound are invisible, "
                         "so a bounded pass can be a bound artefact, not "
                         "truth (F-H11)")
    if _neg_exists_under_forall(stmt):
        _warnings.append("negated exists under a forall (F-H12): inner "
                         "witnesses above the bound are invisible, so the "
                         "inner exists evaluates false and its negation "
                         "true within the bound — a bounded pass can be a "
                         "spurious pass, not truth")
    if _pos_forall_under_exists(stmt):
        _warnings.append("positive forall under an exists (F-H13): the "
                         "inner forall is evaluated only over 0..bound, so "
                         "truncation can manufacture a witness for the "
                         "outer exists — a bounded pass can be a spurious "
                         "pass, not truth")
    if _pos_forall_under_forall(stmt):
        _warnings.append("positive forall under a forall (F-H655): the inner "
                         "forall is evaluated only over 0..bound, so truncation "
                         "makes it easier to satisfy — 'none within bound' can "
                         "be a spurious pass (a witness above the bound "
                         "falsifies it)")
    warning = " | ".join(_warnings) if _warnings else None
    # Auditor F-H16 (hunt20 f4): cap total assignments (bound+1)^vars.
    total = 1
    for _ in range(len(names)):
        total *= bound + 1
        if total > 2_000_000:
            return CounterexampleResult(
                "evaluation_limit", bound, None, 0,
                note="search space too large for bounded evaluation "
                     "(>2000000 assignments)",
                bound_coupling_warning=warning)
    checked = 0
    _budget = [500_000, PP_BUDGET]  # F-H17 global + F-H18 sub-budget.
    # F-H657: an independent cap on the number of free variables, because the
    # assignment cap (bound+1)^vars degenerates to 1 at bound=0 and would build
    # an env with thousands of zero bindings.
    _MAX_FREE_VARS = 8
    if len(names) > _MAX_FREE_VARS:
        return CounterexampleResult(
            "evaluation_limit", bound, None, 0,
            note=f"too many free variables for bounded search "
                 f"({len(names)} > {_MAX_FREE_VARS})",
            bound_coupling_warning=warning)
    for values in itertools.product(range(bound + 1), repeat=len(names)):
        env = dict(zip(names, values, strict=True))
        try:
            falsified = not evaluate(target, env, bound, _budget)
        except EvaluationLimitError as e:
            # Auditor F-H15 (hunt19 s4): cap abort keeps warning +
            # progress instead of losing all search context.
            return CounterexampleResult(
                "evaluation_limit", bound, None, checked,
                note=f"Evaluation limit exceeded: {e}",
                bound_coupling_warning=warning)
        # F-H657: count only fully evaluated assignments, so `checked` is
        # comparable across statuses (a partially evaluated assignment is not
        # counted as checked).
        checked += 1
        if falsified:
            return CounterexampleResult("counterexample_found", bound, env,
                                        checked, bound_coupling_warning=warning)
    return CounterexampleResult("none_within_bound", bound, None, checked,
                                bound_coupling_warning=warning)
