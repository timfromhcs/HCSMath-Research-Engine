#!/usr/bin/env python3
"""Deterministic wave router for the V26 agent wave flow (AGENT_PLAN_V26.md §4).

Maps a free-text task description to exactly one wave route:

    research -> build -> verify -> readme -> release -> orchestrator

The router is a pure function: no network, no subprocess, no agent
execution, no file writes, and no randomness. Keyword rules are explicit,
case-insensitive, and word-boundary based; a task that matches keywords of
more than one route (or no route at all) falls back to ``orchestrator`` so
the coordinator decides instead of the router guessing. Inflected forms
(e.g. "tests", "implementing") are not keywords and fall back as well.

Usage:
    python scripts/wave_router.py "fix the corpus runner"
"""
from __future__ import annotations

import re
import sys

ROUTES: tuple[str, ...] = (
    "research",
    "build",
    "verify",
    "readme",
    "release",
    "orchestrator",
)

# Explicit keyword rules (AGENT_PLAN_V26.md wave roles). Matching is
# case-insensitive on whole words only.
_KEYWORDS: dict[str, tuple[str, ...]] = {
    "research": ("research", "web", "sota", "moe"),
    "build": ("build", "code", "fix", "implement"),
    "verify": ("verify", "test", "audit", "kernel"),
    "readme": ("readme", "docs", "documentation"),
    "release": ("release", "version", "tag", "ci"),
    "orchestrator": ("orchestrator", "orchestrate", "coordinator", "coordinate"),
}

_PATTERNS: dict[str, re.Pattern[str]] = {
    route: re.compile(
        r"\b(?:" + "|".join(re.escape(kw) for kw in keywords) + r")\b",
        re.IGNORECASE,
    )
    for route, keywords in _KEYWORDS.items()
}


def route(task: str) -> str:
    """Return the wave route for ``task``: one of ``ROUTES``.

    Exactly one route's keywords must match for that route to be
    returned; zero or multiple matching routes fall back to
    ``orchestrator``. Empty/whitespace tasks also fall back.
    """
    if not isinstance(task, str):
        raise TypeError(f"task must be str, got {type(task).__name__}")
    if not task.strip():
        return "orchestrator"
    matched = [r for r in ROUTES if _PATTERNS[r].search(task)]
    if len(matched) == 1:
        return matched[0]
    return "orchestrator"


def main(argv: list[str] | None = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 1:
        print("usage: python scripts/wave_router.py <task>", file=sys.stderr)
        return 2
    print(route(args[0]))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
