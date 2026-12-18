"""Offline fixture suite for the three read-only ingestion adapters.

Fixtures are checked-in JSON inputs; no network or external writes. Every
ingested target must stay a conjecture with provenance and never be marked
kernel-checked.
"""
import hashlib
import json
import unittest
from pathlib import Path

from hcsmath.ast_nodes import proposition_hash
from hcsmath.db import Status, TheoremDB
from hcsmath.ingest import ingest_lean_conjecture, ingest_sorrydb_task, store_in_db
from hcsmath.translator import parse_lean

FIXTURES = Path(__file__).parent / "fixtures"


def _load(name: str) -> dict:
    return json.loads((FIXTURES / name).read_text(encoding="utf-8"))


class IngestionFixtureTests(unittest.TestCase):
    def test_formal_conjectures_fixture_is_proven_conjecture(self) -> None:
        fx = _load("formal_conjectures.json")
        target = ingest_lean_conjecture(
            title=fx["title"],
            lean_source=fx["lean_source"],
            source_url=fx["source_url"],
            date_checked=fx["date_checked"],
            origin=fx["origin"],
            proposition_text=fx["proposition_text"],
        )
        self.assertEqual(target.status, Status.CONJECTURE.value)
        self.assertTrue(target.has_sorry)
        self.assertEqual(len(target.statement_hash), 64)
        expected = proposition_hash(parse_lean(fx["proposition_text"]))
        self.assertEqual(target.proposition_hash, expected)
        with TheoremDB() as db:
            rec = store_in_db(db, target)
            self.assertIsNotNone(rec)
            self.assertEqual(rec.status, Status.CONJECTURE)
            self.assertFalse(rec.lean_kernel_checked)

    def test_sorrydb_fixture_normalizes_task(self) -> None:
        fx = _load("sorrydb.json")
        target = ingest_sorrydb_task(fx)
        self.assertEqual(target.origin, "sorrydb")
        self.assertEqual(target.title, "example/lean-proj:Fixture.lean#L7")
        self.assertTrue(target.has_sorry)
        self.assertEqual(len(target.statement_hash), 64)
        with TheoremDB() as db:
            rec = store_in_db(db, target)
            self.assertIsNotNone(rec)
            self.assertFalse(rec.lean_kernel_checked)

    def test_compfiles_clean_source_is_not_kernel_checked(self) -> None:
        fx = _load("compfiles.json")
        target = ingest_lean_conjecture(
            title=fx["title"],
            lean_source=fx["lean_source"],
            source_url=fx["source_url"],
            date_checked=fx["date_checked"],
            origin=fx["origin"],
            proposition_text=fx["proposition_text"],
        )
        self.assertEqual(target.status, Status.CONJECTURE.value)
        self.assertFalse(target.has_sorry)
        with TheoremDB() as db:
            rec = store_in_db(db, target)
            self.assertIsNotNone(rec)
            self.assertFalse(rec.lean_kernel_checked)

    def test_hashes_are_deterministic(self) -> None:
        fx = _load("formal_conjectures.json")
        a = ingest_lean_conjecture(
            title=fx["title"], lean_source=fx["lean_source"],
            source_url=fx["source_url"], date_checked=fx["date_checked"],
            origin=fx["origin"], proposition_text=fx["proposition_text"],
        )
        b = ingest_lean_conjecture(
            title=fx["title"], lean_source=fx["lean_source"],
            source_url=fx["source_url"], date_checked=fx["date_checked"],
            origin=fx["origin"], proposition_text=fx["proposition_text"],
        )
        self.assertEqual(a.statement_hash, b.statement_hash)
        self.assertEqual(a.proposition_hash, b.proposition_hash)
        expected = hashlib.sha256(
            fx["lean_source"].replace("\r\n", "\n").strip().encode("utf-8")
        ).hexdigest()
        self.assertEqual(a.statement_hash, expected)

    def test_unsupported_origin_rejected(self) -> None:
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="t", lean_source="theorem t : True := trivial",
                source_url="https://example.org", date_checked="2026-12-16",
                origin="unknown_origin",
            )


if __name__ == "__main__":
    unittest.main()
