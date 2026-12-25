"""Tests for the statement harvester + triage (plan V12 Q-V12-14/15)."""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from hcsmath.harvest import (
    TRIAGE_BUCKETS,
    HarvestedStatement,
    classify,
    harvest_records,
    triage,
)

FIXTURES = Path(__file__).resolve().parent.parent / "tests" / "fixtures"


def stmt(prop: str, lean: str = "") -> HarvestedStatement:
    return HarvestedStatement(
        id="x", origin="t", source_url="", date_checked="2026-12-18",
        proposition=prop, lean_source=lean or "theorem t : True := by trivial",
        snapshot_hash="0" * 64)


class Harvest(unittest.TestCase):
    def test_repo_fixtures_load(self) -> None:
        paths = [FIXTURES / "formal_conjectures.json",
                 FIXTURES / "sorrydb.json",
                 FIXTURES / "compfiles.json"]
        statements, problems = harvest_records(paths)
        self.assertEqual([], problems)
        self.assertEqual(3, len(statements))
        for s in statements:
            self.assertEqual(64, len(s.snapshot_hash))
            self.assertTrue(s.source_url.startswith("https://"))
            self.assertEqual("2026-12-16", s.date_checked)

    def test_ids_are_stable_and_unique(self) -> None:
        paths = [FIXTURES / "compfiles.json"]
        first, _ = harvest_records(paths)
        second, _ = harvest_records(paths)
        self.assertEqual(first[0].id, second[0].id)

    def test_unreadable_fixture_is_a_problem(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "bad.json"
            p.write_text("{not json", encoding="utf-8")
            statements, problems = harvest_records([p])
            self.assertEqual([], statements)
            self.assertTrue(any("unreadable" in pr for pr in problems), problems)

    def test_record_without_statement_is_a_problem(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "empty.json"
            p.write_text(json.dumps({"origin": "x"}), encoding="utf-8")
            statements, problems = harvest_records([p])
            self.assertEqual([], statements)
            self.assertTrue(any("no statement" in pr for pr in problems), problems)

    def test_list_fixture_supported(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "many.json"
            p.write_text(json.dumps([
                {"origin": "a", "proposition_text": "1 = 1"},
                {"origin": "b", "proposition_text": "2 = 2"},
            ]), encoding="utf-8")
            statements, problems = harvest_records([p])
            self.assertEqual([], problems)
            self.assertEqual(2, len(statements))

    def test_declaration_name_extracted(self) -> None:
        s = stmt("1 = 1", "theorem foo_bar : 1 = 1 := by rfl")
        self.assertEqual("foo_bar", s.declaration)


class Triage(unittest.TestCase):
    def test_mathlib_marked(self) -> None:
        self.assertEqual("needs_mathlib",
                         classify(stmt("1 = 1", "theorem t : Mathlib.something")))

    def test_bounded_forall(self) -> None:
        self.assertEqual("bounded_quantifier",
                         classify(stmt("forall n : Nat, n <= 20 -> n = n")))

    def test_unbounded_forall_is_search(self) -> None:
        self.assertEqual("refutable_by_search",
                         classify(stmt("forall n : Nat, n = n")))

    def test_free_variable_relation_is_search(self) -> None:
        self.assertEqual("refutable_by_search", classify(stmt("n = m")))

    def test_closed_relation_is_finite(self) -> None:
        self.assertEqual("finite_decidable", classify(stmt("2 + 2 = 4")))

    def test_unparseable_is_out_of_scope(self) -> None:
        self.assertEqual("out_of_scope", classify(stmt("this is not a statement")))

    def test_empty_proposition_is_out_of_scope(self) -> None:
        self.assertEqual("out_of_scope",
                         classify(stmt("", "theorem t : True := by trivial")))

    def test_triage_covers_all_buckets(self) -> None:
        statements = [
            stmt("2 + 2 = 4"),
            stmt("forall n : Nat, n <= 5 -> n = n"),
            stmt("n = m"),
            stmt("1 = 1", "theorem t : Mathlib.Nat.foo"),
            stmt("nonsense here"),
        ]
        buckets = triage(statements)
        self.assertEqual(set(TRIAGE_BUCKETS), set(buckets))
        for name, ids in buckets.items():
            self.assertEqual(1, len(ids), (name, ids))


if __name__ == "__main__":
    unittest.main()
