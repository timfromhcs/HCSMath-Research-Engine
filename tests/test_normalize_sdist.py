from __future__ import annotations

import io
import os
import tarfile
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import normalize_sdist as normalizer  # noqa: E402


def _make_archive(path: Path, mtime: int, uid: int) -> None:
    """Create a small sdist-like archive with deliberately volatile metadata."""
    with tarfile.open(path, mode="w:gz") as archive:
        directory = tarfile.TarInfo("pkg")
        directory.type = tarfile.DIRTYPE
        directory.mtime = mtime
        directory.uid = uid
        archive.addfile(directory)
        for name, data in (("pkg/a.txt", b"alpha\n"), ("pkg/b.txt", b"beta\n")):
            member = tarfile.TarInfo(name)
            member.size = len(data)
            member.mtime = mtime + 1
            member.uid = uid
            member.mode = 0o644
            archive.addfile(member, io.BytesIO(data))


class TestNormalizeSdist(unittest.TestCase):
    def test_independent_archives_become_byte_identical(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            first = root / "first.tar.gz"
            second = root / "second.tar.gz"
            _make_archive(first, mtime=100, uid=10)
            _make_archive(second, mtime=200, uid=20)
            normalizer.normalize_archive(first, 123456)
            normalizer.normalize_archive(second, 123456)
            self.assertEqual(first.read_bytes(), second.read_bytes())

    def test_metadata_and_gzip_timestamp_are_normalized(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            archive_path = Path(tmpdir) / "artifact.tar.gz"
            _make_archive(archive_path, mtime=100, uid=10)
            normalizer.normalize_archive(archive_path, 123456)
            self.assertEqual(
                int.from_bytes(archive_path.read_bytes()[4:8], "little"),
                123456,
            )
            with tarfile.open(archive_path, mode="r:gz") as archive:
                for member in archive.getmembers():
                    self.assertEqual(member.mtime, 123456)
                    self.assertEqual(member.uid, 0)
                    self.assertEqual(member.gid, 0)
                    self.assertEqual(member.uname, "")
                    self.assertEqual(member.gname, "")
                self.assertEqual(
                    archive.extractfile("pkg/a.txt").read(), b"alpha\n"
                )

    def test_missing_epoch_fails_closed_without_replacing_archive(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            archive_path = Path(tmpdir) / "artifact.tar.gz"
            _make_archive(archive_path, mtime=100, uid=10)
            before = archive_path.read_bytes()
            with patch.dict(os.environ, {}, clear=True):
                self.assertEqual(normalizer.main([str(archive_path)]), 1)
            self.assertEqual(archive_path.read_bytes(), before)

    def test_invalid_archive_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            archive_path = Path(tmpdir) / "artifact.tar.gz"
            archive_path.write_bytes(b"not a gzip archive")
            self.assertEqual(normalizer.main([str(archive_path), "--epoch", "1"]), 1)


if __name__ == "__main__":
    unittest.main()
