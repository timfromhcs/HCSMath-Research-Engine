#!/usr/bin/env python3
"""Append bounded operating-telemetry snapshots for Q-V17-57.

The output is JSONL with one snapshot per invocation. Snapshots contain corpus
counts, attempt outcomes, recent CI runs, installed dependency inventory, and
memory/power context. They are measurements only: no proof claim and no final
30-day operating-report verdict. Energy consumption is marked unavailable
unless a direct measurement exists; a power plan is context, not energy use.

Usage:
  python scripts/operating_telemetry.py --output telemetry.jsonl
  python scripts/operating_telemetry.py --output telemetry.jsonl --no-ci
"""
from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import os
import re
import subprocess
from datetime import datetime, timezone
from pathlib import Path

import ci_ledger
import self_audit

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_REPO = "timfromhcs/HCSMath-Research-Engine"
SCHEMA = "hcsmath-operating-telemetry-v1"
CI_FAILED = {
    "action_required",
    "cancelled",
    "failure",
    "stale",
    "startup_failure",
    "timed_out",
}
ENERGY_UNAVAILABLE = {
    "status": "unavailable",
    "detail": "No direct energy-consumption measurement; power context is not energy use.",
}


def corpus_snapshot(root: Path) -> dict:
    """Return live corpus counts using the repository's canonical counters."""
    try:
        version_path = root / "VERSION"
        version = (
            version_path.read_text(encoding="utf-8").strip()
            if version_path.is_file()
            else "unknown"
        )
        return {
            "status": "ok",
            "theorems": self_audit.count_theorems(root),
            "test_methods": self_audit.count_tests(root),
            "version": version,
        }
    except (OSError, ValueError) as exc:
        return {"status": "error", "detail": str(exc)[:300]}


def _path_key(path: Path) -> str:
    try:
        resolved = path.resolve()
    except OSError:
        resolved = Path(os.path.abspath(os.fspath(path)))
    return os.path.normcase(os.fspath(resolved))


def is_attempt_output_path(path: Path, root: Path) -> bool:
    """Return whether an output path would overwrite an attempt ledger."""
    output = _path_key(path)
    ledger = _path_key(root / "research" / "ledger")
    stability = _path_key(root / "research" / "stability")
    if os.path.dirname(output) == ledger and output.endswith(".jsonl"):
        return True
    return (
        output.startswith(stability + os.sep)
        and os.path.basename(output).startswith("attempts")
        and output.endswith(".jsonl")
    )


def attempt_summary(root: Path, exclude_path: Path | None = None) -> dict:
    """Summarize attempt JSONL records without counting telemetry snapshots."""
    paths = sorted((root / "research" / "ledger").glob("*.jsonl"))
    paths += sorted((root / "research" / "stability").glob("**/attempts*.jsonl"))
    excluded = _path_key(exclude_path) if exclude_path is not None else None
    paths = [path for path in paths if _path_key(path) != excluded]
    outcomes: dict[str, int] = {}
    records = 0
    corrupt = 0
    for path in paths:
        try:
            with path.open("r", encoding="utf-8") as handle:
                for line in handle:
                    if not line.strip():
                        continue
                    try:
                        record = json.loads(line)
                    except json.JSONDecodeError:
                        corrupt += 1
                        continue
                    if not isinstance(record, dict):
                        corrupt += 1
                        continue
                    records += 1
                    outcome = str(record.get("outcome", "unknown"))
                    outcomes[outcome] = outcomes.get(outcome, 0) + 1
        except (OSError, UnicodeDecodeError):
            corrupt += 1
    normalized_outcomes: dict[str, int] = {}
    for outcome, count in outcomes.items():
        normalized = outcome.strip().lower()
        normalized_outcomes[normalized] = normalized_outcomes.get(normalized, 0) + count
    failed_names = {"fail", "failed", "failure"}
    blocked_names = {"block", "blocked"}
    failed = sum(
        count
        for outcome, count in normalized_outcomes.items()
        if outcome in failed_names
    )
    blocked = sum(
        count
        for outcome, count in normalized_outcomes.items()
        if outcome in blocked_names
    )
    closed = normalized_outcomes.get("closed", 0)
    denominator = records or 1
    return {
        "status": "ok",
        "files": len(paths),
        "records": records,
        "corrupt_lines": corrupt,
        "by_outcome": dict(sorted(outcomes.items())),
        "closed_rate": closed / denominator if records else 0.0,
        "failed_rate": failed / denominator if records else 0.0,
        "blocked_rate": blocked / denominator if records else 0.0,
    }


