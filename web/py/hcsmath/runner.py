"""Bounded proof-attempt loop (plan V12 section 8.3, Q-V12-16).

The loop is deliberately dumb and dependency-injected:

* a **target** is a named Lean command string plus its statement hash;
* a **strategy** is a callable ``(target) -> StrategyResult`` that *proposes* a
  proof attempt (tactic ladder, local model, retrieval, …);
* a **kernel check** is a callable ``(target, result) -> bool`` that is the only
  thing allowed to declare success (in production this shells out to `lean` and
  the axiom sweep; in tests it is a stub);
* every attempt is appended to the attempt ledger as an `AttemptRecord`, so the
  loop's history is auditable even when it fails.

Hard rules (G15/G16): at most ``max_attempts`` strategies per target
(circuit breaker), a refused kernel check never marks a target closed, and the
loop never writes into ``lean/``.
"""
from __future__ import annotations

from collections.abc import Callable, Iterable, Sequence
from dataclasses import dataclass, field
from pathlib import Path

from .attempts import AttemptRecord, append_attempts, statement_hash


@dataclass(frozen=True)
class Target:
    """One proof obligation."""

    name: str
    command: str  # the Lean statement text to prove
    module: str = ""  # where a successful proof would be placed

    @property
    def hash(self) -> str:
        return statement_hash(self.command)


@dataclass(frozen=True)
class StrategyResult:
    """What a strategy proposes; never a proof claim on its own."""

    ok: bool
    tactic: str
    detail: str = ""
    duration_ms: int = -1
    capacity_peak_gb: float = 0.0


@dataclass
class LoopResult:
    closed: list[str] = field(default_factory=list)
    rejected: list[str] = field(default_factory=list)
    blocked: list[str] = field(default_factory=list)
    attempts: int = 0

    @property
    def all_handled(self) -> bool:
        return len(self.closed) + len(self.blocked) == len(self.rejected) + \
            len(self.closed) + len(self.blocked)


Strategy = Callable[[Target], StrategyResult]
KernelCheck = Callable[[Target, StrategyResult], bool]


def run_loop(
    targets: Sequence[Target],
    strategies: Iterable[tuple[str, Strategy]],
    kernel_check: KernelCheck,
    ledger_path: str | Path | None = None,
    max_attempts: int = 3,
    loop: str = "A",
    prize_trace_id: str = "",
) -> LoopResult:
    """Try each strategy per target, stop at the first kernel-checked success."""
    if max_attempts < 1:
        raise ValueError("max_attempts must be >= 1")
    strategies = list(strategies)
    if not strategies:
        raise ValueError("at least one strategy is required")
    result = LoopResult()
    for target in targets:
        closed = False
        for index, (label, strategy) in enumerate(strategies[:max_attempts]):
            proposal = strategy(target)
            result.attempts += 1
            if proposal.ok and kernel_check(target, proposal):
                if ledger_path is not None:
                    append_attempts(ledger_path, [AttemptRecord(
                        statement_hash_value_or_raise(target.hash),
                        proposal.tactic or label, "closed", index,
                        source="pipeline", detail=proposal.detail,
                        loop=loop, prize_trace_id=prize_trace_id,
                        capacity_peak_gb=proposal.capacity_peak_gb,
                        duration_ms=proposal.duration_ms)])
                result.closed.append(target.name)
                closed = True
                break
            outcome = "goals" if proposal.ok else "error"
            if ledger_path is not None:
                append_attempts(ledger_path, [AttemptRecord(
                    statement_hash_value_or_raise(target.hash),
                    proposal.tactic or label, outcome, index,
                    source="pipeline", detail=proposal.detail,
                    loop=loop, prize_trace_id=prize_trace_id,
                    capacity_peak_gb=proposal.capacity_peak_gb,
                    duration_ms=proposal.duration_ms)])
            result.rejected.append(f"{target.name}:{label}")
        if not closed:
            result.blocked.append(target.name)
    return result


def statement_hash_value_or_raise(value: str) -> str:
    """Guard: the loop must never append a malformed statement hash."""
    if len(value) != 64 or any(c not in "0123456789abcdef" for c in value):
        raise ValueError(f"invalid statement hash in loop: {value!r}")
    return value
