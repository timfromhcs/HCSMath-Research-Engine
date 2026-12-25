// CI smoke test for the Pyodide web demo bundle (web/py/hcsmath/).
// Runs the same engine snippets as web/index.html against the
// committed module copies, plus the shared read-only tool dispatcher
// (web/readonly_tools.py — the same file the browser fetches).
// Requires: npm install pyodide@314.0.8
// Usage: node web/smoke.mjs   (from repo root)
import { loadPyodide } from "pyodide";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const webDir = path.dirname(fileURLToPath(import.meta.url));
const pyDir = path.join(webDir, "py");
const names = JSON.parse(fs.readFileSync(path.join(pyDir, "modules.json"), "utf8"));
const snapshot = JSON.parse(fs.readFileSync(path.join(webDir, "data.json"), "utf8"));

const pyodide = await loadPyodide();
pyodide.FS.mkdir("/pkg");
pyodide.FS.mkdir("/pkg/hcsmath");
for (const name of names) {
  const code = fs.readFileSync(path.join(pyDir, "hcsmath", name), "utf8");
  pyodide.FS.writeFile("/pkg/hcsmath/" + name, code);
}
await pyodide.runPythonAsync(
  "import sys; sys.path.insert(0, '/pkg');" +
  "from hcsmath.translator import parse_natural_language, parse_lean, to_lean;" +
  "from hcsmath.fidelity import check_fidelity;" +
  "from hcsmath.counterexample import search_counterexample;" +
  "from hcsmath.audit import audit_lean_source;" +
  "from hcsmath.ast_nodes import proposition_hash");

// Shared read-only tool dispatcher: identical file to the browser demo.
const toolsSrc = fs.readFileSync(path.join(webDir, "readonly_tools.py"), "utf8");
pyodide.FS.writeFile("/pkg/readonly_tools.py", toolsSrc);
// Static snapshot embedded next to the dispatcher (same as web/demo.js).
pyodide.FS.writeFile("/pkg/data.json", JSON.stringify(snapshot));
await pyodide.runPythonAsync("import readonly_tools");

async function run(code) {
  const out = await pyodide.runPythonAsync(code);
  return out.toJs({ dict_converter: Object.fromEntries });
}

pyodide.globals.set("stmt_text", "for all natural n, n + 0 = n");
pyodide.globals.set("fmt_text", "natural_language");
const fid = await run(
  "parser = parse_lean if fmt_text == 'lean' else parse_natural_language;" +
  "ast = parser(stmt_text); lean_text = to_lean(ast);" +
  "rep = check_fidelity(ast, lean_text);" +
  "{'lean_statement': lean_text, 'proposition_hash': proposition_hash(ast)," +
  " 'fidelity_ok': rep.ok, 'differences': rep.differences, 'formally_verified': False}");
console.log("FID", JSON.stringify(fid));

pyodide.globals.set("stmt_text", "for all natural n, n + 1 = n");
pyodide.globals.set("bound_int", 20);
const ce = await run(
  "ast = parse_natural_language(stmt_text);" +
  "res = search_counterexample(ast, bound=bound_int);" +
  "{'status': res.status, 'bound': res.bound," +
  " 'counterexample': res.counterexample, 'checked': res.checked}");
console.log("CE", JSON.stringify(ce));

pyodide.globals.set("src_text", "theorem t : True := by sorry");
const au = await run(
  "rep = audit_lean_source(src_text);" +
  "{'ok': rep.ok, 'summary': rep.summary()," +
  " 'findings': [{'kind': f.kind, 'line': f.line, 'severity': f.severity} for f in rep.findings]}");
console.log("AUDIT", JSON.stringify(au));

// --- Read-only tool dispatcher (agent tool area of web/index.html) ---
async function callTool(name, args) {
  pyodide.globals.set("tool_name", name);
  pyodide.globals.set("tool_args", JSON.stringify(args));
  return run("readonly_tools.run_readonly_tool(tool_name, tool_args)");
}

async function callToolRejected(name, args) {
  try {
    await callTool(name, args);
    return false;
  } catch {
    return true;
  }
}

const hashArgs = { statement: "for all natural n, n + 0 = n", format: "natural_language" };
const h1 = await callTool("proposition_hash", hashArgs);
const h2 = await callTool("proposition_hash", hashArgs);
console.log("TOOL-HASH", JSON.stringify(h1));

const toolFid = await callTool("check_fidelity", hashArgs);
console.log("TOOL-FID", JSON.stringify(toolFid));

const toolCe = await callTool("search_counterexample",
  { statement: "for all natural n, n + 1 = n", bound: 20 });
console.log("TOOL-CE", JSON.stringify(toolCe));

const toolAudit = await callTool("audit_lean_source",
  { source: "theorem t : True := by sorry" });
console.log("TOOL-AUDIT", JSON.stringify(toolAudit));

// --- Compatibility aliases of the local registry tools (Q-V17-53) ---
// Responses must carry every field of the local registry response
// (src/hcsmath/registry.py) with identical semantics, plus the browser
// honesty fields "tool" and "formally_verified": false.

