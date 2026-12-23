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
    # Record the warmup as the cold sample instead of discarding it
    # (V16-A10 note 1; V16-4 acceptance requires cold/warm separation).
    start = time.perf_counter_ns()
    fn()
    warmup_ms = round((time.perf_counter_ns() - start) / 1_000_000, 4)
    samples = []
    for _ in range(runs):
        start = time.perf_counter_ns()
        fn()
        samples.append((time.perf_counter_ns() - start) / 1_000_000)
    samples.sort()
    p95_index = min(runs - 1, (95 * runs - 1) // 100)
    return {"runs": runs, "warmup_ms": warmup_ms,
            "median_ms": round(statistics.median(samples), 4),
            "p95_ms": round(samples[p95_index], 4),
            "min_ms": round(samples[0], 4), "max_ms": round(samples[-1], 4),
            # Below n=20 the nearest-rank p95 is the max; label honestly.
            "p95_label": "p95" if runs >= 20 else "max"}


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

    try:
        rev = subprocess.run(["git", "rev-parse", "HEAD"], cwd=ROOT,
                             capture_output=True, text=True, timeout=10,
                             check=True).stdout.strip()
        dirty = bool(subprocess.run(["git", "status", "--porcelain"], cwd=ROOT,
                                    capture_output=True, text=True, timeout=10,
                                    check=True).stdout.strip())
    except Exception:
        rev, dirty = None, None
    report = {"schema": 1, "python": platform.python_version(),
              "platform": platform.platform(), "git_rev": rev,
              "git_dirty": dirty, "argv": [str(a) for a in (argv or sys.argv[1:])],
              "measurements": {
                  "parse_render": measure(lambda: to_lean(parse_natural_language(statement)), args.runs),
                  "tool_definitions": measure(tool_definitions, args.runs),
                  "counterexample_bound_20": measure(
                      lambda: search_counterexample(parse_natural_language(statement), 20), args.runs),
                  "process_startup": measure(startup, args.startup_runs)}}
    if args.compare:
        old = json.loads(args.compare.read_text(encoding="utf-8"))
        if old.get("schema") != 1 or not isinstance(old.get("measurements"), dict):
            parser.error("unsupported baseline schema")
        # Comparability is warned about, never silently assumed (A10
        # note 3). Ratio direction: baseline/current, >1 = faster now.
        for field in ("python", "platform"):
            if old.get(field) != report[field]:
                print(f"warning: baseline {field} differs "
                      f"({old.get(field)!r} != {report[field]!r}); "
                      "ratios may not be comparable", file=sys.stderr)
        ratios = {}
        for name, value in report["measurements"].items():
            base = old["measurements"].get(name)
            if not isinstance(base, dict) or "median_ms" not in base:
                parser.error(f"baseline measurement {name!r} lacks median_ms")
            if base["median_ms"] > 0 and value["median_ms"] > 0:
                ratios[name] = round(base["median_ms"] / value["median_ms"], 3)
        report["baseline_median_ratio"] = ratios
    text = json.dumps(report, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_text(text, encoding="utf-8")
    print(text, end="")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
