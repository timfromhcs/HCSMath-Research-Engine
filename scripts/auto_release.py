#!/usr/bin/env python3
"""Auto-release for HCSMath Research Engine.

Dry-run by default. --execute creates tag+release via the
custom.github-write helper (GitHub REST API, Bearer from Secure Vault).
Release line: v0.1.0 foundation, v0.1.x patches, v0.2.0 next wave,
v1.0.0 only after Mathlib CI green + stable corpus. Pre-release when
CI/Mathlib verification is pending.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
HELPER = Path.home() / "workspace/custom-connectors/custom.github-write/bin/github_write.py"
OWNER, REPO = "timfromhcs", "HCSMath-Research-Engine"

def read_version() -> str:
    return (ROOT / "VERSION").read_text(encoding="utf-8").strip()

def bump(version: str, kind: str) -> str:
    m = re.fullmatch(r"(\d+)\.(\d+)\.(\d+)", version)
    if not m:
        raise ValueError(f"bad version {version!r}")
    a, b, c = map(int, m.groups())
    if kind == "major": return f"{a+1}.0.0"
    if kind == "minor": return f"{a}.{b+1}.0"
    if kind == "patch": return f"{a}.{b}.{c+1}"
    raise ValueError(kind)

def count_theorems() -> dict:
    counts = {}
    for f in sorted((ROOT / "lean/HCSMath").glob("*.lean")):
        n = len(re.findall(r"^(?:theorem|lemma)\s", f.read_text(encoding="utf-8"), re.M))
        if n: counts[f.name] = n
    return counts

def count_tests() -> int:
    n = 0
    for f in (ROOT / "tests").glob("test_*.py"):
        n += len(re.findall(r"^\s+def test_", f.read_text(encoding="utf-8"), re.M))
    return n

def manifest() -> list[dict]:
    out = []
    for f in sorted(ROOT.rglob("*")):
        if f.is_file() and ".git" not in f.parts and "__pycache__" not in f.parts and ".lake" not in f.parts:
            out.append({"path": str(f.relative_to(ROOT)),
                        "sha256": hashlib.sha256(f.read_bytes()).hexdigest(),
                        "bytes": f.stat().st_size})
    return out

def git_head() -> str:
    try:
        return subprocess.check_output(["git", "-C", str(ROOT), "rev-parse", "HEAD"], text=True).strip()
    except Exception:
        return "unknown"

def notes(version: str, ci_status: str, mathlib_status: str) -> str:
    th = count_theorems(); total = sum(th.values())
    ts = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    man = manifest()
    lines = [
        f"# HCSMath Research Engine v{version}", "",
        f"- UTC timestamp: {ts}",
        f"- Git commit (local HEAD at generation): `{git_head()}`",
        f"- CI status: {ci_status}",
        f"- Mathlib status: {mathlib_status}",
        f"- Lean theorems by file: {json.dumps(th)} (total {total})",
        f"- Python tests (counted test methods): {count_tests()}",
        f"- Files in SHA-256 manifest: {len(man)}",
        "- Verification rule: only Lean kernel-checked exact propositions",
        "  are formally verified. No novelty is claimed for elementary",
        "  corpus theorems. See VERIFIED_RESULTS.md.",
        "- Provenance: autonomous HCSMath endless loop, TimFromHCS /",
        "  HCSMEDIA. Made with love by HCSMEDIA and TimFromHCS.", "",
        "## SHA-256 manifest (first 20 files)", "",
    ]
    for e in man[:20]:
        lines.append(f"- `{e['sha256']}` {e['path']} ({e['bytes']} bytes)")
    lines.append("")
    lines.append("Full manifest regenerable: `python3 scripts/auto_release.py --manifest`")
    return "\n".join(lines) + "\n"

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bump", choices=["major", "minor", "patch"])
    ap.add_argument("--version", help="explicit version, default VERSION file")
    ap.add_argument("--execute", action="store_true", help="create tag+release via GitHub API")
    ap.add_argument("--prerelease", action="store_true")
    ap.add_argument("--ci-status", default="see GitHub Actions")
    ap.add_argument("--mathlib-status", default="see STATUS.md")
    ap.add_argument("--manifest", action="store_true")
    ap.add_argument("--notes-out")
    a = ap.parse_args()
    if a.manifest:
        print(json.dumps(manifest(), indent=2)); return 0
    version = a.version or (bump(read_version(), a.bump) if a.bump else read_version())
    text = notes(version, a.ci_status, a.mathlib_status)
    if a.notes_out:
        Path(a.notes_out).write_text(text, encoding="utf-8")
    print(text)
    if not a.execute:
        print(f"DRY-RUN: would create release v{version} (prerelease={a.prerelease})")
        return 0
    notes_file = ROOT / f".release-notes-v{version}.md"
    notes_file.write_text(text, encoding="utf-8")
    cmd = [sys.executable, str(HELPER), "create-release", "--owner", OWNER,
           "--repo", REPO, "--tag", f"v{version}",
           "--name", f"HCSMath Research Engine v{version}",
           "--notes-file", str(notes_file), "--target", "main"]
    if a.prerelease: cmd.append("--prerelease")
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout); print(r.stderr, file=sys.stderr)
    return r.returncode

if __name__ == "__main__":
    raise SystemExit(main())
