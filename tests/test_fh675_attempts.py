"""F-H675 regression: attempt-ledger validation (source enum, digest, strict read).

SHWTY T2 finding: `source` was documented as `ladder|llm|human|z3` but never
validated, `statement_hash` had no format check, and the strict reader returned
any JSON value so a non-dict line crashed downstream summarisers instead of
failing where the file was read.
"""

from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from hcsmath.attempts import (
    AttemptRecord,
    append_attempts,
    read_attempts,
    read_attempts_tolerant,
    statement_hash,
)

DIGEST = statement_hash("theorem t : True")


class SourceEnum(unittest.TestCase):
    def test_valid_sources_accepted(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            recs = [AttemptRecord(DIGEST, "omega", "closed", 1, source=s)
                    for s in ("ladder", "llm", "human", "z3")]
            self.assertEqual(4, append_attempts(p, recs))

    def test_unknown_source_rejected_on_append(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord(DIGEST, "omega", "closed", 1,
                                                  source="oracle")])

    def test_unknown_source_is_corrupt_for_tolerant_reader(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            good = {"statement_hash": DIGEST, "tactic": "omega",
                    "outcome": "closed", "source": "ladder", "detail": "",
                    "depth": 0}
            bad = dict(good, source="oracle")
            p.write_text(json.dumps(good) + "\n" + json.dumps(bad) + "\n",
                         encoding="utf-8")
            recs, corrupt, present = read_attempts_tolerant(p)
            self.assertEqual((1, 1, True), (len(recs), corrupt, present))


class DigestFormat(unittest.TestCase):
    def test_malformed_digest_rejected_on_append(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord("h", "omega", "closed", 1)])

    def test_uppercase_digest_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            with self.assertRaises(ValueError):
                append_attempts(p, [AttemptRecord("A" * 64, "omega", "closed", 1)])


class StrictReader(unittest.TestCase):
    def test_non_object_line_raises_clear_error(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            p.write_text("[1, 2, 3]\n", encoding="utf-8")
            with self.assertRaises(ValueError) as ctx:
                read_attempts(p)
            self.assertIn("not an object", str(ctx.exception))

    def test_object_line_roundtrips(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / "log.jsonl"
            append_attempts(p, [AttemptRecord(DIGEST, "omega", "closed", 1)])
            rows = read_attempts(p)
            self.assertEqual(1, len(rows))
            self.assertEqual(DIGEST, rows[0]["statement_hash"])


if __name__ == "__main__":
    unittest.main()
