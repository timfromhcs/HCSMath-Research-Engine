"""Tests for the bounded proof-attempt loop (plan V12 section 8.3, Q-V12-16)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from hcsmath.attempts import read_attempts_tolerant
from hcsmath.runner import LoopResult, StrategyResult, Target, run_loop

T = Target("t1", "theorem t1 : True := by trivial")
T2 = Target("t2", "theorem t2 : 1 = 1 := by rfl")


def always_ok(_t: Target) -> StrategyResult:
    return StrategyResult(True, "decide", duration_ms=5)


def always_fail(_t: Target) -> StrategyResult:
    return StrategyResult(False, "simp", detail="unsolved goals")


class ClosedAndBlocked(unittest.TestCase):
    def test_kernel_accept_closes(self) -> None:
        r = run_loop([T], [("decide", always_ok)], lambda t, s: True)
        self.assertEqual(["t1"], r.closed)
        self.assertEqual([], r.blocked)
        self.assertEqual(1, r.attempts)

    def test_kernel_refusal_is_never_closed(self) -> None:
        r = run_loop([T], [("decide", always_ok)], lambda t, s: False)
        self.assertEqual([], r.closed)
        self.assertEqual(["t1"], r.blocked)
        self.assertIn("t1:decide", r.rejected)

    def test_all_strategies_exhausted_blocks(self) -> None:
        r = run_loop([T], [("a", always_fail), ("b", always_fail)],
                     lambda t, s: True)
        self.assertEqual(["t1"], r.blocked)
        self.assertEqual(2, r.attempts)

    def test_first_success_stops_the_chain(self) -> None:
        calls: list[str] = []

        def s1(_t):
            calls.append("s1")
            return StrategyResult(False, "simp")

        def s2(_t):
            calls.append("s2")
            return StrategyResult(True, "decide")

        r = run_loop([T], [("s1", s1), ("s2", s2)], lambda t, s: True)
        self.assertEqual(["s1", "s2"], calls)
        self.assertEqual(["t1"], r.closed)


class CircuitBreaker(unittest.TestCase):
    def test_max_attempts_caps_the_chain(self) -> None:
        strategies = [(f"s{i}", always_fail) for i in range(6)]
        r = run_loop([T], strategies, lambda t, s: True, max_attempts=2)
        self.assertEqual(2, r.attempts)
        self.assertEqual(["t1"], r.blocked)

    def test_zero_attempts_rejected(self) -> None:
        with self.assertRaises(ValueError):
            run_loop([T], [("a", always_ok)], lambda t, s: True, max_attempts=0)

    def test_empty_strategies_rejected(self) -> None:
        with self.assertRaises(ValueError):
            run_loop([T], [], lambda t, s: True)


class Ledger(unittest.TestCase):
    def test_attempts_are_logged(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            run_loop([T, T2], [("a", always_fail), ("b", always_ok)],
                     lambda t, s: s.tactic == "decide", ledger_path=p)
            rows, corrupt, present = read_attempts_tolerant(p)
            self.assertTrue(present)
            self.assertEqual(0, corrupt)
            # t1: a fails, b closes -> 2 rows; t2: same -> 2 rows
            self.assertEqual(4, len(rows))
            self.assertEqual(2, sum(1 for r in rows if r["outcome"] == "closed"))
            self.assertTrue(all(r["loop"] == "A" for r in rows))

    def test_no_ledger_path_writes_nothing(self) -> None:
        r = run_loop([T], [("a", always_ok)], lambda t, s: True)
        self.assertIsInstance(r, LoopResult)
        self.assertEqual(["t1"], r.closed)

    def test_prize_trace_id_is_recorded(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            run_loop([T], [("a", always_ok)], lambda t, s: True,
                     ledger_path=p, prize_trace_id="erdos-406")
            rows, _c, _p = read_attempts_tolerant(p)
            self.assertEqual("erdos-406", rows[0]["prize_trace_id"])


class StatementHashGuard(unittest.TestCase):
    def test_target_hash_is_a_digest(self) -> None:
        self.assertEqual(64, len(T.hash))
        self.assertTrue(all(c in "0123456789abcdef" for c in T.hash))

    def test_invalid_hash_rejected_by_guard(self) -> None:
        from hcsmath.runner import statement_hash_value_or_raise
        with self.assertRaises(ValueError):
            statement_hash_value_or_raise("not-a-digest")


if __name__ == "__main__":
    unittest.main()
