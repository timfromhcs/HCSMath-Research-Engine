"""Statement mutations for gate testing (plan §6/§8).

Produces one-mutation variants of an AST — operator swaps, quantifier
swaps, literal bumps, operand swaps, negation insert/remove. The test
suite asserts every mutant is *caught* by at least one independent gate:
fidelity hash mismatch, audit findings, DB hash guard, or a bounded
counterexample. A mutant that slips through all gates fails CI.
Mutants are test inputs, never claims about the original statement.
"""
from __future__ import annotations

from dataclasses import fields, replace

from .ast_nodes import (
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
    Node,
    Not,
    Or,
    Powerful,
    Prime,
    Var,
)

_SWAPS = [
    (Lt, lambda n: Le(n.left, n.right), "Lt->Le"),
    (Le, lambda n: Lt(n.left, n.right), "Le->Lt"),
    (And, lambda n: Or(n.left, n.right), "And->Or"),
    (Or, lambda n: And(n.left, n.right), "Or->And"),
    (ForAll, lambda n: Exists(n.var, n.body, n.domain), "ForAll->Exists"),
    (Exists, lambda n: ForAll(n.var, n.body, n.domain), "Exists->ForAll"),
    (Eq, lambda n: Eq(n.right, n.left), "Eq-operands-swap"),
    (BinOp, lambda n: BinOp("*" if n.op == "+" else "+", n.left, n.right),
     "BinOp-swap"),
    (Not, lambda n: n.body, "Not-remove"),
    (Divides, lambda n: Divides(n.right, n.left), "Divides-operands-swap"),
    (Implies, lambda n: Implies(n.right, n.left), "Implies-operands-swap"),
    (Prime, lambda n: Prime(BinOp("+", n.expr, NatLit(1))), "Prime-arg+1"),
    (Powerful, lambda n: Powerful(BinOp("+", n.expr, NatLit(1))), "Powerful-arg+1"),
    (Var, lambda n: Var(n.name + "_mut"), "Var-rename"),
    (ForAll, lambda n: ForAll(n.var, n.body,
                              "Int" if n.domain == "Nat" else "Nat"),
     "ForAll-domain-change"),
    (Exists, lambda n: Exists(n.var, n.body,
                              "Int" if n.domain == "Nat" else "Nat"),
     "Exists-domain-change"),
]


def _children(node) -> list:
    return [getattr(node, f.name) for f in fields(node)
            if isinstance(getattr(node, f.name), object)
            and hasattr(getattr(node, f.name), "__dataclass_fields__")]


def _rebuild(node, new_children: list):
    names = [f.name for f in fields(node)
             if hasattr(getattr(node, f.name), "__dataclass_fields__")]
    return replace(node, **dict(zip(names, new_children, strict=True)))


def mutate(node: Node) -> list[tuple[str, Node]]:
    """All single-point mutants of ``node`` as (label, mutated_tree)."""
    out: list[tuple[str, Node]] = []
    for cls, fn, label in _SWAPS:
        if isinstance(node, cls):
            try:
                out.append((label, fn(node)))
            except Exception:
                pass
    if isinstance(node, NatLit):
        out.append(("NatLit+1", NatLit(node.value + 1)))
    # negation insertion at this node (statement-position heuristic:
    # only for statement-like nodes, i.e. not literals/vars/expressions)
    if isinstance(node, (Eq, Le, Lt, And, Or, ForAll, Exists, Not,
                              Divides, Prime, Powerful, Implies)):
        if not isinstance(node, Not):
            out.append(("Not-insert", Not(node)))
    # recurse into child nodes, one mutation at a time
    children = _children(node)
    for i, child in enumerate(children):
        for label, mutated_child in mutate(child):
            new_children = children[:i] + [mutated_child] + children[i + 1:]
            out.append((label, _rebuild(node, new_children)))
    # Identity mutants (e.g. Eq-operands-swap on symmetric "n = n") are
    # not mutations: same AST, same hash, no gate can or should catch them.
    return [(label, m) for label, m in out if m != node]
