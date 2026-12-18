"""Tests for scripts/release_gate.py (plan V12, gates G13/G17/G18).

The gate is what stands between "local work" and "a tag that claims a release",
so each check gets a negative case: the gate must fail closed, not warn.
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import release_gate  # noqa: E402


def make_repo(tmp: Path, version: str = "1.2.3", pyproject_version: str | None = None,
              changelog: str | None = None) -> Path:
    (tmp / "VERSION").write_text(version, encoding="utf-8")
    (tmp / "pyproject.toml").write_text(
        f'[project]\nversion = "{pyproject_version or version}"\n', encoding="utf-8")
    (tmp / "CHANGELOG.md").write_text(
        changelog if changelog is not None else f"# Changelog\n\n## v{version} - 2026-12-18\n",
        encoding="utf-8")
    return tmp


class VersionSync(unittest.TestCase):
    def test_ok(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures: list[str] = []
            self.assertEqual("1.2.3", release_gate.check_version_sync(root, failures))
            self.assertEqual([], failures)

    def test_mismatch_detected(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), "1.2.3", pyproject_version="1.2.4")
            failures = release_gate.run_gate(root, None, None, True, False)
            self.assertTrue(any("pyproject" in f for f in failures), failures)


class Changelog(unittest.TestCase):
    def test_missing_entry_detected(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), changelog="# Changelog\n\n## v0.0.1\n")
            failures = release_gate.run_gate(root, None, None, True, False)
            self.assertTrue(any("CHANGELOG" in f for f in failures), failures)


class OfflineSkipsCi(unittest.TestCase):
    def test_offline_does_not_require_repo(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures = release_gate.run_gate(root, None, None, True, False)
            self.assertFalse(any("CI" in f for f in failures), failures)

    def test_online_without_repo_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures = release_gate.run_gate(root, None, None, False, False)
            self.assertTrue(any("CI" in f or "HEAD" in f for f in failures), failures)


class SelfAuditGate(unittest.TestCase):
    def test_missing_self_audit_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures = release_gate.run_gate(root, None, None, True, False)
            self.assertTrue(any("self_audit" in f for f in failures), failures)


class Worktree(unittest.TestCase):
    def test_not_a_git_repo_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures = release_gate.run_gate(root, None, None, True, False)
            self.assertTrue(any("git status failed" in f or "worktree" in f
                                for f in failures), failures)


class Contract(unittest.TestCase):
    def test_missing_contract_is_a_note_by_default(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            notes: list[str] = []
            failures: list[str] = []
            release_gate.check_contract(root, "1.2.3", False, failures, notes)
            self.assertEqual([], failures)
            self.assertTrue(any("slice contract" in n for n in notes), notes)

    def test_missing_contract_fails_when_required(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures: list[str] = []
            release_gate.check_contract(root, "1.2.3", True, failures, [])
            self.assertTrue(any("slice contract" in f for f in failures), failures)

    def test_incomplete_contract_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            cdir = root / "research" / "contracts"
            cdir.mkdir(parents=True)
            (cdir / "v1.2.3.md").write_text("# empty\n", encoding="utf-8")
            failures: list[str] = []
            release_gate.check_contract(root, "1.2.3", True, failures, [])
            self.assertTrue(any("incomplete" in f for f in failures), failures)


class Checksums(unittest.TestCase):
    def test_missing_assets_dir_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d))
            failures = release_gate.run_gate(root, None, Path(d) / "dist", True, False)
            self.assertTrue(any("SHA256SUMS" in f for f in failures), failures)


if __name__ == "__main__":
    unittest.main()
