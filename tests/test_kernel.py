import json
import subprocess
import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

from hcsmath.kernel import axiom_audit, kernel_check, parse_axiom_output

# Deterministic fake `lean`: prints axiom-report lines, exits 0.
# Exercises parsing/verdict logic without needing a Lean install.
FAKE_LEAN_OK = textwrap.dedent("""
    import sys
    print("'main' depends on axioms: [propext, Quot.sound]")
    sys.exit(0)
""")
FAKE_LEAN_SORRY = textwrap.dedent("""
    import sys
    print("Candidate.lean:1:1: warning: declaration uses 'sorry'")
    print("'main' depends on axioms: [propext, sorryAx]")
    sys.exit(0)
""")


def _fake_cmd(source: str):
    td = tempfile.TemporaryDirectory()
    p = Path(td.name) / "fake_lean.py"
    p.write_text(source, encoding="utf-8")
    return td, [sys.executable, str(p)]


class TestKernelEvidence(unittest.TestCase):
    def test_missing_lean_fails_closed(self):
        ev = kernel_check("theorem t : True := trivial",
                          lean_cmd=["definitely-not-a-real-exe-xyz"])
        self.assertFalse(ev["kernel_available"])
        self.assertFalse(ev["formally_verified"])
        self.assertEqual(ev["status"], "pending_verification")
        self.assertIsNone(ev["kernel_exit_code"])

    def test_clean_kernel_run_is_candidate_only(self):
        td, cmd = _fake_cmd(FAKE_LEAN_OK)
        self.addCleanup(td.cleanup)
        ev = kernel_check("theorem t : True := trivial", lean_cmd=cmd)
        self.assertTrue(ev["kernel_available"])
        self.assertTrue(ev["candidate_ok"])
        self.assertFalse(ev["formally_verified"])  # evidence only, by design

    def test_sorry_output_blocks_candidate(self):
        td, cmd = _fake_cmd(FAKE_LEAN_SORRY)
        self.addCleanup(td.cleanup)
        ev = axiom_audit("theorem t : True := by sorry", "main", lean_cmd=cmd)
        self.assertTrue(ev["kernel_uses_sorry"])
        self.assertFalse(ev["candidate_ok"])
        self.assertFalse(ev["axioms_clean"])  # sorryAx present

    def test_axiom_audit_clean(self):
        td, cmd = _fake_cmd(FAKE_LEAN_OK)
        self.addCleanup(td.cleanup)
        ev = axiom_audit("theorem t : True := trivial", "main", lean_cmd=cmd)
        self.assertEqual(ev["axioms"], ["propext", "Quot.sound"])
        self.assertTrue(ev["axioms_clean"])
        self.assertTrue(ev["candidate_ok"])
        self.assertFalse(ev["formally_verified"])

    def test_parse_axiom_output(self):
        parsed = parse_axiom_output(
            "'a' depends on axioms: [propext, Classical.choice, Quot.sound]\n"
            "'b' does not depend on any axioms\n")
        self.assertEqual(parsed["a"],
                         ["propext", "Classical.choice", "Quot.sound"])
        self.assertEqual(parsed["b"], [])

    def test_timeout_fails_closed(self):
        td, cmd = _fake_cmd("import time; time.sleep(30)\n")
        self.addCleanup(td.cleanup)
        ev = kernel_check("theorem t : True := trivial", timeout_s=1,
                          lean_cmd=cmd)
        self.assertIsNone(ev["kernel_exit_code"])
        self.assertIn("timed out", ev["note"])


if __name__ == "__main__":
    unittest.main()
