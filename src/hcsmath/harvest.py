"""Statement harvester + triage (plan V12 section 8.1, Q-V12-14/15).

Reads *offline* statement fixtures (no network in a build), gives every record a
stable id and a snapshot hash, and classifies it into one of a closed set of
triage buckets so the loop only spends time on targets it can actually attack:

``finite_decidable``   no quantifier, or a quantifier bounded by a literal bound;
``bounded_quantifier`` ``forall x, x <= N -> ...`` (search/case analysis applies);
``refutable_by_search`` free variables in a relation (counterexample search);
``needs_mathlib``      the Lean source mentions Mathlib/imports beyond core;
``out_of_scope``       unparseable by the documented subset, or no proposition.

Nothing here proves anything: a bucket is a *routing decision*, not a status.
"""
from __future__ import annotations

import hashlib
import json
from collections.abc import Iterable
from dataclasses import dataclass
from pathlib import Path

from .ast_nodes import Exists, ForAll, Implies, Le, Lt, NatLit, Var, free_variables
from .translator import parse_lean

TRIAGE_BUCKETS = (
    "finite_decidable", "bounded_quantifier", "refutable_by_search",
    "needs_mathlib", "out_of_scope",
)


@dataclass(frozen=True)
class HarvestedStatement:
    id: str
    origin: str
    source_url: str
    date_checked: str
    proposition: str
    lean_source: str
    snapshot_hash: str

    @property
    def declaration(self) -> str:
        """Best-effort declaration name from the Lean source."""
        src = self.lean_source.strip()
        for kw in ("theorem", "lemma", "example"):
            if src.startswith(kw + " "):
                rest = src[len(kw) + 1:]
                name = rest.split(":", 1)[0].strip()
                return name or kw
        return ""


def _record_hash(record: dict) -> str:
    canonical = json.dumps(record, sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(canonical.encode("utf-8")).hexdigest()


def harvest_records(paths: Iterable[str | Path]) -> tuple[list[HarvestedStatement], list[str]]:
    """Load fixtures; return (statements, problems). Never fetches anything."""
    statements: list[HarvestedStatement] = []
    problems: list[str] = []
    for raw_path in paths:
        path = Path(raw_path)
        try:
            data = json.loads(path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as exc:
            problems.append(f"{path}: unreadable fixture: {exc}")
            continue
        records = data if isinstance(data, list) else [data]
        for index, record in enumerate(records):
            if not isinstance(record, dict):
                problems.append(f"{path}[{index}]: not an object")
                continue
            origin = str(record.get("origin") or record.get("repo") or "")
            proposition = str(record.get("proposition_text") or "")
            lean_source = str(record.get("lean_source")
                              or record.get("declaration") or "")
            url = str(record.get("source_url") or "")
            checked = str(record.get("date_checked") or "")
            digest = _record_hash(record)
            if not proposition and not lean_source:
                problems.append(f"{path}[{index}]: no statement text")
                continue
            statements.append(HarvestedStatement(
                id=f"{origin or path.stem}#{index}:{digest[:12]}",
                origin=origin, source_url=url, date_checked=checked,
                proposition=proposition, lean_source=lean_source,
                snapshot_hash=digest,
            ))
    return statements, problems


def _bounded_forall(node) -> bool:
    """``forall x, x <= N -> body`` or ``forall x, x < N -> body``."""
    if not isinstance(node, ForAll):
        return False
    body = node.body
    if not isinstance(body, Implies):
        return False
    if not isinstance(body.left, (Le, Lt)):
        return False
    ratio = body.left
    if not isinstance(ratio.left, Var) or ratio.left.name != node.var:
        return False
    return isinstance(ratio.right, NatLit)


def classify(statement: HarvestedStatement) -> str:
    """Route one statement into a triage bucket (closed set)."""
    if "import mathlib" in statement.lean_source.lower() or \
            "mathlib." in statement.lean_source.lower():
        return "needs_mathlib"
    text = statement.proposition.strip()
    if not text:
        return "out_of_scope"
    try:
        ast = parse_lean(text)
    except ValueError:
        return "out_of_scope"
    if isinstance(ast, (ForAll, Exists)):
        return "bounded_quantifier" if _bounded_forall(ast) else "refutable_by_search"
    if free_variables(ast):
        return "refutable_by_search"
    return "finite_decidable"


def triage(statements: Iterable[HarvestedStatement]) -> dict[str, list[str]]:
    """Bucket statements by triage class (ids only)."""
    buckets: dict[str, list[str]] = {name: [] for name in TRIAGE_BUCKETS}
    for stmt in statements:
        buckets[classify(stmt)].append(stmt.id)
    return buckets
