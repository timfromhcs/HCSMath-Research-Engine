#!/usr/bin/env python3
"""Slice-contract validator (plan V12, gate G27).

A slice contract is only useful if it is actually filled in. This script checks
a contract file for:

* all required sections present (Goal, Non-goals, Invariants, Allowed files,
  Risk lane, Required evidence, Rollback);
* a risk lane of `low|medium|high`;
* at least one unchecked/checked evidence box naming a command;
* no leftover template placeholders like ``<what ...>`` in the *answer* areas
  (goal, non-goals, risk reason, rollback).

Exit 0 = the contract is complete enough to work against; 1 = missing pieces
(printed). It never judges whether the contract is *wise*.

Usage:
    python scripts/slice_gate.py templates/slice_contract.md
    python scripts/slice_gate.py --root . research/contracts/Q-V12-1.md
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

REQUIRED_SECTIONS = [
    "Goal",
    "Non-goals",
    "Invariants",
    "Allowed files",
    "Risk lane",
    "Required evidence",
    "Rollback",
]

RISK_RE = re.compile(r"\b(low|medium|high)\b", re.I)
EVIDENCE_RE = re.compile(r"(?m)^\s*-\s*\[[ xX]\]\s*(.+)$")
PLACEHOLDER_RE = re.compile(r"<[A-Za-z][^>\n]{2,}>")


def section_text(text: str, name: str) -> str | None:
    m = re.search(rf"(?m)^##\s+{re.escape(name)}.*$", text)
    if not m:
        return None
    rest = text[m.end():]
    nxt = re.search(r"(?m)^##\s+", rest)
    return rest[:nxt.start()] if nxt else rest


def validate(text: str) -> list[str]:
    failures: list[str] = []
    for name in REQUIRED_SECTIONS:
        body = section_text(text, name)
        if body is None:
            failures.append(f"missing section: {name}")
        elif len(body.strip()) < 5:
            failures.append(f"section '{name}' is empty")
    risk = section_text(text, "Risk lane") or ""
    risk_lines = [ln.strip() for ln in risk.splitlines() if ln.strip()]
    if not risk_lines or not RISK_RE.search(risk_lines[0]):
        failures.append("risk lane is not low|medium|high")
    ev = section_text(text, "Required evidence") or ""
    boxes = [m.group(1).strip() for m in EVIDENCE_RE.finditer(ev)]
    if not boxes:
        failures.append("no evidence checkbox with a concrete item")
    elif not any(("`" in b) or ("->" in b) for b in boxes):
        failures.append("evidence items do not name a command or an exit code")
    # placeholders inside the answer areas are a sign of an unfilled template
    for name in ("Goal", "Non-goals", "Rollback"):
        body = section_text(text, name) or ""
        # inline-code placeholders are legitimate (e.g. `git revert <sha>`):
        # only free-text placeholders signal an unfilled template.
        body_wo_code = re.sub(r"`[^`]*`", "", body)
        if PLACEHOLDER_RE.search(body_wo_code):
            failures.append(f"unfilled placeholder in '{name}'")
    return failures


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("contract", nargs="?", default="templates/slice_contract.md")
    ap.add_argument("--root", type=Path, default=None)
    a = ap.parse_args(argv)
    p = Path(a.contract)
    if a.root is not None and not p.is_absolute():
        p = Path(a.root) / p
    try:
        text = p.read_text(encoding="utf-8")
    except OSError as exc:
        print(f"FAIL cannot read contract {p}: {exc}")
        return 2
    failures = validate(text)
    if failures:
        print(f"slice contract: INCOMPLETE ({p})")
        for f in failures:
            print(f"  - {f}")
        return 1
    print(f"slice contract: OK ({p})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
