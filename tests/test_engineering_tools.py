import json
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
import release_preflight  # noqa: E402
from benchmark_engine import measure  # noqa: E402


class TestEngineeringTools(unittest.TestCase):
    def test_public_lazy_exports(self):
        from hcsmath import Eq, NatLit, TheoremDB, parse_natural_language
        from hcsmath.ast_nodes import Eq as DirectEq
        self.assertIs(Eq, DirectEq)
        self.assertEqual(NatLit(1).value, 1)
        self.assertTrue(callable(parse_natural_language))
        with TheoremDB() as db:
            self.assertEqual(db.list(), [])

    def test_measure_reports_samples(self):
        result = measure(lambda: None, 5)
        self.assertEqual(result["runs"], 5)
        self.assertGreaterEqual(result["median_ms"], 0)
        self.assertGreaterEqual(result["p95_ms"], result["median_ms"])

    def test_release_plan_does_not_modify_version(self):
        before = (ROOT / "VERSION").read_bytes()
        proc = subprocess.run([sys.executable, "scripts/release_preflight.py", "--next", "patch"],
                              cwd=ROOT, capture_output=True, text=True, timeout=30)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        plan = json.loads(proc.stdout)
        self.assertEqual(plan["current"], before.decode().strip())
        self.assertNotEqual(plan["current"], plan["proposed"])
        self.assertEqual((ROOT / "VERSION").read_bytes(), before)

    def test_release_check_forwards_repository(self):
        with patch.object(release_preflight.subprocess, "run") as run:
            run.return_value.returncode = 0
            self.assertEqual(release_preflight.main(["--check", "--repo", "owner/repo"]), 0)
            self.assertIn("--require-contract", run.call_args.args[0])
            self.assertEqual(run.call_args.args[0][-2:], ["--repo", "owner/repo"])

    def test_release_check_discovers_repository(self):
        with patch.object(release_preflight.subprocess, "check_output", return_value="owner/repo\n"), \
             patch.object(release_preflight.subprocess, "run") as run:
            run.return_value.returncode = 0
            self.assertEqual(release_preflight.main(["--check"]), 0)
            self.assertEqual(run.call_args.args[0][-2:], ["--repo", "owner/repo"])

    def test_local_launcher_checks_database(self):
        proc = subprocess.run([sys.executable, "packaging/hcsmath_app.py",
                               "--check", "--port", "0"], cwd=ROOT,
                              capture_output=True, text=True, timeout=20)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        self.assertIn("database check OK", proc.stdout)
