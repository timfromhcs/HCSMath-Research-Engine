"""Q-V20-8: SPEC 8 / PEP 740 gates for the manual PyPI release workflow."""
from __future__ import annotations

import re
import unittest
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
WORKFLOW = ROOT / ".github" / "workflows" / "pypi-release.yml"


class TestPypiWorkflowSpec8(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.text = WORKFLOW.read_text(encoding="utf-8")
        cls.doc = yaml.safe_load(cls.text)

    def test_default_deny_permissions_and_job_least_privilege(self) -> None:
        self.assertEqual({}, self.doc.get("permissions"))
        jobs = self.doc["jobs"]
        self.assertNotIn("id-token", jobs["build"].get("permissions", {}))
        self.assertEqual("write", jobs["publish"]["permissions"]["id-token"])
        self.assertEqual("build", jobs["publish"]["needs"])

    def test_publish_environment_and_trusted_publishing(self) -> None:
        publish = self.doc["jobs"]["publish"]
        self.assertEqual("pypi", publish["environment"]["name"])
        steps = publish["steps"]
        publish_steps = [s for s in steps if str(s.get("uses", "")).startswith(
            "pypa/gh-action-pypi-publish@")]
        self.assertEqual(1, len(publish_steps))
        self.assertEqual(
            "pypa/gh-action-pypi-publish@7245906fb61fa33a13554f9d5fb856fe61758086",
            publish_steps[0]["uses"])
        self.assertIs(True, publish_steps[0]["with"]["attestations"])
        self.assertNotIn("secrets.", self.text)
        self.assertNotIn("password:", self.text)

    def test_manual_gated_dispatch_only(self) -> None:
        triggers = self.doc.get("on") if "on" in self.doc else self.doc.get(True)
        self.assertEqual({"workflow_dispatch"}, set(triggers))
        inputs = triggers["workflow_dispatch"]["inputs"]
        self.assertEqual("boolean", inputs["confirm_publish"]["type"])
        self.assertIs(False, inputs["confirm_publish"]["default"])
        self.assertNotIn("push:", self.text)
        self.assertNotIn("pull_request:", self.text)

    def test_all_actions_pinned_to_full_sha(self) -> None:
        uses = re.findall(r"uses:\s*(\S+)", self.text)
        self.assertTrue(uses)
        for ref in uses:
            self.assertRegex(ref, r"^[A-Za-z0-9_.-]+/[A-Za-z0-9_./-]+@[0-9a-f]{40}$",
                             ref)

    def test_build_job_runs_twine_check_and_uploads_artifact(self) -> None:
        build = self.doc["jobs"]["build"]
        joined = " ".join(str(s.get("run", "")) for s in build["steps"])
        self.assertIn("twine check", joined)
        self.assertIn("scripts/release_gate.py", joined)
        self.assertIn("SOURCE_DATE_EPOCH", self.text)
        uploads = [s for s in build["steps"]
                   if str(s.get("uses", "")).startswith("actions/upload-artifact@")]
        self.assertEqual(1, len(uploads))
        self.assertEqual("pypi-dist", uploads[0]["with"]["name"])


class TestSpec8ChecklistDoc(unittest.TestCase):
    def test_checklist_documents_spec8_and_human_gates(self) -> None:
        text = (ROOT / "docs" / "SPEC8_PYPI_CHECKLIST.md").read_text(encoding="utf-8")
        for needle in ("PREPARED, NOT PUBLISHED", "permissions: {}",
                       "Trusted Publishing", "attestations",
                       "Human configuration required", "twine check",
                       "required reviewers", "rule 4"):
            self.assertIn(needle, text)
        self.assertTrue((ROOT / "docs" / "PYPI_RELEASE.md").is_file())


if __name__ == "__main__":
    unittest.main()
