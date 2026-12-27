#!/usr/bin/env python3
"""G68 gate: enforce (or check) the 1000-entry error-ledger cap.

Default: enforce. `--check` reports without modifying and exits 1 when the
ledger exceeds the cap, so CI fails closed before the next append.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from error_ledger import CAP, DEFAULT_PATH, enforce_cap, read_entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default=str(DEFAULT_PATH))
    parser.add_argument("--cap", type=int, default=CAP)
    parser.add_argument("--check", action="store_true", help="report only, never modify")
    args = parser.parse_args(argv)
    path = Path(args.path)

    if args.check:
        entries, errors = read_entries(path)
        over = len(entries) > args.cap
        print(
            json.dumps(
                {
                    "ok": not errors and not over,
                    "entries": len(entries),
                    "cap": args.cap,
                    "errors": errors,
                },
                indent=2,
            )
        )
        return 1 if (errors or over) else 0

    try:
        kept, dropped, archive = enforce_cap(path, args.cap)
    except ValueError as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
        return 1
    print(
        json.dumps(
            {
                "ok": True,
                "entries": len(kept),
                "dropped": len(dropped),
                "archive": archive.name if archive else None,
            },
            indent=2,
        )
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