def ci_snapshot(repo: str, limit: int) -> dict:
    """Return recent CI runs with durations and failing-job visibility."""
    try:
        runs, jobs_by_run = ci_ledger.fetch(repo, limit)
    except (RuntimeError, OSError, json.JSONDecodeError) as exc:
        return {"status": "unavailable", "detail": str(exc)[:300]}
    rows = []
    for run in runs:
        run_id = str(run.get("databaseId", "unknown"))
        jobs = jobs_by_run.get(run_id, [])
        failed_jobs = [
            str(job.get("name", "unknown"))
            for job in jobs
            if job.get("name") == "<jobs-fetch-failed>"
            or job.get("conclusion") in CI_FAILED
        ]
        rows.append({
            "id": run_id,
            "name": str(run.get("name", "unknown")),
            "status": str(run.get("status", "unknown")),
            "conclusion": run.get("conclusion"),
            "head_sha": run.get("headSha"),
            "duration_seconds": ci_ledger._duration_seconds(
                run.get("createdAt"), run.get("updatedAt")
            ),
            "failed_jobs": failed_jobs,
        })
    return {"status": "ok", "runs": rows}


def dependency_inventory() -> dict:
    """Return a sorted installed-distribution inventory for change detection."""
    packages = []
    try:
        for dist in importlib.metadata.distributions():
            metadata = dist.metadata
            name = metadata.get("Name") if metadata else None
            if name:
                packages.append([name, dist.version])
    except (OSError, ValueError) as exc:
        return {"status": "error", "detail": str(exc)[:300]}
    packages.sort(key=lambda item: (item[0].lower(), item[1]))
    payload = json.dumps(packages, separators=(",", ":")).encode("utf-8")
    return {
        "status": "ok",
        "package_count": len(packages),
        "inventory_sha256": hashlib.sha256(payload).hexdigest(),
        "packages": packages,
    }


def parse_statm(text: str, page_size: int) -> int:
    """Convert Linux /proc/self/statm to current RSS bytes."""
    fields = text.split()
    if len(fields) < 2 or page_size <= 0:
        raise ValueError("invalid statm data")
    return int(fields[1]) * page_size


def memory_snapshot() -> dict:
    """Return current-process RSS where the platform exposes it."""
    try:
        if os.name == "nt":
            import ctypes
            from ctypes import wintypes

            class PROCESS_MEMORY_COUNTERS(ctypes.Structure):
                _fields_ = [
                    ("cb", wintypes.DWORD),
                    ("PageFaultCount", wintypes.DWORD),
                    ("PeakWorkingSetSize", ctypes.c_size_t),
                    ("WorkingSetSize", ctypes.c_size_t),
                    ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                    ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                    ("PagefileUsage", ctypes.c_size_t),
                    ("PeakPagefileUsage", ctypes.c_size_t),
                ]

            counters = PROCESS_MEMORY_COUNTERS()
            counters.cb = ctypes.sizeof(counters)
            kernel32 = ctypes.windll.kernel32
            kernel32.GetCurrentProcess.argtypes = []
            kernel32.GetCurrentProcess.restype = wintypes.HANDLE
            process = kernel32.GetCurrentProcess()
            psapi = ctypes.windll.psapi
            psapi.GetProcessMemoryInfo.argtypes = [
                wintypes.HANDLE,
                ctypes.POINTER(PROCESS_MEMORY_COUNTERS),
                wintypes.DWORD,
            ]
            psapi.GetProcessMemoryInfo.restype = wintypes.BOOL
            ok = psapi.GetProcessMemoryInfo(
                process, ctypes.byref(counters), counters.cb
            )
            if not ok:
                return {"status": "unavailable", "detail": "GetProcessMemoryInfo failed"}
            return {
                "status": "ok",
                "current_rss_bytes": int(counters.WorkingSetSize),
                "source": "GetProcessMemoryInfo",
            }
        statm = Path("/proc/self/statm").read_text(encoding="utf-8")
        return {
            "status": "ok",
            "current_rss_bytes": parse_statm(statm, os.sysconf("SC_PAGE_SIZE")),
            "source": "/proc/self/statm",
        }
    except (OSError, ValueError, AttributeError) as exc:
        return {"status": "unavailable", "detail": str(exc)[:300]}


