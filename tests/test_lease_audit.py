"""Regression tests for the G54/G80 branch lease/rollback audit."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from datetime import UTC, datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "lease_audit.py"
ENV = {**os.environ, "PYTHONUTF8": "1"}


def _run(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SCRIPT), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENV,
        check=False,
    )


def _entry(branch: str = "feature/example", **overrides: object) -> dict[str, object]:
    now = datetime.now(UTC)
    entry: dict[str, object] = {
        "schema_version": 1,
        "branch": branch,
        "created_at": now.isoformat().replace("+00:00", "Z"),
        "expires_at": (now + timedelta(days=1)).isoformat().replace("+00:00", "Z"),
        "owner": "lead",
        "purpose": "test lease",
        "revert_commit": "0000000",
    }
    entry.update(overrides)
    return entry


class LeaseAuditTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.path = Path(self._tmp.name) / "leases.jsonl"

    def _write(self, entries: list[dict[str, object]]) -> None:
        self.path.write_text(
            "".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries),
            encoding="utf-8",
        )

    def _audit(self, *extra: str) -> subprocess.CompletedProcess[str]:
        return _run("--leases", str(self.path), *extra)

    def test_valid_lease_passes_without_commit_check(self) -> None:
        self._write([_entry()])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("leases=1", result.stdout)

    def test_missing_ledger_is_ok(self) -> None:
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertIn("leases=0", result.stdout)

    def test_expired_lease_fails(self) -> None:
        past = datetime.now(UTC) - timedelta(days=2)
        self._write([_entry(created_at=past.isoformat().replace("+00:00", "Z"), expires_at=(past + timedelta(days=1)).isoformat().replace("+00:00", "Z"))])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("expired", result.stderr)

    def test_expiry_not_after_creation_fails(self) -> None:
        self._write([_entry(created_at="2026-12-27T00:00:00Z", expires_at="2026-12-27T00:00:00Z")])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("expires_at", result.stderr)

    def test_missing_required_key_fails(self) -> None:
        entry = _entry()
        entry.pop("purpose")
        self._write([entry])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("purpose", result.stderr)

    def test_duplicate_branch_fails(self) -> None:
        self._write([_entry(), _entry()])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("duplicate branch", result.stderr)

    def test_protected_branch_fails(self) -> None:
        self._write([_entry(branch="main")])
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("protected branch", result.stderr)

    def test_malformed_json_fails(self) -> None:
        self.path.write_text("not json\n", encoding="utf-8")
        result = self._audit("--no-check-commits")
        self.assertEqual(result.returncode, 1)
        self.assertIn("Expecting value", result.stderr)

    def test_commit_check_uses_head(self) -> None:
        head = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True
        ).strip()
        self._write([_entry(revert_commit=head)])
        result = self._audit()
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_commit_check_rejects_unknown_sha(self) -> None:
        self._write([_entry(revert_commit="deadbeef")])
        result = self._audit()
        self.assertEqual(result.returncode, 1)
        self.assertIn("does not exist", result.stderr)

    def test_json_output_is_parseable(self) -> None:
        self._write([_entry()])
        result = self._audit("--no-check-commits", "--json")
        payload = json.loads(result.stdout)
        self.assertEqual(payload["ok"], True)
        self.assertEqual(payload["leases"], 1)


if __name__ == "__main__":
    unittest.main()