const aliasVerify = await callTool("verify_statement", hashArgs);
console.log("ALIAS-VERIFY", JSON.stringify(aliasVerify));
// Local _verify_statement keys: parsed, lean_statement, proposition_hash,
// fidelity_ok, formally_verified, note.
const verifyLocalKeys = ["parsed", "lean_statement", "proposition_hash",
  "fidelity_ok", "formally_verified", "note"];

const aliasAudit = await callTool("audit_lean",
  { source: "theorem t : True := by sorry" });
console.log("ALIAS-AUDIT", JSON.stringify(aliasAudit));
// Local _audit_lean keys: ok, summary, trust_boundary.
const auditLocalKeys = ["ok", "summary", "trust_boundary"];

const aliasCeDefault = await callTool("counterexample_search",
  { statement: "for all natural n, n + 1 = n" }); // local default bound = 10
const aliasCe = await callTool("counterexample_search",
  { statement: "for all natural n, n + 1 = n", bound: 20, format: "natural_language" });
console.log("ALIAS-CE", JSON.stringify(aliasCe));
// Local _counterexample_search keys: status, bound, counterexample, checked,
// note, bound_coupling_warning (asdict of CounterexampleResult).
const ceLocalKeys = ["status", "bound", "counterexample", "checked", "note",
  "bound_coupling_warning"];

// Alias argument validation matches the local registry schemas
// (same validator + same schemas): out-of-range bound and unknown args
// must be rejected with ValueError, not clamped.
const aliasBoundRejected = await callToolRejected("counterexample_search",
  { statement: "for all natural n, n + 1 = n", bound: 999 });
const aliasUnknownArgRejected = await callToolRejected("verify_statement",
  { statement: "for all natural n, n + 0 = n", bogus: 1 });
const aliasMissingArgRejected = await callToolRejected("audit_lean", {});

// --- Clean-room CAS tools (v3.0.0+) ---
const casDiff = await callTool("symbolic_diff",
  { expression: "x^3 + 2*x", variable: "x" });
const casNumeric = await callTool("numeric_eval",
  { expression: "x^2 + 1", assignments: ["x=2"], precision: 28 });
const casPlot = await callTool("plot_samples",
  { expression: "x^2", variable: "x", start: 0, stop: 1, samples: 3, precision: 28 });
const casSimplify = await callTool("symbolic_simplify",
  { expression: "(x - 2)*(x + 2)", variable: "x" });
const casIntegrate = await callTool("symbolic_integrate",
  { expression: "x^2", variable: "x", lower: 0, upper: 1, precision: 28 });
const casTaylor = await callTool("taylor_series",
  { expression: "x^3 + 2*x + 1", variable: "x", center: 0, order: 4, precision: 28 });
const casPoly = await callTool("polynomial_info",
  { expression: "2*x^2 - 3*x + 1", variable: "x", precision: 28 });
const casSolve = await callTool("numeric_solve",
  { expression: "x^2 - 2", variable: "x", start: 1, stop: 2, precision: 28 });
const casEquiv = await callTool("expression_equiv",
  { expression_a: "(x - 1)*(x + 1)", expression_b: "x^2 - 1", variable: "x" });
const casInvalidRejected = await callToolRejected("numeric_eval",
  { expression: "x", precision: 0 });
console.log("CAS-DIFF", JSON.stringify(casDiff));
console.log("CAS-NUMERIC", JSON.stringify(casNumeric));
console.log("CAS-PLOT", JSON.stringify(casPlot));
console.log("CAS-SIMPLIFY", JSON.stringify(casSimplify));
console.log("CAS-INTEGRATE", JSON.stringify(casIntegrate));
console.log("CAS-TAYLOR", JSON.stringify(casTaylor));
console.log("CAS-POLY", JSON.stringify(casPoly));
console.log("CAS-SOLVE", JSON.stringify(casSolve));
console.log("CAS-EQUIV", JSON.stringify(casEquiv));

// --- Static-snapshot tools over the embedded web/data.json (Q-V17-53) ---
// Honest schema difference: the snapshot has file -> declaration counts,
// not theorem records, so these do NOT match the local DB-backed schemas.

const snapList = await callTool("list_theorems", { limit: 50, offset: 0 });
console.log("SNAP-LIST", JSON.stringify({
  snapshot: snapList.snapshot, module_count: snapList.module_count,
  theorems_total: snapList.theorems_total, limit: snapList.limit,
  offset: snapList.offset, formally_verified: snapList.formally_verified,
  first: snapList.modules[0], note: snapList.note }));

const snapPage = await callTool("list_theorems", { limit: 2, offset: 1 });

const snapSearch = await callTool("search_problems",
  { query: "goldbach", limit: 50, offset: 0 });
console.log("SNAP-SEARCH", JSON.stringify({
  module_count: snapSearch.module_count,
  modules: snapSearch.modules.map(m => m.module), query: snapSearch.query }));

const snapSearchAll = await callTool("search_problems", { query: "" });

