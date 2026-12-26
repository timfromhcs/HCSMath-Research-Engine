"""Budgeted REPL tactic search (PLAN V3 Phase B foundation).

Depth-limited search over a fixed tactic ladder against a live Lean
REPL session: open a goal at a placeholder proof, try tactics, follow
remaining goals one level deeper. The result is a *candidate tactic
script* with a full attempt log — evidence only. Acceptance still
requires writing the candidate into a file and passing
``kernel.kernel_check`` + ``axiom_audit`` (see ADR-001). No attempt
is ever reported as a proof here.
"""
from __future__ import annotations

from .repl_adapter import LeanReplSession, ReplError, find_repl_cmd

DEFAULT_LADDER = ("exact trivial", "omega", "grind", "decide", "simp", "aesop")

# Auditor F-H31 (hunt26, 2026-12-18): work parameters are clamped at the
# search boundary. The API schema already declares these bounds, but direct
# callers / other surfaces previously passed them through unchecked.
MAX_DEPTH = 2
MAX_BUDGET = 256
MAX_LADDER = 32
MAX_TIMEOUT_S = 600


def _outcome(resp: dict) -> tuple[str, int]:
    messages = resp.get("messages") or []
    if any(m.get("severity") == "error" for m in messages):
        return "error", -1
    goals = resp.get("goals")
    if goals is None:
        return "unknown", -1
    return ("closed" if len(goals) == 0 else "goals"), len(goals)


def tactic_search(theorem_cmd: str, ladder=DEFAULT_LADDER, max_depth: int = 2,
                  budget: int = 32, session_factory=None,
                  timeout_s: float = 120, attempt_log=None,
                  source: str = "ladder") -> dict:
    """Try ladder tactics (depth <= max_depth) on one REPL goal.

    ``theorem_cmd`` must contain a placeholder proof so the REPL
    returns a proofState. Returns an evidence dict with every attempt
    logged; ``found`` is a candidate tactic list or None."""
    # F-H31: reject out-of-range work parameters before any REPL/frontier
    # work (bool is not an acceptable int here).
    if (isinstance(max_depth, bool) or not isinstance(max_depth, int)
            or not 1 <= max_depth <= MAX_DEPTH):
        raise ValueError(f"max_depth must be an int in 1..{MAX_DEPTH}")
    if (isinstance(budget, bool) or not isinstance(budget, int)
            or not 1 <= budget <= MAX_BUDGET):
        raise ValueError(f"budget must be an int in 1..{MAX_BUDGET}")
    if len(ladder) > MAX_LADDER:
        raise ValueError(f"ladder must have at most {MAX_LADDER} entries")
    try:
        timeout_value = float(timeout_s)
    except (TypeError, ValueError):
        raise ValueError(f"timeout_s must be a number in (0, {MAX_TIMEOUT_S}]") from None
    if isinstance(timeout_s, bool) or not 0 < timeout_value <= MAX_TIMEOUT_S:
        raise ValueError(f"timeout_s must be in (0, {MAX_TIMEOUT_S}]")
    ev = {"status": "pending_verification", "formally_verified": False,
          "attempts": [], "found": None, "budget": int(budget)}
    if session_factory is None:
        cmd = find_repl_cmd()
        if not cmd:
            ev["repl_available"] = False
            ev["note"] = "lean REPL not found; search unavailable (fail-closed)"
            return ev
        session_factory = lambda: LeanReplSession(cmd, timeout_s=timeout_s)  # noqa: E731
    attempts = ev["attempts"]

    def _log(entry: dict) -> None:
        if attempt_log is None:
            return
        from .attempts import AttemptRecord, append_attempts, statement_hash
        append_attempts(attempt_log, [AttemptRecord(
            statement_hash=statement_hash(theorem_cmd),
            tactic=entry["tactics"][-1], outcome=entry["outcome"],
            depth=len(entry["tactics"]), source=source)])

    try:
        with session_factory() as s:
            opened = s.command(theorem_cmd)
            sorries = opened.get("sorries") or []
            if not sorries or "proofState" not in sorries[0]:
                ev["note"] = f"no proofState in REPL response: {opened}"
                return ev
            root_state = sorries[0]["proofState"]
            frontier = [(root_state, [])]  # (proofState, tactics so far)
            for _depth in range(max(1, int(max_depth))):
                next_frontier = []
                for state, prefix in frontier:
                    for tac in ladder:
                        if len(attempts) >= budget:
                            ev["note"] = "budget exhausted"
                            return ev
                        try:
                            resp = s.tactic(tac, state)
                        except ReplError as e:
                            entry = {"tactics": prefix + [tac],
                                     "outcome": "error", "detail": str(e)}
                            attempts.append(entry)
                            _log(entry)
                            continue
                        outcome, ngoals = _outcome(resp)
                        entry = {"tactics": prefix + [tac], "outcome": outcome}
                        if ngoals >= 0:
                            entry["goals"] = ngoals
                        attempts.append(entry)
                        _log(entry)
                        if outcome == "closed":
                            ev["found"] = prefix + [tac]
                            ev["note"] = ("Candidate tactic script found by "
                                          "search; NOT verified - run "
                                          "kernel_check + axiom_audit on the "
                                          "assembled file.")
                            return ev
                        if outcome == "goals" and isinstance(
                                resp.get("proofState"), int):
                            next_frontier.append(
                                (resp["proofState"], prefix + [tac]))
                frontier = next_frontier
                if not frontier:
                    break
    except ReplError as e:
        ev["note"] = f"REPL session failed: {e}"
        return ev
    ev["note"] = "budget/depth exhausted without closing the goal (evidence only)"
    return ev
