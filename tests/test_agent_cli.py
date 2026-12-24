"""Tests for the machine-readable agent CLI (hcsmath agent)."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _run_agent(*args, input_text=None):
    """Run hcsmath agent with the given arguments and return (returncode, stdout, stderr)."""
    env = {"PYTHONPATH": str(ROOT / "src")}
    import os
    full_env = dict(os.environ)
    full_env.update(env)
    proc = subprocess.run(
        [sys.executable, "-m", "hcsmath", "agent", *args],
        input=input_text,
        capture_output=True,
        text=True,
        env=full_env,
        cwd=str(ROOT),
        timeout=30,
    )
    return proc.returncode, proc.stdout, proc.stderr


class TestAgentCLI(unittest.TestCase):
    def test_capabilities_returns_json(self):
        rc, out, err = _run_agent("capabilities")
        self.assertEqual(rc, 0, err)
        data = json.loads(out)
        self.assertTrue(data["ok"])
        self.assertIn("result", data)
        self.assertIn("tools", data["result"])
        self.assertIn("max_request_bytes", data["result"])

    def test_list_is_alias_for_capabilities(self):
        rc, out, err = _run_agent("list")
        self.assertEqual(rc, 0, err)
        data = json.loads(out)
        self.assertTrue(data["ok"])
        self.assertIn("tools", data["result"])

    def test_doctor_returns_json(self):
        rc, out, err = _run_agent("doctor")
        self.assertEqual(rc, 0, err)
        data = json.loads(out)
        self.assertTrue(data["ok"])
        self.assertIn("result", data)
        self.assertIn("python", data["result"])
        self.assertIn("hcsmath_version", data["result"])
        self.assertIn("lean_on_path", data["result"])

    def test_pretty_flag(self):
        rc, out, err = _run_agent("--pretty", "capabilities")
        self.assertEqual(rc, 0, err)
        # Pretty output should have newlines (indentation)
        self.assertIn("\n", out)
        data = json.loads(out)
        self.assertTrue(data["ok"])

    def test_call_with_invalid_json(self):
        rc, out, err = _run_agent("call", "verify_statement", "--input", "not json")
        self.assertEqual(rc, 2)
        data = json.loads(out)
        self.assertFalse(data["ok"])
        self.assertIn("error", data)

    def test_call_with_stdin(self):
        rc, out, err = _run_agent(
            "call", "verify_statement",
            input_text='{"statement": "for all natural n, n + 0 = n"}'
        )
        self.assertEqual(rc, 0, err)
        data = json.loads(out)
        self.assertTrue(data["ok"])
        self.assertIn("result", data)

    def test_call_unknown_tool(self):
        rc, out, err = _run_agent(
            "call", "nonexistent_tool",
            "--input", '{"statement": "test"}'
        )
        self.assertEqual(rc, 2)
        data = json.loads(out)
        self.assertFalse(data["ok"])

    def test_help_shows_examples(self):
        rc, out, err = _run_agent("--help")
        self.assertEqual(rc, 0)
        self.assertIn("Examples:", out)
        self.assertIn("capabilities", out)
        self.assertIn("doctor", out)


if __name__ == "__main__":
    unittest.main()
