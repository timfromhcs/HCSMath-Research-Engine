#!/usr/bin/env python3
"""Normalize setuptools sdists for byte-reproducible builds.

Setuptools' sdist command copies filesystem mtimes into tar members and uses
the current time in the gzip header, even when SOURCE_DATE_EPOCH is set. This
small stdlib-only post-processing step makes those metadata fields deterministic
without changing any packaged file contents.

Usage:
    python scripts/normalize_sdist.py dist/*.tar.gz --epoch 1798119865
    SOURCE_DATE_EPOCH=1798119865 python scripts/normalize_sdist.py dist/*.tar.gz

The archive is replaced atomically. Invalid archives and missing epochs fail
closed with a non-zero exit status.
"""
from __future__ import annotations

import argparse
import copy
import gzip
import io
import os
import sys
import tarfile
from pathlib import Path


def _read_epoch(value: int | str | None) -> int:
    raw = value if value is not None else os.environ.get("SOURCE_DATE_EPOCH")
    if raw is None or raw == "":
        raise ValueError("an epoch is required via --epoch or SOURCE_DATE_EPOCH")
    try:
        epoch = int(raw)
    except (TypeError, ValueError) as exc:
        raise ValueError(f"invalid epoch: {raw!r}") from exc
    if not 0 <= epoch <= 0xFFFFFFFF:
        raise ValueError("epoch must fit an unsigned 32-bit gzip timestamp")
    return epoch


def _normalized_member(member: tarfile.TarInfo, epoch: int) -> tarfile.TarInfo:
    item = copy.copy(member)
    item.mtime = epoch
    item.uid = 0
    item.gid = 0
    item.uname = ""
    item.gname = ""
    # Do not carry atime/ctime or other volatile pax metadata into the output.
    item.pax_headers = {}
    if item.isdir():
        item.mode = 0o755
        item.size = 0
    elif item.isfile():
        item.mode = 0o755 if item.mode & 0o111 else 0o644
    elif item.issym() or item.islnk():
        item.mode = 0o777
        item.size = 0
    else:
        raise ValueError(f"unsupported tar member type: {item.name!r}")
    return item


def normalize_archive(path: Path, epoch: int) -> None:
    """Rewrite one gzip-compressed tar archive with deterministic metadata."""
    path = Path(path)
    epoch = _read_epoch(epoch)
    members: list[tuple[tarfile.TarInfo, bytes | None]] = []
    with tarfile.open(path, mode="r:gz") as source:
        for member in source.getmembers():
            item = _normalized_member(member, epoch)
            data = source.extractfile(member).read() if member.isfile() else None
            members.append((item, data))

    members.sort(key=lambda pair: pair[0].name)
    tar_buffer = io.BytesIO()
    with tarfile.open(
        fileobj=tar_buffer, mode="w", format=tarfile.PAX_FORMAT
    ) as target:
        for item, data in members:
            if data is not None:
                item.size = len(data)
                target.addfile(item, io.BytesIO(data))
            else:
                target.addfile(item)

    temporary = path.with_name(path.name + ".tmp")
    try:
        with temporary.open("wb") as raw_output:
            with gzip.GzipFile(
                filename="", mode="wb", fileobj=raw_output, mtime=epoch
            ) as compressed:
                compressed.write(tar_buffer.getvalue())
        os.replace(temporary, path)
    finally:
        if temporary.exists():
            temporary.unlink()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("archives", type=Path, nargs="+")
    parser.add_argument(
        "--epoch",
        default=None,
        help="unsigned 32-bit timestamp (default: SOURCE_DATE_EPOCH)",
    )
    args = parser.parse_args(argv)
    try:
        epoch = _read_epoch(args.epoch)
    except ValueError as exc:
        print(f"normalize-sdist: {exc}", file=sys.stderr)
        return 1
    for archive in args.archives:
        try:
            if not archive.is_file():
                raise ValueError(f"archive not found: {archive}")
            normalize_archive(archive, epoch)
        except (OSError, tarfile.TarError, ValueError) as exc:
            print(f"normalize-sdist: {archive}: {exc}", file=sys.stderr)
            return 1
        print(f"normalized {archive} (epoch={epoch})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
