#!/usr/bin/env python3
"""Check the installed optional Z3 backend with bounded examples."""
from __future__ import annotations

import json
import sys
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from hcsmath.translator import parse_lean  # noqa: E402
from hcsmath.z3backend import z3_counterexample_search  # noqa: E402


def main() -> int:
    try:
        import z3
    except ImportError:
        print("Z3 unavailable. Install with: python -m pip install -e '.[z3]'", file=sys.stderr)
        return 2
    cases = (("∀ n : Nat, n + 1 = n", "counterexample_found"),
             ("∀ n : Nat, n + 0 = n", "none_within_bound"))
    results = []
    ok = True
    for statement, expected in cases:
        result = z3_counterexample_search(parse_lean(statement), bound=20, timeout_ms=5000)
        results.append({"statement": statement, **asdict(result)})
        ok = ok and result.status == expected
    print(json.dumps({"z3_version": z3.get_version_string(), "cases": results,
                      "formally_verified": False}, ensure_ascii=True, indent=2))
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
