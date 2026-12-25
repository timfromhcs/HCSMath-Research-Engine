"""Tests for subprocess sandbox helpers (OQ-8 / Q-V17-43).

Uses unittest (CI runs `python -m unittest discover`), not pytest.
"""
from __future__ import annotations

import subprocess
import sys
import unittest

from hcsmath.subprocess_utils import (
    make_resource_limits,
    sanitized_env,
    spawn_kwargs,
)


class TestSanitizedEnv(unittest.TestCase):
    def test_strips_secrets(self):
        import os
        old = os.environ.copy()
        try:
            os.environ["GITHUB_TOKEN"] = "secret123"
            os.environ["AWS_SECRET_KEY"] = "aws_secret"
            os.environ["PATH"] = "/usr/bin"
            env = sanitized_env()
            self.assertNotIn("GITHUB_TOKEN", env)
            self.assertNotIn("AWS_SECRET_KEY", env)
            self.assertEqual(env.get("PATH"), "/usr/bin")
        finally:
            os.environ.clear()
            os.environ.update(old)

    def test_keeps_allowlist(self):
        import os
        old = os.environ.copy()
        try:
            os.environ["LANG"] = "en_US.UTF-8"
            os.environ["HOME"] = "/home/test"
            env = sanitized_env()
            self.assertEqual(env.get("LANG"), "en_US.UTF-8")
            self.assertEqual(env.get("HOME"), "/home/test")
        finally:
            os.environ.clear()
            os.environ.update(old)

    def test_extra_env_override(self):
        import os
        old = os.environ.copy()
        try:
            os.environ["PATH"] = "/usr/bin"
            env = sanitized_env({"CUSTOM_VAR": "custom_value"})
            self.assertEqual(env.get("CUSTOM_VAR"), "custom_value")
            self.assertEqual(env.get("PATH"), "/usr/bin")
        finally:
            os.environ.clear()
            os.environ.update(old)

    def test_strips_token_patterns(self):
        import os
        old = os.environ.copy()
        try:
            for key in ["MY_API_KEY", "DB_PASSWORD", "AUTH_TOKEN", "PRIVATE_KEY"]:
                os.environ[key] = "secret"
            env = sanitized_env()
            for key in ["MY_API_KEY", "DB_PASSWORD", "AUTH_TOKEN", "PRIVATE_KEY"]:
                self.assertNotIn(key, env, f"{key} should be stripped")
        finally:
            os.environ.clear()
            os.environ.update(old)


class TestResourceLimits(unittest.TestCase):
    @unittest.skipIf(sys.platform == "win32", "POSIX only")
    def test_make_resource_limits_returns_callable(self):
        limits = make_resource_limits(memory_mb=512, cpu_seconds=30)
        self.assertTrue(callable(limits))

    @unittest.skipIf(sys.platform == "win32", "POSIX only")
    def test_make_resource_limits_none_memory(self):
        limits = make_resource_limits(memory_mb=None, cpu_seconds=10)
        self.assertTrue(callable(limits))

    @unittest.skipIf(sys.platform == "win32", "POSIX only")
    def test_limit_actually_caps_memory(self):
        limits = make_resource_limits(memory_mb=64)  # 64 MiB
        code = (
            "import resource;"
            "soft, hard = resource.getrlimit(resource.RLIMIT_AS);"
            "print(soft)"
        )
        result = subprocess.run(
            [sys.executable, "-c", code],
            capture_output=True, text=True,
            preexec_fn=limits,
        )
        self.assertEqual(result.returncode, 0)
        soft = int(result.stdout.strip())
        self.assertEqual(soft, 64 * 1024 * 1024,
                         f"Expected 64MiB, got {soft}")

    def test_windows_returns_none(self):
        if sys.platform != "win32":
            self.skipTest("Windows-only test")
        limits = make_resource_limits(memory_mb=512)
        self.assertIsNone(limits)


class TestSpawnKwargs(unittest.TestCase):
    def test_returns_env_and_preexec(self):
        kwargs = spawn_kwargs(memory_mb=256, extra_env={"TEST": "1"}, timeout_s=5)
        self.assertIn("env", kwargs)
        self.assertEqual(kwargs["env"].get("TEST"), "1")
        self.assertEqual(kwargs["timeout"], 5)
        if sys.platform != "win32":
            self.assertIn("preexec_fn", kwargs)
            self.assertTrue(callable(kwargs["preexec_fn"]))

    def test_windows_no_preexec(self):
        if sys.platform != "win32":
            self.skipTest("Windows-only test")
        kwargs = spawn_kwargs(memory_mb=256)
        self.assertNotIn("preexec_fn", kwargs)
        self.assertIn("env", kwargs)


class TestIntegration(unittest.TestCase):
    def test_sandboxed_subprocess_runs(self):
        kwargs = spawn_kwargs(memory_mb=128, timeout_s=10)
        result = subprocess.run(
            [sys.executable, "-c", "print('hello')"],
            capture_output=True, text=True,
            **kwargs,
        )
        self.assertEqual(result.returncode, 0)
        self.assertIn("hello", result.stdout)

    def test_sandboxed_subprocess_timeout(self):
        kwargs = spawn_kwargs(memory_mb=128, timeout_s=1)  # 1 second
        with self.assertRaises(subprocess.TimeoutExpired):
            subprocess.run(
                [sys.executable, "-c", "import time; time.sleep(10)"],
                capture_output=True, text=True,
                **kwargs,
            )


if __name__ == "__main__":
    unittest.main()
