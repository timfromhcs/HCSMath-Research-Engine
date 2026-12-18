#!/usr/bin/env python3
"""Prize-trace validator (plan V12, gate G23).

Checks that a prize trace is complete enough to work from: sponsor + problem id +
primary URL with a checked date, rules block, submission mechanics, our artifact,
the explicit non-claims, an eligibility label from the G25 enum, and a human
approval line. It never judges whether we are eligible — only whether the trace
is filled in and honest about what it does not claim.

Usage:
    python scripts/prize_trace_gate.py research/prize_trace/<id>.md
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

REQUIRED_LABELS = [
    "Sponsor / program",
    "Problem id and title",
    "Primary URL",
    "Eligibility rules",
    "Submission mechanics",
    "What we have",
    "What it does **not** do",
    "Kernel evidence",
    "Eligibility label (G25)",
    "Human approval status",
]

ELIGIBILITY = ("ineligible", "potentially_eligible_pending_review",
               "submitted_pending", "rejected", "awarded")
URL_RE = re.compile(r"https?://\S+")
DATE_RE = re.compile(r"\b(20\d{2}-\d{2}-\d{2})\b")
PLACEHOLDER_RE = re.compile(r"<[A-Za-z][^>\n]{2,}>")


def _value(text: str, label: str) -> str | None:
    m = re.search(rf"(?m)^\|\s*{re.escape(label)}[^|]*\|(.*)\|\s*$", text)
    return m.group(1).strip() if m else None


def validate(text: str) -> list[str]:
    failures: list[str] = []
    for label in REQUIRED_LABELS:
        value = _value(text, label)
        if value is None:
            failures.append(f"missing row: {label}")
        elif not value:
            failures.append(f"empty row: {label}")
        elif PLACEHOLDER_RE.search(re.sub(r"`[^`]*`", "", value)):
            failures.append(f"unfilled placeholder in: {label}")
    url = _value(text, "Primary URL") or ""
    if url and not URL_RE.search(url):
        failures.append("primary URL row has no http(s) link")
    if url and not DATE_RE.search(url):
        failures.append("primary URL row has no checked date")
    label = (_value(text, "Eligibility label (G25)") or "").strip("` ").lower()
    if label and label not in ELIGIBILITY:
        failures.append(f"eligibility label not in {ELIGIBILITY}")
    non_claims = _value(text, "What it does **not** do") or ""
    if non_claims and len(non_claims) < 10:
        failures.append("non-claims row is too short to be meaningful")
    approval = (_value(text, "Human approval status") or "").lower()
    if approval and "granted" in approval and "by" not in approval:
        failures.append("approval says granted but names no approver")
    return failures


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("trace", nargs="?", default="templates/prize_trace.md")
    a = ap.parse_args(argv)
    p = Path(a.trace)
    try:
        text = p.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL cannot read trace {p}: {exc}")
        return 2
    failures = validate(text)
    if failures:
        print(f"prize trace: INCOMPLETE ({p})")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"prize trace: OK ({p})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
