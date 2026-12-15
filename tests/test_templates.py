import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load_scaffold():
    spec = importlib.util.spec_from_file_location(
        "proof_scaffold", ROOT / "scripts/proof_scaffold.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestProofTemplates(unittest.TestCase):
    def test_tactic_frequencies_from_real_corpus(self):
        mod = _load_scaffold()
        freq = dict(mod.tactic_frequencies(ROOT / "lean/HCSMath"))
        self.assertGreater(freq.get("nlinarith", 0), 0)
        self.assertGreater(freq.get("field_simp", 0), 0)
        self.assertGreaterEqual(mod.failed_approaches_count(ROOT), 0)

    def test_scaffold_generates_filled_file(self):
        mod = _load_scaffold()
        values = {
            "NAME": "ScaffoldDemo", "TITLE": "Demo Theorem",
            "SUMMARY": "Demo summary.", "THEOREM_NAME": "demo_thm",
            "STATEMENT_PLAIN": "For all naturals, x equals x.",
            "STATEMENT_ARGS": "{x : Nat}", "STATEMENT_TYPE": "x = x",
            "DOCSTRING": "Every natural equals itself.",
            "PROOF_IDEA": "By reflexivity.",
            "PROOF_BODY": "rfl", "SOURCE_URL": "https://example.org",
            "DATE": "2026-12-15", "TAGS": "demo",
        }
        with tempfile.TemporaryDirectory() as td:
            path = mod.scaffold(ROOT, Path(td), values)
            text = path.read_text(encoding="utf-8")
        self.assertNotIn("%%", text)
        self.assertIn("theorem demo_thm {x : Nat} : x = x", text)
        self.assertIn("#print axioms HCSMath.demo_thm", text)
        self.assertIn("pending_verification", text)
        self.assertIn("Corpus tactic frequencies", text)
        self.assertIn("rw", text)  # top corpus tactic; list is frequency-truncated

    def test_template_files_exist_and_are_clean(self):
        lean = (ROOT / "templates/ProofTemplate.lean").read_text(
            encoding="utf-8")
        self.assertIn("%%THEOREM_NAME%%", lean)
        self.assertIn("%%TACTIC_HINTS%%", lean)
        record = (ROOT / "templates/statement_record.md").read_text(
            encoding="utf-8")
        self.assertIn("verbatim", record)


if __name__ == "__main__":
    unittest.main()
