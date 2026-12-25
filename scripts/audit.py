#!/usr/bin/env python3
"""Audit Lean files for sorry/admit/axiom/unsafe/native_decide.
Usage: python3 scripts/audit.py FILE.lean [FILE.lean ...]
Exit 1 if any finding. Textual audit only -- not kernel verification."""
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.audit import audit_lean_file, trust_boundary_report


def main(argv):
    if not argv:
        print(__doc__); return 2
    reports = [audit_lean_file(p) for p in argv]
    for r in reports:
        print(r.summary())
    print(json.dumps(trust_boundary_report(reports), indent=2))
    return 0 if all(r.ok for r in reports) else 1

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
