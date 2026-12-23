"""Tests for scripts/check_lease_collision.py (Q-V17-41 / G21)."""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_lease_collision as clc  # noqa: E402


HEARTBEAT = """# test
```yaml
lead:
  agent: lead-test
  last_seen_utc: 2026-12-23T10:00:00Z
  lease_owner: lead-test
  lease_until_utc: 2026-12-23T10:15:00Z
  lease_branch: main
  lease_slice: test-slice
helper:
  agent: helper-test
  last_seen_utc: 2026-12-23T10:05:00Z
  lease_owner: helper-test
  lease_until_utc: 2026-12-23T10:20:00Z
  lease_branch: main
  lease_slice: other-slice
```
"""

NO_OVERLAP = """# test
```yaml
lead:
  agent: lead-test
  last_seen_utc: 2026-12-23T10:00:00Z
  lease_owner: lead-test
  lease_until_utc: 2026-12-23T10:15:00Z
  lease_branch: main
  lease_slice: test-slice
helper:
  agent: helper-test
  last_seen_utc: 2026-12-23T11:00:00Z
  lease_owner: helper-test
  lease_until_utc: 2026-12-23T11:15:00Z
  lease_branch: main
  lease_slice: other-slice
```
"""

DIFFERENT_BRANCH = """# test
```yaml
lead:
  agent: lead-test
  last_seen_utc: 2026-12-23T10:00:00Z
  lease_owner: lead-test
  lease_until_utc: 2026-12-23T10:15:00Z
  lease_branch: main
  lease_slice: test-slice
helper:
  agent: helper-test
  last_seen_utc: 2026-12-23T10:05:00Z
  lease_owner: helper-test
  lease_until_utc: 2026-12-23T10:20:00Z
  lease_branch: agent/helper-branch
  lease_slice: other-slice
```
"""


class TestLeaseCollision(unittest.TestCase):
    def test_parse_heartbeat(self):
        agents = clc._parse_heartbeat(HEARTBEAT)
        self.assertIn("lead", agents)
        self.assertIn("helper", agents)
        self.assertEqual(agents["lead"]["lease_branch"], "main")
        self.assertEqual(agents["helper"]["lease_branch"], "main")

    def test_overlapping_leases_detected(self):
        agents = clc._parse_heartbeat(HEARTBEAT)
        self.assertTrue(clc._leases_overlap(agents["lead"], agents["helper"]))

    def test_non_overlapping_leases_not_detected(self):
        agents = clc._parse_heartbeat(NO_OVERLAP)
        self.assertFalse(clc._leases_overlap(agents["lead"], agents["helper"]))

    def test_different_branches_not_detected(self):
        agents = clc._parse_heartbeat(DIFFERENT_BRANCH)
        self.assertFalse(clc._leases_overlap(agents["lead"], agents["helper"]))

    def test_none_lease_branch_not_detected(self):
        text = """```yaml
lead:
  agent: lead-test
  last_seen_utc: 2026-12-23T10:00:00Z
  lease_owner: lead-test
  lease_until_utc: 2026-12-23T10:15:00Z
  lease_branch: main
helper:
  agent: helper-test
  last_seen_utc: 2026-12-23T10:05:00Z
  lease_owner: none
  lease_until_utc: none
  lease_branch: none
```
"""
        agents = clc._parse_heartbeat(text)
        self.assertFalse(clc._leases_overlap(agents["lead"], agents["helper"]))

    def test_repo_heartbeat_passes(self):
        # The actual repo heartbeat must not have collisions.
        text = (ROOT / "AGENT_COMMS.md").read_text(encoding="utf-8")
        agents = clc._parse_heartbeat(text)
        names = list(agents.keys())
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                self.assertFalse(
                    clc._leases_overlap(agents[names[i]], agents[names[j]]),
                    f"Collision between {names[i]} and {names[j]}")


if __name__ == "__main__":
    unittest.main()
