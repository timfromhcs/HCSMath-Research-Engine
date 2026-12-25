"""Tool registry shared by HTTP JSON-RPC, CLI and the MCP stdio server.

Extracted from ``api.py`` (Q-V17-15) for maintainability. Contains all tool
handlers, the single ``TOOL_REGISTRY``, ``tool_definitions()``, ``call_tool()``
and the pure ``handle_request()`` JSON-RPC dispatcher. No HTTP concerns here.
"""
from __future__ import annotations

import json
import math
import os
from dataclasses import asdict

from .ast_nodes import proposition_hash, to_dict
from .audit import audit_lean_source, trust_boundary_report
from .cas import (
    check_expression_equivalence,
    differentiate,
    evaluate_numeric,
    integrate_polynomial,
    parse_assignments,
    polynomial_info,
    sample_function,
    simplify_canonical,
    solve_root_numeric,
    taylor_series,
)
from .counterexample import search_counterexample
from .db import TheoremDB
from .fidelity import check_fidelity
from .kernel import axiom_audit, kernel_check
from .linalg import SUPPORTED_OPERATIONS as _LINALG_OPS
from .linalg import run_matrix_operation
from .numtheory import SUPPORTED_OPERATIONS as _NUMTHEORY_OPS
from .numtheory import run_number_theory
from .so_rsi import detect_anomalies, sanitize_records, summarize_records
from .tool_schema import validate_arguments
from .translator import (
    expression_to_string,
    parse_expression,
    parse_lean,
    parse_natural_language,
    to_lean,
)

TOOLS = ("list_theorems", "verify_statement", "audit_lean", "search_problems",
         "counterexample_search", "counterexample_search_z3",
         "kernel_check", "axiom_audit", "repl_probe", "llm_propose",
         "repl_search", "ingest_conjecture", "symbolic_diff", "numeric_eval",
         "plot_samples", "symbolic_simplify", "symbolic_integrate",
         "taylor_series", "polynomial_info", "numeric_solve",
         "expression_equiv", "matrix_ops", "number_theory")

# Bounds for the adversarial counterexample tool: keep calls finite and
# honestly labelled (absence within bound is never a proof).
MAX_COUNTEREXAMPLE_BOUND = 200


def _attempts_log_path() -> str:
    """Server-configured attempt-log path (never browser-supplied, spec §2.5)."""
    return os.environ.get("HCSMATH_ATTEMPTS_LOG", "attempts.jsonl")


def attempts_summary(params: dict, db: TheoremDB) -> dict:
    from .attempts import summarize_campaign
    return summarize_campaign(_attempts_log_path())


def attempts_statements(params: dict, db: TheoremDB) -> dict:
    from .attempts import statement_rows
    return statement_rows(_attempts_log_path(), limit=params.get("limit", 50),
                          offset=params.get("offset", 0))


def attempts_tracker(params: dict, db: TheoremDB) -> dict:
    from .attempts import summarize_tracker
    return summarize_tracker(_attempts_log_path())


def attempts_records(params: dict, db: TheoremDB) -> dict:
    from .attempts import records_for
    return records_for(_attempts_log_path(),
                       str(params.get("statement_hash", "")),
                       limit=params.get("limit", 100),
                       offset=params.get("offset", 0))


def evidence_summary() -> dict:
    """Read-only corpus provenance summary for the local cockpit (Q-V17-25).

    Reads only the fixed repository-relative ``web/data.json`` snapshot —
    never accepts user-supplied paths. Metadata only, never a proof verdict.
    """
    from pathlib import Path
    root = Path(__file__).resolve().parents[2]
    data_path = root / "web" / "data.json"
    if not data_path.is_file():
        return {"available": False, "modules": [], "theorems_total": 0,
                "note": "Corpus snapshot (web/data.json) not found in this runtime."}
    try:
        data = json.loads(data_path.read_text(encoding="utf-8"))
        by_file = data.get("theorems_by_file") or {}
        modules = [{"module": str(k), "declarations": int(v)}
                   for k, v in sorted(by_file.items())]
        return {
            "available": True,
            "version": str(data.get("version", "")),
            "theorems_total": int(data.get("theorems_total", 0)),
            "test_methods": int(data.get("test_methods", 0)),
            "modules": modules,
            "note": "Snapshot metadata only; kernel verification requires lake build + axiom_sweep.",
        }
    except (OSError, ValueError, TypeError):
        return {"available": False, "modules": [], "theorems_total": 0,
                "note": "Corpus snapshot could not be read."}


