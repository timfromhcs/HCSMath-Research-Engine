"""Kernel-check evidence (no oracle): run the real Lean kernel on a
candidate source in an isolated temp file and report *evidence only*.

This module never returns ``formally_verified=True``. A clean kernel run
plus a clean axiom audit are necessary inputs to recording that status,
but the status itself is set only through ``db.TheoremDB``'s hash guard
(see plan docs/PLAN_GUI_UI_UX_API_MCP_PROVER_2026-12-15.md §6-7).
Missing Lean, timeouts and parse failures all fail closed to
``pending_verification`` with the reason recorded.
"""
from __future__ import annotations

import hashlib
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from .audit import audit_lean_source
from .subprocess_utils import spawn_kwargs

STANDARD_AXIOMS = ("propext", "Classical.choice", "Quot.sound")
MAX_TIMEOUT_S = 600


def find_lean(lean_cmd: list[str] | None = None) -> list[str] | None:
    """Return the command prefix used to invoke Lean, or None."""
    if lean_cmd:
        return list(lean_cmd)
    exe = shutil.which("lean")
    if exe:
        return [exe]
    elan_bin = Path.home() / ".elan" / "bin"
    for name in ("lean", "lean.exe"):
        cand = elan_bin / name
        if cand.is_file():
            return [str(cand)]
    return None


def _run_lean(source: str, timeout_s: float, lean_cmd: list[str] | None) -> dict:
    cmd_prefix = find_lean(lean_cmd)
    base = {
        "source_sha256": hashlib.sha256(source.encode("utf-8")).hexdigest(),
        "formally_verified": False,
        "status": "pending_verification",
    }
    audit = audit_lean_source(source)
    base["audit_ok"] = audit.ok
    base["audit_findings"] = [
        {"kind": f.kind, "line": f.line, "severity": f.severity}
        for f in audit.findings
    ]
    if cmd_prefix is None:
        base.update({"kernel_available": False, "kernel_exit_code": None,
                     "note": "lean executable not found on this machine; "
                             "run in CI or a Lean-equipped environment"})
        return base
    timeout_s = max(1.0, min(float(timeout_s), float(MAX_TIMEOUT_S)))
    with tempfile.TemporaryDirectory(prefix="hcsmath-kernel-") as td:
        path = Path(td) / "Candidate.lean"
        path.write_text(source, encoding="utf-8")
        try:
            proc = subprocess.run(
                [*cmd_prefix, str(path)], capture_output=True, text=True,
                encoding="utf-8", errors="replace",
                **spawn_kwargs(memory_mb=None, timeout_s=timeout_s)
            )  # wall-clock timeout + sanitized env; no RLIMIT_AS on POSIX
               # (the 4 GiB address-space cap killed valid Lean runs in CI,
               # same REPL CI lesson as repl_adapter.py)
        except subprocess.TimeoutExpired:
            base.update({"kernel_available": True, "kernel_exit_code": None,
                         "timeout_s": timeout_s,
                         "note": f"lean timed out after {timeout_s}s; no verdict"})
            return base
        except OSError as e:
            base.update({"kernel_available": False, "kernel_exit_code": None,
                         "note": f"could not launch lean: {e}"})
            return base
    out = (proc.stdout or "") + (proc.stderr or "")
    uses_sorry = ("declaration uses 'sorry'" in out or "sorryAx" in out)
    base.update({
        "kernel_available": True,
        "kernel_exit_code": proc.returncode,
        "kernel_output_tail": out[-2000:],
        "kernel_uses_sorry": uses_sorry,
        "candidate_ok": proc.returncode == 0 and audit.ok and not uses_sorry,
        "note": "Kernel/audit evidence only. formally_verified is recorded "
                "only via TheoremDB hash guard after reviewer audit.",
    })
    return base


def kernel_check(source: str, timeout_s: float = 60,
                 lean_cmd: list[str] | None = None) -> dict:
    """Kernel-check one candidate Lean source; evidence, never a verdict."""
    if not isinstance(source, str) or not source.strip():
        raise ValueError("source must be a non-empty string")
    return _run_lean(source, timeout_s, lean_cmd)


_AXIOM_LINE = re.compile(r"'([^']+)' depends on axioms: \[([^\]]*)\]")
_AXIOM_NONE = re.compile(r"'([^']+)' does not depend on any axioms")


def parse_axiom_output(text: str) -> dict[str, list[str]]:
    """Parse `#print axioms` output into {theorem: [axioms]}."""
    out: dict[str, list[str]] = {}
    for m in _AXIOM_NONE.finditer(text):
        out[m.group(1)] = []
    for m in _AXIOM_LINE.finditer(text):
        axioms = [a.strip() for a in m.group(2).split(",") if a.strip()]
        out[m.group(1)] = axioms
    return out


def axiom_audit(source: str, theorem_name: str, timeout_s: float = 60,
                lean_cmd: list[str] | None = None) -> dict:
    """Append `#print axioms <name>` and parse Lean's own axiom report."""
    if not re.fullmatch(r"[A-Za-z_][A-Za-z0-9_.']*", theorem_name):
        raise ValueError(f"invalid theorem name: {theorem_name!r}")
    augmented = source.rstrip() + f"\n#print axioms {theorem_name}\n"
    ev = _run_lean(augmented, timeout_s, lean_cmd)
    axioms = parse_axiom_output(ev.get("kernel_output_tail", ""))
    ev["theorem"] = theorem_name
    ev["axioms"] = axioms.get(theorem_name)
    deps = ev["axioms"]
    ev["axioms_clean"] = (
        deps is not None
        and "sorryAx" not in deps
        and set(deps) <= set(STANDARD_AXIOMS)
    )
    ev["candidate_ok"] = bool(ev.get("candidate_ok") and ev["axioms_clean"])
    return ev
