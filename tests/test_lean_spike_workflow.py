"""Q-V21-4 CI-only Lean 4.37.1 spike workflow gates (static)."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "lean-4371-spike.yml"


class TestLeanSpikeWorkflow(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.text = WORKFLOW.read_text(encoding="utf-8")
        cls.doc = yaml.safe_load(cls.text)

    def test_manual_only_read_only_no_secrets(self) -> None:
        triggers = self.doc.get("on") if "on" in self.doc else self.doc.get(True)
        self.assertEqual({"workflow_dispatch"}, set(triggers))
        self.assertEqual({"contents": "read"}, self.doc.get("permissions"))
        self.assertNotIn("secrets.", self.text)
        self.assertNotIn("push:", self.text)
        self.assertNotIn("pull_request:", self.text)

    def test_actions_pinned_to_full_sha(self) -> None:
        uses = re.findall(r"uses:\s*(\S+)", self.text)
        self.assertTrue(uses)
        for ref in uses:
            self.assertRegex(ref, r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}$", ref)

    def test_retargets_toolchain_and_mathlib_ephemerally(self) -> None:
        self.assertIn("leanprover/lean4:v4.37.1", self.text)
        self.assertIn('rev = "v4.37.1"', self.text)
        self.assertIn("rm -f lean/lake-manifest.json", self.text)
        self.assertIn("lake update mathlib", self.text)
        self.assertIn("lake exe cache get", self.text)
        self.assertIn("lake check --paranoid", self.text)
        self.assertIn("scripts/axiom_sweep.py", self.text)
        self.assertIn("scripts/freeze_inventory.py", self.text)

    def test_paranoid_steps_gated_and_apparmor_note(self) -> None:
        self.assertIn("kernel.apparmor_restrict_unprivileged_userns=0", self.text)
        self.assertIn("inputs.stage == 'paranoid'", self.text)
        self.assertIn("options: [build, check, paranoid]", self.text)
        self.assertIn("inputs.stage == 'check'", self.text)


if __name__ == "__main__":
    unittest.main()
