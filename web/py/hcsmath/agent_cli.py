"""Machine-readable local agent interface using the shared tool registry.

Usage:
  hcsmath agent capabilities          # list all tool schemas (JSON)
  hcsmath agent list                  # alias for capabilities
  hcsmath agent doctor                # inspect local tool availability
  hcsmath agent call NAME --input JSON # call a registered tool

All output is a single JSON object on stdout. Errors are reported as
{"ok": false, "error": "..."} with a non-zero exit code.
"""
from __future__ import annotations

import argparse
import importlib.metadata
import importlib.util
import json
import math
import platform
import shutil
import sys
from pathlib import Path

from . import __version__
from .transport import MAX_REQUEST_BYTES


def _reject_constant(value: str):
    raise ValueError(f"non-standard JSON constant: {value}")


def _finite_float(value: str) -> float:
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"non-finite JSON number: {value}")
    return result


def _has_nonfinite(value) -> bool:
    if isinstance(value, float):
        return not math.isfinite(value)
    if isinstance(value, dict):
        return any(_has_nonfinite(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_nonfinite(v) for v in value)
    return False


def _metadata_version() -> str | None:
    try:
        return importlib.metadata.version("hcsmath")
    except importlib.metadata.PackageNotFoundError:
        return None


def _repository_version() -> str | None:
    """Read the repository VERSION file when running from a source checkout."""
    try:
        version_file = Path(__file__).resolve().parents[2] / "VERSION"
        value = version_file.read_text(encoding="utf-8").strip()
    except (OSError, IndexError):
        return None
    return value or None


def _doctor_result() -> dict:
    meta_ver = _metadata_version()
    repo_ver = _repository_version()
    metadata_match = (meta_ver == __version__) if meta_ver is not None else None
    file_match = (repo_ver == __version__) if repo_ver is not None else None
    version_match = metadata_match
    if metadata_match is not None and file_match is not None:
        version_match = metadata_match and file_match
    return {"python": platform.python_version(),
            "hcsmath_version": __version__,
            "metadata_version": meta_ver,
            "version_file": repo_ver,
            "version_file_match": file_match,
            "version_match": version_match,
            "max_request_bytes": MAX_REQUEST_BYTES,
            "lean_on_path": shutil.which("lean") is not None,
            "lake_on_path": shutil.which("lake") is not None,
            "z3_installed": importlib.util.find_spec("z3") is not None,
            "note": "Availability only. No kernel or tool execution was checked."}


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
        data = json.loads(value, parse_constant=_reject_constant,
                          parse_float=_finite_float)
    except (ValueError, RecursionError) as exc:
        raise ValueError("invalid JSON") from exc
    if not isinstance(data, dict):
        raise ValueError("arguments must be a JSON object")
    return data


def _emit(result: dict, pretty: bool = False) -> None:
    """Emit a JSON result object to stdout."""
    indent = 2 if pretty else None
    print(json.dumps(result, sort_keys=True, allow_nan=False, indent=indent))


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="hcsmath agent",
        description="Machine-readable local agent interface for HCSMath",
        epilog="Examples:\n"
               "  hcsmath agent capabilities\n"
               "  hcsmath agent doctor\n"
               "  hcsmath agent call verify_statement --input '{\"statement\": \"for all n, n+0=n\"}'\n"
               "  echo '{\"statement\": \"...\"}' | hcsmath agent call verify_statement --input -"
    )
    parser.add_argument("--pretty", action="store_true",
                        help="pretty-print JSON output with indentation")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("capabilities", help="list tool schemas (JSON)")
    commands.add_parser("list", help="alias for capabilities")
    commands.add_parser("doctor", help="inspect local tool availability")
    call = commands.add_parser("call", help="call a registered tool")
    call.add_argument("name", help="tool name (from capabilities)")
    call.add_argument("--input", default="-",
                      help="JSON object or - for stdin (default: stdin)")
    call.add_argument("--db", default=":memory:",
                      help="SQLite path, defaults to memory")
    args = parser.parse_args(argv)
    try:
        if args.command in ("capabilities", "list"):
            from .api import tool_definitions
            result = {"tools": tool_definitions(), "max_request_bytes": MAX_REQUEST_BYTES}
        elif args.command == "doctor":
            result = _doctor_result()
        else:
            from .api import call_tool
            from .db import TheoremDB
            arguments = _arguments(args.input)
            with TheoremDB(args.db) as db:
                result = call_tool(args.name, arguments, db)
        if _has_nonfinite(result):
            # Non-finite results are internal errors (exit 3 masked),
            # not input errors (V16-A11 recheck note 3).
            raise RuntimeError("non-finite result")
        _emit({"ok": True, "result": result}, pretty=args.pretty)
        return 0
    except (ValueError, KeyError, TypeError, OSError, RecursionError) as exc:
        _emit({"ok": False, "error": str(exc)}, pretty=args.pretty)
        return 2
    except Exception:
        # Catch-all (V16-A05): unexpected failures still emit one JSON
        # line, masked like HTTP/MCP internals, with a distinct exit 3.
        _emit({"ok": False, "error": "internal error"}, pretty=args.pretty)
        return 3
