import tempfile
import unittest
from pathlib import Path

from hcsmath.agents import LoopRunner
from hcsmath.attempts import read_attempts
from hcsmath.db import Status, TheoremDB
from hcsmath.pipeline import build_research_handlers, run_autonomous_batch
from hcsmath.translator import parse_lean


class TestPipeline(unittest.TestCase):
    def test_pipeline_refutes_false_conjecture_and_logs_attempt(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                rec = db.add(
                    "false_succ_eq",
                    parse_lean("∀ n : Nat, n + 1 = n"),
                    status=Status.CONJECTURE,
                )
                handlers = build_research_handlers(db, bound=10, attempt_log=log_path)
                runner = LoopRunner(handlers=handlers)
                report = runner.loop_once(iterations=1)
                self.assertEqual(report.failures, [])
                updated = db.get(rec.id)
                self.assertEqual(updated.status, Status.REFUTED)
                rows = read_attempts(log_path)
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["outcome"], "closed")

    def test_pipeline_fidelity_mismatch_never_refutes_nor_closes(self):
        # Auditor A14-4: fidelity_ok=False gates refuted + "closed".
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                rec = db.add(
                    "false_succ_eq",
                    parse_lean("∀ n : Nat, n + 1 = n"),
                    status=Status.CONJECTURE,
                )
                handlers = build_research_handlers(db, bound=10, attempt_log=log_path)
                ctx = {
                    "selected": {"id": rec.id, "lean": "∀ n : Nat, n + 1 = n",
                                 "fidelity_ok": False},
                    "_selected_node": parse_lean("∀ n : Nat, n + 1 = n"),
                }
                ce_ctx = handlers["COUNTEREXAMPLE"](ctx)
                ctx.update(ce_ctx)
                self.assertEqual(db.get(rec.id).status, Status.CONJECTURE)
                handlers["VERIFY"](ctx)
                rows = read_attempts(log_path)
                self.assertEqual(rows[0]["outcome"], "goals")
                self.assertIn("fidelity_mismatch", rows[0]["detail"])

    def test_pipeline_malformed_ctx_degrades_without_keyerror(self):
        # Auditor A17-5: missing keys / fidelity_ok absent -> goals.
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                handlers = build_research_handlers(db, bound=5, attempt_log=log_path)
                out = handlers["VERIFY"]({
                    "selected": {"lean": "∀ n : Nat, n = n"},
                    "counterexample": {"status": "counterexample_found"},
                })
                self.assertEqual(out["attempts_logged"], 1)
                rows = read_attempts(log_path)
                self.assertEqual(rows[0]["outcome"], "goals")
                self.assertIn("fidelity_mismatch", rows[0]["detail"])

    def test_pipeline_keeps_true_bounded_conjecture_as_conjecture(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                rec = db.add(
                    "add_comm",
                    parse_lean("∀ a b : Nat, a + b = b + a"),
                    status=Status.CONJECTURE,
                )
                handlers = build_research_handlers(db, bound=5, attempt_log=log_path)
                runner = LoopRunner(handlers=handlers)
                report = runner.loop_once(iterations=1)
                self.assertEqual(report.failures, [])
                updated = db.get(rec.id)
                self.assertEqual(updated.status, Status.CONJECTURE)
                self.assertFalse(updated.lean_kernel_checked)
                rows = read_attempts(log_path)
                self.assertEqual(len(rows), 1)
                self.assertEqual(rows[0]["outcome"], "goals")

    def test_pipeline_non_dict_ctx_degrades(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                handlers = build_research_handlers(db, bound=5, attempt_log=log_path)
                self.assertEqual(
                    handlers["COUNTEREXAMPLE"]({
                        "selected": "x", "_selected_node": None}),
                    {"counterexample": None})
                self.assertEqual(
                    handlers["VERIFY"]({"selected": [],
                                       "counterexample": {}}),
                    {"attempts_logged": 0})

    def test_pipeline_non_str_selected_lean_degrades(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                handlers = build_research_handlers(db, bound=5, attempt_log=log_path)
                ctx = {
                    "selected": {"id": 1, "lean": 123,
                                 "fidelity_ok": True},
                    "counterexample": {"status": "counterexample_found",
                                       "warned": False,
                                       "fidelity_ok": True},
                }
                out = handlers["VERIFY"](ctx)
                self.assertEqual(out["attempts_logged"], 0)
                self.assertEqual(out["skipped"], "malformed_selected")

    def test_pipeline_non_str_ce_fields_degrade(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                handlers = build_research_handlers(db, bound=5, attempt_log=log_path)
                ctx = {
                    "selected": {"id": 1, "lean": "∀ n : Nat, n = n",
                                 "fidelity_ok": True},
                    "counterexample": {"status": 123, "warned": False,
                                       "fidelity_ok": True,
                                       "warning": {"a": 1}},
                }
                out = handlers["VERIFY"](ctx)
                self.assertEqual(out["attempts_logged"], 1)
                rows = read_attempts(log_path)
                self.assertEqual(rows[0]["outcome"], "goals")
                self.assertIsInstance(rows[0]["detail"], str)

    def test_pipeline_bool_id_does_not_refute(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "attempts.jsonl"
            with TheoremDB() as db:
                rec = db.add(
                    "false_succ_eq",
                    parse_lean("∀ n : Nat, n + 1 = n"),
                    status=Status.CONJECTURE,
                )
                handlers = build_research_handlers(db, bound=10, attempt_log=log_path)
                ctx = {
                    "selected": {"id": True,
                                 "lean": "∀ n : Nat, n + 1 = n",
                                 "fidelity_ok": True},
                    "_selected_node": parse_lean("∀ n : Nat, n + 1 = n"),
                }
                ctx.update(handlers["COUNTEREXAMPLE"](ctx))
                self.assertEqual(db.get(rec.id).status, Status.CONJECTURE)

    def test_loop_once_cli_research_mode(self):
        import importlib.util
        spec = importlib.util.spec_from_file_location(
            "loop_once_cli",
            Path(__file__).resolve().parent.parent / "scripts" / "loop_once.py",
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "cli_attempts.jsonl"
            rc = mod.run_cli(["--research", "--bound", "5", "--attempt-log", str(log_path)])
            self.assertEqual(rc, 0)
            rows = read_attempts(log_path)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["source"], "pipeline")

    def test_loop_once_cli_blocked_stages_exit_nonzero(self):
        # RSI gap: a run whose stages are only "blocked" (circuit-broken via a
        # resumed checkpoint, so no "failed" record this run) used to exit 0.
        import importlib.util
        import json
        spec = importlib.util.spec_from_file_location(
            "loop_once_cli_blocked",
            Path(__file__).resolve().parent.parent / "scripts" / "loop_once.py",
        )
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        with tempfile.TemporaryDirectory() as td:
            ckpt = Path(td) / "ckpt.json"
            ckpt.write_text(json.dumps({
                "queue": {"tasks": []},
                "context": {},
                "attempt_log": None,
                "stage_failures": {"PROVE": 3},
                "blocked_stages": ["PROVE"],
                "max_stage_failures": 3,
            }), encoding="utf-8")
            rc = mod.run_cli([str(ckpt), "--resume", "--attempt-log", ""])
        self.assertNotEqual(rc, 0)

    def test_run_autonomous_batch_processes_multiple_conjectures(self):
        with tempfile.TemporaryDirectory() as td:
            log_path = Path(td) / "batch_attempts.jsonl"
            with TheoremDB() as db:
                db.add("true_comm", parse_lean("∀ a b : Nat, a + b = b + a"), status=Status.CONJECTURE)
                db.add("false_succ", parse_lean("∀ n : Nat, n + 1 = n"), status=Status.CONJECTURE)
                summary = run_autonomous_batch(db, bound=5, attempt_log=log_path, max_items=5)
                self.assertEqual(summary["processed"], 2)
                self.assertEqual(summary["refuted"], 1)
                self.assertEqual(summary["remaining_conjectures"], 1)
                self.assertEqual(summary["failures"], 0)
                self.assertEqual(len(read_attempts(log_path)), 2)


if __name__ == "__main__":
    unittest.main()
