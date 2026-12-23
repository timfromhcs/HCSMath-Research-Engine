"""Adapter for the official Lean 4 REPL (leanprover-community/repl).

Prototype behind the same no-oracle discipline as `kernel.py`:
the REPL *proposes* (explores commands/tactics, reports goal states
and placeholder proofs); acceptance still requires the clean kernel
run + axiom audit in `kernel.py`. This module never returns
``formally_verified=True``.

Protocol (upstream README, checked 2026-12-15): JSON on stdin/stdout,
commands separated by blank lines. Command mode sends declarations
``{"cmd": ..., "env": <previous env id>}``; responses carry ``env``,
``messages`` and ``sorries`` (with goal states). Tactic mode is
experimental upstream (completed proof states cannot yet be turned
back into environments), so this adapter exposes it only as an
exploration primitive, clearly labelled.

Discovery is deliberately conservative: explicit env override,
a `repl` binary on PATH, or a prebuilt binary under
`lean/.lake/build/bin/`. It does NOT fall back to `lake exe repl`
(which would trigger builds/downloads as a side effect of a probe).
"""
from __future__ import annotations

import json
import os
import queue
import shlex
import shutil
import subprocess
import threading
import time
from pathlib import Path

from .subprocess_utils import sanitized_env


class ReplError(RuntimeError):
    pass


def lean_dir(root: str | Path | None = None) -> Path:
    root = Path(root) if root else Path(__file__).resolve().parents[2]
    return root / "lean"


def find_repl_cmd(root: str | Path | None = None) -> list[str] | None:
    """Locate a runnable REPL command prefix, or None (fail closed)."""
    override = os.environ.get("HCSMATH_REPL_CMD")
    if override:
        return shlex.split(override)
    exe = shutil.which("repl")
    if exe:
        return [exe]
    bindir = lean_dir(root) / ".lake" / "build" / "bin"
    for name in ("repl", "repl.exe"):
        cand = bindir / name
        if cand.is_file():
            return [str(cand)]
    return None


def encode_command(payload: dict) -> str:
    """One REPL command on the wire: JSON plus blank-line separator."""
    return json.dumps(payload) + "\n\n"


def parse_responses(lines) -> list[dict]:
    """Parse every complete JSON object from an iterable of text lines."""
    out: list[dict] = []
    buf = ""
    for line in lines:
        buf += line
        text = buf.strip()
        if not text:
            buf = ""
            continue
        try:
            parsed = json.loads(text)
        except json.JSONDecodeError:
            continue  # partial object: keep accumulating
        if not isinstance(parsed, dict):
            raise ReplError(
                f"REPL response is not a JSON object: {type(parsed).__name__}")
        out.append(parsed)
        buf = ""
    if buf.strip():
        raise ReplError(f"trailing unparseable REPL output: {buf.strip()[:200]!r}")
    return out


