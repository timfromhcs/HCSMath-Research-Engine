import json
import tempfile
import unittest
from pathlib import Path

from hcsmath.agents import STAGES, LoopRunner, Role, Task, TaskQueue, TaskStatus
from hcsmath.attempts import AttemptRecord, append_attempts
from hcsmath.so_rsi import MAX_RECORDS


class TestAgents(unittest.TestCase):
    def test_roles(self):
        self.assertEqual(len(list(Role)), 10)
        self.assertEqual(Role.HCSMATH_DEV.value, "HCSMathDev")

    def test_queue_priority(self):
        q = TaskQueue()
        q.add(Task("a", "low", Role.NUMERICS, priority=1))
        q.add(Task("b", "high", Role.VERIFICATION, priority=5))
        self.assertEqual(q.next_pending().id, "b")
        with self.assertRaises(ValueError):
            q.add(Task("a", "dup", Role.NUMERICS))

    def test_loop_noop_all_stages(self):
        report = LoopRunner().loop_once()
        self.assertEqual([r.stage for r in report.records], list(STAGES))
        self.assertTrue(all(r.status == "noop" for r in report.records))
        self.assertEqual(report.so_rsi, [])

    def test_loop_failure_captured_and_continues(self):
        def boom(ctx): raise RuntimeError("nope")
        report = LoopRunner({"PROVE": boom,
                             "VERIFY": lambda ctx: {"checked": True}}).loop_once()
        self.assertEqual(len(report.failures), 1)
        self.assertEqual(report.records[-1].stage, "TEST")  # continued past failure

    def test_loop_bounded(self):
        with self.assertRaises(ValueError):
            LoopRunner().loop_once(iterations=10_000)

    def test_checkpoint_recovery(self):
        runner = LoopRunner()
        t = runner.queue.add(Task("t1", "x", Role.CONJECTURE))
        t.status = TaskStatus.RUNNING
        runner.context = {"k": 1}
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ckpt.json"
            runner.checkpoint(p)
            recovered = LoopRunner.recover(p)
        self.assertEqual(recovered.context, {"k": 1})
        self.assertEqual(recovered.queue.all()[0].status, TaskStatus.PENDING)

    def test_loop_circuit_breaks_after_three_failures(self):
        calls = {"prove": 0, "verify": 0}
        def always_fail(ctx):
            calls["prove"] += 1
            raise RuntimeError("broken")
        def ok_verify(ctx):
            calls["verify"] += 1
            return {"ok": True}
        runner = LoopRunner({"PROVE": always_fail, "VERIFY": ok_verify})
        report = runner.loop_once(iterations=5)
        self.assertEqual(calls["prove"], 3)
        self.assertEqual(calls["verify"], 5)
        self.assertIn("PROVE", runner.blocked_stages)
        prove_statuses = [r.status for r in report.records if r.stage == "PROVE"]
        self.assertEqual(prove_statuses, ["failed", "failed", "failed", "blocked", "blocked"])

    def test_loop_so_rsi_snapshot_when_attempt_log_provided(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "attempts.jsonl"
            append_attempts(p, [
                AttemptRecord(statement_hash="0" * 64, tactic="simp", outcome="error",
                              depth=0, source="ladder", detail="boom 42")
                for _ in range(3)
            ])
            report = LoopRunner(attempt_log=p).loop_once(iterations=2)
        self.assertEqual(len(report.so_rsi), 2)
        self.assertEqual(report.so_rsi[0]["totals"]["recurrence"], 1)
        self.assertFalse(report.so_rsi[0]["formally_verified"])
        self.assertTrue(report.so_rsi[0]["log_present"])
        self.assertEqual(report.so_rsi[1]["iteration"], 2)

    def test_loop_missing_attempt_log_is_tolerated(self):
        with tempfile.TemporaryDirectory() as d:
            report = LoopRunner(attempt_log=Path(d) / "missing.jsonl").loop_once()
        self.assertEqual(len(report.so_rsi), 1)
        self.assertFalse(report.so_rsi[0]["log_present"])
        self.assertEqual(report.so_rsi[0]["records_scanned"], 0)
        self.assertEqual(report.failures, [])

    def test_loop_so_rsi_snapshot_caps_records_at_max(self):
        # RSI gap: the snapshot used to feed the uncapped ledger to
        # detect_anomalies; it must bound detector input at MAX_RECORDS
        # (the sanitize_records cap) and report how many records were dropped.
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "attempts.jsonl"
            line = json.dumps({
                "statement_hash": "0" * 64, "tactic": "simp", "outcome": "error",
                "source": "ladder", "detail": "boom", "depth": 0,
            })
            p.write_text((line + "\n") * (MAX_RECORDS + 1), encoding="utf-8")
            report = LoopRunner(attempt_log=p).loop_once()
        snap = report.so_rsi[0]
        self.assertEqual(snap["records_scanned"], MAX_RECORDS)
        self.assertEqual(snap["records_dropped"], 1)
        self.assertTrue(snap["log_present"])
        self.assertFalse(snap["formally_verified"])

    def test_checkpoint_recovery_preserves_attempt_log(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ckpt.json"
            runner = LoopRunner(attempt_log="attempts.jsonl")
            runner.checkpoint(p)
            recovered = LoopRunner.recover(p)
        self.assertEqual(recovered.attempt_log, Path("attempts.jsonl"))
    def test_checkpoint_recovery_preserves_circuit_breaker(self):
        def boom(ctx):
            raise RuntimeError("broken")
        runner = LoopRunner({"PROVE": boom}, max_stage_failures=2)
        runner.loop_once(iterations=2)
        self.assertIn("PROVE", runner.blocked_stages)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ckpt.json"
            runner.checkpoint(p)
            recovered = LoopRunner.recover(p, handlers={"PROVE": boom})
        self.assertIn("PROVE", recovered.blocked_stages)
        self.assertEqual(recovered.max_stage_failures, 2)
        self.assertEqual(recovered.stage_failures.get("PROVE"), 2)
        calls = {"n": 0}

        def counted(ctx):
            calls["n"] += 1
            raise RuntimeError("broken")

        recovered.handlers["PROVE"] = counted
        report = recovered.loop_once()
        self.assertEqual(calls["n"], 0)
        prove = [r.status for r in report.records if r.stage == "PROVE"]
        self.assertEqual(prove, ["blocked"])

    def test_checkpoint_recover_then_loop_so_rsi_snapshot(self):
        with tempfile.TemporaryDirectory() as d:
            log = Path(d) / "attempts.jsonl"
            append_attempts(log, [
                AttemptRecord(statement_hash="0" * 64, tactic="simp", outcome="error",
                              depth=0, source="ladder", detail="boom 42")
                for _ in range(3)
            ])
            ckpt = Path(d) / "ckpt.json"
            LoopRunner(attempt_log=log).checkpoint(ckpt)
            recovered = LoopRunner.recover(ckpt)
            report = recovered.loop_once()
        self.assertEqual(len(report.so_rsi), 1)
        self.assertTrue(report.so_rsi[0]["log_present"])
        self.assertEqual(report.so_rsi[0]["totals"]["recurrence"], 1)

    def test_recover_corrupt_checkpoint_raises_value_error(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "ckpt.json"
            p.write_text("{not json", encoding="utf-8")
            with self.assertRaises(ValueError):
                LoopRunner.recover(p)
            with self.assertRaises(ValueError):
                LoopRunner.recover(Path(d) / "missing.json")


if __name__ == "__main__":
    unittest.main()
