"""Regression tests for the G60 dark-pattern injection scan."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SCRIPT = ROOT / "scripts" / "dark_pattern_scan.py"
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


class DarkPatternScanTests(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self._tmp.cleanup)
        self.dir = Path(self._tmp.name)
        self.allowlist = self.dir / "allow.txt"
        self.allowlist.write_text(
            "# file|line|pattern_id\n", encoding="utf-8"
        )

    def _scan(self, text: str, name: str = "ui.html") -> subprocess.CompletedProcess[str]:
        path = self.dir / name
        path.write_text(text, encoding="utf-8")
        return _run(
            "--files", str(path),
            "--allowlist", str(self.allowlist),
        )

    def test_benign_copy_passes(self) -> None:
        result = self._scan("Continue to the dashboard\nNo hidden fees.\n")
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("findings=0", result.stdout)

    def test_false_urgency_fails(self) -> None:
        result = self._scan("Only 3 left — offer ends tonight!\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("urgency_false_scarcity", result.stdout)

    def test_confirmshaming_fails(self) -> None:
        result = self._scan("No thanks, I don't want to lose my data.\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("confirmshaming_guilt", result.stdout)

    def test_prechecked_checkbox_fails(self) -> None:
        result = self._scan('<input type="checkbox" checked>\n')
        self.assertEqual(result.returncode, 1)
        self.assertIn("hidden_default_prechecked", result.stdout)

    def test_deception_claim_fails(self) -> None:
        result = self._scan("100% guaranteed to pass\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("deception_absolute_claim", result.stdout)

    def test_allowlist_suppresses_one_finding(self) -> None:
        path = self.dir / "ui.html"
        path.write_text("Only 3 left — offer ends tonight!\n", encoding="utf-8")
        self.allowlist.write_text(
            f"{path.resolve().as_posix()}|1|urgency_false_scarcity\n", encoding="utf-8"
        )
        result = _run(
            "--files", str(path),
            "--allowlist", str(self.allowlist),
        )
        self.assertEqual(result.returncode, 0, result.stdout)

    def test_missing_file_fails_closed(self) -> None:
        result = _run(
            "--files", str(self.dir / "missing.html"),
            "--allowlist", str(self.allowlist),
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("not found", result.stdout)

    def test_invalid_allowlist_fails(self) -> None:
        self.allowlist.write_text("not-valid\n", encoding="utf-8")
        result = self._scan("Continue\n")
        self.assertEqual(result.returncode, 1)
        self.assertIn("expected file|line|pattern_id", result.stdout)

    def test_default_repo_scan_passes(self) -> None:
        result = _run()
        self.assertEqual(result.returncode, 0, result.stdout)
        self.assertIn("findings=0", result.stdout)

    def test_json_output_is_parseable(self) -> None:
        path = self.dir / "json.html"
        path.write_text("Only 3 left — offer ends tonight!\n", encoding="utf-8")
        result = _run(
            "--files", str(path),
            "--allowlist", str(self.allowlist),
            "--json",
        )
        payload = json.loads(result.stdout)
        self.assertEqual(payload["ok"], False)
        self.assertEqual(len(payload["findings"]), 1)
        self.assertEqual(payload["findings"][0]["pattern"], "urgency_false_scarcity")


if __name__ == "__main__":
    unittest.main()
