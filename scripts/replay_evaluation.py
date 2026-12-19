#!/usr/bin/env python3
"""Replay statement-fidelity checks on a saved proposal without model calls.

This checks syntax in the supported Lean subset. It never runs a proof or
upgrades a result to formally verified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from hcsmath.fidelity import check_fidelity  # noqa: E402
from hcsmath.translator import parse_lean  # noqa: E402

MAX_BYTES = 1_000_000
FIELDS = ("source", "prompt", "config", "raw_response", "original_lean", "candidate_lean")


def replay(packet: dict) -> dict:
    """Return a deterministic fidelity report for an immutable input packet."""
    if not isinstance(packet, dict) or set(packet) != set(FIELDS):
        raise ValueError(f"packet must contain exactly {FIELDS}")
    if not isinstance(packet["config"], dict):
        raise ValueError("config must be an object")
    for field in FIELDS:
        if field != "config" and not isinstance(packet[field], str):
            raise ValueError(f"{field} must be a string")
    if not packet["source"].strip():
        raise ValueError("source must be nonempty")
    encoded = json.dumps(packet, sort_keys=True, ensure_ascii=False,
                         separators=(",", ":"), allow_nan=False).encode("utf-8")
    if len(encoded) > MAX_BYTES:
        raise ValueError("packet exceeds size limit")
    original = parse_lean(packet["original_lean"])
    result = check_fidelity(original, packet["candidate_lean"])
    return {"packet_sha256": hashlib.sha256(encoded).hexdigest(),
            "fidelity": {"ok": result.ok, "original_hash": result.original_hash,
                         "candidate_hash": result.lean_hash,
                         "differences": result.differences, "error": result.error},
            "formally_verified": False}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("packet", type=Path)
    args = parser.parse_args(argv)
    try:
        with args.packet.open("rb") as f:
            data = f.read(MAX_BYTES + 1)
        if len(data) > MAX_BYTES:
            raise ValueError("packet exceeds size limit")
        report = replay(json.loads(data.decode("utf-8")))
    except (OSError, ValueError, RecursionError) as exc:
        print(f"replay failed: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(report, ensure_ascii=False, sort_keys=True, indent=2))
    return 0 if report["fidelity"]["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
