"""Bounded deterministic theorem searcher (AGENT_PLAN_V23 Compute Addendum §3).

Small bounded slice of the local theorem searcher:

```text
RECORD_EXACT_STATEMENT -> BOUNDED_NUMERIC_SEARCH -> GENERATE_CANDIDATES
-> LEAN_KERNEL_CHECK (optional, injected) -> RECORD_SUCCESS_OR_FAILURE
```

Invariants (AGENTS.md hard rules + addendum §3):

- No models or LLMs: candidates come only from a fixed deterministic
  ladder and are accepted exclusively by the Lean kernel
  (``kernel_check.make_lean_checker``) or described by the deterministic
  bounded oracle. Model output never upgrades verification status.
- The candidate ladder has a canonical deterministic order (generic
  ``by decide`` before the omega steps, stable sort by
  origin/tactic/detail) and is deduplicated by ``(tactic, detail)``;
  both are ladder hygiene only and change no verification semantics.
- A bounded candidate budget caps the kernel-checked candidates per
  statement (``candidate_budget``); further candidates are labeled
  ``not_attempted`` and are never kernel-checked, so the budgeted work
  is bounded and fail closed. The budget applies after ordering and
  deduplication, so the same canonical prefix is always checked.
- ``SearchReport.kernel_metrics`` carries bounded kernel-check
  measurement counters (``total`` / ``attempted`` /
  ``skipped_not_attempted`` / ``accepted`` / ``rejected`` / ``error`` /
  ``not_checked``) over the canonical ladder. They are measurements
  only, never proof, and change no verification semantics.
- ``none_within_bound`` is NOT a proof and keeps its label.
- ``compact_attempt_log`` bounds attempt-log size by keeping only the most
  recent valid records (log hygiene only — dropped records are counted,
  never silently discarded, and a closed attempt kept is still not
  kernel-verified). Compaction never modifies the source log in place.
- ``filter_attempts`` provides a bounded query/filter over the JSONL
  attempt log by optional ``outcome``/``tactic``/``source`` criteria with
  ``limit``/``offset`` pagination (read-only measurement on logged data —
  corrupt lines are skipped and counted, the source log is never
  modified, and a ``closed`` record returned is still not
  kernel-verified).
- ``report_to_dict``/``report_from_dict`` export and restore a
  ``SearchReport`` as a JSON-safe, schema-versioned dict with strict
  fail-closed validation on both sides (a payload that violates the
  schema or its counter invariants is rejected with ``ValueError``,
  never guessed). Honest labels are preserved verbatim:
  ``formally_verified`` is true only via an injected kernel check,
  ``none_within_bound`` is not a proof, and ``kernel_metrics`` are
  measurements only.
- ``append_report_log`` persists a ``SearchReport`` as one schema-v1
  JSONL line in an append-only report log: the file is opened in
  append mode only, so existing content is never truncated or
  overwritten, each line is exactly what ``report_from_dict`` accepts,
  and honest labels are preserved verbatim. Validation is fail-closed:
  a report that violates the schema invariants is rejected with
  ``ValueError`` before anything is written, so the log is never
  modified on a validation failure.
- ``candidate_ladder`` introspects the canonical (ordered + deduplicated)
  candidate ladder of a statement — origins, ladder ranks, tactics and
  details — WITHOUT executing any kernel check and without running the
  bounded counterexample search. It is pure ladder introspection: no
  candidate is checked, accepted or rejected through it, and acceptance
  remains exclusively through the injected Lean kernel check in
  ``search_statement``.
- Exact statement records (source text, canonical form, proposition
  hash, Lean round-trip fidelity) are captured before any search.
- Nothing here sets any database status; only a real kernel check can
  set ``SearchReport.formally_verified``.
"""
from __future__ import annotations

import json
from collections import Counter
from dataclasses import dataclass, field
from datetime import UTC, datetime
from pathlib import Path

from .ast_nodes import (
    And,
    BinOp,
    Divides,
    Eq,
    Exists,
    Expr,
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
    Stmt,
    canonical_string,
    free_variables,
    proposition_hash,
)
from .attempts import (
    AttemptRecord,
    append_attempts,
    read_attempts_tolerant,
    statement_hash,
)
from .counterexample import search_counterexample
from .fidelity import check_fidelity
from .runner import StrategyResult, Target
from .translator import parse_lean, parse_natural_language, to_lean

# Auditor-style clamp at the search boundary (same pattern as search.py
# F-H31): work parameters are validated before any search work happens.
MAX_BOUND = 10_000

# Bounded candidate budget (hardening slice): at most ``candidate_budget``
# candidates per statement are kernel-checked; the rest are labeled
# ``not_attempted`` and never reach the kernel check. ``MAX_CANDIDATE_BUDGET``
# is the hard clamp validating the parameter at the search boundary.
DEFAULT_CANDIDATE_BUDGET = 8
MAX_CANDIDATE_BUDGET = 100

# Bounded attempt-log summary (hardening slice): at most this many valid
# records are aggregated per ``summarize_attempts`` call; further valid
# records are dropped and counted in ``records_dropped``.
SUMMARY_RECORD_CAP = 500

# Bounded attempt-log compaction (hardening slice): at most this many
# most-recent valid records are kept per ``compact_attempt_log`` call;
# ``MAX_COMPACTION_KEEP`` is the hard clamp validating the parameter at
# the compaction boundary.
DEFAULT_COMPACTION_KEEP = 200
MAX_COMPACTION_KEEP = 10_000

