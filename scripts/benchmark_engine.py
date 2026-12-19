#!/usr/bin/env python3
"""Measure local engine operations and process startup without changing state."""
from __future__ import annotations

import argparse
import json
import platform
import statistics
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from hcsmath.api import tool_definitions  # noqa: E402
from hcsmath.counterexample import search_counterexample  # noqa: E402
from hcsmath.translator import parse_natural_language, to_lean  # noqa: E402


def measure(fn, runs: int) -> dict:
    fn()
    samples = []
    for _ in range(runs):
        start = time.perf_counter_ns()
        fn()
        samples.append((time.perf_counter_ns() - start) / 1_000_000)
    samples.sort()
    return {"runs": runs, "median_ms": round(statistics.median(samples), 4),
            "p95_ms": round(samples[min(runs - 1, (95 * runs - 1) // 100)], 4)}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--runs", type=int, default=100)
    parser.add_argument("--startup-runs", type=int, default=3)
    parser.add_argument("--output", type=Path)
    parser.add_argument("--compare", type=Path)
    args = parser.parse_args(argv)
    if not 1 <= args.runs <= 1000 or not 1 <= args.startup_runs <= 20:
        parser.error("runs must be 1..1000 and startup-runs 1..20")
    statement = "for all natural n, n + 1 = n"

    def startup():
        subprocess.run([sys.executable, "-m", "hcsmath", "agent", "doctor"],
                       cwd=ROOT, env={**__import__("os").environ, "PYTHONPATH": str(ROOT / "src")},
                       stdout=subprocess.DEVNULL, check=True, timeout=30)

    report = {"schema": 1, "python": platform.python_version(),
              "platform": platform.platform(),
              "measurements": {
                  "parse_render": measure(lambda: to_lean(parse_natural_language(statement)), args.runs),
                  "tool_definitions": measure(tool_definitions, args.runs),
                  "counterexample_bound_20": measure(
                      lambda: search_counterexample(parse_natural_language(statement), 20), args.runs),
                  "process_startup": measure(startup, args.startup_runs)}}
    if args.compare:
        old = json.loads(args.compare.read_text(encoding="utf-8"))
        if old.get("schema") != 1:
            parser.error("unsupported baseline schema")
        report["baseline_median_ratio"] = {
            name: round(old["measurements"][name]["median_ms"] / value["median_ms"], 3)
            for name, value in report["measurements"].items()
            if name in old.get("measurements", {}) and value["median_ms"] > 0}
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
