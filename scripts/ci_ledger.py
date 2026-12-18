#!/usr/bin/env python3
"""CI timing/flake ledger generator (plan V12, gates G19/G20).

Reads GitHub Actions run/job metadata and renders markdown rows for
``research/CI_TIMING_LEDGER.md``. The pure functions are separated from the CLI
so tests can feed fixture data and stay offline.

Usage:
    python scripts/ci_ledger.py --repo owner/name --limit 10 [--append FILE]
    python scripts/ci_ledger.py --runs-json runs.json --jobs-json jobs.json
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path


def _duration_seconds(start: str | None, end: str | None) -> int | None:
    """Duration from two ISO-8601 'Z' timestamps, or None (unknown/invalid)."""
    if not start or not end:
        return None
    if start.startswith("0001") or end.startswith("0001"):
        return None
    from datetime import datetime
    fmt = "%Y-%m-%dT%H:%M:%SZ"
    try:
        delta = int((datetime.strptime(end, fmt)
                     - datetime.strptime(start, fmt)).total_seconds())
    except ValueError:
        return None
    return delta if delta >= 0 else None


def render_rows(runs: list[dict], jobs_by_run: dict[str, list[dict]]) -> list[str]:
    """Render one markdown row per run (plus a job summary for red runs)."""
    rows = []
    for run in runs:
        rid = str(run.get("databaseId"))
        name = run.get("name", "?")
        sha = (run.get("headSha") or "")[:7]
        status = run.get("status", "?")
        concl = run.get("conclusion") or "-"
        created = run.get("createdAt", "")
        updated = run.get("updatedAt", "")
        dur = _duration_seconds(created, updated)
        dur_txt = f"{dur // 60}m{dur % 60:02d}s" if dur is not None else "-"
        note = ""
        jobs = jobs_by_run.get(rid, [])
        failed = [j for j in jobs
                  if j.get("conclusion") in {"failure", "cancelled", "timed_out"}]
        if failed:
            note = "; ".join(
                f"{j.get('name')}={j.get('conclusion')}" for j in failed)[:120]
        rows.append(
            f"| {rid} | {name} | `{sha}` | {status}/{concl} | {dur_txt} | {note} |")
    return rows


def fetch(repo: str, limit: int) -> tuple[list[dict], dict[str, list[dict]]]:
    def gh(*args: str) -> str:
        out = subprocess.run(["gh", *args], capture_output=True, text=True)
        if out.returncode != 0:
            raise RuntimeError(out.stderr.strip()[:300])
        return out.stdout

    runs = json.loads(gh("run", "list", "--limit", str(limit), "--json",
                         "databaseId,name,status,conclusion,headSha,createdAt,updatedAt",
                         "-R", repo))
    jobs_by_run: dict[str, list[dict]] = {}
    for run in runs:
        rid = str(run["databaseId"])
        try:
            data = json.loads(gh("run", "view", rid, "--json", "jobs", "-R", repo))
            jobs_by_run[rid] = data.get("jobs", [])
        except RuntimeError:
            jobs_by_run[rid] = []
    return runs, jobs_by_run


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--repo")
    ap.add_argument("--limit", type=int, default=10)
    ap.add_argument("--runs-json")
    ap.add_argument("--jobs-json")
    ap.add_argument("--append", type=Path, default=None)
    args = ap.parse_args(argv)

    if args.runs_json:
        runs = json.loads(Path(args.runs_json).read_text(encoding="utf-8"))
        jobs = json.loads(Path(args.jobs_json).read_text(encoding="utf-8")) if args.jobs_json else {}
        jobs_by_run = {str(k): v for k, v in jobs.items()}
    elif args.repo:
        runs, jobs_by_run = fetch(args.repo, args.limit)
    else:
        ap.error("need --repo or --runs-json")

    rows = render_rows(runs, jobs_by_run)
    header = "| Run | Workflow | Commit | Status | Duration | Failing jobs |"
    sep = "|---|---|---|---|---|---|"
    text = "\n".join([header, sep, *rows]) + "\n"
    if args.append:
        with args.append.open("a", encoding="utf-8") as fh:
            fh.write("\n" + text)
        print(f"appended {len(rows)} rows to {args.append}")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
