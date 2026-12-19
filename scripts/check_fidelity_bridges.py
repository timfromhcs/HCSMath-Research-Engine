#!/usr/bin/env python3
"""Validate provenance records for registered statement bridges.

This checks record structure and declaration presence. It cannot establish
semantic equivalence or replace independent review and the Lean kernel.
"""
from __future__ import annotations

import argparse
import json
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
KINDS = {"special_case", "equivalence_proof", "independent_restatement",
         "no_community_formulation"}


def validate(record: dict, root: Path) -> list[str]:
    if not isinstance(record, dict):
        return ["record must be an object"]
    errors = []
    required = ("source_url", "source_checked", "source_statement", "author",
                "lean_file", "declaration", "scope", "bridge_kind", "evidence")
    for field in required:
        if not isinstance(record.get(field), str) or not record[field].strip():
            errors.append(f"missing or empty {field}")
    if errors:
        return errors
    url = urlparse(record["source_url"])
    if url.scheme != "https" or not url.netloc:
        errors.append("source_url must be an HTTPS URL")
    try:
        date.fromisoformat(record["source_checked"])
    except ValueError:
        errors.append("source_checked must be an ISO date")
    path = (root / record["lean_file"]).resolve()
    lean_root = (root / "lean/HCSMath").resolve()
    name = record["declaration"]
    if not path.is_relative_to(lean_root) or path.suffix != ".lean":
        errors.append("lean_file must be inside lean/HCSMath")
    elif not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_]*", name):
        errors.append("declaration must be a simple Lean identifier")
    else:
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeError) as exc:
            errors.append(f"cannot read Lean file: {exc}")
        else:
            if not re.search(rf"(?m)^\s*(?:theorem|lemma)\s+{re.escape(name)}\b", source):
                errors.append("Lean declaration not found")
    if record["bridge_kind"] not in KINDS:
        errors.append("unknown bridge_kind")
    status = record.get("review_status")
    if status not in ("pending_verification", "reviewed"):
        errors.append("review_status must be pending_verification or reviewed")
    if status == "reviewed":
        reviewer = record.get("reviewer")
        if not isinstance(reviewer, str) or not reviewer.strip() or reviewer == record["author"]:
            errors.append("reviewed records require a distinct reviewer")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT)
    args = parser.parse_args(argv)
    folder = args.root / "research/fidelity_bridges"
    files = sorted(folder.glob("*.json"))
    if not files:
        print("fidelity bridges: no registered records")
        return 1
    failures = []
    for path in files:
        try:
            record = json.loads(path.read_text(encoding="utf-8"))
            problems = validate(record, args.root)
        except (OSError, ValueError, UnicodeError) as exc:
            problems = [str(exc)]
        failures.extend(f"{path.name}: {problem}" for problem in problems)
    for failure in failures:
        print(failure)
    print(f"fidelity bridges: {len(files)} records, {len(failures)} failures")
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