def _parse_statement(params: dict):
    text = params.get("statement", "")
    fmt = params.get("format", "natural_language")
    parser = {"natural_language": parse_natural_language, "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    return parser(text)


def _counterexample_search(params: dict, db: TheoremDB) -> dict:
    bound = int(params.get("bound", 10))
    if not 0 <= bound <= MAX_COUNTEREXAMPLE_BOUND:
        raise ValueError(f"bound must be 0..{MAX_COUNTEREXAMPLE_BOUND}")
    result = search_counterexample(_parse_statement(params), bound=bound)
    return {**asdict(result),
            "note": "Bounded search only; none_within_bound is NOT a proof."}


def _counterexample_search_z3(params: dict, db: TheoremDB) -> dict:
    from .z3backend import MAX_BOUND, z3_counterexample_search
    bound = int(params.get("bound", 50))
    if not 0 <= bound <= MAX_BOUND:
        raise ValueError(f"bound must be 0..{MAX_BOUND}")
    try:
        result = z3_counterexample_search(
            _parse_statement(params), bound=bound,
            seed=int(params.get("seed", 0)),
            timeout_ms=params.get("timeout_ms", 10000))
    except ImportError as e:
        raise ValueError(str(e)) from e
    return {**asdict(result),
            "note": "Z3 proposer backend; models re-verified by the Python "
                    "evaluator. none_within_bound is NOT a proof."}


def _repl_probe(params: dict, db: TheoremDB) -> dict:
    from .repl_adapter import ReplError, repl_probe
    commands = params.get("commands") or []
    if not isinstance(commands, list) or not all(
            isinstance(c, str) for c in commands):
        raise ValueError("commands must be a list of strings")
    try:
        return repl_probe(commands,
                          timeout_s=float(params.get("timeout_s", 60)))
    except ReplError as e:
        raise ValueError(str(e)) from e


def _llm_propose(params: dict, db: TheoremDB) -> dict:
    from .proposer import propose
    return propose(params.get("statement", ""),
                   mode=params.get("mode", "tactics"),
                   timeout_s=float(params.get("timeout_s", 30)))


def _repl_search(params: dict, db: TheoremDB) -> dict:
    from .search import DEFAULT_LADDER, tactic_search
    ladder = params.get("ladder") or list(DEFAULT_LADDER)
    if not isinstance(ladder, list) or not all(
            isinstance(t, str) for t in ladder):
        raise ValueError("ladder must be a list of tactic strings")
    return tactic_search(params.get("theorem", ""),
                         ladder=tuple(ladder),
                         max_depth=int(params.get("max_depth", 2)),
                         budget=int(params.get("budget", 32)),
                         timeout_s=float(params.get("timeout_s", 120)))


def _kernel_check(params: dict, db: TheoremDB) -> dict:
    return kernel_check(params.get("source", ""),
                        timeout_s=float(params.get("timeout_s", 60)))


def _axiom_audit(params: dict, db: TheoremDB) -> dict:
    return axiom_audit(params.get("source", ""),
                       params.get("theorem_name", ""),
                       timeout_s=float(params.get("timeout_s", 60)))


def _clamp_page(params: dict, default_limit: int = 50, max_limit: int = 200) -> tuple[int, int]:
    """Clamp limit/offset pagination params (Q-V17-29)."""
    try:
        limit = int(params.get("limit", default_limit))
    except (TypeError, ValueError):
        limit = default_limit
    try:
        offset = int(params.get("offset", 0))
    except (TypeError, ValueError):
        offset = 0
    return max(1, min(max_limit, limit)), max(0, offset)


def _list_theorems(params: dict, db: TheoremDB) -> dict:
    limit, offset = _clamp_page(params)
    all_records = db.list()
    total = len(all_records)
    return {"theorems": [r.to_dict() for r in all_records[offset:offset + limit]],
            "total": total, "limit": limit, "offset": offset}


def _search_problems(params: dict, db: TheoremDB) -> dict:
    limit, offset = _clamp_page(params)
    all_records = db.search(params.get("query", ""))
    total = len(all_records)
    return {"theorems": [r.to_dict() for r in all_records[offset:offset + limit]],
            "total": total, "limit": limit, "offset": offset}


def _audit_lean(params: dict, db: TheoremDB) -> dict:
    report = audit_lean_source(params.get("source", ""))
    return {"ok": report.ok, "summary": report.summary(),
            "trust_boundary": trust_boundary_report([report])}


def _verify_tool(params: dict, db: TheoremDB) -> dict:
    return _verify_statement(params)


def _symbolic_diff(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    derivative = differentiate(expr, params["variable"])
    return {
        "expression": expression_to_string(expr),
        "variable": params["variable"],
        "derivative": expression_to_string(derivative),
        "derivative_ast": to_dict(derivative),
        "formally_verified": False,
        "note": "Symbolic transformation over real semantics; NOT a proof, not kernel-checked.",
    }


def _numeric_eval(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    assignments = parse_assignments(params.get("assignments", []))
    precision = params.get("precision", 28)
    result = evaluate_numeric(expr, assignments, precision=precision)
    return {
        "expression": expression_to_string(expr),
        "assignments": params.get("assignments", []),
        "precision": precision,
        "result": str(result),
        "formally_verified": False,
        "note": "Decimal computational output over real semantics; NOT a proof, not kernel-checked.",
    }


def _plot_samples(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    precision = params.get("precision", 28)
    points = sample_function(
        expr, params["variable"], params["start"], params["stop"],
        samples=params.get("samples", 32), precision=precision,
    )
    return {
        "expression": expression_to_string(expr),
        "variable": params["variable"],
        "start": params["start"],
        "stop": params["stop"],
        "samples": params.get("samples", 32),
        "precision": precision,
        "points": [{"x": str(point["x"]), "y": str(point["y"])}
                   for point in points],
        "formally_verified": False,
        "note": "Bounded sample data only; NOT a proof, not kernel-checked.",
    }


def _symbolic_simplify(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    variable = params.get("variable")
    info = simplify_canonical(expr, variable=variable)
    return {
        "expression": expression_to_string(expr),
        "simplified": expression_to_string(info["simplified_expr"]),
        "canonical_polynomial": info["canonical_polynomial"],
        "polynomial": info["polynomial"],
        "variable": info["variable"],
        "is_polynomial": info["is_polynomial"],
        "degree": info["degree"],
        "formally_verified": False,
        "note": "Canonical simplification over real semantics; NOT a proof, not kernel-checked.",
    }


def _symbolic_integrate(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    precision = params.get("precision", 28)
    info = integrate_polynomial(
        expr, params["variable"],
        lower=params.get("lower"), upper=params.get("upper"),
        precision=precision,
    )
    return {
        "expression": expression_to_string(expr),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Exact polynomial integration over Q; NOT a proof, not kernel-checked.",
    }


def _taylor_series_tool(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    precision = params.get("precision", 28)
    info = taylor_series(
        expr, params["variable"],
        center=params.get("center", 0),
        order=params.get("order", 5),
        precision=precision,
    )
    return {
        "expression": expression_to_string(expr),
        **info,
        "formally_verified": False,
        "note": "Finite Taylor/Maclaurin expansion over real semantics; NOT a proof, not kernel-checked.",
    }


def _polynomial_info_tool(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    precision = params.get("precision", 28)
    info = polynomial_info(expr, params["variable"], precision=precision)
    return {
        "expression": expression_to_string(expr),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Polynomial algebra & bounded root search over Q/R; NOT a proof, not kernel-checked.",
    }


def _numeric_solve_tool(params: dict, db: TheoremDB) -> dict:
    expr = parse_expression(params["expression"])
    precision = params.get("precision", 28)
    info = solve_root_numeric(
        expr, params["variable"],
        params["start"], params["stop"],
        tolerance=params.get("tolerance", "1e-12"),
        max_iter=params.get("max_iter", 100),
        precision=precision,
    )
    return {
        "expression": expression_to_string(expr),
        "variable": params["variable"],
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Bounded numerical root search; NOT a proof, not kernel-checked.",
    }


def _expression_equiv_tool(params: dict, db: TheoremDB) -> dict:
    expr_a = parse_expression(params["expression_a"])
    expr_b = parse_expression(params["expression_b"])
    precision = params.get("precision", 28)
    info = check_expression_equivalence(
        expr_a, expr_b,
        variable=params.get("variable"),
        samples=params.get("samples", 25),
        precision=precision,
    )
    return {
        "expression_a": expression_to_string(expr_a),
        "expression_b": expression_to_string(expr_b),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Computational equivalence check only; NOT a proof, not kernel-checked.",
    }


def _matrix_ops_tool(params: dict, db: TheoremDB) -> dict:
    info = run_matrix_operation(
        params["operation"],
        params["matrix_a"],
        matrix_b_raw=params.get("matrix_b"),
        vector_raw=params.get("vector"),
    )
    return {
        **info,
        "formally_verified": False,
        "note": "Exact rational computation over Q; NOT a proof, not kernel-checked.",
    }


def _number_theory_tool(params: dict, db: TheoremDB) -> dict:
    info = run_number_theory(
        params["operation"],
        n=params.get("n"),
        a=params.get("a"),
        b=params.get("b"),
        mod=params.get("mod"),
        max_steps=params.get("max_steps", 500),
    )
    return {
        **info,
        "formally_verified": False,
        "note": "Bounded number-theory computation; NOT a proof, not kernel-checked.",
    }


def _so_rsi_tool(params: dict, db: TheoremDB) -> dict:
    records = sanitize_records(params.get("records", []))
    report = detect_anomalies(
        records,
        min_repeat=params.get("min_repeat", 3),
        min_reversals=params.get("min_reversals", 2),
    )
    return {
        **report,
        "summary": summarize_records(records),
        "note": "SO-RSI diagnostics over caller-supplied records; evidence only (G16), NOT a proof, not kernel-checked.",
    }


def _schema(properties: dict, required: tuple = ()) -> dict:
    return {"type": "object", "properties": properties,
            "required": list(required), "additionalProperties": False}


_STR = {"type": "string", "maxLength": 65536}
_SOURCE = {"type": "string", "maxLength": 262144}
_SHORT = {"type": "string", "maxLength": 256}
_QUERY = {"type": "string", "maxLength": 512, "default": ""}
_URL = {"type": "string", "maxLength": 2048}
_DATE = {"type": "string", "maxLength": 32}
_TACTIC = {"type": "string", "maxLength": 1024}
_ASSIGNMENT = {"type": "string", "maxLength": 1024}
_PRECISION = {"type": "integer", "minimum": 1, "maximum": 100, "default": 28}
_SAMPLES = {"type": "integer", "minimum": 2, "maximum": 1000, "default": 32}
_NUMBER = {"type": "number"}
_MAX_ITEMS = 64
def _timeout(default):
    return {"type": "number", "minimum": 0.001, "maximum": 600, "default": default}
def _ingest_conjecture_tool(params: dict, db: TheoremDB) -> dict:
    from .ingest import ingest_lean_conjecture, store_in_db
    target = ingest_lean_conjecture(
        title=params.get("title", ""),
        lean_source=params.get("lean_source", ""),
        source_url=params.get("source_url", ""),
        date_checked=params.get("date_checked", ""),
        origin=params.get("origin", "formal_conjectures"),
        proposition_text=params.get("proposition_text"),
    )
    rec = store_in_db(db, target) if params.get("store", True) else None
    out = target.to_dict()
    out["stored_id"] = None if rec is None else rec.id
    return out


# Single registry shared by HTTP JSON-RPC, CLI and the MCP stdio server
# (src/hcsmath/mcp_server.py). read_only=False tools spawn subprocesses.
TOOL_REGISTRY = {
    "list_theorems": {
        "handler": _list_theorems, "read_only": True,
        "description": "List theorem records (statuses are evidence-derived). Paginated via limit/offset.",
        "inputSchema": _schema({"limit": {"type": "integer", "minimum": 1, "maximum": 200, "default": 50},
                                "offset": {"type": "integer", "minimum": 0, "default": 0}})},
    "verify_statement": {
        "handler": _verify_tool, "read_only": True,
        "description": "Parse a statement and check fidelity hash. Never proves anything.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"}},
                               ("statement",))},
    "audit_lean": {
        "handler": _audit_lean, "read_only": True,
        "description": "Textual trust-boundary audit of Lean source (sorry/admit/axiom/unsafe/native_decide).",
        "inputSchema": _schema({"source": _SOURCE}, ("source",))},
    "search_problems": {
        "handler": _search_problems, "read_only": True,
        "description": "Search theorem records by title substring. Paginated via limit/offset.",
        "inputSchema": _schema({"query": _QUERY,
                                "limit": {"type": "integer", "minimum": 1, "maximum": 200, "default": 50},
                                "offset": {"type": "integer", "minimum": 0, "default": 0}})},
    "counterexample_search": {
        "handler": _counterexample_search, "read_only": True,
        "description": "Bounded brute-force counterexample search over Nat ranges. Absence within bound is not a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"},
                                "bound": {"type": "integer", "minimum": 0,
                                          "maximum": MAX_COUNTEREXAMPLE_BOUND, "default": 10}},
                               ("statement",))},
    "counterexample_search_z3": {
        "handler": _counterexample_search_z3, "read_only": True,
        "description": "Optional Z3 backend counterexample search (bounded, seeded). Models re-verified by Python evaluator; absence within bound is not a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "format": {"type": "string", "enum": ["natural_language", "lean"], "default": "natural_language"},
                                "bound": {"type": "integer", "minimum": 0,
                                          "maximum": 1000, "default": 50},
                                "seed": {"type": "integer", "minimum": 0,
                                         "maximum": 4294967295, "default": 0},
                                "timeout_ms": {"type": "integer", "minimum": 1,
                                               "maximum": 60000, "default": 10000}},
                               ("statement",))},
    "kernel_check": {
        "handler": _kernel_check, "read_only": False,
        "description": "Run the Lean kernel on candidate source; returns evidence only, never formally_verified.",
        "inputSchema": _schema({"source": _SOURCE,
                                "timeout_s": _timeout(60)},
                               ("source",))},
    "repl_probe": {
        "handler": _repl_probe, "read_only": False,
        "description": "Exploratory Lean REPL command-mode probe (evidence only; never formally_verified). Requires a REPL built against this toolchain.",
        "inputSchema": _schema({"commands": {"type": "array",
                                              "maxItems": _MAX_ITEMS,
                                              "items": _TACTIC},
                                "timeout_s": _timeout(60)},
                               ("commands",))},
    "llm_propose": {
        "handler": _llm_propose, "read_only": False, "open_world": True,
        "description": "Ask a LOCAL loopback LLM endpoint for tactic/counterexample proposals. Untrusted: returned as proposal_unverified, never a proof.",
        "inputSchema": _schema({"statement": _STR,
                                "mode": {"type": "string", "enum": ["tactics", "counterexample"], "default": "tactics"},
                                "timeout_s": _timeout(30)},
                               ("statement",))},
    "repl_search": {
        "handler": _repl_search, "read_only": False,
        "description": "Budgeted tactic-ladder search over a live Lean REPL (depth 1-2). Returns candidate tactics + attempt log; never formally_verified.",
        "inputSchema": _schema({"theorem": _STR,
                                "ladder": {"type": "array",
                                           "maxItems": _MAX_ITEMS,
                                           "items": _TACTIC},
                                "max_depth": {"type": "integer", "minimum": 1, "maximum": 2, "default": 2},
                                "budget": {"type": "integer", "minimum": 1, "maximum": 256, "default": 32},
                                "timeout_s": _timeout(120)},
                               ("theorem",))},
    "axiom_audit": {
        "handler": _axiom_audit, "read_only": False,
        "description": "Kernel-check plus #print axioms parse for one theorem; evidence only.",
        "inputSchema": _schema({"source": _SOURCE, "theorem_name": _SHORT,
                                "timeout_s": _timeout(60)},
                               ("source", "theorem_name"))},
    "ingest_conjecture": {
        "handler": _ingest_conjecture_tool, "read_only": False, "open_world": True,
        "description": "Ingest an external Lean 4 conjecture with provenance (source_url, date_checked) as conjecture; never marks formally_verified.",
        "inputSchema": _schema({"title": _SHORT, "lean_source": _SOURCE,
                                "source_url": _URL, "date_checked": _DATE,
                                "origin": {"type": "string", "enum": ["formal_conjectures", "sorrydb", "compfiles", "manual"], "default": "formal_conjectures"},
                                "proposition_text": _STR, "store": {"type": "boolean", "default": True}},
                               ("title", "lean_source", "source_url", "date_checked"))},
    "symbolic_diff": {
        "handler": _symbolic_diff, "read_only": True,
        "description": "Symbolic differentiation and conservative simplification over the documented expression subset; real semantics, never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT},
                               ("expression", "variable"))},
    "numeric_eval": {
        "handler": _numeric_eval, "read_only": True,
        "description": "Decimal evaluation with explicit assignments and bounded precision; computational output, never a proof.",
        "inputSchema": _schema({"expression": _STR,
                                "assignments": {"type": "array", "maxItems": _MAX_ITEMS,
                                                "items": _ASSIGNMENT},
                                "precision": _PRECISION},
                               ("expression",))},
    "plot_samples": {
        "handler": _plot_samples, "read_only": True,
        "description": "Bounded function sampling over a finite interval for 2D plot data; decimal strings, never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT,
                                "start": _NUMBER, "stop": _NUMBER,
                                "samples": _SAMPLES, "precision": _PRECISION},
                               ("expression", "variable", "start", "stop"))},
    "symbolic_simplify": {
        "handler": _symbolic_simplify, "read_only": True,
        "description": "Conservative simplification and canonical polynomial expansion over Q; real semantics, never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT},
                               ("expression",))},
    "symbolic_integrate": {
        "handler": _symbolic_integrate, "read_only": True,
        "description": "Exact symbolic indefinite and optional definite polynomial integration over Q; never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT,
                                "lower": _NUMBER, "upper": _NUMBER,
                                "precision": _PRECISION},
                               ("expression", "variable"))},
    "taylor_series": {
        "handler": _taylor_series_tool, "read_only": True,
        "description": "Finite Taylor/Maclaurin series expansion around a center up to order 12; never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT,
                                "center": {"type": "number", "default": 0},
                                "order": {"type": "integer", "minimum": 0, "maximum": 12, "default": 5},
                                "precision": _PRECISION},
                               ("expression", "variable"))},
    "polynomial_info": {
        "handler": _polynomial_info_tool, "read_only": True,
        "description": "Analyze a univariate polynomial: degree, terms, exact rational roots and quadratic roots; never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT,
                                "precision": _PRECISION},
                               ("expression", "variable"))},
    "numeric_solve": {
        "handler": _numeric_solve_tool, "read_only": True,
        "description": "Safeguarded Newton-Raphson + bisection real root finder on a bounded interval; never a proof.",
        "inputSchema": _schema({"expression": _STR, "variable": _SHORT,
                                "start": _NUMBER, "stop": _NUMBER,
                                "tolerance": {"type": "string", "maxLength": 64, "default": "1e-12"},
                                "max_iter": {"type": "integer", "minimum": 1, "maximum": 500, "default": 100},
                                "precision": _PRECISION},
                               ("expression", "variable", "start", "stop"))},
    "expression_equiv": {
        "handler": _expression_equiv_tool, "read_only": True,
        "description": "Computational equivalence check via polynomial subtraction and numeric probes; never a proof.",
        "inputSchema": _schema({"expression_a": _STR, "expression_b": _STR,
                                "variable": _SHORT,
                                "samples": {"type": "integer", "minimum": 1, "maximum": 1000, "default": 25},
                                "precision": _PRECISION},
                               ("expression_a", "expression_b"))},
    "matrix_ops": {
        "handler": _matrix_ops_tool, "read_only": True,
        "description": "Exact rational linear algebra over Q (analyze, determinant, rref, inverse, transpose, add, sub, mul, solve); never a proof.",
        "inputSchema": _schema({
            "operation": {"type": "string", "enum": list(_LINALG_OPS)},
            "matrix_a": {"type": "array", "maxItems": 16},
            "matrix_b": {"type": "array", "maxItems": 16},
            "vector": {"type": "array", "maxItems": 16},
        }, ("operation", "matrix_a"))},
    "number_theory": {
        "handler": _number_theory_tool, "read_only": True,
        "description": "Bounded number theory (is_prime, factorize, divisors, totient, gcd_lcm, mod_pow, is_powerful, goldbach_pairs, collatz_orbit); never a proof.",
        "inputSchema": _schema({
            "operation": {"type": "string", "enum": list(_NUMTHEORY_OPS)},
            "n": {"type": "integer"},
            "a": {"type": "integer"},
            "b": {"type": "integer"},
            "mod": {"type": "integer"},
            "max_steps": {"type": "integer", "minimum": 1, "maximum": 2000, "default": 500},
        }, ("operation",))},
    "so_rsi_report": {
        "handler": _so_rsi_tool, "read_only": True,
        "description": "Second-order RSI diagnostics over attempt records (recurrence, tactic reversal, expectation mismatch); evidence only, never a proof.",
        "inputSchema": _schema({
            "records": {"type": "array", "maxItems": 5000},
            "min_repeat": {"type": "integer", "minimum": 2, "maximum": 50, "default": 3},
            "min_reversals": {"type": "integer", "minimum": 1, "maximum": 20, "default": 2},
        }, ("records",))},
}


