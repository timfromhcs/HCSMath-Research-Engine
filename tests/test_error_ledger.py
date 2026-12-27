"""Regression tests for the G56/G68 error trace and cap (scripts/error_ledger.py)."""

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
SCRIPT = ROOT / "scripts" / "error_ledger.py"
CHECK = ROOT / "scripts" / "check_errors.py"
CAP_SCRIPT = ROOT / "scripts" / "ledger_cap.py"
ENV = {**os.environ, "PYTHONUTF8": "1"}


def _entry(index: int, **overrides: object) -> dict[str, object]:
    ts = (datetime.now(UTC) + timedelta(seconds=index)).isoformat().replace(
        "+00:00", "Z"
    )
    entry: dict[str, object] = {
        "schema_version": 1,
        "ts": ts,
        "run_id": f"run-{index}",
        "component": "tests.error_ledger",
        "event": "error",
        "exit_code": 1,
        "message": f"failure {index}",
    }
    entry.update(overrides)
    return entry


def _write(path: Path, entries: list[dict[str, object]]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(
        "".join(json.dumps(entry, sort_keys=True) + "\n" for entry in entries),
        encoding="utf-8",
    )


def _run(script: Path, *args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(script), *args],
        capture_output=True,
        text=True,
        encoding="utf-8",
        env=ENV,
        check=False,
    )


class ErrorLedgerTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.path = Path(self._tmp.name) / "ERROR_TRACE.jsonl"

    def _entries(self, count: int) -> list[dict[str, object]]:
        return [_entry(index) for index in range(count)]

    def test_valid_ledger_passes(self) -> None:
        _write(self.path, self._entries(3))
        result = _run(CHECK, "--path", str(self.path))
        payload = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["entries"], 3)
        self.assertEqual(payload["errors"], [])

    def test_missing_ledger_is_ok(self) -> None:
        result = _run(CHECK, "--path", str(self.path))
        payload = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(payload["entries"], 0)

    def test_malformed_line_fails_with_line_number(self) -> None:
        _write(self.path, self._entries(2))
        self.path.write_text(
            self.path.read_text(encoding="utf-8") + "not json\n", encoding="utf-8"
        )
        result = _run(CHECK, "--path", str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertIn(":3:", result.stdout)

    def test_missing_required_key_fails(self) -> None:
        entry = _entry(1)
        entry.pop("exit_code")
        _write(self.path, [entry])
        result = _run(CHECK, "--path", str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("exit_code", result.stdout)

    def test_naive_timestamp_fails(self) -> None:
        _write(self.path, [_entry(1, ts="2026-12-27T00:00:00")])  # type: ignore[arg-type]
        result = _run(CHECK, "--path", str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("timezone", result.stdout)

    def test_unsupported_event_fails(self) -> None:
        _write(self.path, [_entry(1, event="warning")])  # type: ignore[arg-type]
        result = _run(CHECK, "--path", str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertIn("event", result.stdout)

    def test_cap_enforces_archive_and_log(self) -> None:
        _write(self.path, self._entries(1001))
        result = _run(CAP_SCRIPT, "--path", str(self.path))
        payload = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertTrue(payload["ok"])
        self.assertEqual(payload["entries"], 1000)
        self.assertEqual(payload["dropped"], 1)
        self.assertIsNotNone(payload["archive"])
        self.assertEqual(len(self.path.read_text(encoding="utf-8").splitlines()), 1000)
        archive = Path(self._tmp.name) / payload["archive"]
        self.assertEqual(len(archive.read_text(encoding="utf-8").splitlines()), 1)
        log = self.path.with_name(self.path.name + ".log")
        log_text = log.read_text(encoding="utf-8")
        self.assertIn("records_dropped", log_text)
        self.assertIn('"dropped": 1', log_text)

    def test_cap_check_fails_before_enforcement(self) -> None:
        _write(self.path, self._entries(1001))
        result = _run(CAP_SCRIPT, "--path", str(self.path), "--check")
        self.assertEqual(result.returncode, 1)
        self.assertEqual(len(self.path.read_text(encoding="utf-8").splitlines()), 1001)
        enforced = _run(CAP_SCRIPT, "--path", str(self.path))
        self.assertEqual(enforced.returncode, 0, enforced.stderr)
        checked = _run(CAP_SCRIPT, "--path", str(self.path), "--check")
        self.assertEqual(checked.returncode, 0, checked.stdout)

    def test_append_beyond_cap_archives(self) -> None:
        _write(self.path, self._entries(1000))
        result = _run(
            SCRIPT,
            "append",
            "--path",
            str(self.path),
            "--entry",
            json.dumps(_entry(1000)),
        )
        payload = json.loads(result.stdout)
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(payload["entries"], 1000)
        self.assertEqual(payload["dropped"], 1)
        self.assertEqual(len(self.path.read_text(encoding="utf-8").splitlines()), 1000)

    def test_invalid_append_does_not_write(self) -> None:
        _write(self.path, self._entries(1))
        before = self.path.read_bytes()
        result = _run(
            SCRIPT,
            "append",
            "--path",
            str(self.path),
            "--entry",
            json.dumps({"schema_version": 1, "ts": "2026-12-27T00:00:00Z"}),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("missing required keys", result.stdout)
        self.assertEqual(self.path.read_bytes(), before)

    def test_corrupt_ledger_cap_fails_closed(self) -> None:
        _write(self.path, self._entries(1))
        self.path.write_text(
            self.path.read_text(encoding="utf-8") + "not json\n", encoding="utf-8"
        )
        before = self.path.read_bytes()
        result = _run(CAP_SCRIPT, "--path", str(self.path))
        self.assertEqual(result.returncode, 1)
        self.assertEqual(self.path.read_bytes(), before)
        self.assertFalse(self.path.with_name(self.path.name + ".log").exists())


if __name__ == "__main__":
    unittest.main()
