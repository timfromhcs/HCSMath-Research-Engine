"""Tests for scripts/wave_router.py (V26 wave router, AGENT_PLAN_V26.md §4).

Run with: python -m pytest tests/test_wave_router.py
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import wave_router  # noqa: E402


class RouteKeywords(unittest.TestCase):
    def test_research_keywords(self) -> None:
        for task in (
            "research the SOTA landscape",
            "web search for MoE methods",
            "SOTA report",
            "MoE routing",
        ):
            self.assertEqual("research", wave_router.route(task), task)

    def test_build_keywords(self) -> None:
        for task in (
            "build the router",
            "fix the corpus runner",
            "implement wave routing",
            "code review pass",
        ):
            self.assertEqual("build", wave_router.route(task), task)

    def test_verify_keywords(self) -> None:
        for task in (
            "verify the corpus",
            "run the test suite",
            "audit the claims",
            "kernel check",
        ):
            self.assertEqual("verify", wave_router.route(task), task)

    def test_readme_keywords(self) -> None:
        for task in (
            "update the README",
            "update the docs",
            "documentation sync",
        ):
            self.assertEqual("readme", wave_router.route(task), task)

    def test_release_keywords(self) -> None:
        for task in (
            "cut a release",
            "bump the version",
            "tag v3.18.2",
            "CI pipeline",
        ):
            self.assertEqual("release", wave_router.route(task), task)

    def test_orchestrator_keywords(self) -> None:
        for task in (
            "orchestrator status check",
            "coordinate the wave",
        ):
            self.assertEqual("orchestrator", wave_router.route(task), task)


class RouteFallback(unittest.TestCase):
    def test_unknown_task_falls_back(self) -> None:
        self.assertEqual("orchestrator", wave_router.route("make tea"))

    def test_empty_task_falls_back(self) -> None:
        self.assertEqual("orchestrator", wave_router.route(""))
        self.assertEqual("orchestrator", wave_router.route("   "))

    def test_ambiguous_task_falls_back(self) -> None:
        # Matches build (fix) + verify (test) + readme (README).
        self.assertEqual(
            "orchestrator",
            wave_router.route("fix the test and update the README"),
        )

    def test_non_string_raises(self) -> None:
        with self.assertRaises(TypeError):
            wave_router.route(None)  # type: ignore[arg-type]


class RouteCaseHandling(unittest.TestCase):
    def test_case_insensitive(self) -> None:
        self.assertEqual("research", wave_router.route("RESEARCH the web"))
        self.assertEqual("verify", wave_router.route("VERIFY the KERNEL"))
        self.assertEqual("release", wave_router.route("Release CI"))

    def test_word_boundary_no_substring_matches(self) -> None:
        # "prefix" contains "fix" but is not the keyword; no route matches.
        self.assertEqual("orchestrator", wave_router.route("refactor the prefix"))
        # "tests" is not the keyword "test".
        self.assertEqual("orchestrator", wave_router.route("run the tests"))


class RouteDeterminism(unittest.TestCase):
    def test_same_input_same_output(self) -> None:
        task = "research MoE and fix the router"
        self.assertEqual(wave_router.route(task), wave_router.route(task))

    def test_all_routes_reachable(self) -> None:
        seen = {
            wave_router.route(t)
            for t in (
                "research x",
                "build x",
                "verify x",
                "readme x",
                "release x",
                "unknown task",
            )
        }
        self.assertEqual(
            {"research", "build", "verify", "readme", "release", "orchestrator"},
            seen,
        )


if __name__ == "__main__":
    unittest.main()
