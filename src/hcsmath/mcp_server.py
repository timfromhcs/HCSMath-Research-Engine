"""MCP stdio server (spec 2025-11-25): thin protocol shell, one registry.

The server delegates every ``tools/call`` to ``hcsmath.api.call_tool`` —
the same registry the HTTP API uses — so there is exactly one tool
implementation and one evidence discipline. No tool returns a model
verdict: ``kernel_check``/``axiom_audit`` report what the Lean kernel
did, ``verify_statement`` reports parse/fidelity only.

stdio rules (MCP transports): newline-delimited JSON-RPC on stdin/stdout;
stdout carries protocol messages only; logging goes to stderr.
Run: ``PYTHONPATH=src python -m hcsmath.mcp_server``
"""
from __future__ import annotations

import json
import sys

from .api import call_tool, tool_definitions
from .db import TheoremDB

SERVER_INFO = {"name": "hcsmath", "version": "0.2.0"}
DEFAULT_PROTOCOL = "2025-11-25"


def handle_message(msg: dict, db: TheoremDB | None = None) -> dict | None:
    """Handle one JSON-RPC message; None means notification (no reply)."""
    db = db or TheoremDB()
    method = msg.get("method", "")
    params = msg.get("params") or {}
    rid = msg.get("id")
    if rid is None:  # notification: never reply
        return None
    if method == "initialize":
        return _reply(rid, {
            "protocolVersion": params.get("protocolVersion") or DEFAULT_PROTOCOL,
            "capabilities": {"tools": {}},
            "serverInfo": SERVER_INFO,
        })
    if method == "ping":
        return _reply(rid, {})
    if method == "tools/list":
        return _reply(rid, {"tools": tool_definitions()})
    if method == "tools/call":
        name = params.get("name", "")
        arguments = params.get("arguments") or {}
        try:
            result = call_tool(name, arguments, db)
        except (ValueError, KeyError, TypeError) as e:
            return _reply(rid, {
                "content": [{"type": "text", "text": f"error: {e}"}],
                "isError": True,
            })
        return _reply(rid, {
            "content": [{"type": "text", "text": json.dumps(result)}],
            "structuredContent": result,
            "isError": False,
        })
    return {"jsonrpc": "2.0", "id": rid,
            "error": {"code": -32601, "message": f"unknown method {method!r}"}}


def _reply(rid, result: dict) -> dict:
    return {"jsonrpc": "2.0", "id": rid, "result": result}


def serve_stdio(db: TheoremDB | None = None, stdin=None, stdout=None) -> None:
    """Read newline-delimited JSON-RPC from stdin, reply on stdout."""
    db = db or TheoremDB()
    stdin = stdin if stdin is not None else sys.stdin
    stdout = stdout if stdout is not None else sys.stdout
    for line in stdin:
        line = line.strip()
        if not line:
            continue
        try:
            msg = json.loads(line)
        except json.JSONDecodeError as e:
            print(f"hcsmath-mcp: bad json: {e}", file=sys.stderr, flush=True)
            continue
        reply = handle_message(msg, db)
        if reply is not None:
            stdout.write(json.dumps(reply) + "\n")
            stdout.flush()


def main() -> None:  # pragma: no cover - thin entry point
    serve_stdio()


if __name__ == "__main__":  # pragma: no cover
    main()
