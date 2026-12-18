"""Attempt log: the dataset foundation for premise/tactic ranking.

Every tactic attempt made by ``search.tactic_search`` (and, later,
by the LLM proposer path) can be appended as one JSONL record:
statement hash, tactic, outcome, depth, source. Summaries computed
from the log (success rate per tactic) are *measurements on logged
data*, never proof claims. This is Phase E groundwork from PLAN V3:
no ranking model is trained here yet, and no record upgrades any
status - kernel evidence still decides everything.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections import Counter
from dataclasses import asdict, dataclass
from pathlib import Path

VALID_OUTCOMES = frozenset({"closed", "goals", "error", "unknown"})
# F-H675 (SHWTY T2): `source` was documented but never enum-validated, so any
# string could enter the ledger; the hash format was unchecked for the same
# reason. Both are now closed enums/formats.
VALID_SOURCES = frozenset({"ladder", "llm", "human", "z3", "pipeline", "hunt"})
_HEX64 = re.compile(r"[0-9a-f]{64}\Z")


def _validate_source_and_hash(source: str, statement_hash_value: str) -> None:
    if source not in VALID_SOURCES:
        raise ValueError(
            f"AttemptRecord.source must be one of {sorted(VALID_SOURCES)}")
    if not _HEX64.match(statement_hash_value):
        raise ValueError(
            "AttemptRecord.statement_hash must be a lowercase sha256 hex digest")


# Ledger v3 (plan V12 section 8 / Q-V12-13): the record grows *optionally* so
# existing logs stay readable and old writers keep working. Enum-valued fields
# are validated only when present.
VALID_LOOPS = frozenset({"A", "B", "C", "D", "E"})
VALID_ELIGIBILITY = frozenset({
    "ineligible", "potentially_eligible_pending_review",
    "submitted_pending", "rejected", "awarded",
})


@dataclass
class AttemptRecord:
    statement_hash: str
    tactic: str
    outcome: str  # closed | goals | error | unknown
    depth: int
    source: str = "ladder"  # ladder | llm | human | z3 | pipeline | hunt
    detail: str = ""  # optional: e.g. bound_coupling_warning (auditor A5-1)
    # --- ledger v3 (all optional; absent = not recorded) -------------------
    loop: str = ""  # A..E, see AGENT_PLAN_V12 section 7
    prize_trace_id: str = ""  # research/prize_trace/<id>.md (G23)
    eligibility: str = ""  # G25 enum when the record concerns a bounty target
    source_snapshot_hash: str = ""  # upstream fixture/snapshot digest
    capacity_peak_gb: float = 0.0  # measured peak RSS, 0.0 = unknown
    duration_ms: int = -1  # -1 = unknown
    evidence_paths: str = ""  # comma-separated log paths


def _validate_v3_fields(r: "AttemptRecord") -> None:
    """Ledger v3 field validation (only when a value is present)."""
    if r.loop and r.loop not in VALID_LOOPS:
        raise ValueError(f"AttemptRecord.loop must be one of {sorted(VALID_LOOPS)}")
    if r.eligibility and r.eligibility not in VALID_ELIGIBILITY:
        raise ValueError(
            f"AttemptRecord.eligibility must be one of {sorted(VALID_ELIGIBILITY)}")
    if r.source_snapshot_hash and not _HEX64.match(r.source_snapshot_hash):
        raise ValueError(
            "AttemptRecord.source_snapshot_hash must be a sha256 hex digest")
    if not isinstance(r.capacity_peak_gb, (int, float)) or isinstance(
            r.capacity_peak_gb, bool) or r.capacity_peak_gb < 0:
        raise ValueError("AttemptRecord.capacity_peak_gb must be >= 0")
    if not isinstance(r.duration_ms, int) or isinstance(r.duration_ms, bool) \
            or r.duration_ms < -1:
        raise ValueError("AttemptRecord.duration_ms must be >= -1")
    for field in ("prize_trace_id", "evidence_paths"):
        if not isinstance(getattr(r, field), str):
            raise TypeError(f"AttemptRecord.{field} must be str")


def statement_hash(text: str) -> str:
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def append_attempts(path: str | Path, records: list[AttemptRecord]) -> int:
    """Append records as JSONL; returns how many were written.

    Auditor A16-4: field types are validated — a wrong-typed record
    raises TypeError instead of poisoning the log for readers.
    """
    for r in records:
        if not isinstance(r, AttemptRecord):
            raise TypeError("attempts must be AttemptRecord instances")
        for field in ("statement_hash", "tactic", "outcome", "source", "detail"):
            val = getattr(r, field, None)
            if not isinstance(val, str):
                raise TypeError(f"AttemptRecord.{field} must be str")
        if (not r.statement_hash.strip() or not r.tactic.strip()
                or not r.outcome.strip() or not r.source.strip()):
            raise ValueError(
                "AttemptRecord identity/source fields must be non-empty")
        if r.outcome not in VALID_OUTCOMES:
            raise ValueError(
                f"AttemptRecord.outcome must be one of "
                f"{sorted(VALID_OUTCOMES)}")
        # F-H675: closed enum + digest format, not just non-empty strings.
        _validate_source_and_hash(r.source, r.statement_hash)
        _validate_v3_fields(r)
        depth = r.depth
        if not isinstance(depth, int) or isinstance(depth, bool) or depth < 0:
            raise TypeError("AttemptRecord.depth must be a non-negative int")
    p = Path(path)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        for r in records:
            f.write(json.dumps(asdict(r), sort_keys=True) + "\n")
    return len(records)


def read_attempts(path: str | Path) -> list[dict]:
    p = Path(path)
    if not p.is_file():
        return []
    out = []
    for lineno, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
        line = line.strip()
        if not line:
            continue
        rec = json.loads(line)
        # F-H675: the strict reader is used for audits; a non-dict record used to
        # crash downstream summarisers instead of raising a clear error here.
        if not isinstance(rec, dict):
            raise ValueError(f"attempt log {p}:{lineno}: record is not an object")
        out.append(rec)
    return out


def read_attempts_tolerant(path: str | Path) -> tuple[list[dict], int, bool]:
    """Display-path reader: skip-and-count corrupt lines (spec §3.1).

    Returns (records, corrupt_lines_skipped, log_present). Blank lines
    are not corrupt. The strict ``read_attempts`` stays for audits.
    """
    p = Path(path)
    if not p.is_file():
        return [], 0, False
    try:
        raw = p.read_bytes()
    except OSError:
        # Auditor A18-3: an unreadable log is not a line-accurate corrupt
        # count; treat it as absent/unreadable rather than inventing 1.
        return [], 0, False
    out: list[dict] = []
    corrupt = 0
    # Auditor A17-3: decode per line — one bad byte must not discard
    # the valid records before/after it.
    for raw_line in raw.splitlines():
        try:
            line = raw_line.decode("utf-8").strip()
        except UnicodeDecodeError:
            corrupt += 1
            continue
        if not line:
            continue
        try:
            rec = json.loads(line)
        except json.JSONDecodeError:
            corrupt += 1
            continue
        # Auditor A14-5: valid JSON that is not a well-typed record
        # is corrupt too (non-dict lines, list/str typed fields,
        # non-int depth) — summaries must never crash on them.
        if not isinstance(rec, dict) or not _valid_record(rec):
            corrupt += 1
            continue
        out.append(rec)
    return out, corrupt, True


def _valid_record(rec: dict) -> bool:
    # Auditor A18-2: complete, typed records only. Identity/source must
    # be non-empty strings, outcome must be in the closed enum, depth is
    # required (missing depth previously counted as "?"), and detail is
    # required as a string (empty allowed). {} / partial records are
    # corrupt instead of tolerant-valid.
    if not isinstance(rec, dict):
        return False
    for field in ("statement_hash", "tactic", "outcome", "source", "detail"):
        val = rec.get(field)
        if not isinstance(val, str):
            return False
    if (not rec["statement_hash"].strip() or not rec["tactic"].strip()
            or not rec["outcome"].strip() or not rec["source"].strip()):
        return False
    if rec["outcome"] not in VALID_OUTCOMES:
        return False
    try:  # F-H675: unknown source or a malformed hash is a corrupt record
        _validate_source_and_hash(rec["source"], rec["statement_hash"])
    except ValueError:
        return False
    depth = rec.get("depth")
    return isinstance(depth, int) and not isinstance(depth, bool) and depth >= 0


def _clamp_limit_offset(limit, offset, default_limit=50, max_limit=200):
    try:
        limit = int(limit)
    except (TypeError, ValueError):
        limit = default_limit
    try:
        offset = int(offset)
    except (TypeError, ValueError):
        offset = 0
    return max(1, min(max_limit, limit)), max(0, offset)


def summarize_campaign(path: str | Path) -> dict:
    """Extended campaign summary (spec §3): measurement only, never proof."""
    records, corrupt, present = read_attempts_tolerant(path)
    by_outcome = Counter(r.get("outcome", "?") for r in records)
    by_tactic: Counter[str] = Counter()
    by_source: Counter[str] = Counter(r.get("source", "?") for r in records)
    by_depth: Counter[str] = Counter(str(r.get("depth", "?")) for r in records)
    closed = 0
    closed_bounded = 0
    for r in records:
        by_tactic[r.get("tactic", "?")] += 1
        if r.get("outcome") == "closed":
            closed += 1
            # Auditor A17-2: split bounded-search closed from REPL closed.
            if str(r.get("detail", "")).startswith("bounded_refutation:"):
                closed_bounded += 1
    total = len(records)
    # Ledger v3 analytics (measurements only, never proof): loop and eligibility
    # distributions plus the recorded capacity/time when present.
    by_loop = Counter((r.get("loop") or "?") for r in records)
    by_eligibility = Counter((r.get("eligibility") or "?") for r in records)
    capacities = [r["capacity_peak_gb"] for r in records
                  if isinstance(r.get("capacity_peak_gb"), (int, float))
                  and r.get("capacity_peak_gb")]
    durations = [r["duration_ms"] for r in records
                 if isinstance(r.get("duration_ms"), int)
                 and r.get("duration_ms", -1) >= 0]
    return {
        "total": total, "by_outcome": dict(by_outcome),
        "by_tactic": dict(by_tactic), "by_source": dict(by_source),
        "by_depth": dict(by_depth),
        "by_loop": dict(by_loop), "by_eligibility": dict(by_eligibility),
        "max_capacity_gb": max(capacities) if capacities else None,
        "median_duration_ms": (sorted(durations)[len(durations) // 2]
                               if durations else None),
        "statements": len({r.get("statement_hash", "?") for r in records}),
        "log_present": present, "corrupt_lines": corrupt,
        "generated_from": total,
        "close_rate_overall": (round(closed / total, 4) if total else 0.0),
        "closed": closed,
        "closed_bounded": closed_bounded,
        "closed_other": closed - closed_bounded,
        "note": "Closed = REPL zero-goals OR bounded-search closed "
                "(unwarned, fidelity-ok falsification; see detail "
                "prefix bounded_refutation:). Candidate only - not "
                "formally verified until kernel check + axiom audit pass.",
    }


def summarize_tracker(path: str | Path) -> dict:
    """Tracker/provenance view: totals, per-statement closed counts, mix.

    Measurement on logged attempts only; a closed attempt is not
    kernel-verified (status still decided by the kernel/axiom audit).
    """
    records, corrupt, present = read_attempts_tolerant(path)
    by_outcome = Counter(r.get("outcome", "?") for r in records)
    by_source = Counter(r.get("source", "?") for r in records)
    hashes = {str(r.get("statement_hash", "?")) for r in records}
    closed_hashes = {str(r.get("statement_hash", "?")) for r in records
                    if r.get("outcome") == "closed"}
    return {
        "total": len(records),
        "statements": len(hashes),
        "closed_statements": len(closed_hashes),
        "by_outcome": dict(by_outcome),
        "by_source": dict(by_source),
        "corrupt_lines": corrupt,
        "log_present": present,
        "note": "Tracker view of logged attempts; closed != kernel-verified.",
    }


def statement_rows(path: str | Path, limit=50, offset=0) -> dict:
    """Per-statement aggregates sorted attempts-desc, hash-asc (spec §3)."""
    records, corrupt, present = read_attempts_tolerant(path)
    groups: dict[str, list[dict]] = {}
    for r in records:
        groups.setdefault(str(r.get("statement_hash", "?")), []).append(r)
    rows = []
    for h, rs in groups.items():
        by_o = Counter(r.get("outcome", "?") for r in rs)
        closed = by_o.get("closed", 0)
        rows.append({
            "statement_hash": h, "attempts": len(rs),
            "closed": closed, "goals": by_o.get("goals", 0),
            "error": by_o.get("error", 0), "unknown": by_o.get("unknown", 0),
            "close_rate": round(closed / len(rs), 4) if rs else 0.0,
            "last_depth_max": max((r.get("depth", 0) or 0) for r in rs),
            "sources": dict(Counter(r.get("source", "?") for r in rs)),
            "tactics_tried": len({r.get("tactic", "?") for r in rs}),
        })
    rows.sort(key=lambda x: (-x["attempts"], x["statement_hash"]))
    limit, offset = _clamp_limit_offset(limit, offset)
    return {"rows": rows[offset:offset + limit], "total": len(rows),
            "log_present": present, "corrupt_lines": corrupt,
            "note": "Grouped by exact theorem-command text hash, not theorem identity."}


def records_for(path: str | Path, statement_hash_value: str,
                limit=100, offset=0) -> dict:
    """Raw records for one statement hash, in file (append) order."""
    records, corrupt, present = read_attempts_tolerant(path)
    mine = [r for r in records if r.get("statement_hash") == statement_hash_value]
    limit, offset = _clamp_limit_offset(limit, offset, default_limit=100)
    return {"records": mine[offset:offset + limit], "total": len(mine),
            "log_present": present, "corrupt_lines": corrupt}


def summarize(path: str | Path) -> dict:
    """Counts per outcome/tactic and per-tactic close rate (measurement)."""
    records = read_attempts(path)
    by_outcome = Counter(r.get("outcome", "?") for r in records)
    by_tactic: Counter[str] = Counter()
    closed: Counter[str] = Counter()
    for r in records:
        tac = r.get("tactic", "?")
        by_tactic[tac] += 1
        if r.get("outcome") == "closed":
            closed[tac] += 1
    rates = {t: round(closed[t] / n, 4) for t, n in by_tactic.items()}
    return {"total": len(records), "by_outcome": dict(by_outcome),
            "by_tactic": dict(by_tactic), "close_rate_by_tactic": rates}
