"""F-H674 regression: checksum manifest hardening.

SHWTY T2 finding: `write_checksums` rejected a newline only in the basename
(a newline in a *directory* component injected manifest lines), wrote
non-atomically (a crash could leave a truncated manifest that verifies a
subset), verification accepted duplicate entries, and generation could emit
entries that verification then rejected (generate/verify asymmetry).
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import checksums  # noqa: E402


class Generation(unittest.TestCase):
    def test_empty_file_list_refused(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaises(ValueError):
                checksums.write_checksums([], Path(d) / "SHA256SUMS.txt")

    def test_no_tmp_file_left_behind(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            art = Path(d) / "dist-test"
            art.mkdir()
            f = art / "a.whl"
            f.write_bytes(b"x")
            out = checksums.write_checksums([f], art / "SHA256SUMS.txt")
            self.assertTrue(out.is_file())
            self.assertEqual([], list(art.glob("*.tmp")))

    def test_escaping_artifact_refused(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dist-test").mkdir()
            (root / "elsewhere").mkdir()
            f = root / "elsewhere" / "a.whl"
            f.write_bytes(b"x")
            with self.assertRaises(ValueError):
                checksums.write_checksums([f], root / "dist-test" / "SHA256SUMS.txt")

    def test_sibling_allowlisted_dir_allowed(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / "dist-exe").mkdir()
            (root / "dist-installer").mkdir()
            f = root / "dist-exe" / "a.exe"
            f.write_bytes(b"x")
            out = checksums.write_checksums([f], root / "dist-installer" / "SHA256SUMS.txt")
            failures = checksums.verify_checksums(out, strict=True)
            self.assertEqual([], failures)

    def test_newline_in_directory_component_refused(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            art = root / "dist-test"
            art.mkdir()
            f = art / "a.whl"
            f.write_bytes(b"x")
            # Windows cannot create a newline in a directory name, so the guard
            # is exercised on the relative-path string it actually inspects.
            import unittest.mock as mock
            with mock.patch.object(checksums.os.path, "relpath",
                                   return_value="dist-test/bad\ndir/a.whl"):
                with self.assertRaises(ValueError) as ctx:
                    checksums.write_checksums([f], art / "SHA256SUMS.txt")
            self.assertIn("newline", str(ctx.exception))


class Verification(unittest.TestCase):
    def _manifest(self, tmp: Path, lines: list[str]) -> Path:
        art = tmp / "dist-test"
        art.mkdir(exist_ok=True)
        (art / "a.whl").write_bytes(b"x")
        digest = checksums.sha256_file(art / "a.whl")
        p = art / "SHA256SUMS.txt"
        p.write_text("\n".join(ln.format(digest=digest) for ln in lines) + "\n",
                     encoding="utf-8")
        return p

    def test_duplicate_same_digest_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = self._manifest(Path(d), ["{digest}  a.whl", "{digest}  a.whl"])
            failures = checksums.verify_checksums(p, strict=True)
            self.assertTrue(any("duplicate entry" in f for f in failures), failures)

    def test_conflicting_duplicate_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = self._manifest(Path(d), [
                "{digest}  a.whl",
                "0" * 64 + "  a.whl",
            ])
            failures = checksums.verify_checksums(p, strict=True)
            self.assertTrue(any("conflicting duplicate" in f for f in failures), failures)

    def test_single_entry_still_passes(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            p = self._manifest(Path(d), ["{digest}  a.whl"])
            self.assertEqual([], checksums.verify_checksums(p, strict=True))


if __name__ == "__main__":
    unittest.main()
