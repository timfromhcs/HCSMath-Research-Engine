/* HCSMath web demo (existingScreen=true).
   Loads data.json for the corpus explorer and the real hcsmath engine via
   Pyodide v314.0.8 from cdn.jsdelivr.net (no SRI pin on dynamic import —
   the engine fails closed if the CDN is unreachable or tampered with).
   There is no Lean kernel here: every tool result is NOT a proof and
   carries formally_verified: false. */
"use strict";

/* Set immediately when this file executes, so the inline fallback in
   index.html can detect a missing/broken demo.js and fail closed instead
   of leaving every placeholder stuck at "Loading…" forever. */
globalThis.__hcsmathDemoLoaded = true;

const $ = id => document.getElementById(id);

/* Theme toggle (Wave 2): system default; explicit choice persisted.
   Guarded storage access so file:// or blocked storage fails soft. */
(function initThemeToggle() {
  const btn = $("theme-toggle");
  const root = document.documentElement;
  const stored = (() => { try { return localStorage.getItem("hcstheme"); } catch { return null; } })();
  if (stored === "light" || stored === "dark") root.dataset.theme = stored;
  if (!btn) return;
  btn.addEventListener("click", () => {
    const prefersDark = window.matchMedia("(prefers-color-scheme: dark)").matches;
    const current = root.dataset.theme || (prefersDark ? "dark" : "light");
    const next = current === "dark" ? "light" : "dark";
    root.dataset.theme = next;
    try { localStorage.setItem("hcstheme", next); } catch { /* storage unavailable: session-only theme */ }
  });
})();
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const PYODIDE_URL = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";
const PYODIDE_INDEX = "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/";
let pyodide = null;
let engineWorker = null;
let workerReady = false;
let workerSeq = 0;
let engineMode = "none";
const workerPending = new Map();

/* ---------- Corpus explorer (data.json) ---------- */

let corpusRows = null; // Array<[file, count]>

function renderCorpus() {
  const body = $("corpus-body");
  if (!corpusRows) return;
  const q = $("corpus-filter").value.trim().toLowerCase();
  const byCount = $("corpus-sort").value === "count";
  const rows = corpusRows
    .filter(([name]) => name.toLowerCase().includes(q))
    .sort(byCount
      ? (a, b) => b[1] - a[1] || a[0].localeCompare(b[0])
      : (a, b) => a[0].localeCompare(b[0]));
  body.replaceChildren();
  if (rows.length === 0) {
    const tr = document.createElement("tr");
    const td = document.createElement("td");
    td.colSpan = 2;
    td.className = "state-empty";
    td.textContent = q ? `No files match “${$("corpus-filter").value}”.` : "No declarations recorded.";
    tr.appendChild(td);
    body.appendChild(tr);
  } else {
    for (const [name, count] of rows) {
      const tr = document.createElement("tr");
      const th = document.createElement("th");
      th.scope = "row";
      th.textContent = name;
      const td = document.createElement("td");
      td.className = "num";
      td.textContent = String(count);
      tr.append(th, td);
      body.appendChild(tr);
    }
  }
  $("corpus-count").textContent =
    `${rows.length} of ${corpusRows.length} ${corpusRows.length === 1 ? "file" : "files"} shown` +
    (q ? ` (filter: “${$("corpus-filter").value}”)` : "");
}

fetch("data.json").then(r => {
  if (!r.ok) throw new Error("HTTP " + r.status);
  return r.json();
}).then(d => {
  $("counts").innerHTML = "<p>Version <strong>" + esc(d.version) + "</strong> · theorems/lemmas: <strong>" +
    d.theorems_total + "</strong> · test methods: <strong>" + d.test_methods + "</strong></p>" +
    "<p><small>" + esc(d.note) + "</small></p>";
  corpusRows = Object.entries(d.theorems_by_file);
  $("trust").innerHTML =
    '<span class="badge b-ok">' + d.theorems_total + ' Lean declarations (exact propositions)</span> ' +
    '<span class="badge b-info">' + d.test_methods + ' tests</span> ' +
    '<span class="badge b-warn">external ingestion = conjecture only</span> ' +
    '<span class="badge b-ok">no sorryAx (axiom sweep)</span>';
  renderCorpus();
}).catch(() => {
  $("counts").textContent = "data.json could not be loaded.";
  $("counts").classList.add("state-error");
  $("corpus-count").textContent = "Corpus unavailable — data.json could not be loaded.";
  $("corpus-count").classList.add("state-error");
  $("trust").textContent = "Trust badges unavailable — data.json could not be loaded.";
  $("trust").classList.add("state-error");
});

