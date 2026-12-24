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

let unknownRejected = false;
try {
  await callTool("kernel_check", {}); // must NOT exist: no kernel in the browser
} catch {
  unknownRejected = true;
}
console.log("TOOL-UNKNOWN-REJECTED", unknownRejected);

if (!fid.fidelity_ok || fid.formally_verified !== false ||
    ce.status !== "counterexample_found" || au.ok ||
    h1.proposition_hash !== h2.proposition_hash ||
    !/^[0-9a-f]{64}$/.test(h1.proposition_hash) ||
    h1.formally_verified !== false || h1.canonical === undefined ||
    toolFid.fidelity_ok !== true || toolFid.formally_verified !== false ||
    toolCe.status !== "counterexample_found" || toolCe.formally_verified !== false ||
    toolAudit.ok !== false || toolAudit.formally_verified !== false ||
    !unknownRejected) {
  console.error("WEB SMOKE FAILED");
  process.exit(1);
}
console.log("WEB SMOKE OK");
