#!/usr/bin/env python3
"""Full `#print axioms` sweep for every theorem/lemma in lean/HCSMath.

The kernel accepts a proof; this script checks the *axiom footprint* of every
declared proposition. It fails closed if:

- the Lean process fails or a declaration is missing from the output;
- a theorem depends on `sorryAx` (or any axiom outside the allowlist
  `propext`, `Classical.choice`, `Quot.sound`);
- the number of printed declarations differs from the number of parsed
  theorems (a silent partial sweep is not accepted).

Usage (from repo root):

    python scripts/axiom_sweep.py

Exit 0 = every declaration has an acceptable axiom footprint. The script is
intended for CI and for local pre-commit verification. It does not prove any
mathematical statement; it audits the axioms of statements that the kernel
has already accepted by `lake build`.
"""
from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import self_audit  # noqa: E402  (local repo module; shares the extractor)

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
DEPENDS_RE = re.compile(
    r"^'(?P<name>[^']+)' depends on axioms: \[(?P<axioms>.*)\]$"
)
CLEAN_RE = re.compile(r"^'(?P<name>[^']+)' does not depend on any axioms$")


def find_duplicate_names(entries: list[tuple[str, str]]) -> list[str]:
    """Return qualified names declared more than once (across any files)."""
    counts: dict[str, int] = {}
    for _file, qname in entries:
        counts[qname] = counts.get(qname, 0) + 1
    return sorted(qname for qname, count in counts.items() if count > 1)


def collect_theorems(root: Path) -> list[tuple[str, str]]:
    """Return (file, qualified_name) for every theorem/lemma, in order.

    F-H672 (SHWTY T2): the scan must not be able to *silently* drop files. It
    reads strictly (an unreadable file is an error, not an empty string) and
    refuses a nested directory layout instead of silently ignoring it, because
    the glob is intentionally flat.
    """
    lean_dir = root / "lean/HCSMath"
    nested = sorted(p.name for p in lean_dir.iterdir() if p.is_dir())
    if nested:
        raise ValueError(
            "unexpected nested directories under lean/HCSMath "
            f"{nested}: the axiom sweep scans a flat directory by design "
            "(F-H672); teach the sweep about the new layout first")
    found: list[tuple[str, str]] = []
    seen: set[tuple[str, str]] = set()
    for path in sorted(lean_dir.glob("*.lean")):
        try:
            text = path.read_text(encoding="utf-8")
        except OSError as exc:  # unreadable must fail closed (was silent "")
            raise ValueError(
                f"unreadable Lean source for sweep: {path.name}: {exc}") from exc
        blanked = self_audit._blank_comments_only(text)
        for qname, _digest in self_audit._theorem_statements(blanked):
            key = (path.name, qname)
            if key in seen:
                raise ValueError(f"duplicate theorem key in sweep input: {key}")
            seen.add(key)
            found.append(key)
    return found


def parse_output(output: str) -> tuple[dict[str, set[str] | None], list[str]]:
    """Parse #print axioms lines. A missing entry is represented by None.

    F-H673 (SHWTY T2): a declaration printed twice used to overwrite its own
    entry, so a duplicate line plus full coverage passed the count check. The
    duplicate is now a problem.
    """
    result: dict[str, set[str] | None] = {}
    problems: list[str] = []
    for line in output.splitlines():
        line = line.strip()
        if not line:
            continue
        clean = CLEAN_RE.match(line)
        if clean:
            name = clean.group("name")
            if name in result:
                problems.append(f"duplicate #print axioms line for {name}")
            result[name] = set()
            continue
        dep = DEPENDS_RE.match(line)
        if dep:
            name = dep.group("name")
            if name in result:
                problems.append(f"duplicate #print axioms line for {name}")
            raw = dep.group("axioms").strip()
            if raw.startswith("[") and raw.endswith("]"):
                raw = raw[1:-1]
            axioms = {a.strip().strip("'") for a in raw.split(",") if a.strip()}
            result[dep.group("name")] = axioms
            continue
        # Lean diagnostics/imports are not axiom footprints; ignore them but
        # keep the text for failure messages.
    return result, problems


def run_sweep(root: Path, lean_dir: Path | None = None) -> dict:
    root = root.resolve()
    lean_dir = (lean_dir or (root / "lean")).resolve()
    entries = collect_theorems(root)
    if not entries:
        return {"ok": False, "failures": ["no theorems found under lean/HCSMath"]}
    duplicates = find_duplicate_names(entries)
    if duplicates:
        return {
            "ok": False,
            "theorems": len(entries),
            "failures": ["duplicate theorem name(s): " + ", ".join(duplicates)],
        }

    lines = ["import HCSMath"]
    lines.extend(f"#print axioms {qname}" for _file, qname in entries)
    with tempfile.TemporaryDirectory(prefix=".axiom_sweep_", dir=lean_dir) as tmp:
        probe = Path(tmp) / "AxiomSweep.lean"
        probe.write_text("\n".join(lines) + "\n", encoding="utf-8")
        proc = subprocess.run(
            ["lake", "env", "lean", str(probe)],
            cwd=lean_dir,
            capture_output=True,
            text=True,
            timeout=3600,  # F-H673: bound the child instead of relying on CI
        )
        output = proc.stdout + "\n" + proc.stderr

    if proc.returncode != 0:
        return {
            "ok": False,
            "theorems": len(entries),
            "failures": [f"lean process exited {proc.returncode}",
                         output[-4000:]],
        }

    printed, _problems = parse_output(output)
    failures: list[str] = []
    failures.extend(_problems)  # F-H673: duplicate/malformed lines are failures
    missing = [qname for _file, qname in entries if qname not in printed]
    extra = [name for name in printed if name not in {q for _f, q in entries}]
    if missing:
        failures.append(f"{len(missing)} declarations missing from #print axioms output: "
                        + ", ".join(missing[:20]))
    if extra:
        failures.append(f"{len(extra)} unexpected declarations in output: "
                        + ", ".join(extra[:20]))

    axiom_usage: dict[str, set[str]] = {}
    for qname, axioms in printed.items():
        if axioms is None:
            continue
        bad = sorted(axioms - ALLOWED_AXIOMS)
        if bad:
            failures.append(f"{qname} depends on non-allowlisted axioms: {bad}")
        axiom_usage[qname] = axioms

    if len(printed) != len(entries):
        failures.append(f"sweep printed {len(printed)} declarations, expected {len(entries)}")

    return {
        "ok": not failures,
        "theorems": len(entries),
        "printed": len(printed),
        "missing": missing,
        "extra": extra,
        "failures": failures,
        "axiom_usage": {k: sorted(v) for k, v in sorted(axiom_usage.items())},
    }


def main(argv: list[str] | None = None) -> int:
    root_default = Path(__file__).resolve().parent.parent
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--root", type=Path, default=root_default)
    ap.add_argument("--lean-dir", type=Path, default=None)
    ap.add_argument("--json", action="store_true", help="print JSON only")
    args = ap.parse_args(argv)
    report = run_sweep(args.root, args.lean_dir)
    if args.json:
        print(json.dumps(report, indent=2, ensure_ascii=False))
    else:
        print(f"axiom sweep: {'OK' if report['ok'] else 'FAILED'} "
              f"({report.get('theorems', 0)} declarations)")
        for failure in report.get("failures", []):
            print(f" - {failure}")
    return 0 if report["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