def tool_definitions() -> list[dict]:
    """MCP/JSON-RPC tool definitions derived from the single registry."""
    return [{"name": name, "description": meta["description"],
             "inputSchema": meta["inputSchema"],
             "annotations": {"readOnlyHint": meta["read_only"],
                             "destructiveHint": False,
                             "openWorldHint": bool(meta.get("open_world", False))}}
            for name, meta in TOOL_REGISTRY.items()]


def call_tool(name: str, params: dict, db: TheoremDB) -> dict:
    """Dispatch one tool by name; raises ValueError on unknown/bad input."""
    meta = TOOL_REGISTRY.get(name) or (_ for _ in ()).throw(
        ValueError(f"unknown tool {name!r}"))
    try:
        validate_arguments(params, meta["inputSchema"])
        return meta["handler"](params, db)
    except RecursionError as e:
        # F-H27: deep untrusted input must not surface an uncaught
        # RecursionError through the JSON-RPC/MCP boundary.
        raise ValueError("input too deep (RecursionError)") from e


def _verify_statement(params: dict) -> dict:
    text = params.get("statement", "")
    fmt = params.get("format", "natural_language")
    parser = {"natural_language": parse_natural_language, "lean": parse_lean}.get(fmt)
    if parser is None:
        raise ValueError(f"unsupported format {fmt!r}")
    ast = parser(text)
    lean = to_lean(ast)
    fid = check_fidelity(ast, lean)
    return {"parsed": True, "lean_statement": lean,
            "proposition_hash": proposition_hash(ast),
            "fidelity_ok": fid.ok, "formally_verified": False,
            "note": "Parse/fidelity check only; not a proof, not kernel-checked."}


