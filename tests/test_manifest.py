"""Regression tests for scripts/manifest.py (Q-V17-53 F4)."""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import manifest  # noqa: E402


class TestManifestTooling(unittest.TestCase):
    def test_build_manifest_uses_posix_paths_and_raw_sha256(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            path = Path(tmpdir) / "artifact.txt"
            path.write_bytes(b"hello\r\n")
            result = manifest.build_manifest([str(path)])
            self.assertEqual(list(result), [path.as_posix()])
            self.assertEqual(
                result[path.as_posix()], hashlib.sha256(b"hello\r\n").hexdigest()
            )
            normalized = manifest.build_manifest(
                [str(path)], lf_normalize=True
            )
            self.assertEqual(
                normalized[path.as_posix()], hashlib.sha256(b"hello\n").hexdigest()
            )
            proc = subprocess.run(
                [
                    sys.executable, str(Path(manifest.__file__)),
                    "--lf-normalize", str(path),
                ],
                capture_output=True,
                text=True,
                timeout=30,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            cli_result = json.loads(proc.stdout)
            self.assertEqual(
                cli_result[path.as_posix()], hashlib.sha256(b"hello\n").hexdigest()
            )
            boundary = Path(tmpdir) / "boundary.txt"
            data = b"a" * 65535 + b"\r\n" + b"b"
            boundary.write_bytes(data)
            normalized_boundary = manifest.build_manifest(
                [str(boundary)], lf_normalize=True
            )
            self.assertEqual(
                normalized_boundary[boundary.as_posix()],
                hashlib.sha256(data.replace(b"\r\n", b"\n")).hexdigest(),
            )

    def test_build_manifest_walks_directory(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            (root / "b.txt").write_text("b", encoding="utf-8")
            (root / "a.txt").write_text("a", encoding="utf-8")
            result = manifest.build_manifest([str(root)])
            self.assertEqual(
                list(result), [(root / "a.txt").as_posix(), (root / "b.txt").as_posix()]
            )


    def test_qv1753_bundle_manifest_matches_lf_hashes(self) -> None:
        # Q-V19-12: bundle manifest hashes are LF-normalized (git-blob
        # equivalent) since 2026-12-25 regeneration; they must match
        # --lf-normalize hashes of the worktree files on any platform.
        repo = Path(__file__).resolve().parent.parent
        bundle = json.loads(
            (repo / "publication" / "manifest-q-v17-53-p24-p25.json").read_text(
                encoding="utf-8"
            )
        )
        self.assertEqual(bundle["algorithm"], "sha256")
        self.assertIn("LF-normalized", bundle["note"])
        for rel, expected in sorted(bundle["files"].items()):
            got = manifest.sha256_file(repo / rel, lf_normalize=True)
            self.assertEqual(got, expected, rel)


if __name__ == "__main__":
    unittest.main()
