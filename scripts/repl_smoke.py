#!/usr/bin/env python3
"""Smoke-test a real Lean REPL binary through hcsmath.repl_adapter.

Expected: a REPL built against this repo's pinned toolchain series
(leanprover/lean4:v4.37.1; repl upstream has no v4.37.1 commit, latest
4.37.x repl is a82fa1a9e4bbfb669e9d2c36dab876dd0aa68b68, "bump
toolchain to v4.37.0" — same minor series, verified by the packaging
smoke probe).
Discovery follows repl_adapter.find_repl_cmd (HCSMATH_REPL_CMD env,
PATH, or lean/.lake/build/bin/repl). Exit 0 iff the probe ran with
zero errors and zero placeholder proofs. Exploration evidence only -
this never marks anything formally verified.
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from hcsmath.repl_adapter import (  # noqa: E402
    LeanReplSession,
    find_repl_cmd,
    repl_probe,
    repl_probe_file,
)

COMMANDS = [
    "def smokeProbeNat : Nat := 41",
    "theorem smoke_true : True := trivial",
    "example : smokeProbeNat + 1 = 42 := rfl",
]


def main() -> int:
    ev = repl_probe(COMMANDS, timeout_s=120)
    print(ev)
    if not ev["repl_available"]:
        print("REPL smoke: REPL not found (build pinned REPL first)")
        return 1
    if ev["errors"] or ev["sorries"] or ev["responses"] != len(COMMANDS):
        print("REPL smoke: FAILED (errors/sorries/incomplete)")
        return 1
    # Tactic-mode roundtrip (upstream experimental): open a goal at a
    # placeholder proof, then close it with `exact trivial`.
    cmd = find_repl_cmd()
    if not cmd:
        print("REPL smoke: no REPL command found for tactic section")
        return 1
    with LeanReplSession(cmd, timeout_s=120) as s:
        opened = s.command("theorem smoke_tactic_true : True := by sorry")
        sorries = opened.get("sorries") or []
        if not sorries or "proofState" not in sorries[0]:
            print(f"REPL smoke tactic: no proofState in response: {opened}")
            return 1
        after = s.tactic("exact trivial", sorries[0]["proofState"])
    goals = after.get("goals")
    print(f"tactic response: {after}")
    if goals != []:
        print("REPL smoke tactic: FAILED (expected empty goals)")
        return 1
    print("REPL smoke tactic: OK")
    # Optional file-mode section (CI sets HCSMATH_REPL_FILE_SMOKE=1
    # after building this repo's Lean project incl. Mathlib oleans):
    # check a real corpus file through the REPL file protocol.
    import os
    if os.environ.get("HCSMATH_REPL_FILE_SMOKE") == "1":
        ev = repl_probe_file("HCSMath/AmGm.lean", timeout_s=300)
        print(f"file probe: {ev}")
        if (not ev["repl_available"] or ev["sorries"] or ev["errors"]
                or ev.get("tactics", 0) == 0):
            print("REPL smoke file: FAILED")
            return 1
        print("REPL smoke file: OK")
    print("REPL smoke: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
