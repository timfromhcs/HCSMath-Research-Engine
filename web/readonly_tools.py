"""Read-only tool dispatcher for the browser demo (web/demo.js, web/smoke.mjs).

Single source of truth for the agent-usable read-only tools of the static
Vercel demo. Every tool is read-only: it parses, hashes, audits, runs a
bounded counterexample search, or reads the embedded static snapshot. There
is no Lean kernel in the browser — every result carries
``formally_verified: False`` and is **NOT a proof**. Kernel-checked results
require the local EXE (``HCSMath.exe``) or ``python -m hcsmath serve``.

Loaded into Pyodide by web/demo.js (fetch) and by web/smoke.mjs (filesystem),
so both always execute the same code.

Tool families (Q-V17-53, see research/LOCAL_WEB_PARITY_MATRIX.md §6):

* Browser-native tools: ``proposition_hash``, ``check_fidelity``,
  ``search_counterexample``, ``audit_lean_source`` (existing schemas).
* Compatibility aliases of local registry tools: ``verify_statement``,
  ``audit_lean``, ``counterexample_search``. Request arguments are validated
  with the *same* JSON-schema subset and the *same* schemas copied verbatim
  from ``src/hcsmath/registry.py`` (via ``hcsmath.tool_schema.validate_arguments``,
  the same validator the local ``call_tool`` uses). Responses contain every
  field of the local tool's response with identical semantics, plus the
  browser honesty fields ``tool`` and (where the local response lacks it)
  ``formally_verified: False``. This is a documented superset match, **not**
  a claim of identical API.
* Static-snapshot tools: ``list_theorems``, ``search_problems`` read the
  embedded copy of ``web/data.json`` (written next to this file by the
  loaders). The snapshot contains only file -> declaration counts, **not**
  theorem records, so these responses honestly differ from the local
  DB-backed ``list_theorems``/``search_problems`` schemas and say so in
  their ``note``. They are snapshot metadata, never a proof.
* Clean-room CAS tools (v3.0.0): ``symbolic_diff``, ``numeric_eval`` and
  ``plot_samples`` use the documented expression subset and real decimal
  semantics. They are computational output only, never a proof or kernel
  verdict, and carry the same honesty fields as every other browser result.

Explicitly NOT available (no Lean kernel / Z3 / LLM / DB write in the
browser): ``kernel_check``, ``axiom_audit``, ``repl_probe``, ``repl_search``,
``llm_propose``, ``ingest_conjecture``, ``counterexample_search_z3``. Any
other name raises ValueError — the caller fails closed.
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from hcsmath.ast_nodes import canonical_string, proposition_hash, to_dict
from hcsmath.audit import audit_lean_source, trust_boundary_report
from hcsmath.cas import (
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
from hcsmath.counterexample import search_counterexample
from hcsmath.fidelity import check_fidelity
from hcsmath.linalg import SUPPORTED_OPERATIONS as _LINALG_OPS
from hcsmath.linalg import run_matrix_operation
from hcsmath.numtheory import SUPPORTED_OPERATIONS as _NUMTHEORY_OPS
from hcsmath.numtheory import run_number_theory
from hcsmath.so_rsi import detect_anomalies, sanitize_records, summarize_records
from hcsmath.tool_schema import validate_arguments
from hcsmath.translator import (
    expression_to_string,
    parse_expression,
    parse_lean,
    parse_natural_language,
    to_lean,
)

_MAX_BOUND = 200

# ---------------------------------------------------------------------------
# Input schemas copied verbatim from src/hcsmath/registry.py TOOL_REGISTRY
# (Q-V17-53). Validated with the same validator the local registry uses
# (hcsmath.tool_schema.validate_arguments), so alias argument handling
# matches the local tools: missing required args, unknown args, wrong types,
# enum violations and out-of-range bounds all raise ValueError.
# ---------------------------------------------------------------------------

_STR = {"type": "string", "maxLength": 65536}
_SOURCE = {"type": "string", "maxLength": 262144}
_QUERY = {"type": "string", "maxLength": 512, "default": ""}
_SHORT = {"type": "string", "maxLength": 256}
_ASSIGNMENT = {"type": "string", "maxLength": 1024}
_PRECISION = {"type": "integer", "minimum": 1, "maximum": 100, "default": 28}
_SAMPLES = {"type": "integer", "minimum": 2, "maximum": 1000, "default": 32}
_NUMBER = {"type": "number"}


def _schema(properties: dict, required: tuple = ()) -> dict:
    # Same shape as registry._schema: additionalProperties=False.
    return {"type": "object", "properties": properties,
            "required": list(required), "additionalProperties": False}


_SCHEMA_VERIFY_STATEMENT = _schema(
    {"statement": _STR,
     "format": {"type": "string",
                "enum": ["natural_language", "lean"],
                "default": "natural_language"}},
    ("statement",))

_SCHEMA_AUDIT_LEAN = _schema({"source": _SOURCE}, ("source",))

_SCHEMA_COUNTEREXAMPLE_SEARCH = _schema(
    {"statement": _STR,
     "format": {"type": "string",
                "enum": ["natural_language", "lean"],
                "default": "natural_language"},
     "bound": {"type": "integer", "minimum": 0,
               "maximum": _MAX_BOUND, "default": 10}},
    ("statement",))

_SCHEMA_LIST_THEOREMS = _schema(
    {"limit": {"type": "integer", "minimum": 1, "maximum": 200, "default": 50},
     "offset": {"type": "integer", "minimum": 0, "default": 0}})

_SCHEMA_SEARCH_PROBLEMS = _schema(
    {"query": _QUERY,
     "limit": {"type": "integer", "minimum": 1, "maximum": 200, "default": 50},
     "offset": {"type": "integer", "minimum": 0, "default": 0}})

_SCHEMA_SYMBOLIC_DIFF = _schema(
    {"expression": _STR, "variable": _SHORT}, ("expression", "variable"))
_SCHEMA_NUMERIC_EVAL = _schema(
    {"expression": _STR,
     "assignments": {"type": "array", "maxItems": 64, "items": _ASSIGNMENT},
     "precision": _PRECISION}, ("expression",))
_SCHEMA_PLOT_SAMPLES = _schema(
    {"expression": _STR, "variable": _SHORT, "start": _NUMBER, "stop": _NUMBER,
     "samples": _SAMPLES, "precision": _PRECISION},
    ("expression", "variable", "start", "stop"))
_SCHEMA_SYMBOLIC_SIMPLIFY = _schema(
    {"expression": _STR, "variable": _SHORT}, ("expression",))
_SCHEMA_SYMBOLIC_INTEGRATE = _schema(
    {"expression": _STR, "variable": _SHORT,
     "lower": _NUMBER, "upper": _NUMBER, "precision": _PRECISION},
    ("expression", "variable"))
_SCHEMA_TAYLOR_SERIES = _schema(
    {"expression": _STR, "variable": _SHORT,
     "center": {"type": "number", "default": 0},
     "order": {"type": "integer", "minimum": 0, "maximum": 12, "default": 5},
     "precision": _PRECISION},
    ("expression", "variable"))
_SCHEMA_POLYNOMIAL_INFO = _schema(
    {"expression": _STR, "variable": _SHORT, "precision": _PRECISION},
    ("expression", "variable"))
_SCHEMA_NUMERIC_SOLVE = _schema(
    {"expression": _STR, "variable": _SHORT,
     "start": _NUMBER, "stop": _NUMBER,
     "tolerance": {"type": "string", "maxLength": 64, "default": "1e-12"},
     "max_iter": {"type": "integer", "minimum": 1, "maximum": 500, "default": 100},
     "precision": _PRECISION},
    ("expression", "variable", "start", "stop"))
_SCHEMA_EXPRESSION_EQUIV = _schema(
    {"expression_a": _STR, "expression_b": _STR, "variable": _SHORT,
     "samples": {"type": "integer", "minimum": 1, "maximum": 1000, "default": 25},
     "precision": _PRECISION},
    ("expression_a", "expression_b"))
_SCHEMA_MATRIX_OPS = _schema(
    {"operation": {"type": "string", "enum": list(_LINALG_OPS)},
     "matrix_a": {"type": "array", "maxItems": 16},
     "matrix_b": {"type": "array", "maxItems": 16},
     "vector": {"type": "array", "maxItems": 16}},
    ("operation", "matrix_a"))
_SCHEMA_NUMBER_THEORY = _schema(
    {"operation": {"type": "string", "enum": list(_NUMTHEORY_OPS)},
     "n": {"type": "integer"},
     "a": {"type": "integer"},
     "b": {"type": "integer"},
     "mod": {"type": "integer"},
     "max_steps": {"type": "integer", "minimum": 1, "maximum": 2000, "default": 500}},
    ("operation",))
_SCHEMA_SO_RSI = _schema(
    {"records": {"type": "array", "maxItems": 5000},
     "min_repeat": {"type": "integer", "minimum": 2, "maximum": 50, "default": 3},
     "min_reversals": {"type": "integer", "minimum": 1, "maximum": 20, "default": 2}},
    ("records",))


# ---------------------------------------------------------------------------
# Embedded static snapshot (web/data.json), read-only.
# ---------------------------------------------------------------------------

_SNAPSHOT_CACHE: dict | None = None


def _load_snapshot() -> dict:
    """Read the embedded data.json snapshot written next to this file.

    The loaders (web/demo.js, web/smoke.mjs) write the repo's static
    web/data.json into the Pyodide filesystem next to readonly_tools.py.
    The snapshot holds file -> declaration counts only — never theorem
    records — and is metadata, not a kernel verdict.
    """
    global _SNAPSHOT_CACHE
    if _SNAPSHOT_CACHE is not None:
        return _SNAPSHOT_CACHE
    path = Path(__file__).parent / "data.json"
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        raise ValueError(
            "snapshot unavailable: could not read data.json next to "
            f"readonly_tools.py ({e}); the demo loaders must embed it") from e
    if not isinstance(data, dict) or not isinstance(
            data.get("theorems_by_file"), dict):
        raise ValueError(
            "snapshot unavailable: data.json has no 'theorems_by_file' object")
    _SNAPSHOT_CACHE = data
    return data


def _snapshot_modules(data: dict) -> list[dict]:
    by_file = data["theorems_by_file"]
    return [{"module": str(k), "declarations": int(v)}
            for k, v in sorted(by_file.items())]


def _page(items: list, args: dict) -> tuple[list, int, int]:
    """Paginate like the local registry (_clamp_page: default 50, max 200)."""
    limit = int(args.get("limit", 50))
    offset = int(args.get("offset", 0))
    return items[offset:offset + limit], limit, offset


_SNAPSHOT_NOTE = (
    "Static snapshot of web/data.json (file -> declaration counts), NOT the "
    "theorem database: no theorem records (title/statement/hash/status) are "
    "embedded in the browser, so this response schema differs from the local "
    "DB-backed tool of the same name. Snapshot metadata only; never a proof.")


# ---------------------------------------------------------------------------
# Tool implementations
# ---------------------------------------------------------------------------

def _parse(args: dict):
    statement = args["statement"]
    if args.get("format") == "lean":
        return parse_lean(statement)
    return parse_natural_language(statement)


def _tool_proposition_hash(name: str, args: dict) -> dict:
    ast = _parse(args)
    return {
        "tool": name,
        "canonical": canonical_string(ast),
        "proposition_hash": proposition_hash(ast),
        "formally_verified": False,
        "note": "syntactic id only - NOT a proof, no Lean kernel",
    }


def _tool_check_fidelity(name: str, args: dict) -> dict:
    ast = _parse(args)
    lean_text = to_lean(ast)
    rep = check_fidelity(ast, lean_text)
    return {
        "tool": name,
        "lean_statement": lean_text,
        "proposition_hash": proposition_hash(ast),
        "fidelity_ok": rep.ok,
        "differences": rep.differences,
        "formally_verified": False,
        "note": "fidelity = syntactic equality only - NOT a proof, no kernel",
    }


def _tool_search_counterexample(name: str, args: dict) -> dict:
    ast = _parse(args)
    bound = max(0, min(_MAX_BOUND, int(args.get("bound", 20))))
    res = search_counterexample(ast, bound=bound)
    return {
        "tool": name,
        "status": res.status,
        "bound": res.bound,
        "counterexample": res.counterexample,
        "checked": res.checked,
        "formally_verified": False,
        "note": "bounded search only - none_within_bound is NOT a proof",
    }


def _tool_audit_lean_source(name: str, args: dict) -> dict:
    rep = audit_lean_source(args["source"])
    return {
        "tool": name,
        "ok": rep.ok,
        "summary": rep.summary(),
        "findings": [
            {"kind": f.kind, "line": f.line, "severity": f.severity}
            for f in rep.findings
        ],
        "formally_verified": False,
        "note": "text audit only - kernel + axiom audit required for any verified claim",
    }


# --- Compatibility aliases of local registry tools (Q-V17-53) --------------
# Responses carry every field of the local response with identical semantics
# plus the browser honesty fields "tool" and "formally_verified": False.

def _alias_verify_statement(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_VERIFY_STATEMENT)
    ast = _parse(args)
    lean_text = to_lean(ast)
    fid = check_fidelity(ast, lean_text)
    return {
        "tool": name,
        "parsed": True,
        "lean_statement": lean_text,
        "proposition_hash": proposition_hash(ast),
        "fidelity_ok": fid.ok,
        "formally_verified": False,
        "note": "Parse/fidelity check only; not a proof, not kernel-checked.",
    }


def _alias_audit_lean(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_AUDIT_LEAN)
    rep = audit_lean_source(args["source"])
    return {
        "tool": name,
        "ok": rep.ok,
        "summary": rep.summary(),
        "trust_boundary": trust_boundary_report([rep]),
        "formally_verified": False,
        "note": "text audit only - kernel + axiom audit required for any verified claim",
    }


def _alias_counterexample_search(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_COUNTEREXAMPLE_SEARCH)
    ast = _parse(args)
    bound = int(args.get("bound", 10))  # local default 10, schema caps 0..200
    res = search_counterexample(ast, bound=bound)
    return {**asdict(res),
            "tool": name,
            "note": "Bounded search only; none_within_bound is NOT a proof.",
            "formally_verified": False}


# --- Static-snapshot tools (Q-V17-53) --------------------------------------
# Honest schema difference: the snapshot has module counts, not theorem
# records, so these do NOT match the local DB-backed response schemas.

def _snapshot_list(name: str, args: dict, query: str | None) -> dict:
    if query is not None:
        validate_arguments(args, _SCHEMA_SEARCH_PROBLEMS)
    else:
        validate_arguments(args, _SCHEMA_LIST_THEOREMS)
    data = _load_snapshot()
    modules = _snapshot_modules(data)
    if query:
        q = query.lower()
        modules = [m for m in modules if q in m["module"].lower()]
    page, limit, offset = _page(modules, args)
    out = {
        "tool": name,
        "snapshot": True,
        "source": "web/data.json",
        "theorems_total": int(data.get("theorems_total", 0)),
        "module_count": len(modules),
        "modules": page,
        "limit": limit,
        "offset": offset,
        "formally_verified": False,
        "note": _SNAPSHOT_NOTE,
    }
    if query is not None:
        out["query"] = query
        out["note"] = (
            "Static snapshot of web/data.json; query matches file NAMES "
            "(case-insensitive), NOT theorem titles in the database. " +
            _SNAPSHOT_NOTE)
    return out


def _tool_list_theorems(name: str, args: dict) -> dict:
    return _snapshot_list(name, args, query=None)


def _tool_search_problems(name: str, args: dict) -> dict:
    return _snapshot_list(name, args, query=args.get("query", ""))


# --- Clean-room CAS tools (v3.0.0) -----------------------------------------

def _tool_symbolic_diff(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_SYMBOLIC_DIFF)
    expr = parse_expression(args["expression"])
    derivative = differentiate(expr, args["variable"])
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        "variable": args["variable"],
        "derivative": expression_to_string(derivative),
        "derivative_ast": to_dict(derivative),
        "formally_verified": False,
        "note": "Symbolic transformation over real semantics; NOT a proof, not kernel-checked.",
    }


def _tool_numeric_eval(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_NUMERIC_EVAL)
    expr = parse_expression(args["expression"])
    assignments = parse_assignments(args.get("assignments", []))
    precision = args.get("precision", 28)
    result = evaluate_numeric(expr, assignments, precision=precision)
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        "assignments": args.get("assignments", []),
        "precision": precision,
        "result": str(result),
        "formally_verified": False,
        "note": "Decimal computational output over real semantics; NOT a proof, not kernel-checked.",
    }


def _tool_plot_samples(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_PLOT_SAMPLES)
    expr = parse_expression(args["expression"])
    precision = args.get("precision", 28)
    points = sample_function(
        expr, args["variable"], args["start"], args["stop"],
        samples=args.get("samples", 32), precision=precision,
    )
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        "variable": args["variable"],
        "start": args["start"],
        "stop": args["stop"],
        "samples": args.get("samples", 32),
        "precision": precision,
        "points": [{"x": str(point["x"]), "y": str(point["y"])}
                   for point in points],
        "formally_verified": False,
        "note": "Bounded sample data only; NOT a proof, not kernel-checked.",
    }


def _tool_symbolic_simplify(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_SYMBOLIC_SIMPLIFY)
    expr = parse_expression(args["expression"])
    info = simplify_canonical(expr, variable=args.get("variable"))
    return {
        "tool": name,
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


def _tool_symbolic_integrate(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_SYMBOLIC_INTEGRATE)
    expr = parse_expression(args["expression"])
    precision = args.get("precision", 28)
    info = integrate_polynomial(
        expr, args["variable"],
        lower=args.get("lower"), upper=args.get("upper"),
        precision=precision,
    )
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Exact polynomial integration over Q; NOT a proof, not kernel-checked.",
    }


def _tool_taylor_series(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_TAYLOR_SERIES)
    expr = parse_expression(args["expression"])
    precision = args.get("precision", 28)
    info = taylor_series(
        expr, args["variable"],
        center=args.get("center", 0),
        order=args.get("order", 5),
        precision=precision,
    )
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        **info,
        "formally_verified": False,
        "note": "Finite Taylor/Maclaurin expansion over real semantics; NOT a proof, not kernel-checked.",
    }


def _tool_polynomial_info(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_POLYNOMIAL_INFO)
    expr = parse_expression(args["expression"])
    precision = args.get("precision", 28)
    info = polynomial_info(expr, args["variable"], precision=precision)
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Polynomial algebra & bounded root search over Q/R; NOT a proof, not kernel-checked.",
    }


def _tool_numeric_solve(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_NUMERIC_SOLVE)
    expr = parse_expression(args["expression"])
    precision = args.get("precision", 28)
    info = solve_root_numeric(
        expr, args["variable"],
        args["start"], args["stop"],
        tolerance=args.get("tolerance", "1e-12"),
        max_iter=args.get("max_iter", 100),
        precision=precision,
    )
    return {
        "tool": name,
        "expression": expression_to_string(expr),
        "variable": args["variable"],
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Bounded numerical root search; NOT a proof, not kernel-checked.",
    }


def _tool_expression_equiv(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_EXPRESSION_EQUIV)
    expr_a = parse_expression(args["expression_a"])
    expr_b = parse_expression(args["expression_b"])
    precision = args.get("precision", 28)
    info = check_expression_equivalence(
        expr_a, expr_b,
        variable=args.get("variable"),
        samples=args.get("samples", 25),
        precision=precision,
    )
    return {
        "tool": name,
        "expression_a": expression_to_string(expr_a),
        "expression_b": expression_to_string(expr_b),
        **info,
        "precision": precision,
        "formally_verified": False,
        "note": "Computational equivalence check only; NOT a proof, not kernel-checked.",
    }


def _tool_matrix_ops(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_MATRIX_OPS)
    info = run_matrix_operation(
        args["operation"],
        args["matrix_a"],
        matrix_b_raw=args.get("matrix_b"),
        vector_raw=args.get("vector"),
    )
    return {
        "tool": name,
        **info,
        "formally_verified": False,
        "note": "Exact rational computation over Q; NOT a proof, not kernel-checked.",
    }


def _tool_number_theory(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_NUMBER_THEORY)
    info = run_number_theory(
        args["operation"],
        n=args.get("n"),
        a=args.get("a"),
        b=args.get("b"),
        mod=args.get("mod"),
        max_steps=args.get("max_steps", 500),
    )
    return {
        "tool": name,
        **info,
        "formally_verified": False,
        "note": "Bounded number-theory computation; NOT a proof, not kernel-checked.",
    }


def _tool_so_rsi_report(name: str, args: dict) -> dict:
    validate_arguments(args, _SCHEMA_SO_RSI)
    records = sanitize_records(args.get("records", []))
    report = detect_anomalies(
        records,
        min_repeat=args.get("min_repeat", 3),
        min_reversals=args.get("min_reversals", 2),
    )
    return {
        "tool": name,
        **report,
        "summary": summarize_records(records),
        "note": "SO-RSI diagnostics over caller-supplied records; evidence only (G16), NOT a proof, not kernel-checked.",
    }


# --- Dispatcher -------------------------------------------------------------

_HANDLERS = {
    "proposition_hash": _tool_proposition_hash,
    "check_fidelity": _tool_check_fidelity,
    "search_counterexample": _tool_search_counterexample,
    "audit_lean_source": _tool_audit_lean_source,
    # Compatibility aliases of local registry tools (schema-superset match,
    # see module docstring — not identical APIs).
    "verify_statement": _alias_verify_statement,
    "audit_lean": _alias_audit_lean,
    "counterexample_search": _alias_counterexample_search,
    # Static-snapshot tools over the embedded web/data.json (schema differs
    # from the local DB-backed tools; labelled as snapshot in the response).
    "list_theorems": _tool_list_theorems,
    "search_problems": _tool_search_problems,
    # Clean-room CAS tools (v3.0.0+), read-only and browser-safe.
    "symbolic_diff": _tool_symbolic_diff,
    "numeric_eval": _tool_numeric_eval,
    "plot_samples": _tool_plot_samples,
    "symbolic_simplify": _tool_symbolic_simplify,
    "symbolic_integrate": _tool_symbolic_integrate,
    "taylor_series": _tool_taylor_series,
    "polynomial_info": _tool_polynomial_info,
    "numeric_solve": _tool_numeric_solve,
    "expression_equiv": _tool_expression_equiv,
    "matrix_ops": _tool_matrix_ops,
    "number_theory": _tool_number_theory,
    "so_rsi_report": _tool_so_rsi_report,
}


def run_readonly_tool(name: str, args_json: str) -> dict:
    """Execute one read-only tool. ``args_json`` is a JSON object string.

    Raises ValueError for unknown tools or invalid arguments — the caller
    (browser demo or smoke test) reports the error and fails closed.
    """
    args = json.loads(args_json)
    if not isinstance(args, dict):
        raise ValueError("arguments must be a JSON object")
    handler = _HANDLERS.get(name)
    if handler is None:
        raise ValueError("unknown read-only tool: " + name)
    return handler(name, args)
