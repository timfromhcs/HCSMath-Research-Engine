"""Regression tests for Q-V17-57 operating telemetry snapshots."""
from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "scripts"))

import operating_telemetry as ot  # noqa: E402


class FakeDist:
    def __init__(self, name: str, version: str) -> None:
        self.metadata = {"Name": name}
        self.version = version


class TestAttemptSummary(unittest.TestCase):
    def test_counts_outcomes_rates_and_corrupt_lines(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            ledger = root / "research" / "ledger"
            ledger.mkdir(parents=True)
            (ledger / "a.jsonl").write_text(
                '{"outcome":"closed"}\n{"outcome":"goals"}\nnot json\n',
                encoding="utf-8",
            )
            stability = root / "research" / "stability" / "q-v17-50"
            stability.mkdir(parents=True)
            (stability / "attempts.jsonl").write_text(
                '{"outcome":"failed"}\n{"outcome":"blocked"}\n'
                '{"outcome":"closed"}\n{"outcome":"blocked_failed"}\n'
                '{"outcome":" Closed "}\n{"outcome":" failed "}\n[]\n',
                encoding="utf-8",
            )
            summary = ot.attempt_summary(root)
            self.assertEqual(summary["files"], 2)
            self.assertEqual(summary["records"], 8)
            self.assertEqual(summary["corrupt_lines"], 2)
            self.assertEqual(
                summary["by_outcome"],
                {
                    " Closed ": 1,
                    "blocked": 1,
                    "blocked_failed": 1,
                    "closed": 2,
                    "failed": 1,
                    " failed ": 1,
                    "goals": 1,
                },
            )
            self.assertAlmostEqual(summary["closed_rate"], 3 / 8)
            self.assertAlmostEqual(summary["failed_rate"], 2 / 8)
            self.assertAlmostEqual(summary["blocked_rate"], 1 / 8)

    def test_ignores_telemetry_snapshots(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            telemetry = root / "research" / "stability" / "q-v17-57"
            telemetry.mkdir(parents=True)
            (telemetry / "telemetry.jsonl").write_text(
                '{"outcome":"closed"}\n', encoding="utf-8"
            )
            summary = ot.attempt_summary(root)
            self.assertEqual(summary["files"], 0)
            self.assertEqual(summary["records"], 0)
            ledger = root / "research" / "ledger"
            ledger.mkdir(parents=True)
            attempts = ledger / "a.jsonl"
            attempts.write_text('{"outcome":"closed"}\n', encoding="utf-8")
            self.assertEqual(ot.attempt_summary(root)["records"], 1)
            self.assertEqual(
                ot.attempt_summary(root, exclude_path=attempts)["records"], 0
            )


class TestCiSnapshot(unittest.TestCase):
    @patch("operating_telemetry.ci_ledger.fetch")
    def test_maps_runs_durations_and_failed_jobs(self, fetch) -> None:
        fetch.return_value = (
            [{
                "databaseId": 1,
                "name": "CI",
                "status": "completed",
                "conclusion": "failure",
                "headSha": "abc123",
                "createdAt": "2026-12-25T00:00:00Z",
                "updatedAt": "2026-12-25T00:02:00Z",
            }],
            {"1": [
                {"name": "Lean build", "conclusion": "failure"},
                {"name": "Python tests", "conclusion": "success"},
            ]},
        )
        snapshot = ot.ci_snapshot("owner/repo", 5)
        self.assertEqual(snapshot["status"], "ok")
        row = snapshot["runs"][0]
        self.assertEqual(row["duration_seconds"], 120)
        self.assertEqual(row["failed_jobs"], ["Lean build"])

    @patch("operating_telemetry.ci_ledger.fetch")
    def test_fetch_failure_is_visible(self, fetch) -> None:
        fetch.side_effect = RuntimeError("gh unavailable")
        snapshot = ot.ci_snapshot("owner/repo", 5)
        self.assertEqual(snapshot["status"], "unavailable")
        self.assertIn("gh unavailable", snapshot["detail"])


class TestInventoryAndParsers(unittest.TestCase):
    @patch("operating_telemetry.importlib.metadata.distributions")
    def test_dependency_inventory_is_sorted_and_hashed(self, distributions) -> None:
        distributions.return_value = [FakeDist("zeta", "1"), FakeDist("Alpha", "2")]
        snapshot = ot.dependency_inventory()
        self.assertEqual(snapshot["status"], "ok")
        self.assertEqual(snapshot["package_count"], 2)
        self.assertEqual(snapshot["packages"], [["Alpha", "2"], ["zeta", "1"]])
        self.assertEqual(len(snapshot["inventory_sha256"]), 64)

    def test_parse_statm(self) -> None:
        self.assertEqual(ot.parse_statm("100 50 0 0 0 0 0", 4096), 50 * 4096)
        with self.assertRaises(ValueError):
            ot.parse_statm("invalid", 4096)

    def test_parse_powercfg_active_scheme(self) -> None:
        parsed = ot.parse_powercfg_active_scheme(
            "GUID des Energieschemas: 8c5e7fda-0000-0000-0000-000000000000\n"
            "  (Balanced)\n"
        )
        self.assertEqual(parsed["guid"], "8c5e7fda-0000-0000-0000-000000000000")
        self.assertEqual(parsed["name"], "Balanced")


class TestSnapshotAndCli(unittest.TestCase):
    def test_snapshot_schema_and_energy_honesty(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            root = Path(tmpdir)
            with (
                patch.object(ot, "dependency_inventory", return_value={"status": "ok"}),
                patch.object(ot, "memory_snapshot", return_value={"status": "ok"}),
                patch.object(ot, "power_snapshot", return_value={"status": "ok"}),
            ):
                snapshot = ot.build_snapshot(
                    root, include_ci=False, now="2026-12-25T00:00:00Z"
                )
            self.assertEqual(snapshot["schema"], ot.SCHEMA)
            self.assertEqual(snapshot["timestamp_utc"], "2026-12-25T00:00:00Z")
            self.assertEqual(snapshot["ci"], {"status": "skipped"})
            self.assertEqual(snapshot["energy"]["status"], "unavailable")
            self.assertIn("Telemetry only", snapshot["honesty"])
            json.dumps(snapshot, allow_nan=False)

    def test_cli_appends_jsonl(self) -> None:
        with tempfile.TemporaryDirectory() as tmpdir:
            output = Path(tmpdir) / "telemetry.jsonl"
            fixed = {"schema": "test", "value": 1}
            with patch.object(ot, "build_snapshot", return_value=fixed):
                self.assertEqual(ot.main(["--output", str(output), "--no-ci"]), 0)
                self.assertEqual(ot.main(["--output", str(output), "--no-ci"]), 0)
            lines = output.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 2)
            self.assertEqual([json.loads(line) for line in lines], [fixed, fixed])
            ledger_output = Path(tmpdir) / "research" / "ledger" / "telemetry.jsonl"
            with self.assertRaises(SystemExit) as raised:
                ot.main(["--root", tmpdir, "--output", str(ledger_output), "--no-ci"])
            self.assertEqual(raised.exception.code, 2)
            self.assertFalse(ledger_output.exists())
            ledger_output.parent.mkdir(parents=True, exist_ok=True)
            link = Path(tmpdir) / "linked-ledger"
            try:
                os.symlink(ledger_output.parent, link, target_is_directory=True)
            except OSError:
                pass  # Symlink creation may require additional Windows privileges.
            else:
                with self.assertRaises(SystemExit) as raised:
                    ot.main([
                        "--root", tmpdir,
                        "--output", str(link / "telemetry.jsonl"),
                        "--no-ci",
                    ])
                self.assertEqual(raised.exception.code, 2)

    def test_environment_snapshots_are_serializable(self) -> None:
        snapshot = {
            "dependencies": ot.dependency_inventory(),
            "memory": ot.memory_snapshot(),
            "power": ot.power_snapshot(),
        }
        self.assertIn(snapshot["memory"]["status"], {"ok", "unavailable"})
        if os.name == "nt":
            self.assertEqual(snapshot["memory"]["status"], "ok")
        self.assertIn(snapshot["power"]["status"], {"ok", "unavailable"})
        json.dumps(snapshot, allow_nan=False)


if __name__ == "__main__":
    unittest.main()
