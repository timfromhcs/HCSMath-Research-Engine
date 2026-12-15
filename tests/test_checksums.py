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
