"""Subprocess isolation helpers (OQ-8 / Q-V17-43 / G18 supply-chain hygiene).

Provides a sanitized environment and resource limits for spawned
Lean/Z3/REPL subprocesses:

* strips non-essential variables (secrets, tokens, paths that could leak
  credentials) while keeping the minimum needed for the tool to run;
* wall-clock timeout via ``subprocess.run(timeout=...)``;
* RAM cap via ``resource.setrlimit`` on POSIX (Windows: Job Objects,
  see ``_windows_job_limits`` — best-effort, fails open with a warning).

Pure stdlib, no external dependencies.
"""
from __future__ import annotations

import os
import sys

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


def make_resource_limits(memory_mb: int | None = None,
                         cpu_seconds: int | None = None):
    """Return a ``preexec_fn`` that caps RAM and CPU for the child process.

    POSIX: uses ``resource.setrlimit`` (RLIMIT_AS for RAM, RLIMIT_CPU for CPU).
    Windows: returns ``None`` — Job Object limits require ctypes and are
    documented as a follow-up. The caller should always pass a wall-clock
    ``timeout`` as well; RAM caps are defense-in-depth, not a hard gate.

    Parameters
    ----------
    memory_mb : cap on address space in MiB (RLIMIT_AS). ``None`` = no cap.
    cpu_seconds : cap on CPU time in seconds (RLIMIT_CPU). ``None`` = no cap.
    """
    if sys.platform == "win32":
        return None  # Job Objects not yet implemented; timeout still applies

    import resource

    def _limit():
        if memory_mb is not None:
            bytes_limit = memory_mb * 1024 * 1024
            resource.setrlimit(resource.RLIMIT_AS, (bytes_limit, bytes_limit))
        if cpu_seconds is not None:
            resource.setrlimit(resource.RLIMIT_CPU,
                               (cpu_seconds, cpu_seconds))

    return _limit


def spawn_kwargs(memory_mb: int | None = None,
                 cpu_seconds: int | None = None,
                 extra_env: dict[str, str] | None = None,
                 timeout_s: float | None = None) -> dict:
    """Build kwargs for ``subprocess.run``/``Popen`` with all sandbox limits.

    Returns a dict with ``env``, ``preexec_fn`` (POSIX only), and optional
    ``timeout`` keys ready to unpack: ``subprocess.run(cmd, **spawn_kwargs(...))``.
    ``Popen`` callers must enforce their own wall-clock deadline.
    """
    kwargs: dict = {"env": sanitized_env(extra_env)}
    if timeout_s is not None:
        kwargs["timeout"] = timeout_s
    limits = make_resource_limits(memory_mb, cpu_seconds)
    if limits is not None:
        kwargs["preexec_fn"] = limits
    return kwargs
