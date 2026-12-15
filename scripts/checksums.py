#!/usr/bin/env python3
"""SHA-256 provenance manifests for build artifacts (PLAN V6 S3).

Generate:  python scripts/checksums.py FILE... --out SHA256SUMS.txt
           (entries are paths relative to the manifest's directory)
Verify:    python scripts/checksums.py --verify SHA256SUMS.txt
           (exit 1 and a failure list if any digest mismatches)

Manifest format is the classic "<sha256>  <path>" per line, so plain
`sha256sum -c` works too. A manifest proves integrity against the
recorded digest at generation time; it is not a signature.
"""
from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_checksums(files, out: Path) -> Path:
    out = Path(out)
    base = out.parent
    lines = []
    for f in files:
        p = Path(f)
        rel = p.relative_to(base) if p.is_absolute() else p
        lines.append(f"{sha256_file(p)}  {rel.as_posix()}")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out


def verify_checksums(manifest: Path) -> list[str]:
    manifest = Path(manifest)
    failures: list[str] = []
    base = manifest.parent
    for line in manifest.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            failures.append(f"malformed line: {line!r}")
            continue
        expected, rel = parts[0].lower(), parts[1].lstrip("*")
        # Entries may be relative to the manifest dir OR to the cwd from
        # which the manifest was generated (packaging CI writes e.g.
        # dist-installer/SHA256SUMS.txt listing dist-exe/HCSMath.exe).
        target = base / rel
        if not target.is_file() and (Path.cwd() / rel).is_file():
            target = Path.cwd() / rel
        if not target.is_file():
            failures.append(f"missing file: {rel}")
        elif sha256_file(target) != expected:
            failures.append(f"digest mismatch: {rel}")
    return failures


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="*", help="artifact files to hash")
    ap.add_argument("--out", default="SHA256SUMS.txt")
    ap.add_argument("--verify", default=None, help="manifest to verify")
    a = ap.parse_args(argv)
    if a.verify:
        failures = verify_checksums(Path(a.verify))
        for f in failures:
            print(f"FAIL {f}")
        print("CHECKSUMS OK" if not failures else f"{len(failures)} failure(s)")
        return 1 if failures else 0
    if not a.files:
        ap.error("give artifact files or --verify MANIFEST")
    out = write_checksums(a.files, Path(a.out))
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
