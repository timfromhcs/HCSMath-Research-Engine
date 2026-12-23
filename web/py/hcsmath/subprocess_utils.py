"""Subprocess isolation helpers (OQ-8 / G18 supply-chain hygiene).

Provides a sanitized environment for spawned Lean/Z3/REPL subprocesses:
strips non-essential variables (secrets, tokens, paths that could leak
credentials) while keeping the minimum needed for the tool to run.

Pure stdlib, no external dependencies.
"""
from __future__ import annotations
import os

# Variables to KEEP in subprocess environments. Everything else is stripped.
# This is an allowlist approach: fail closed (strip everything not listed).
_ALLOWED_ENV_KEYS = frozenset({
    # Locale/encoding (needed for correct text handling)
    "LANG", "LC_ALL", "LC_CTYPE", "PYTHONIOENCODING",
    # Path (needed to find executables)
    "PATH",
    # Home (needed by some tools for config/cache)
    "HOME", "USERPROFILE",
    # Temp directory
    "TMP", "TEMP", "TMPDIR",
    # System root (Windows)
    "SystemRoot", "WINDIR",
    # Python-specific
    "PYTHONPATH", "PYTHONHOME",
    # HCSMath-specific (explicitly set by the application)
    "HCSMATH_REPL_CMD", "HCSMATH_ATTEMPTS_LOG",
    # CI-specific (needed for CI runs)
    "CI", "GITHUB_ACTIONS", "GITHUB_WORKSPACE",
})

# Keys matching these patterns are ALWAYS stripped (secrets/credentials).
_ALWAYS_STRIP_PATTERNS = frozenset({
    "TOKEN", "SECRET", "KEY", "PASSWORD", "PASSWD", "CREDENTIAL",
    "AUTH", "API", "PRIVATE", "SIGNING", "SSH", "AWS", "AZURE",
    "GITHUB_TOKEN", "GH_TOKEN", "NPM_TOKEN", "PYPI_TOKEN",
})


def _should_strip(key: str) -> bool:
    """Return True if the environment variable should be stripped."""
    upper = key.upper()
    for pattern in _ALWAYS_STRIP_PATTERNS:
        if pattern in upper:
            return True
    return key not in _ALLOWED_ENV_KEYS


def sanitized_env(extra: dict[str, str] | None = None) -> dict[str, str]:
    """Build a sanitized environment for subprocess spawn.

    Strips secrets, tokens, and non-essential variables. Keeps only the
    allowlisted keys plus any explicitly provided in ``extra``.
    """
    env: dict[str, str] = {}
    for key, value in os.environ.items():
        if not _should_strip(key):
            env[key] = value
    if extra:
        env.update(extra)
    return env
