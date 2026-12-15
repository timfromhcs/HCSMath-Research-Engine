#!/usr/bin/env python3
"""Self-audit: repo invariants as executable checks (PLAN V4 §6).

Hard checks (exit 1 on failure):
- every lean/HCSMath/*.lean passes the textual trust-boundary audit
- VERSION file == pyproject.toml version
- README theorem/test badges == live recounts; web/data.json totals match
- web/py engine copies byte-identical to src/hcsmath
- every GitHub workflow declares top-level permissions
- no credential-shaped strings in tracked source files

Warnings (reported, not failing):
- workflow actions not pinned to a full commit SHA (supply-chain debt)

Usage: python3 scripts/self_audit.py [--root DIR]
Prints a JSON report; exit 0 = no hard failures.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
import tomllib
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.audit import audit_lean_source  # noqa: E402

SKIP_DIRS = {".git", "node_modules", "dist-test", "dist-exe", "dist-installer",
             "build", "build-exe", "third_party", "__pycache__"}
SECRET_PATTERNS = [
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY"),
]
UNPINNED = re.compile(r"uses:\s*([\w./-]+)@v\d+")


def count_theorems(root: Path) -> int:
    n = 0
    for f in (root / "lean/HCSMath").glob("*.lean"):
        n += len(re.findall(r"^(?:theorem|lemma)\s",
                            f.read_text(encoding="utf-8"), re.M))
    return n


def count_tests(root: Path) -> int:
    n = 0
    for f in (root / "tests").glob("test_*.py"):
        n += len(re.findall(r"^\s+def test_",
                            f.read_text(encoding="utf-8"), re.M))
    return n


def audit_repo(root: Path) -> dict:
    root = Path(root)
    failures: list[str] = []
    warnings: list[str] = []

    for f in sorted((root / "lean/HCSMath").glob("*.lean")):
        rep = audit_lean_source(f.read_text(encoding="utf-8"), f.name)
        if not rep.ok:
            failures.append(f"lean audit failed: {f.name}: {rep.summary()}")

    version = (root / "VERSION").read_text(encoding="utf-8").strip()
    try:
        pyproj = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        if pyproj["project"]["version"] != version:
            failures.append(
                f"version mismatch: VERSION={version} pyproject={pyproj['project']['version']}")
    except Exception as e:  # noqa: BLE001 - reported as finding
        failures.append(f"pyproject unreadable: {e}")

    theorems, tests = count_theorems(root), count_tests(root)
    readme = (root / "README.md").read_text(encoding="utf-8")
    m = re.search(r"declarations-(\d+)-blueviolet", readme)
    if not m or int(m.group(1)) != theorems:
        failures.append(f"README theorem badge != recount {theorems}")
    m = re.search(r"Tests-(\d+)%20passing", readme)
    if not m or int(m.group(1)) != tests:
        failures.append(f"README test badge != recount {tests}")
    data = json.loads((root / "web/data.json").read_text(encoding="utf-8"))
    if data.get("theorems_total") != theorems or data.get("test_methods") != tests:
        failures.append("web/data.json totals stale vs recount")

    names = json.loads((root / "web/py/modules.json").read_text(encoding="utf-8"))
    src_names = sorted(p.name for p in (root / "src/hcsmath").glob("*.py"))
    if names != src_names:
        failures.append("web/py/modules.json drift vs src/hcsmath")
    else:
        for name in names:
            if (root / "web/py/hcsmath" / name).read_bytes() != \
                    (root / "src/hcsmath" / name).read_bytes():
                failures.append(f"web copy drift: {name}")
                break

    for wf in sorted((root / ".github/workflows").glob("*.yml")):
        text = wf.read_text(encoding="utf-8")
        if "permissions:" not in text:
            failures.append(f"workflow without permissions block: {wf.name}")
        for mm in UNPINNED.finditer(text):
            warnings.append(f"unpinned action (mutable tag): {mm.group(1)} in {wf.name}")

    scanned = 0
    for p in root.rglob("*"):
        if not p.is_file() or any(part in SKIP_DIRS for part in p.parts):
            continue
        if p.suffix not in {".py", ".md", ".yml", ".yaml", ".toml", ".lean",
                            ".html", ".json", ".ps1", ".iss", ".txt"}:
            continue
        scanned += 1
        try:
            text = p.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for pat in SECRET_PATTERNS:
            if pat.search(text):
                failures.append(f"credential-shaped string in {p.relative_to(root)}")

    return {"ok": not failures, "failures": failures, "warnings": warnings,
            "counts": {"theorems": theorems, "tests": tests,
                       "version": version, "files_scanned": scanned}}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent.parent)
    a = ap.parse_args(argv)
    report = audit_repo(a.root)
    print(json.dumps(report, indent=2))
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
