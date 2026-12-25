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
import math
import sys

from . import __version__
from .api import call_tool, tool_definitions
from .db import TheoremDB
from .transport import MAX_REQUEST_BYTES, rpc_error

SERVER_INFO = {"name": "hcsmath", "version": __version__}
DEFAULT_PROTOCOL = "2025-11-25"
# Q-V17-39: dual protocol version support. The 2026-07-28 spec adds a
# stateless `_meta` mode; we negotiate the version during `initialize`
# and accept `_meta` fields gracefully on both versions.
# Q-V20-5: dual-era server per MCP 2026-07-28 (spec pages checked
# 2026-12-26): modern requests carry io.modelcontextprotocol/* in `_meta`,
# `server/discover` is implemented, results on modern requests carry
# `resultType` and serverInfo, list results carry caching hints. Legacy
# `initialize`/`ping` stay for 2025-11-25 clients.
MODERN_PROTOCOL = "2026-07-28"
SUPPORTED_PROTOCOLS = ("2025-11-25", "2026-07-28")
META_PROTOCOL = "io.modelcontextprotocol/protocolVersion"
META_CLIENT_CAPS = "io.modelcontextprotocol/clientCapabilities"
META_SERVER_INFO = "io.modelcontextprotocol/serverInfo"
TOOLS_LIST_TTL_MS = 60000
UNSUPPORTED_PROTOCOL_VERSION = -32022
MAX_DISCARD_CHUNKS = 16
DISCOVER_INSTRUCTIONS = (
    "HCSMath: kernel-gated mathematics engine. Tools return evidence objects; "
    "only the Lean kernel can mark a statement formally verified.")


def _reject_constant(value: str):
    raise ValueError(f"non-standard JSON constant: {value}")


def _finite_float(value: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"non-finite JSON number: {value}")
    return result


def handle_message(msg: dict, db: TheoremDB | None = None) -> dict | None:
    """Handle one JSON-RPC message; None means notification (no reply)."""
    if not isinstance(msg, dict) or not isinstance(msg.get("method"), str):
        return rpc_error(None, -32600, "Invalid Request")
    # Notifications never get a reply, even when malformed (V16-A03 note 3).
    if "id" not in msg and msg["method"].startswith("notifications/"):
        return None
    if msg.get("jsonrpc") != "2.0":
        return rpc_error(None, -32600, "Invalid Request")
    if "id" in msg and (type(msg["id"]) not in (int, str) or msg["id"] is None):
        return rpc_error(None, -32600, "Invalid request id")
    if "params" in msg and not isinstance(msg["params"], dict):
        return rpc_error(msg.get("id"), -32602, "params must be an object")
    method = msg.get("method", "")
    params = msg.get("params") or {}
    rid = msg.get("id")
    if rid is None:  # notification: never reply
        return None
    meta = params.get("_meta")
    modern = isinstance(meta, dict) and META_PROTOCOL in meta
    if method == "server/discover":
        # Discovery is answered with or without per-request _meta; when a
        # protocolVersion is declared it must be supported (-32022).
        if modern:
            version = meta.get(META_PROTOCOL)
            if version not in SUPPORTED_PROTOCOLS:
                return _unsupported_version(rid, version)
            if not isinstance(meta.get(META_CLIENT_CAPS), dict):
                return rpc_error(rid, -32602, "Invalid params")
        return _reply(rid, _discover_result())
    if modern:
        # Every modern request declares its version and capabilities in _meta.
        version = meta.get(META_PROTOCOL)
        if version not in SUPPORTED_PROTOCOLS:
            return _unsupported_version(rid, version)
        if not isinstance(meta.get(META_CLIENT_CAPS), dict):
            return rpc_error(rid, -32602, "Invalid params")
    owns_db = db is None
    db = TheoremDB() if owns_db else db
    try:
        if method == "initialize":
            if modern:
                # 2026-07-28 has no handshake; initialize is a legacy method.
                return rpc_error(rid, -32601, "unknown method 'initialize'")
            # Q-V17-39: negotiate protocol version. The client may request
            # either 2025-11-25 or 2026-07-28; we respond with the highest
            # mutually supported version, defaulting to 2025-11-25.
            requested = params.get("protocolVersion", DEFAULT_PROTOCOL)
            if requested not in SUPPORTED_PROTOCOLS:
                requested = DEFAULT_PROTOCOL
            return _reply(rid, {
                "protocolVersion": requested,
                "capabilities": {"tools": {}},
                "serverInfo": SERVER_INFO,
            })
        if method == "ping":
            # Kept for legacy clients on both eras (documented dual-era caveat).
            return _reply(rid, {}, modern)
        if method == "tools/list":
            result = {"tools": tool_definitions()}
            if modern:
                result["ttlMs"] = TOOLS_LIST_TTL_MS
                result["cacheScope"] = "public"
            return _reply(rid, result, modern)
        if method == "tools/call":
            name = params.get("name", "")
            arguments = params.get("arguments", {})
            if not isinstance(name, str) or not isinstance(arguments, dict):
                return rpc_error(rid, -32602, "name and arguments have invalid types")
            try:
                result = call_tool(name, arguments, db)
                text = json.dumps(result, allow_nan=False)
            except (ValueError, KeyError, TypeError) as e:
                return _reply(rid, {
                    "content": [{"type": "text", "text": f"error: {e}"}],
                    "isError": True,
                }, modern)
            except Exception:
                # A failed tool must not terminate the stdio session or leak internals.
                return _reply(rid, {
                    "content": [{"type": "text", "text": "Tool execution failed"}],
                    "isError": True,
                }, modern)
            return _reply(rid, {
                "content": [{"type": "text", "text": text}],
                "structuredContent": result,
                "isError": False,
            }, modern)
        return rpc_error(rid, -32601, f"unknown method {method!r}")
    finally:
        if owns_db:
            db.close()


