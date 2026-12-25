import tempfile
import unittest
from pathlib import Path

from hcsmath.agents import STAGES, LoopRunner, Role, Task, TaskQueue, TaskStatus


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

if __name__ == "__main__":
    unittest.main()
