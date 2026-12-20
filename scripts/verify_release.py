#!/usr/bin/env python3
"""Post-release asset audit (plan V13 Q-V13-1; gates G10/G13).

Downloads every asset of a published GitHub release into a temporary directory
and checks, fail-closed:

1. the release exists and lists the expected core set (a wheel, a source
   archive, ``SHA256SUMS.txt``; Windows assets when present are audited too);
2. ``checksums.py --verify --strict`` passes for ``SHA256SUMS.txt`` and
   ``SHA256SUMS-windows.txt`` when present. Every published payload must be
   covered by a manifest. Older releases without coverage fail the audit;
3. ``gh attestation verify <asset> -R <repo>`` succeeds for every binary asset
   (wheel, sdist, EXE, installer) — skipped only with ``--no-attestation`` and
   then reported as skipped.

Never publishes or modifies anything. Exit 0 = audit passed.

Usage:
    python scripts/verify_release.py v0.7.2 --repo timfromhcs/HCSMath-Research-Engine
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import checksums  # noqa: E402


def _run(cmd: list[str], cwd: Path | None = None) -> tuple[int, str]:
    try:
        proc = subprocess.run(cmd, cwd=str(cwd) if cwd else None,
                              capture_output=True, text=True, timeout=300)
    except FileNotFoundError:
        return 127, f"command not found: {cmd[0]}"
    except subprocess.TimeoutExpired:
        return 124, f"timed out: {cmd[0]}"
    return proc.returncode, (proc.stdout + proc.stderr).strip()


def parse_assets(release_json: str) -> list[dict]:
    data = json.loads(release_json)
    return list(data.get("assets") or [])


def audit(repo: str, tag: str, workdir: Path, check_attestation: bool = True,
          runner=None, source_digest: str | None = None) -> tuple[list[str], dict]:
    """Return (failures, report). ``runner`` is injectable for tests."""
    run = runner or _run
    failures: list[str] = []
    report: dict = {"tag": tag, "repo": repo, "assets": [], "checksums": [],
                    "attestations": [], "skipped": []}
    if source_digest is not None and not re.fullmatch(r"[0-9a-f]{40}", source_digest):
        return ["source digest must be a full lowercase commit SHA"], report
    if source_digest and not check_attestation:
        return ["source digest requires attestation verification"], report
    code, out = run(["gh", "release", "view", tag, "--repo", repo,
                     "--json", "assets"])
    if code != 0:
        return [f"release {tag} not found: {out[:200]}"], report
    assets = parse_assets(out)
    names = sorted(a["name"] for a in assets)
    report["assets"] = names
    if not any(n.endswith(".whl") for n in names):
        failures.append("release has no wheel asset")
    if not any(n.endswith(".tar.gz") for n in names):
        failures.append("release has no source archive")
    if "SHA256SUMS.txt" not in names:
        failures.append("release has no SHA256SUMS.txt")
    for name in names:
        code, out = run(["gh", "release", "download", tag, "--repo", repo,
                         "--pattern", name, "--dir", str(workdir), "--clobber"])
        if code != 0:
            failures.append(f"download failed for {name}: {out[:150]}")
    for sums in ("SHA256SUMS.txt", "SHA256SUMS-windows.txt"):
        p = workdir / sums
        if not p.is_file():
            continue
        problems = checksums.verify_checksums(p, strict=True)
        report["checksums"].append({"file": sums, "ok": not problems,
                                    "problems": problems})
        if problems:
            failures.extend(f"{sums}: {x}" for x in problems)
    # A valid manifest can still omit an asset. Windows artifacts have their
    # own manifest; require coverage across both, even without attestations.
    manifests = ("SHA256SUMS.txt", "SHA256SUMS-windows.txt")
    covered: set[str] = set()
    for manifest in manifests:
        if manifest not in names:
            continue
        try:
            lines = (workdir / manifest).read_text(encoding="utf-8-sig").splitlines()
            covered.update(line.split(None, 1)[1].removeprefix("*") for line in lines
                           if line.strip() and not line.lstrip().startswith("#")
                           and len(line.split(None, 1)) == 2)
        except (OSError, UnicodeError) as exc:
            failures.append(f"cannot check checksum coverage in {manifest}: {exc}")
    for name in names:
        if name not in manifests and name not in covered:
            failures.append(f"asset missing from checksum manifests: {name}")
    if not check_attestation:
        report["skipped"].append("attestation verification (--no-attestation)")
        return failures, report
    for name in names:
        if name.startswith("SHA256SUMS"):
            continue
        cmd = ["gh", "attestation", "verify", str(workdir / name), "-R", repo]
        if source_digest:
            cmd.extend(["--source-digest", source_digest, "--signer-workflow",
                        f"{repo}/.github/workflows/auto-release.yml"])
        code, out = run(cmd)
        ok = code == 0
        report["attestations"].append({"asset": name, "ok": ok})
        if not ok:
            failures.append(f"attestation verify failed for {name}: {out[-200:]}")
    return failures, report


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("tag")
    ap.add_argument("--repo", default="timfromhcs/HCSMath-Research-Engine")
    ap.add_argument("--no-attestation", action="store_true")
    ap.add_argument("--source-digest", help="Require this commit and the Auto Release signer")
    ap.add_argument("--json-out", type=Path, default=None)
    a = ap.parse_args(argv)
    with tempfile.TemporaryDirectory(prefix="release_audit_") as td:
        failures, report = audit(a.repo, a.tag, Path(td),
                                 not a.no_attestation, source_digest=a.source_digest)
    if a.json_out:
        a.json_out.write_text(json.dumps({"failures": failures, **report},
                                         indent=2), encoding="utf-8")
    print(json.dumps({"failures": failures, **report}, indent=2))
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