$("corpus-filter").addEventListener("input", renderCorpus);
$("corpus-sort").addEventListener("change", renderCorpus);

/* ---------- Attempts tracker (local API only) ---------- */

$("tracker-run").addEventListener("click", async () => {
  const out = $("tracker-out");
  out.setAttribute("aria-busy", "true");
  try {
    const r = await fetch("/attempts/tracker");
    if (!r.ok) throw new Error("HTTP " + r.status);
    out.textContent = JSON.stringify(await r.json(), null, 2);
    out.classList.remove("state-error");
  } catch (e) {
    out.textContent = "local API not reachable: start `python -m hcsmath serve` and reload (" + e.message + ")";
    out.classList.add("state-error");
  } finally {
    out.removeAttribute("aria-busy");
  }
});

/* ---------- Engine (Pyodide, real hcsmath modules, no kernel) ---------- */

const TOOL_ARG_TEMPLATES = {
  proposition_hash: { statement: "for all natural n, n + 0 = n", format: "natural_language" },
  check_fidelity: { statement: "for all natural n, n + 0 = n", format: "natural_language" },
  search_counterexample: { statement: "for all natural n, n + 1 = n", bound: 20 },
  audit_lean_source: { source: "theorem t : True := by sorry" },
  // Compatibility aliases of the local registry tools (response = local
  // fields + browser honesty fields; see readonly_tools.py docstring).
  verify_statement: { statement: "for all natural n, n + 0 = n", format: "natural_language" },
  audit_lean: { source: "theorem t : True := by sorry" },
  counterexample_search: { statement: "for all natural n, n + 1 = n", bound: 10 },
  // Static-snapshot tools over the embedded web/data.json — NOT the theorem
  // database; response schemas differ from the local DB-backed tools.
  list_theorems: { limit: 50, offset: 0 },
  search_problems: { query: "goldbach", limit: 50, offset: 0 },
  // Clean-room CAS tools (v3.0.0+): real decimal semantics, never a proof.
  symbolic_diff: { expression: "x^3 + 2*x", variable: "x" },
  numeric_eval: { expression: "x^2 + 1", assignments: ["x=2"], precision: 28 },
  plot_samples: { expression: "x^2", variable: "x", start: 0, stop: 1, samples: 3, precision: 28 },
  symbolic_simplify: { expression: "(x - 2)*(x + 2)", variable: "x" },
  symbolic_integrate: { expression: "x^2", variable: "x", lower: 0, upper: 1, precision: 28 },
  taylor_series: { expression: "x^3 + 2*x + 1", variable: "x", center: 0, order: 4, precision: 28 },
  polynomial_info: { expression: "2*x^2 - 3*x + 1", variable: "x", precision: 28 },
  numeric_solve: { expression: "x^3 - 2*x - 5", variable: "x", start: 2, stop: 3, tolerance: "1e-12", max_iter: 100, precision: 28 },
  expression_equiv: { expression_a: "(x - 1)*(x + 1)", expression_b: "x^2 - 1", variable: "x", samples: 25, precision: 28 },
  matrix_ops: { operation: "solve", matrix_a: [["2", "1"], ["1", "3"]], vector: ["5", "5"] },
  number_theory: { operation: "goldbach_pairs", n: 28 },
};

function setEngineReady(label) {
  $("engine-status").className = "badge b-ok";
  $("engine-status").textContent =
    "engine ready (Pyodide " + label + ", real hcsmath modules, read-only tools) — kein Lean-Kernel";
  for (const id of ["fid-run", "counter-run", "audit-run", "tool-run"]) $(id).disabled = false;
  for (const id of ["fid-out", "counter-out", "audit-out", "tool-out"]) {
    $(id).textContent = "";
    $(id).classList.remove("state-error");
  }
}

