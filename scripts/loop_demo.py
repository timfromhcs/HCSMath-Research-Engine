#!/usr/bin/env python3
"""End-to-end demo of the bounded proof loop (plan V12 Q-V12-17).

Runs `hcsmath.runner.run_loop` on a handful of Mathlib-free core lemmas with the
real `lake env lean` kernel check, and appends every attempt to a JSONL ledger.

Honest scope: these are elementary arithmetic facts. The point is *pipeline*
evidence (proposal -> kernel -> ledger), not mathematical novelty.

Usage:
    PYTHONPATH=src python scripts/loop_demo.py [--ledger PATH] [--timeout 180]
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from hcsmath.attempts import summarize_campaign  # noqa: E402
from hcsmath.kernel_check import make_lean_checker  # noqa: E402
from hcsmath.runner import StrategyResult, Target, run_loop  # noqa: E402

TARGETS = [
    Target("demo_add", "theorem demo_add : 2 + 2 = 4"),
    Target("demo_zero", "theorem demo_zero : ∀ n : Nat, n + 0 = n"),
    Target("demo_mul", "theorem demo_mul : 3 * 4 = 12"),
    Target("demo_pow", "theorem demo_pow : 2 ^ 10 = 1024"),
    Target("demo_mod", "theorem demo_mod : 10 % 3 = 1"),
]


def decide(_t: Target) -> StrategyResult:
    return StrategyResult(True, "decide", detail="decide", duration_ms=0)


def rfl(_t: Target) -> StrategyResult:
    return StrategyResult(True, "rfl", detail="rfl", duration_ms=0)


def omega(_t: Target) -> StrategyResult:
    return StrategyResult(True, "omega", detail="omega", duration_ms=0)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ledger", default=str(ROOT / "research" / "ledger" /
                                           "loop_demo_2026-12-18.jsonl"))
    ap.add_argument("--timeout", type=int, default=180)
    args = ap.parse_args(argv)

    ledger = Path(args.ledger)
    ledger.parent.mkdir(parents=True, exist_ok=True)
    checker = make_lean_checker(timeout_s=args.timeout,
                                lake_project=ROOT / "lean")
    result = run_loop(
        TARGETS,
        [("decide", decide), ("rfl", rfl), ("omega", omega)],
        checker,
        ledger_path=ledger,
        max_attempts=3,
        loop="A",
        prize_trace_id="demo-core-arithmetic",
    )
    print(f"closed:  {result.closed}")
    print(f"blocked: {result.blocked}")
    print(f"attempts: {result.attempts}")
    summary = summarize_campaign(ledger)
    print(f"ledger rows: {summary['total']} (corrupt {summary['corrupt_lines']}), "
          f"by_tactic={summary['by_tactic']}, by_outcome={summary['by_outcome']}")
    # Exit non-zero only when the *pipeline* failed to close everything with the
    # three simple strategies; a wrong target is a legitimate block, not a crash.
    return 0 if result.closed else 1


if __name__ == "__main__":
    raise SystemExit(main())
