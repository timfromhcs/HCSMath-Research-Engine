import subprocess
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))
import auto_release

ROOT = Path(__file__).resolve().parent.parent

class TestAutoRelease(unittest.TestCase):
    def test_legacy_execute_is_disabled(self):
        proc = subprocess.run([sys.executable, "scripts/auto_release.py", "--execute"],
                              cwd=ROOT, capture_output=True, text=True, timeout=15)
        self.assertNotEqual(proc.returncode, 0)
        self.assertIn("publishing here is disabled", proc.stderr)

    def test_manual_workflow_is_read_only_preflight(self):
        wf = (ROOT / ".github/workflows/release.yml").read_text(encoding="utf-8")
        self.assertIn("release_gate.py", wf)
        self.assertNotIn("contents: write", wf)
        self.assertNotIn("gh release create", wf)

    def test_publish_verifies_assets_before_publication(self):
        wf = (ROOT / ".github/workflows/auto-release.yml").read_text(encoding="utf-8")
        self.assertLess(wf.index('python3 scripts/verify_release.py "v$VERSION"'),
                        wf.index('gh release edit "v$VERSION" --draft=false'))
        self.assertIn(".headBranch==\\\"main\\\"", wf)

    def test_auto_release_attaches_wheel_and_checksums(self):
        wf = (ROOT / ".github/workflows/auto-release.yml").read_text(
            encoding="utf-8")
        self.assertIn("python3 -m build --outdir dist-release", wf)
        self.assertIn("scripts/checksums.py", wf)
        self.assertIn("gh release upload", wf)

    def test_sbom_is_created_before_it_is_checksummed(self):
        wf = (ROOT / ".github/workflows/auto-release.yml").read_text(encoding="utf-8")
        sbom = wf.index("python3 scripts/make_sbom.py")
        sums = wf.index("python3 scripts/checksums.py dist-release/*.whl")
        self.assertLess(sbom, sums)
        self.assertIn('"dist-release/hcsmath-$VERSION.sbom.cdx.json" --out', wf)
        self.assertIn("scripts/checksums.py --verify dist-release/SHA256SUMS.txt --strict", wf)

    def test_bump_patch(self):
        self.assertEqual(auto_release.bump("0.1.0", "patch"), "0.1.1")
    def test_bump_minor(self):
        self.assertEqual(auto_release.bump("0.1.9", "minor"), "0.2.0")
    def test_bump_major(self):
        self.assertEqual(auto_release.bump("0.9.9", "major"), "1.0.0")
    def test_bad_version(self):
        with self.assertRaises(ValueError):
            auto_release.bump("v1", "patch")
    def test_version_file(self):
        self.assertRegex(auto_release.read_version(), r"^\d+\.\d+\.\d+$")
    def test_theorem_count_positive(self):
        self.assertGreaterEqual(sum(auto_release.count_theorems().values()), 33)
    def test_notes_honest(self):
        n = auto_release.notes("0.1.0", "CI green", "Mathlib CI green")
        self.assertIn("formally verified", n)
        self.assertIn("No novelty", n)
        self.assertIn("SHA-256", n)

if __name__ == "__main__":
    unittest.main()
