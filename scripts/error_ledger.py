#!/usr/bin/env python3
"""Append-only error trace with a hard cap (G56/G68).

Schema (one JSON object per line, UTF-8, newline terminated):
  {"schema_version": 1, "ts": "<ISO-8601 with timezone>", "run_id": "...",
   "component": "...", "event": "error|timeout|crash", "exit_code": 0,
   "message": "...", ...optional...}

The ledger is append-only during normal operation. When it exceeds CAP entries,
the oldest entries are archived to a timestamped file and a `records_dropped`
line is appended to the companion log. Corrupt input fails closed: the ledger
is never rewritten from unreadable lines.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

CAP = 1000
SCHEMA_VERSION = 1
DEFAULT_PATH = Path("research/ERROR_TRACE.jsonl")
ARCHIVE_SUFFIX = ".archived.jsonl"
LOG_SUFFIX = ".log"
REQUIRED_KEYS = (
    "schema_version",
    "ts",
    "run_id",
    "component",
    "event",
    "exit_code",
    "message",
)
EVENTS = frozenset({"error", "timeout", "crash"})


def _now_iso() -> str:
    return datetime.now(UTC).isoformat().replace("+00:00", "Z")


def _parse_ts(value: str) -> datetime:
    text = value[:-1] + "+00:00" if value.endswith("Z") else value
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone offset")
    return parsed


def validate_entry(value: Any, source: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{source}: entry must be a JSON object")
    missing = [key for key in REQUIRED_KEYS if key not in value]
    if missing:
        raise ValueError(f"{source}: missing required keys: {', '.join(missing)}")
    if value["schema_version"] != SCHEMA_VERSION:
        raise ValueError(f"{source}: unsupported schema_version {value['schema_version']!r}")
    if not isinstance(value["ts"], str):
        raise ValueError(f"{source}: ts must be a string")
    _parse_ts(value["ts"])
    if not isinstance(value["run_id"], str) or not value["run_id"]:
        raise ValueError(f"{source}: run_id must be a non-empty string")
    if not isinstance(value["component"], str) or not value["component"]:
        raise ValueError(f"{source}: component must be a non-empty string")
    if value["event"] not in EVENTS:
        raise ValueError(f"{source}: event must be one of {sorted(EVENTS)}")
    if type(value["exit_code"]) is not int:
        raise ValueError(f"{source}: exit_code must be an integer")
    if not isinstance(value["message"], str):
        raise ValueError(f"{source}: message must be a string")
    return value


def read_entries(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    if not path.is_file():
        return [], []
    entries: list[dict[str, Any]] = []
    errors: list[str] = []
    with path.open("r", encoding="utf-8") as handle:
        for lineno, line in enumerate(handle, 1):
            text = line.strip()
            if not text:
                continue
            try:
                entries.append(validate_entry(json.loads(text), f"{path}:{lineno}"))
            except (json.JSONDecodeError, ValueError) as exc:
                errors.append(f"{path}:{lineno}: {exc}")
    return entries, errors


def _atomic_write(path: Path, lines: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    fd, tmp_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.writelines(lines)
            handle.flush()
            os.fsync(handle.fileno())
        os.replace(tmp_name, path)
    except BaseException:
        Path(tmp_name).unlink(missing_ok=True)
        raise


def append_entry(path: Path, entry: dict[str, Any]) -> tuple[list[dict[str, Any]], list[dict[str, Any]], Path | None]:
    """Append one validated entry, then enforce the cap. Returns (kept, dropped, archive)."""
    entry = validate_entry(entry, "entry")
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(entry, sort_keys=True, ensure_ascii=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    return enforce_cap(path)


def enforce_cap(
    path: Path, cap: int = CAP
) -> tuple[list[dict[str, Any]], list[dict[str, Any]], Path | None]:
    """Archive the oldest entries when over cap. Never rewrites on corrupt input."""
    entries, errors = read_entries(path)
    if errors:
        raise ValueError("refusing to cap a ledger with unreadable entries: " + "; ".join(errors))
    if len(entries) <= cap:
        return entries, [], None
    dropped = entries[:-cap]
    kept = entries[-cap:]
    stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
    archive = path.with_name(f"{path.stem}.{stamp}-{os.getpid()}{ARCHIVE_SUFFIX}")
    _atomic_write(
        archive,
        [json.dumps(item, sort_keys=True, ensure_ascii=True) + "\n" for item in dropped],
    )
    _atomic_write(
        path,
        [json.dumps(item, sort_keys=True, ensure_ascii=True) + "\n" for item in kept],
    )
    log = path.with_name(path.name + LOG_SUFFIX)
    record = {
        "schema_version": SCHEMA_VERSION,
        "ts": _now_iso(),
        "run_id": "ledger_cap",
        "component": "error_ledger",
        "event": "records_dropped",
        "dropped": len(dropped),
        "cap": cap,
        "archive": archive.name,
    }
    with log.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(record, sort_keys=True, ensure_ascii=True) + "\n")
        handle.flush()
        os.fsync(handle.fileno())
    return kept, dropped, archive


def _entry_from_args(raw: str) -> dict[str, Any]:
    try:
        value = json.loads(raw)
    except json.JSONDecodeError as exc:
        raise ValueError(f"entry is not valid JSON: {exc}") from exc
    return validate_entry(value, "entry")


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)

    check = sub.add_parser("check", help="validate the ledger (exit 1 on any error)")
    check.add_argument("--path", default=str(DEFAULT_PATH))

    append = sub.add_parser("append", help="append one validated JSON entry")
    append.add_argument("--path", default=str(DEFAULT_PATH))
    append.add_argument("--entry", required=True, help="JSON object with the trace schema")

    cap = sub.add_parser("cap", help="enforce the cap (archive oldest, log drop)")
    cap.add_argument("--path", default=str(DEFAULT_PATH))
    cap.add_argument("--cap", type=int, default=CAP)

    cap_check = sub.add_parser("cap-check", help="fail if over cap without modifying it")
    cap_check.add_argument("--path", default=str(DEFAULT_PATH))
    cap_check.add_argument("--cap", type=int, default=CAP)

    args = parser.parse_args(argv)
    path = Path(args.path)

    if args.command == "check":
        entries, errors = read_entries(path)
        print(json.dumps({"ok": not errors, "entries": len(entries), "errors": errors}, indent=2))
        return 1 if errors else 0

    if args.command == "append":
        try:
            entry = _entry_from_args(args.entry)
            kept, dropped, archive = append_entry(path, entry)
        except ValueError as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
            return 1
        print(
            json.dumps(
                {
                    "ok": True,
                    "entries": len(kept),
                    "dropped": len(dropped),
                    "archive": archive.name if archive else None,
                },
                indent=2,
            )
        )
        return 0

    if args.command == "cap":
        try:
            kept, dropped, archive = enforce_cap(path, args.cap)
        except ValueError as exc:
            print(json.dumps({"ok": False, "error": str(exc)}, indent=2))
            return 1
        print(
            json.dumps(
                {
                    "ok": True,
                    "entries": len(kept),
                    "dropped": len(dropped),
                    "archive": archive.name if archive else None,
                },
                indent=2,
            )
        )
        return 0

    entries, errors = read_entries(path)
    over = len(entries) > args.cap
    print(
        json.dumps(
            {
                "ok": not errors and not over,
                "entries": len(entries),
                "cap": args.cap,
                "errors": errors,
            },
            indent=2,
        )
    )
    return 1 if (errors or over) else 0


if __name__ == "__main__":
    sys.exit(main())
