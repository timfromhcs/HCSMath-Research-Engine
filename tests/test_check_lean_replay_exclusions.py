"""Tests for scripts/check_lean_replay_exclusions.py (Q-V23-13).

The check is fail-closed: every module under lean/HCSMath/ must be either
replayed in the CI leanchecker step or excluded with a reason in
lean/replay_exclusions.txt. The real repository must stay consistent.
"""

from __future__ import annotations

import contextlib
import io
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_lean_replay_exclusions as cle  # noqa: E402

CI_TEMPLATE = """\
name: CI
on: push
jobs:
  lean:
    runs-on: ubuntu-latest
    steps:
      - name: Build corpus sequentially (memory-bounded)
        working-directory: lean
        run: |
          MODULES=$(sed -n 's/^import HCSMath\\.\\([A-Za-z0-9_.]*\\)$/\\1/p' HCSMath.lean)
          for m in $MODULES; do
            lake build "HCSMath.$m"
          done
      - name: Replay core oleans through leanchecker (toolchain kernel replay)
        working-directory: lean
        run: |
          for m in {replay}; do
            echo "leanchecker HCSMath.$m"
            lake env leanchecker "HCSMath.$m"
          done
"""


def make_repo(tmp: Path, modules: list[str], replay: str = "Basic Wave5",
              exclusions: str = "Heavy | segfaults the runner (exit 139)",
              ci: str | None = None, write_exclusions: bool = True) -> Path:
    """Build a minimal repository fixture with the given module inventory."""
    lean = tmp / "lean" / "HCSMath"
    lean.mkdir(parents=True)
    for module in modules:
        (lean / f"{module}.lean").write_text("-- fixture\n", encoding="utf-8")
    wf = tmp / ".github" / "workflows"
    wf.mkdir(parents=True)
    (wf / "ci.yml").write_text(
        ci if ci is not None else CI_TEMPLATE.format(replay=replay),
        encoding="utf-8")
    if write_exclusions:
        (tmp / "lean" / "replay_exclusions.txt").write_text(
            exclusions + "\n", encoding="utf-8")
    return tmp


class ParseReplayList(unittest.TestCase):
    def test_extracts_literal_list(self) -> None:
        modules, problems = cle.parse_replay_list(CI_TEMPLATE.format(replay="Basic Wave5"))
        self.assertEqual(["Basic", "Wave5"], modules)
        self.assertEqual([], problems)

    def test_ignores_variable_module_loop(self) -> None:
        # The build step loops over $MODULES; only the literal leanchecker
        # list may be parsed.
        modules, problems = cle.parse_replay_list(CI_TEMPLATE.format(replay="Basic"))
        self.assertEqual(["Basic"], modules)
        self.assertEqual([], problems)

    def test_missing_leanchecker_step_fails(self) -> None:
        ci = CI_TEMPLATE.format(replay="Basic")
        ci = ci.replace("leanchecker", "kernel-replay").replace(
            "Replay core oleans through kernel-replay (toolchain kernel replay)",
            "Some other step")
        self.assertNotIn("leanchecker", ci)
        modules, problems = cle.parse_replay_list(ci)
        self.assertEqual([], modules)
        self.assertTrue(any("leanchecker" in p for p in problems), problems)

    def test_missing_for_loop_fails(self) -> None:
        ci = CI_TEMPLATE.format(replay="Basic").replace(
            "for m in Basic; do", "lake env leanchecker HCSMath.Basic")
        modules, problems = cle.parse_replay_list(ci)
        self.assertEqual([], modules)
        self.assertTrue(any("for m in" in p for p in problems), problems)

    def test_ambiguous_multiple_lists_fail(self) -> None:
        ci = CI_TEMPLATE.format(replay="Basic") + CI_TEMPLATE.format(replay="Wave5")
        modules, problems = cle.parse_replay_list(ci)
        self.assertEqual([], modules)
        self.assertTrue(any("exactly one" in p for p in problems), problems)


class ParseExclusions(unittest.TestCase):
    def test_parses_module_and_reason(self) -> None:
        exclusions, problems = cle.parse_exclusions("Heavy | segfaults (exit 139)\n")
        self.assertEqual({"Heavy": "segfaults (exit 139)"}, exclusions)
        self.assertEqual([], problems)

    def test_comments_and_blanks_ignored(self) -> None:
        text = "# header\n\nHeavy | reason\n  # indented comment\n"
        exclusions, problems = cle.parse_exclusions(text)
        self.assertEqual({"Heavy": "reason"}, exclusions)
        self.assertEqual([], problems)

    def test_reason_may_contain_pipe(self) -> None:
        exclusions, problems = cle.parse_exclusions("Heavy | a | b\n")
        self.assertEqual({"Heavy": "a | b"}, exclusions)
        self.assertEqual([], problems)

    def test_missing_reason_fails(self) -> None:
        _, problems = cle.parse_exclusions("Heavy |\n")
        self.assertTrue(any("empty reason" in p for p in problems), problems)

    def test_missing_separator_fails(self) -> None:
        _, problems = cle.parse_exclusions("Heavy segfaults\n")
        self.assertTrue(any("missing '|'" in p for p in problems), problems)

    def test_invalid_module_name_fails(self) -> None:
        _, problems = cle.parse_exclusions("9lives | reason\n")
        self.assertTrue(any("invalid module name" in p for p in problems), problems)

    def test_duplicate_module_fails(self) -> None:
        _, problems = cle.parse_exclusions("Heavy | a\nHeavy | b\n")
        self.assertTrue(any("duplicate" in p for p in problems), problems)


