"""Local LLM proposer (untrusted, no oracle): tactic/counterexample ideas.

Talks to a *local* OpenAI-compatible chat endpoint (Ollama, llama.cpp
server, LM Studio, vLLM, ...) configured by environment:

- ``HCSMATH_LLM_URL``   base URL, default ``http://127.0.0.1:11434``
- ``HCSMATH_LLM_MODEL`` model name, default ``local``

Hard rules (ADR-001, plan V3): loopback hosts only; every response is
labelled ``proposal_unverified`` with ``formally_verified: False``;
unreachable/timing-out endpoints fail closed to an evidence dict.
A proposer's output is input to the kernel/evaluator gates, never a
verdict. Diffusion/image models are not used here (prose only).
"""
from __future__ import annotations

import json
import os
import re
import urllib.error
import urllib.parse
import urllib.request

LOOPBACK_HOSTS = {"127.0.0.1", "localhost", "::1"}
DEFAULT_BASE_URL = "http://127.0.0.1:11434"
DEFAULT_MODEL = "local"

_SYSTEM_TACTICS = (
    "You propose Lean 4 tactic scripts. Output ONLY tactics, one per "
    "line, no explanations, no proof claims. The kernel will judge; "
    "you are an untrusted proposer."
)
_SYSTEM_COUNTER = (
    "You propose counterexample assignments for a bounded Nat statement. "
    "Output ONLY a JSON object mapping variable names to integers, "
    "no explanations. The evaluator will re-check it."
)


def check_loopback_url(base_url: str) -> str:
    parsed = urllib.parse.urlparse(base_url)
    host = (parsed.hostname or "").lower()
    if parsed.scheme not in ("http", "https") or host not in LOOPBACK_HOSTS:
        raise ValueError(
            f"refusing non-loopback proposer endpoint: {base_url!r} "
            "(local-only policy, see docs/PLAN_V3_SOTA_AI_PROOFS_2026-12-15.md)")
    return base_url.rstrip("/")


def _urllib_transport(url: str, payload: dict, timeout_s: float) -> dict:
    # noqa: S310 — url is always validated by check_loopback_url() before
    # reaching here: scheme must be http/https and host must be loopback.
    req = urllib.request.Request(  # noqa: S310
        url, data=json.dumps(payload).encode("utf-8"),
        headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=timeout_s) as resp:  # noqa: S310
        return json.loads(resp.read().decode("utf-8"))


def parse_assignment(text: str) -> dict[str, int] | None:
    """Extract the first JSON object with int values from proposer text."""
    m = re.search(r"\{[^{}]*\}", text or "", re.S)
    if not m:
        return None
    try:
        obj = json.loads(m.group(0))
    except json.JSONDecodeError:
        return None
    if isinstance(obj, dict) and all(
            isinstance(k, str) and isinstance(v, int) for k, v in obj.items()):
        return obj
    return None


def propose(statement: str, mode: str = "tactics", timeout_s: float = 30,
            base_url: str | None = None, model: str | None = None,
            transport=None) -> dict:
    """Ask the local model for tactics or a counterexample assignment.

    Returns an evidence dict; never raises for transport problems
    (fail-closed), but raises ValueError for non-loopback URLs or an
    unknown mode (programmer errors surface loudly)."""
    if mode not in ("tactics", "counterexample"):
        raise ValueError(f"unknown proposer mode {mode!r}")
    base = check_loopback_url(
        base_url or os.environ.get("HCSMATH_LLM_URL", DEFAULT_BASE_URL))
    model_name = model or os.environ.get("HCSMATH_LLM_MODEL", DEFAULT_MODEL)
    system = _SYSTEM_TACTICS if mode == "tactics" else _SYSTEM_COUNTER
    payload = {
        "model": model_name,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": statement},
        ],
        "temperature": 0.2,
        "max_tokens": 300,
    }
    send = transport or _urllib_transport
    ev = {"status": "proposal_unverified", "formally_verified": False,
          "proposer_available": False, "mode": mode, "model": model_name,
          "endpoint": base}
    try:
        resp = send(base + "/v1/chat/completions", payload, float(timeout_s))
    except Exception as e:  # URLError, TimeoutError, ValueError from JSON...
        ev["note"] = f"local proposer unreachable/failed: {type(e).__name__}: {e}"
        return ev
    try:
        text = resp["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        ev["note"] = f"unexpected proposer response shape: {e}"
        return ev
    ev["proposer_available"] = True
    ev["raw"] = text
    if mode == "counterexample":
        ev["assignment"] = parse_assignment(text)
    ev["note"] = ("Untrusted proposer output only. Acceptance requires "
                  "kernel_check/axiom_audit (tactics) or independent "
                  "re-evaluation (counterexample).")
    return ev
