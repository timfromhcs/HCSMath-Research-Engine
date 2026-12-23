"""Soft-gate report: which mathematical problems are solved/partial/open?

Reads research/SOLVED_PROBLEMS.md, cross-checks against the Lean corpus,
and prints a status summary. Always exits 0 (soft gate - never fails CI).

Usage:
    python scripts/solved_problems_report.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REGISTRY = ROOT / "research" / "SOLVED_PROBLEMS.md"


def parse_registry() -> list[dict]:
    """Parse SOLVED_PROBLEMS.md into structured entries with section tracking."""
    if not REGISTRY.is_file():
        return []
    text = REGISTRY.read_text(encoding="utf-8")
    entries = []
    current_section = "open"
    lines = text.split("\n")
    for line in lines:
        # Track section headers
        if line.startswith("## Solved"):
            current_section = "solved"
            continue
        elif line.startswith("## Partial"):
            current_section = "partial"
            continue
        elif line.startswith("## In Progress"):
            current_section = "in progress"
            continue
        elif line.startswith("## Open"):
            current_section = "open"
            continue
        # Match table rows
        row_re = re.compile(
            r"^\|\s*(\d+|[—-]?)\s*\|\s*([^|]+?)\s*\|\s*([^|]+?)\s*\|\s*"
            r"([^|]+?)\s*\|\s*([^|]+?)\s*\|",
        )
        m = row_re.match(line)
        if m:
            num, problem, scope, proof_file, extra = m.groups()
            entries.append({
                "num": num.strip(),
                "problem": problem.strip(),
                "scope": scope.strip(),
                "proof_file": proof_file.strip(),
                "extra": extra.strip(),
                "section": current_section,
            })
    return entries


def check_proof_file_exists(proof_file: str) -> bool:
    """Check if the referenced Lean proof file(s) exist.

    Supports comma-separated multiple files/patterns.
    """
    # Strip backticks and whitespace
    proof_file = proof_file.strip().strip("`").strip()
    if not proof_file or proof_file in ("—", "-", ""):
        return True
    # Split on commas for multiple files
    parts = [p.strip().strip("`") for p in proof_file.split(",")]
    for part in parts:
        if not part:
            continue
        # Handle glob patterns
        if "*" in part:
            fname = Path(part).name
            matches = list((ROOT / "lean" / "HCSMath").glob(fname))
            if not matches:
                return False
            continue
        # Handle direct paths — try as-is, then under lean/HCSMath/
        p = ROOT / part
        if p.is_file():
            continue
        fname = Path(part).name
        p2 = ROOT / "lean" / "HCSMath" / fname
        if not p2.is_file():
            return False
    return True


def safe_print(s: str) -> None:
    """Print with UTF-8 fallback for Windows cp1252."""
    try:
        print(s)
    except UnicodeEncodeError:
        # Replace common Unicode chars with ASCII equivalents
        replacements = {
            "—": "-", "–": "-", "ő": "o", "ő": "o",
            "ä": "ae", "ö": "oe", "ü": "ue",
            "Ä": "Ae", "Ö": "Oe", "Ü": "Ue",
            "ß": "ss",
        }
        for k, v in replacements.items():
            s = s.replace(k, v)
        s = s.encode("ascii", "replace").decode("ascii")
        print(s)


def main() -> int:
    entries = parse_registry()
    if not entries:
        safe_print("solved-problems: registry not found or empty")
        safe_print("  Expected: research/SOLVED_PROBLEMS.md")
        return 0  # soft gate: always exit 0

    safe_print(f"solved-problems report ({len(entries)} entries):")
    safe_print("")

    solved = 0
    partial = 0
    in_progress = 0
    open_count = 0
    missing_files = []

    for e in entries:
        problem = e["problem"]
        proof_file = e["proof_file"]
        section = e["section"]

        if section == "solved":
            solved += 1
        elif section == "partial":
            partial += 1
        elif section == "in progress":
            in_progress += 1
        else:
            open_count += 1

        exists = check_proof_file_exists(proof_file)
        if not exists:
            missing_files.append((problem, proof_file))

        icon = "[OK]" if section == "solved" else "[PART]" if section == "partial" else "[PROG]" if section == "in progress" else "[OPEN]"
        file_status = "OK" if exists else "MISSING"
        safe_print(f"  {icon} {problem[:50]:<50} [{section}] {file_status}")

    safe_print("")
    safe_print(f"  Summary: {solved} solved, {partial} partial, "
               f"{in_progress} in progress, {open_count} open")

    if missing_files:
        safe_print("")
        safe_print("  WARNING: missing proof files:")
        for problem, pf in missing_files:
            safe_print(f"    - {problem}: {pf}")

    safe_print("")
    safe_print("  NOTE: soft gate - this report never fails CI.")
    safe_print("  Only kernel-checked proofs count as 'solved'.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