class CheckRepo(unittest.TestCase):
    def test_consistent_repo_passes(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"])
            replay, exclusions, problems = cle.collect(root)
            self.assertEqual(["Basic", "Wave5"], replay)
            self.assertEqual({"Heavy": "segfaults the runner (exit 139)"}, exclusions)
            self.assertEqual([], problems)

    def test_unaccounted_module_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy", "NewModule"])
            _, _, problems = cle.collect(root)
            self.assertTrue(any("NewModule" in p and "fail closed" in p
                                for p in problems), problems)

    def test_exclusion_of_unknown_module_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"],
                             exclusions="Heavy | x\nGhost | y")
            _, _, problems = cle.collect(root)
            self.assertTrue(any("unknown module: Ghost" in p for p in problems), problems)

    def test_replay_of_unknown_module_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"],
                             replay="Basic Wave5 Ghost")
            _, _, problems = cle.collect(root)
            self.assertTrue(any("replays unknown module: Ghost" in p
                                for p in problems), problems)

    def test_both_replayed_and_excluded_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"],
                             replay="Basic Wave5 Heavy",
                             exclusions="Heavy | segfaults")
            _, _, problems = cle.collect(root)
            self.assertTrue(any("both replayed and excluded: Heavy" in p
                                for p in problems), problems)

    def test_missing_exclusions_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"],
                             write_exclusions=False)
            _, _, problems = cle.collect(root)
            self.assertTrue(any("missing exclusions file" in p for p in problems),
                            problems)
            self.assertTrue(any("fail closed" in p for p in problems), problems)

    def test_missing_ci_yml_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"])
            (root / ".github" / "workflows" / "ci.yml").unlink()
            _, _, problems = cle.collect(root)
            self.assertTrue(any("missing CI workflow" in p for p in problems), problems)

    def test_missing_lean_directory_fails(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = Path(d)
            (root / ".github" / "workflows").mkdir(parents=True)
            (root / ".github" / "workflows" / "ci.yml").write_text(
                CI_TEMPLATE.format(replay="Basic"), encoding="utf-8")
            (root / "lean").mkdir()
            (root / "lean" / "replay_exclusions.txt").write_text(
                "Heavy | x\n", encoding="utf-8")
            _, _, problems = cle.collect(root)
            self.assertTrue(any("missing lean module directory" in p
                                for p in problems), problems)

    def test_main_lists_all_exclusions_and_fails_closed(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy", "NewModule"])
            out, err = io.StringIO(), io.StringIO()
            with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
                code = cle.main(["--root", str(root)])
            self.assertEqual(1, code)
            self.assertIn("Heavy | segfaults the runner (exit 139)", out.getvalue())
            self.assertIn("NewModule", err.getvalue())

    def test_main_consistent_repo_exits_zero(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_repo(Path(d), ["Basic", "Wave5", "Heavy"])
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                code = cle.main(["--root", str(root)])
            self.assertEqual(0, code)
            self.assertIn("replay  Basic", out.getvalue())
            self.assertIn("excluded Heavy |", out.getvalue())


class RealRepo(unittest.TestCase):
    def test_real_repo_is_consistent(self) -> None:
        replay, exclusions, problems = cle.collect(ROOT)
        self.assertEqual([], problems)
        self.assertIn("Erdos406", replay)
        self.assertIn("Wave15", replay)
        self.assertNotIn("Wave16", replay)
        self.assertIn("Wave16", exclusions)
        self.assertIn("Sidon", exclusions)
        self.assertIn("AxiomAudit", exclusions)

    def test_real_repo_main_lists_every_exclusion(self) -> None:
        _, exclusions, problems = cle.collect(ROOT)
        self.assertEqual([], problems)
        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            code = cle.main(["--root", str(ROOT)])
        self.assertEqual(0, code)
        for module, reason in exclusions.items():
            self.assertIn(f"{module} | {reason}", out.getvalue())


if __name__ == "__main__":
    unittest.main()