class LeanReplSession:
    """One REPL subprocess with timeout-bounded request/response."""

    def __init__(self, cmd: list[str] | None = None,
                 cwd: str | Path | None = None, timeout_s: float = 60,
                 root: str | Path | None = None):
        # Auditor A11-4: validate type+range BEFORE resolving/spawning.
        if isinstance(timeout_s, bool) or not isinstance(timeout_s, (int, float)):
            raise ReplError(f"invalid REPL timeout: {timeout_s!r}")
        _t = float(timeout_s)
        if not (0 < _t <= 3600):
            raise ReplError(f"invalid REPL timeout: {timeout_s!r}")
        self.timeout_s = _t
        self.cmd = cmd or find_repl_cmd(root)
        if not self.cmd:
            raise ReplError(
                "lean REPL not found (build leanprover-community/repl "
                "against this toolchain or set HCSMATH_REPL_CMD)")
        self._proc = subprocess.Popen(
            self.cmd, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
            stderr=subprocess.PIPE, text=True, errors="replace",
            cwd=str(cwd) if cwd else None,
            # Q-V17-43 / SHWTY re-audit: NO RLIMIT_AS for the REPL.
            # The REPL loads Mathlib oleans via mmap, which counts toward
            # address space; 4 GiB RLIMIT_AS killed it after ~14s in CI
            # (run 51399792970). Wall-clock timeout still applies per-command.
            env=sanitized_env())
        # ~10MB in flight, aligned with send()'s response cap (auditor A5-4).
        self._lines: queue.Queue[str | None] = queue.Queue(maxsize=160)
        self._reader = threading.Thread(target=self._pump, daemon=True)
        self._reader.start()
        # Drain stderr continuously (bounded ring) so a chatty REPL
        # can never deadlock on a full pipe; kept for diagnostics.
        from collections import deque
        self.stderr_tail: deque[str] = deque(maxlen=50)
        self._err_reader = threading.Thread(target=self._pump_err, daemon=True)
        self._err_reader.start()
        self.env: int | None = None
        # After a timeout the late response would be misread as the
        # next command's answer (classic LSP desync). The session is
        # therefore marked broken and refuses further sends; callers
        # must start a fresh session. (Helper auditor finding via the
        # proof-finder packet: timeout-desync + stderr handling.)
        self._broken = False

    def _pump(self) -> None:
        # Chunked reads (auditor R-R2): a newline-less flood must not be
        # buffered whole before send()'s size cap can apply. send()
        # accumulates chunks until the JSON object parses.
        assert self._proc.stdout is not None
        try:
            while True:
                chunk = self._proc.stdout.readline(65536)
                if not chunk:
                    break
                self._lines.put(chunk)
        except Exception:
            pass
        # EOF sentinel must not block forever on a full queue after the
        # session was marked broken (auditor A5-4): retry briefly, then
        # drop - the send side has already failed closed by then.
        for _ in range(20):
            try:
                self._lines.put(None, timeout=0.25)
                break
            except queue.Full:
                if self._broken:
                    break

    def _pump_err(self) -> None:
        assert self._proc.stderr is not None
        try:
            while True:
                chunk = self._proc.stderr.readline(4096)
                if not chunk:
                    break
                self.stderr_tail.append(chunk.rstrip("\n")[:4096])
        except Exception:
            pass

    def send(self, payload: dict, timeout_s: float | None = None) -> dict:
        """Send one command, return its parsed JSON response."""
        if self._broken:
            raise ReplError(
                "REPL session desynced after an earlier timeout; "
                "start a fresh session instead of reusing this one")
        assert self._proc.stdin is not None
        if timeout_s is not None and (isinstance(timeout_s, bool)
                                      or not isinstance(timeout_s, (int, float))):
            raise ReplError(f"invalid REPL timeout: {timeout_s!r}")
        timeout = self.timeout_s if timeout_s is None else float(timeout_s)
        if not (0 < timeout <= 3600):
            # Auditor A5-4: NaN/<=0/inf timeouts would disable the deadline.
            raise ReplError(f"invalid REPL timeout: {timeout!r}")
        wire = encode_command(payload)
        if len(wire) > 1_000_000:
            self._broken = True
            raise ReplError("REPL payload exceeds 1MB cap; refusing write")
        try:
            self._proc.stdin.write(wire)
            self._proc.stdin.flush()
        except (BrokenPipeError, OSError) as e:
            # Auditor R-R1: a partial write desyncs the wire - fail closed.
            self._broken = True
            raise ReplError(f"REPL stdin closed: {e}") from e
        except BaseException:
            # Auditor R3-1: ValueError (closed stdin) / KeyboardInterrupt
            # during a partial write can also desync - mark broken, reraise.
            self._broken = True
            raise
        buf = ""
        # Total deadline across all lines (auditor R1: a slow-dripping
        # REPL must not reset the timeout per line).
        end = time.monotonic() + timeout
        while True:
            remaining = end - time.monotonic()
            if remaining <= 0:
                self._broken = True
                raise ReplError(
                    f"REPL timeout after {timeout}s awaiting response")
            try:
                item = self._lines.get(timeout=remaining)
            except queue.Empty as e:
                self._broken = True
                raise ReplError(
                    f"REPL timeout after {timeout}s awaiting response") from e
            if item is None:
                self._broken = True
                raise ReplError("REPL stdout closed (process exited?)")
            buf += item
            if len(buf) > 10_000_000:
                self._broken = True
                raise ReplError("REPL response exceeded 10MB cap")
            if time.monotonic() > end:
                # Auditor A11-3: re-checked before each parse so quadratic
                # re-parsing cannot silently overrun the total deadline.
                self._broken = True
                raise ReplError(
                    f"REPL timeout after {timeout}s awaiting response")
            try:
                resp = json.loads(buf.strip())
            except json.JSONDecodeError:
                continue
            if not isinstance(resp, dict):
                # Auditor R2: a non-object JSON reply (e.g. "123") used to
                # crash with AttributeError and leave the session usable,
                # desyncing the next command. Fail closed instead.
                self._broken = True
                raise ReplError(
                    f"REPL response is not a JSON object: {type(resp).__name__}")
            if type(resp.get("env")) is int:
                self.env = resp["env"]
            return resp

    def command(self, cmd: str, env: int | None = None) -> dict:
        payload: dict[str, object] = {"cmd": cmd}
        use_env = self.env if env is None else env
        if use_env is not None:
            payload["env"] = use_env
        return self.send(payload)

    def tactic(self, tactic: str, proof_state: int) -> dict:
        """Experimental tactic mode (exploration only, see module doc)."""
        return self.send({"tactic": tactic, "proofState": proof_state})

    def check_file(self, path: str, all_tactics: bool = True) -> dict:
        """File mode: REPL reads a whole file relative to its cwd."""
        return self.send({"path": path, "allTactics": all_tactics})

    def close(self) -> None:
        try:
            if self._proc.stdin:
                self._proc.stdin.close()
            self._proc.wait(timeout=5)
        except Exception:
            self._proc.kill()
            try:
                self._proc.wait(timeout=5)  # auditor A5-5: reap after kill
            except Exception:
                pass
        for stream in (self._proc.stdout, self._proc.stderr):
            try:
                if stream:
                    stream.close()
            except Exception:
                pass

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        self.close()
        return False


