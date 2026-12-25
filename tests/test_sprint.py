"""Tests for the statement sprint (harvest -> loop -> ledger -> report)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from hcsmath.attempts import read_attempts_tolerant
from hcsmath.runner import StrategyResult
from hcsmath.sprint import (
    SprintReport,
    ledger_summary,
    run_sprint,
    statements_to_targets,
)


def checker_accept_rfl(t, res):
    # stub: only target "b" (1 = 1) is accepted, and only via rfl
    return res.tactic == "rfl" and t.name == "b"


class Targets(unittest.TestCase):
    def test_statement_pairs_become_targets(self) -> None:
        targets = statements_to_targets([("t1", "1 = 1"), ("t2", "2 = 2.")])
        self.assertEqual(2, len(targets))
        self.assertEqual("theorem t1 : 1 = 1", targets[0].command)
        self.assertEqual("theorem t2 : 2 = 2", targets[1].command)

    def test_bad_names_and_empty_statements_skipped(self) -> None:
        targets = statements_to_targets([("", "1 = 1"), ("x", ""),
                                         ("  ", "2 = 2")])
        self.assertEqual([], targets)

    def test_duplicate_names_are_disambiguated(self) -> None:
        targets = statements_to_targets([("t", "1 = 1"), ("t", "2 = 2")])
        self.assertEqual(2, len({t.name for t in targets}))


class SprintRun(unittest.TestCase):
    def test_closed_and_blocked_are_reported(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            rep = run_sprint([("a", "True"), ("b", "1 = 1")], checker_accept_rfl, p)
            self.assertEqual(["b"], rep.closed)
            self.assertEqual(["a"], rep.blocked)
            self.assertGreater(rep.attempts, 0)
            self.assertEqual(str(p), rep.ledger)

    def test_ledger_rows_written(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            run_sprint([("a", "True"), ("b", "1 = 1")], checker_accept_rfl, p)
            rows, corrupt, present = read_attempts_tolerant(p)
            self.assertTrue(present)
            self.assertEqual(0, corrupt)
            self.assertTrue(all(r["source"] == "pipeline" for r in rows))
            self.assertEqual(1, sum(1 for r in rows if r["outcome"] == "closed"))

    def test_empty_statements_make_empty_report(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            rep = run_sprint([], checker_accept_rfl, p)
            self.assertEqual(SprintReport(ledger=str(p)), rep)
            self.assertFalse(p.exists())

    def test_report_serialises(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            rep = run_sprint([("b", "1 = 1")], checker_accept_rfl, p)
            data = rep.to_dict()
            self.assertEqual(["b"], data["closed"])
            json.dumps(data)  # serialisable

    def test_max_attempts_propagates(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            rep = run_sprint([("a", "True")], checker_accept_rfl, p,
                             max_attempts=1)
            self.assertEqual(["a"], rep.blocked)
            self.assertEqual(1, rep.attempts)

    def test_summary_is_measurement(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            run_sprint([("b", "1 = 1")], checker_accept_rfl, p)
            s = ledger_summary(p)
            # decide is tried first and refused, then rfl closes -> 2 rows
            self.assertEqual(2, s["total"])
            self.assertEqual({"A": 2}, s["by_loop"])

    def test_custom_strategies(self) -> None:
        def only(_t):
            return StrategyResult(True, "custom", detail="custom")

        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "ledger.jsonl"
            rep = run_sprint([("a", "True")], lambda t, r: r.tactic == "custom",
                             p, strategies=[("custom", only)])
            self.assertEqual(["a"], rep.closed)


if __name__ == "__main__":
    unittest.main()
