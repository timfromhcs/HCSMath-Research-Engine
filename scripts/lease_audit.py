#!/usr/bin/env python3
"""G54/G80 branch lease/rollback audit.

Reads ``research/branches/leases.jsonl`` (JSONL; # comments allowed). Each
entry must be a feature-branch lease with an expiry and a revert commit that
exists and is an ancestor of HEAD. A missing/empty ledger is OK until the
first lease is recorded. Exit 0 = clean; 1 = lease error or bad commit; 2 =
usage.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_LEASES = ROOT / "research" / "branches" / "leases.jsonl"
REQUIRED_KEYS = (
    "schema_version",
    "branch",
    "created_at",
    "expires_at",
    "owner",
    "purpose",
    "revert_commit",
)
BRANCH_RE = re.compile(r"^[A-Za-z0-9._/-]+$")
SHA_RE = re.compile(r"^[0-9a-fA-F]{7,64}$")
PROTECTED_BRANCHES = {"main", "master", "develop"}


def _parse_ts(value: str) -> datetime:
    text = value[:-1] + "+00:00" if value.endswith("Z") else value
    parsed = datetime.fromisoformat(text)
    if parsed.tzinfo is None:
        raise ValueError("timestamp must include a timezone offset")
    return parsed


def _validate(value: Any, source: str) -> dict[str, Any]:
    if not isinstance(value, dict):
        raise ValueError(f"{source}: entry must be a JSON object")
    missing = [key for key in REQUIRED_KEYS if key not in value]
    if missing:
        raise ValueError(f"{source}: missing required keys: {', '.join(missing)}")
    if value["schema_version"] != 1:
        raise ValueError(f"{source}: unsupported schema_version {value['schema_version']!r}")
    branch = value["branch"]
    if not isinstance(branch, str) or not BRANCH_RE.fullmatch(branch):
        raise ValueError(f"{source}: invalid branch name {branch!r}")
    if branch in PROTECTED_BRANCHES:
        raise ValueError(f"{source}: protected branch {branch!r} cannot hold a lease")
    for key in ("owner", "purpose"):
        if not isinstance(value[key], str) or not value[key]:
            raise ValueError(f"{source}: {key} must be a non-empty string")
    if not isinstance(value["revert_commit"], str) or not SHA_RE.fullmatch(
        value["revert_commit"]
    ):
        raise ValueError(f"{source}: revert_commit must be a 7-64 char git SHA")
    created = _parse_ts(value["created_at"])
    expires = _parse_ts(value["expires_at"])
    if expires <= created:
        raise ValueError(f"{source}: expires_at must be after created_at")
    if expires <= datetime.now(UTC):
        raise ValueError(f"{source}: lease expired at {value['expires_at']}")
    return value


def load_leases(path: Path) -> tuple[list[dict[str, Any]], list[str]]:
    if not path.is_file():
        return [], []
    entries: list[dict[str, Any]] = []
    errors: list[str] = []
    branches: set[str] = set()
    with path.open("r", encoding="utf-8") as handle:
        for lineno, raw in enumerate(handle, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            source = f"{path}:{lineno}"
            try:
                entry = _validate(json.loads(line), source)
            except (json.JSONDecodeError, ValueError) as exc:
                errors.append(str(exc))
                continue
            if entry["branch"] in branches:
                errors.append(f"{source}: duplicate branch {entry['branch']!r}")
                continue
            branches.add(entry["branch"])
            entries.append(entry)
    return entries, errors


def _git(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", *args],
        cwd=ROOT,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )


def check_commits(entries: list[dict[str, Any]]) -> list[str]:
    errors: list[str] = []
    for entry in entries:
        sha = entry["revert_commit"]
        resolved = _git("rev-parse", "--verify", f"{sha}^{{commit}}")
        if resolved.returncode != 0:
            errors.append(f"{entry['branch']}: revert commit {sha} does not exist")
            continue
        ancestor = _git("merge-base", "--is-ancestor", sha, "HEAD")
        if ancestor.returncode != 0:
            errors.append(f"{entry['branch']}: revert commit {sha} is not an ancestor of HEAD")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--leases", default=str(DEFAULT_LEASES))
    parser.add_argument(
        "--no-check-commits",
        action="store_true",
        help="skip git commit/ancestor checks (tests/offline use)",
    )
    parser.add_argument("--json", action="store_true")
    args = parser.parse_args(argv)

    entries, errors = load_leases(Path(args.leases))
    if not args.no_check_commits:
        errors.extend(check_commits(entries))

    if args.json:
        print(
            json.dumps(
                {
                    "ok": not errors,
                    "leases": len(entries),
                    "errors": errors,
                },
                indent=2,
            )
        )
    else:
        for error in errors:
            print(f"lease_audit: {error}", file=sys.stderr)
        print(f"lease_audit: leases={len(entries)} errors={len(errors)}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
