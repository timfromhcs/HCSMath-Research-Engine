"""Tests for scripts/make_sbom.py (plan V13 Q-V13-4): deterministic CycloneDX."""

import hashlib
import json
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import make_sbom  # noqa: E402


def make_wheel(d: Path) -> Path:
    whl = d / "hcsmath-9.9.9-py3-none-any.whl"
    with zipfile.ZipFile(whl, "w") as zf:
        zf.writestr("hcsmath/__init__.py", "x = 1\n")
        zf.writestr("hcsmath-9.9.9.dist-info/METADATA", "Name: hcsmath\n")
    return whl


class Sbom(unittest.TestCase):
    def test_inventory_hashes_and_component(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            whl = make_wheel(Path(td))
            sbom = make_sbom.build_sbom(whl, "9.9.9")
            self.assertEqual("CycloneDX", sbom["bomFormat"])
            comp = sbom["metadata"]["component"]
            self.assertEqual("pkg:pypi/hcsmath@9.9.9", comp["purl"])
            names = [c["name"] for c in sbom["components"]]
            self.assertEqual(sorted(names), names)
            by_name = {c["name"]: c for c in sbom["components"]}
            expect = hashlib.sha256(b"x = 1\n").hexdigest()
            self.assertEqual(expect, by_name["hcsmath/__init__.py"]["hashes"][0]["content"])

    def test_deterministic_bytes(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            whl = make_wheel(Path(td))
            a = Path(td) / "a.json"
            b = Path(td) / "b.json"
            self.assertEqual(0, make_sbom.main([str(whl), "--version", "9.9.9", "--out", str(a)]))
            self.assertEqual(0, make_sbom.main([str(whl), "--version", "9.9.9", "--out", str(b)]))
            self.assertEqual(a.read_bytes(), b.read_bytes())
            json.loads(a.read_text(encoding="utf-8"))  # valid JSON

    def test_missing_wheel_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            out = Path(td) / "o.json"
            rc = make_sbom.main([str(Path(td) / "nope.whl"), "--version", "1", "--out", str(out)])
            self.assertEqual(1, rc)
            self.assertFalse(out.exists())

    def test_bad_zip_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            bad = Path(td) / "bad.whl"
            bad.write_bytes(b"not a zip")
            rc = make_sbom.main([str(bad), "--version", "1", "--out", str(Path(td) / "o.json")])
            self.assertEqual(1, rc)

    def test_cli_subprocess(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            whl = make_wheel(Path(td))
            out = Path(td) / "s.cdx.json"
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts" / "make_sbom.py"), str(whl),
                 "--version", "9.9.9", "--out", str(out)],
                capture_output=True, text=True, timeout=60)
            self.assertEqual(0, proc.returncode, proc.stderr)
            self.assertTrue(out.is_file())


class SbomExe(unittest.TestCase):
    """Q-V17-38: SBOM for PyInstaller EXE bundles."""

    def make_exe(self, d: Path) -> Path:
        exe = d / "HCSMath.exe"
        exe.write_bytes(b"MZ" + b"\x00" * 1024)  # minimal PE-like header
        return exe

    def test_exe_sbom_single_file_component(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            exe = self.make_exe(Path(td))
            sbom = make_sbom.build_sbom_exe(exe, "9.9.9")
            self.assertEqual("CycloneDX", sbom["bomFormat"])
            comp = sbom["metadata"]["component"]
            self.assertEqual("application", comp["type"])
            self.assertEqual("pkg:generic/hcsmath-windows@9.9.9", comp["purl"])
            self.assertEqual(1, len(sbom["components"]))
            fc = sbom["components"][0]
            self.assertEqual("HCSMath.exe", fc["name"])
            expect = hashlib.sha256(exe.read_bytes()).hexdigest()
            self.assertEqual(expect, fc["hashes"][0]["content"])
            self.assertEqual("1026", fc["properties"][0]["value"])  # 2 + 1024

    def test_exe_cli_kind_detection(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            exe = self.make_exe(Path(td))
            out = Path(td) / "exe-sbom.json"
            rc = make_sbom.main([str(exe), "--version", "9.9.9", "--out", str(out)])
            self.assertEqual(0, rc)
            data = json.loads(out.read_text(encoding="utf-8"))
            self.assertEqual("application", data["metadata"]["component"]["type"])

    def test_exe_cli_explicit_kind(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            exe = self.make_exe(Path(td))
            # Rename to .bin to test explicit --kind
            bin_file = Path(td) / "HCSMath.bin"
            bin_file.write_bytes(exe.read_bytes())
            out = Path(td) / "bin-sbom.json"
            rc = make_sbom.main([str(bin_file), "--kind", "exe",
                                 "--version", "9.9.9", "--out", str(out)])
            self.assertEqual(0, rc)

    def test_unknown_extension_fails(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            weird = Path(td) / "artifact.dat"
            weird.write_bytes(b"data")
            out = Path(td) / "o.json"
            rc = make_sbom.main([str(weird), "--version", "1", "--out", str(out)])
            self.assertEqual(1, rc)
            self.assertFalse(out.exists())


if __name__ == "__main__":
    unittest.main()