def parse_powercfg_active_scheme(text: str) -> dict:
    """Parse GUID and display name from localized powercfg output."""
    guid = re.search(
        r"\b[0-9a-fA-F]{8}-[0-9a-fA-F]{4}-[0-9a-fA-F]{4}-"
        r"[0-9a-fA-F]{4}-[0-9a-fA-F]{12}\b",
        text,
    )
    name = re.search(r"\(([^)]+)\)", text)
    return {
        "guid": guid.group(0) if guid else None,
        "name": name.group(1) if name else None,
    }


def power_snapshot() -> dict:
    """Return power context only; this is not an energy measurement."""
    if os.name == "nt":
        try:
            result = subprocess.run(
                ["powercfg", "/getactivescheme"],
                capture_output=True,
                text=True,
                timeout=15,
            )
            if result.returncode != 0:
                return {"status": "unavailable", "detail": result.stderr.strip()[:300]}
            return {
                "status": "ok",
                "active_scheme": parse_powercfg_active_scheme(result.stdout),
                "source": "powercfg /getactivescheme",
            }
        except (OSError, subprocess.TimeoutExpired) as exc:
            return {"status": "unavailable", "detail": str(exc)[:300]}
    try:
        supplies = Path("/sys/class/power_supply")
        batteries = []
        for supply in sorted(supplies.iterdir()):
            if (supply / "type").read_text(encoding="utf-8").strip() != "Battery":
                continue
            entry = {"name": supply.name}
            for field in ("capacity", "status"):
                path = supply / field
                if path.is_file():
                    entry[field] = path.read_text(encoding="utf-8").strip()
            batteries.append(entry)
        return {"status": "ok", "batteries": batteries, "source": "/sys/class/power_supply"}
    except (OSError, StopIteration) as exc:
        return {"status": "unavailable", "detail": str(exc)[:300]}


def build_snapshot(
    root: Path,
    repo: str = DEFAULT_REPO,
    ci_limit: int = 5,
    include_ci: bool = True,
    now: str | None = None,
    exclude_path: Path | None = None,
) -> dict:
    """Build one honest telemetry snapshot."""
    return {
        "schema": SCHEMA,
        "timestamp_utc": now or datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "corpus": corpus_snapshot(root),
        "attempts": attempt_summary(root, exclude_path=exclude_path),
        "ci": ci_snapshot(repo, ci_limit) if include_ci else {"status": "skipped"},
        "dependencies": dependency_inventory(),
        "memory": memory_snapshot(),
        "power": power_snapshot(),
        "energy": dict(ENERGY_UNAVAILABLE),
        "honesty": "Telemetry only; not a proof claim or final operating-report verdict.",
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True, help="JSONL file to append")
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root")
    parser.add_argument("--repo", default=DEFAULT_REPO, help="GitHub repository for CI telemetry")
    parser.add_argument("--ci-limit", type=int, default=5, help="Maximum recent CI runs")
    parser.add_argument("--no-ci", action="store_true", help="Skip CI collection")
    args = parser.parse_args(argv)
    if args.ci_limit < 1 or args.ci_limit > 100:
        parser.error("--ci-limit must be 1..100")
    if is_attempt_output_path(args.output, args.root):
        parser.error("--output must not target an attempt ledger JSONL path")
    snapshot = build_snapshot(
        args.root,
        repo=args.repo,
        ci_limit=args.ci_limit,
        include_ci=not args.no_ci,
        exclude_path=args.output,
    )
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("a", encoding="utf-8") as handle:
        handle.write(json.dumps(snapshot, sort_keys=True, allow_nan=False) + "\n")
    print(f"wrote telemetry snapshot to {args.output}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
