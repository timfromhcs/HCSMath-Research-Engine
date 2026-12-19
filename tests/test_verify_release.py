"""Tests for scripts/verify_release.py (plan V13 Q-V13-1)."""

from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import verify_release  # noqa: E402


class FakeGh:
    """Minimal fake runner for the gh commands audit() uses (returns (code, out))."""

    def __init__(self, assets: list[str], files: dict[str, bytes], attest_ok=True):
        self.assets = assets
        self.files = files
        self.attest_ok = attest_ok
        self.calls: list[list[str]] = []

    def __call__(self, cmd, cwd=None, **kwargs):
        self.calls.append(list(cmd))
        if cmd[:3] == ["gh", "release", "view"]:
            return 0, json.dumps({"assets": [{"name": n} for n in self.assets]})
        if cmd[:3] == ["gh", "release", "download"]:
            name = cmd[cmd.index("--pattern") + 1]
            d = Path(cmd[cmd.index("--dir") + 1])
            (d / name).write_bytes(self.files.get(name, b""))
            return 0, ""
        if cmd[:2] == ["gh", "attestation"]:
            return (0, "verified") if self.attest_ok else (1, "no attestation")
        return 1, "unexpected command"


def make_files() -> tuple[dict[str, bytes], str, str]:
    whl = b"wheel-bytes"
    tar = b"sdist-bytes"
    import hashlib
    sums = (f"{hashlib.sha256(whl).hexdigest()}  hcsmath-1.0.0-py3-none-any.whl\n"
            f"{hashlib.sha256(tar).hexdigest()}  hcsmath-1.0.0.tar.gz\n")
    files = {"hcsmath-1.0.0-py3-none-any.whl": whl,
             "hcsmath-1.0.0.tar.gz": tar,
             "SHA256SUMS.txt": sums.encode()}
    return files, sums, ""


class Audit(unittest.TestCase):
    def test_good_release_passes(self) -> None:
        files, _sums, _ = make_files()
        fake = FakeGh(sorted(files), files)
        with tempfile.TemporaryDirectory() as td:
            failures, rep = verify_release.audit("x/y", "v1.0.0", Path(td),
                                                 True, runner=fake)
            self.assertEqual([], failures)
            self.assertTrue(rep["checksums"][0]["ok"])
            self.assertTrue(all(a["ok"] for a in rep["attestations"]))

    def test_missing_wheel_fails(self) -> None:
        files, _, _ = make_files()
        fake = FakeGh(["hcsmath-1.0.0.tar.gz", "SHA256SUMS.txt"], files)
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                               runner=fake)
            self.assertTrue(any("no wheel" in f for f in failures), failures)

    def test_tampered_asset_fails_checksum(self) -> None:
        files, _, _ = make_files()
        files["hcsmath-1.0.0.tar.gz"] = b"tampered"
        fake = FakeGh(sorted(files), files)
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                               runner=fake)
            self.assertTrue(any("digest mismatch" in f for f in failures), failures)

    def test_attestation_failure_fails_audit(self) -> None:
        files, _, _ = make_files()
        fake = FakeGh(sorted(files), files, attest_ok=False)
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), True,
                                               runner=fake)
            self.assertTrue(any("attestation" in f for f in failures), failures)

    def test_sbom_requires_checksum_coverage(self) -> None:
        files, _, _ = make_files()
        files["hcsmath-1.0.0.sbom.cdx.json"] = b"{}"
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                               runner=FakeGh(sorted(files), files))
            self.assertTrue(any("asset missing from checksum manifests" in f for f in failures))

    def test_omitted_wheel_or_windows_asset_fails(self) -> None:
        files, _, _ = make_files()
        files["SHA256SUMS.txt"] = files["SHA256SUMS.txt"].splitlines(keepends=True)[1]
        files["HCSMath.exe"] = b"exe"
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                               runner=FakeGh(sorted(files), files))
            self.assertTrue(any("checksum manifests" in f and ".whl" in f for f in failures))
            self.assertTrue(any("checksum manifests" in f and "HCSMath.exe" in f for f in failures))

    def test_sbom_with_checksum_passes(self) -> None:
        import hashlib
        files, _, _ = make_files()
        name = "hcsmath-1.0.0.sbom.cdx.json"
        files[name] = b"{}"
        files["SHA256SUMS.txt"] += f"{hashlib.sha256(files[name]).hexdigest()}  {name}\n".encode()
        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                               runner=FakeGh(sorted(files), files))
            self.assertEqual([], failures)

    def test_windows_assets_audited(self) -> None:
        import hashlib
        files, _, _ = make_files()
        exe = b"exe"
        files["HCSMath.exe"] = exe
        files["SHA256SUMS-windows.txt"] = (
            f"{hashlib.sha256(exe).hexdigest()}  HCSMath.exe\n").encode()
        fake = FakeGh(sorted(files), files)
        with tempfile.TemporaryDirectory() as td:
            failures, rep = verify_release.audit("x/y", "v1.0.0", Path(td), True,
                                                 runner=fake)
            self.assertEqual([], failures)
            self.assertTrue(any(c["file"] == "SHA256SUMS-windows.txt"
                                for c in rep["checksums"]))

    def test_no_attestation_is_reported_as_skipped(self) -> None:
        files, _, _ = make_files()
        fake = FakeGh(sorted(files), files)
        with tempfile.TemporaryDirectory() as td:
            failures, rep = verify_release.audit("x/y", "v1.0.0", Path(td), False,
                                                 runner=fake)
            self.assertEqual([], failures)
            self.assertTrue(any("attestation" in s for s in rep["skipped"]))

    def test_missing_release(self) -> None:
        def bad(cmd, cwd=None, **kw):
            return 1, "not found"

        with tempfile.TemporaryDirectory() as td:
            failures, _ = verify_release.audit("x/y", "v9.9.9", Path(td), False,
                                               runner=bad)
            self.assertTrue(any("not found" in f for f in failures))


if __name__ == "__main__":
    unittest.main()
