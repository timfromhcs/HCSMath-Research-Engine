import importlib.util
import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_hunt():
    spec = importlib.util.spec_from_file_location(
        "hunt", ROOT / "scripts/hunt.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestHunt(unittest.TestCase):
    def test_report_finds_counterexample(self):
        hunt = _load_hunt()
        r = hunt.hunt_report("for all natural n, n + 1 = n", bound=10)
        self.assertTrue(r["fidelity_ok"])
        self.assertEqual(r["counterexample"]["status"],
                         "counterexample_found")
        self.assertFalse(r["formally_verified"])

    def test_report_true_statement_none_within_bound(self):
        hunt = _load_hunt()
        r = hunt.hunt_report("for all natural n, n + 0 = n", bound=10)
        self.assertEqual(r["counterexample"]["status"],
                         "none_within_bound")

    def test_attempt_log_written(self):
        hunt = _load_hunt()
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            r = hunt.hunt_report("for all natural n, n + 1 = n", bound=5,
                                 attempt_log=log)
            self.assertEqual(r["attempts_logged"], 2)
            rows = [json.loads(x) for x in
                    log.read_text(encoding="utf-8").splitlines() if x.strip()]
            self.assertEqual([x["tactic"] for x in rows],
                             ["fidelity", "bounded_search"])

    def test_cli_parse_error_exit2(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/hunt.py"),
             "something vague"], capture_output=True, text=True,
            cwd=str(ROOT))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error", json.loads(proc.stdout))


if __name__ == "__main__":
    unittest.main()