function setEngineFailed(message) {
  $("engine-status").className = "badge b-bad";
  $("engine-status").textContent = "engine failed to load: " + message;
  for (const id of ["fid-out", "counter-out", "audit-out", "tool-out"]) {
    $(id).textContent = "Pyodide unavailable (CDN unreachable, offline, or script tampered — no SRI pin on dynamic import). " +
      "The engine fails closed: no result is produced. The local EXE/source install runs the same engine without any CDN dependency.";
    $(id).classList.add("state-error");
  }
}

/* Q-V20-6 (Wave 4): preferred path runs Pyodide in a module Web Worker
   (web/pyodide_worker.js) so synchronous Python never blocks the UI. The
   worker only touches Pyodide/FS; DOM stays on the main thread. If Workers
   are unavailable or the worker fails to initialise, the main-thread path
   below is used unchanged. */
function initEngineWorker() {
  return new Promise((resolve, reject) => {
    let worker;
    try {
      worker = new Worker("pyodide_worker.js", { type: "module" });
    } catch (e) { reject(e); return; }
    let settled = false;
    worker.onmessage = (ev) => {
      const msg = ev.data || {};
      if (msg.type === "ready") {
        engineWorker = worker; workerReady = true; engineMode = "worker";
        if (!settled) { settled = true; resolve(); }
        setEngineReady("Web Worker");
      } else if (msg.type === "init_error") {
        if (!settled) { settled = true; reject(new Error(msg.message || "worker init failed")); }
      } else if (msg.type === "result") {
        const p = workerPending.get(msg.id);
        if (p) { workerPending.delete(msg.id); p.resolve(msg.result); }
      } else if (msg.type === "error") {
        const p = workerPending.get(msg.id);
        if (p) { workerPending.delete(msg.id); p.reject(new Error(msg.message || "worker tool error")); }
      }
    };
    worker.onerror = (ev) => {
      if (!settled) {
        settled = true;
        reject(new Error("worker error: " + (ev && ev.message || "load failed")));
      }
    };
    worker.postMessage({ type: "init", pyodideUrl: PYODIDE_URL, indexURL: PYODIDE_INDEX });
  });
}

async function initEngineMainThread() {
  const { loadPyodide } = await import(PYODIDE_URL);
  pyodide = await loadPyodide({ indexURL: PYODIDE_INDEX });
  const names = await (await fetch("py/modules.json")).json();
  pyodide.FS.mkdir("/pkg");
  pyodide.FS.mkdir("/pkg/hcsmath");
  for (const name of names) {
    const code = await (await fetch("py/hcsmath/" + name)).text();
    pyodide.FS.writeFile("/pkg/hcsmath/" + name, code);
  }
  // Single source of truth for the read-only tools: same file as smoke.mjs.
  const tools = await (await fetch("readonly_tools.py")).text();
  pyodide.FS.writeFile("/pkg/readonly_tools.py", tools);
  // Embed the static snapshot for the snapshot tools (list_theorems,
  // search_problems). Fail-soft on purpose: if data.json cannot be fetched
  // the corpus explorer already shows an error and the snapshot tools
  // report "snapshot unavailable" honestly instead of killing the engine.
  try {
    const dataText = await (await fetch("data.json")).text();
    pyodide.FS.writeFile("/pkg/data.json", dataText);
  } catch { /* snapshot tools fail closed with an honest error */ }
  await pyodide.runPythonAsync(
    "import sys; sys.path.insert(0, '/pkg'); import readonly_tools");
  engineMode = "main_thread";
  setEngineReady("main thread");
}

async function initEngine() {
  if (typeof Worker === "function") {
    try {
      await initEngineWorker();
      return;
    } catch (e) {
      engineWorker = null; workerReady = false;
      /* worker unavailable/failed: fall back to the main-thread path */
    }
  }
  try {
    await initEngineMainThread();
  } catch (e) {
    setEngineFailed(e.message);
  }
}

/* Run one read-only tool through the shared dispatcher (readonly_tools.py):
   via the worker bridge when active, else main-thread Pyodide. */
