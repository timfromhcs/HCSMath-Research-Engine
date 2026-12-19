import importlib.util
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent


def _load():
    spec = importlib.util.spec_from_file_location(
        "self_audit", ROOT / "scripts/self_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


class TestSelfAudit(unittest.TestCase):
    def test_secret_scan_skips_only_root_virtual_environment(self):
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for rel in (".venv/pkg.py", "src/.venv/pkg.py"):
                path = root / rel
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b"\xff")
            failures = mod.audit_repo(root)["failures"]
            matches = [f for f in failures if "undecodable file in secret scan" in f]
            self.assertEqual(len(matches), 1)
            self.assertIn("pkg.py", matches[0])
            self.assertIn("src", matches[0])

    def test_secret_scan_reports_unreadable_known_file(self):
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            target = root / "unreadable.py"
            target.write_text("pass\n", encoding="utf-8")
            read_text = Path.read_text

            def read_or_fail(path, *args, **kwargs):
                if path == target:
                    raise PermissionError("test access denied")
                return read_text(path, *args, **kwargs)

            with patch.object(Path, "read_text", read_or_fail):
                report = mod.audit_repo(root)
            self.assertTrue(any("unreadable file in secret scan: unreadable.py" in f
                                for f in report["failures"]), report["failures"])

    def test_repo_passes_own_audit(self):
        mod = _load()
        report = mod.audit_repo(ROOT)
        self.assertEqual(report["failures"], [], report["failures"])
        self.assertTrue(report["ok"])
        self.assertGreater(report["counts"]["theorems"], 150)
        self.assertGreater(report["counts"]["tests"], 100)

    def test_corpus_freeze_inventory_matches_tree(self):
        # PLAN V6/V8 gate: frozen inventory (298 names, v5 extension
        # 2026-12-17 auditor A15-2) must match the tree.
        mod = _load()
        freeze = ROOT / "research/CORPUS_FREEZE_2026-12-15.txt"
        self.assertTrue(freeze.is_file())
        frozen = {}
        for ln in freeze.read_text(encoding="utf-8").splitlines():
            ln = ln.strip()
            if ln and not ln.startswith("#"):
                key, _, h = ln.rpartition(":")
                frozen[key] = h
        self.assertEqual(len(frozen), 298)
        current = {}
        for f in (ROOT / "lean/HCSMath").glob("*.lean"):
            blanked = mod._blank_comments_only(
                f.read_text(encoding="utf-8"))
            for qname, shash in mod._theorem_statements(blanked):
                current[f"{f.name}:{qname}"] = shash
        # Freeze rule: no removals/renames/statement changes for frozen
        # entries; additions after the freeze are allowed and expected.
        self.assertTrue(set(frozen) <= set(current),
                        f"frozen theorems missing/renamed: {sorted(set(frozen) - set(current))}")
        for k, h in frozen.items():
            self.assertEqual(current[k], h, f"statement changed: {k}")

    def test_extractor_end_suffix_and_string_literal(self):
        # Auditor A10-3/A11-1: `end Bar` closes `namespace Foo.Bar`;
        # `--` inside a string literal must not blank hashed text.
        mod = _load()
        src = (
            "namespace Foo.Bar\n"
            "theorem a : True := trivial\n"
            "end Bar\n"
            "theorem b : \"-- x\" = \"-- x\" := rfl\n"
            "theorem c : \"-- x\" = \"-- y\" := rfl\n"
        )
        got = dict(mod._theorem_statements(mod._blank_comments_only(src)))
        self.assertIn("Foo.Bar.a", got)
        self.assertIn("Foo.b", got)
        self.assertNotEqual(got["Foo.b"], got["Foo.c"])
        # A12-1: `end Foo.Bar` closes both components.
        src2 = ("namespace Foo.Bar\ntheorem a : True := trivial\n"
                "end Foo.Bar\ntheorem b : True := trivial\n")
        got2 = dict(mod._theorem_statements(mod._blank_comments_only(src2)))
        self.assertIn("b", got2)
        # A12-2: phantom theorem/end inside a string literal ignored.
        src3 = ('theorem a : "theorem phony : True := trivial\\nend Foo" = "x" := rfl\n'
                "theorem b : True := trivial\n")
        got3 = dict(mod._theorem_statements(mod._blank_comments_only(src3)))
        self.assertEqual(set(got3), {"a", "b"})
        # A12-3: literal whitespace is statement content (hash differs).
        src4 = ('theorem a : "a b" = "a b" := rfl\n'
                'theorem b : "a  b" = "a  b" := rfl\n')
        got4 = dict(mod._theorem_statements(mod._blank_comments_only(src4)))
        self.assertNotEqual(got4["a"], got4["b"])
        # A13-1: non-top / kind-mismatched end fails closed.
        for bad in ("namespace A\nsection B\nend A\n",
                    "section S\nnamespace A\nend S\n"):
            with self.assertRaises(ValueError):
                list(mod._theorem_statements(mod._blank_comments_only(bad)))
        # A14-2: unbalanced brackets / missing terminator fail closed.
        with self.assertRaises(ValueError):
            list(mod._theorem_statements(mod._blank_comments_only(
                "theorem a : (True := trivial\n")))
        with self.assertRaises(ValueError):
            list(mod._theorem_statements(mod._blank_comments_only(
                "theorem a : True trivial\n")))
        # A13-3: `:=` inside ⟨⟩ does not terminate the statement.
        text = "theorem x : P ⟨a := 1⟩ := pf"
        idx = mod._proof_terminator(text, 0, len(text))
        self.assertEqual(text[idx:idx + 2], ":=")
        self.assertGreater(idx, text.index("⟩"))

    def test_yaml_permissions_all_forms(self):
        # Auditor S3-1: quoted/flow/anchored grants must be detected.
        mod = _load()
        cases = [
            ("permissions: read-all\n", True, ["read-all"]),
            ("permissions: {}\njobs:\n  build:\n    permissions: write-all\n",
             True, ["write-all"]),
            ("'permissions': write-all\n", True, ["write-all"]),
            ("permissions: &all write-all\njobs: {}\n", True, ["write-all"]),
            ("jobs: {permissions: write-all}\n", False, ["write-all"]),
        ]
        for text, top, vals in cases:
            got = mod._yaml_permissions(text)
            if got is None:
                self.skipTest("PyYAML unavailable")
            self.assertEqual(got, (top, vals), text)

    def test_counts_match_live_recount(self):
        mod = _load()
        self.assertEqual(mod.count_theorems(ROOT),
                         mod.audit_repo(ROOT)["counts"]["theorems"])

    def test_freeze_scan_unreadable_and_duplicate_keys(self):
        # Auditor A17-4: unreadable Lean is an explicit failure (not a
        # silent frozen-missing); duplicate current key keeps first hash.
        mod = _load()
        with tempfile.TemporaryDirectory() as td:
            root = Path(td) / "repo"
            (root / "lean/HCSMath").mkdir(parents=True)
            (root / "lean/HCSMath/Dup.lean").write_text(
                "theorem a : True := trivial\n"
                "theorem a : False := False\n", encoding="utf-8")
            (root / "lean/HCSMath/Bad.lean").write_bytes(b"\xff\xfe")
            failures = []
            current = mod._scan_current_theorems(root, failures)
            self.assertEqual(len(current), 1)
            self.assertTrue(any("duplicate theorem key" in f
                                for f in failures), failures)
            self.assertTrue(any("unreadable Lean source" in f
                                for f in failures), failures)


if __name__ == "__main__":
    unittest.main()
