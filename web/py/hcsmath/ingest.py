"""Read-only statement ingestion for external Lean 4 problem corpora.

Supports ``formal-conjectures``, ``SorryDB`` task payloads, and
``Compfiles``-style declarations. Ingestion NEVER marks anything
``formally_verified`` — every ingested target enters as ``conjecture``
with a verbatim source URL, check date, and SHA-256 hash.
"""
from __future__ import annotations

import hashlib
from dataclasses import asdict, dataclass

from .ast_nodes import Node, proposition_hash
from .audit import audit_lean_source
from .db import Status, TheoremDB, TheoremRecord
from .translator import parse_lean

VALID_ORIGINS = frozenset({"formal_conjectures", "sorrydb", "compfiles", "manual"})


@dataclass
class IngestedTarget:
    title: str
    source_url: str
    date_checked: str
    origin: str
    lean_source: str
    statement_hash: str
    has_sorry: bool
    status: str = Status.CONJECTURE.value
    proposition_hash: str | None = None
    parsed_ast: Node | None = None

    def to_dict(self) -> dict:
        d = asdict(self)
        d["parsed_ast"] = None if self.parsed_ast is None else repr(self.parsed_ast)
        return d


def _normalize_hash(text: str) -> str:
    normalized = text.replace("\r\n", "\n").strip()
    return hashlib.sha256(normalized.encode("utf-8")).hexdigest()


def _require_non_empty(value: str, field: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{field} must be a non-empty string")
    return value.strip()


def ingest_lean_conjecture(
    title: str,
    lean_source: str,
    source_url: str,
    date_checked: str,
    origin: str = "formal_conjectures",
    proposition_text: str | None = None,
) -> IngestedTarget:
    """Ingest a Lean 4 statement with provenance and trust-boundary audit."""
    title = _require_non_empty(title, "title")
    source_url = _require_non_empty(source_url, "source_url")
    date_checked = _require_non_empty(date_checked, "date_checked")
    if not isinstance(lean_source, str) or not lean_source.strip():
        raise ValueError("lean_source must be a non-empty string")
    if origin not in VALID_ORIGINS:
        raise ValueError(f"unsupported origin {origin!r}; expected one of {sorted(VALID_ORIGINS)}")

    report = audit_lean_source(lean_source)
    has_sorry = report.has_incomplete_proof or any(f.kind == "axiom" for f in report.findings)

    parsed_ast: Node | None = None
    prop_hash: str | None = None
    if proposition_text:
        try:
            parsed_ast = parse_lean(proposition_text)
            prop_hash = proposition_hash(parsed_ast)
        except ValueError:
            parsed_ast = None

    return IngestedTarget(
        title=title,
        source_url=source_url,
        date_checked=date_checked,
        origin=origin,
        lean_source=lean_source,
        statement_hash=_normalize_hash(lean_source),
        has_sorry=has_sorry,
        status=Status.CONJECTURE.value,
        proposition_hash=prop_hash,
        parsed_ast=parsed_ast,
    )


def ingest_sorrydb_task(task: dict) -> IngestedTarget:
    """Normalize a SorryDB-style task dictionary into an IngestedTarget."""
    if not isinstance(task, dict):
        raise ValueError("task must be a dictionary")
    repo = _require_non_empty(str(task.get("repo", "")), "repo")
    file_path = _require_non_empty(str(task.get("file", "")), "file")
    decl = _require_non_empty(str(task.get("declaration", "")), "declaration")
    source_url = _require_non_empty(str(task.get("source_url", "")), "source_url")
    date_checked = _require_non_empty(str(task.get("date_checked", "")), "date_checked")
    line = task.get("line")
    title = f"{repo}:{file_path}" + (f"#L{line}" if line is not None else "")
    return ingest_lean_conjecture(
        title=title,
        lean_source=decl,
        source_url=source_url,
        date_checked=date_checked,
        origin="sorrydb",
        proposition_text=task.get("proposition_text"),
    )


def store_in_db(db: TheoremDB, target: IngestedTarget) -> TheoremRecord | None:
    """Store an ingested target with a parsed AST in TheoremDB as CONJECTURE."""
    if target.parsed_ast is None:
        return None
    return db.add(
        title=target.title,
        statement=target.parsed_ast,
        status=Status.CONJECTURE,
        lean_kernel_checked=False,
    )