async function runTool(name, args) {
  if (engineWorker && workerReady) {
    const id = ++workerSeq;
    return await new Promise((resolve, reject) => {
      workerPending.set(id, { resolve, reject });
      engineWorker.postMessage({ type: "run", id, name, args });
    });
  }
  if (!pyodide) throw new Error("engine not ready");
  pyodide.globals.set("tool_name", name);
  pyodide.globals.set("tool_args", JSON.stringify(args));
  const out = await pyodide.runPythonAsync(
    "readonly_tools.run_readonly_tool(tool_name, tool_args)");
  return out.toJs({ dict_converter: Object.fromEntries });
}
globalThis.__hcsmathDemoEngine = {
  mode: () => engineMode,
  workerSupported: () => typeof Worker === "function",
  runTool,
};

async function runAndShow(outId, name, args) {
  const out = $(outId);
  out.setAttribute("aria-busy", "true");
  try {
    const r = await runTool(name, args);
    out.textContent = JSON.stringify(r, null, 2);
    out.classList.remove("state-error");
  } catch (e) {
    out.textContent = "error: " + e.message + "\n(NOT a proof — no Lean kernel in this demo)";
    out.classList.add("state-error");
  } finally {
    out.removeAttribute("aria-busy");
  }
}

$("fid-run").addEventListener("click", () =>
  runAndShow("fid-out", "check_fidelity", { statement: $("stmt").value, format: $("fmt").value }));

$("counter-run").addEventListener("click", () => {
  const bound = Math.max(0, Math.min(200, +$("bound").value || 0));
  return runAndShow("counter-out", "search_counterexample", { statement: $("cstmt").value, bound });
});

$("audit-run").addEventListener("click", () =>
  runAndShow("audit-out", "audit_lean_source", { source: $("src").value }));

/* ---------- Agent-usable read-only tool area (JSON in / JSON out) ---------- */

$("tool").addEventListener("change", () => {
  const t = $("tool").value;
  $("tool-args").value = JSON.stringify(TOOL_ARG_TEMPLATES[t], null, 2);
});

$("tool-run").addEventListener("click", () => {
  let args;
  try {
    args = JSON.parse($("tool-args").value);
    if (args === null || typeof args !== "object" || Array.isArray(args)) {
      throw new Error("arguments must be a JSON object");
    }
  } catch (e) {
    const out = $("tool-out");
    out.textContent = "invalid JSON arguments: " + e.message;
    out.classList.add("state-error");
    return;
  }
  return runAndShow("tool-out", $("tool").value, args);
});

/* Wave 5 navigation: collapsible section sidebar (keyboard "[", persisted). */
(function initNavCollapse() {
  const btn = $("nav-toggle"), nav = $("page-nav");
  if (!btn || !nav) return;
  let collapsed = false;
  try { collapsed = localStorage.getItem("hcs-nav-collapsed") === "1"; } catch (e) { /* storage unavailable */ }
  function apply() {
    nav.classList.toggle("collapsed", collapsed);
    btn.setAttribute("aria-expanded", String(!collapsed));
    btn.textContent = collapsed ? "☰ Expand sections" : "☰ Collapse sections";
  }
  function toggle() {
    collapsed = !collapsed;
    try { localStorage.setItem("hcs-nav-collapsed", collapsed ? "1" : "0"); } catch (e) { /* ignore */ }
    apply();
  }
  apply();
  btn.addEventListener("click", toggle);
  if (document.addEventListener) {
    document.addEventListener("keydown", ev => {
      const tag = (ev.target && ev.target.tagName) || "";
      if (ev.key === "[" && !ev.ctrlKey && !ev.metaKey && !ev.altKey &&
          !/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) toggle();
    });
  }
})();

/* Wave 5 navigation: Cmd/Ctrl+K command palette (native dialog, ARIA combobox/
   listbox, fuzzy subsequence filter, frecency ordering, focus return). Every
   palette action mirrors a visible button or section link. */