# Bounded attempt-log filter (hardening slice): at most this many records
# are returned per ``filter_attempts`` call by default; further matching
# records are counted in ``total_matching`` but not returned.
# ``MAX_FILTER_LIMIT`` is the hard clamp validating the parameter at the
# filter boundary.
DEFAULT_FILTER_LIMIT = 100
MAX_FILTER_LIMIT = 1_000

# Bounded SearchReport serialization (hardening slice): schema version of
# the JSON-safe export format produced by ``report_to_dict`` and accepted
# by ``report_from_dict``. Any other version is rejected fail-closed.
REPORT_SCHEMA_VERSION = 1

# Candidate ``kernel_checked`` labels of the export schema: ``None`` (no
# kernel check injected), ``True``/``False`` (injected kernel check
# outcome) and ``"not_attempted"`` (beyond the candidate budget).
_KERNEL_CHECKED_LABELS = (None, True, False, "not_attempted")

# ``kernel_metrics`` counter keys of the export schema (the same counters
# as ``SearchReport.kernel_metrics``).
_KERNEL_METRIC_KEYS = (
    "total", "attempted", "skipped_not_attempted",
    "accepted", "rejected", "error", "not_checked",
)

_REPORT_STATUSES = frozenset(
    {"counterexample_found", "none_within_bound", "evaluation_limit"})

_PARSERS = {"lean": parse_lean, "natural_language": parse_natural_language}

# Statement nodes with a Decidable instance in the documented subset.
# ``Powerful`` is deliberately excluded (no guaranteed Decidable
# instance in the subset) so ``decide`` candidates stay fail-closed.
_DECIDABLE_STMT = (Eq, Le, Lt, Divides, Prime, And, Or, Not, Implies)

_CHILD_ATTRS = ("left", "right", "body", "expr", "lower", "upper")


@dataclass(frozen=True)
class StatementRecord:
    """Exact statement record captured before any search (addendum §3).

    ``canonical``/``proposition_hash`` identify the proposition
    syntactically; ``fidelity_ok`` records that the Lean round-trip
    re-parses to the identical AST. None of these fields is a proof.
    """

    source_text: str
    parser: str
    canonical: str
    proposition_hash: str
    lean_statement: str
    fidelity_ok: bool
    recorded_at: str


@dataclass(frozen=True)
class CandidateProof:
    """A deterministic candidate proof script (evidence only until the
    Lean kernel accepts it)."""

    tactic: str
    detail: str
    origin: str = "deterministic_ladder"


@dataclass
class SearchReport:
    """Result of one bounded deterministic search slice.

    ``formally_verified`` is True only when an injected Lean kernel
    check accepted a candidate for the exact recorded statement.

    ``kernel_metrics`` are bounded measurement counters over the
    canonical (ordered + deduplicated) candidate ladder. They are
    measurements only, never proof: the keys are ``total`` (candidates
    in the ladder), ``attempted`` (passed to the injected kernel
    check), ``skipped_not_attempted`` (beyond the candidate budget,
    never checked), ``accepted`` / ``rejected`` / ``error`` (kernel
    check outcomes; ``error`` means the check raised and failed
    closed), and ``not_checked`` (no kernel check injected at all).
    Invariants: with a kernel check, ``total == attempted +
    skipped_not_attempted`` and ``attempted == accepted + rejected +
    error``; without one, ``total == not_checked`` and all other
    counters are 0.
    """

    record: StatementRecord
    bound: int
    status: str  # counterexample_found | none_within_bound | evaluation_limit
    counterexample: dict | None
    warned: bool
    warning: str | None
    candidates: list[dict] = field(default_factory=list)
    formally_verified: bool = False
    attempts_logged: int = 0
    note: str = ""
    kernel_metrics: dict = field(default_factory=dict)


def _parse(text: str, parser: str) -> Stmt:
    if parser not in _PARSERS:
        raise ValueError(
            f"unknown parser {parser!r}; expected one of {sorted(_PARSERS)}")
    if not isinstance(text, str) or not text.strip():
        raise ValueError("statement text must be a non-empty string")
    return _PARSERS[parser](text)


def record_statement(text: str, parser: str = "lean") -> StatementRecord:
    """Record the exact statement (source, hashes, Lean round-trip)
    before any search or candidate generation happens."""
    node = _parse(text, parser)
    lean = to_lean(node)
    fid = check_fidelity(node, lean)
    return StatementRecord(
        source_text=text,
        parser=parser,
        canonical=canonical_string(node),
        proposition_hash=proposition_hash(node),
        lean_statement=lean,
        fidelity_ok=fid.ok,
        recorded_at=datetime.now(UTC).isoformat().replace("+00:00", "Z"),
    )


def _closed_decidable(node: Node) -> bool:
    """True iff ``node`` is a closed, quantifier-free statement built
    only from decidable nodes of the documented subset.

    Iterative scan (no recursion on untrusted ASTs); ``Powerful`` and
    any quantifier disqualify the statement so the deterministic
    ``decide`` candidate never relies on an unverified Decidable
    instance.
    """
    if not isinstance(node, _DECIDABLE_STMT) or free_variables(node):
        return False
    stack = [node]
    while stack:
        cur = stack.pop()
        if isinstance(cur, (ForAll, Exists, Powerful)):
            return False
        for attr in _CHILD_ATTRS:
            child = getattr(cur, attr, None)
            if child is not None:
                stack.append(child)
    return True


