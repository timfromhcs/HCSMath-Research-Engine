#!/usr/bin/env python3
"""Fail-closed release gate (plan V12, gate G13/G17/G18).

Seven checks, each of which must pass before a tag/release may be created:

1. clean worktree (no modified/untracked files that matter),
2. ``VERSION`` equals the ``pyproject.toml`` version,
3. the tag either does not exist (forward release) or points at HEAD
   (re-release, only with ``--allow-existing-tag``),
4. ``CHANGELOG.md`` has an entry for the version,
5. CI succeeded on the exact commit (needs ``gh``; skipped with ``--offline``),
6. ``checksums.py --verify --strict`` passes on the release assets
   (skipped when no ``--assets`` directory is given),
7. ``scripts/self_audit.py`` reports 0 failures / 0 warnings.

Exit code 0 means "the gate would allow a release"; anything else prints the
failing checks and exits 1. This script is deliberately boring: it never creates
a tag, never publishes, and never talks to a sponsor.

Usage:
    python scripts/release_gate.py --root . [--assets dist] [--offline]
                                   [--allow-existing-tag]
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from pathlib import Path


def _run(cmd: list[str], cwd: Path) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True,
                              timeout=120)
    except FileNotFoundError as exc:  # F-H689: collect instead of crashing
        return 127, f"command not found: {cmd[0]} ({exc})"
    except subprocess.TimeoutExpired:
        return 124, f"command timed out: {cmd[0]}"
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def read_version(root: Path) -> str:
    return (root / "VERSION").read_text(encoding="utf-8").strip()


def check_version_sync(root: Path, failures: list[str]) -> str:
    try:
        version = read_version(root)
    except OSError as exc:
        failures.append(f"VERSION unreadable: {exc}")
        return ""
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", version):
        failures.append(f"VERSION is not MAJOR.MINOR.PATCH: {version!r}")
    try:
        import tomllib
        data = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
        proj_version = data.get("project", {}).get("version")
    except (OSError, ValueError) as exc:
        failures.append(f"pyproject.toml unreadable: {exc}")
        return version
    if proj_version != version:
        failures.append(f"VERSION {version!r} != pyproject [project] version {proj_version!r}")
    return version


def check_changelog(root: Path, version: str, failures: list[str]) -> None:
    try:
        text = (root / "CHANGELOG.md").read_text(encoding="utf-8")
    except OSError as exc:
        failures.append(f"CHANGELOG.md unreadable: {exc}")
        return
    in_fence = False
    found = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if re.match(rf"^##\s+v?{re.escape(version)}\b", line):
            found = True
            break
    if not found:
        failures.append(f"CHANGELOG.md: no '## v{version}' heading outside code fences")


def check_clean_tree(root: Path, failures: list[str]) -> None:
    code, out = _run(["git", "status", "--porcelain"], root)
    if code != 0:
        failures.append(f"git status failed: {out[:200]}")
        return
    dirty = [ln for ln in out.splitlines() if ln.strip()]
    if dirty:
        failures.append(f"worktree not clean ({len(dirty)} entries), first: {dirty[0]}")


def check_tag(root: Path, version: str, allow_existing: bool, failures: list[str]) -> None:
    tag = f"v{version}"
    code, _ = _run(["git", "rev-parse", "--verify", f"refs/tags/{tag}"], root)
    exists = code == 0
    if not exists:
        return
    if not allow_existing:
        failures.append(f"tag {tag} already exists (forward release expected)")
        return
    code, head = _run(["git", "rev-parse", "HEAD"], root)
    code2, tagged = _run(["git", "rev-list", "-n1", tag], root)
    if code != 0 or code2 != 0:
        failures.append(f"could not resolve {tag} vs HEAD")
    elif head != tagged:
        failures.append(f"tag {tag} points at {tagged[:12]}, HEAD is {head[:12]}")


def check_remote_tag(root: Path, version: str, allow_existing: bool,
                     failures: list[str]) -> None:
    """F-H688: a tag that exists on the remote but was never fetched locally
    passed the local-only check. Ask origin when we are online."""
    tag = f"v{version}"
    code, out = _run(["git", "ls-remote", "--tags", "origin",
                      f"refs/tags/{tag}"], root)
    if code != 0:
        failures.append(f"remote tag check failed: {out[:200]}")
        return
    if out.strip() and not allow_existing:
        failures.append(f"tag {tag} already exists on origin")


def check_ci(root: Path, sha: str, repo: str | None, failures: list[str]) -> None:
    if not repo:
        failures.append("cannot check CI: no --repo given")
        return
    code, out = _run(["gh", "run", "list", "--limit", "40", "--json",
                      "headSha,conclusion,name,status", "-R", repo], root)
    if code != 0:
        failures.append(f"gh run list failed: {out[:200]}")
        return
    try:
        runs = json.loads(out)
    except json.JSONDecodeError:
        failures.append("gh run list returned non-JSON")
        return
    ci = [r for r in runs if r.get("headSha") == sha and r.get("name") == "CI"]
    if not ci:
        failures.append(f"no CI run found for {sha[:12]}")
    elif any(r.get("conclusion") != "success" for r in ci):
        failures.append(f"CI for {sha[:12]} is not green: "
                        f"{[r.get('conclusion') for r in ci]}")


def check_checksums(root: Path, assets: Path | None, failures: list[str]) -> None:
    if assets is None:
        return
    sums = assets / "SHA256SUMS.txt"
    if not sums.is_file():
        failures.append(f"{sums}: missing checksums file")
        return
    code, out = _run([sys.executable, "scripts/checksums.py", "--verify",
                      str(sums), "--strict"], root)
    if code != 0:
        failures.append(f"checksums verify failed: {out[:300]}")


def check_self_audit(root: Path, failures: list[str]) -> None:
    code, out = _run([sys.executable, "scripts/self_audit.py"], root)
    if code != 0:
        failures.append("self_audit reported failures")
        return
    try:
        report = json.loads(out[out.index("{"):])
    except (ValueError, json.JSONDecodeError):
        failures.append("self_audit output unparseable")
        return
    if report.get("ok") is not True:  # F-H689: truthiness of "false" is true
        failures.append(f"self_audit not ok: {report.get('failures')}")
    if report.get("failures"):
        failures.append(f"self_audit failures: {report['failures'][:3]}")
    if report.get("warnings"):
        failures.append(f"self_audit warnings: {report['warnings']}")


def check_contract(root: Path, version: str, require: bool,
                   failures: list[str], notes: list[str]) -> None:
    """G27: a release slice must have a filled contract if one is expected."""
    path = root / "research" / "contracts" / f"v{version}.md"
    if not path.is_file():
        msg = f"no slice contract at research/contracts/v{version}.md"
        (failures if require else notes).append(msg)
        return
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    import slice_gate  # local script module
    problems = slice_gate.validate(path.read_text(encoding="utf-8"))
    if problems:
        failures.append(f"slice contract incomplete ({path.name}): {problems}")


def run_gate(root: Path, repo: str | None, assets: Path | None,
             offline: bool, allow_existing_tag: bool,
             require_contract: bool = False,
             notes: list[str] | None = None) -> list[str]:
    failures: list[str] = []
    skipped: list[str] = []
    notes = notes if notes is not None else []
    head_before = _run(["git", "rev-parse", "HEAD"], root)[1]
    version = check_version_sync(root, failures)
    check_changelog(root, version, failures)
    check_clean_tree(root, failures)
    check_tag(root, version, allow_existing_tag, failures)
    if not offline:
        code, sha = _run(["git", "rev-parse", "HEAD"], root)
        if code != 0:
            failures.append("could not resolve HEAD")
        else:
            check_ci(root, sha, repo, failures)
        check_remote_tag(root, version, allow_existing_tag, failures)
    else:
        skipped.append("CI-success check (--offline)")
        skipped.append("remote tag check (--offline)")
    if assets is None:
        skipped.append("asset checksums (no --assets)")
    check_checksums(root, assets, failures)
    check_self_audit(root, failures)
    check_contract(root, version, require_contract, failures, notes)
    notes.extend(f"SKIPPED: {item}" for item in skipped)
    head_after = _run(["git", "rev-parse", "HEAD"], root)[1]
    if head_before and head_after and head_before != head_after:
        failures.append("HEAD moved during the gate run (TOCTOU): "
                        f"{head_before[:12]} -> {head_after[:12]}")
    return failures


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    ap.add_argument("--repo", default=None, help="owner/name for the CI check")
    ap.add_argument("--assets", type=Path, default=None)
    ap.add_argument("--offline", action="store_true", help="skip the CI check")
    ap.add_argument("--allow-existing-tag", action="store_true")
    ap.add_argument("--require-contract", action="store_true",
                    help="fail when research/contracts/v<VERSION>.md is missing")
    args = ap.parse_args(argv)

    notes: list[str] = []
    failures = run_gate(args.root.resolve(), args.repo, args.assets,
                        args.offline, args.allow_existing_tag,
                        args.require_contract, notes)
    for n in notes:
        print(f"note: {n}")
    if failures:
        print("release gate: BLOCKED")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("release gate: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
