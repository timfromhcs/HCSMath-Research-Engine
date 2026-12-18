"""AST nodes for mathematical statements (documented subset, stdlib only).

Nodes are immutable dataclasses. ``canonical_string`` is a deterministic
S-expression form; ``proposition_hash`` is its SHA-256 hex digest. The hash
identifies a proposition syntactically -- it is not a proof of anything.
"""
from __future__ import annotations
import hashlib
import json
from dataclasses import dataclass
from typing import Any, Union

BIN_OPS = ("+", "*", "^", "-")

# Auditor F-H29 (hunt25/Q-H4): breadth/node-count cap alongside the
# depth cap. Depth alone left balanced trees unbounded (~524k nodes at
# depth 18, ~1.05M at depth 19), and the uncharged pre-scans
# (ast_depth/free_variables/detectors) scaled with breadth, so the
# evaluation work budget did not bound total work. 20k nodes keeps all
# pre-scans trivially bounded while staying far above any statement
# the documented subset produces in practice.
MAX_AST_NODES = 20_000
MAX_AST_DEPTH = 400

@dataclass(frozen=True)
class Var:
    name: str
    def __post_init__(self):
        if not self.name or not (self.name[0].isalpha() or self.name[0] == "_"):
            raise ValueError(f"invalid variable name: {self.name!r}")

@dataclass(frozen=True)
class NatLit:
    value: int
    def __post_init__(self):
        if not isinstance(self.value, int) or isinstance(self.value, bool) or self.value < 0:
            raise ValueError("NatLit value must be a non-negative int")

@dataclass(frozen=True)
class IntLit:
    value: int
    def __post_init__(self):
        if not isinstance(self.value, int) or isinstance(self.value, bool):
            raise ValueError("IntLit value must be an int")

@dataclass(frozen=True)
class BinOp:
    op: str
    left: "Expr"
    right: "Expr"
    def __post_init__(self):
        if self.op not in BIN_OPS:
            raise ValueError(f"unsupported BinOp: {self.op!r}")

@dataclass(frozen=True)
class Sum:
    """Bounded sum ``sum_{var=lower}^{upper} body`` (inclusive bounds).

    An expression node. ``var`` is bound in ``body`` only, not in the
    bounds. Empty range (lower > upper) is the empty sum; evaluation
    semantics live in ``counterexample.evaluate``.
    """
    var: str; lower: "Expr"; upper: "Expr"; body: "Expr"
    def __post_init__(self):
        if not self.var or not (self.var[0].isalpha() or self.var[0] == "_") \
                or not all(c.isalnum() or c == "_" for c in self.var):
            raise ValueError(f"invalid sum variable: {self.var!r}")

@dataclass(frozen=True)
class Eq:
    left: "Expr"; right: "Expr"
@dataclass(frozen=True)
class Le:
    left: "Expr"; right: "Expr"
@dataclass(frozen=True)
class Lt:
    left: "Expr"; right: "Expr"
@dataclass(frozen=True)
class Divides:
    left: "Expr"; right: "Expr"
@dataclass(frozen=True)
class Prime:
    expr: "Expr"
@dataclass(frozen=True)
class Powerful:
    """Mathlib ``Nat.Powerful``: every prime divisor p of n has p*p | n."""
    expr: "Expr"
@dataclass(frozen=True)
class ForAll:
    var: str; body: "Stmt"; domain: str = "Nat"
@dataclass(frozen=True)
class Exists:
    var: str; body: "Stmt"; domain: str = "Nat"
@dataclass(frozen=True)
class Implies:
    left: "Stmt"; right: "Stmt"
@dataclass(frozen=True)
class And:
    left: "Stmt"; right: "Stmt"
@dataclass(frozen=True)
class Or:
    left: "Stmt"; right: "Stmt"
@dataclass(frozen=True)
class Not:
    body: "Stmt"

Expr = Union[Var, NatLit, IntLit, BinOp, Sum]
Stmt = Union[Eq, Le, Lt, Divides, Prime, Powerful, ForAll, Exists, Implies, And, Or, Not]
Node = Union[Expr, Stmt]

_CLASSES = {c.__name__: c for c in
            (Var, NatLit, IntLit, BinOp, Sum, Eq, Le, Lt, Divides, Prime,
             Powerful, ForAll, Exists, Implies, And, Or, Not)}

def to_dict(node: Node) -> dict[str, Any]:
    t = type(node).__name__
    if isinstance(node, Var): return {"type": t, "name": node.name}
    if isinstance(node, (NatLit, IntLit)): return {"type": t, "value": node.value}
    if isinstance(node, BinOp):
        return {"type": t, "op": node.op, "left": to_dict(node.left), "right": to_dict(node.right)}
    if isinstance(node, (Eq, Le, Lt, Divides, Implies, And, Or)):
        return {"type": t, "left": to_dict(node.left), "right": to_dict(node.right)}
    if isinstance(node, Sum):
        return {"type": t, "var": node.var, "lower": to_dict(node.lower),
                "upper": to_dict(node.upper), "body": to_dict(node.body)}
    if isinstance(node, (Prime, Powerful)): return {"type": t, "expr": to_dict(node.expr)}
    if isinstance(node, (ForAll, Exists)):
        return {"type": t, "var": node.var, "domain": node.domain, "body": to_dict(node.body)}
    if isinstance(node, Not): return {"type": t, "body": to_dict(node.body)}
    raise TypeError(f"unknown node: {node!r}")