(function initCommandPalette() {
  const dlg = $("cmdk"), input = $("cmdk-input"), list = $("cmdk-list");
  const openBtn = $("cmdk-open"), closeBtn = $("cmdk-close");
  if (!dlg || !input || !list) return;
  let lastFocus = null;
  let active = 0;
  let rendered = [];
  function goSection(id) {
    const el = document.getElementById(id);
    if (!el) return;
    if (typeof el.scrollIntoView === "function") el.scrollIntoView({block: "start"});
    if (typeof el.focus === "function") el.focus();
    if (typeof location !== "undefined" && location && typeof location.hash === "string") location.hash = "#" + id;
  }
  function clickIfPresent(id) {
    const el = document.getElementById(id);
    if (el && typeof el.click === "function") el.click();
  }
  const COMMANDS = [
    {id: "go-corpus", label: "Go to Corpus explorer", hint: "declarations per module from data.json", run: () => goSection("corpus-h")},
    {id: "focus-corpus-filter", label: "Focus corpus filter", hint: "filter files by name", run: () => { goSection("corpus-h"); const el = $("corpus-filter"); if (el && typeof el.focus === "function") el.focus(); }},
    {id: "go-trust", label: "Go to Trust boundary", hint: "provenance badges, not a kernel verdict", run: () => goSection("trust-h")},
    {id: "go-tracker", label: "Go to Attempts tracker", hint: "local API attempts endpoint", run: () => goSection("tracker-h")},
    {id: "run-tracker", label: "Load attempts tracker", hint: "calls local /attempts/tracker", run: () => clickIfPresent("tracker-run")},
    {id: "go-fid", label: "Go to Statement fidelity", hint: "fidelity check, not a proof", run: () => goSection("fid-h")},
    {id: "focus-statement", label: "Focus statement input", hint: "edit the fidelity statement", run: () => { goSection("fid-h"); const el = $("stmt"); if (el && typeof el.focus === "function") el.focus(); }},
    {id: "go-agent", label: "Go to Agent read-only tools", hint: "JSON in / JSON out tool runner", run: () => goSection("agent-h")},
    {id: "focus-tool-args", label: "Focus tool arguments", hint: "edit JSON arguments", run: () => { goSection("agent-h"); const el = $("tool-args"); if (el && typeof el.focus === "function") el.focus(); }},
    {id: "run-tool", label: "Run read-only tool", hint: "uses the arguments JSON field", run: () => clickIfPresent("tool-run")},
    {id: "go-webgpu", label: "Go to WebGPU probe", hint: "optional compute demo, not a proof", run: () => goSection("webgpu-h")},
    {id: "run-webgpu", label: "Run WebGPU probe", hint: "4x4 matmul with CPU fallback", run: () => clickIfPresent("webgpu-run")},
    {id: "go-roadmap", label: "Go to Roadmap", hint: "local GUI/API/MCP and plans", run: () => goSection("next-h")},
    {id: "toggle-nav", label: "Toggle section navigation", hint: "collapse or expand sidebar", run: () => clickIfPresent("nav-toggle")},
    {id: "toggle-theme", label: "Toggle color theme", hint: "light or dark", run: () => clickIfPresent("theme-toggle")},
  ];
  function loadFrecency() {
    try { return JSON.parse(localStorage.getItem("hcs-cmdk-frecency") || "{}") || {}; } catch (e) { return {}; }
  }
  function bumpFrecency(id) {
    const f = loadFrecency();
    f[id] = (Number(f[id]) || 0) + 1;
    try { localStorage.setItem("hcs-cmdk-frecency", JSON.stringify(f)); } catch (e) { /* ignore */ }
  }
  function fuzzyMatch(text, query) {
    const t = text.toLowerCase(), q = query.toLowerCase();
    if (!q) return {score: 0, positions: []};
    let ti = 0, score = 0, streak = 0;
    const positions = [];
    for (let qi = 0; qi < q.length; qi++) {
      const ch = q[qi];
      let found = -1;
      for (let i = ti; i < t.length; i++) {
        if (t[i] === ch) { found = i; break; }
      }
      if (found === -1) return null;
      positions.push(found);
      if (found === ti) { streak += 1; score += 2 + streak; }
      else { streak = 0; score += 1; }
      if (found === 0 || t[found - 1] === " ") score += 2;
      ti = found + 1;
    }
    return {score, positions};
  }
  function buildOption(cmd, index, positions) {
    const li = document.createElement("li");
    li.id = "cmdk-opt-" + index;
    li.setAttribute("role", "option");
    li.setAttribute("aria-selected", index === active ? "true" : "false");
    li.dataset.cmdId = cmd.id;
    const label = document.createElement("span");
    const posSet = new Set((positions || []).filter(p => p < cmd.label.length));
    if (posSet.size) {
      let buffer = "", last = 0;
      for (const p of [...posSet].sort((a, b) => a - b)) {
        if (p > last) buffer += cmd.label.slice(last, p);
        const mark = document.createElement("mark");
        mark.textContent = cmd.label[p];
        label.appendChild(document.createTextNode(buffer));
        label.appendChild(mark);
        buffer = "";
        last = p + 1;
      }
      if (last < cmd.label.length) buffer += cmd.label.slice(last);
      if (buffer) label.appendChild(document.createTextNode(buffer));
    } else {
      label.textContent = cmd.label;
    }
    const hint = document.createElement("small");
    hint.textContent = cmd.hint;
    li.append(label, hint);
    li.addEventListener("click", () => { runCommand(index); });
    return li;
  }
  function render() {
    const query = input.value.trim();
    const frec = loadFrecency();
    const scored = [];
    for (const cmd of COMMANDS) {
      const m = fuzzyMatch(cmd.label + " " + cmd.hint, query);
      if (!m) continue;
      scored.push({cmd, score: m.score + (Number(frec[cmd.id]) || 0) * 3, positions: m.positions});
    }
    scored.sort((a, b) => b.score - a.score || a.cmd.label.localeCompare(b.cmd.label));
    rendered = scored.map(s => s.cmd);
    if (active >= rendered.length) active = rendered.length ? rendered.length - 1 : 0;
    if (active < 0) active = 0;
    list.replaceChildren();
    if (!rendered.length) {
      const li = document.createElement("li");
      li.setAttribute("role", "option");
      li.setAttribute("aria-disabled", "true");
      li.textContent = "No matching command";
      list.appendChild(li);
      input.setAttribute("aria-activedescendant", "");
      return;
    }
    rendered.forEach((cmd, i) => list.appendChild(buildOption(cmd, i, query ? scored[i].positions : [])));
    input.setAttribute("aria-activedescendant", "cmdk-opt-" + active);
  }
  function moveActive(delta) {
    if (!rendered.length) return;
    active = (active + delta + rendered.length) % rendered.length;
    render();
  }
  function runCommand(index) {
    const cmd = rendered[index];
    if (!cmd) return;
    bumpFrecency(cmd.id);
    close();
    try { cmd.run(); } catch (e) { /* navigation failures are non-fatal */ }
  }
  function open() {
    lastFocus = (typeof document !== "undefined" && document.activeElement) || null;
    input.value = "";
    active = 0;
    if (typeof dlg.showModal === "function") {
      if (!dlg.open) dlg.showModal();
    } else {
      dlg.setAttribute("open", "");
    }
    render();
    if (typeof input.focus === "function") input.focus();
  }
  function close() {
    if (typeof dlg.close === "function" && dlg.open) dlg.close();
    else dlg.removeAttribute("open");
    if (lastFocus && typeof lastFocus.focus === "function") lastFocus.focus();
  }
  input.addEventListener("input", () => { active = 0; render(); });
  input.addEventListener("keydown", ev => {
    if (ev.key === "ArrowDown") { ev.preventDefault(); moveActive(1); }
    else if (ev.key === "ArrowUp") { ev.preventDefault(); moveActive(-1); }
    else if (ev.key === "Enter") { ev.preventDefault(); runCommand(active); }
    else if (ev.key === "Escape") { ev.preventDefault(); close(); }
  });
  if (openBtn) openBtn.addEventListener("click", open);
  if (closeBtn) closeBtn.addEventListener("click", close);
  dlg.addEventListener("cancel", ev => { ev.preventDefault(); close(); });
  if (document.addEventListener) {
    document.addEventListener("keydown", ev => {
      if ((ev.ctrlKey || ev.metaKey) && !ev.altKey && (ev.key === "k" || ev.key === "K")) {
        ev.preventDefault();
        if (dlg.open || (dlg.hasAttribute && dlg.hasAttribute("open"))) close(); else open();
      }
    });
  }
})();

initEngine();
