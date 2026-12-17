#!/usr/bin/env python3
"""Problem hunt in one command: fidelity + bounded search (+Z3/LLM).

Built for problem hunting (Lead/Helper workflow): given a statement
(natural-language subset or Lean subset), produce one JSON report:
parsed Lean form, proposition hash, fidelity verdict, bounded
counterexample result, optional Z3 result, optional local-LLM
tactic proposals (unverified), and optionally append attempt
records to a JSONL log for later premise-ranking analysis.

Nothing here proves anything: `formally_verified` is always False.
Exit codes: 0 = hunt completed (any outcome), 2 = parse error,
3 = evaluation limit exceeded (F-H14, distinct from parse failure).
Usage:
  python3 scripts/hunt.py "for all natural n, n + 1 = n" --bound 50
  python3 scripts/hunt.py "∀ n : Nat, n + 1 = n" --lean --z3 --llm
"""
from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from hcsmath.ast_nodes import proposition_hash  # noqa: E402
from hcsmath.counterexample import EvaluationLimitError, search_counterexample  # noqa: E402
from hcsmath.fidelity import check_fidelity  # noqa: E402
from hcsmath.translator import parse_lean, parse_natural_language, to_lean  # noqa: E402


def hunt_report(statement: str, fmt: str = "natural_language", bound: int = 50,
                use_z3: bool = False, use_llm: bool = False,
                attempt_log: str | Path | None = None,
                llm_transport=None) -> dict:
    parser = {"natural_language": parse_natural_language,
              "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    ast = parser(statement)
    lean = to_lean(ast)
    fid = check_fidelity(ast, lean)
    ce = search_counterexample(ast, bound=bound)
    report = {
        "lean_statement": lean,
        "proposition_hash": proposition_hash(ast),
        "fidelity_ok": fid.ok,
        "differences": fid.differences,
        "counterexample": asdict(ce),
        "formally_verified": False,
        "note": "Hunt report only: bounded/pipeline evidence, never a proof.",
    }
    if use_z3:
        try:
            from hcsmath.z3backend import z3_counterexample_search
            report["z3"] = asdict(
                z3_counterexample_search(ast, bound=min(bound, 1000)))
        except Exception as e:  # ImportError or unsupported construct
            report["z3"] = {"status": "unavailable", "detail": f"{type(e).__name__}: {e}"}
    if use_llm:
        from hcsmath.proposer import propose
        report["llm_tactics"] = propose(
            lean, mode="tactics", transport=llm_transport)
    if attempt_log is not None:
        from hcsmath.attempts import AttemptRecord, append_attempts, statement_hash
        # Auditor A4-1: a warned (bound-coupled) counterexample is NOT a
        # closed falsification - never ingest it as one downstream.
        warned = ce.bound_coupling_warning is not None
        records = [
            AttemptRecord(statement_hash(statement), "fidelity",
                          "closed" if fid.ok else "error", 0, source="hunt"),
            AttemptRecord(statement_hash(statement), "bounded_search",
                          "closed" if (ce.status == "counterexample_found"
                                       and not warned)
                          else "goals", 1, source="hunt",
                          detail=(f"{ce.status}: {ce.bound_coupling_warning}"
                                  if ce.bound_coupling_warning else "")),
        ]
        append_attempts(attempt_log, records)
        report["attempts_logged"] = len(records)
    return report


def main(argv=None) -> int:
    try:  # Windows consoles default to cp1252; Lean output is UTF-8.
        sys.stdout.reconfigure(encoding="utf-8")
    except (AttributeError, ValueError):
        pass
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("statement")
    ap.add_argument("--lean", action="store_true",
                    help="parse statement as Lean subset instead of NL")
    ap.add_argument("--bound", type=int, default=50)
    ap.add_argument("--z3", action="store_true")
    ap.add_argument("--llm", action="store_true",
                    help="ask the local loopback proposer for tactics")
    ap.add_argument("--attempt-log", default=None)
    a = ap.parse_args(argv)
    try:
        report = hunt_report(
            a.statement, fmt="lean" if a.lean else "natural_language",
            bound=a.bound, use_z3=a.z3, use_llm=a.llm,
            attempt_log=a.attempt_log)
    except RecursionError as e:
        # Auditor F-H16 (hunt20 f5): syntactic depth overflow is a
        # resource limit, not a parse error traceback.
        print(json.dumps({"error": f"recursion limit exceeded: {e}",
                          "error_kind": "recursion_limit"}))
        return 3
    except EvaluationLimitError as e:
        # Auditor F-H14: evaluation caps are not parse errors.
        print(json.dumps({"error": str(e), "error_kind": "evaluation_limit"}))
        return 3
    except ValueError as e:
        print(json.dumps({"error": str(e), "error_kind": "parse_error"}))
        return 2
    ce = report.get("counterexample") or {}
    if ce.get("status") == "evaluation_limit":
        # Auditor F-H15: abort payload keeps warning + checked count.
        print(json.dumps({
            "error": ce.get("note", "evaluation limit exceeded"),
            "error_kind": "evaluation_limit",
            "bound_coupling_warning": ce.get("bound_coupling_warning"),
            "checked": ce.get("checked"),
            "lean_statement": report.get("lean_statement"),
        }, ensure_ascii=False))
        return 3
    print(json.dumps(report, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
