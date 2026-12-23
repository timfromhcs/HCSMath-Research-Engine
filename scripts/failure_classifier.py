#!/usr/bin/env python3
"""CI failure classifier & ledger analytics (Q-V17-46, gate G19/G20).

Parses ``research/CI_TIMING_LEDGER.md`` and categorizes each run into a
failure bucket. Pure stdlib, deterministic, offline.

Buckets:
  ci_infra     — GitHub connectivity, runner issues, toolchain download
  code_failure — actual HCSMath test/build failures
  flake        — transient failures (network timeouts, transient 443)
  cancelled    — superseded/cancelled runs (NOT failures, no verdict)
  success      — green runs

Usage:
    python scripts/failure_classifier.py [--root .]
"""
from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

LEDGER = "research/CI_TIMING_LEDGER.md"

# Signature patterns → bucket classification
# Order matters: more specific patterns first
PATTERNS = [
    # flake: transient network / transient errors (checked before ci_infra)
    (r"transient 443|transient|HTTP 443", "flake"),
    # ci_infra: GitHub connectivity / runner infrastructure
    (r"Connection timed out|Failed to connect|checkout exit 128|unable to access",
     "ci_infra"),
    (r"elan-init|curl: \(7\)| elan installer", "ci_infra"),
    (r"exit 143|runner restart|OOM|out of memory", "ci_infra"),
    # code_failure: actual HCSMath code issues
    (r"WCAG|axe-core|pytest.*failure|ModuleNotFoundError|test.*failed",
     "code_failure"),
    (r"REPL stdout closed|ReplError|lean.*error|Build failed", "code_failure"),
]

# Rows that are explicitly cancelled/superseded — NOT failures
CANCELLED_PATTERNS = [
    r"cancelled|superseded|pending-run replacement|cancel-in-progress",
]

ROW_RE = re.compile(r"^\|\s*(\d{11})(?:\s*\([^)]*\))?\s*\|")  # Run ID: 11 digits, optional date suffix


def classify_row(row: str) -> str:
    """Classify a ledger table row into a failure bucket."""
    lower = row.lower()
    # Pending/in-progress/queued runs are not conclusions — skip them
    if re.search(r"\bin[ _]progress\b|\bpending\b|\bqueued\b", lower):
        return "pending"
    # Skipped runs (e.g. auto-release skipped because CI not green)
    if re.search(r"\bskipped\b", lower):
        return "skipped"
    # Cancelled/superseded runs are not failures
    for pat in CANCELLED_PATTERNS:
        if re.search(pat, lower):
            return "cancelled"
    # Success runs
    if re.search(r"\bsuccess\b|\bcompleted/success\b", lower):
        return "success"
    # Check failure signatures
    for pattern, bucket in PATTERNS:
        if re.search(pattern, row, re.IGNORECASE):
            return bucket
    # Default: any 'failure' keyword without a specific signature
    if re.search(r"\bfailure\b|\bfailed\b", lower):
        return "code_failure"  # unknown failure → assume code
    return "unknown"


def parse_ledger(text: str) -> list[dict]:
    """Parse ledger table rows into structured records.

    Deduplicates by run ID: when the same run appears multiple times
    (e.g. in_progress then completed), only the latest row is kept.
    """
    by_run: dict[str, dict] = {}
    for line in text.splitlines():
        m = ROW_RE.match(line)
        if not m:
            continue
        run_id = m.group(1)
        bucket = classify_row(line)
        parts = [p.strip() for p in line.split("|")]
        workflow = parts[2] if len(parts) > 2 else "?"
        # Later rows override earlier ones (status progression)
        by_run[run_id] = {
            "run_id": run_id,
            "workflow": workflow,
            "bucket": bucket,
            "raw": line.strip(),
        }
    return list(by_run.values())


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args(argv)
    root = args.root.resolve()

    ledger_path = root / LEDGER
    if not ledger_path.is_file():
        print(f"FAIL: {LEDGER} not found", file=sys.stderr)
        return 1

    text = ledger_path.read_text(encoding="utf-8")
    records = parse_ledger(text)

    counts = Counter(r["bucket"] for r in records)
    total = len(records)

    print(f"# CI Failure Classification ({total} runs)\n")
    print("| Bucket | Count | Share |")
    print("|---|---|---|")
    for bucket in ("success", "code_failure", "ci_infra", "flake",
                   "cancelled", "skipped", "pending", "unknown"):
        n = counts.get(bucket, 0)
        share = f"{100*n/total:.1f}%" if total else "—"
        print(f"| {bucket} | {n} | {share} |")

    # Detail: actual problem runs (failures only, not cancelled/skipped/pending)
    problems = [r for r in records
                if r["bucket"] in ("code_failure", "ci_infra", "flake", "unknown")]
    if problems:
        print(f"\n## Problem Runs ({len(problems)})\n")
        for r in problems:
            print(f"- `{r['run_id']}` [{r['bucket']}] {r['workflow']}")

    return 0


if __name__ == "__main__":
    sys.exit(main())
