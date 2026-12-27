#!/usr/bin/env python3
"""Q-V23-8: verify Lean toolchain and Mathlib pins from canonical project files.

The expected values come only from lean/lean-toolchain and
lean/lake-manifest.json. No version or revision is hardcoded here or in CI.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path


def expected_version(root: Path) -> str:
    text = (root / "lean" / "lean-toolchain").read_text(encoding="utf-8").strip()
    prefix = "leanprover/lean4:v"
    if not text.startswith(prefix):
        raise ValueError(f"unexpected lean-toolchain content: {text!r}")
    version = text[len(prefix):].strip()
    if not version:
        raise ValueError("lean-toolchain has an empty version")
    return version


def mathlib_pin(root: Path) -> tuple[str, str]:
    data = json.loads((root / "lean" / "lake-manifest.json").read_text(encoding="utf-8"))
    for package in data.get("packages", []):
        if package.get("name") == "mathlib":
            rev = package.get("rev")
            input_rev = package.get("inputRev")
            if not isinstance(rev, str) or not rev:
                raise ValueError("mathlib rev is missing")
            if not isinstance(input_rev, str) or not input_rev:
                raise ValueError("mathlib inputRev is missing")
            return rev, input_rev
    raise ValueError("mathlib package is missing from lake-manifest.json")


def main(root: Path) -> int:
    try:
        expected = expected_version(root)
        rev, input_rev = mathlib_pin(root)
        if input_rev != f"v{expected}":
            raise ValueError(f"Mathlib inputRev {input_rev} != toolchain v{expected}")
        lean = shutil.which("lean")
        if not lean:
            raise RuntimeError("lean is not on PATH")
        # 30s proved too tight on loaded hosted runners (elan first-run
        # resolution; CI 52067819981 timed out mid-check, pins were fine).
        proc = subprocess.run([lean, "--version"], capture_output=True, text=True,
                              timeout=120, cwd=root / "lean")
        output = proc.stdout + proc.stderr
        if proc.returncode != 0 or expected not in output:
            raise RuntimeError(f"unexpected Lean version: {output.strip()}")
        manifest = (root / "lean" / "lake-manifest.json").read_text(encoding="utf-8")
        if rev not in manifest:
            raise RuntimeError("Mathlib revision is missing from lake-manifest.json")
        print(f"toolchain pins OK: Lean {expected}, mathlib {rev}")
        return 0
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print(f"FAIL {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main(Path(__file__).resolve().parent.parent))
