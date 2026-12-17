import unittest

from hcsmath.db import Status, TheoremDB
from hcsmath.ingest import (
    ingest_lean_conjecture,
    ingest_sorrydb_task,
    store_in_db,
)


class TestIngest(unittest.TestCase):
    def test_ingest_formal_conjecture_marks_sorry_and_never_verified(self):
        src = "theorem erdos_406 : ∀ n : Nat, n = n := by sorry"
        target = ingest_lean_conjecture(
            title="Erdos 406",
            lean_source=src,
            source_url="https://erdosproblems.com/406",
            date_checked="2026-12-16",
            proposition_text="∀ n : Nat, n = n",
        )
        self.assertEqual(target.status, Status.CONJECTURE.value)
        self.assertTrue(target.has_sorry)
        self.assertEqual(len(target.statement_hash), 64)
        self.assertIsNotNone(target.parsed_ast)
        self.assertIsNotNone(target.proposition_hash)

    def test_ingest_sorrydb_task_and_store_in_db(self):
        task = {
            "repo": "example/lean-proj",
            "file": "Main.lean",
            "line": 42,
            "declaration": "theorem demo : ∀ n : Nat, 0 ≤ n := by sorry",
            "source_url": "https://sorrydb.org/task/1",
            "date_checked": "2026-12-16",
            "proposition_text": "∀ n : Nat, 0 ≤ n",
        }
        target = ingest_sorrydb_task(task)
        self.assertEqual(target.origin, "sorrydb")
        self.assertEqual(target.title, "example/lean-proj:Main.lean#L42")
        self.assertTrue(target.has_sorry)
        with TheoremDB() as db:
            rec = store_in_db(db, target)
            self.assertIsNotNone(rec)
            self.assertEqual(rec.status, Status.CONJECTURE)
            self.assertFalse(rec.lean_kernel_checked)

    def test_ingest_flags_axiom_placeholder(self):
        src = "axiom foo : True\ntheorem t : True := foo"
        target = ingest_lean_conjecture(
            title="axiom placeholder",
            lean_source=src,
            source_url="https://example.org/axiom",
            date_checked="2026-12-16",
            proposition_text="True",
        )
        self.assertEqual(target.status, Status.CONJECTURE.value)
        self.assertTrue(target.has_sorry)

    def test_ingest_clean_source_has_no_placeholder(self):
        src = "theorem t : True := trivial"
        target = ingest_lean_conjecture(
            title="clean",
            lean_source=src,
            source_url="https://example.org/clean",
            date_checked="2026-12-16",
            proposition_text="True",
        )
        self.assertEqual(target.status, Status.CONJECTURE.value)
        self.assertFalse(target.has_sorry)

    def test_ingest_a14_trust_boundary_and_provenance(self):
        # Auditor A14-3: sorryAx/native_decide/unsafe set has_sorry;
        # None fields and non-http(s) URLs are rejected.
        for src in ("theorem t : True := sorryAx",
                    "theorem t : True := by native_decide",
                    "unsafe def t : True := trivial"):
            target = ingest_lean_conjecture(
                title="tb", lean_source=src,
                source_url="https://example.org/tb",
                date_checked="2026-12-17")
            self.assertTrue(target.has_sorry, src)
        with self.assertRaises(ValueError):
            ingest_sorrydb_task({
                "repo": None, "file": "F.lean", "declaration": "theorem x",
                "source_url": "https://example.org/x",
                "date_checked": "2026-12-17"})
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="t", lean_source="theorem t : True := trivial",
                source_url="ftp://example.org/x",
                date_checked="2026-12-17")
        # Bare declaration name from SorryDB still flags incomplete.
        task = ingest_sorrydb_task({
            "repo": "r", "file": "F.lean", "declaration": "theorem bare_thm",
            "source_url": "https://example.org/x",
            "date_checked": "2026-12-17"})
        self.assertTrue(task.has_sorry)

    def test_ingest_a16_residuals(self):
        # Auditor A16-2: hostless https URL and non-ISO date rejected;
        # non-string proposition_text tolerated as unparsed.
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="t", lean_source="theorem t : True := trivial",
                source_url="https:foo", date_checked="2026-12-17")
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="t", lean_source="theorem t : True := trivial",
                source_url="https://example.org/x",
                date_checked="17 Dec 2026")
        # Auditor A17-1: hostname required; strict YYYY-MM-DD only.
        for bad_url, bad_date in (("https://@", "2026-12-17"),
                                  ("https://:443", "2026-12-17"),
                                  ("https://example.org/x", "20261217"),
                                  ("https://example.org/x", "2026-W51-4")):
            with self.assertRaises(ValueError):
                ingest_lean_conjecture(
                    title="t", lean_source="theorem t : True := trivial",
                    source_url=bad_url, date_checked=bad_date)
        target = ingest_lean_conjecture(
            title="t", lean_source="theorem t : True := trivial",
            source_url="https://example.org/x",
            date_checked="2026-12-17", proposition_text=123)
        self.assertIsNone(target.parsed_ast)

    def test_ingest_a18_provenance_edges(self):
        # Auditor A18-1: port range, credentials, hostname labels and
        # 1-based SorryDB line=0.
        for url in ("https://example.org:99999/x",
                    "https://user:pass@example.org/x",
                    "https://exa_mple.org/x",
                    "https://-bad-.org/x"):
            with self.assertRaises(ValueError):
                ingest_lean_conjecture(
                    title="t", lean_source="theorem t : True := trivial",
                    source_url=url, date_checked="2026-12-17")
        for url in ("https://example.org:8080/x", "https://[::1]/x",
                    "https://localhost/x"):
            target = ingest_lean_conjecture(
                title="t", lean_source="theorem t : True := trivial",
                source_url=url, date_checked="2026-12-17")
            self.assertEqual(target.source_url, url)
        target = ingest_sorrydb_task({
            "repo": "r", "file": "F.lean", "line": 0,
            "declaration": "theorem bare_thm",
            "source_url": "https://example.org/x",
            "date_checked": "2026-12-17"})
        self.assertNotIn("#L", target.title)

    def test_ingest_rejects_missing_provenance_or_unknown_origin(self):
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="",
                lean_source="theorem t : True := trivial",
                source_url="https://example.org",
                date_checked="2026-12-16",
            )
        with self.assertRaises(ValueError):
            ingest_lean_conjecture(
                title="t",
                lean_source="theorem t : True := trivial",
                source_url="https://example.org",
                date_checked="2026-12-16",
                origin="unknown_origin",
            )


if __name__ == "__main__":
    unittest.main()