def repl_probe(commands: list[str], timeout_s: float = 60,
               repl_cmd: list[str] | None = None,
               root: str | Path | None = None) -> dict:
    """Run commands in command mode; evidence dict, never a verdict."""
    cmd = repl_cmd or find_repl_cmd(root)
    if not cmd:
        return {"status": "pending_verification", "formally_verified": False,
                "repl_available": False,
                "note": "lean REPL not found; build it against this "
                        "toolchain or set HCSMATH_REPL_CMD"}
    responses = []
    with LeanReplSession(cmd, cwd=lean_dir(root), timeout_s=timeout_s) as s:
        for c in commands:
            responses.append(s.command(c))
    sorries = [so for r in responses for so in (r.get("sorries") or [])]
    return _summarize(responses, sorries)


def _summarize(responses: list[dict], sorries: list) -> dict:
    errors = [m for r in responses for m in (r.get("messages") or [])
              if isinstance(m, dict) and m.get("severity") == "error"]
    return {"status": "pending_verification", "formally_verified": False,
            "repl_available": True, "responses": len(responses),
            "sorries": len(sorries), "errors": len(errors),
            "final_env": responses[-1].get("env") if responses else None,
            "note": "REPL exploration evidence only; acceptance requires "
                    "kernel_check + axiom_audit in kernel.py"}


def repl_probe_file(path: str, timeout_s: float = 300,
                    repl_cmd: list[str] | None = None,
                    root: str | Path | None = None) -> dict:
    """Check one file via REPL file mode; evidence dict, never a verdict.

    ``path`` is relative to the Lean project dir (cwd of the session).
    The count of executed tactics is reported when the REPL returns
    them (allTactics mode)."""
    cmd = repl_cmd or find_repl_cmd(root)
    if not cmd:
        return {"status": "pending_verification", "formally_verified": False,
                "repl_available": False, "path": path,
                "note": "lean REPL not found; build it against this "
                        "toolchain or set HCSMATH_REPL_CMD"}
    with LeanReplSession(cmd, cwd=lean_dir(root), timeout_s=timeout_s) as s:
        resp = s.check_file(path)
    ev = _summarize([resp], resp.get("sorries", []))
    ev["path"] = path
    ev["tactics"] = len(resp.get("tactics", []))
    return ev
