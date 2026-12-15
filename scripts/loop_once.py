#!/usr/bin/env python3
"""Run one bounded loop iteration (all stages, recorded no-op handlers).
Usage: python3 scripts/loop_once.py [checkpoint.json]"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.agents import LoopRunner

if __name__ == "__main__":
    runner = LoopRunner()
    report = runner.loop_once(iterations=1)
    for r in report.records:
        print(f"{r.stage}: {r.status}" + (f" ({r.error})" if r.error else ""))
    if len(sys.argv) > 1:
        runner.checkpoint(sys.argv[1])
        print(f"checkpoint written: {sys.argv[1]}")
    raise SystemExit(1 if report.failures else 0)
