// Static + DOM-simulation check for the web demo (web/index.html + web/demo.js).
// Dependency-free: runs with plain `node web/check_dom.mjs` (no npm install).
//
// Guards, among other things, the regression "#trust stays at Loading…":
// it executes demo.js against a DOM shim fed with the real web/data.json and
// asserts that the trust badges are populated from the fetched data.
//
// Usage: node web/check_dom.mjs   (from anywhere; paths resolve from this file)
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const webDir = path.dirname(fileURLToPath(import.meta.url));
const html = fs.readFileSync(path.join(webDir, "index.html"), "utf8");
const js = fs.readFileSync(path.join(webDir, "demo.js"), "utf8");
const toolsPy = fs.readFileSync(path.join(webDir, "readonly_tools.py"), "utf8");
const data = JSON.parse(fs.readFileSync(path.join(webDir, "data.json"), "utf8"));

let failures = 0;
function check(name, ok, detail = "") {
  if (ok) { console.log("ok - " + name); }
  else { failures++; console.error("FAIL - " + name + (detail ? " :: " + detail : "")); }
}

/* ---------- 1. Static cross-checks ---------- */

const htmlIds = new Set([...html.matchAll(/id="([^"]+)"/g)].map(m => m[1]));
const jsIds = new Set([...js.matchAll(/\$\("([^"]+)"\)/g)].map(m => m[1]));
const missingIds = [...jsIds].filter(id => !htmlIds.has(id));
check("every JS $ id reference in demo.js exists in index.html", missingIds.length === 0, missingIds.join(","));

const labelFor = [...html.matchAll(/<label for="([^"]+)"/g)].map(m => m[1]);
check("every label for= target exists", labelFor.every(f => htmlIds.has(f)),
  labelFor.filter(f => !htmlIds.has(f)).join(","));

const labelledby = [...html.matchAll(/aria-labelledby="([^"]+)"/g)]
  .flatMap(m => m[1].split(/\s+/));
check("every aria-labelledby target exists", labelledby.every(f => htmlIds.has(f)),
  labelledby.filter(f => !htmlIds.has(f)).join(","));

const anchors = [...html.matchAll(/href="#([^"]+)"/g)].map(m => m[1]);
check("every #anchor target exists", anchors.every(a => htmlIds.has(a)),
  anchors.filter(a => !htmlIds.has(a)).join(","));

for (const s of ["kein Lean-Kernel", "NOT a proof", "Trust boundary", "cdn.jsdelivr.net",
                 "no SRI pin", "fails closed", "data.json", "pyodide/v314.0.8",
                 "py/modules.json", "/attempts/tracker"]) {
  check(`honesty string present: ${s}`, html.includes(s));
}
check("demo.js populates #trust from data.json (regression guard)",
  /\$\("trust"\)\.innerHTML\s*=/.test(js) && js.includes("no sorryAx"));
const fallbackJs = fs.readFileSync(path.join(webDir, "fallback.js"), "utf8");
check("index.html references external fallback.js (CSP: no inline script)",
  /<script src="fallback\.js"/.test(html));
check("fallback.js has fails-closed fallback for missing demo.js",
  fallbackJs.includes("__hcsmathDemoLoaded"));
check("index.html has no inline <script> body or <style> block",
  !/<script(?![^>]*\bsrc=)[^>]*>[\s\S]*?<\/script>/.test(html) &&
  !/<style[\s>]/.test(html));
check("index.html references external WebGPU probe script (Q-V20-7)",
  /<script src="webgpu_probe\.js"/.test(html));
for (const s of ["id=\"webgpu-status\"", "id=\"webgpu-run\"", "id=\"webgpu-out\"",
                 "not a proof", "no performance claim", "CPU fallback"]) {
  check(`WebGPU probe markup/honesty present: ${s}`, html.includes(s));
}
for (const s of ["id=\"nav-toggle\"", "id=\"cmdk-open\"", "id=\"cmdk\"",
                 "id=\"cmdk-input\"", "id=\"cmdk-list\"", "role=\"combobox\"",
                 "role=\"listbox\"", "aria-activedescendant"]) {
  check(`Wave 5 navigation markup present: ${s}`, html.includes(s));
}
check("demo.js implements the Wave 5 command palette and nav collapse",
  js.includes("initCommandPalette") && js.includes("fuzzyMatch") &&
  js.includes("initNavCollapse") && js.includes("aria-activedescendant"));

/* ---------- 1b. Read-only tool parity guards (Q-V17-53) ---------- */

// Tool options offered in the #tool select of index.html.
const toolSelect = html.match(/<select id="tool">[\s\S]*?<\/select>/);
check("index.html has the #tool select", toolSelect !== null);
const toolOptions = toolSelect
  ? [...toolSelect[0].matchAll(/<option value="([^"]+)"/g)].map(m => m[1])
  : [];
check("#tool select offers the 20 read-only tools (4 native + 3 aliases + 2 snapshot + 9 CAS + 1 linalg + 1 numtheory)",
  toolOptions.length === 20, toolOptions.join(","));

// Every offered tool has an argument template in demo.js ...
const missingTemplates = toolOptions.filter(t => !js.includes(`  ${t}: {`));
check("every #tool option has a TOOL_ARG_TEMPLATES entry in demo.js",
  missingTemplates.length === 0, missingTemplates.join(","));

// ... and is handled by the readonly_tools.py dispatcher.
const missingHandlers = toolOptions.filter(t => !toolsPy.includes(`"${t}":`));
check("every #tool option is handled in readonly_tools.py", missingHandlers.length === 0,
  missingHandlers.join(","));

// Tools that must stay unavailable in the browser dispatcher (no Lean kernel,
// no Z3, no LLM, no DB write). The handlers dict keys are quoted "name":.
const blockedTools = ["kernel_check", "axiom_audit", "repl_probe", "repl_search",
  "llm_propose", "ingest_conjecture", "counterexample_search_z3"];
const blockedPresent = blockedTools.filter(t => toolsPy.includes(`"${t}":`));
check("kernel/Z3/LLM/DB-write tools are NOT handled by readonly_tools.py",
  blockedPresent.length === 0, blockedPresent.join(","));

// Honesty invariants of the dispatcher source.
const fvCount = (toolsPy.match(/"formally_verified": False/g) || []).length;
check("readonly_tools.py marks formally_verified: False in every handler",
  fvCount >= 8, `found ${fvCount}`);
check("readonly_tools.py snapshot tools are labelled as snapshot, not the theorem DB",
  toolsPy.includes("theorem database") && toolsPy.includes('"snapshot": True'));
check("readonly_tools.py alias responses carry the local note strings",
  toolsPy.includes("Parse/fidelity check only; not a proof, not kernel-checked.") &&
  toolsPy.includes("Bounded search only; none_within_bound is NOT a proof."));

/* ---------- 2. DOM simulation of demo.js ---------- */

class El {
  constructor(tag = "div") {
    this.tagName = tag; this.children = []; this._listeners = {};
    this.classList = { _s: new Set(), add(c) { this._s.add(c); }, remove(c) { this._s.delete(c); }, contains(c) { return this._s.has(c); },
      toggle(c, force) { const on = force === undefined ? !this._s.has(c) : !!force; if (on) this._s.add(c); else this._s.delete(c); return on; } };
    this.attributes = {}; this.dataset = {}; this.value = ""; this.textContent = ""; this.innerHTML = "";
    this.disabled = false; this.className = ""; this.scope = ""; this.colSpan = 0;
  }
  addEventListener(t, f) { (this._listeners[t] ||= []).push(f); }
  async dispatch(t, ev = {}) { for (const f of this._listeners[t] || []) await f(ev); }
  appendChild(c) { this.children.push(c); return c; }
  append(...cs) { this.children.push(...cs); }
  replaceChildren(...cs) { this.children = [...cs]; }
  setAttribute(k, v) { this.attributes[k] = v; }
  getAttribute(k) { return k in this.attributes ? this.attributes[k] : null; }
  removeAttribute(k) { delete this.attributes[k]; }
  hasAttribute(k) { return k in this.attributes; }
}
const registry = {};
// Mimic the HTML `disabled` attributes so the fails-closed assertion is real.
for (const id of ["fid-run", "counter-run", "audit-run", "tool-run"]) {
  registry[id] = new El("button"); registry[id].disabled = true;
}
const documentShim = {
  getElementById: id => registry[id] || (registry[id] = new El()),
  createElement: tag => new El(tag),
  createTextNode: text => ({ nodeType: 3, textContent: String(text) }),
  documentElement: { dataset: {}, attributes: {}, setAttribute() {}, removeAttribute() {}, hasAttribute() { return false; } },
  addEventListener() {},
};
const fetchShim = async url => {
  const p = path.join(webDir, url.replace(/^\//, ""));
  if (!fs.existsSync(p)) return { ok: false, status: 404 };
  const text = fs.readFileSync(p, "utf8");
  return { ok: true, status: 200, json: async () => JSON.parse(text), text: async () => text };
};

new Function("document", "fetch", js)(documentShim, fetchShim);
await new Promise(r => setTimeout(r, 100));
const $ = id => registry[id] || (registry[id] = new El());

check("demo.js set the loaded flag", globalThis.__hcsmathDemoLoaded === true);
check("#counts summary rendered from data.json",
  $("counts").innerHTML.includes(String(data.theorems_total)));
check("#trust badges populated from data.json (not stuck at Loading…)",
  $("trust").innerHTML.includes("no sorryAx") &&
  $("trust").innerHTML.includes(String(data.theorems_total)) &&
  !$("trust").textContent.includes("Loading"));

const expectedRows = Object.keys(data.theorems_by_file).length;
check("corpus table row count matches data.json",
  $("corpus-body").children.length === expectedRows,
  `got ${$("corpus-body").children.length}, expected ${expectedRows}`);

const filter = $("corpus-filter");
filter.value = "goldbach";
await filter.dispatch("input");
const expectedGoldbach = Object.keys(data.theorems_by_file)
  .filter(n => n.toLowerCase().includes("goldbach")).length;
check("filter 'goldbach' row count matches data.json",
  $("corpus-body").children.length === expectedGoldbach,
  `got ${$("corpus-body").children.length}, expected ${expectedGoldbach}`);

filter.value = "zzzz-no-such-file";
await filter.dispatch("input");
check("empty state row shown for no match",
  $("corpus-body").children.length === 1 &&
  $("corpus-body").children[0].children[0].className === "state-empty");

filter.value = "";
const sort = $("corpus-sort");
sort.value = "count";
await sort.dispatch("change");
const maxEntry = Object.entries(data.theorems_by_file)
  .sort((a, b) => b[1] - a[1] || a[0].localeCompare(b[0]))[0];
const firstCells = $("corpus-body").children[0].children;
check("sort by count puts the maximum first",
  firstCells[0].textContent === maxEntry[0] && firstCells[1].textContent === String(maxEntry[1]),
  `got ${firstCells[0].textContent}/${firstCells[1].textContent}, expected ${maxEntry}`);
check("row headers use scope=row", firstCells[0].scope === "row");

$("tool-args").value = "not json";
await $("tool-run").dispatch("click");
check("invalid JSON arguments produce an error state",
  $("tool-out").textContent.startsWith("invalid JSON arguments") &&
  $("tool-out").classList.contains("state-error"));

// Selecting a snapshot tool swaps in its argument template (DOM simulation).
$("tool").value = "list_theorems";
await $("tool").dispatch("change");
check("selecting list_theorems loads its snapshot argument template",
  $("tool-args").value.includes('"limit"') && $("tool-args").value.includes('"offset"'));
$("tool").value = "search_problems";
await $("tool").dispatch("change");
check("selecting search_problems loads its snapshot argument template",
  $("tool-args").value.includes('"query"'));

// Node cannot import https URLs, so Pyodide loading fails here — exactly the
// fails-closed path a browser shows when the CDN is unreachable.
await new Promise(r => setTimeout(r, 300));
check("engine fails closed when Pyodide cannot load",
  $("engine-status").className.includes("b-bad") &&
  $("fid-out").textContent.includes("no SRI pin") &&
  $("fid-run").disabled === true && $("tool-run").disabled === true);

// Wave 5 navigation: command palette open/filter/Escape + nav collapse toggle.
await $("cmdk-open").dispatch("click");
check("command palette opens via the visible Commands button",
  $("cmdk").hasAttribute("open"));
$("cmdk-input").value = "gold";
await $("cmdk-input").dispatch("input");
check("command palette filters with fuzzy match and sets aria-activedescendant",
  $("cmdk-list").children.length >= 1 &&
  String($("cmdk-input").getAttribute("aria-activedescendant")).startsWith("cmdk-opt-"));
await $("cmdk-input").dispatch("keydown", { key: "Escape", preventDefault() {} });
check("command palette closes on Escape", !$("cmdk").hasAttribute("open"));
const navBefore = $("page-nav").classList.contains("collapsed");
await $("nav-toggle").dispatch("click");
check("nav toggle collapses the section sidebar and updates aria-expanded",
  $("page-nav").classList.contains("collapsed") !== navBefore &&
  $("nav-toggle").getAttribute("aria-expanded") === "false");
await $("nav-toggle").dispatch("click");
check("nav toggle expands the section sidebar again",
  $("page-nav").classList.contains("collapsed") === navBefore &&
  $("nav-toggle").getAttribute("aria-expanded") === "true");

// WebGPU probe (Q-V20-7): in Node there is no navigator.gpu, so the probe
// must take the honest CPU-fallback path and still produce the 4x4 result.
const webgpuJs = fs.readFileSync(path.join(webDir, "webgpu_probe.js"), "utf8");
new Function("document", webgpuJs)(documentShim);
await new Promise(r => setTimeout(r, 20));
check("WebGPU probe reports CPU fallback when navigator.gpu is absent",
  $("webgpu-status").textContent.includes("CPU fallback"));
await $("webgpu-run").dispatch("click");
await new Promise(r => setTimeout(r, 50));
let webgpuResult = null;
try { webgpuResult = JSON.parse($("webgpu-out").textContent); } catch (e) { /* stay null */ }
const probeApi = globalThis.__hcsmathWebGpuProbe;
check("WebGPU probe click produces cpu_fallback JSON with a 16-cell result",
  webgpuResult !== null && webgpuResult.backend === "cpu_fallback" &&
  Array.isArray(webgpuResult.cpu_result) && webgpuResult.cpu_result.length === 16,
  JSON.stringify(webgpuResult));
check("WebGPU probe CPU result matches the independent reference matmul",
  webgpuResult !== null && probeApi &&
  JSON.stringify(webgpuResult.cpu_result) ===
    JSON.stringify(probeApi.cpuMatmul(probeApi.A, probeApi.B, probeApi.SIZE)));
check("WebGPU probe JSON keeps the honest demo-only note",
  webgpuResult !== null && /not a proof/.test(webgpuResult.note || "") &&
  /no performance claim/.test(webgpuResult.note || ""));

// Q-V20-6 (Wave 4): Pyodide Web Worker bridge. The worker file must be
// external (CSP-safe), touch no DOM, and demo.js must prefer a module Worker
// with a main-thread fallback. Simulate a Worker in the DOM shim to verify
// the message bridge without loading Pyodide.
const workerJs = fs.readFileSync(path.join(webDir, "pyodide_worker.js"), "utf8");
check("demo.js prefers a module Web Worker for Pyodide",
  js.includes("pyodide_worker.js") && js.includes('type: "module"'));
check("worker bridge touches no DOM (document/window absent)",
  !/\bdocument\b/.test(workerJs) && !/\bwindow\b/.test(workerJs));
check("worker bridge uses the shared readonly_tools dispatcher",
  workerJs.includes("readonly_tools") && workerJs.includes("run_readonly_tool"));
check("worker bridge protocol has init/ready/run/result/error messages",
  ["init", "ready", "run", "result", "error", "init_error"].every(t => workerJs.includes(t)));

class FakeWorker {
  constructor(url, opts) {
    this.url = url; this.opts = opts; this.onmessage = null; this.onerror = null; this.terminated = false;
  }
  postMessage(msg) {
    if (this.terminated) return;
    if (msg.type === "init") {
      setTimeout(() => { if (this.onmessage) this.onmessage({ data: { type: "ready" } }); }, 5);
    } else if (msg.type === "run") {
      setTimeout(() => {
        if (this.onmessage) this.onmessage({ data: { type: "result", id: msg.id,
          result: { tool: msg.name, args: msg.args, formally_verified: false,
                    note: "fake worker echo (test only)" } } });
      }, 5);
    }
  }
  terminate() { this.terminated = true; }
}
const registry2 = {};
const documentShim2 = {
  getElementById: id => registry2[id] || (registry2[id] = new El()),
  createElement: tag => new El(tag),
  createTextNode: text => ({ nodeType: 3, textContent: String(text) }),
  documentElement: { dataset: {}, attributes: {}, setAttribute() {}, removeAttribute() {}, hasAttribute() { return false; } },
  addEventListener() {},
};
for (const id of ["fid-run", "counter-run", "audit-run", "tool-run"]) {
  registry2[id] = new El("button"); registry2[id].disabled = true;
}
globalThis.Worker = FakeWorker;
try {
  new Function("document", "fetch", js)(documentShim2, fetchShim);
  await new Promise(r => setTimeout(r, 120));
} finally {
  delete globalThis.Worker;
}
const $2 = id => registry2[id] || (registry2[id] = new El());
check("worker bridge reaches ready and selects worker mode",
  globalThis.__hcsmathDemoEngine.mode() === "worker" &&
  $2("engine-status").textContent.includes("Web Worker"));
check("worker bridge enables tool buttons on ready",
  $2("fid-run").disabled === false && $2("tool-run").disabled === false);
$2("tool").value = "check_fidelity";
$2("tool-args").value = JSON.stringify({ statement: "for all natural n, n + 0 = n" });
await $2("tool-run").dispatch("click");
await new Promise(r => setTimeout(r, 60));
let workerOut = null;
try { workerOut = JSON.parse($2("tool-out").textContent); } catch (e) { /* stay null */ }
check("worker bridge returns the dispatcher result with formally_verified false",
  workerOut !== null && workerOut.tool === "check_fidelity" &&
  workerOut.formally_verified === false, JSON.stringify(workerOut));

console.log(failures === 0 ? "\nWEB DOM CHECK OK" : `\nWEB DOM CHECK FAILED (${failures})`);
process.exit(failures === 0 ? 0 : 1);
