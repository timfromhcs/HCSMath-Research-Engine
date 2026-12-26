#!/usr/bin/env python3
"""Q-V23-5: YAML-parse and validate every GitHub workflow in CI.

Every file under ``.github/workflows/`` must parse as a YAML mapping with a
trigger (``on``) and a non-empty ``jobs`` mapping. The gate fails closed:
a missing workflows directory, zero workflow files, a missing PyYAML, or any
unparseable/invalid workflow is a hard failure (exit 1), never a silent pass.

Usage:
    python scripts/validate_workflows.py [--root .]
"""
from __future__ import annotations

import argparse
from pathlib import Path


def validate(root: Path) -> list[str]:
    """Return a list of problems; an empty list means all workflows are valid."""
    try:
        import yaml
    except ImportError:
        return ["PyYAML unavailable - refusing to validate workflows "
                "without a real YAML parse"]
    wf_dir = root / ".github" / "workflows"
    if not wf_dir.is_dir():
        return [f"no workflows directory: {wf_dir}"]
    files = sorted(wf_dir.glob("*.yml")) + sorted(wf_dir.glob("*.yaml"))
    if not files:
        return ["no workflow files under .github/workflows "
                "(the validation would pass vacuously)"]
    problems: list[str] = []
    for f in files:
        try:
            text = f.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            problems.append(f"{f.name}: unreadable: {exc}")
            continue
        try:
            doc = yaml.safe_load(text)
        except yaml.YAMLError as exc:
            problems.append(f"{f.name}: YAML unparseable: {exc}")
            continue
        if not isinstance(doc, dict):
            problems.append(f"{f.name}: top level is not a mapping "
                            "(empty or scalar document)")
            continue
        # YAML 1.1 (PyYAML): the key `on` parses as boolean True.
        triggers = doc.get("on", doc.get(True))
        if triggers is None:
            problems.append(f"{f.name}: missing 'on' trigger")
        jobs = doc.get("jobs")
        if not isinstance(jobs, dict) or not jobs:
            problems.append(f"{f.name}: missing or empty 'jobs' mapping")
    pages = wf_dir / "pages.yml"
    if pages.is_file():
        try:
            pages_doc = yaml.safe_load(pages.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, yaml.YAMLError) as exc:
            problems.append(f"pages.yml: unreadable/invalid: {exc}")
        else:
            triggers = (pages_doc.get("on", pages_doc.get(True))
                        if isinstance(pages_doc, dict) else None)
            if not isinstance(triggers, dict) or "workflow_run" not in triggers:
                problems.append("pages.yml: deploys must be gated by workflow_run on CI")
            else:
                run = triggers["workflow_run"]
                if not isinstance(run, dict) or "CI" not in run.get("workflows", []):
                    problems.append("pages.yml: workflow_run must watch the CI workflow")
            jobs = pages_doc.get("jobs", {}) if isinstance(pages_doc, dict) else {}
            deploy = jobs.get("deploy", {}) if isinstance(jobs, dict) else {}
            condition = str(deploy.get("if", ""))
            for required in ("conclusion == 'success'", "event == 'push'",
                             "head_branch == 'main'"):
                if required not in condition:
                    problems.append(f"pages.yml: deploy condition missing {required}")
            if "github.event.workflow_run.head_sha" not in pages.read_text(encoding="utf-8"):
                problems.append("pages.yml: checkout must use the CI head_sha")
    return problems


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path,
                    default=Path(__file__).resolve().parent.parent)
    args = ap.parse_args(argv)
    problems = validate(args.root.resolve())
    for p in problems:
        print(f"FAIL {p}")
    if problems:
        print(f"workflows: INVALID ({len(problems)} problem(s))")
        return 1
    print("workflows: OK")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