def _is_linear_nat_expr(expr: Expr) -> bool:
    """True iff ``expr`` is a linear Nat expression over literals only.

    A linear Nat expression is built exclusively from ``NatLit`` and
    ``BinOp`` with ``+`` or ``*`` — no variables, no ``^``, no truncated
    ``-``, no ``Sum``, no ``IntLit``. Iterative scan (no recursion on
    untrusted ASTs); used to recognise closed linear Nat equations for
    the deterministic ``omega`` candidate step.
    """
    stack = [expr]
    while stack:
        cur = stack.pop()
        if isinstance(cur, NatLit):
            continue
        if isinstance(cur, BinOp) and cur.op in ("+", "*"):
            stack.append(cur.left)
            stack.append(cur.right)
            continue
        return False
    return True


def _is_closed_linear_nat_eq(node: Node) -> bool:
    """True iff ``node`` is a closed linear Nat equation.

    An ``Eq`` statement whose both sides are linear Nat expressions
    (``NatLit``/``+``/``*`` only) with no free variables. This is the
    deterministic Preburger-arithmetic subset recognised by the new
    candidate step; acceptance still happens exclusively through the
    injected Lean kernel check.
    """
    if not isinstance(node, Eq) or free_variables(node):
        return False
    return _is_linear_nat_expr(node.left) and _is_linear_nat_expr(node.right)


def _is_closed_linear_nat_ineq(node: Node) -> bool:
    """True iff ``node`` is a closed linear Nat inequality (``<=``/``≥``).

    A ``Le`` statement whose both sides are linear Nat expressions
    (``NatLit``/``+``/``*`` only) with no free variables. The parser
    canonicalises ``>=``/``≥``/``>`` by swapping sides to ``Le``/``Lt``,
    so only ``Le`` needs recognition here. This is the deterministic
    Presburger-arithmetic subset recognised by the inequality candidate
    step; acceptance still happens exclusively through the injected
    Lean kernel check.
    """
    if not isinstance(node, Le) or free_variables(node):
        return False
    return _is_linear_nat_expr(node.left) and _is_linear_nat_expr(node.right)


def closed_linear_nat_eq_candidates(node: Stmt) -> list[CandidateProof]:
    """Deterministic candidate step for closed linear Nat equations.

    For a closed ``Eq`` of linear Nat expressions (literals with ``+``/``*``
    only), returns an ``omega`` candidate — the Lean tactic for Presburger
    arithmetic. The candidate is evidence only: acceptance happens
    exclusively through the injected Lean kernel check, and if ``omega``
    is unavailable in the checked environment the check rejects it
    (fail closed). Every other statement yields no candidates here.
    """
    if not _is_closed_linear_nat_eq(node):
        return []
    return [CandidateProof(tactic="omega", detail="omega",
                           origin="closed_linear_nat_eq")]


def closed_linear_nat_ineq_candidates(node: Stmt) -> list[CandidateProof]:
    """Deterministic candidate step for closed linear Nat inequalities.

    For a closed ``Le`` (``<=``/``≥``) of linear Nat expressions (literals
    with ``+``/``*`` only), returns an ``omega`` candidate — the Lean tactic
    for Presburger arithmetic, which covers linear inequalities as well as
    equations. The candidate is evidence only: acceptance happens
    exclusively through the injected Lean kernel check, and if ``omega``
    is unavailable in the checked environment the check rejects it
    (fail closed). Every other statement yields no candidates here.
    """
    if not _is_closed_linear_nat_ineq(node):
        return []
    return [CandidateProof(tactic="omega", detail="omega",
                           origin="closed_linear_nat_ineq")]


def deterministic_candidates(node: Stmt) -> list[CandidateProof]:
    """Fixed deterministic candidate ladder.

    ``by decide`` is a sound deterministic candidate exactly for closed,
    quantifier-free, decidable statements of the subset. Every other
    statement yields no candidates (fail closed: this slice has no
    model-generated candidates).
    """
    if not _closed_decidable(node):
        return []
    return [CandidateProof(tactic="decide", detail="decide")]


def deduplicate_candidates(
    candidates: list[CandidateProof],
) -> list[CandidateProof]:
    """Bounded candidate deduplication for the deterministic ladder.

    Candidates with the same ``(tactic, detail)`` pair appear at most once
    in the ladder; the first occurrence wins and later duplicates are
    dropped. This is ladder hygiene only — it changes no verification
    semantics: acceptance still happens exclusively through the injected
    Lean kernel check, and a deduplicated candidate is evidence only
    until the kernel accepts it.
    """
    seen: set[tuple[str, str]] = set()
    unique: list[CandidateProof] = []
    for cand in candidates:
        key = (cand.tactic, cand.detail)
        if key in seen:
            continue
        seen.add(key)
        unique.append(cand)
    return unique


# Deterministic ladder ranks for the candidate ordering (v23-8 slice).
# The generic ``by decide`` ladder comes first, then the domain-specific
# Presburger-arithmetic steps (omega for closed linear Nat equations and
# inequalities). Unknown origins sort last (fail closed: they can never
# jump ahead of a known ladder step).
_LADDER_RANK = {
    "deterministic_ladder": 0,
    "closed_linear_nat_eq": 1,
    "closed_linear_nat_ineq": 2,
}
_LADDER_RANK_FALLBACK = 99


def _candidate_sort_key(cand: CandidateProof) -> tuple[int, str, str, str]:
    """Total deterministic sort key for the candidate ladder.

    Orders by ladder rank, then origin, tactic and detail so the
    candidate sequence is fully deterministic regardless of the order
    in which the individual ladder steps yield their candidates.
    """
    return (
        _LADDER_RANK.get(cand.origin, _LADDER_RANK_FALLBACK),
        cand.origin,
        cand.tactic,
        cand.detail,
    )


