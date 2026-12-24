"""Read-only tool dispatcher for the browser demo (web/demo.js, web/smoke.mjs).

Single source of truth for the agent-usable read-only tools of the static
Vercel demo. Every tool is read-only: it parses, hashes, audits or runs a
bounded counterexample search over a statement. There is no Lean kernel in
the browser — every result carries ``formally_verified: False`` and is
**NOT a proof**. Kernel-checked results require the local EXE
(``HCSMath.exe``) or ``python -m hcsmath serve``.

Loaded into Pyodide by web/demo.js (fetch) and by web/smoke.mjs (filesystem),
so both always execute the same code.
"""
from __future__ import annotations

import json

from hcsmath.translator import parse_natural_language, parse_lean, to_lean
from hcsmath.fidelity import check_fidelity
from hcsmath.counterexample import search_counterexample
from hcsmath.audit import audit_lean_source
from hcsmath.ast_nodes import canonical_string, proposition_hash

_MAX_BOUND = 200


def _parse(args: dict):
    statement = args["statement"]
    if args.get("format") == "lean":
        return parse_lean(statement)
    return parse_natural_language(statement)


def run_readonly_tool(name: str, args_json: str) -> dict:
    """Execute one read-only tool. ``args_json`` is a JSON object string.

    Raises ValueError for unknown tools or invalid arguments — the caller
    (browser demo or smoke test) reports the error and fails closed.
    """
    args = json.loads(args_json)
    if not isinstance(args, dict):
        raise ValueError("arguments must be a JSON object")
    if name == "proposition_hash":
        ast = _parse(args)
        return {
            "tool": name,
            "canonical": canonical_string(ast),
            "proposition_hash": proposition_hash(ast),
            "formally_verified": False,
            "note": "syntactic id only - NOT a proof, no Lean kernel",
        }
    if name == "check_fidelity":
        ast = _parse(args)
        lean_text = to_lean(ast)
        rep = check_fidelity(ast, lean_text)
        return {
            "tool": name,
            "lean_statement": lean_text,
            "proposition_hash": proposition_hash(ast),
            "fidelity_ok": rep.ok,
            "differences": rep.differences,
            "formally_verified": False,
            "note": "fidelity = syntactic equality only - NOT a proof, no kernel",
        }
    if name == "search_counterexample":
        ast = _parse(args)
        bound = max(0, min(_MAX_BOUND, int(args.get("bound", 20))))
        res = search_counterexample(ast, bound=bound)
        return {
            "tool": name,
            "status": res.status,
            "bound": res.bound,
            "counterexample": res.counterexample,
            "checked": res.checked,
            "formally_verified": False,
            "note": "bounded search only - none_within_bound is NOT a proof",
        }
    if name == "audit_lean_source":
        rep = audit_lean_source(args["source"])
        return {
            "tool": name,
            "ok": rep.ok,
            "summary": rep.summary(),
            "findings": [
                {"kind": f.kind, "line": f.line, "severity": f.severity}
                for f in rep.findings
            ],
            "formally_verified": False,
            "note": "text audit only - kernel + axiom audit required for any verified claim",
        }
    raise ValueError("unknown read-only tool: " + name)
