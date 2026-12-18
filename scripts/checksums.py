#!/usr/bin/env python3
"""SHA-256 provenance manifests for build artifacts (PLAN V6 S3).

Generate:  python scripts/checksums.py FILE... --out SHA256SUMS.txt
           (entries stored relative to the manifest's directory)
Verify:    python scripts/checksums.py --verify SHA256SUMS.txt [--strict]
           (exit 1, 2 on IO errors, and a failure list on mismatch)

Manifest format is the classic "<sha256>  <path>" per line, so plain
`sha256sum -c` works too. A manifest proves integrity against the
recorded digest at generation time; it is not a signature.

Fail-closed rules (Helper auditor findings C1-C5, 2026-12-15):
empty/comment-only manifests fail verification; absolute or
escaping paths are rejected; malformed digests are reported as such;
IO/UTF-8 errors become failures, never tracebacks. `--strict` also
rejects cwd-fallback resolution (entries must resolve relative to
the manifest directory, allowing one level up for sibling artifact
dirs such as dist-exe/ listed from dist-installer/).
"""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import sys
from pathlib import Path

_HEX64 = re.compile(r"^[0-9a-f]{64}$")


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def write_checksums(files, out: Path) -> Path:
    out = Path(out)
    base = out.resolve().parent
    lines = []
    for f in files:
        p = Path(f)
        if not p.is_file():
            raise FileNotFoundError(f"artifact not found: {p}")
        rel = os.path.relpath(p.resolve(), base)
        # F-H674 (SHWTY T2): a newline anywhere in the *relative path* (not just
        # the basename) would inject extra manifest lines.
        if "\n" in rel or "\r" in rel:
            raise ValueError(f"artifact path contains newline, refusing: {p!r}")
        # F-H674: generate/verify symmetry - only emit entries that the verifier
        # would accept (contained in base or in an allowlisted sibling dir).
        if not _contained(p, base):
            raise ValueError(
                f"artifact escapes the artifact roots and would fail "
                f"verification: {p!r} -> {rel!r}")
        lines.append(f"{sha256_file(p)}  {Path(rel).as_posix()}")
    if not lines:
        raise ValueError("refusing to write an empty manifest")
    out.parent.mkdir(parents=True, exist_ok=True)
    # F-H674: atomic write - a crash can no longer leave a truncated manifest
    # that verifies a subset of the artifacts.
    tmp = out.with_name(out.name + ".tmp")
    tmp.write_text("\n".join(lines) + "\n", encoding="utf-8")
    os.replace(tmp, out)
    return out


_PARENT_ALLOWLIST = {"dist-exe", "dist-test", "dist-installer"}


def _contained(target: Path, base: Path) -> bool:
    """True if target is under base, or under base.parent via an
    allowlisted sibling artifact dir (auditor C3-2: the parent allowance
    is not the whole tree)."""
    base_r = base.resolve()
    t = target.resolve()
    try:
        t.relative_to(base_r)
        return True
    except ValueError:
        pass
    try:
        rel = t.relative_to(base_r.parent)
    except ValueError:
        return False
    return bool(rel.parts) and rel.parts[0] in _PARENT_ALLOWLIST


def verify_checksums(manifest: Path, strict: bool = False,
                     allow_empty: bool = False) -> list[str]:
    manifest = Path(manifest)
    failures: list[str] = []
    base = manifest.resolve().parent
    try:
        text = manifest.read_text(encoding="utf-8-sig")
    except OSError as e:
        return [f"unreadable manifest: {e}"]
    except UnicodeDecodeError as e:
        return [f"manifest is not valid UTF-8: {e}"]
    entries = 0
    seen: dict[str, str] = {}
    for raw in text.splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        entries += 1
        parts = line.split(None, 1)
        if len(parts) != 2:
            failures.append(f"malformed line: {line!r}")
            continue
        expected = parts[0].lower()
        rel = parts[1]
        if rel.startswith("*"):
            rel = rel[1:]  # sha256sum binary marker, strip exactly one
        if not _HEX64.match(expected):
            failures.append(f"malformed digest for {rel!r}")
            continue
        # F-H674: a duplicate entry could hide a second, different digest.
        if rel in seen:
            if seen[rel] != expected:
                failures.append(f"conflicting duplicate entry: {rel}")
            else:
                failures.append(f"duplicate entry: {rel}")
            continue
        seen[rel] = expected
        rel_path = Path(rel)
        # Auditor C-R1: Windows drive-relative "C:foo" is not is_absolute()
        # on POSIX paths but escapes on Windows - reject any drive part.
        from pathlib import PureWindowsPath
        _pw = PureWindowsPath(rel)
        if rel_path.is_absolute() or _pw.drive or _pw.root:
            failures.append(f"absolute path entry rejected: {rel}")
            continue
        target = base / rel_path
        via = "manifest"
        if not target.is_file():
            cwd_target = Path.cwd() / rel_path
            if cwd_target.is_file() and not strict:
                # Auditor C-R2: cwd-fallback must also be contained.
                if not _contained(cwd_target, Path.cwd()):
                    failures.append(f"cwd-fallback path escapes cwd: {rel}")
                    continue
                target, via = cwd_target, "cwd-fallback"
            else:
                failures.append(f"missing file: {rel}")
                continue
        if via == "manifest" and not _contained(target, base):
            failures.append(f"path escapes artifact roots: {rel}")
            continue
        try:
            digest = sha256_file(target)
        except OSError as e:
            failures.append(f"unreadable file {rel}: {e}")
            continue
        if digest != expected:
            failures.append(f"digest mismatch: {rel}")
    if entries == 0 and not allow_empty:
        failures.append("empty manifest (no entries) - refusing to pass")
    return failures


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("files", nargs="*", help="artifact files to hash")
    ap.add_argument("--out", default="SHA256SUMS.txt")
    ap.add_argument("--verify", default=None, help="manifest to verify")
    ap.add_argument("--strict", action="store_true",
                    help="verify: entries must resolve manifest-relative")
    ap.add_argument("--allow-empty", action="store_true",
                    help="verify: allow a manifest with zero entries")
    a = ap.parse_args(argv)
    try:
        if a.verify:
            failures = verify_checksums(Path(a.verify), strict=a.strict,
                                         allow_empty=a.allow_empty)
            for f in failures:
                print(f"FAIL {f}")
            print("CHECKSUMS OK" if not failures else f"{len(failures)} failure(s)")
            return 1 if failures else 0
        if not a.files:
            ap.error("give artifact files or --verify MANIFEST")
        out = write_checksums(a.files, Path(a.out))
    except (OSError, ValueError) as e:
        print(f"FAIL {e}", file=sys.stderr)
        return 2
    print(out)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
