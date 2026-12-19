#!/usr/bin/env python3
"""Plan the next version or run the existing release gate. Never publishes."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

from auto_release import bump

ROOT = Path(__file__).resolve().parent.parent


def git(*args: str) -> str:
    return subprocess.check_output(["git", "-C", str(ROOT), *args], text=True,
                                   encoding="utf-8", timeout=30).strip()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--next", choices=("patch", "minor", "major"), default="patch")
    mode.add_argument("--check", action="store_true", help="run the full release gate")
    parser.add_argument("--offline", action="store_true", help="skip remote checks with --check")
    parser.add_argument("--assets", type=Path, help="verify release assets with --check")
    args = parser.parse_args(argv)
    if not args.check and (args.offline or args.assets):
        parser.error("--offline and --assets require --check")
    if args.check:
        cmd = [sys.executable, str(ROOT / "scripts/release_gate.py"), "--require-contract"]
        if args.offline:
            cmd.append("--offline")
        if args.assets:
            cmd.extend(["--assets", str(args.assets.resolve())])
        return subprocess.run(cmd, cwd=ROOT, check=False).returncode
    try:
        current = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        proposed = bump(current, args.next)
        report = {"current": current, "proposed": proposed, "head": git("rev-parse", "HEAD"),
                  "clean": not bool(git("status", "--porcelain")),
                  "note": "Planning only. No files, tags or releases were changed."}
        print(json.dumps(report, indent=2, sort_keys=True))
        return 0
    except (OSError, ValueError, subprocess.SubprocessError) as exc:
        print(json.dumps({"error": str(exc)}), file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
