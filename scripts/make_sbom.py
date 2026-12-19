#!/usr/bin/env python3
"""Deterministic CycloneDX SBOM for the built wheel (plan V13 Q-V13-4).

Stdlib-only and offline: inventories every file inside the wheel ZIP with its
SHA-256, plus the package component itself (purl, license, Python floor).
No timestamps and sorted entries, so the same wheel always yields byte-equal
output. The SBOM is generated in `auto-release.yml` after the wheel build,
attested like the other binary assets, and attached to the release.

Usage: python scripts/make_sbom.py dist-release/*.whl --out SBOM.cdx.json
Exit 0 = SBOM written; 1 = input missing/unreadable/not a zip.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
import zipfile
from pathlib import Path


def build_sbom(wheel: Path, version: str) -> dict:
    if not wheel.is_file():
        raise FileNotFoundError(f"wheel not found: {wheel}")
    components = []
    with zipfile.ZipFile(wheel) as zf:
        for name in sorted(zf.namelist()):
            if name.endswith("/"):
                continue
            digest = hashlib.sha256(zf.read(name)).hexdigest()
            components.append({
                "type": "file",
                "bom-ref": name,
                "name": name,
                "hashes": [{"alg": "SHA-256", "content": digest}],
            })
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


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("wheel", type=Path)
    ap.add_argument("--version", default=None,
                    help="package version (default: read repo VERSION)")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args(argv)
    version = a.version
    if not version:
        vfile = Path(__file__).resolve().parent.parent / "VERSION"
        try:
            version = vfile.read_text(encoding="utf-8").strip()
        except OSError as exc:
            print(f"cannot read VERSION: {exc}", file=sys.stderr)
            return 1
    try:
        sbom = build_sbom(a.wheel, version)
    except (FileNotFoundError, zipfile.BadZipFile, OSError) as exc:
        print(f"SBOM generation failed: {exc}", file=sys.stderr)
        return 1
    text = json.dumps(sbom, indent=2, sort_keys=True) + "\n"
    a.out.write_text(text, encoding="utf-8")
    print(f"wrote {a.out} ({len(text)} bytes, {len(sbom['components'])} files)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
