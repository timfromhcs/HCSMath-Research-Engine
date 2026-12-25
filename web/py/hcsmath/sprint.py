"""Statement sprint: harvested statements -> loop -> ledger -> report (plan V12 8.x).

Connects the offline harvester (`harvest.py`) to the bounded loop
(`runner.py`): every candidate statement becomes a `Target` whose command is
``theorem <name> : <statement>``; a small tactic ladder proposes proofs; the
injected kernel check is the only thing that may close a target. Every attempt
lands in the ledger.

Nothing here is a proof claim: the report lists closed/blocked targets and the
ledger rows, and only the kernel check decides `closed`.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from .attempts import summarize_campaign
from .runner import StrategyResult, Target, run_loop


@dataclass
class SprintReport:
    closed: list[str] = field(default_factory=list)
    blocked: list[str] = field(default_factory=list)
    attempts: int = 0
    ledger: str = ""

    def to_dict(self) -> dict:
        return {"closed": list(self.closed), "blocked": list(self.blocked),
                "attempts": self.attempts, "ledger": self.ledger}


def _decide(_t: Target) -> StrategyResult:
    return StrategyResult(True, "decide", detail="decide")


def _rfl(_t: Target) -> StrategyResult:
    return StrategyResult(True, "rfl", detail="rfl")


def _omega(_t: Target) -> StrategyResult:
    return StrategyResult(True, "omega", detail="omega")


DEFAULT_STRATEGIES: tuple[tuple[str, Callable[[Target], StrategyResult]], ...] = (
    ("decide", _decide), ("rfl", _rfl), ("omega", _omega),
)


def statements_to_targets(statements: Iterable[tuple[str, str]]) -> list[Target]:
    """(name, statement) pairs -> Targets with a clean Lean command."""
    targets: list[Target] = []
    seen: set[str] = set()
    for name, statement in statements:
        clean = (name or "").strip().replace(" ", "_")
        stmt = (statement or "").strip().rstrip(".")
        if not clean or not stmt:
            continue
        if clean in seen:
            clean = f"{clean}_{len(targets)}"
        seen.add(clean)
        targets.append(Target(clean, f"theorem {clean} : {stmt}"))
    return targets


def run_sprint(
    statements: Sequence[tuple[str, str]],
    kernel_check: Callable[[Target, StrategyResult], bool],
    ledger_path: str | Path,
    max_attempts: int = 3,
    strategies=None,
) -> SprintReport:
    """Run the loop over the statements and summarise the ledger."""
    targets = statements_to_targets(statements)
    report = SprintReport(ledger=str(ledger_path))
    if not targets:
        return report
    result = run_loop(
        targets,
        strategies or DEFAULT_STRATEGIES,
        kernel_check,
        ledger_path=ledger_path,
        max_attempts=max_attempts,
        loop="A",
    )
    report.closed = list(result.closed)
    report.blocked = list(result.blocked)
    report.attempts = result.attempts
    return report


def ledger_summary(ledger_path: str | Path) -> dict:
    """Measurements over the sprint ledger (never proof claims)."""
    return summarize_campaign(ledger_path)
