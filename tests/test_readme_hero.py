"""Wave 6 README rebuild gates (Q-V20-18): hero picture, dark/light
screenshots under the size budget, limits/non-goals section and current
plan/release pointers."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


class TestReadmeHero(unittest.TestCase):
    def setUp(self) -> None:
        self.readme = (ROOT / "README.md").read_text(encoding="utf-8")

    def test_hero_picture_with_light_dark_sources_and_alt(self) -> None:
        self.assertIn("<picture>", self.readme)
        self.assertIn("docs/assets/cockpit-dark.jpg", self.readme)
        self.assertIn("docs/assets/cockpit-light.jpg", self.readme)
        self.assertIn('media="(prefers-color-scheme: dark)"', self.readme)
        self.assertRegex(self.readme, r'alt="[^"]{40,}"')

    def test_hero_screenshots_exist_are_jpeg_and_under_200kb(self) -> None:
        for name in ("cockpit-light.jpg", "cockpit-dark.jpg"):
            path = ROOT / "docs" / "assets" / name
            self.assertTrue(path.is_file(), name)
            data = path.read_bytes()
            self.assertTrue(data.startswith(b"\xff\xd8"), f"{name} is not JPEG")
            self.assertLessEqual(len(data), 200 * 1024, f"{name}: {len(data)} bytes")

    def test_limits_and_non_goals_section_is_honest(self) -> None:
        self.assertIn("Limits and non-goals", self.readme)
        section = self.readme.split("Limits and non-goals", 1)[1].split("## ", 1)[0]
        for needle in ("Not a proof oracle", "No open-problem solution claims",
                       "No benchmark-competitiveness claim",
                       "No external publication by default",
                       "No manipulation patterns"):
            self.assertIn(needle, section)

    def test_plan_and_release_pointers_current(self) -> None:
        self.assertIn("AGENT_PLAN_V23_ADDENDUM_2026-12-27.md", self.readme)
        self.assertIn("AGENT_PLAN_V22.md", self.readme)
        version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
        self.assertIn(f"Current release: **v{version}**", self.readme)

    def test_hero_script_exists_and_enforces_size_budget(self) -> None:
        script = (ROOT / "scripts" / "make_readme_hero.py").read_text(encoding="utf-8")
        for needle in ("sync_playwright", "cockpit-{theme}.jpg", "max_kb",
                       "color_scheme", "1200"):
            self.assertIn(needle, script)


if __name__ == "__main__":
    unittest.main()
