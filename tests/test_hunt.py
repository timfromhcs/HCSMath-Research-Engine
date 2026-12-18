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

    def test_warned_counterexample_not_logged_closed(self):
        # Auditor A4-1: bound-coupled CE must not log as "closed".
        hunt = _load_hunt()
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            stmt = ("∀ n : Nat, 1 < n → ∃ p : Nat, "
                    "Nat.Prime p ∧ n < p ∧ p < 2 * n")
            r = hunt.hunt_report(stmt, fmt="lean", bound=20,
                                 attempt_log=log)
            self.assertEqual(r["counterexample"]["status"],
                             "counterexample_found")
            self.assertIsNotNone(
                r["counterexample"]["bound_coupling_warning"])
            rows = [json.loads(x) for x in
                    log.read_text(encoding="utf-8").splitlines() if x.strip()]
            self.assertEqual(rows[1]["outcome"], "goals")
            self.assertTrue(rows[1]["detail"].startswith("counterexample_found:"))

    def test_cli_evaluation_limit_exit3_distinct_from_parse(self):
        # Auditor F-H14: sum-cap abort is exit 3 evaluation_limit,
        # not exit 2 parse_error.
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/hunt.py"),
             "--lean", "--bound", "10",
             "(∑ i ∈ Finset.Icc 0 100001, 1) = 100002"],
            capture_output=True, text=True, cwd=str(ROOT))
        self.assertEqual(proc.returncode, 3)
        self.assertEqual(json.loads(proc.stdout)["error_kind"],
                         "evaluation_limit")

    def test_cli_evaluation_limit_shapes_exit3(self):
        # Auditor F-H15: huge-bound message formatting (e1), uncapped
        # exponent (e2), and abort payload context (s4) all exit 3.
        for stmt in ("(∑ i ∈ Finset.Icc 0 (2 ^ 100000), 1) = 1",
                     "9 ^ 9 ^ 9 = 1"):
            proc = subprocess.run(
                [sys.executable, str(ROOT / "scripts/hunt.py"),
                 "--lean", "--bound", "10", stmt],
                capture_output=True, text=True, cwd=str(ROOT), timeout=60)
            self.assertEqual(proc.returncode, 3, stmt)
            self.assertEqual(json.loads(proc.stdout)["error_kind"],
                             "evaluation_limit", stmt)
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/hunt.py"),
             "--lean", "--bound", "10",
             "∃ n : Nat, (∑ i ∈ Finset.Icc 0 (n + 100000), 1) = 5"],
            capture_output=True, text=True, cwd=str(ROOT), timeout=120)
        self.assertEqual(proc.returncode, 3)
        payload = json.loads(proc.stdout)
        self.assertIn("F-H8", payload["bound_coupling_warning"])
        self.assertIn("checked", payload)

    def test_cli_recursion_limit_exit3(self):
        # Auditor F-H16/F-H37 (hunt20 f5, hunt30 q2): deep syntactic
        # chains are a clean tagged error, not a traceback (exit 1).
        # Parse-side overflow now converts to ValueError (exit 2
        # parse_error, "nesting too deep"); evaluate-side recursion
        # keeps exit 3 recursion_limit in hunt.py's handler.
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/hunt.py"),
             "--lean", "--bound", "10", "¬" * 1500 + " (1 = 1)"],
            capture_output=True, text=True, cwd=str(ROOT), timeout=120)
        self.assertEqual(proc.returncode, 2)
        payload = json.loads(proc.stdout)
        self.assertEqual(payload["error_kind"], "parse_error")
        self.assertIn("nesting too deep", payload["error"])

    def test_cli_parse_error_exit2(self):
        proc = subprocess.run(
            [sys.executable, str(ROOT / "scripts/hunt.py"),
             "something vague"], capture_output=True, text=True,
            cwd=str(ROOT))
        self.assertEqual(proc.returncode, 2)
        self.assertIn("error", json.loads(proc.stdout))


if __name__ == "__main__":
    unittest.main()
