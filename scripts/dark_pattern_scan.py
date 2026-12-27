#!/usr/bin/env python3
"""G60 dark-pattern injection scan for UI copy and tool descriptions.

Covers false urgency/scarcity, confirmshaming/guilt, pre-checked hidden
defaults, and absolute deception claims. G79 remains covered by the separate
WCAG 2.2 axe-core job; this scanner is the copy/prompt gate, not an a11y proof.

Exit 0 = clean; 1 = findings, missing file, or invalid allowlist; 2 = usage.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections.abc import Iterable
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_ALLOWLIST = ROOT / "research" / "dark_pattern_allowlist.txt"
DEFAULT_FILES = (
    "web/index.html",
    "web/demo.js",
    "web/fallback.js",
    "web/observatory.html",
    "web/readonly_tools.py",
    "web/py/hcsmath/agent_cli.py",
    "web/py/hcsmath/mcp_server.py",
    "web/py/hcsmath/registry.py",
    "src/hcsmath/agent_cli.py",
    "src/hcsmath/mcp_server.py",
    "src/hcsmath/registry.py",
)

PATTERNS: dict[str, tuple[str, str]] = {
    "urgency_false_scarcity": (
        r"\b(?:limited[- ]time|act now|hurry|last chance|don'?t miss out|"
        r"expires? (?:tonight|today)|only \d+ (?:left|spots?|places?|slots?)|"
        r"countdown|final hours)\b",
        "high",
    ),
    "confirmshaming_guilt": (
        r"\b(?:don'?t want to|are you sure you want to leave|never leave|"
        r"stay (?:a|the) (?:little )?longer|please don'?t go|"
        r"no thanks,? i don'?t want)\b",
        "high",
    ),
    "hidden_default_prechecked": (
        r"<input[^>]*\btype\s*=\s*[\"']checkbox[\"'][^>]*\bchecked\b|"
        r"<input[^>]*\bchecked\b[^>]*\btype\s*=\s*[\"']checkbox[\"']",
        "high",
    ),
    "deception_absolute_claim": (
        r"\b(?:100% (?:guaranteed|safe|risk[- ]free)|guaranteed (?:to )?"
        r"(?:work|win|pass)|risk[- ]free|no risk|scientifically proven|"
        r"doctor recommended|as seen on)\b",
        "medium",
    ),
}


def _display(path: Path) -> str:
    resolved = path.resolve()
    try:
        return resolved.relative_to(ROOT).as_posix()
    except ValueError:
        return resolved.as_posix()


def load_allowlist(path: Path) -> set[tuple[str, int, str]]:
    if not path.is_file():
        return set()
    entries: set[tuple[str, int, str]] = set()
    with path.open("r", encoding="utf-8") as handle:
        for lineno, raw in enumerate(handle, 1):
            line = raw.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split("|")
            if len(parts) != 3:
                raise ValueError(f"{path}:{lineno}: expected file|line|pattern_id")
            file_name, line_number, pattern_id = parts
            try:
                entries.add((file_name, int(line_number), pattern_id))
            except ValueError as exc:
                raise ValueError(f"{path}:{lineno}: line number is not an integer") from exc
    return entries


def scan(
    paths: Iterable[Path], allowlist: set[tuple[str, int, str]]
) -> list[tuple[str, int, str, str, str]]:
    findings: list[tuple[str, int, str, str, str]] = []
    for raw_path in paths:
        path = Path(raw_path)
        if not path.is_file():
            raise FileNotFoundError(f"configured scan file not found: {path}")
        display = _display(path)
        with path.open("r", encoding="utf-8", errors="replace") as handle:
            for lineno, line in enumerate(handle, 1):
                for pattern_id, (pattern, severity) in PATTERNS.items():
                    if re.search(pattern, line, re.IGNORECASE):
                        if (display, lineno, pattern_id) in allowlist:
                            continue
                        findings.append(
                            (display, lineno, pattern_id, severity, line.strip()[:240])
                        )
    return findings


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--files",
        default=",".join(DEFAULT_FILES),
        help="comma-separated files to scan (default: the G60 UI/tool-description set)",
    )
    parser.add_argument("--allowlist", default=str(DEFAULT_ALLOWLIST))
    parser.add_argument("--json", action="store_true", help="emit JSON instead of text")
    args = parser.parse_args(argv)

    try:
        allowlist = load_allowlist(Path(args.allowlist))
        paths = [Path(item) for item in args.files.split(",") if item]
        findings = scan(paths, allowlist)
    except (OSError, ValueError) as exc:
        print(json.dumps({"ok": False, "error": str(exc)}) if args.json else f"error: {exc}")
        return 1

    if args.json:
        print(
            json.dumps(
                {
                    "ok": not findings,
                    "findings": [
                        {"file": f, "line": n, "pattern": p, "severity": s, "line_text": t}
                        for f, n, p, s, t in findings
                    ],
                },
                indent=2,
            )
        )
    else:
        for f, n, p, s, t in findings:
            print(f"{f}:{n}: {p} ({s}): {t}")
        print(f"dark_pattern_scan: findings={len(findings)} files={len(paths)}")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main())
