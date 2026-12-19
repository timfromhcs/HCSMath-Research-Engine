import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from check_fidelity_bridges import validate  # noqa: E402


def record():
    return {"source_url": "https://example.org/problem", "source_checked": "2026-12-19",
            "source_statement": "A statement", "author": "author",
            "lean_file": "lean/HCSMath/PowerfulFinite48.lean",
            "declaration": "not_powerful_length_48", "scope": "finite",
            "bridge_kind": "special_case", "evidence": "finite mapping",
            "review_status": "pending_verification"}


class FidelityBridges(unittest.TestCase):
    def test_registered_shape(self):
        self.assertEqual(validate(record(), ROOT), [])

    def test_rejects_missing_declaration_and_escape(self):
        for changes in ({"declaration": "missing"}, {"lean_file": "../outside.lean"},
                        {"source_url": "http://example.org"}, {"source_checked": "yesterday"}):
            self.assertTrue(validate({**record(), **changes}, ROOT))

    def test_review_requires_distinct_reviewer(self):
        for reviewer in (None, "author", ""):
            self.assertTrue(validate({**record(), "review_status": "reviewed",
                                      "reviewer": reviewer}, ROOT))
        self.assertEqual(validate({**record(), "review_status": "reviewed",
                                   "reviewer": "reviewer"}, ROOT), [])
