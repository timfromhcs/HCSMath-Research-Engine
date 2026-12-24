#!/usr/bin/env python3
"""Normalize the filesystem timestamps consumed by Inno Setup.

PyInstaller output is newly written on every build. Inno Setup includes input
file timestamps in its compressed setup data, so identical EXE bytes built at
different times can still produce different installers. This stdlib-only helper
sets all inputs used by ``packaging/hcsmath.iss`` to the deterministic epoch.
It does not change file contents and fails closed if an input or epoch is missing.

Usage:
    python scripts/normalize_inno_inputs.py --root . --epoch 1798133049
    SOURCE_DATE_EPOCH=1798133049 python scripts/normalize_inno_inputs.py
"""
from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path


DEFAULT_INPUTS = (
    Path("dist-exe") / "HCSMath.exe",
    Path("LICENSE"),
    Path("packaging") / "hcsmath.iss",
    Path("packaging") / "hcsmath.ico",
)


def read_epoch(value: int | str | None = None) -> int:
    """Return a validated unsigned 32-bit deterministic timestamp."""
    raw = value if value is not None else os.environ.get("SOURCE_DATE_EPOCH")
    if raw is None or raw == "":
        raise ValueError("an epoch is required via --epoch or SOURCE_DATE_EPOCH")
    try:
        epoch = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid epoch: {raw!r}") from exc
    if not 0 <= epoch <= 0xFFFFFFFF:
        raise ValueError("epoch must fit an unsigned 32-bit timestamp")
    return epoch


def normalize_inputs(root: Path, epoch: int | str | None = None) -> list[Path]:
    """Set every required Inno input mtime/atime and return the touched paths."""
    epoch_value = read_epoch(epoch)
    root = Path(root)
    normalized: list[Path] = []
    for relative in DEFAULT_INPUTS:
        path = root / relative
        if not path.is_file():
            raise ValueError(f"required Inno input not found: {path}")
        os.utime(path, (epoch_value, epoch_value))
        normalized.append(path)
    return normalized


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--root",
        type=Path,
        default=None,
        help="repository root (default: current working directory)",
    )
    parser.add_argument(
        "--epoch",
        default=None,
        help="unsigned 32-bit timestamp (default: SOURCE_DATE_EPOCH)",
    )
    args = parser.parse_args(argv)
    try:
        epoch = read_epoch(args.epoch)
        root = args.root if args.root is not None else Path.cwd()
        paths = normalize_inputs(root, epoch)
    except (OSError, ValueError) as exc:
        print(f"normalize-inno-inputs: {exc}", file=sys.stderr)
        return 1
    for path in paths:
        print(f"normalized {path} (epoch={epoch})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
