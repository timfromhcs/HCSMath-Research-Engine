"""F-H676 regression: self_audit counts tests the way unittest collects them.

SHWTY T2 finding: `count_tests` AST-walked the whole module, so `def test_*`
nested inside another function inflated the badge recount; the SyntaxError
fallback counted `def test_` occurrences inside strings/comments; and an
unreadable test file silently undercounted because `_safe_read` returned "".
"""

from __future__ import annotations

import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import self_audit  # noqa: E402


def make_tests(tmp: Path, files: dict[str, str]) -> Path:
    d = tmp / "tests"
    d.mkdir(parents=True)
    for name, text in files.items():
        (d / name).write_text(text, encoding="utf-8")
    return tmp


class Counting(unittest.TestCase):
    def test_top_level_and_class_methods_counted(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_a.py": (
                "def test_top():\n    pass\n\n"
                "class T:\n    def test_method(self):\n        pass\n")})
            self.assertEqual(2, self_audit.count_tests(root))

    def test_nested_def_inside_function_not_counted(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_a.py": (
                "def helper():\n"
                "    def test_inner():\n        pass\n"
                "    return test_inner\n")})
            self.assertEqual(0, self_audit.count_tests(root))

    def test_def_test_inside_string_not_counted(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_a.py": (
                'DOC = """\ndef test_fake():\n    pass\n"""\n')})
            self.assertEqual(0, self_audit.count_tests(root))

    def test_non_test_functions_ignored(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_a.py": (
                "def almost_test():\n    pass\n")})
            self.assertEqual(0, self_audit.count_tests(root))


class FailureHandling(unittest.TestCase):
    def test_syntax_error_is_recorded(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_bad.py": "def broken(:\n"})
            failures: list[str] = []
            self.assertEqual(0, self_audit.count_tests(root, failures))
            self.assertTrue(any("does not parse" in f for f in failures), failures)

    def test_syntax_error_raises_without_failures_list(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tests(Path(d), {"test_bad.py": "def broken(:\n"})
            with self.assertRaises(ValueError):
                self_audit.count_tests(root)


if __name__ == "__main__":
    unittest.main()
