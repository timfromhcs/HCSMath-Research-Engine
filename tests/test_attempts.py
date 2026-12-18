import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

VALID_DIGEST = "a" * 64

from hcsmath.attempts import (AttemptRecord, append_attempts, read_attempts,
                              read_attempts_tolerant, records_for,
                              statement_hash, statement_rows, summarize,
                              summarize_campaign, summarize_tracker)
from hcsmath.search import tactic_search

try:
    from test_search import FakeSession
except ImportError:  # pragma: no cover - package-style invocation
    from tests.test_search import FakeSession


class TestAttemptLog(unittest.TestCase):
    def test_append_read_summarize(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            h = statement_hash("theorem t : True := by sorry")
            append_attempts(p, [
                AttemptRecord(h, "omega", "closed", 1),
                AttemptRecord(h, "grind", "goals", 1),
                AttemptRecord(h, "grind", "error", 2, source="llm"),
            ])
            rows = read_attempts(p)
            self.assertEqual(len(rows), 3)
            self.assertEqual(rows[0]["statement_hash"], h)
            s = summarize(p)
            self.assertEqual(s["total"], 3)
            self.assertEqual(s["by_outcome"]["closed"], 1)
            self.assertEqual(s["close_rate_by_tactic"]["omega"], 1.0)
            self.assertEqual(s["close_rate_by_tactic"]["grind"], 0.0)

    def test_campaign_tolerant_and_aggregates(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            h1, h2 = statement_hash("a"), statement_hash("b")
            append_attempts(p, [
                AttemptRecord(h1, "omega", "closed", 1),
                AttemptRecord(h1, "grind", "error", 2, source="llm"),
                AttemptRecord(h2, "simp", "goals", 1),
            ])
            with p.open("a", encoding="utf-8") as f:
                # Auditor A14-5: valid-JSON non-record lines are corrupt.
                f.write("not json{\n123\n[]\n")
                f.write('{"outcome": [], "depth": "x"}\n\n')
            # Auditor A17-3: per-line decode — valid records around a
            # bad byte survive; the bad line counts once as corrupt.
            bad = Path(td) / "bad.jsonl"
            # F-H675: statement_hash must be a sha256 hex digest and source a
            # closed enum value; the fixture uses a realistic digest.
            good = (b'{"statement_hash": "' + b"a" * 64 + b'", '
            b'"tactic": "omega", "outcome": "closed", "source": "ladder", '
            b'"detail": "", "depth": 1}\n')
            bad.write_bytes(good + b'\xff\xfe garbage\n' + good)
            recs2, corrupt2, present2 = read_attempts_tolerant(bad)
            self.assertEqual((len(recs2), corrupt2, present2), (2, 1, True))
            with self.assertRaises(TypeError):
                append_attempts(p, [AttemptRecord(h1, "omega", "closed", -1)])
            records, corrupt, present = read_attempts_tolerant(p)
            self.assertTrue(present)
            self.assertEqual((len(records), corrupt), (3, 4))
            s = summarize_campaign(p)
            self.assertEqual(s["total"], 3)
            self.assertEqual(s["statements"], 2)
            self.assertEqual(s["corrupt_lines"], 4)
            self.assertEqual(s["by_source"]["llm"], 1)
            self.assertEqual(s["by_depth"]["2"], 1)
            self.assertAlmostEqual(s["close_rate_overall"], 1 / 3, places=3)
            # Auditor A17-2: REPL vs bounded closed split counters.
            self.assertEqual(s["closed_bounded"], 0)
            self.assertEqual(s["closed_other"], 1)
            self.assertIn("not formally verified", s["note"])
            rows = statement_rows(p)
            self.assertEqual(rows["total"], 2)
            self.assertEqual(rows["rows"][0]["attempts"], 2)
            self.assertEqual(rows["rows"][0]["statement_hash"], h1)
            recs = records_for(p, h1)
            self.assertEqual(recs["total"], 2)
            self.assertEqual(records_for(p, "unknown")["records"], [])
            missing = summarize_campaign(Path(td) / "nope.jsonl")
            self.assertFalse(missing["log_present"])
            self.assertEqual(missing["total"], 0)

    def test_append_attempts_rejects_whitespace_and_unknown_outcome(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            h = statement_hash("a")
            for bad in (
                AttemptRecord("   ", "omega", "closed", 1),
                AttemptRecord(h, "omega", "   ", 1),
                AttemptRecord(h, "omega", "verified", 1),
                AttemptRecord(h, "omega", "closed", 1, source="  "),
            ):
                with self.assertRaises((ValueError, TypeError)):
                    append_attempts(p, [bad])
            with self.assertRaises(TypeError):
                append_attempts(p, [{"statement_hash": h}])  # type: ignore[list-item]
            self.assertFalse(p.exists())

    def test_tolerant_reader_requires_complete_records(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            good = {"statement_hash": VALID_DIGEST, "tactic": "omega",
                    "outcome": "closed", "source": "ladder",
                    "detail": "", "depth": 0}
            lines = [
                json.dumps(good),
                json.dumps({"outcome": "closed"}),
                json.dumps({k: v for k, v in good.items() if k != "depth"}),
                json.dumps({**good, "statement_hash": "   "}),
                json.dumps({**good, "outcome": "verified"}),
            ]
            p.write_text("\n".join(lines) + "\n", encoding="utf-8")
            recs, corrupt, present = read_attempts_tolerant(p)
            self.assertEqual((len(recs), corrupt, present), (1, 4, True))

    def test_unreadable_log_is_absent_not_corrupt(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            p.write_text("{}", encoding="utf-8")
            with mock.patch.object(Path, "read_bytes",
                                   side_effect=OSError("denied")):
                self.assertEqual(read_attempts_tolerant(p), ([], 0, False))

    def test_tracker_totals_and_provenance(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            h1, h2 = statement_hash("a"), statement_hash("b")
            append_attempts(p, [
                AttemptRecord(h1, "omega", "closed", 1, source="ladder"),
                AttemptRecord(h1, "grind", "error", 2, source="llm"),
                AttemptRecord(h2, "simp", "goals", 1, source="z3"),
            ])
            t = summarize_tracker(p)
            self.assertEqual(t["total"], 3)
            self.assertEqual(t["statements"], 2)
            self.assertEqual(t["closed_statements"], 1)
            self.assertEqual(t["by_outcome"],
                             {"closed": 1, "error": 1, "goals": 1})
            self.assertEqual(t["by_source"],
                             {"ladder": 1, "llm": 1, "z3": 1})
            self.assertEqual(t["corrupt_lines"], 0)
            self.assertTrue(t["log_present"])
            self.assertIn("closed != kernel-verified", t["note"])
            missing = summarize_tracker(Path(td) / "nope.jsonl")
            self.assertEqual(missing["total"], 0)
            self.assertFalse(missing["log_present"])

    def test_missing_file_is_empty(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "nope.jsonl"
            self.assertEqual(read_attempts(p), [])
            self.assertEqual(summarize(p)["total"], 0)

    def test_search_writes_attempts_when_log_given(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "attempts.jsonl"
            ev = tactic_search(
                "theorem t : True := by sorry",
                ladder=("bad1", "exact trivial"), max_depth=1, budget=4,
                session_factory=lambda: FakeSession(), attempt_log=p)
            self.assertEqual(ev["found"], ["exact trivial"])
            rows = read_attempts(p)
            self.assertEqual([r["tactic"] for r in rows],
                             ["bad1", "exact trivial"])
            self.assertEqual(rows[0]["outcome"], "error")
            self.assertEqual(rows[1]["outcome"], "closed")
            self.assertTrue(all(r["depth"] == 1 for r in rows))


if __name__ == "__main__":
    unittest.main()
