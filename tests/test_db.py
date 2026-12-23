import tempfile
import unittest
from pathlib import Path
from hcsmath.ast_nodes import proposition_hash
from hcsmath.db import Status, TheoremDB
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
            other = TheoremDB()
            self.assertEqual(other.import_jsonl(p), 1)
            self.assertEqual(other.list()[0].proposition_hash,
                             proposition_hash(self.ast))
            other.close()

if __name__ == "__main__":
    unittest.main()
