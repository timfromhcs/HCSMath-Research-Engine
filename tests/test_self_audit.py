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

    def test_corpus_freeze_inventory_matches_tree(self):
        # PLAN V6 gate: frozen inventory (201 names) must match the tree.
        import re as _re
        mod = _load()
        freeze = ROOT / "research/CORPUS_FREEZE_2026-12-15.txt"
        self.assertTrue(freeze.is_file())
        frozen = {}
        for ln in freeze.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                key, _, h = ln.rpartition(":")
                frozen[key] = h
        self.assertEqual(len(frozen), 201)
        import hashlib as _hl
        from hcsmath.audit import _blank_comments_and_strings
        current = {}
        for f in (ROOT / "lean/HCSMath").glob("*.lean"):
            blanked = _blank_comments_and_strings(
                f.read_text(encoding="utf-8"))
            for mm in _re.finditer(
                    r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:private|protected|noncomputable|public|scoped)\s+)*"
                    r"(?:theorem|lemma)\s+(\S+)",
                    blanked, _re.M):
                end = blanked.find(":=", mm.start())
                seg = blanked[mm.start():end if end > 0 else mm.end()]
                norm = " ".join(seg.split())
                current[f"{f.name}:{mm.group(1)}"] = \
                    _hl.sha256(norm.encode("utf-8")).hexdigest()
        # Freeze rule: no removals/renames/statement changes for frozen
        # entries; additions after the freeze are allowed and expected.
        self.assertTrue(set(frozen) <= set(current),
                        f"frozen theorems missing/renamed: {sorted(set(frozen) - set(current))}")
        for k, h in frozen.items():
            self.assertEqual(current[k], h, f"statement changed: {k}")

    def test_counts_match_live_recount(self):
        mod = _load()
        self.assertEqual(mod.count_theorems(ROOT),
                         mod.audit_repo(ROOT)["counts"]["theorems"])


if __name__ == "__main__":
    unittest.main()
