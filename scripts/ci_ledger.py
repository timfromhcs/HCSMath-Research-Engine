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
from datetime import UTC
from pathlib import Path


def _parse_ts(value: str):
    """Parse ISO-8601 with Z / +00:00 offsets and fractional seconds (F-H691)."""
    from datetime import datetime
    text = value.strip()
    if text.endswith("Z"):
        text = text[:-1] + "+00:00"
    try:
        parsed = datetime.fromisoformat(text)
    except ValueError:
        return None
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=UTC)
    return parsed


def _duration_seconds(start: str | None, end: str | None) -> int | None:
    """Duration from two ISO-8601 timestamps, or None (unknown/invalid)."""
    if not start or not end:
        return None
    if start.startswith("0001") or end.startswith("0001"):
        return None
    a, b = _parse_ts(start), _parse_ts(end)
    if a is None or b is None:
        return None
    delta = int((b - a).total_seconds())
    return delta if delta >= 0 else None


_FAILED_CONCLUSIONS = {"failure", "cancelled", "timed_out", "action_required",
                       "startup_failure", "stale"}


def _esc(value: object) -> str:
    """Escape a cell so a name cannot break or forge markdown rows (F-H691)."""
    return str(value).replace("|", "\\|").replace("\r", " ").replace("\n", " ")


def _note(text: str, limit: int = 120) -> str:
    return text if len(text) <= limit else text[:limit - 3] + "..."


def render_rows(runs: list[dict], jobs_by_run: dict[str, list[dict]]) -> list[str]:
    """Render one markdown row per run (deduplicated, escaped)."""
    rows = []
    seen: set[str] = set()
    for run in runs:
        rid = run.get("databaseId")
        if rid is None:
            continue  # malformed run object: skip instead of KeyError
        rid = str(rid)
        if rid in seen:
            continue  # duplicate run ids are rendered once
        seen.add(rid)
        name = _esc(run.get("name", "?"))
        sha = (run.get("headSha") or "")[:7]
        status = _esc(run.get("status", "?"))
        concl = _esc(run.get("conclusion") or "-")
        created = run.get("createdAt", "")
        updated = run.get("updatedAt", "")
        dur = _duration_seconds(created, updated)
        dur_txt = f"{dur // 60}m{dur % 60:02d}s" if dur is not None else "-"
        note = ""
        jobs = jobs_by_run.get(rid, [])
        if jobs and any(j.get("name") == "<jobs-fetch-failed>" for j in jobs):
            note = "jobs-fetch-failed"  # F-H691: fail-open closed
        else:
            failed = [j for j in jobs
                      if j.get("conclusion") in _FAILED_CONCLUSIONS]
            if failed:
                note = _note("; ".join(
                    f"{_esc(j.get('name'))}={_esc(j.get('conclusion'))}"
                    for j in failed))
        rows.append(
            f"| {rid} | {name} | `{sha}` | {status}/{concl} | {dur_txt} | {note} |")
    return rows


def fetch(repo: str, limit: int) -> tuple[list[dict], dict[str, list[dict]]]:
    if limit < 1 or limit > 100:
        raise ValueError("--limit must be 1..100")

    def gh(*args: str) -> str:
        try:
            out = subprocess.run(["gh", *args], capture_output=True, text=True,
                                 timeout=60)
        except FileNotFoundError as exc:
            raise RuntimeError("gh CLI not found") from exc
        except subprocess.TimeoutExpired as exc:
            raise RuntimeError("gh CLI timed out") from exc
        if out.returncode != 0:
            raise RuntimeError(out.stderr.strip()[:300])
        return out.stdout

    runs = json.loads(gh("run", "list", "--limit", str(limit), "--json",
                         "databaseId,name,status,conclusion,headSha,createdAt,updatedAt",
                         "-R", repo))
    jobs_by_run: dict[str, list[dict]] = {}
    for run in runs:
        rid = run.get("databaseId")
        if rid is None:
            continue
        rid = str(rid)
        try:
            data = json.loads(gh("run", "view", rid, "--json", "jobs", "-R", repo))
            jobs_by_run[rid] = data.get("jobs", [])
        except (RuntimeError, json.JSONDecodeError):
            # F-H691: a failed per-run fetch must be visible in the row, not
            # rendered as "no failed jobs".
            jobs_by_run[rid] = [{"name": "<jobs-fetch-failed>",
                                 "conclusion": "unknown"}]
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
