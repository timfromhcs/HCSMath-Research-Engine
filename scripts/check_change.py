#!/usr/bin/env python3
"""Shared lightweight checks for CI and optional local Git hooks."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def main() -> int:
    # Q-V23-3: check_freshness.py (claim-freshness gate G22) runs in CI through
    # this shared-checks entry point; it fails closed on stale watched files.
    # Q-V23-13: check_lean_replay_exclusions.py makes the leanchecker replay
    # exclusions machine-checkable and fails closed on unaccounted modules.
    for script in ("self_audit.py", "check_fidelity_bridges.py",
                   "check_readme_freshness.py", "check_freshness.py",
                   "check_lean_replay_exclusions.py"):
        result = subprocess.run([sys.executable, str(ROOT / "scripts" / script)], cwd=ROOT)
        if result.returncode:
            return result.returncode
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
