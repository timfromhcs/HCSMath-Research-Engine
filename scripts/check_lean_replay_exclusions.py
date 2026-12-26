#!/usr/bin/env python3
"""Machine-checkable Lean kernel-replay exclusions (Q-V23-13).

The CI lean job replays core oleans through `leanchecker`
(.github/workflows/ci.yml, step "Replay core oleans through leanchecker").
Before that step only a hand-maintained module list was replayed, while the
exclusions lived only in YAML comments - invisible to any machine check and
drift-prone (Wave16/17/18 were never added to the replay list).

This script makes the exclusions machine-checkable and fail-closed:

* the CI replay list is parsed out of the leanchecker step of ci.yml;
* every exclusion is listed in ``lean/replay_exclusions.txt`` as
  ``ModuleName | reason``;
* every module file under ``lean/HCSMath/`` must be either replayed in CI or
  excluded with a non-empty reason - anything unaccounted for is a hard
  failure, never a silent pass;
* every exclusion names an existing module, every replay entry names an
  existing module, and no module is both replayed and excluded.

The script lists the full replay list and all exclusions on stdout.

Usage:
    python scripts/check_lean_replay_exclusions.py [--root .]
Exit 0 = consistent, exit 1 = any problem (fail closed).
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

CI_YML = Path(".github/workflows/ci.yml")
EXCLUSIONS = Path("lean/replay_exclusions.txt")
LEAN_DIR = Path("lean/HCSMath")

MODULE_RE = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
# Literal module list of a `for m in A B C; do` loop (no `$` variables).
FOR_M_RE = re.compile(r"for m in ([A-Za-z0-9_]+(?:\s+[A-Za-z0-9_]+)*); do")
# GitHub Actions steps start with a 6-space indented `- name:`.
STEP_RE = re.compile(r"\n {6}- name:")


def parse_replay_list(ci_text: str) -> tuple[list[str], list[str]]:
    """Extract the leanchecker replay module list from ci.yml text.

    Fail-closed: a missing ci.yml content, a missing leanchecker step, a
    missing or ambiguous `for m in ...; do` list is a problem, never a
    silent pass.
    """
    problems: list[str] = []
    steps = STEP_RE.split(ci_text)
    replay_steps = [s for s in steps if "leanchecker" in s]
    if not replay_steps:
        return [], ["ci.yml: no step mentions 'leanchecker' - replay list unknown"]
    matches: list[str] = []
    for step in replay_steps:
        matches.extend(FOR_M_RE.findall(step))
    if len(matches) != 1:
        return [], [
            f"ci.yml: expected exactly one literal 'for m in ...; do' replay "
            f"list in the leanchecker step, found {len(matches)}"
        ]
    modules = matches[0].split()
    if not modules:
        problems.append("ci.yml: leanchecker replay list is empty")
    return modules, problems


def parse_exclusions(text: str) -> tuple[dict[str, str], list[str]]:
    """Parse `ModuleName | reason` lines; fail-closed on malformed input."""
    exclusions: dict[str, str] = {}
    problems: list[str] = []
    for lineno, raw in enumerate(text.splitlines(), start=1):
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if "|" not in line:
            problems.append(f"exclusions line {lineno}: missing '|' separator: {line!r}")
            continue
        module, reason = line.split("|", 1)
        module, reason = module.strip(), reason.strip()
        if not MODULE_RE.match(module):
            problems.append(f"exclusions line {lineno}: invalid module name: {module!r}")
            continue
        if not reason:
            problems.append(f"exclusions line {lineno}: empty reason for {module}")
            continue
        if module in exclusions:
            problems.append(f"exclusions line {lineno}: duplicate entry for {module}")
            continue
        exclusions[module] = reason
    return exclusions, problems


def collect(root: Path) -> tuple[list[str], dict[str, str], list[str]]:
    """Return (replay_modules, exclusions, problems) for a repository root.

    Fail-closed: any missing or unparseable input yields a problem.
    """
    problems: list[str] = []
    replay: list[str] = []
    exclusions: dict[str, str] = {}

    lean_dir = root / LEAN_DIR
    if not lean_dir.is_dir():
        problems.append(f"missing lean module directory: {LEAN_DIR}")
        inventory: set[str] = set()
    else:
        inventory = {p.stem for p in sorted(lean_dir.glob("*.lean"))}
        if not inventory:
            problems.append(f"no .lean modules found under {LEAN_DIR}")

    ci_path = root / CI_YML
    if not ci_path.is_file():
        problems.append(f"missing CI workflow: {CI_YML}")
    else:
        try:
            ci_text = ci_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            problems.append(f"ci.yml unreadable: {exc}")
        else:
            replay, parse_problems = parse_replay_list(ci_text)
            problems.extend(parse_problems)

    excl_path = root / EXCLUSIONS
    if not excl_path.is_file():
        problems.append(f"missing exclusions file: {EXCLUSIONS}")
    else:
        try:
            excl_text = excl_path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            problems.append(f"exclusions file unreadable: {exc}")
        else:
            exclusions, parse_problems = parse_exclusions(excl_text)
            problems.extend(parse_problems)

    for module in replay:
        if module not in inventory:
            problems.append(f"ci.yml replays unknown module: {module}")
    for module in exclusions:
        if module not in inventory:
            problems.append(f"exclusions list unknown module: {module}")
    for module in sorted(set(replay) & set(exclusions)):
        problems.append(f"module both replayed and excluded: {module}")
    for module in sorted(inventory - set(replay) - set(exclusions)):
        problems.append(
            f"module neither replayed nor excluded (fail closed): {module}"
        )
    return replay, exclusions, problems


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=Path("."),
                        help="repository root (default: current directory)")
    args = parser.parse_args(argv)
    replay, exclusions, problems = collect(args.root)

    print(f"leanchecker replay list ({len(replay)} modules):")
    for module in replay:
        print(f"  replay  {module}")
    print(f"lean replay exclusions ({len(exclusions)} modules):")
    for module in sorted(exclusions):
        print(f"  excluded {module} | {exclusions[module]}")

    if problems:
        for problem in problems:
            print(f"ERROR: {problem}", file=sys.stderr)
        return 1
    print(f"OK: {len(replay)} replayed + {len(exclusions)} excluded modules "
          f"account for the whole lean/HCSMath inventory")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
