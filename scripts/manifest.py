#!/usr/bin/env python3
"""SHA-256 manifest generator.
Usage: python3 scripts/manifest.py PATH [PATH ...]  (dirs are walked)
Prints JSON {relative_or_given_path: sha256_hex}."""
import hashlib
import json
import sys
from pathlib import Path

def sha256_file(p: Path) -> str:
    h = hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def build_manifest(paths) -> dict:
    out = {}
    for raw in paths:
        p = Path(raw)
        files = sorted(f for f in p.rglob("*") if f.is_file()) if p.is_dir() else [p]
        for f in files:
            out[f.as_posix()] = sha256_file(f)
    return out

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(__doc__); raise SystemExit(2)
    print(json.dumps(build_manifest(sys.argv[1:]), indent=2, sort_keys=True))
