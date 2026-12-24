"""Tests for scripts/check_readme_freshness.py."""
from __future__ import annotations

import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_readme_freshness as crf  # noqa: E402

# Fixture repo state: 3 Lean declarations (A.lean: 2, B.lean: 1),
# 2 test methods (tests/test_sample.py), VERSION 9.9.9.
FIXTURE_README = """# Fixture README

<img src="https://img.shields.io/badge/Tests-2%20collected-success" alt="2 test methods">
<img src="https://img.shields.io/badge/Lean%20declarations-3-blueviolet" alt="3 Lean declarations">

**Corpus:** 3 Lean declarations (freeze v1), 2 Python test methods.

0 claimed solved prize problems. No prize submissions are made. no PyPI release yet.
A bounded search is evidence, not proof. Only kernel-checked Lean proofs count as formally_verified.
Never expose
as a public service. The browser has no Lean kernel.
"""


def build_fixture(root: Path, readme: str | None = None,
                  data: dict | None = None) -> None:
    """Create a minimal repo fixture with known live counts 3 / 2."""
    (root / "lean/HCSMath").mkdir(parents=True, exist_ok=True)
    (root / "lean/HCSMath/A.lean").write_text(
        "theorem a1 : True := trivial\nlemma a2 : True := trivial\n",
        encoding="utf-8")
    (root / "lean/HCSMath/B.lean").write_text(
        "theorem b1 : True := trivial\n", encoding="utf-8")
    (root / "tests").mkdir(parents=True, exist_ok=True)
    (root / "tests/test_sample.py").write_text(
        "import unittest\n\n\nclass TestSample(unittest.TestCase):\n"
        "    def test_one(self):\n        self.assertTrue(True)\n\n"
        "    def test_two(self):\n        self.assertTrue(True)\n",
        encoding="utf-8")
    (root / "VERSION").write_text("9.9.9\n", encoding="utf-8")
    (root / "web").mkdir(parents=True, exist_ok=True)
    payload = {
        "theorems_total": 3,
        "test_methods": 2,
        "version": "9.9.9",
        "note": "Static demo data. Not a Lean kernel verdict.",
    }
    if data:
        payload.update(data)
    (root / "web/data.json").write_text(json.dumps(payload), encoding="utf-8")
    (root / "README.md").write_text(
        FIXTURE_README if readme is None else readme, encoding="utf-8")


class FixtureCase(unittest.TestCase):
    def setUp(self) -> None:
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
        build_fixture(self.root)

    def tearDown(self) -> None:
        self._tmp.cleanup()

    def rewrite_readme(self, old: str, new: str) -> None:
        path = self.root / "README.md"
        path.write_text(path.read_text(encoding="utf-8").replace(old, new),
                        encoding="utf-8")


class CleanFixture(FixtureCase):
    def test_CleanFixturePasses(self) -> None:
        self.assertEqual([], crf.check(self.root))

    def test_CrlfReadmePasses(self) -> None:
        # CRLF line endings must not cause false positives.
        path = self.root / "README.md"
        path.write_bytes(path.read_text(encoding="utf-8")
                         .replace("\n", "\r\n").encode("utf-8"))
        self.assertEqual([], crf.check(self.root))

    def test_WrappedHonestyStringPasses(self) -> None:
        # Markdown line wraps inside a required string are not drift.
        self.rewrite_readme("No prize submissions are made.",
                            "No prize submissions are\nmade.")
        self.assertEqual([], crf.check(self.root))


class BadgeDrift(FixtureCase):
    def test_TestBadgeDriftFails(self) -> None:
        self.rewrite_readme("Tests-2%20collected", "Tests-99%20collected")
        failures = crf.check(self.root)
        self.assertTrue(any("test badge" in f for f in failures), failures)

    def test_DeclarationBadgeDriftFails(self) -> None:
        self.rewrite_readme("declarations-3-blueviolet",
                            "declarations-99-blueviolet")
        failures = crf.check(self.root)
        self.assertTrue(any("declaration badge" in f for f in failures),
                        failures)

    def test_MissingBadgesFail(self) -> None:
        self.rewrite_readme(
            '<img src="https://img.shields.io/badge/Tests-2%20collected-success"'
            ' alt="2 test methods">\n', "")
        failures = crf.check(self.root)
        self.assertTrue(any("no test badge" in f for f in failures), failures)


class CorpusCountDrift(FixtureCase):
    def test_CorpusDeclarationDriftFails(self) -> None:
        self.rewrite_readme("3 Lean declarations (freeze v1)",
                            "99 Lean declarations (freeze v1)")
        failures = crf.check(self.root)
        self.assertTrue(any("corpus declaration count" in f for f in failures),
                        failures)

    def test_CorpusTestCountDriftFails(self) -> None:
        self.rewrite_readme("2 Python test methods",
                            "99 Python test methods")
        failures = crf.check(self.root)
        self.assertTrue(any("corpus test count" in f for f in failures),
                        failures)


class HonestyStrings(FixtureCase):
    def test_HonestyStringMissingFails(self) -> None:
        self.rewrite_readme("evidence, not proof", "evidence")
        failures = crf.check(self.root)
        self.assertTrue(any("honesty string missing" in f for f in failures),
                        failures)

    def test_AllRequiredStringsPresentInFixture(self) -> None:
        for needle in crf.REQUIRED_HONESTY_STRINGS:
            self.assertIn(needle, " ".join(FIXTURE_README.split()))


class GeneratedDataDrift(FixtureCase):
    def test_WebDataTotalsStaleFails(self) -> None:
        build_fixture(self.root, data={"theorems_total": 99})
        failures = crf.check(self.root)
        self.assertTrue(any("theorems_total" in f for f in failures), failures)

    def test_WebDataNoteMissingFails(self) -> None:
        build_fixture(self.root, data={"note": "demo data"})
        failures = crf.check(self.root)
        self.assertTrue(any("note must contain" in f for f in failures),
                        failures)

    def test_WebDataVersionMismatchFails(self) -> None:
        build_fixture(self.root, data={"version": "0.0.1"})
        failures = crf.check(self.root)
        self.assertTrue(any("VERSION" in f for f in failures), failures)


class FailClosed(FixtureCase):
    def test_MissingReadmeFails(self) -> None:
        (self.root / "README.md").unlink()
        failures = crf.check(self.root)
        self.assertTrue(any("README.md unreadable" in f for f in failures),
                        failures)

    def test_MissingCorpusFails(self) -> None:
        for f in (self.root / "lean/HCSMath").glob("*.lean"):
            f.unlink()
        failures = crf.check(self.root)
        self.assertTrue(any("corpus missing" in f for f in failures), failures)


class RealRepo(FixtureCase):
    def test_RealRepoPasses(self) -> None:
        # No false positives on the actual tree at the base commit.
        self.assertEqual([], crf.check(ROOT))


class Cli(FixtureCase):
    def test_CliExitCodes(self) -> None:
        self.assertEqual(0, crf.main(["--root", str(self.root)]))
        self.rewrite_readme("Tests-2%20collected", "Tests-99%20collected")
        self.assertEqual(1, crf.main(["--root", str(self.root)]))
        with self.assertRaises(SystemExit) as ctx:
            crf.main(["--bogus-arg"])
        self.assertEqual(2, ctx.exception.code)


if __name__ == "__main__":
    unittest.main()
