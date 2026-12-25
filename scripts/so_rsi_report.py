#!/usr/bin/env python3
"""SO-RSI diagnostic report over an attempts ledger (Q-V19, G38).

Usage:
    python scripts/so_rsi_report.py [--jsonl PATH] [--min-repeat N]

Reads attempt records (default: attempts.jsonl in cwd), runs the
hcsmath.so_rsi detectors, prints JSON. Diagnostics only (G16);
exit 0 always on readable input, 2 on unreadable input.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))

from hcsmath.attempts import read_attempts_tolerant  # noqa: E402
from hcsmath.so_rsi import detect_anomalies, summarize_records  # noqa: E402


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--jsonl", default="attempts.jsonl")
    parser.add_argument("--min-repeat", type=int, default=3)
    parser.add_argument("--min-reversals", type=int, default=2)
    args = parser.parse_args(argv)

    path = Path(args.jsonl)
    if not path.exists():
        print(json.dumps({"error": f"not found: {path}", "formally_verified": False}))
        return 2
    records, corrupt, _ = read_attempts_tolerant(path)
    report = detect_anomalies(
        records, min_repeat=args.min_repeat, min_reversals=args.min_reversals
    )
    report["summary"] = summarize_records(records)
    report["corrupt_lines"] = corrupt
    report["source"] = str(path)
    print(json.dumps(report, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
