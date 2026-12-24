#!/usr/bin/env python3
"""README freshness/currency gate (standing rule: README checked before every push).

``scripts/self_audit.py`` already compares the two shields.io badges and the
``web/data.json`` totals against a live recount. This focused companion
closes the remaining README currency gaps with the standard library only:

* badges — every ``Tests-N...collected`` and ``...declarations-N-blueviolet``
  badge in README.md must exist and every match must equal the live recount;
* corpus counts — every prose ``N Lean declarations`` / ``N (Python) test
  methods`` mention in README.md (badge alt texts included) must equal the
  live recount;
* generated data — ``web/data.json`` must parse, its ``theorems_total`` /
  ``test_methods`` must equal the live recount, its ``version`` must equal
  the ``VERSION`` file, and its honesty note must still state that the data
  is not a Lean kernel verdict;
* honesty strings — the required honesty/disclaimer strings below must be
  present verbatim in README.md (whitespace-normalized, so Markdown line
  wraps do not cause false positives).

The live recount reuses ``self_audit.count_theorems`` / ``count_tests``, the
same functions the badge audit and ``scripts/make_readme_graphics.py``
rely on, so this check cannot drift from the repo's counting convention.
Unreadable or missing corpus/test files fail closed instead of
silently undercounting.

Exit codes: 0 = README fresh, 1 = drift found, 2 = usage error.

Usage: python scripts/check_readme_freshness.py [--root DIR]
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from self_audit import count_tests, count_theorems  # noqa: E402

# shields.io badge URLs; a space may be encoded as %20 or kept as '-'.
TEST_BADGE_RE = re.compile(r"Tests-(\d+)(?:%20|-)collected")
DECL_BADGE_RE = re.compile(r"declarations-(\d+)-blueviolet")
# Prose corpus counts (\s+ between words tolerates Markdown line wraps).
# Badge alt texts ("520 Lean declarations", "644 test methods") match these
# too: every occurrence must agree with the live recount.
DECL_PROSE_RE = re.compile(r"(\d+)\s+Lean\s+declarations")
TEST_PROSE_RE = re.compile(r"(\d+)\s+(?:Python\s+)?test\s+methods")

# Required honesty strings (exact, case-sensitive, checked on
# whitespace-normalized README text). Each backs a hard rule or gate;
# removing or rewording one silently weakens the README honesty contract.
REQUIRED_HONESTY_STRINGS = [
    # AGENTS.md rules 2/4: no invented prize claims, no prize submissions.
    "0 claimed solved",
    "No prize submissions are made",
    # AGENTS.md rule 4: no external publishing (PyPI) yet.
    "no PyPI release yet",
    # Plan G16 prover honesty: a bounded search is evidence, not a proof.
    "evidence, not proof",
    # AGENTS.md conventions: only kernel-checked proofs are formally_verified.
    "kernel-checked",
    "formally_verified",
    # GUI honesty: the loopback cockpit must never be exposed publicly.
    "Never expose as a public service",
    # Web honesty: the static explorer has no Lean kernel.
    "no Lean kernel",
]

# Honesty note required inside the generated web/data.json.
DATA_NOTE_HONESTY = "Not a Lean kernel verdict"

_WS_RE = re.compile(r"\s+")


def _check_counts(text: str, pattern: re.Pattern, expected: int, label: str,
                  failures: list[str]) -> None:
    """Fail closed: at least one match required, every match == expected."""
    matches = [int(m) for m in pattern.findall(text)]
    if not matches:
        failures.append(f"README.md: no {label} found")
    elif any(m != expected for m in matches):
        failures.append(
            f"README.md: {label} {matches} != live recount {expected}")


def check(root: Path) -> list[str]:
    """Return the list of README freshness failures for the repo at root."""
    root = Path(root)
    failures: list[str] = []

    lean_files = sorted((root / "lean" / "HCSMath").glob("*.lean"))
    if not lean_files:
        failures.append("no lean/HCSMath/*.lean files found (corpus missing?)")
    for f in lean_files:
        try:
            f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            failures.append(f"unreadable Lean source {f.name}: {exc}")
    if not sorted((root / "tests").glob("test_*.py")):
        failures.append("no tests/test_*.py files found")

    count_issues: list[str] = []
    theorems = count_theorems(root)
    tests = count_tests(root, count_issues)
    failures.extend(count_issues)

    try:
        readme = (root / "README.md").read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError) as exc:
        return failures + [f"README.md unreadable: {exc}"]

    _check_counts(readme, TEST_BADGE_RE, tests, "test badge", failures)
    _check_counts(readme, DECL_BADGE_RE, theorems, "declaration badge", failures)
    _check_counts(readme, DECL_PROSE_RE, theorems,
                  "corpus declaration count", failures)
    _check_counts(readme, TEST_PROSE_RE, tests, "corpus test count", failures)

    flat = _WS_RE.sub(" ", readme)
    for needle in REQUIRED_HONESTY_STRINGS:
        if needle not in flat:
            failures.append(
                f"README.md: required honesty string missing: {needle!r}")

    try:
        version = (root / "VERSION").read_text(encoding="utf-8").strip()
    except (OSError, UnicodeDecodeError) as exc:
        failures.append(f"VERSION unreadable: {exc}")
        version = ""

    try:
        data = json.loads(
            (root / "web" / "data.json").read_text(encoding="utf-8"))
    except (OSError, UnicodeDecodeError, json.JSONDecodeError) as exc:
        failures.append(f"web/data.json unreadable/invalid: {exc}")
        return failures
    if data.get("theorems_total") != theorems:
        failures.append(
            f"web/data.json theorems_total={data.get('theorems_total')!r}"
            f" != live {theorems}")
    if data.get("test_methods") != tests:
        failures.append(
            f"web/data.json test_methods={data.get('test_methods')!r}"
            f" != live {tests}")
    if version and data.get("version") != version:
        failures.append(
            f"web/data.json version={data.get('version')!r}"
            f" != VERSION {version!r}")
    if DATA_NOTE_HONESTY not in str(data.get("note", "")):
        failures.append(
            f"web/data.json note must contain {DATA_NOTE_HONESTY!r}")

    return failures


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args(argv)
    failures = check(args.root.resolve())
    if failures:
        print("readme-freshness: STALE")
        for f in failures:
            print(f"  - {f}")
        return 1
    print("readme-freshness: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