def order_candidates(candidates: list[CandidateProof]) -> list[CandidateProof]:
    """Stable deterministic ordering of the candidate ladder (v23-8).

    Sorts candidates by ``(ladder rank, origin, tactic, detail)`` with a
    stable sort: candidates with equal keys keep their relative order.
    The generic ``by decide`` ladder ranks before the omega steps, so the
    final sequence is canonical and reproducible. This is ladder hygiene
    only — no verification semantics change: acceptance still happens
    exclusively through the injected Lean kernel check, and ordering a
    candidate never upgrades its evidence status.
    """
    return sorted(candidates, key=_candidate_sort_key)


def _canonical_ladder(node: Stmt) -> list[CandidateProof]:
    """Canonical (ordered + deduplicated) candidate ladder of a statement.

    Shared by ``search_statement`` (which kernel-checks the budgeted
    prefix) and ``candidate_ladder`` (which only introspects it). Ladder
    hygiene only — no verification semantics: acceptance still happens
    exclusively through the injected Lean kernel check.
    """
    return deduplicate_candidates(order_candidates(
        deterministic_candidates(node)
        + closed_linear_nat_eq_candidates(node)
        + closed_linear_nat_ineq_candidates(node)))


def candidate_ladder(text: str, parser: str = "lean") -> list[dict]:
    """Introspect the canonical candidate ladder of a statement WITHOUT
    executing any kernel check (hardening slice).

    Parses the statement fail-closed (``ValueError`` on an unknown parser
    or invalid/empty text) and returns the canonical ordered +
    deduplicated candidate ladder as a list of dicts with exactly the
    keys ``rank`` (the deterministic ladder rank of the candidate's
    origin; unknown origins get the fail-closed fallback rank),
    ``origin``, ``tactic`` and ``detail``.

    This is pure ladder introspection: no candidate is kernel-checked,
    accepted or rejected here, and no bounded counterexample search or
    fidelity check runs. The listing describes only what the deterministic
    ladder generates for the parsed statement syntactically — whether the
    statement is refuted within a bound is answered separately by
    ``search_statement``, and acceptance remains exclusively through the
    injected Lean kernel check there. Honest labels are unchanged: a
    listed candidate is evidence only, and ``none_within_bound`` is not a
    proof.
    """
    node = _parse(text, parser)
    return [
        {
            "rank": _LADDER_RANK.get(cand.origin, _LADDER_RANK_FALLBACK),
            "origin": cand.origin,
            "tactic": cand.tactic,
            "detail": cand.detail,
        }
        for cand in _canonical_ladder(node)
    ]


