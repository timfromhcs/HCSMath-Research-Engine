#!/usr/bin/env python3
"""Run one bounded loop iteration (recorded no-ops by default, or --research).

Usage:
  python3 scripts/loop_once.py [checkpoint.json]
  python3 scripts/loop_once.py --research [--bound 20] [--attempt-log attempts.jsonl]
  python3 scripts/loop_once.py checkpoint.json --resume

Without ``--resume`` the checkpoint argument is **write-only**: the run
starts fresh and writes a checkpoint at the end. With ``--resume`` the
checkpoint is loaded first (queue, context, circuit-breaker state) and
written back after the iteration.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.agents import LoopRunner  # noqa: E402


def run_cli(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("checkpoint", nargs="?", default=None)
    ap.add_argument("--research", action="store_true",
                    help="wire SELECT/COUNTEREXAMPLE/VERIFY against a seeded TheoremDB")
    ap.add_argument("--bound", type=int, default=20)
    ap.add_argument("--attempt-log", default="attempts.jsonl",
                    help="SO-RSI attempt ledger (default: attempts.jsonl; empty disables)")
    ap.add_argument("--resume", action="store_true",
                    help="load the checkpoint first (requires the checkpoint path)")
    args = ap.parse_args(argv)
    if args.resume and not args.checkpoint:
        ap.error("--resume requires a checkpoint path")

    def make_runner(handlers):
        if args.resume:
            runner = LoopRunner.recover(args.checkpoint, handlers=handlers)
            runner.attempt_log = Path(args.attempt_log) if args.attempt_log else None
            return runner
        return LoopRunner(handlers=handlers, attempt_log=args.attempt_log)

    if args.research:
        from hcsmath.db import Status, TheoremDB
        from hcsmath.pipeline import build_research_handlers
        from hcsmath.translator import parse_lean

        with TheoremDB() as db:
            db.add(
                "seed_add_comm",
                parse_lean("∀ a b : Nat, a + b = b + a"),
                status=Status.CONJECTURE,
            )
            handlers = build_research_handlers(
                db, bound=args.bound, attempt_log=args.attempt_log
            )
            runner = make_runner(handlers)
            report = runner.loop_once(iterations=1)
    else:
        runner = make_runner(None)
        report = runner.loop_once(iterations=1)

    for r in report.records:
        print(f"{r.stage}: {r.status}" + (f" ({r.error})" if r.error else ""))
    if report.so_rsi:
        print(json.dumps({"so_rsi": report.so_rsi}, indent=2, sort_keys=True))
    if args.checkpoint:
        runner.checkpoint(args.checkpoint)
        print(f"checkpoint written: {args.checkpoint}")
    # Circuit-broken stages record "blocked" (no "failed" record in this
    # run, e.g. after --resume from a checkpoint), so they must also yield a
    # non-zero exit code instead of silently succeeding.
    blocked = [r for r in report.records if r.status == "blocked"]
    return 1 if report.failures or blocked else 0


if __name__ == "__main__":
    raise SystemExit(run_cli())
