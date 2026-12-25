#!/usr/bin/env python3
"""SHA-256 manifest generator.

Usage: python3 scripts/manifest.py [--lf-normalize] PATH [PATH ...] (dirs walked)
Prints JSON {relative_or_given_path: sha256_hex}. Paths are POSIX. With
--lf-normalize, CRLF is converted to LF before hashing for cross-platform
comparison; the default remains raw-byte hashing.
"""
import argparse
import hashlib
import json
from pathlib import Path


def _iter_lf_normalized_chunks(p: Path):
    """Yield LF-normalized chunks without loading the whole file.

    A trailing CR is held back until the next chunk so a CRLF split across
    chunk boundaries is normalized correctly. A lone CR at EOF is preserved.
    """
    pending = b""
    with p.open("rb") as f:
        while True:
            chunk = f.read(65536)
            if not chunk:
                break
            data = pending + chunk
            if data.endswith(b"\r"):
                pending = data[-1:]
                data = data[:-1]
            else:
                pending = b""
            yield data.replace(b"\r\n", b"\n")
        if pending:
            yield pending


def sha256_file(p: Path, *, lf_normalize: bool = False) -> str:
    h = hashlib.sha256()
    if lf_normalize:
        for chunk in _iter_lf_normalized_chunks(p):
            h.update(chunk)
        return h.hexdigest()
    with p.open("rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def build_manifest(paths, *, lf_normalize: bool = False) -> dict:
    out = {}
    for raw in paths:
        p = Path(raw)
        files = sorted(f for f in p.rglob("*") if f.is_file()) if p.is_dir() else [p]
        for f in files:
            out[f.as_posix()] = sha256_file(f, lf_normalize=lf_normalize)
    return out


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--lf-normalize", action="store_true",
        help="Normalize CRLF to LF before hashing for cross-platform comparison.",
    )
    parser.add_argument("paths", nargs="+", help="Files or directories to hash.")
    args = parser.parse_args(argv)
    print(json.dumps(
        build_manifest(args.paths, lf_normalize=args.lf_normalize),
        indent=2,
        sort_keys=True,
    ))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
