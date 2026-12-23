#!/usr/bin/env python3
"""Deterministic CycloneDX SBOM for built artifacts (plan V13 Q-V13-4,
extended Q-V17-38 for the PyInstaller EXE bundle).

Stdlib-only and offline:
* **Wheel (.whl, ZIP)**: inventories every file inside the wheel with its
  SHA-256, plus the package component itself (purl, license, Python floor).
* **EXE (binary)**: inventories the EXE as a single file component with its
  SHA-256 and size. PyInstaller onefile bundles are self-extracting; the
  embedded payload is covered by the EXE hash + SLSA provenance attestation.

No timestamps and sorted entries, so the same artifact always yields
byte-equal output. The SBOM is generated in `auto-release.yml` after the
build, attested like the other binary assets, and attached to the release.

Usage:
    python scripts/make_sbom.py dist-release/*.whl --out SBOM.cdx.json
    python scripts/make_sbom.py dist-exe/HCSMath.exe --kind exe --out EXE-SBOM.cdx.json
Exit 0 = SBOM written; 1 = input missing/unreadable/unsupported.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def _file_component(name: str, digest: str, size: int | None = None) -> dict:
    comp = {
        "type": "file",
        "bom-ref": name,
        "name": name,
        "hashes": [{"alg": "SHA-256", "content": digest}],
    }
    if size is not None:
        comp["properties"] = [{"name": "size", "value": str(size)}]
    return comp


def build_sbom_wheel(wheel: Path, version: str) -> dict:
    if not wheel.is_file():
        raise FileNotFoundError(f"wheel not found: {wheel}")
    components = []
    with zipfile.ZipFile(wheel) as zf:
        for name in sorted(zf.namelist()):
            if name.endswith("/"):
                continue
            digest = hashlib.sha256(zf.read(name)).hexdigest()
            components.append(_file_component(name, digest))
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "metadata": {
            "component": {
                "type": "library",
                "bom-ref": f"pkg:pypi/hcsmath@{version}",
                "name": "hcsmath",
                "version": version,
                "purl": f"pkg:pypi/hcsmath@{version}",
                "licenses": [{"license": {"id": "MIT"}}],
                "description": "Autonomous mathematical research engine (Lean 4 kernel verification)",
                "externalReferences": [
                    {"type": "other",
                     "url": "https://github.com/timfromhcs/HCSMath-Research-Engine"},
                ],
            },
        },
        "components": components,
    }


# Backward-compatible alias (Q-V17-38 refactor).
build_sbom = build_sbom_wheel


def build_sbom_exe(exe: Path, version: str) -> dict:
    """Q-V17-38: SBOM for a PyInstaller onefile EXE bundle.

    The EXE is a single binary; we record its SHA-256 and size as one file
    component. The embedded Python payload is covered by the SLSA build
    provenance attestation (actions/attest-build-provenance).
    """
    if not exe.is_file():
        raise FileNotFoundError(f"EXE not found: {exe}")
    data = exe.read_bytes()
    digest = hashlib.sha256(data).hexdigest()
    return {
        "bomFormat": "CycloneDX",
        "specVersion": "1.6",
        "version": 1,
        "metadata": {
            "component": {
                "type": "application",
                "bom-ref": f"pkg:generic/hcsmath-windows@{version}",
                "name": "HCSMath.exe",
                "version": version,
                "purl": f"pkg:generic/hcsmath-windows@{version}",
                "licenses": [{"license": {"id": "MIT"}}],
                "description": "Windows GUI launcher (PyInstaller onefile bundle)",
                "externalReferences": [
                    {"type": "other",
                     "url": "https://github.com/timfromhcs/HCSMath-Research-Engine"},
                ],
            },
        },
        "components": [_file_component(exe.name, digest, size=len(data))],
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("artifact", type=Path,
                    help="wheel (.whl) or EXE binary")
    ap.add_argument("--kind", choices=["wheel", "exe"], default=None,
                    help="artifact kind (default: detect from file extension)")
    ap.add_argument("--version", default=None,
                    help="package version (default: read repo VERSION)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    kind = a.kind
    if kind is None:
        suffix = a.artifact.suffix.lower()
        if suffix == ".whl":
            kind = "wheel"
        elif suffix in (".exe", ".bin"):
            kind = "exe"
        else:
            print(f"cannot detect kind from {a.artifact.name}; use --kind",
                  file=sys.stderr)
            return 1
    version = a.version
    if not version:
        vfile = Path(__file__).resolve().parent.parent / "VERSION"
        try:
            version = vfile.read_text(encoding="utf-8").strip()
        except OSError as exc:
            print(f"cannot read VERSION: {exc}", file=sys.stderr)
            return 1
    try:
        if kind == "wheel":
            sbom = build_sbom_wheel(a.artifact, version)
        else:
            sbom = build_sbom_exe(a.artifact, version)
    except (FileNotFoundError, zipfile.BadZipFile, OSError) as exc:
        print(f"SBOM generation failed: {exc}", file=sys.stderr)
        return 1
    text = json.dumps(sbom, indent=2, sort_keys=True) + "\n"
    a.out.write_text(text, encoding="utf-8")
    print(f"wrote {a.out} ({len(text)} bytes, {len(sbom['components'])} components)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
