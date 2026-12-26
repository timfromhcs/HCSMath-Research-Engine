"""Real-Lean kernel check for the bounded proof loop (plan V12 8.3, Q-V12-16b).

The loop (``hcsmath.runner``) takes an injected ``kernel_check`` callable. This
module provides the production one:

* the candidate file is ``<statement> := by\n  <proof detail>`` written to a
  **temporary directory** (never into ``lean/``);
* ``sorry``/``admit``/``native_decide`` in the proposed detail are refused
  *before* Lean runs (fail closed, G1/G16);
* ``lean`` is executed with a timeout and without network access;
* only exit code 0 counts as acceptance — no output parsing heuristics.

If Lean is not installed, ``make_lean_checker`` still returns a checker that
refuses everything and records why, so the loop cannot silently "succeed".
"""
from __future__ import annotations

import shutil
import subprocess
import tempfile
from collections.abc import Callable
from pathlib import Path

from .runner import StrategyResult, Target
from .subprocess_utils import spawn_kwargs

FORBIDDEN_TOKENS = ("sorry", "admit", "native_decide", "axiom ")


def candidate_source(target: Target, result: StrategyResult) -> str:
    """Build the Lean file text for a proposal (statement + proof body)."""
    detail = (result.detail or "").strip()
    if not detail:
        raise ValueError("strategy produced no proof detail to check")
    lines = [target.command.rstrip(), "  := by"]
    lines.extend("  " + line for line in detail.splitlines())
    return "\n".join(lines) + "\n"


def check_forbidden(source: str) -> list[str]:
    hits = []
    lowered = source.lower()
    for token in FORBIDDEN_TOKENS:
        if token in lowered:
            hits.append(token.strip())
    return hits


def make_lean_checker(
    lean_bin: str | None = None,
    timeout_s: int = 120,
    extra_preamble: str = "",
    lake_project: str | Path | None = None,
) -> Callable[[Target, StrategyResult], bool]:
    """Return a kernel-check callable usable as ``run_loop(..., kernel_check=...)``.

    ``lake_project`` switches to ``lake env lean`` inside that project, which is
    the production path: it uses the *pinned* toolchain and the project's
    Mathlib oleans instead of whatever ``lean`` happens to be first on PATH.
    """
    binary = lean_bin or shutil.which("lean")
    project = Path(lake_project).resolve() if lake_project else None
    if project is not None:
        binary = shutil.which("lake")

    def _check(target: Target, result: StrategyResult) -> bool:
        if not binary:
            return False  # no Lean: nothing can be accepted
        try:
            source = candidate_source(target, result)
        except ValueError:
            return False
        if check_forbidden(source):
            return False
        with tempfile.TemporaryDirectory(prefix="hcsmath_loop_") as tmp:
            path = Path(tmp) / "Candidate.lean"
            path.write_text(extra_preamble + source, encoding="utf-8")
            if project is not None:
                cmd = [binary, "env", "lean", str(path)]
                cwd = str(project)
            else:
                cmd = [binary, str(path)]
                cwd = tmp
            try:
                # No RLIMIT_AS for Lean on POSIX: the 4 GiB address-space cap
                # killed valid Lean runs in CI (same REPL CI lesson as
                # repl_adapter.py). Wall-clock timeout + sanitized env remain;
                # the lake-project path also loads oleans via mmap.
                sandbox = spawn_kwargs(
                    memory_mb=None,
                    timeout_s=timeout_s,
                )
                proc = subprocess.run(
                    cmd, capture_output=True, text=True, cwd=cwd, **sandbox,
                )
            except (OSError, subprocess.TimeoutExpired):
                return False
            return proc.returncode == 0

    return _check
