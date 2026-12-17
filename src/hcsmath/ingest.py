"""Read-only statement ingestion for external Lean 4 problem corpora.

Supports ``formal-conjectures``, ``SorryDB`` task payloads, and
``Compfiles``-style declarations. Ingestion NEVER marks anything
``formally_verified`` — every ingested target enters as ``conjecture``
with a verbatim source URL, check date, and SHA-256 hash.
"""
from __future__ import annotations

import hashlib
import ipaddress
import re
from dataclasses import asdict, dataclass
from urllib.parse import urlparse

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
    assume_incomplete: bool = False,
) -> IngestedTarget:
    """Ingest a Lean 4 statement with provenance and trust-boundary audit."""
    title = _require_non_empty(title, "title")
    source_url = _require_non_empty(source_url, "source_url")
    # Auditor A14-3/A16-2/A18-1: provenance URL must be http(s) with a
    # valid host, no credentials, a valid port, and a valid hostname/IP.
    parsed_url = urlparse(source_url)
    host = parsed_url.hostname
    if (parsed_url.scheme not in ("http", "https") or not host
            or any(ch.isspace() for ch in host)):
        raise ValueError("source_url must be an http(s) URL with a host")
    if parsed_url.username is not None or parsed_url.password is not None:
        raise ValueError("source_url must not contain credentials")
    try:
        port = parsed_url.port
    except ValueError:
        raise ValueError(
            "source_url port must be between 0 and 65535") from None
    if port is not None and not 0 <= port <= 65535:
        raise ValueError("source_url port must be between 0 and 65535")
    try:
        ipaddress.ip_address(host)
        host_ok = True
    except ValueError:
        host_ok = all(
            re.fullmatch(r"(?!-)[A-Za-z0-9-]{1,63}(?<!-)", label)
            for label in host.split("."))
    if not host_ok:
        raise ValueError("source_url host is not a valid hostname/IP")
    date_checked = _require_non_empty(date_checked, "date_checked")
    # Auditor A17-1/A18-1: strict YYYY-MM-DD (fromisoformat also accepts
    # basic YYYYMMDD and week dates, which the contract excludes).
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", date_checked):
        raise ValueError("date_checked must be an ISO date (YYYY-MM-DD)")
    try:
        import datetime as _dt
        _dt.date.fromisoformat(date_checked)
    except ValueError:
        raise ValueError("date_checked must be an ISO date (YYYY-MM-DD)") from None
    if not isinstance(lean_source, str) or not lean_source.strip():
        raise ValueError("lean_source must be a non-empty string")
    if origin not in VALID_ORIGINS:
        raise ValueError(f"unsupported origin {origin!r}; expected one of {sorted(VALID_ORIGINS)}")

    report = audit_lean_source(lean_source)
    # Auditor A14-3: every trust-boundary finding sets has_sorry
    # (sorry/admit/sorryAx/axiom/unsafe/native_decide), not only
    # sorry/admit + axiom declarations.
    has_sorry = assume_incomplete or any(
        f.kind in {"sorry", "admit", "sorryAx", "axiom", "unsafe",
                   "native_decide"}
        for f in report.findings)

    parsed_ast: Node | None = None
    prop_hash: str | None = None
    if proposition_text:
        # Out-of-subset propositions (e.g. bare `True`) stay unparsed
        # (parsed_ast=None) by design; provenance fields above are
        # stored regardless. In-subset parse failures are impossible
        # to distinguish here, so this remains tolerant — recorded.
        try:
            parsed_ast = parse_lean(proposition_text)
            prop_hash = proposition_hash(parsed_ast)
        except (ValueError, AttributeError, TypeError):
            # Auditor A16-2: non-string proposition_text must not crash.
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
    # Auditor A14-3: pass values through _require_non_empty directly
    # (None fails) instead of str(None) == "None" passing checks.
    repo = _require_non_empty(task.get("repo"), "repo")
    file_path = _require_non_empty(task.get("file"), "file")
    decl = _require_non_empty(task.get("declaration"), "declaration")
    source_url = _require_non_empty(task.get("source_url"), "source_url")
    date_checked = _require_non_empty(task.get("date_checked"), "date_checked")
    line = task.get("line")
    title = f"{repo}:{file_path}" + (
        f"#L{line}" if isinstance(line, int) and not isinstance(line, bool)
        and line > 0 else "")
    return ingest_lean_conjecture(
        title=title,
        lean_source=decl,
        source_url=source_url,
        date_checked=date_checked,
        origin="sorrydb",
        proposition_text=task.get("proposition_text"),
        # A SorryDB task exists because its declaration contains a
        # sorry; the bare declaration name alone would audit clean.
        assume_incomplete=True,
    )


def store_in_db(db: TheoremDB, target: IngestedTarget) -> TheoremRecord | None:
    """Store an ingested target with a parsed AST in TheoremDB as CONJECTURE.

    Auditor A16-2 (recorded decision): provenance (source_url,
    date_checked, statement_hash, has_sorry) lives on the
    IngestedTarget, not in TheoremDB's record schema; with no parsed
    AST there is nothing storeable, so this returns None by contract.
    """
    if target.parsed_ast is None:
        return None
    return db.add(
        title=target.title,
        statement=target.parsed_ast,
        status=Status.CONJECTURE,
        lean_kernel_checked=False,
    )
