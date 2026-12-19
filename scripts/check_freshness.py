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
from pathlib import Path

WATCHED = [
    "PRIZE_TRACKER.md",
    "OPEN_PROBLEMS.md",
    "research/PRIZE_TRACKER_DATA.md",
    "research/OPEN_PROBLEMS_DATA.md",
]
# F-H682 (SHWTY T5/T7): the dated web re-checks and the CI timing ledger go
# stale silently if they are not watched.
WATCHED_GLOBS = [
    "research/WEB_RECHECK_*.md",
    "research/CI_TIMING_LEDGER.md",
]

ISO_RE = re.compile(r"(?<!\d)(20\d{2}-\d{2}-\d{2})(?!\d)")
# timestamps like 2026-12-17T11:26:56Z contain a valid date followed by 'T'
ISO_TS_RE = re.compile(r"(?<!\d)(20\d{2}-\d{2}-\d{2})[T ]")


def _valid_date(token: str) -> dt.date | None:
    try:
        return dt.date.fromisoformat(token)
    except ValueError:
        return None


def has_valid_date(text: str) -> bool:
    """True if the text contains a *valid* ISO date or timestamp."""
    for m in ISO_RE.finditer(text):
        if _valid_date(m.group(1)):
            return True
    for m in ISO_TS_RE.finditer(text):
        if _valid_date(m.group(1)):
            return True
    return False


def iso_dates(text: str) -> list[dt.date]:
    out = []
    for m in ISO_RE.finditer(text):
        d = _valid_date(m.group(1))
        if d:
            out.append(d)
    for m in ISO_TS_RE.finditer(text):
        d = _valid_date(m.group(1))
        if d and d not in out:
            out.append(d)
    return out


def _is_separator(stripped: str) -> bool:
    """GFM table separator row, with or without leading/trailing pipes."""
    return "-" in stripped and set(stripped) <= set("|-: ")


def _is_row(line: str) -> bool:
    stripped = line.strip()
    return bool(stripped) and "|" in stripped and not stripped.startswith("#")


def _fresh_enough(date: dt.date | None, today: dt.date | None,
                  max_age: int | None) -> bool:
    if date is None:
        return False
    if today is None or max_age is None:
        return True
    return (today - date).days <= max_age and (date - today).days <= 1


def undated_rows(text: str, today: dt.date | None = None,
                 max_age: int | None = None) -> list[int]:
    """Line numbers (1-based) of table *data* rows without a usable date.

    F-H690 rules:
    * code-fenced content is ignored (fenced tables are not claims);
    * a table is any block with a separator row, with or without leading pipes;
    * a table header or its section heading may carry the as-of date, but only
      while that date is fresh (older than ``max_age`` it stops exempting rows);
    * every other data row must carry a valid ISO date itself.
    """
    lines = text.splitlines()
    bad: list[int] = []
    in_fence = False
    section_date: dt.date | None = None
    header_date: dt.date | None = None
    table_exempt = False
    in_table = False
    for i, line in enumerate(lines):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_fence = not in_fence
            in_table = False
            continue
        if in_fence:
            continue
        if stripped.startswith("#"):
            found = iso_dates(stripped)
            section_date = max(found) if found else None
            in_table = False
            continue
        if _is_separator(stripped) and "|" in stripped:
            # separator: the previous line is the header, rows follow
            header_line = lines[i - 1].strip() if i > 0 else ""
            found = iso_dates(header_line)
            header_date = max(found) if found else None
            table_exempt = _fresh_enough(header_date, today, max_age) or \
                _fresh_enough(section_date, today, max_age)
            in_table = True
            continue
        if not _is_row(line):
            in_table = False
            continue
        if not in_table:
            continue  # prose or header not yet in a table
        if table_exempt:
            continue
        if not has_valid_date(stripped):
            bad.append(i + 1)
    return bad


def check_file(path: Path, today: dt.date, max_age: int) -> tuple[list[str], list[int]]:
    failures: list[str] = []
    if not path.is_file():
        return [f"{path}: missing"], []
    try:
        text = path.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return [f"{path}: unreadable: {exc}"], []
    dates = iso_dates(text)
    if not dates:
        failures.append(f"{path}: no ISO date at all")
    else:
        newest = max(dates)
        if (newest - today).days > 1:
            # F-H690: a future date (typo or placeholder) must not pass as fresh.
            failures.append(
                f"{path}: newest date {newest} is in the future (today {today})")
        elif (today - newest).days > max_age:
            failures.append(
                f"{path}: newest date {newest} is {(today - newest).days} days old "
                f"(max {max_age})")
    return failures, undated_rows(text, today, max_age)


def _resolve_watched(root: Path, watched: list[str] | None) -> list[str]:
    if watched is not None:
        return list(watched)
    files = list(WATCHED)
    for pattern in WATCHED_GLOBS:
        matches = sorted(str(p.relative_to(root)).replace("\\", "/")
                         for p in root.glob(pattern))
        if not matches:
            files.append(pattern)  # missing pattern -> reported as missing
        files.extend(matches)
    return files


def run(root: Path, today: dt.date, max_age: int, strict_rows: bool,
        watched: list[str] | None = None) -> tuple[list[str], list[str]]:
    failures: list[str] = []
    warnings: list[str] = []
    for rel in _resolve_watched(root, watched):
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

    if not 1 <= args.max_age_days <= 365:
        print("FAIL --max-age-days must be 1..365")
        return 2
    try:
        today = dt.date.fromisoformat(args.today) if args.today else dt.date.today()
    except ValueError:
        print("FAIL --today must be YYYY-MM-DD")
        return 2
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
