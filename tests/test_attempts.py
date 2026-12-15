import tempfile
import unittest
from pathlib import Path

from hcsmath.attempts import (AttemptRecord, append_attempts, read_attempts,
                              statement_hash, summarize)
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