def _check_dict_depth(data: dict, limit: int = MAX_AST_DEPTH,
                      max_nodes: int = MAX_AST_NODES) -> None:
    """Iterative nesting + node-count pre-check for AST dicts.

    Auditor F-H27 (depth) and F-H29 (breadth): guards recursive
    ``from_dict``/``to_dict``-adjacent paths before any recursion
    happens, so deep or wide untrusted input raises a clean ValueError
    instead of an uncaught RecursionError or unbounded pre-scan work.
    Counting stops as soon as the cap is exceeded, so the check itself
    is bounded by the cap, not by the input size.
    """
    stack = [(data, 1)]
    count = 0
    while stack:
        cur, d = stack.pop()
        if d > limit:
            raise ValueError(f"AST nesting too deep (>{limit})")
        if not isinstance(cur, dict):
            continue
        count += 1
        if count > max_nodes:
            raise ValueError(f"AST too large (>{max_nodes} nodes)")
        for key in ("left", "right", "body", "expr", "lower", "upper"):
            child = cur.get(key)
            if isinstance(child, dict):
                stack.append((child, d + 1))


def from_dict(data: dict[str, Any]) -> Node:
    _check_dict_depth(data)
    node = _from_dict_checked(data)
    validate_ast_positions(node)
    return node


def _from_dict_checked(data: dict[str, Any]) -> Node:
    if not isinstance(data, dict) or data.get("type") not in _CLASSES:
        raise ValueError(f"invalid AST dict: {data!r}")
    t = data["type"]
    try:
        if t == "Var": return Var(data["name"])
        if t == "NatLit": return NatLit(data["value"])
        if t == "IntLit": return IntLit(data["value"])
        if t == "BinOp": return BinOp(data["op"], _from_dict_checked(data["left"]), _from_dict_checked(data["right"]))
        if t in ("Eq", "Le", "Lt", "Divides", "Implies", "And", "Or"):
            return _CLASSES[t](_from_dict_checked(data["left"]), _from_dict_checked(data["right"]))
        if t == "Sum":
            return Sum(data["var"], _from_dict_checked(data["lower"]),
                       _from_dict_checked(data["upper"]), _from_dict_checked(data["body"]))
        if t in ("Prime", "Powerful"): return _CLASSES[t](_from_dict_checked(data["expr"]))
        if t in ("ForAll", "Exists"):
            return _CLASSES[t](data["var"], _from_dict_checked(data["body"]), data.get("domain", "Nat"))
        if t == "Not": return Not(_from_dict_checked(data["body"]))
    except KeyError as e:
        raise ValueError(f"missing field {e} in AST dict {data!r}") from e
    except RecursionError as e:
        # Belt-and-braces: the pre-check should already have stopped this.
        raise ValueError("AST nesting too deep (>400)") from e
    raise ValueError(f"unsupported AST type {t!r}")  # pragma: no cover

def to_json(node: Node) -> str:
    return json.dumps(to_dict(node), sort_keys=True, separators=(",", ":"))

def from_json(text: str) -> Node:
    return from_dict(json.loads(text))

def canonical_string(node: Node) -> str:
    if isinstance(node, Var): return node.name
    if isinstance(node, NatLit): return f"(nat {node.value})"
    if isinstance(node, IntLit): return f"(int {node.value})"
    if isinstance(node, BinOp):
        return f"({node.op} {canonical_string(node.left)} {canonical_string(node.right)})"
    sym = {Eq: "=", Le: "<=", Lt: "<", Divides: "|", Implies: "->", And: "and", Or: "or"}
    if type(node) in sym:
        return f"({sym[type(node)]} {canonical_string(node.left)} {canonical_string(node.right)})"
    if isinstance(node, Sum):
        return (f"(sum {node.var} {canonical_string(node.lower)} "
                f"{canonical_string(node.upper)} {canonical_string(node.body)})")
    if isinstance(node, Prime): return f"(prime {canonical_string(node.expr)})"
    if isinstance(node, Powerful): return f"(powerful {canonical_string(node.expr)})"
    if isinstance(node, ForAll):
        return f"(forall {node.var}:{node.domain} {canonical_string(node.body)})"
    if isinstance(node, Exists):
        return f"(exists {node.var}:{node.domain} {canonical_string(node.body)})"
    if isinstance(node, Not): return f"(not {canonical_string(node.body)})"
    raise TypeError(f"unknown node: {node!r}")

def proposition_hash(node: Node) -> str:
    return hashlib.sha256(canonical_string(node).encode("utf-8")).hexdigest()

