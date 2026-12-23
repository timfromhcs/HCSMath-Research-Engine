"""Tests for subprocess sandbox helpers (OQ-8 / Q-V17-43)."""
from __future__ import annotations

import sys

import pytest

from hcsmath.subprocess_utils import (
    make_resource_limits,
    sanitized_env,
    spawn_kwargs,
)


class TestSanitizedEnv:
    def test_strips_secrets(self, monkeypatch):
        monkeypatch.setenv("GITHUB_TOKEN", "secret123")
        monkeypatch.setenv("AWS_SECRET_KEY", "aws_secret")
        monkeypatch.setenv("PATH", "/usr/bin")
        env = sanitized_env()
        assert "GITHUB_TOKEN" not in env
        assert "AWS_SECRET_KEY" not in env
        assert env.get("PATH") == "/usr/bin"

    def test_keeps_allowlist(self, monkeypatch):
        monkeypatch.setenv("LANG", "en_US.UTF-8")
        monkeypatch.setenv("HOME", "/home/test")
        env = sanitized_env()
        assert env.get("LANG") == "en_US.UTF-8"
        assert env.get("HOME") == "/home/test"

    def test_extra_env_override(self, monkeypatch):
        monkeypatch.setenv("PATH", "/usr/bin")
        env = sanitized_env({"CUSTOM_VAR": "custom_value"})
        assert env.get("CUSTOM_VAR") == "custom_value"
        assert env.get("PATH") == "/usr/bin"

    def test_strips_token_patterns(self, monkeypatch):
        for key in ["MY_API_KEY", "DB_PASSWORD", "AUTH_TOKEN", "PRIVATE_KEY"]:
            monkeypatch.setenv(key, "secret")
        env = sanitized_env()
        for key in ["MY_API_KEY", "DB_PASSWORD", "AUTH_TOKEN", "PRIVATE_KEY"]:
            assert key not in env, f"{key} should be stripped"


class TestResourceLimits:
    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX only")
    def test_make_resource_limits_returns_callable(self):
        limits = make_resource_limits(memory_mb=512, cpu_seconds=30)
        assert callable(limits)

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX only")
    def test_make_resource_limits_none_memory(self):
        limits = make_resource_limits(memory_mb=None, cpu_seconds=10)
        assert callable(limits)

    @pytest.mark.skipif(sys.platform == "win32", reason="POSIX only")
    def test_limit_actually_caps_memory(self):
        """Verify RLIMIT_AS is actually set in the child."""
        import subprocess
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
        assert result.returncode == 0
        soft = int(result.stdout.strip())
        assert soft == 64 * 1024 * 1024, f"Expected 64MiB, got {soft}"

    def test_windows_returns_none(self):
        if sys.platform != "win32":
            pytest.skip("Windows-only test")
        limits = make_resource_limits(memory_mb=512)
        assert limits is None


class TestSpawnKwargs:
    def test_returns_env_and_preexec(self):
        kwargs = spawn_kwargs(memory_mb=256, extra_env={"TEST": "1"})
        assert "env" in kwargs
        assert kwargs["env"].get("TEST") == "1"
        if sys.platform != "win32":
            assert "preexec_fn" in kwargs
            assert callable(kwargs["preexec_fn"])

    def test_windows_no_preexec(self):
        if sys.platform != "win32":
            pytest.skip("Windows-only test")
        kwargs = spawn_kwargs(memory_mb=256)
        assert "preexec_fn" not in kwargs
        assert "env" in kwargs


class TestIntegration:
    def test_sandboxed_subprocess_runs(self):
        """End-to-end: spawn a Python process with sandbox limits."""
        import subprocess
        kwargs = spawn_kwargs(memory_mb=128)
        kwargs["timeout"] = 10
        result = subprocess.run(
            [sys.executable, "-c", "print('hello')"],
            capture_output=True, text=True,
            **kwargs,
        )
        assert result.returncode == 0
        assert "hello" in result.stdout

    def test_sandboxed_subprocess_timeout(self):
        """Verify wall-clock timeout kills runaway processes."""
        import subprocess
        kwargs = spawn_kwargs(memory_mb=128)
        kwargs["timeout"] = 1  # 1 second
        with pytest.raises(subprocess.TimeoutExpired):
            subprocess.run(
                [sys.executable, "-c", "import time; time.sleep(10)"],
                capture_output=True, text=True,
                **kwargs,
            )