def _discover_result() -> dict:
    """DiscoverResult for server/discover (MCP 2026-07-28)."""
    return {
        "resultType": "complete",
        "supportedVersions": list(SUPPORTED_PROTOCOLS),
        "capabilities": {"tools": {}},
        "_meta": {META_SERVER_INFO: dict(SERVER_INFO)},
        "instructions": DISCOVER_INSTRUCTIONS,
        "ttlMs": TOOLS_LIST_TTL_MS,
        "cacheScope": "public",
    }


def _unsupported_version(rid, requested) -> dict:
    return {
        "jsonrpc": "2.0",
        "id": rid,
        "error": {
            "code": UNSUPPORTED_PROTOCOL_VERSION,
            "message": "Unsupported protocol version",
            "data": {"supported": list(SUPPORTED_PROTOCOLS),
                     "requested": requested},
        },
    }


def _reply(rid, result: dict, modern: bool = False) -> dict:
    if modern:
        result = dict(result)
        result["resultType"] = "complete"
        meta = dict(result.get("_meta") or {})
        meta[META_SERVER_INFO] = dict(SERVER_INFO)
        result["_meta"] = meta
    return {"jsonrpc": "2.0", "id": rid, "result": result}


def serve_stdio(db: TheoremDB | None = None, stdin=None, stdout=None) -> None:
    """Read newline-delimited JSON-RPC from stdin, reply on stdout."""
    owns_db = db is None
    db = TheoremDB() if owns_db else db
    stdin = stdin if stdin is not None else getattr(sys.stdin, "buffer", sys.stdin)
    stdout = stdout if stdout is not None else sys.stdout
    try:
        while True:
            line = stdin.readline(MAX_REQUEST_BYTES + 1)
            if not line:
                break
            size = len(line) if isinstance(line, bytes) else len(line.encode("utf-8"))
            newline = b"\n" if isinstance(line, bytes) else "\n"
            if size > MAX_REQUEST_BYTES:
                # Consume only bounded chunks until the next message boundary.
                chunks = 0
                while line and not line.endswith(newline) and chunks < MAX_DISCARD_CHUNKS:
                    line = stdin.readline(MAX_REQUEST_BYTES + 1)
                    chunks += 1
                reply = rpc_error(None, -32600, "Request too large")
                if chunks >= MAX_DISCARD_CHUNKS and line and not line.endswith(newline):
                    try:
                        stdout.write(json.dumps(reply, allow_nan=False) + "\n")
                        stdout.flush()
                    except (BrokenPipeError, OSError):
                        pass
                    return
            elif not line.strip():
                continue
            else:
                try:
                    if isinstance(line, bytes):
                        # Tolerate one leading UTF-8 BOM (some Windows
                        # clients emit it); everything else stays strict.
                        raw = line[3:] if line.startswith(b"\xef\xbb\xbf") else line
                        line = raw.decode("utf-8")
                    elif line.startswith("\ufeff"):
                        line = line[1:]
                    msg = json.loads(line, parse_constant=_reject_constant,
                                     parse_float=_finite_float)
                    reply = handle_message(msg, db)
                except (ValueError, RecursionError, UnicodeError):
                    reply = rpc_error(None, -32700, "Parse error")
            if reply is not None:
                try:
                    stdout.write(json.dumps(reply, allow_nan=False) + "\n")
                    stdout.flush()
                except (BrokenPipeError, OSError):
                    return  # client disconnected; exit silently (V16-A03 note 4)
    finally:
        if owns_db:
            db.close()


def main() -> None:  # pragma: no cover - thin entry point
    serve_stdio()


if __name__ == "__main__":  # pragma: no cover
    main()
