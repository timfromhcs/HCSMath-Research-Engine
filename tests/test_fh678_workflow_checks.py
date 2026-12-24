"""F-H678 regression: workflow permission and pin checks.

SHWTY T2 finding: only the string form `permissions: write-all` was rejected;
mapping grants (`contents: write`) passed with no failure *and no warning*, the
`uses:` regex only matched step items (`- uses:`), so job-level reusable
workflows were never pin-checked, and a repository with zero workflow files
passed the supply-chain scan vacuously.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import self_audit  # noqa: E402


class PermissionMapping(unittest.TestCase):
    def test_mapping_grants_are_extracted(self) -> None:
        text = (
            "on: push\n"
            "permissions:\n"
            "  contents: write\n"
            "  id-token: write\n"
            "  pull-requests: read\n"
            "jobs:\n"
            "  a:\n"
            "    runs-on: ubuntu-latest\n"
            "    steps:\n"
            "      - run: echo hi\n"
        )
        parsed = self_audit._yaml_permissions(text)
        if parsed is None:  # PyYAML unavailable
            self.skipTest("PyYAML not installed")
        top_present, values = parsed
        self.assertTrue(top_present)
        self.assertIn("contents:write", values)
        self.assertIn("id-token:write", values)
        self.assertIn("pull-requests:read", values)

    def test_string_write_all_is_extracted(self) -> None:
        parsed = self_audit._yaml_permissions("permissions: write-all\n")
        if parsed is None:
            self.skipTest("PyYAML not installed")
        _top, values = parsed
        self.assertIn("write-all", values)

    def test_no_permissions_block(self) -> None:
        parsed = self_audit._yaml_permissions("on: push\n")
        if parsed is None:
            self.skipTest("PyYAML not installed")
        top_present, values = parsed
        self.assertFalse(top_present)
        self.assertEqual([], values)


class UsesPinning(unittest.TestCase):
    def test_step_level_uses_matched(self) -> None:
        refs = [m.group(1) for m in self_audit.USES_RE.finditer(
            "      - uses: actions/checkout@abc123\n")]
        self.assertEqual(["actions/checkout@abc123"], refs)

    def test_job_level_uses_matched(self) -> None:
        refs = [m.group(1) for m in self_audit.USES_RE.finditer(
            "  call:\n    uses: org/repo/.github/workflows/w.yml@v1\n")]
        self.assertEqual(["org/repo/.github/workflows/w.yml@v1"], refs)

    def test_flow_style_list_uses_matched(self) -> None:
        refs = [m.group(1) for m in self_audit.USES_RE.finditer(
            "- {uses: actions/cache@deadbeef}\n")]
        # flow-style mappings are not matched by the line regex; document that
        # the YAML-based checks cover them instead of silently pretending.
        self.assertEqual([], refs)


class SourceDateEpoch(unittest.TestCase):
    """Q-V17-28 / G17: build workflows must set SOURCE_DATE_EPOCH for
    reproducible wheel/sdist builds (matching SHA-256 across clean builds)."""

    def test_packaging_yml_sets_source_date_epoch(self) -> None:
        text = (ROOT / ".github" / "workflows" / "packaging.yml").read_text(encoding="utf-8")
        self.assertIn("SOURCE_DATE_EPOCH", text)
        self.assertIn("git log -1 --format=%ct", text)
        self.assertIn("normalize_sdist.py", text)
        self.assertIn('PYTHONHASHSEED: "0"', text)
        self.assertIn("normalize_inno_inputs.py", text)

    def test_auto_release_yml_sets_source_date_epoch(self) -> None:
        text = (ROOT / ".github" / "workflows" / "auto-release.yml").read_text(encoding="utf-8")
        self.assertIn("SOURCE_DATE_EPOCH", text)
        self.assertIn("git log -1 --format=%ct", text)
        self.assertIn("normalize_sdist.py", text)
        self.assertIn('PYTHONHASHSEED: "0"', text)
        self.assertIn("normalize_inno_inputs.py", text)

    def test_build_packaging_ps1_sets_source_date_epoch(self) -> None:
        text = (ROOT / "scripts" / "build_packaging.ps1").read_text(encoding="utf-8")
        self.assertIn("SOURCE_DATE_EPOCH", text)
        self.assertIn('$env:PYTHONHASHSEED = "0"', text)
        self.assertIn("normalize_inno_inputs.py", text)


if __name__ == "__main__":
    unittest.main()
