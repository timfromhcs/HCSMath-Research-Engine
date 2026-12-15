import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "checksums", ROOT / "scripts/checksums.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestChecksums(unittest.TestCase):
    def test_roundtrip_and_tamper_detection(self):
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / "a.whl").write_bytes(b"wheel-bytes")
            sub = base / "sub"
            sub.mkdir()
            (sub / "b.exe").write_bytes(b"exe-bytes")
            manifest = mod.write_checksums(
                [base / "a.whl", sub / "b.exe"], base / "SHA256SUMS.txt")
            self.assertTrue(manifest.is_file())
            self.assertEqual(mod.verify_checksums(manifest), [])
            (sub / "b.exe").write_bytes(b"tampered")
            failures = mod.verify_checksums(manifest)
            self.assertTrue(any("b.exe" in f for f in failures))

    def test_verify_resolves_cwd_relative_entries(self):
        # Manifest in a subdir listing cwd-relative paths (packaging CI).
        mod = _load()
        import os
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / "exe").mkdir()
            target = base / "exe" / "app.exe"
            target.write_bytes(b"exe")
            sub = base / "installer"
            sub.mkdir()
            manifest = sub / "SHA256SUMS.txt"
            digest = mod.sha256_file(target)
            manifest.write_text(f"{digest}  exe/app.exe\n", encoding="utf-8")
            old = os.getcwd()
            try:
                os.chdir(base)
                self.assertEqual(mod.verify_checksums(manifest), [])
            finally:
                os.chdir(old)

    def test_empty_and_absolute_and_malformed_fail_closed(self):
        # Helper auditor C1/C2/C5: these must never verify OK.
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            empty = base / "SHA256SUMS.txt"
            empty.write_text("# only a comment\n", encoding="utf-8")
            self.assertTrue(mod.verify_checksums(empty))
            self.assertEqual(
                mod.verify_checksums(empty, allow_empty=True), [])
            (base / "a.txt").write_text("hello", encoding="utf-8")
            digest = mod.sha256_file(base / "a.txt")
            abs_manifest = base / "ABS.txt"
            abs_manifest.write_text(
                f"{digest}  {(base / 'a.txt').as_posix()}\n", encoding="utf-8")
            failures = mod.verify_checksums(abs_manifest)
            self.assertTrue(any("absolute" in f for f in failures))
            bad = base / "BAD.txt"
            bad.write_text("xyzzy  a.txt\n", encoding="utf-8")
            failures = mod.verify_checksums(bad)
            self.assertTrue(any("malformed digest" in f for f in failures))
            escape = base / "ESC.txt"
            escape.write_text(f"{digest}  ../outside.txt\n", encoding="utf-8")
            failures = mod.verify_checksums(escape, strict=True)
            self.assertTrue(failures)

    def test_windows_drive_relative_rejected(self):
        # Auditor C-R1: "C:foo" must not bypass the absolute check.
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / "a.txt").write_text("hello", encoding="utf-8")
            digest = mod.sha256_file(base / "a.txt")
            m = base / "S.txt"
            m.write_text(f"{digest}  C:secret.txt\n", encoding="utf-8")
            failures = mod.verify_checksums(m)
            self.assertTrue(any("absolute" in f for f in failures))

    def test_root_relative_and_parent_escape_rejected(self):
        # Auditor C3-1/C3-2: root-relative Windows paths and non-allowlisted
        # parent escapes must fail; allowlisted sibling dirs still pass.
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / "a.txt").write_text("hello", encoding="utf-8")
            digest = mod.sha256_file(base / "a.txt")
            m = base / "S.txt"
            m.write_text(f"{digest}  \\secret.txt\n", encoding="utf-8")
            self.assertTrue(any("absolute" in f
                                for f in mod.verify_checksums(m)))
            sub = base / "dist-installer"
            sub.mkdir()
            sib = base / "dist-exe"
            sib.mkdir()
            (sib / "app.exe").write_bytes(b"x")
            d2 = mod.sha256_file(sib / "app.exe")
            m2 = sub / "S2.txt"
            m2.write_text(f"{d2}  ../dist-exe/app.exe\n", encoding="utf-8")
            self.assertEqual(mod.verify_checksums(m2, strict=True), [])
            (base / "other.txt").write_text("y", encoding="utf-8")
            d3 = mod.sha256_file(base / "other.txt")
            m3 = sub / "S3.txt"
            m3.write_text(f"{d3}  ../other.txt\n", encoding="utf-8")
            self.assertTrue(mod.verify_checksums(m3, strict=True))

    def test_missing_file_reported(self):
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            base = Path(td)
            (base / "a.txt").write_text("x", encoding="utf-8")
            manifest = mod.write_checksums([base / "a.txt"],
                                           base / "SHA256SUMS.txt")
            (base / "a.txt").unlink()
            failures = mod.verify_checksums(manifest)
            self.assertTrue(any("missing" in f for f in failures))


if __name__ == "__main__":
    unittest.main()
