#!/usr/bin/env python3
"""Manual mutation probe for translator.py and counterexample.py (OQ-11).

This is a bounded research probe, not a mutation-score gate. It exports HEAD
with ``git archive`` into a temporary directory, applies one source mutation at
a time, and runs the existing translator/counterexample tests against that
export. A zero pytest exit code means the mutant survived this probe; a nonzero
exit code means it was caught by the test suite.

Usage:
  .venv/Scripts/python.exe scripts/mutation_probe.py \
      --report research/MUTATION_PROBE_2026-12-25.md
"""
from __future__ import annotations

import argparse
import io
import json
import os
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEST_FILES = ["tests/test_translator.py", "tests/test_counterexample.py"]
MUTATIONS = [
    (
        "translator-eq-becomes-le",
        "src/hcsmath/translator.py",
        'cls = {"=": Eq, "<=": Le, "≤": Le, "<": Lt, "|": Divides, "∣": Divides}.get(op)',
        'cls = {"=": Le, "<=": Le, "≤": Le, "<": Lt, "|": Divides, "∣": Divides}.get(op)',
    ),
    (
        "translator-neq-guard-changed",
        "src/hcsmath/translator.py",
        'if op == "≠":',
        'if op == "=":',
    ),
    (
        "counterexample-le-strict",
        "src/hcsmath/counterexample.py",
        "if isinstance(node, Le): return evaluate(node.left, env, bound, _budget) <= evaluate(node.right, env, bound, _budget)",
        "if isinstance(node, Le): return evaluate(node.left, env, bound, _budget) < evaluate(node.right, env, bound, _budget)",
    ),
    (
        "counterexample-eq-inverted",
        "src/hcsmath/counterexample.py",
        "if isinstance(node, Eq): return evaluate(node.left, env, bound, _budget) == evaluate(node.right, env, bound, _budget)",
        "if isinstance(node, Eq): return evaluate(node.left, env, bound, _budget) != evaluate(node.right, env, bound, _budget)",
    ),
]


def _export_head(destination: Path) -> None:
    archive = subprocess.run(
        ["git", "archive", "HEAD"], cwd=ROOT, check=True, capture_output=True
    ).stdout
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
        tar.extractall(destination)


def _version_commit() -> tuple[str, str]:
    version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
    commit = subprocess.run(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, check=True,
        capture_output=True, text=True,
    ).stdout.strip()
    return version, commit


def _run_probe() -> list[dict]:
    results = []
    with tempfile.TemporaryDirectory(prefix="hcsmath-mutation-probe-") as td:
        root = Path(td)
        _export_head(root)
        for label, relative, old, new in MUTATIONS:
            path = root / relative
            original = path.read_text(encoding="utf-8")
            if original.count(old) != 1:
                raise RuntimeError(f"mutation anchor not unique for {label}")
            path.write_text(original.replace(old, new, 1), encoding="utf-8")
            env = dict(os.environ)
            env["PYTHONPATH"] = str(root / "src")
            try:
                proc = subprocess.run(
                    [sys.executable, "-m", "pytest", "-q", *TEST_FILES],
                    cwd=root,
                    env=env,
                    capture_output=True,
                    text=True,
                    timeout=180,
                )
                exit_code = proc.returncode
                output_tail = (proc.stdout + proc.stderr)[-1200:]
            except subprocess.TimeoutExpired:
                exit_code = "timeout"
                output_tail = "pytest timed out after 180s"
            finally:
                path.write_text(original, encoding="utf-8")
            results.append({
                "label": label,
                "file": relative,
                "pytest_exit": exit_code,
                "survived": exit_code == 0,
                "output_tail": output_tail,
            })
            print(json.dumps(results[-1], ensure_ascii=False), flush=True)
    return results


def _report(results: list[dict], version: str, commit: str) -> str:
    survived = sum(bool(r["survived"]) for r in results)
    rows = "\n".join(
        f"| {r['label']} | `{r['file']}` | {r['pytest_exit']} | "
        f"{'survived' if r['survived'] else 'caught'} |"
        for r in results
    )
    return f"""# Manual mutation probe — translator and counterexample (2026-12-25)

- Version: `{version}`
- Commit: `{commit}`

OQ-11 bounded research probe; **not a mutation-score gate**.

## Method

- Exported `HEAD` with `git archive` into a temporary directory.
- Applied four single-point source mutations one at a time.
- Ran `.venv/Scripts/python.exe -m pytest -q tests/test_translator.py tests/test_counterexample.py`
  with `PYTHONPATH` pointing to the mutated export's `src`.
- A zero pytest exit code is recorded as `survived`; nonzero as `caught`.
  Output tails are retained in the raw JSON below for diagnosis.

## Results

| Mutation | File | pytest exit | Result |
|---|---|---:|---|
{rows}

**Survival rate in this probe:** {survived}/{len(results)} = {survived / len(results):.1%}

Raw metrics: `{json.dumps(results, ensure_ascii=False, sort_keys=True)}`

## Scope and decision

This is a manual probe for suspicious assertions, not a universal coverage or
mutation threshold. Full per-minor mutation-survival tracking remains deferred;
no CI gate was added. The probe uses the existing test suite and does not prove
that untested behavior is correct.
"""


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--report",
        type=Path,
        default=ROOT / "research" / "MUTATION_PROBE_2026-12-25.md",
        help="Markdown report path",
    )
    args = parser.parse_args()
    results = _run_probe()
    version, commit = _version_commit()
    args.report.parent.mkdir(parents=True, exist_ok=True)
    args.report.write_text(_report(results, version, commit), encoding="utf-8")
    sidecar = args.report.with_suffix(".json")
    sidecar.write_text(json.dumps({
        "version": version,
        "commit": commit,
        "results": results,
    }, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(f"Report written to {args.report}")
    print(f"JSON record written to {sidecar}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