def handle_request(request: dict, db: TheoremDB | None = None) -> dict:
    """JSON-RPC 2.0 style dispatch. Methods: the tool names in TOOLS,
    ``tools/list``, and ``tools/call`` with params {name, arguments}."""
    if not isinstance(request, dict):
        return {"jsonrpc": "2.0", "id": None,
                "error": {"code": -32600, "message": "request must be an object"}}
    owns_db = db is None
    db = TheoremDB() if owns_db else db
    rid = request.get("id")
    try:
        method, params = request.get("method", ""), request.get("params", {})
        if not isinstance(params, dict):
            raise ValueError("params must be an object")
        if method == "tools/list":
            result = {"tools": tool_definitions()}
        else:
            if method == "tools/call":
                method, params = params.get("name", ""), params.get("arguments", {})
            if method not in TOOL_REGISTRY:
                return {"jsonrpc": "2.0", "id": rid,
                        "error": {"code": -32601, "message": f"unknown method {method!r}"}}
            result = call_tool(method, params, db)
        return {"jsonrpc": "2.0", "id": rid, "result": result}
    except (ValueError, KeyError, TypeError, RecursionError, OverflowError) as e:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32602, "message": str(e)}}
    except Exception:
        return {"jsonrpc": "2.0", "id": rid,
                "error": {"code": -32603, "message": "Tool execution failed"}}
    finally:
        if owns_db:
            db.close()


def _reject_json_constant(value: str):
    raise ValueError(f"non-standard JSON constant: {value}")


def _finite_json_float(value: str) -> float:
    # parse_float guard (V16-A11 recheck): 1e999 parses to inf via
    # float() and bypasses parse_constant; reject non-finite on input.
    result = float(value)
    if not math.isfinite(result):
        raise ValueError(f"non-finite JSON number: {value}")
    return result
