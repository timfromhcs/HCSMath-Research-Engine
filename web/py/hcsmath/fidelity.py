"""Statement-fidelity check: does a Lean statement string still say
exactly what the original AST said? Re-parses the Lean subset and compares
canonical hashes; any alteration (operator, quantifier, bound, literal...)
is reported. A passing check means syntactic fidelity only -- it does not
mean the statement is true or proved."""
from __future__ import annotations

from dataclasses import dataclass, field

from .ast_nodes import Node, canonical_string, proposition_hash, to_dict
from .translator import parse_lean


@dataclass
class FidelityReport:
    ok: bool
    original_hash: str
    lean_hash: str | None
    differences: list[str] = field(default_factory=list)
    error: str | None = None

def _diff(a, b, path: str, out: list[str]) -> None:
    if type(a) is not type(b):
        out.append(f"{path}: node type {type(a).__name__} != {type(b).__name__}")
        return
    da, db = to_dict(a), to_dict(b)
    for k in sorted(set(da) | set(db)):
        if k == "type":
            continue
        va, vb = da.get(k), db.get(k)
        if isinstance(va, dict) and isinstance(vb, dict):
            from .ast_nodes import from_dict
            _diff(from_dict(va), from_dict(vb), f"{path}.{k}", out)
        elif va != vb:
            out.append(f"{path}.{k}: {va!r} != {vb!r}")

def check_fidelity(original: Node, lean_statement: str) -> FidelityReport:
    orig_hash = proposition_hash(original)
    try:
        reparsed = parse_lean(lean_statement)
    except ValueError as e:
        return FidelityReport(False, orig_hash, None,
                              ["Lean statement not in supported subset"], str(e))
    lean_hash = proposition_hash(reparsed)
    if lean_hash == orig_hash and canonical_string(reparsed) == canonical_string(original):
        return FidelityReport(True, orig_hash, lean_hash)
    diffs: list[str] = []
    _diff(original, reparsed, "$", diffs)
    return FidelityReport(False, orig_hash, lean_hash, diffs or ["canonical form differs"])
