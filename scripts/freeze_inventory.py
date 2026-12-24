#!/usr/bin/env python3
"""Corpus-freeze inventory generator/verifier (plan V12, G9; Q-V12-9).

The freeze inventory pins every theorem's namespace-qualified name and statement
hash so that removals, renames and statement edits fail CI. Regenerating it is a
deliberate, audited act (G9): a new inventory means a new `_FREEZE_SHA256` and a
new entry count inside `scripts/self_audit.py`, plus a VERSION bump.

Usage:
    python scripts/freeze_inventory.py --out research/CORPUS_FREEZE_v36_2026-12-24.txt
    python scripts/freeze_inventory.py --check research/CORPUS_FREEZE_v36_2026-12-24.txt
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import self_audit  # noqa: E402  (shares the exact statement extractor)

HEADER = """# Frozen corpus inventory {version} {date} ({count} declarations).
# Regenerated {date}; a new inventory requires an explicit Lead G9 re-hash
# and VERSION bump. Full coverage of every theorem/lemma under lean/HCSMath.
# Format: file:namespace-qualified-name:sha256(statement, comments blanked only).
# Terminator: first depth-0 := before next theorem (auditor A9).
# Rule: no removals/renames/namespace moves/statement changes for pinned
# entries; additions after this inventory allowed (unpinned until the next
# explicit extension). Regenerate only by explicit Lead decision + VERSION bump.
"""


def generate(root: Path) -> list[str]:
    """Return the inventory entries (without header) in stable order."""
    entries: list[str] = []
    for path in sorted((root / "lean/HCSMath").glob("*.lean")):
        text = path.read_text(encoding="utf-8")
        blanked = self_audit._blank_comments_only(text)
        for qname, digest in self_audit._theorem_statements(blanked):
            entries.append(f"{path.name}:{qname}:{digest}")
    return entries


def _metadata_from_path(path: Path) -> tuple[str, str]:
    """Derive inventory version and date from its conventional filename."""
    match = re.search(
        r"CORPUS_FREEZE_v(\d+)_(\d{4}-\d{2}-\d{2})\.txt$", path.name
    )
    if match:
        return f"v{match.group(1)}", match.group(2)
    return "unversioned", "unknown"


def render(entries: list[str], date: str, version: str = "unversioned") -> str:
    return HEADER.format(
        version=version, date=date, count=len(entries)
    ) + "\n".join(entries) + "\n"


def read_entries(path: Path) -> list[str]:
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if line and not line.startswith("#"):
            out.append(line)
    return out


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=ROOT)
    ap.add_argument("--out", type=Path, default=None)
    ap.add_argument("--check", type=Path, default=None)
    ap.add_argument(
        "--date",
        default=None,
        help="ISO date; default: date in the output filename, else 'unknown'",
    )
    a = ap.parse_args(argv)

    entries = generate(a.root.resolve())
    if a.check is not None:
        current = read_entries(a.check)
        if current == entries:
            print(f"freeze inventory: OK ({len(entries)} declarations)")
            return 0
        missing = [e for e in current if e not in entries]
        added = [e for e in entries if e not in current]
        print(f"freeze inventory: DRIFT ({len(current)} pinned vs {len(entries)} live)")
        for e in missing[:10]:
            print(f"  missing/changed: {e[:120]}")
        for e in added[:10]:
            print(f"  unpinned new:    {e[:120]}")
        return 1
    if a.out is None:
        ap.error("give --out FILE or --check FILE")
    version, date = _metadata_from_path(a.out)
    if a.date is not None:
        date = a.date
    a.out.write_text(render(entries, date, version), encoding="utf-8", newline="\n")
    print(f"wrote {len(entries)} declarations to {a.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
