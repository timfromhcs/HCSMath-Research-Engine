"""Autonomous research pipeline handlers for ``agents.LoopRunner``.

Wires ``SELECT`` -> ``COUNTEREXAMPLE`` -> ``VERIFY`` (attempt logging)
using ``TheoremDB``, ``fidelity.check_fidelity``,
``counterexample.search_counterexample``, and ``attempts.append_attempts``.
Never marks anything ``formally_verified`` without a Lean kernel check.
"""
from __future__ import annotations

from pathlib import Path

from .attempts import AttemptRecord, append_attempts, statement_hash
from .counterexample import search_counterexample
from .db import Status, TheoremDB
from .fidelity import check_fidelity
from .translator import to_lean


def _valid_id(value) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def build_research_handlers(
    db: TheoremDB,
    bound: int = 20,
    attempt_log: str | Path | None = None,
    seen_ids: set[int] | None = None,
) -> dict:
    """Return LoopRunner stage handlers for conjecture triage & search."""

    def select_handler(ctx: dict) -> dict:
        conjectures = [
            r for r in db.list(status=Status.CONJECTURE)
            if seen_ids is None or r.id not in seen_ids
        ]
        if not conjectures:
            return {"selected": None}
        rec = conjectures[0]
        if seen_ids is not None and rec.id is not None:
            seen_ids.add(rec.id)
        lean_stmt = to_lean(rec.statement)
        fid = check_fidelity(rec.statement, lean_stmt)
        return {
            "selected": {
                "id": rec.id,
                "title": rec.title,
                "lean": lean_stmt,
                "fidelity_ok": fid.ok,
                "proposition_hash": rec.proposition_hash,
            },
            "_selected_node": rec.statement,
        }

    def counterexample_handler(ctx: dict) -> dict:
        sel = ctx.get("selected")
        node = ctx.get("_selected_node")
        if not isinstance(sel, dict) or node is None:
            return {"counterexample": None}
        res = search_counterexample(node, bound=bound)
        warned = res.bound_coupling_warning is not None
        # Auditor A14-4: fidelity_ok=False (Lean round-trip mismatch)
        # must never refute/close on bounded evidence alone.
        fidelity_ok = sel.get("fidelity_ok") is True
        # Auditor A18-5: bool is not a usable id (True is not 1 here).
        sel_id = sel.get("id")
        if (res.status == "counterexample_found" and not warned
                and fidelity_ok and _valid_id(sel_id)):
            db.update_status(sel_id, Status.REFUTED)
        return {
            "counterexample": {
                "status": res.status,
                "counterexample": res.counterexample,
                "bound": res.bound,
                "warned": warned,
                "warning": res.bound_coupling_warning,
                "fidelity_ok": fidelity_ok,
            }
        }

    def verify_handler(ctx: dict) -> dict:
        sel = ctx.get("selected")
        ce = ctx.get("counterexample")
        if not isinstance(sel, dict) or not isinstance(ce, dict):
            return {"attempts_logged": 0}
        if attempt_log is None:
            return {"attempts_logged": 0}
        # Auditor A18-5: malformed selected/counterexample shapes degrade
        # to goals/skip instead of AttributeError/TypeError.
        if not isinstance(sel.get("lean"), str):
            return {"attempts_logged": 0, "skipped": "malformed_selected"}
        ce_status = ce.get("status")
        if not isinstance(ce_status, str):
            ce_status = "unknown"
        ce_warning = ce.get("warning")
        if not isinstance(ce_warning, str):
            ce_warning = None
        # Auditor A17-5/A18-5: only explicit False is unwarned; missing
        # or non-bool warned degrades to goals.
        warned = ce.get("warned") is False
        fidelity_ok = ce.get("fidelity_ok") is True
        # Auditor A14-4: "closed" requires unwarned + fidelity_ok;
        # the warning text is logged in detail, not dropped.
        outcome = (
            "closed"
            if (ce_status == "counterexample_found" and warned
                and fidelity_ok)
            else "goals"
        )
        # Auditor A16-3: bounded-search "closed" is labelled as such
        # in detail, distinct from REPL zero-goals "closed".
        detail = (f"bounded_refutation:{ce_status}" if outcome == "closed"
                  else ce_warning or ce_status)
        if ce.get("fidelity_ok") is not True:
            detail = f"fidelity_mismatch: {detail}"
        rec = AttemptRecord(
            statement_hash=statement_hash(sel["lean"]),
            tactic="bounded_search",
            outcome=outcome,
            depth=1,
            source="pipeline",
            detail=detail,
        )
        n = append_attempts(attempt_log, [rec])
        return {"attempts_logged": n}

    return {
        "SELECT": select_handler,
        "COUNTEREXAMPLE": counterexample_handler,
        "VERIFY": verify_handler,
    }


def run_autonomous_batch(
    db: TheoremDB,
    bound: int = 20,
    attempt_log: str | Path | None = None,
    max_items: int = 10,
) -> dict:
    """Process up to ``max_items`` CONJECTURE records in ``TheoremDB``."""
    from .agents import LoopRunner

    if max_items < 1:
        raise ValueError("max_items must be >= 1")
    seen_ids: set[int] = set()
    processed = 0
    refuted = 0
    failures = 0
    for _ in range(max_items):
        runner = LoopRunner(
            handlers=build_research_handlers(
                db, bound=bound, attempt_log=attempt_log, seen_ids=seen_ids
            )
        )
        report = runner.loop_once(iterations=1)
        failures += len(report.failures)
        if not runner.context.get("selected"):
            break
        processed += 1
        ce = runner.context.get("counterexample") or {}
        sel_ctx = runner.context.get("selected") or {}
        if (ce.get("status") == "counterexample_found" and not ce.get("warned")
                and ce.get("fidelity_ok") is True
                and sel_ctx.get("id") is not None):
            refuted += 1
    remaining = len(db.list(status=Status.CONJECTURE))
    return {
        "processed": processed,
        "refuted": refuted,
        "remaining_conjectures": remaining,
        "failures": failures,
    }
