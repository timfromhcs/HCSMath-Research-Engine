"""Machine-readable local agent interface using the shared tool registry."""
from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import platform
import shutil
import sys

from . import __version__
from .transport import MAX_REQUEST_BYTES


def _reject_constant(value: str):
    raise ValueError(f"non-standard JSON constant: {value}")


def _metadata_version() -> str | None:
    try:
        return importlib.metadata.version("hcsmath")
    except importlib.metadata.PackageNotFoundError:
        return None


def _arguments(value: str) -> dict:
    if value == "-":
        buf = getattr(sys.stdin, "buffer", None)
        if buf is not None:
            raw = buf.read(MAX_REQUEST_BYTES + 1)
            if len(raw) > MAX_REQUEST_BYTES:
                raise ValueError("input too large")
            try:
                value = raw.decode("utf-8")
            except UnicodeDecodeError as exc:
                raise ValueError("invalid UTF-8 input") from exc
        else:
            value = sys.stdin.read(MAX_REQUEST_BYTES + 1)
    try:
        encoded_len = len(value.encode("utf-8"))
    except UnicodeEncodeError as exc:
        raise ValueError("invalid UTF-8 input") from exc
    if encoded_len > MAX_REQUEST_BYTES:
        raise ValueError("input too large")
    try:
        data = json.loads(value, parse_constant=_reject_constant)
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
            meta_ver = _metadata_version()
            result = {"python": platform.python_version(),
                      "hcsmath_version": __version__,
                      "metadata_version": meta_ver,
                      "version_match": (meta_ver == __version__) if meta_ver is not None else None,
                      "max_request_bytes": MAX_REQUEST_BYTES,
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
