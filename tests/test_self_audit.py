import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "self_audit", ROOT / "scripts/self_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestSelfAudit(unittest.TestCase):
    def test_repo_passes_own_audit(self):
        mod = _load()
        report = mod.audit_repo(ROOT)
        self.assertEqual(report["failures"], [], report["failures"])
        self.assertTrue(report["ok"])
        self.assertGreater(report["counts"]["theorems"], 150)
        self.assertGreater(report["counts"]["tests"], 100)

    def test_counts_match_live_recount(self):
        mod = _load()
        self.assertEqual(mod.count_theorems(ROOT),
                         mod.audit_repo(ROOT)["counts"]["theorems"])


if __name__ == "__main__":
    unittest.main()
