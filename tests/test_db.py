import json
import sqlite3
import tempfile
import unittest
from pathlib import Path
from hcsmath.ast_nodes import proposition_hash, to_dict
from hcsmath.db import DatabaseClosedError, Status, TheoremDB
from hcsmath.translator import parse_natural_language

class TestDB(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.ast = parse_natural_language("for all natural n, n + 0 = n")
    def tearDown(self): self.db.close()

    def test_busy_timeout_pragma_and_idempotent_close(self):
        # V16-A06: explicit cross-process contention policy, close twice.
        row = self.db.conn.execute("PRAGMA busy_timeout").fetchone()
        self.assertEqual(row[0], 5000)
        self.db.close()
        self.db.close()  # second close is a no-op, not an error

    def test_public_methods_fail_closed_after_close(self):
        self.db.close()
        for operation in (
            lambda: self.db.list(),
            lambda: self.db.search("add"),
            lambda: self.db.get(1),
            lambda: self.db.add("late", self.ast),
            lambda: self.db.update_status(1, Status.CONJECTURE),
            lambda: self.db.delete(1),
            lambda: self.db.export_jsonl("unused.jsonl"),
            lambda: self.db.import_jsonl("unused.jsonl"),
        ):
            with self.subTest(operation=operation):
                with self.assertRaises(DatabaseClosedError) as caught:
                    operation()
                self.assertIsInstance(caught.exception, sqlite3.ProgrammingError)
        with self.assertRaises(DatabaseClosedError):
            with self.db:
                pass
        self.db.close()  # close remains idempotent

    def test_crud(self):
        rec = self.db.add("add_zero", self.ast)
        self.assertEqual(rec.status, Status.CONJECTURE)
        self.assertEqual(self.db.get(rec.id).title, "add_zero")
        self.assertEqual(len(self.db.list()), 1)
        self.assertEqual(len(self.db.search("add")), 1)
        self.db.delete(rec.id)
        self.assertEqual(self.db.list(), [])
        with self.assertRaises(KeyError):
            self.db.get(rec.id)

    def test_verified_guard(self):
        rec = self.db.add("t", self.ast)
        with self.assertRaises(ValueError):  # no kernel check
            self.db.update_status(rec.id, Status.FORMALLY_VERIFIED)
        with self.assertRaises(ValueError):  # wrong hash
            self.db.update_status(rec.id, Status.FORMALLY_VERIFIED,
                                  lean_kernel_checked=True,
                                  proposition_hash_value="0" * 64)
        ok = self.db.update_status(rec.id, Status.FORMALLY_VERIFIED,
                                   lean_kernel_checked=True,
                                   proposition_hash_value=proposition_hash(self.ast))
        self.assertEqual(ok.status, Status.FORMALLY_VERIFIED)

    def test_jsonl_roundtrip(self):
        self.db.add("t", self.ast, Status.PENDING_VERIFICATION)
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / "x.jsonl"
            self.assertEqual(self.db.export_jsonl(p), 1)
            with TheoremDB() as other:
                self.assertEqual(other.import_jsonl(p), 1)
                self.assertEqual(other.list()[0].proposition_hash,
                                 proposition_hash(self.ast))

    def _record(self, **overrides):
        record = {
            "title": "t",
            "statement": to_dict(self.ast),
            "proposition_hash": proposition_hash(self.ast),
            "status": Status.CONJECTURE.value,
            "lean_kernel_checked": False,
        }
        record.update(overrides)
        return record

    def test_import_jsonl_rolls_back_all_rows_on_late_guard_error(self):
        # Savepoint rollback must also work in autocommit mode.
        self.db.conn.isolation_level = None
        good = self._record()
        bad = self._record(
            title="bad",
            status=Status.FORMALLY_VERIFIED.value,
            lean_kernel_checked=True,
            proposition_hash="0" * 64,
        )
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "atomic.jsonl"
            path.write_text(
                "\n".join(json.dumps(record) for record in (good, bad)) + "\n",
                encoding="utf-8",
            )
            with self.assertRaises(ValueError):
                self.db.import_jsonl(path)
            self.assertEqual(self.db.list(), [])

    def test_import_jsonl_does_not_partially_import_before_parse_error(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / "malformed.jsonl"
            path.write_text(json.dumps(self._record()) + "\n{not-json\n",
                            encoding="utf-8")
            with self.assertRaises(json.JSONDecodeError):
                self.db.import_jsonl(path)
            self.assertEqual(self.db.list(), [])


    def test_import_jsonl_uses_savepoint_inside_outer_transaction(self):
        imported = self._record(title="imported")
        bad = self._record(
            title="bad", status=Status.FORMALLY_VERIFIED.value,
            lean_kernel_checked=True, proposition_hash="0" * 64,
        )
        with tempfile.TemporaryDirectory() as d:
            good_path = Path(d) / "good.jsonl"
            bad_path = Path(d) / "bad.jsonl"
            good_path.write_text(json.dumps(imported) + "\n", encoding="utf-8")
            bad_path.write_text(
                json.dumps(imported) + "\n" + json.dumps(bad) + "\n",
                encoding="utf-8",
            )

            for isolation_level in ("", None):
                mode = "legacy" if isolation_level == "" else "autocommit"
                with self.subTest(mode=mode):
                    self.db.conn.rollback()
                    self.db.conn.isolation_level = isolation_level
                    # Explicit BEGIN works in both modes and creates the
                    # caller-owned outer transaction even in autocommit mode.
                    self.db.conn.execute("BEGIN")
                    self.db._insert("outer", self.ast, Status.CONJECTURE, False, None)
                    self.assertTrue(self.db.conn.in_transaction)
                    with self.assertRaises(ValueError):
                        self.db.import_jsonl(bad_path)
                    self.assertTrue(self.db.conn.in_transaction)
                    self.assertEqual([r.title for r in self.db.list()], ["outer"])
                    self.db.conn.rollback()
                    self.assertEqual(self.db.list(), [])

                    # A successful nested import remains part of the outer
                    # transaction in both isolation modes.
                    self.db.conn.execute("BEGIN")
                    self.db._insert("outer", self.ast, Status.CONJECTURE, False, None)
                    self.assertEqual(self.db.import_jsonl(good_path), 1)
                    self.assertTrue(self.db.conn.in_transaction)
                    self.assertEqual({r.title for r in self.db.list()},
                                     {"outer", "imported"})
                    self.db.conn.rollback()
                    self.assertEqual(self.db.list(), [])

                    # Without an outer transaction, release/commit persists the
                    # import and is visible after reopening the file database.
                    file_db_path = Path(d) / f"file-{mode}.sqlite"
                    with TheoremDB(file_db_path) as file_db:
                        file_db.conn.isolation_level = isolation_level
                        self.assertEqual(file_db.import_jsonl(good_path), 1)
                        self.assertFalse(file_db.conn.in_transaction)
                    with TheoremDB(file_db_path) as reopened:
                        self.assertEqual([r.title for r in reopened.list()],
                                         ["imported"])


if __name__ == "__main__":
    unittest.main()
