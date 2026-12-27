#!/usr/bin/env python3
"""G56/G68 gate: validate research/ERROR_TRACE.jsonl (exit 0 = OK).

Exit 1 for malformed JSON/schema entries, missing required keys, naive
timestamps, or an unsupported event. A missing or empty ledger is OK until the
first automation error is recorded.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

from error_ledger import DEFAULT_PATH, read_entries


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--path", default=str(DEFAULT_PATH))
    args = parser.parse_args(argv)
    entries, errors = read_entries(Path(args.path))
    print(json.dumps({"ok": not errors, "entries": len(entries), "errors": errors}, indent=2))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