def search_statement(
    text: str,
    bound: int = 20,
    parser: str = "lean",
    kernel_check=None,
    attempt_log: str | Path | None = None,
    candidate_budget: int = DEFAULT_CANDIDATE_BUDGET,
) -> SearchReport:
    """Run one bounded deterministic search slice over a Nat statement.

    ``kernel_check`` is an optional ``kernel_check.make_lean_checker``
    compatible callable ``(Target, StrategyResult) -> bool``. Without
    one, candidates are reported with ``kernel_checked: None`` and the
    report stays unverified (fail closed). ``attempt_log`` receives
    JSONL attempt records (source ``pipeline``) for the bounded search
    and each kernel-checked candidate.

    ``candidate_budget`` bounds the kernel-checked work per statement:
    after the deterministic ordering and deduplication, at most the
    first ``candidate_budget`` candidates are passed to ``kernel_check``;
    further candidates are labeled ``kernel_checked: "not_attempted"``
    and are neither checked nor logged as attempts. The budget changes
    no verification semantics: only an injected kernel check can set
    ``formally_verified``, and a candidate beyond the budget can never
    be accepted (fail closed). Without an injected ``kernel_check`` the
    budget has no effect — all candidates keep ``kernel_checked: None``.

    The report's ``kernel_metrics`` dict records bounded measurement
    counters over the canonical ladder (``total``, ``attempted``,
    ``skipped_not_attempted``, ``accepted``, ``rejected``, ``error``,
    ``not_checked``); they are measurements only, never proof.
    """
    if (isinstance(bound, bool) or not isinstance(bound, int)
            or not 0 <= bound <= MAX_BOUND):
        raise ValueError(f"bound must be an int in 0..{MAX_BOUND}")
    if (isinstance(candidate_budget, bool)
            or not isinstance(candidate_budget, int)
            or not 0 <= candidate_budget <= MAX_CANDIDATE_BUDGET):
        raise ValueError(
            f"candidate_budget must be an int in 0..{MAX_CANDIDATE_BUDGET}")
    # Exact statement record BEFORE any search work (addendum §3).
    record = record_statement(text, parser)
    node = _parse(text, parser)
    res = search_counterexample(node, bound=bound)
    warned = res.bound_coupling_warning is not None
    report = SearchReport(
        record=record,
        bound=bound,
        status=res.status,
        counterexample=res.counterexample,
        warned=warned,
        warning=res.bound_coupling_warning,
        # Bounded kernel-check metrics start at zero; the candidate loop
        # below fills them. They stay all-zero (total 0) when no candidates
        # are generated (refuted within bound or fidelity failure).
        kernel_metrics={
            "total": 0,
            "attempted": 0,
            "skipped_not_attempted": 0,
            "accepted": 0,
            "rejected": 0,
            "error": 0,
            "not_checked": 0,
        },
    )
    logs: list[AttemptRecord] = []
    refuted = res.status == "counterexample_found" and not warned
    logs.append(AttemptRecord(
        statement_hash=statement_hash(record.lean_statement),
        tactic="bounded_search",
        outcome="closed" if refuted else "goals",
        depth=1,
        source="pipeline",
        detail=(res.bound_coupling_warning or res.status) if warned else res.status,
    ))
    if res.status == "none_within_bound":
        report.note = (
            f"none_within_bound is not a proof: no counterexample within "
            f"bound {bound}; kernel verification still required")
    elif res.status == "counterexample_found":
        report.note = (
            "deterministic bounded oracle found a counterexample "
            "(evidence, not a kernel-checked refutation)")
    else:
        report.note = f"bounded search hit evaluation limit: {res.note}"
    # Deterministic candidates; the Lean kernel (if injected) is the
    # only acceptance path. An unwarned counterexample refutes the
    # statement within the bound, so no proof candidates are generated.
    if not record.fidelity_ok:
        report.note += " | fidelity check failed: no candidates generated (fail closed)"
    elif refuted:
        report.note += " | refuted within bound: no proof candidates generated"
    else:
        # Deterministic candidate ladder plus the closed-linear-Nat-equation
        # and closed-linear-Nat-inequality steps (omega for Presburger
        # arithmetic). All are evidence only: acceptance happens exclusively
        # through the injected kernel check. The ladder is put into a
        # canonical deterministic order (generic decide-ladder before the
        # omega steps, stable sort by origin/tactic) and then deduplicated
        # by (tactic, detail) so no candidate is checked or logged twice
        # (shared helper ``_canonical_ladder``, also used by the pure
        # introspection helper ``candidate_ladder``).
        all_cands = _canonical_ladder(node)
        # Bounded candidate budget: only the first ``candidate_budget``
        # candidates of the canonical (ordered + deduplicated) ladder are
        # kernel-checked. Further candidates are labeled ``not_attempted``
        # and are neither checked nor logged — bounded work, fail closed.
        # The loop also fills the bounded kernel-check metrics: pure
        # measurements over the canonical ladder, never proof.
        report.kernel_metrics["total"] = len(all_cands)
        for idx, cand in enumerate(all_cands):
            entry = {"tactic": cand.tactic, "detail": cand.detail,
                     "origin": cand.origin, "kernel_checked": None}
            if kernel_check is None:
                report.kernel_metrics["not_checked"] += 1
            elif idx >= candidate_budget:
                entry["kernel_checked"] = "not_attempted"
                report.kernel_metrics["skipped_not_attempted"] += 1
                report.candidates.append(entry)
                continue
            else:
                report.kernel_metrics["attempted"] += 1
                target = Target(
                    "hcsmath_bounded_search",
                    f"theorem hcsmath_bounded_search : {record.lean_statement}")
                result = StrategyResult(True, cand.tactic, detail=cand.detail)
                try:
                    accepted = bool(kernel_check(target, result))
                    outcome = "closed" if accepted else "goals"
                    detail = (
                        f"kernel_check:{'accepted' if accepted else 'rejected'}")
                except Exception as exc:
                    # Fail closed (hardening, no new verification semantics):
                    # a crashing or timing-out checker can never accept, so
                    # the candidate stays unverified and the attempt is logged
                    # as an error instead of propagating the exception.
                    accepted = False
                    outcome = "error"
                    detail = f"kernel_check:error:{type(exc).__name__}"
                    report.note += (
                        f" | kernel check raised {type(exc).__name__}: "
                        "treated as rejection (fail closed)")
                if accepted:
                    report.kernel_metrics["accepted"] += 1
                elif outcome == "error":
                    report.kernel_metrics["error"] += 1
                else:
                    report.kernel_metrics["rejected"] += 1
                entry["kernel_checked"] = accepted
                logs.append(AttemptRecord(
                    statement_hash=statement_hash(record.lean_statement),
                    tactic=cand.tactic,
                    outcome=outcome,
                    depth=1,
                    source="pipeline",
                    detail=detail,
                ))
                if accepted:
                    report.formally_verified = True
                    report.note += " | Lean kernel accepted the candidate"
            report.candidates.append(entry)
        if kernel_check is not None and len(all_cands) > candidate_budget:
            report.note += (
                f" | candidate budget {candidate_budget} exhausted: "
                f"{len(all_cands) - candidate_budget} candidate(s) labeled "
                "not_attempted and not kernel-checked (fail closed)")
    if attempt_log is not None:
        report.attempts_logged = append_attempts(attempt_log, logs)
    return report


def summarize_attempts(
    attempt_log: str | Path,
    cap: int = SUMMARY_RECORD_CAP,
) -> dict:
    """Bounded summary of a JSONL attempt log — measurement only, never proof.

    The log is read with the tolerant reader (``read_attempts_tolerant``):
    corrupt lines are skipped and counted in ``corrupt_lines`` instead of
    crashing the summary. At most ``cap`` valid records are aggregated into
    ``by_outcome``/``by_tactic``; further valid records are dropped and
    counted in ``records_dropped``. The dedup fields ``unique_tactic_detail``
    and ``duplicate_records`` measure how many kept records share the same
    ``(tactic, detail)`` pair (repeated attempts of the same candidate);
    they are counted, never merged away, so the raw counts stay honest.
    Honest labels: a ``closed`` attempt is NOT kernel-verified, and
    ``none_within_bound`` is not a proof — these counts are measurements on
    logged data only.
    """
    if isinstance(cap, bool) or not isinstance(cap, int) or cap < 1:
        raise ValueError("cap must be a positive int")
    records, corrupt, present = read_attempts_tolerant(attempt_log)
    kept = records[:cap]
    by_outcome = Counter(r.get("outcome", "?") for r in kept)
    by_tactic = Counter(r.get("tactic", "?") for r in kept)
    keys = [(r.get("tactic", "?"), r.get("detail", "?")) for r in kept]
    unique_keys = len(set(keys))
    return {
        "total": len(kept),
        "by_outcome": dict(by_outcome),
        "by_tactic": dict(by_tactic),
        "records_dropped": len(records) - len(kept),
        "corrupt_lines": corrupt,
        "log_present": present,
        "cap": cap,
        "unique_tactic_detail": unique_keys,
        "duplicate_records": len(kept) - unique_keys,
        "note": ("Measurement on logged attempts only: a closed attempt is "
                 "not kernel-verified; none_within_bound is not a proof. "
                 "Duplicate (tactic, detail) records are counted, not "
                 "merged."),
    }


