#!/usr/bin/env python3
"""Q-V17-41: Lease/claim collision checker for agent heartbeats (G21).

Parses the heartbeat YAML in ``AGENT_COMMS.md`` and fails if two agents
have overlapping lease windows on the same branch. This is a mechanical
guard against the "two agents push to main at the same time" failure mode
(documented in AGENT_COMMS.md lease/heartbeat section).

Usage:
    python scripts/check_lease_collision.py
Exit 0 = no collision; 1 = collision detected.
"""
from __future__ import annotations

import re
import sys
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
COMMS = ROOT / "AGENT_COMMS.md"


def _parse_ts(value: str):
    """Parse ISO-8601 timestamp; return None for 'none' or invalid."""
    value = value.strip()
    if value.lower() in ("none", "", "null"):
        return None
    if value.endswith("Z"):
        value = value[:-1] + "+00:00"
    try:
        dt = datetime.fromisoformat(value)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=timezone.utc)
        return dt
    except ValueError:
        return None


def _parse_heartbeat(text: str) -> dict:
    """Extract agent lease fields from the heartbeat YAML block."""
    # Find the heartbeat yaml block
    m = re.search(r"```yaml\n(.*?)```", text, re.DOTALL)
    if not m:
        return {}
    block = m.group(1)
    agents = {}
    current = None
    for line in block.splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        # Agent key (lead:, helper:)
        am = re.match(r"^(\w+):$", line)
        if am:
            current = am.group(1)
            agents[current] = {}
            continue
        if current is None:
            continue
        # Field: value
        fm = re.match(r"^(\w+):\s*(.*)$", line)
        if fm:
            key, val = fm.group(1), fm.group(2).split("#")[0].strip()
            agents[current][key] = val
    return agents


def _leases_overlap(a: dict, b: dict) -> bool:
    """Return True if two agent leases overlap in time on the same branch."""
    if a.get("lease_branch") != b.get("lease_branch"):
        return False
    if a.get("lease_branch") in (None, "none", ""):
        return False
    a_start = _parse_ts(a.get("last_seen_utc", ""))
    a_end = _parse_ts(a.get("lease_until_utc", ""))
    b_start = _parse_ts(b.get("last_seen_utc", ""))
    b_end = _parse_ts(b.get("lease_until_utc", ""))
    if a_start is None or b_start is None:
        return False
    # If either lease has no end time, treat as open-ended
    if a_end is None:
        a_end = datetime.max.replace(tzinfo=timezone.utc)
    if b_end is None:
        b_end = datetime.max.replace(tzinfo=timezone.utc)
    # Overlap: a_start <= b_end AND b_start <= a_end
    return a_start <= b_end and b_start <= a_end


def main() -> int:
    if not COMMS.is_file():
        print(f"AGENT_COMMS.md not found: {COMMS}", file=sys.stderr)
        return 1
    text = COMMS.read_text(encoding="utf-8")
    agents = _parse_heartbeat(text)
    if len(agents) < 2:
        # Need at least 2 agents to have a collision; single-agent is fine
        print("lease collision check: OK (fewer than 2 agents with leases)")
        return 0
    names = list(agents.keys())
    collisions = []
    for i in range(len(names)):
        for j in range(i + 1, len(names)):
            a, b = agents[names[i]], agents[names[j]]
            if _leases_overlap(a, b):
                collisions.append(
                    f"OVERLAP: {names[i]} and {names[j]} both hold leases "
                    f"on branch '{a.get('lease_branch')}'"
                )
    if collisions:
        for c in collisions:
            print(f"lease collision: {c}", file=sys.stderr)
        return 1
    print("lease collision check: OK (no overlapping leases)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