def free_variables(node: Node, bound: frozenset = frozenset()) -> set[str]:
    # Auditor F-H23 (hunt23 o1): iterative traversal — the recursive
    # version overflowed on left-deep chains (depth 1000+) and its
    # per-level set unions were O(N^2) in distinct variables.
    out: set[str] = set()
    stack = [(node, bound)]
    while stack:
        cur, bnd = stack.pop()
        if isinstance(cur, Var):
            if cur.name not in bnd:
                out.add(cur.name)
        elif isinstance(cur, (NatLit, IntLit)):
            pass
        elif isinstance(cur, BinOp) or isinstance(
                cur, (Eq, Le, Lt, Divides, Implies, And, Or)):
            stack.append((cur.left, bnd))
            stack.append((cur.right, bnd))
        elif isinstance(cur, Sum):
            stack.append((cur.lower, bnd))
            stack.append((cur.upper, bnd))
            stack.append((cur.body, bnd | {cur.var}))
        elif isinstance(cur, (Prime, Powerful)):
            stack.append((cur.expr, bnd))
        elif isinstance(cur, (ForAll, Exists)):
            stack.append((cur.body, bnd | {cur.var}))
        elif isinstance(cur, Not):
            stack.append((cur.body, bnd))
        else:
            raise TypeError(f"unknown node: {cur!r}")
    return out


def ast_depth(node: Node) -> int:
    """Iterative AST depth (auditor F-H23): deepest nesting level."""
    best = 0
    stack = [(node, 1)]
    while stack:
        cur, d = stack.pop()
        best = max(best, d)
        for attr in ("left", "right", "body", "expr", "lower", "upper"):
            child = getattr(cur, attr, None)
            if child is not None:
                stack.append((child, d + 1))
    return best

_EXPR_CLASSES = (Var, NatLit, IntLit, BinOp, Sum)
_STMT_CLASSES = (Eq, Le, Lt, Divides, Prime, Powerful, ForAll, Exists,
                 Implies, And, Or, Not)
# Child positions by node class: (attribute, expected kind).
_CHILD_KINDS = {
    BinOp: (("left", "expr"), ("right", "expr")),
    Sum: (("lower", "expr"), ("upper", "expr"), ("body", "expr")),
    Eq: (("left", "expr"), ("right", "expr")),
    Le: (("left", "expr"), ("right", "expr")),
    Lt: (("left", "expr"), ("right", "expr")),
    Divides: (("left", "expr"), ("right", "expr")),
    Prime: (("expr", "expr"),),
    Powerful: (("expr", "expr"),),
    ForAll: (("body", "stmt"),),
    Exists: (("body", "stmt"),),
    Implies: (("left", "stmt"), ("right", "stmt")),
    And: (("left", "stmt"), ("right", "stmt")),
    Or: (("left", "stmt"), ("right", "stmt")),
    Not: (("body", "stmt"),),
}


def validate_ast_positions(node: Node) -> None:
    """Reject Prop/statement nodes in expression positions and vice
    versa (auditor F-H30, hunt25/Q-H4).

    ``Eq(ForAll(y, y<=10), 0)`` used to evaluate via bool/int coercion
    and manufacture an unwarned spurious counterexample; a Sum body
    holding an Exists/Or likewise produced spurious passes. The
    parser cannot build such trees, but ``from_dict``/direct API
    construction could. Iterative, so it is safe on capped trees;
    callers run the depth/node caps first. The root itself may be an
    expression or a statement; only child positions are checked.
    """
    stack = [node]
    while stack:
        cur = stack.pop()
        for attr, kind in _CHILD_KINDS.get(type(cur), ()):
            child = getattr(cur, attr)
            ok = isinstance(child, _EXPR_CLASSES if kind == "expr"
                            else _STMT_CLASSES)
            if not ok:
                raise ValueError(
                    f"invalid AST position: {type(child).__name__} in "
                    f"{type(cur).__name__}.{attr}, expected "
                    f"{'expression' if kind == 'expr' else 'statement'} "
                    f"(F-H30)")
            stack.append(child)


def count_nodes(node: Node, limit: int = MAX_AST_NODES) -> int:
    """Iterative node count, stopping early above ``limit`` (F-H29)."""
    count = 0
    stack = [node]
    while stack:
        cur = stack.pop()
        count += 1
        if count > limit:
            return count
        for attr in ("left", "right", "body", "expr", "lower", "upper"):
            child = getattr(cur, attr, None)
            if child is not None:
                stack.append(child)
    return count


def check_ast_limits(node: Node, max_depth: int = MAX_AST_DEPTH,
                     max_nodes: int = MAX_AST_NODES) -> None:
    """Single iterative depth+node-count guard (F-H27/F-H29).

    Raises a clean ValueError as soon as either cap is exceeded, so
    the guard's own work is bounded by the caps even on adversarial
    breadth/depth, unlike a full ``ast_depth`` traversal first.
    """
    count = 0
    stack = [(node, 1)]
    while stack:
        cur, d = stack.pop()
        if d > max_depth:
            raise ValueError(f"AST nesting too deep (>{max_depth})")
        count += 1
        if count > max_nodes:
            raise ValueError(f"AST too large (>{max_nodes} nodes)")
        for attr in ("left", "right", "body", "expr", "lower", "upper"):
            child = getattr(cur, attr, None)
            if child is not None:
                stack.append((child, d + 1))