def compact_attempt_log(
    attempt_log: str | Path,
    keep: int = DEFAULT_COMPACTION_KEEP,
    out_path: str | Path | None = None,
) -> dict:
    """Bounded attempt-log compaction — log hygiene only, never proof.

    Reads the JSONL attempt log with the tolerant reader
    (``read_attempts_tolerant``) and keeps only the most recent ``keep``
    valid records. Corrupt lines are skipped and counted in
    ``corrupt_lines`` instead of crashing the compaction. When ``out_path``
    is provided, the kept records are written as JSONL to that path (the
    source log is never modified in place — compaction always writes to a
    separate file, so a failure cannot destroy the original log).

    Honest labels: this is log-size hygiene, not a verification step. A
    ``closed`` attempt kept by compaction is NOT kernel-verified, and
    ``none_within_bound`` is not a proof — the kept records are measurements
    on logged data only. Dropped records are counted, never silently
    discarded.

    The ``keep`` parameter is validated fail-closed: it must be a positive
    int no larger than ``MAX_COMPACTION_KEEP``; anything else raises
    ``ValueError`` before any log is read or written.
    """
    if (isinstance(keep, bool) or not isinstance(keep, int)
            or not 1 <= keep <= MAX_COMPACTION_KEEP):
        raise ValueError(
            f"keep must be an int in 1..{MAX_COMPACTION_KEEP}")
    records, corrupt, present = read_attempts_tolerant(attempt_log)
    kept = records[-keep:] if keep < len(records) else records
    dropped = len(records) - len(kept)
    out_written = False
    if out_path is not None:
        p = Path(out_path)
        p.parent.mkdir(parents=True, exist_ok=True)
        with p.open("w", encoding="utf-8") as f:
            for r in kept:
                f.write(json.dumps(r, sort_keys=True) + "\n")
        out_written = True
    return {
        "records_read": len(records),
        "records_kept": len(kept),
        "records_dropped": dropped,
        "corrupt_lines": corrupt,
        "log_present": present,
        "keep": keep,
        "out_written": out_written,
        "out_path": str(out_path) if out_path is not None else None,
        "note": ("Log-size hygiene only: compaction bounds the kept records "
                 "but drops nothing silently (dropped count is reported). "
                 "A closed attempt is not kernel-verified; "
                 "none_within_bound is not a proof."),
    }


def filter_attempts(
    attempt_log: str | Path,
    outcome: str | None = None,
    tactic: str | None = None,
    source: str | None = None,
    limit: int = DEFAULT_FILTER_LIMIT,
    offset: int = 0,
) -> dict:
    """Bounded query/filter over a JSONL attempt log — measurement only, never proof.

    Reads the JSONL attempt log with the tolerant reader
    (``read_attempts_tolerant``): corrupt lines are skipped and counted in
    ``corrupt_lines`` instead of crashing the query. Records are filtered
    by the optional ``outcome`` / ``tactic`` / ``source`` criteria (all
    must match when several are given); at most ``limit`` matching records
    are returned starting at ``offset``. The total number of matching
    records before limiting is reported honestly in ``total_matching`` —
    nothing is silently dropped.

    Honest labels: this is a read-only query on logged data, not a
    verification step. A ``closed`` record returned by the filter is NOT
    kernel-verified, and ``none_within_bound`` is not a proof — the
    returned records are measurements on logged data only. The source log
    is never modified.

    Parameters are validated fail-closed: ``limit`` must be an int in
    ``1..MAX_FILTER_LIMIT``, ``offset`` must be a non-negative int, and
    each filter criterion must be a string or ``None``; anything else
    raises ``ValueError`` before any log is read.
    """
    if (isinstance(limit, bool) or not isinstance(limit, int)
            or not 1 <= limit <= MAX_FILTER_LIMIT):
        raise ValueError(f"limit must be an int in 1..{MAX_FILTER_LIMIT}")
    if isinstance(offset, bool) or not isinstance(offset, int) or offset < 0:
        raise ValueError("offset must be a non-negative int")
    for name, value in (("outcome", outcome), ("tactic", tactic),
                        ("source", source)):
        if value is not None and not isinstance(value, str):
            raise ValueError(f"{name} must be a str or None")
    records, corrupt, present = read_attempts_tolerant(attempt_log)
    matching = [
        r for r in records
        if (outcome is None or r.get("outcome") == outcome)
        and (tactic is None or r.get("tactic") == tactic)
        and (source is None or r.get("source") == source)
    ]
    total_matching = len(matching)
    page = matching[offset:offset + limit]
    filters = {"outcome": outcome, "tactic": tactic, "source": source}
    return {
        "records": page,
        "records_returned": len(page),
        "total_matching": total_matching,
        "corrupt_lines": corrupt,
        "log_present": present,
        "filters": filters,
        "limit": limit,
        "offset": offset,
        "note": ("Measurement on logged attempts only: a closed record is "
                 "not kernel-verified; none_within_bound is not a proof. "
                 "The source log is never modified."),
    }


def _is_plain_int(value) -> bool:
    """True iff ``value`` is an int but not a bool (bools are ints)."""
    return isinstance(value, int) and not isinstance(value, bool)


