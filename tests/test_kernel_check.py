"""Tests for the real-Lean kernel check (Q-V12-16b).

The real-Lean test is skipped when no `lean` binary is on PATH; the fail-closed
behaviour (no Lean, forbidden tokens, missing detail) is always tested.
"""

from __future__ import annotations

import shutil
import unittest
from pathlib import Path

from hcsmath.kernel_check import (
    candidate_source,
    check_forbidden,
    make_lean_checker,
)
from hcsmath.runner import StrategyResult, Target, run_loop

HAVE_LEAN = shutil.which("lean") is not None


class CandidateSource(unittest.TestCase):
    def test_statement_and_body(self) -> None:
        t = Target("t", "theorem t : True")
        src = candidate_source(t, StrategyResult(True, "trivial", detail="trivial"))
        self.assertIn("theorem t : True", src)
        self.assertIn(":= by", src)
        self.assertIn("trivial", src)

    def test_missing_detail_rejected(self) -> None:
        t = Target("t", "theorem t : True")
        with self.assertRaises(ValueError):
            candidate_source(t, StrategyResult(True, "trivial", detail=""))


class Forbidden(unittest.TestCase):
    def test_sorry_detected(self) -> None:
        self.assertIn("sorry", check_forbidden("theorem t : 1 = 1 := by sorry"))

    def test_admit_detected(self) -> None:
        self.assertIn("admit", check_forbidden("theorem t : 1 = 1 := by admit"))

    def test_native_decide_detected(self) -> None:
        self.assertTrue(check_forbidden("theorem t : 1 = 1 := by native_decide"))

    def test_clean_proof_passes(self) -> None:
        self.assertEqual([], check_forbidden("theorem t : 1 = 1 := by rfl"))


class FailClosed(unittest.TestCase):
    def test_no_lean_binary_accepts_nothing(self) -> None:
        checker = make_lean_checker(lean_bin="/nonexistent/lean")
        t = Target("t", "theorem t : True")
        self.assertFalse(checker(t, StrategyResult(True, "trivial", detail="trivial")))

    def test_forbidden_tokens_refused_before_lean(self) -> None:
        checker = make_lean_checker(lean_bin="/nonexistent/lean")
        t = Target("t", "theorem t : 1 = 1")
        self.assertFalse(checker(t, StrategyResult(True, "sorry", detail="sorry")))

    def test_loop_blocks_when_kernel_refuses(self) -> None:
        checker = make_lean_checker(lean_bin="/nonexistent/lean")
        t = Target("t", "theorem t : True")
        r = run_loop([t], [("trivial", lambda _t: StrategyResult(True, "trivial", detail="trivial"))],
                     checker)
        self.assertEqual([], r.closed)
        self.assertEqual(["t"], r.blocked)


@unittest.skipUnless(HAVE_LEAN, "lean binary not on PATH")
class RealLean(unittest.TestCase):
    def test_trivial_proof_accepted(self) -> None:
        checker = make_lean_checker(timeout_s=120)
        t = Target("t_rfl", "theorem t_rfl : 1 = 1")
        self.assertTrue(checker(t, StrategyResult(True, "rfl", detail="rfl")))

    def test_wrong_proof_rejected(self) -> None:
        checker = make_lean_checker(timeout_s=120)
        t = Target("t_bad", "theorem t_bad : 1 = 2")
        self.assertFalse(checker(t, StrategyResult(True, "rfl", detail="rfl")))

    def test_loop_end_to_end(self) -> None:
        checker = make_lean_checker(timeout_s=120)
        t = Target("t_e2e", "theorem t_e2e : 2 + 2 = 4")
        r = run_loop([t], [("decide", lambda _t: StrategyResult(True, "decide", detail="decide"))],
                     checker)
        self.assertEqual(["t_e2e"], r.closed)

    @unittest.skipUnless(shutil.which("lake"), "lake not on PATH")
    def test_lake_project_path_uses_pinned_toolchain(self) -> None:
        lean_dir = Path(__file__).resolve().parent.parent / "lean"
        if not (lean_dir / "lakefile.toml").is_file():
            self.skipTest("no lean project in this checkout")
        checker = make_lean_checker(timeout_s=180, lake_project=lean_dir)
        t = Target("t_lake", "theorem t_lake : 3 = 3")
        # `lake env lean` must accept a trivial core theorem without Mathlib.
        self.assertTrue(checker(t, StrategyResult(True, "rfl", detail="rfl")))


if __name__ == "__main__":
    unittest.main()
