"""Build shim (Q-V17-28): deterministic sdist archives.

The wheel is already byte-reproducible under SOURCE_DATE_EPOCH, but
setuptools stamps generated sdist entries (egg-info, PKG-INFO) and the
gzip header with build time. This subclass re-packs the gztar with
all member mtimes/owners clamped to SOURCE_DATE_EPOCH (default:
1980-01-01 zip epoch-compatible fallback 0) so two clean builds from
the same tree are byte-identical. No runtime behavior changes.
"""
from __future__ import annotations

import gzip
import io
import os
import tarfile

from setuptools import setup
from setuptools.command.sdist import sdist


def _epoch() -> int:
    try:
        return int(os.environ.get("SOURCE_DATE_EPOCH", "0"))
    except ValueError:
        return 0


class _DeterministicSdist(sdist):
    def make_archive(self, base_name, format, root_dir=".", base_dir="",
                     owner=None, group=None):
        archive = super().make_archive(
            base_name, format, root_dir=root_dir, base_dir=base_dir,
            owner=owner, group=group)
        if format == "gztar" and archive.endswith(".tar.gz"):
            self._rewrite_deterministic(archive)
        return archive

    @staticmethod
    def _rewrite_deterministic(path: str) -> None:
        epoch = _epoch()
        members = []
        with tarfile.open(path, "r:gz") as src:
            for member in src.getmembers():
                data = src.extractfile(member).read() \
                    if member.isfile() else None
                members.append((member, data))
        raw = io.BytesIO()
        with gzip.GzipFile(filename="", mode="wb", compresslevel=9,
                           mtime=epoch, fileobj=raw) as gz:
            with tarfile.open(fileobj=gz, mode="w") as dst:
                for member, data in members:
                    member.mtime = epoch
                    member.uid = member.gid = 0
                    member.uname = member.gname = ""
                    member.pax_headers = {}
                    if data is not None:
                        member.size = len(data)
                        dst.addfile(member, io.BytesIO(data))
                    else:
                        dst.addfile(member)
        with open(path, "wb") as fh:
            fh.write(raw.getvalue())


setup(cmdclass={"sdist": _DeterministicSdist})