def _validate_record_payload(record) -> StatementRecord:
    """Fail-closed validation of the serialized ``record`` payload."""
    if not isinstance(record, dict):
        raise ValueError("record must be a dict")
    expected = {"source_text", "parser", "canonical", "proposition_hash",
                "lean_statement", "fidelity_ok", "recorded_at"}
    if set(record) != expected:
        raise ValueError(f"record keys must be exactly {sorted(expected)}")
    for key in ("source_text", "parser", "canonical", "proposition_hash",
                "lean_statement", "recorded_at"):
        if not isinstance(record[key], str):
            raise ValueError(f"record.{key} must be a str")
    if not isinstance(record["fidelity_ok"], bool):
        raise ValueError("record.fidelity_ok must be a bool")
    return StatementRecord(**record)


def _validate_metrics_payload(metrics) -> dict:
    """Fail-closed validation of the serialized ``kernel_metrics``.

    Besides the structure, the documented counter invariants are
    enforced: with an injected kernel check ``total == attempted +
    skipped_not_attempted`` and ``attempted == accepted + rejected +
    error``; without one ``total == not_checked`` and every other
    counter is 0.
    """
    if (not isinstance(metrics, dict)
            or set(metrics) != set(_KERNEL_METRIC_KEYS)):
        raise ValueError(
            f"kernel_metrics keys must be exactly "
            f"{sorted(_KERNEL_METRIC_KEYS)}")
    for key in _KERNEL_METRIC_KEYS:
        if not _is_plain_int(metrics[key]) or metrics[key] < 0:
            raise ValueError(
                f"kernel_metrics.{key} must be a non-negative int")
    if metrics["not_checked"]:
        if (metrics["total"] != metrics["not_checked"]
                or any(metrics[key] for key in (
                    "attempted", "skipped_not_attempted", "accepted",
                    "rejected", "error"))):
            raise ValueError(
                "kernel_metrics inconsistent: without a kernel check "
                "total must equal not_checked and all other counters 0")
    elif (metrics["total"] != metrics["attempted"]
          + metrics["skipped_not_attempted"]
          or metrics["attempted"] != metrics["accepted"]
          + metrics["rejected"] + metrics["error"]):
        raise ValueError(
            "kernel_metrics inconsistent: total must equal attempted + "
            "skipped_not_attempted and attempted must equal accepted + "
            "rejected + error")
    return dict(metrics)


def _validate_candidates_payload(candidates, metrics) -> list:
    """Fail-closed validation of the serialized ``candidates`` list.

    The entries must be consistent with the validated
    ``kernel_metrics``: one entry per ladder candidate, and the
    ``kernel_checked`` labels count exactly to the metrics (``True`` to
    ``accepted``, ``None`` to ``not_checked``, ``"not_attempted"`` to
    ``skipped_not_attempted``, ``False`` to ``rejected + error`` — an
    errored check is recorded as ``False`` but counted under ``error``).
    """
    if not isinstance(candidates, list):
        raise ValueError("candidates must be a list")
    counts = {None: 0, True: 0, False: 0, "not_attempted": 0}
    for entry in candidates:
        if not isinstance(entry, dict):
            raise ValueError("candidate entries must be dicts")
        if set(entry) != {"tactic", "detail", "origin", "kernel_checked"}:
            raise ValueError(
                "candidate keys must be exactly "
                "['detail', 'kernel_checked', 'origin', 'tactic']")
        for key in ("tactic", "detail", "origin"):
            if not isinstance(entry[key], str):
                raise ValueError(f"candidate.{key} must be a str")
        label = entry["kernel_checked"]
        if not (label is None or isinstance(label, bool)
                or label == "not_attempted"):
            raise ValueError(
                f"candidate.kernel_checked must be one of "
                f"{_KERNEL_CHECKED_LABELS}")
        counts[label] += 1
    if len(candidates) != metrics["total"]:
        raise ValueError(
            "candidates length must equal kernel_metrics.total")
    if (counts[None] != metrics["not_checked"]
            or counts["not_attempted"] != metrics["skipped_not_attempted"]
            or counts[True] != metrics["accepted"]
            or counts[False] != metrics["rejected"] + metrics["error"]):
        raise ValueError(
            "candidate kernel_checked labels inconsistent with "
            "kernel_metrics")
    return [dict(entry) for entry in candidates]


def _validate_report_payload(data) -> dict:
    """Fail-closed validation of a raw serialized report payload.

    Raises ``ValueError`` on any structural violation (wrong keys, wrong
    types, out-of-range values, unknown schema version) or invariant
    violation (inconsistent ``kernel_metrics`` or candidate labels);
    returns the payload unchanged otherwise. Honest labels are carried
    through verbatim: ``formally_verified`` stays a plain bool (true only
    via an injected kernel check) and the ``status``/``note`` labels
    (``none_within_bound`` is not a proof) are preserved.
    """
    if not isinstance(data, dict):
        raise ValueError("report payload must be a dict")
    expected = {"schema", "record", "bound", "status", "counterexample",
                "warned", "warning", "candidates", "formally_verified",
                "attempts_logged", "note", "kernel_metrics"}
    if set(data) != expected:
        raise ValueError(f"report keys must be exactly {sorted(expected)}")
    if (not _is_plain_int(data["schema"])
            or data["schema"] != REPORT_SCHEMA_VERSION):
        raise ValueError(f"schema must be {REPORT_SCHEMA_VERSION}")
    _validate_record_payload(data["record"])
    bound = data["bound"]
    if not _is_plain_int(bound) or not 0 <= bound <= MAX_BOUND:
        raise ValueError(f"bound must be an int in 0..{MAX_BOUND}")
    status = data["status"]
    if not isinstance(status, str) or status not in _REPORT_STATUSES:
        raise ValueError(f"status must be one of {sorted(_REPORT_STATUSES)}")
    counterexample = data["counterexample"]
    if counterexample is not None and not isinstance(counterexample, dict):
        raise ValueError("counterexample must be a dict or None")
    if not isinstance(data["warned"], bool):
        raise ValueError("warned must be a bool")
    warning = data["warning"]
    if warning is not None and not isinstance(warning, str):
        raise ValueError("warning must be a str or None")
    if not isinstance(data["formally_verified"], bool):
        raise ValueError("formally_verified must be a bool")
    attempts_logged = data["attempts_logged"]
    if not _is_plain_int(attempts_logged) or attempts_logged < 0:
        raise ValueError("attempts_logged must be a non-negative int")
    if not isinstance(data["note"], str):
        raise ValueError("note must be a str")
    metrics = _validate_metrics_payload(data["kernel_metrics"])
    _validate_candidates_payload(data["candidates"], metrics)
    return data


