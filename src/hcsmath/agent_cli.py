"""Machine-readable local agent interface using the shared tool registry."""
from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import shutil
import sys

from .transport import MAX_REQUEST_BYTES


def _arguments(value: str) -> dict:
    if value == "-":
        value = sys.stdin.read(MAX_REQUEST_BYTES + 1)
    if len(value.encode("utf-8")) > MAX_REQUEST_BYTES:
        raise ValueError("input too large")
    try:
        data = json.loads(value)
    except (ValueError, RecursionError) as exc:
        raise ValueError("invalid JSON") from exc
    if not isinstance(data, dict):
        raise ValueError("arguments must be a JSON object")
    return data


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="hcsmath agent")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("capabilities", help="list tool schemas")
    commands.add_parser("doctor", help="inspect local tool availability")
    call = commands.add_parser("call", help="call a registered tool")
    call.add_argument("name")
    call.add_argument("--input", default="-", help="JSON object or - for stdin")
    call.add_argument("--db", default=":memory:", help="SQLite path, defaults to memory")
    args = parser.parse_args(argv)
    try:
        if args.command == "capabilities":
            from .api import tool_definitions
            result = {"tools": tool_definitions(), "max_request_bytes": MAX_REQUEST_BYTES}
        elif args.command == "doctor":
            result = {"python": platform.python_version(),
                      "lean_on_path": shutil.which("lean") is not None,
                      "lake_on_path": shutil.which("lake") is not None,
                      "z3_installed": importlib.util.find_spec("z3") is not None,
                      "note": "Availability only. No kernel or tool execution was checked."}
        else:
            from .api import call_tool
            from .db import TheoremDB
            arguments = _arguments(args.input)
            with TheoremDB(args.db) as db:
                result = call_tool(args.name, arguments, db)
        print(json.dumps({"ok": True, "result": result}, sort_keys=True,
                         allow_nan=False))
        return 0
    except (ValueError, KeyError, TypeError, OSError, RecursionError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}, sort_keys=True))
        return 2
    except Exception:
        # Catch-all (V16-A05): unexpected failures still emit one JSON
        # line, masked like HTTP/MCP internals, with a distinct exit 3.
        print(json.dumps({"ok": False, "error": "internal error"}, sort_keys=True))
        return 3
