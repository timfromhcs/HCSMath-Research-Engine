#!/usr/bin/env python3
"""Claim-freshness checker (plan V12, gate G22).

Trackers and web re-checks go stale silently. This script makes staleness
visible and fails closed for CI use:

* file freshness — every watched file must contain a date no older than
  ``--max-age-days`` (default 14);
* row freshness — every markdown table row in the watched trackers that makes a
  factual statement must carry an ISO date (``YYYY-MM-DD``); undated rows are
  reported, and fail with ``--strict-rows``.

Dates are compared against ``--today`` (default: the system date), so tests are
deterministic.

Usage:
    python scripts/check_freshness.py [--root .] [--max-age-days 14]
                                      [--today 2026-12-18] [--strict-rows]
"""
from __future__ import annotations

import argparse
import datetime as dt
import re
import sys
from pathlib import Path

WATCHED = [
    "PRIZE_TRACKER.md",
    "OPEN_PROBLEMS.md",
    "research/PRIZE_TRACKER_DATA.md",
    "research/OPEN_PROBLEMS_DATA.md",
]

ISO_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")


def iso_dates(text: str) -> list[dt.date]:
    out = []
    for m in ISO_RE.finditer(text):
        try:
            out.append(dt.date.fromisoformat(m.group(1)))
        except ValueError:
            continue
    return out


def undated_rows(text: str) -> list[int]:
    """Line numbers (1-based) of table *data* rows without a usable date.

    Rules:
    * a row immediately followed by a separator row is a header and is exempt;
    * a table whose header carries an ISO date (``Status (2026-12-15)``) declares
      its as-of date for the whole table, so its data rows are exempt too;
    * every other data row must carry an ISO date itself.
    """
    lines = text.splitlines()
    bad = []
    header_has_date = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if not stripped.startswith("|"):
            header_has_date = False
            continue
        if set(stripped) <= set("|-: "):  # separator row
            continue
        nxt = lines[i + 1].strip() if i + 1 < len(lines) else ""
        is_header = nxt.startswith("|") and set(nxt) <= set("|-: ")
        if is_header:
            header_has_date = bool(ISO_RE.search(stripped))
            continue  # header row itself is not a claim
        if header_has_date:
            continue
        if not ISO_RE.search(stripped):
            bad.append(i + 1)
    return bad


def check_file(path: Path, today: dt.date, max_age: int) -> tuple[list[str], list[int]]:
    failures: list[str] = []
    if not path.is_file():
        return [f"{path}: missing"], []
    text = path.read_text(encoding="utf-8")
    dates = iso_dates(text)
    if not dates:
        failures.append(f"{path}: no ISO date at all")
    else:
        newest = max(dates)
        if (today - newest).days > max_age:
            failures.append(
                f"{path}: newest date {newest} is {(today - newest).days} days old "
                f"(max {max_age})")
    return failures, undated_rows(text)


def run(root: Path, today: dt.date, max_age: int, strict_rows: bool,
        watched: list[str] | None = None) -> tuple[list[str], list[str]]:
    failures: list[str] = []
    warnings: list[str] = []
    for rel in (watched or WATCHED):
        f, rows = check_file(root / rel, today, max_age)
        failures.extend(f)
        for ln in rows:
            msg = f"{rel}:{ln}: table row without an ISO date"
            (failures if strict_rows else warnings).append(msg)
    return failures, warnings


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--max-age-days", type=int, default=14)
    ap.add_argument("--today", default=None, help="ISO date override (tests)")
    ap.add_argument("--strict-rows", action="store_true")
    args = ap.parse_args(argv)

    today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    failures, warnings = run(args.root.resolve(), today, args.max_age_days,
                             args.strict_rows)
    for w in warnings:
        print(f"warning: {w}")
    if failures:
        print("freshness: STALE")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("freshness: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())