def report_to_dict(report: SearchReport) -> dict:
    """Export a ``SearchReport`` as a JSON-safe dict (schema v1).

    The payload carries every field of the report plus a ``schema``
    version tag, so it can be serialized with ``json.dumps`` and later
    restored with ``report_from_dict``. Validation is fail-closed on
    both sides: ``report_to_dict`` raises ``ValueError`` if the report
    does not satisfy the schema invariants (reports produced by
    ``search_statement`` always do), so it never emits a payload that
    ``report_from_dict`` would reject.

    Honest labels are preserved verbatim: ``formally_verified`` is true
    only when an injected Lean kernel check accepted a candidate,
    ``none_within_bound`` is not a proof, and ``kernel_metrics`` are
    measurements only, never proof.
    """
    if not isinstance(report, SearchReport):
        raise ValueError("report must be a SearchReport")
    data = {
        "schema": REPORT_SCHEMA_VERSION,
        "record": {
            "source_text": report.record.source_text,
            "parser": report.record.parser,
            "canonical": report.record.canonical,
            "proposition_hash": report.record.proposition_hash,
            "lean_statement": report.record.lean_statement,
            "fidelity_ok": report.record.fidelity_ok,
            "recorded_at": report.record.recorded_at,
        },
        "bound": report.bound,
        "status": report.status,
        "counterexample": report.counterexample,
        "warned": report.warned,
        "warning": report.warning,
        "candidates": [dict(entry) for entry in report.candidates],
        "formally_verified": report.formally_verified,
        "attempts_logged": report.attempts_logged,
        "note": report.note,
        "kernel_metrics": dict(report.kernel_metrics),
    }
    _validate_report_payload(data)
    return data


def report_from_dict(data: dict) -> SearchReport:
    """Restore a ``SearchReport`` from a ``report_to_dict`` payload.

    Validation is strict and fail-closed: any structural violation
    (wrong keys, wrong types, out-of-range values, unknown schema
    version) or invariant violation (inconsistent ``kernel_metrics`` or
    candidate labels) raises ``ValueError`` instead of guessing or
    partially accepting the payload.

    Honest labels are unchanged by the round-trip: a restored report
    with ``formally_verified`` true still owes that status to an
    injected kernel check, and ``none_within_bound`` is still not a
    proof.
    """
    _validate_report_payload(data)
    return SearchReport(
        record=_validate_record_payload(data["record"]),
        bound=data["bound"],
        status=data["status"],
        counterexample=data["counterexample"],
        warned=data["warned"],
        warning=data["warning"],
        candidates=[dict(entry) for entry in data["candidates"]],
        formally_verified=data["formally_verified"],
        attempts_logged=data["attempts_logged"],
        note=data["note"],
        kernel_metrics=dict(data["kernel_metrics"]),
    )


def append_report_log(
    report: SearchReport,
    report_log: str | Path,
) -> dict:
    """Append-only JSONL persistence of a ``SearchReport`` (hardening slice).

    Serializes the report with ``report_to_dict`` (schema v1) and appends
    one JSONL line to ``report_log``. The file is opened in append mode
    only: existing content is never truncated or overwritten, so the log
    is a pure append-only history of search reports. Each line is exactly
    the payload ``report_from_dict`` accepts, so a logged line can be
    restored losslessly.

    Honest labels are preserved verbatim in each line:
    ``formally_verified`` is true only when an injected Lean kernel check
    accepted a candidate, ``status``/``note`` keep their honest labels
    (``none_within_bound`` is not a proof), and ``kernel_metrics`` are
    measurements only, never proof.

    Validation is fail-closed: ``report_to_dict`` raises ``ValueError``
    if the report does not satisfy the schema invariants, and this happens
    BEFORE anything is written — the log is never modified on a validation
    failure. Returns a small receipt dict (measurements only, never proof).
    """
    payload = report_to_dict(report)  # fail-closed: raises before any write
    p = Path(report_log)
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open("a", encoding="utf-8") as f:
        f.write(json.dumps(payload, sort_keys=True) + "\n")
    return {
        "report_log": str(report_log),
        "schema": REPORT_SCHEMA_VERSION,
        "appended": True,
        "proposition_hash": report.record.proposition_hash,
        "status": report.status,
        "formally_verified": report.formally_verified,
        "note": (
            "Append-only persistence of a search report (schema v1): "
            "existing content is never overwritten. formally_verified is "
            "true only via an injected Lean kernel check; "
            "none_within_bound is not a proof; kernel_metrics are "
            "measurements only, never proof."),
    }

