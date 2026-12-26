"""Second-order RSI diagnostics over attempt-ledger records (Q-V19/v4.0.0).

Bounded implementation of the anomaly-detection layer described in
"Second-Order Problem Solving for Recursive Self-Improvement in Formal
Verification" (arXiv:2610.05701, verified-primary 2026-12-25, Q-V19-11):
before changing a workflow, detect *why* attempts keep failing.

Detectors (pure functions over attempt dicts with the AttemptRecord
schema from ``hcsmath.attempts``):

1. ``recurrence`` — the same normalized error signature repeats without
   an intervening success (``closed``) for the same statement.
2. ``reversal`` — tactic oscillation A→B→A (≥2 reversals) on the same
   statement, i.e. opposing edits that cancel progress.
3. ``expectation_mismatch`` — heuristic only: outcome and detail text
   disagree (error outcome with success markers in detail, or closed
   outcome with error markers). Labelled ``heuristic`` in the output;
   never treated as ground truth.

This module produces diagnostics/evidence only (G16): every result
carries ``formally_verified: False``. It never edits attempts, never
touches the Lean kernel verdict, and never rewrites its own inputs.
"""

from __future__ import annotations

import hashlib
import re
from collections import Counter, defaultdict

__all__ = ["MAX_RECORDS", "detect_anomalies", "error_signature", "sanitize_records", "summarize_records"]

# Hard bound for detector input. sanitize_records raises beyond it; unbounded
# readers (e.g. LoopRunner._so_rsi_snapshot) cap to the most recent MAX_RECORDS
# records before calling the pure detectors.
MAX_RECORDS = 5000
_FIELDS = ("statement_hash", "tactic", "outcome", "detail")


def sanitize_records(raw: object) -> list[dict]:
    """Validate/coerce untrusted record input from any transport.

    Accepts only a list of dicts (≤MAX_RECORDS); keeps the four detector fields
    coerced to bounded strings. Raises ValueError on shape violations —
    callers surface it as a clean invalid-input error (never a crash).
    """
    if not isinstance(raw, list):
        raise ValueError("records must be an array")
    if len(raw) > MAX_RECORDS:
        raise ValueError(f"records exceeds maximum {MAX_RECORDS}")
    cleaned: list[dict] = []
    for item in raw:
        if not isinstance(item, dict):
            raise ValueError("each record must be an object")
        cleaned.append({
            f: str(item.get(f, ""))[:4096] for f in _FIELDS
        })
    return cleaned

_SUCCESS_MARKERS = ("exit_0", "verified", "success", "closed", "kernel_exit_0")
_ERROR_MARKERS = ("error", "failed", "exception", "traceback", "sorry", "timeout", "rejected")


def error_signature(detail: str, outcome: str) -> str:
    """Stable bucket for a failure detail: outcome + normalized text."""
    text = (detail or "").lower()
    text = re.sub(r"[0-9a-f]{8,}", "<hex>", text)
    text = re.sub(r"\d+", "<n>", text)
    text = re.sub(r"\s+", " ", text).strip()[:120]
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()[:12]
    return f"{outcome}:{digest}:{text[:48]}"


def _records_by_statement(records: list[dict]) -> dict[str, list[tuple[int, dict]]]:
    grouped: dict[str, list[tuple[int, dict]]] = defaultdict(list)
    for idx, rec in enumerate(records):
        grouped[str(rec.get("statement_hash", ""))].append((idx, rec))
    return grouped


def _detect_recurrence(records: list[dict], *, min_repeat: int) -> list[dict]:
    anomalies: list[dict] = []
    for stmt, items in _records_by_statement(records).items():
        run_sig: str | None = None
        run_start = run_len = 0
        last_idx = -1
        for idx, rec in items:
            outcome = str(rec.get("outcome", "unknown"))
            if outcome == "closed":
                run_sig, run_len = None, 0
                continue
            sig = error_signature(str(rec.get("detail", "")), outcome)
            if sig == run_sig:
                run_len += 1
            else:
                run_sig, run_start, run_len = sig, idx, 1
            last_idx = idx
            if run_len == min_repeat:
                anomalies.append({
                    "kind": "recurrence",
                    "statement_hash": stmt,
                    "signature": sig,
                    "count": run_len,
                    "first_index": run_start,
                    "last_index": last_idx,
                    "evidence": "same normalized failure signature repeated without intervening closed",
                })
    return anomalies


def _detect_reversals(records: list[dict], *, min_reversals: int) -> list[dict]:
    anomalies: list[dict] = []
    for stmt, items in _records_by_statement(records).items():
        tactics = [str(rec.get("tactic", "")) for _, rec in items]
        reversals: list[tuple[int, int, str]] = []
        for i in range(2, len(tactics)):
            if tactics[i] and tactics[i] == tactics[i - 2] and tactics[i] != tactics[i - 1]:
                reversals.append((items[i - 2][0], items[i][0], tactics[i]))
        if len(reversals) >= min_reversals:
            anomalies.append({
                "kind": "reversal",
                "statement_hash": stmt,
                "count": len(reversals),
                "first_index": reversals[0][0],
                "last_index": reversals[-1][1],
                "evidence": "tactic oscillation A->B->A on same statement (opposing edits)",
            })
    return anomalies


def _detect_mismatches(records: list[dict]) -> list[dict]:
    anomalies: list[dict] = []
    for idx, rec in enumerate(records):
        outcome = str(rec.get("outcome", "unknown"))
        detail = str(rec.get("detail", "")).lower()
        mismatch = (
            (outcome == "error" and any(m in detail for m in _SUCCESS_MARKERS))
            or (outcome == "closed" and any(m in detail for m in _ERROR_MARKERS))
        )
        if mismatch:
            anomalies.append({
                "kind": "expectation_mismatch",
                "heuristic": True,
                "statement_hash": str(rec.get("statement_hash", "")),
                "outcome": outcome,
                "first_index": idx,
                "last_index": idx,
                "evidence": "outcome disagrees with detail markers (heuristic, not oracle)",
            })
    return anomalies


def detect_anomalies(
    records: list[dict],
    *,
    min_repeat: int = 3,
    min_reversals: int = 2,
) -> dict:
    """Run all three SO-RSI detectors over attempt records (pure)."""
    recurrence = _detect_recurrence(records, min_repeat=min_repeat)
    reversals = _detect_reversals(records, min_reversals=min_reversals)
    mismatches = _detect_mismatches(records)
    by_kind = Counter(a["kind"] for a in recurrence + reversals + mismatches)
    return {
        "records_scanned": len(records),
        "anomalies": recurrence + reversals + mismatches,
        "counts_by_kind": dict(sorted(by_kind.items())),
        "totals": {
            "recurrence": len(recurrence),
            "reversal": len(reversals),
            "expectation_mismatch": len(mismatches),
        },
        "formally_verified": False,
        "note": "SO-RSI diagnostics are evidence only (G16), never a proof verdict.",
    }


def summarize_records(records: list[dict]) -> dict:
    """Outcome histogram for context around anomaly output."""
    return {
        "records": len(records),
        "by_outcome": dict(sorted(Counter(str(r.get("outcome", "unknown")) for r in records).items())),
    }