const snapMissingArgRejected = await callToolRejected("list_theorems",
  { limit: 0 }); // local schema minimum is 1

// --- Tools that must stay unavailable in the browser (no kernel/Z3/LLM/DB) ---
const blockedTools = ["kernel_check", "axiom_audit", "repl_probe", "repl_search",
  "llm_propose", "ingest_conjecture", "counterexample_search_z3"];
const blockedRejected = {};
for (const t of blockedTools) {
  blockedRejected[t] = await callToolRejected(t, {});
}
console.log("TOOL-BLOCKED-REJECTED", JSON.stringify(blockedRejected));

const moduleNames = Object.keys(snapshot.theorems_by_file);
const goldbachNames = moduleNames.filter(n => n.toLowerCase().includes("goldbach"));

function hasAllKeys(obj, keys) {
  return keys.every(k => Object.prototype.hasOwnProperty.call(obj, k));
}

if (!fid.fidelity_ok || fid.formally_verified !== false ||
    ce.status !== "counterexample_found" || au.ok ||
    h1.proposition_hash !== h2.proposition_hash ||
    !/^[0-9a-f]{64}$/.test(h1.proposition_hash) ||
    h1.formally_verified !== false || h1.canonical === undefined ||
    toolFid.fidelity_ok !== true || toolFid.formally_verified !== false ||
    toolCe.status !== "counterexample_found" || toolCe.formally_verified !== false ||
    toolAudit.ok !== false || toolAudit.formally_verified !== false ||
    // Aliases: local fields present with matching semantics + honesty fields.
    !hasAllKeys(aliasVerify, verifyLocalKeys) ||
    aliasVerify.parsed !== true || aliasVerify.fidelity_ok !== true ||
    aliasVerify.formally_verified !== false || aliasVerify.tool !== "verify_statement" ||
    !hasAllKeys(aliasAudit, auditLocalKeys) ||
    aliasAudit.ok !== false || aliasAudit.formally_verified !== false ||
    aliasAudit.trust_boundary === undefined ||
    !Array.isArray(aliasAudit.trust_boundary.findings) ||
    aliasAudit.tool !== "audit_lean" ||
    !hasAllKeys(aliasCe, ceLocalKeys) ||
    aliasCe.status !== "counterexample_found" || aliasCe.bound !== 20 ||
    aliasCe.formally_verified !== false || aliasCe.tool !== "counterexample_search" ||
    aliasCeDefault.bound !== 10 || // local default bound is 10
    !aliasBoundRejected || !aliasUnknownArgRejected || !aliasMissingArgRejected ||
    // Clean-room CAS tools: exact computational results + honesty fields.
    casDiff.tool !== "symbolic_diff" ||
    casDiff.derivative !== "3 * x ^ 2 + 2" ||
    casDiff.formally_verified !== false ||
    casNumeric.tool !== "numeric_eval" || casNumeric.result !== "5" ||
    casNumeric.formally_verified !== false ||
    casPlot.tool !== "plot_samples" || casPlot.points.length !== 3 ||
    casPlot.points[1].x !== "0.5" || casPlot.points[1].y !== "0.25" ||
    casPlot.formally_verified !== false || !casInvalidRejected ||
    casSimplify.tool !== "symbolic_simplify" ||
    casSimplify.canonical_polynomial !== "x^2 - 4" ||
    casSimplify.formally_verified !== false ||
    casIntegrate.tool !== "symbolic_integrate" ||
    casIntegrate.definite_exact !== "1/3" ||
    casIntegrate.formally_verified !== false ||
    casTaylor.tool !== "taylor_series" ||
    casTaylor.series !== "1 + 2*x + x^3" ||
    casTaylor.formally_verified !== false ||
    casPoly.tool !== "polynomial_info" ||
    casPoly.rational_roots[0] !== "1/2" ||
    casPoly.formally_verified !== false ||
    casSolve.tool !== "numeric_solve" ||
    casSolve.found !== true ||
    casSolve.formally_verified !== false ||
    casEquiv.tool !== "expression_equiv" ||
    casEquiv.equivalent !== true ||
    casEquiv.formally_verified !== false ||
    // Snapshot tools: labelled snapshot, counts match data.json, pagination works.
    snapList.snapshot !== true || snapList.formally_verified !== false ||
    snapList.theorems_total !== snapshot.theorems_total ||
    snapList.module_count !== moduleNames.length ||
    snapList.modules.length !== Math.min(50, moduleNames.length) ||
    snapPage.modules.length !== 2 ||
    snapPage.modules[0].module !== snapList.modules[1].module ||
    snapSearch.module_count !== goldbachNames.length ||
    !snapSearch.modules.every(m => m.module.toLowerCase().includes("goldbach")) ||
    snapSearchAll.module_count !== moduleNames.length ||
    !snapMissingArgRejected ||
    // No kernel/Z3/LLM/DB-write tool may exist in the browser dispatcher.
    !Object.values(blockedRejected).every(Boolean)) {
  console.error("WEB SMOKE FAILED");
  process.exit(1);
}
console.log("WEB SMOKE OK");
