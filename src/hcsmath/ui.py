"""Embedded local web UI (Phase 1): one self-contained HTML page.

No build step, no CDN, no external requests — served by the API process
at ``GET /`` and usable offline (sibling pattern: HCScrypt's static UI,
HCSInfer's embedded web UI; see plan §3). Status badges always render
the evidence-derived status string from the API; the UI itself never
upgrades a claim. Accessibility target: WCAG 2.2 AA (semantic
landmarks, focus-visible, status never colour-only).
"""
from __future__ import annotations

HTML = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>HCSMath Research Engine — Lead cockpit</title>
<style>
:root { color-scheme: light dark; --bg:#f7f7f5; --fg:#1b1b18; --card:#fff;
  --line:#d8d8d0; --ok:#146c2e; --warn:#8a5a00; --bad:#a11; --info:#2456a6;
  --shadow:0 1px 3px rgba(0,0,0,.12), 0 1px 2px rgba(0,0,0,.24); }
@media (prefers-color-scheme: dark) {
  :root:not([data-theme]) { --bg:#121210; --fg:#ecece6; --card:#1c1c19; --line:#3a3a34;
    --ok:#7ddb9a; --warn:#f0c36d; --bad:#ff9a8a; --info:#9db9ec;
    --shadow:0 1px 3px rgba(0,0,0,.4), 0 1px 2px rgba(0,0,0,.6); } }
:root[data-theme="dark"] { color-scheme: dark; --bg:#121210; --fg:#ecece6; --card:#1c1c19; --line:#3a3a34;
  --ok:#7ddb9a; --warn:#f0c36d; --bad:#ff9a8a; --info:#9db9ec;
  --shadow:0 1px 3px rgba(0,0,0,.4), 0 1px 2px rgba(0,0,0,.6); }
:root[data-theme="light"] { color-scheme: light; --bg:#f7f7f5; --fg:#1b1b18; --card:#fff;
  --line:#d8d8d0; --ok:#146c2e; --warn:#8a5a00; --bad:#a11; --info:#2456a6;
  --shadow:0 1px 3px rgba(0,0,0,.12), 0 1px 2px rgba(0,0,0,.24); }
:root { --muted-fg:#475569; }
@media (prefers-color-scheme: dark) { :root:not([data-theme]) { --muted-fg:#b8b5a8; } }
:root[data-theme="dark"] { --muted-fg:#b8b5a8; }
:root[data-theme="light"] { --muted-fg:#475569; }
* { box-sizing: border-box; }
body { margin:0; font:16px/1.5 system-ui, sans-serif; background:var(--bg); color:var(--fg); }
header, nav, main, footer { max-width:64rem; margin:0 auto; padding:1rem; }
h1 { font-size:1.4rem; margin:.2rem 0; }
h2 { font-size:1.1rem; margin-top:0; }
.skip-link { position:absolute; left:-9999px; top:auto; width:1px; height:1px; overflow:hidden; }
.skip-link:focus { position:static; width:auto; height:auto; display:inline-block;
  padding:.4rem .8rem; background:var(--card); color:var(--info); border:2px solid var(--info); }
nav a { display:inline-flex; align-items:center; min-height:28px; margin-right:1rem; color:var(--info); }
.nav-actions { display:flex; flex-wrap:wrap; gap:.5rem; margin:.4rem 0; }
nav.sidebar { display:flex; flex-wrap:wrap; gap:.25rem 1rem; align-items:center; }
nav.sidebar.collapsed a { margin-right:.25rem; }
nav.sidebar.collapsed .nav-label { position:absolute; width:1px; height:1px; overflow:hidden; clip:rect(0 0 0 0); white-space:nowrap; }
nav.sidebar a .nav-icon { display:inline-block; min-width:1.2em; text-align:center; }
nav.sidebar a .nav-label { margin-left:.3rem; }
kbd { font-family:ui-monospace, monospace; font-size:.8em; border:1px solid var(--line);
  border-radius:.25rem; padding:0 .3rem; background:var(--bg); }
dialog#cmdk { width:min(36rem, 92vw); padding:0; border:1px solid var(--line); border-radius:.6rem;
  background:var(--card); color:var(--fg); box-shadow:var(--shadow); }
dialog#cmdk::backdrop { background:rgba(0,0,0,.45); }
.cmdk-head { padding:.75rem 1rem .25rem; }
.cmdk-head h2 { margin:0 0 .4rem; font-size:1rem; }
#cmdk-input { margin:.25rem 0 .5rem; }
#cmdk-list { list-style:none; margin:0; padding:0 .5rem; max-height:18rem; overflow-y:auto; }
#cmdk-list li { display:flex; justify-content:space-between; gap:.75rem; padding:.45rem .6rem;
  border-radius:.35rem; cursor:pointer; }
#cmdk-list li[aria-selected="true"] { outline:2px solid var(--info); background:var(--bg); }
#cmdk-list li small { color:var(--muted-fg); }
#cmdk-list mark { background:var(--info); color:#fff; border-radius:.15rem; }
.cmdk-foot { display:flex; justify-content:space-between; align-items:center; gap:.5rem;
  padding:.5rem 1rem .75rem; color:var(--muted-fg); font-size:.85rem; }
section { background:var(--card); border:1px solid var(--line); border-radius:.6rem;
  padding:1rem; margin-bottom:1rem; box-shadow:var(--shadow); }
.section-header { display:flex; justify-content:space-between; align-items:center; margin-bottom:.5rem; }
.section-header h2 { margin:0; }
.badge { display:inline-block; padding:.05rem .5rem; border:1px solid currentColor;
  border-radius:1rem; font-size:.85rem; font-weight:600; }
.b-ok { color:var(--ok); } .b-warn { color:var(--warn); }
.b-bad { color:var(--bad); } .b-info { color:var(--info); }
table { border-collapse:collapse; width:100%; }
.th-wrap { overflow-x:auto; }
th, td { border-bottom:1px solid var(--line); text-align:left; padding:.35rem .5rem;
  vertical-align:top; white-space:nowrap; }
th { font-weight:600; background:var(--bg); }
td.wrap, .hash { white-space:normal; }
code, pre { font-family:ui-monospace, monospace; font-size:.9em; }
pre { white-space:pre-wrap; background:var(--bg); border:1px solid var(--line);
  border-radius:.4rem; padding:.6rem; min-height:2.2rem; }
textarea, input, select { width:100%; min-height:28px; padding:.5rem; margin:.3rem 0 .7rem;
  background:var(--card); color:var(--fg); border:1px solid var(--line); border-radius:.4rem; }
button { min-height:28px; min-width:28px; padding:.5rem 1rem; border:1px solid var(--line); border-radius:.4rem;
  background:var(--card); color:var(--fg); font-weight:600; cursor:pointer; }
button:hover:not(:disabled) { background:var(--bg); }
button:disabled { color:var(--muted-fg); background:var(--bg); cursor:not-allowed; }
button.primary { background:var(--info); color:#fff; border-color:var(--info); }
button.primary:hover:not(:disabled) { opacity:.9; }
button.small { padding:.25rem .5rem; font-size:.85rem; min-height:24px; }
.chart-row { display:grid; grid-template-columns:7rem minmax(5rem, 1fr) 4rem;
  gap:.5rem; align-items:center; margin:.25rem 0; }
.chart-row meter { width:100%; }
:focus-visible { outline:3px solid var(--info); outline-offset:2px; }
.hash { font-size:.8em; word-break:break-all; }

/* Loading overlay */
#loading-overlay { position:fixed; top:0; left:0; right:0; bottom:0;
  background:rgba(0,0,0,.5); display:none; align-items:center; justify-content:center; z-index:9999; }
#loading-overlay.active { display:flex; }
.spinner { width:40px; height:40px; border:4px solid var(--line); border-top-color:var(--info);
  border-radius:50%; animation:spin 1s linear infinite; }
@keyframes spin { to { transform:rotate(360deg); } }

/* Toast notifications */
#toast-container { position:fixed; bottom:1rem; right:1rem; z-index:10000; }
.toast { background:var(--card); border:1px solid var(--line); border-radius:.4rem;
  padding:.75rem 1rem; margin-top:.5rem; box-shadow:var(--shadow); max-width:300px;
  animation:slideIn .3s ease-out; }
.toast.success { border-left:4px solid var(--ok); }
.toast.error { border-left:4px solid var(--bad); }
.toast.info { border-left:4px solid var(--info); }
@keyframes slideIn { from { transform:translateX(100%); opacity:0; } to { transform:translateX(0); opacity:1; } }

/* Dashboard status cards */
.status-grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(200px, 1fr)); gap:1rem; margin-top:1rem; }
.status-card { background:var(--bg); border:1px solid var(--line); border-radius:.4rem; padding:.75rem; }
.status-card .label { font-size:.85rem; color:var(--muted-fg); }
.status-card .value { font-size:1.2rem; font-weight:700; margin-top:.25rem; }

/* Error state */
.error-box { background:var(--bg); border:1px solid var(--bad); border-radius:.4rem;
  padding:.75rem; margin:.5rem 0; }
.error-box .error-title { color:var(--bad); font-weight:600; }

/* Theme toggle */
#theme-toggle { position:fixed; top:1rem; right:1rem; z-index:1000; }

.cas-grid { display:grid; grid-template-columns:repeat(auto-fit, minmax(140px, 1fr)); gap:.75rem; }
.cas-actions { display:flex; flex-wrap:wrap; gap:.5rem; margin:.5rem 0; }
#cas-plot { margin-top:.75rem; overflow-x:auto; }
#cas-plot svg { max-width:100%; height:auto; display:block; }

/* Responsive */
@media (max-width: 768px) {
  header, nav, main, footer { padding:.5rem; }
  .chart-row { grid-template-columns:5rem minmax(3rem, 1fr) 3rem; }
  nav a { margin-right:.5rem; font-size:.9rem; }
}
@media (prefers-reduced-motion: reduce) {
  .spinner { animation:none; }
  .toast { animation:none; }
}
</style>
</head>
<body>
<a class="skip-link" href="#main">Skip to main content</a>
<button id="theme-toggle" type="button" aria-label="Toggle color theme" title="Toggle color theme"><span aria-hidden="true">🌓</span> <span id="theme-label">Theme</span></button>
<div id="loading-overlay" role="status" aria-live="polite" aria-label="Loading">
  <div class="spinner"></div>
</div>
<div id="toast-container" aria-live="polite"></div>
<header>
  <h1>HCSMath Research Engine</h1>
  <p>Local-first research cockpit. A status shown here is only ever as
     strong as its Lean-kernel evidence — this page never upgrades a claim.
     <span class="badge b-info">i pending_verification = unverified until kernel evidence exists</span></p>
  <div class="nav-actions">
    <button id="nav-toggle" type="button" aria-expanded="true" aria-controls="sections-nav"
            title="Collapse or expand the section navigation (keyboard: [)">☰ Collapse sections</button>
    <button id="cmdk-open" type="button" title="Open the command palette (Ctrl/⌘ K)">Commands <kbd>Ctrl K</kbd></button>
  </div>
  <nav id="sections-nav" class="sidebar" aria-label="Sections">
    <a href="#dashboard" title="Dashboard"><span class="nav-icon" aria-hidden="true">▦</span><span class="nav-label">Dashboard</span></a>
    <a href="#theorems" title="Theorems"><span class="nav-icon" aria-hidden="true">≡</span><span class="nav-label">Theorems</span></a>
    <a href="#campaign" title="Campaign"><span class="nav-icon" aria-hidden="true">◔</span><span class="nav-label">Campaign</span></a>
    <a href="#statement" title="Statement check"><span class="nav-icon" aria-hidden="true">✓</span><span class="nav-label">Statement check</span></a>
    <a href="#audit" title="Audit / kernel"><span class="nav-icon" aria-hidden="true">✓</span><span class="nav-label">Audit / kernel</span></a>
    <a href="#counter" title="Counter-prover"><span class="nav-icon" aria-hidden="true">✗</span><span class="nav-label">Counter-prover</span></a>
    <a href="#cas" title="CAS workbench"><span class="nav-icon" aria-hidden="true">∑</span><span class="nav-label">CAS workbench</span></a>
    <a href="#explorer" title="Tool explorer"><span class="nav-icon" aria-hidden="true">⚙</span><span class="nav-label">Tool explorer</span></a>
    <a href="#evidence" title="Evidence"><span class="nav-icon" aria-hidden="true">◎</span><span class="nav-label">Evidence</span></a>
  </nav>
</header>
<main id="main" tabindex="-1">
  <section id="dashboard" aria-labelledby="dashboard-h">
    <div class="section-header">
      <h2 id="dashboard-h">Dashboard</h2>
      <button id="refresh-dashboard" type="button" class="small" aria-label="Refresh dashboard">↻ Refresh</button>
    </div>
    <div id="health">API health: <span class="badge b-warn">… loading</span></div>
    <p id="counts">Theorems: …</p>
    <div class="status-grid">
      <div class="status-card">
        <div class="label">API Status</div>
        <div class="value" id="api-status">…</div>
      </div>
      <div class="status-card">
        <div class="label">Total Theorems</div>
        <div class="value" id="total-theorems">…</div>
      </div>
      <div class="status-card">
        <div class="label">Total Attempts</div>
        <div class="value" id="total-attempts">…</div>
      </div>
      <div class="status-card">
        <div class="label">Close Rate</div>
        <div class="value" id="close-rate">…</div>
      </div>
    </div>
  </section>

  <section id="theorems" aria-labelledby="theorems-h">
    <div class="section-header">
      <h2 id="theorems-h">Theorems</h2>
      <button id="refresh-theorems" type="button" class="small" aria-label="Refresh theorems">↻ Refresh</button>
    </div>
    <label for="q">Search title</label>
    <input id="q" type="search" placeholder="e.g. add">
    <button id="search" type="button" class="primary">Search</button>
    <div id="theorem-list" aria-live="polite">Loading…</div>
  </section>

  <section id="campaign" aria-labelledby="campaign-h">
    <div class="section-header">
      <h2 id="campaign-h">Campaign (attempt log — measurement, not proof)</h2>
      <button id="refresh-campaign" type="button" class="small" aria-label="Refresh campaign">↻ Refresh</button>
    </div>
    <div id="campaign-summary" aria-live="polite">Loading…</div>
    <div id="campaign-chart" role="img" aria-label="Attempts by outcome"></div>
    <div id="campaign-list" aria-live="polite"></div>
    <div id="campaign-history" aria-live="polite"></div>
    <p><small>Closed = REPL reported zero goals during search. Candidate only —
       not formally verified until kernel check + axiom audit pass. Rates are
       measurements on logged data; always shown as closed/attempts.</small></p>
  </section>

  <section id="statement" aria-labelledby="statement-h">
    <div class="section-header">
      <h2 id="statement-h">Statement check (fidelity only — not a proof)</h2>
    </div>
    <label for="stmt">Statement</label>
    <textarea id="stmt" rows="3">for all natural n, n + 0 = n</textarea>
    <label for="fmt">Format</label>
    <select id="fmt"><option value="natural_language">natural language (subset)</option>
    <option value="lean">Lean (subset)</option></select>
    <button id="verify" type="button" class="primary">Check fidelity</button>
    <pre id="verify-out" aria-live="polite"></pre>
  </section>

  <section id="audit" aria-labelledby="audit-h">
    <div class="section-header">
      <h2 id="audit-h">Lean audit &amp; kernel check (evidence only)</h2>
    </div>
    <label for="src">Lean source</label>
    <textarea id="src" rows="6">theorem add_zero_example : forall n : Nat, n + 0 = n := by sorry</textarea>
    <button id="audit-source" type="button">Audit source</button>
    <button id="kernel" type="button">Kernel check</button>
    <pre id="audit-out" aria-live="polite"></pre>
  </section>

  <section id="counter" aria-labelledby="counter-h">
    <div class="section-header">
      <h2 id="counter-h">Counter-prover (bounded — absence is not a proof)</h2>
    </div>
    <label for="cstmt">Statement</label>
    <textarea id="cstmt" rows="3">for all natural n, n + 1 = n</textarea>
    <label for="bound">Bound (0..200)</label>
    <input id="bound" type="number" value="20" min="0" max="200">
    <button id="counter-search" type="button" class="primary">Search counterexample</button>
    <pre id="counter-out" aria-live="polite"></pre>
  </section>

  <section id="cas" aria-labelledby="cas-h">
    <div class="section-header">
      <h2 id="cas-h">CAS workbench (computational — NOT a proof)</h2>
    </div>
    <p>Clean-room symbolic &amp; numeric tools over real semantics. Every result
       carries <code>formally_verified: false</code> and is never a Lean-kernel verdict.</p>
    <label for="cas-expr">Expression</label>
    <input id="cas-expr" type="text" value="x^3 - 2*x - 5">
    <div class="cas-grid">
      <div>
        <label for="cas-var">Variable</label>
        <input id="cas-var" type="text" value="x">
      </div>
      <div>
        <label for="cas-start">Start / lower</label>
        <input id="cas-start" type="number" step="any" value="-2">
      </div>
      <div>
        <label for="cas-stop">Stop / upper</label>
        <input id="cas-stop" type="number" step="any" value="4">
      </div>
      <div>
        <label for="cas-order">Taylor order (0..12)</label>
        <input id="cas-order" type="number" min="0" max="12" value="4">
      </div>
      <div>
        <label for="cas-samples">Plot samples (2..1000)</label>
        <input id="cas-samples" type="number" min="2" max="1000" value="48">
      </div>
    </div>
    <label for="cas-expr-b">Compare expression (for equivalence check)</label>
    <input id="cas-expr-b" type="text" value="(x - 2)*(x + 2)">
    <div class="cas-actions">
      <button id="cas-simplify" type="button">Simplify</button>
      <button id="cas-diff" type="button">Differentiate</button>
      <button id="cas-integrate" type="button">Integrate</button>
      <button id="cas-taylor" type="button">Taylor series</button>
      <button id="cas-poly" type="button">Polynomial info</button>
      <button id="cas-solve" type="button">Solve root</button>
      <button id="cas-equiv" type="button">Check equiv</button>
      <button id="cas-plot-btn" type="button" class="primary">Plot curve</button>
    </div>
    <pre id="cas-out" aria-live="polite"></pre>
    <div id="cas-plot" aria-live="polite"></div>
  </section>

  <section id="explorer" aria-labelledby="explorer-h">
    <div class="section-header">
      <h2 id="explorer-h">Tool explorer</h2>
    </div>
    <p>Inspect registered read-only tools and their input schemas. Results retain
       the evidence status returned by the tool. Tools are grouped by domain
       (core evidence, CAS workbench, number theory, diagnostics).</p>
    <label for="tool-name">Read-only tool</label>
    <select id="tool-name"><option>Loading tools…</option></select>
    <div class="cas-actions" id="tool-presets" aria-label="Quick tool presets">
      <button type="button" class="small" data-preset="matrix_ops">Preset: Linear system</button>
      <button type="button" class="small" data-preset="number_theory">Preset: Goldbach 28</button>
      <button type="button" class="small" data-preset="powerful">Preset: Powerful 72</button>
      <button type="button" class="small" data-preset="collatz">Preset: Collatz 27</button>
    </div>
    <pre id="tool-schema" aria-live="polite"></pre>
    <label for="tool-args">Arguments as JSON</label>
    <textarea id="tool-args" rows="4">{"statement":"for all natural n, n + 0 = n"}</textarea>
    <button id="tool-run" type="button" disabled>Run read-only tool</button>
    <pre id="tool-out" aria-live="polite"></pre>
  </section>

  <section id="evidence" aria-labelledby="evidence-h">
    <div class="section-header">
      <h2 id="evidence-h">Evidence explorer (corpus snapshot — not a kernel verdict)</h2>
      <button id="refresh-evidence" type="button" class="small" aria-label="Refresh evidence">↻ Refresh</button>
    </div>
    <p id="evidence-summary" aria-live="polite">Loading…</p>
    <div id="evidence-modules" aria-live="polite"></div>
  </section>
</main>
<footer>
  <p>Verification rule: only Lean kernel-checked exact propositions with a
     clean axiom audit are <em>formally verified</em>. See VERIFIED_RESULTS.md.
     Local loopback only — unsigned local build; this UI never upgrades a claim.
     Made with love by HCSMEDIA and TimFromHCS.</p>
</footer>
<dialog id="cmdk" aria-labelledby="cmdk-title">
  <div class="cmdk-head">
    <h2 id="cmdk-title">Command palette</h2>
    <label for="cmdk-input">Jump to a section or action</label>
    <input id="cmdk-input" type="text" role="combobox" aria-controls="cmdk-list"
           aria-expanded="true" aria-autocomplete="list" aria-activedescendant=""
           autocomplete="off" placeholder="Type to filter sections and actions…">
  </div>
  <ul id="cmdk-list" role="listbox" aria-label="Commands"></ul>
  <div class="cmdk-foot">
    <span id="cmdk-help">Enter runs · Esc closes · ↑/↓ move</span>
    <button id="cmdk-close" type="button" class="small">Close</button>
  </div>
</dialog>
<script>
"use strict";
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));

/* Loading overlay */
function showLoading() { $("loading-overlay").classList.add("active"); }
function hideLoading() { $("loading-overlay").classList.remove("active"); }

/* Toast notifications */
function toast(message, type = "info") {
  const container = $("toast-container");
  const el = document.createElement("div");
  el.className = "toast " + type;
  el.textContent = message;
  container.appendChild(el);
  setTimeout(() => el.remove(), 5000);
}

function badge(status) {
  const map = { formally_verified: ["b-ok", "\\u2713 formally_verified"],
    pending_verification: ["b-warn", "! pending_verification"],
    conjecture: ["b-info", "? conjecture"], refuted: ["b-bad", "\\u2717 refuted"],
    failed: ["b-bad", "\\u2717 failed"] };
  const m = map[status] || ["b-info", esc(status)];
  return '<span class="badge ' + m[0] + '">' + m[1] + "</span>";
}
function outcomeBadge(o) {
  const map = { closed: ["b-info", "closed (candidate, unverified)"],
    goals: ["b-info", "goals remain"], error: ["b-warn", "error"],
    unknown: ["b-warn", "unknown"] };
  const m = map[o] || ["b-info", esc(o)];
  return '<span class="badge ' + m[0] + '">' + m[1] + "</span>";
}
async function post(path, body) {
  showLoading();
  try {
    const r = await fetch(path, {method: "POST", headers: {"Content-Type": "application/json"},
      body: JSON.stringify(body)});
    return await r.json();
  } catch (e) {
    toast("Request failed: " + String(e), "error");
    return {error: "Request failed: " + String(e)};
  } finally {
    hideLoading();
  }
}
async function get(path) {
  showLoading();
  try {
    const r = await fetch(path);
    return await r.json();
  } catch (e) {
    toast("Request failed: " + String(e), "error");
    return {error: "Request failed: " + String(e)};
  } finally {
    hideLoading();
  }
}
function show(id, obj) { $(id).textContent = JSON.stringify(obj, null, 2); }
function showError(id, message) {
  $(id).innerHTML = '<div class="error-box"><div class="error-title">Error</div><div>' + esc(message) + "</div></div>";
}
function renderTheorems(rows) {
  if (!rows.length) { $("theorem-list").textContent = "No records."; return; }
  let h = '<div class="th-wrap"><table><thead><tr><th>Title</th><th>Status</th><th>Proposition hash</th></tr></thead><tbody>';
  for (const t of rows) h += "<tr><td>" + esc(t.title) + "</td><td>" + badge(t.status) +
    '</td><td class="hash">' + esc(t.proposition_hash) + "</td></tr>";
  $("theorem-list").innerHTML = h + "</tbody></table></div>";
}
async function loadTheorems() {
  const q = $("q").value.trim();
  const data = await get("/theorems");
  if (data.error) { showError("theorem-list", data.error); return; }
  let rows = data.theorems || [];
  if (q) rows = rows.filter(t => t.title.includes(q));
  renderTheorems(rows);
  $("counts").textContent = "Theorems shown: " + rows.length;
  $("total-theorems").textContent = data.total || rows.length;
}
async function loadHealth() {
  try {
    const d = await get("/health");
    if (d.error) throw new Error(d.error);
    $("health").innerHTML = 'API health: <span class="badge b-ok">ok ' + esc(d.status) + "</span>";
    $("api-status").textContent = "OK";
  } catch (e) {
    $("health").innerHTML = 'API health: <span class="badge b-bad">unreachable</span>';
    $("api-status").textContent = "Unreachable";
  }
}
async function loadDashboardStats() {
  try {
    const s = await get("/attempts/summary");
    if (s.error) return;
    if (s.log_present) {
      $("total-attempts").textContent = s.total || 0;
      const rate = Math.round((s.close_rate_overall || 0) * 100);
      $("close-rate").textContent = rate + "%";
    } else {
      $("total-attempts").textContent = "—";
      $("close-rate").textContent = "—";
    }
  } catch (e) { /* silent */ }
}
$("search").addEventListener("click", loadTheorems);
$("q").addEventListener("keydown", e => { if (e.key === "Enter") loadTheorems(); });
$("refresh-theorems").addEventListener("click", loadTheorems);
$("refresh-dashboard").addEventListener("click", () => { loadHealth(); loadTheorems(); loadDashboardStats(); });
$("refresh-campaign").addEventListener("click", loadCampaign);
$("refresh-evidence").addEventListener("click", loadEvidence);
$("verify").addEventListener("click", async () =>
  show("verify-out", await post("/verify_statement",
    {statement: $("stmt").value, format: $("fmt").value})));
async function checkSource(path) {
  $("audit-source").disabled = $("kernel").disabled = true;
  $("audit-out").textContent = "Checking…";
  try { show("audit-out", await post(path, {source: $("src").value})); }
  finally { $("audit-source").disabled = $("kernel").disabled = false; }
}
$("audit-source").addEventListener("click", () => checkSource("/audit_lean"));
$("kernel").addEventListener("click", () => checkSource("/kernel_check"));
$("counter-search").addEventListener("click", async () =>
  show("counter-out", await post("/counterexample_search",
    {statement: $("cstmt").value, bound: Number($("bound").value)})));
async function loadCampaignHistory(hash) {
  const d = await get("/attempts/records?statement_hash=" + encodeURIComponent(hash) + "&limit=100");
  if (d.error) { showError("campaign-history", d.error); return; }
  let h = '<div class="th-wrap"><h3>History (file order)</h3><table><thead><tr><th>#</th><th>Tactic</th><th>Outcome</th><th>Depth</th><th>Source</th></tr></thead><tbody>';
  (d.records || []).forEach((rec, i) => {
    h += "<tr><td>" + (i + 1) + "</td><td><code>" + esc(rec.tactic) + "</code></td><td>" +
      outcomeBadge(rec.outcome) + "</td><td>" + esc(rec.depth) + "</td><td>" + esc(rec.source) + "</td></tr>";
  });
  $("campaign-history").innerHTML = h + "</tbody></table></div>";
}
function renderOutcomeChart(outcomes) {
  const chart = $("campaign-chart");
  chart.replaceChildren();
  const entries = Object.entries(outcomes).filter(([, n]) => Number.isSafeInteger(n) && n > 0);
  const max = Math.max(1, ...entries.map(([, n]) => n));
  for (const [label, count] of entries) {
    const row = document.createElement("div"); row.className = "chart-row";
    const name = document.createElement("span"); name.textContent = label;
    const meter = document.createElement("meter");
    meter.min = 0; meter.max = max; meter.value = count;
    meter.setAttribute("aria-label", label + " attempts");
    const value = document.createElement("span"); value.textContent = String(count);
    row.append(name, meter, value); chart.append(row);
  }
}
async function loadCampaign() {
  try {
    const s = await get("/attempts/summary");
    if (s.error) { showError("campaign-summary", s.error); return; }
    const corrupt = s.corrupt_lines > 0
      ? ' <span class="badge b-warn">! ' + esc(s.corrupt_lines) + " corrupt lines skipped</span>" : "";
    if (!s.log_present) {
      $("campaign-summary").innerHTML = "<p>No attempt log yet. Attempts are recorded when a search runs with an attempt log configured.</p>" + corrupt;
      $("campaign-list").textContent = ""; return;
    }
    const bo = s.by_outcome || {};
    renderOutcomeChart(bo);
    $("campaign-summary").innerHTML =
      "<p>Total attempts: <strong>" + esc(s.total) + "</strong>. " +
      "Statements: " + esc(s.statements) + ". Closed: " + esc(s.closed) + "/" + esc(s.total) +
      " (" + esc(Math.round((s.close_rate_overall || 0) * 100)) + "%).</p>" +
      "<p>Goals: " + esc(bo.goals || 0) + ". Errors: " + esc(bo.error || 0) +
      ". Unknown: " + esc(bo.unknown || 0) + "." + corrupt + "</p>";
    const d = await get("/attempts/statements?limit=50");
    if (d.error) { showError("campaign-list", d.error); return; }
    let h = '<div class="th-wrap"><table><thead><tr><th>Statement (command-text hash)</th><th>Attempts</th><th>Closed</th><th>Close rate</th><th>Errors</th><th>Sources</th><th>Tactics tried</th><th>Max depth</th><th></th></tr></thead><tbody>';
    for (const row of (d.rows || [])) {
      const srcs = Object.entries(row.sources || {}).map(([k, v]) => esc(k) + ": " + esc(v)).join(", ");
      h += '<tr><td class="hash" title="' + esc(row.statement_hash) + '">' + esc(String(row.statement_hash).slice(0, 12)) +
        "…</td><td>" + esc(row.attempts) + "</td><td>" + esc(row.closed) + "</td><td>" + esc(row.closed) + "/" +
        esc(row.attempts) + " (" + esc(Math.round((row.close_rate || 0) * 100)) + "%)</td><td>" + esc(row.error) +
        "</td><td>" + srcs + "</td><td>" + esc(row.tactics_tried) + "</td><td>" + esc(row.last_depth_max) +
        '</td><td><button type="button" class="small" data-hash="' + esc(row.statement_hash) + '">History</button></td></tr>';
    }
    $("campaign-list").innerHTML = h + "</tbody></table></div>";
    document.querySelectorAll("#campaign-list button[data-hash]").forEach(b =>
      b.addEventListener("click", () => loadCampaignHistory(b.getAttribute("data-hash"))));
  } catch (e) {
    showError("campaign-summary", "Campaign log unreachable.");
  }
}
let readOnlyTools = [];
/* Wave 5: tool explorer grouped by domain (native optgroup, keyboard-friendly). */
const TOOL_DOMAINS = [
  {label: "Core evidence", names: ["list_theorems", "verify_statement", "audit_lean",
    "search_problems", "counterexample_search", "counterexample_search_z3",
    "kernel_check", "axiom_audit"]},
  {label: "CAS workbench", names: ["symbolic_diff", "numeric_eval", "plot_samples",
    "symbolic_simplify", "symbolic_integrate", "taylor_series", "polynomial_info",
    "numeric_solve", "expression_equiv", "matrix_ops"]},
  {label: "Number theory", names: ["number_theory"]},
  {label: "Agent / diagnostics", names: ["repl_probe", "repl_search", "llm_propose",
    "ingest_conjecture", "so_rsi_report"]},
];
function showToolSchema() {
  const tool = readOnlyTools.find(t => t.name === $("tool-name").value);
  show("tool-schema", tool ? tool.inputSchema : {error: "No read-only tools available"});
}
async function loadTools() {
  try {
    const response = await fetch("/capabilities");
    if (!response.ok) throw new Error("HTTP " + response.status);
    const data = await response.json();
    readOnlyTools = (data.tools || []).filter(t => t.annotations && t.annotations.readOnlyHint);
    const byName = new Map(readOnlyTools.map(t => [t.name, t]));
    const placed = new Set();
    const groups = [];
    for (const domain of TOOL_DOMAINS) {
      const opts = domain.names.filter(n => byName.has(n)).map(n => {
        placed.add(n);
        const option = document.createElement("option");
        option.value = n; option.textContent = n; return option;
      });
      if (opts.length) {
        const og = document.createElement("optgroup");
        og.label = domain.label;
        og.append(...opts);
        groups.push(og);
      }
    }
    const rest = readOnlyTools.filter(t => !placed.has(t.name)).map(t => {
      const option = document.createElement("option");
      option.value = t.name; option.textContent = t.name; return option;
    });
    if (rest.length) {
      const og = document.createElement("optgroup");
      og.label = "Other"; og.append(...rest); groups.push(og);
    }
    $("tool-name").replaceChildren(...groups);
    if (readOnlyTools.some(t => t.name === "verify_statement")) $("tool-name").value = "verify_statement";
    $("tool-run").disabled = !readOnlyTools.length;
    showToolSchema();
  } catch (e) {
    show("tool-schema", {error: "Tool discovery failed: " + String(e)});
  }
}
$("tool-name").addEventListener("change", showToolSchema);
const TOOL_PRESETS = {
  matrix_ops: {name: "matrix_ops", args: {operation: "solve", matrix_a: [["2", "1"], ["1", "3"]], vector: ["5", "5"]}},
  number_theory: {name: "number_theory", args: {operation: "goldbach_pairs", n: 28}},
  powerful: {name: "number_theory", args: {operation: "is_powerful", n: 72}},
  collatz: {name: "number_theory", args: {operation: "collatz_orbit", n: 27, max_steps: 200}},
};
$("tool-presets").addEventListener("click", ev => {
  const btn = ev.target.closest("button[data-preset]");
  if (!btn) return;
  const preset = TOOL_PRESETS[btn.getAttribute("data-preset")];
  if (!preset) return;
  $("tool-name").value = preset.name;
  showToolSchema();
  $("tool-args").value = JSON.stringify(preset.args, null, 2);
});
$("tool-run").addEventListener("click", async () => {
  try {
    const args = JSON.parse($("tool-args").value);
    if (!args || Array.isArray(args) || typeof args !== "object") throw new Error("Object required");
    show("tool-out", await post("/tools/call", {name: $("tool-name").value, arguments: args}));
  } catch (e) {
    show("tool-out", {error: String(e)});
  }
});

/* CAS workbench helpers (offline, safe DOM/SVG rendering). */
function renderCasPlotSvg(points, exprLabel, varLabel) {
  const ns = "http://www.w3.org/2000/svg";
  const w = 640, h = 240, pl = 52, pr = 16, pt = 28, pb = 34;
  const pw = w - pl - pr, ph = h - pt - pb;
  const xs = points.map(p => Number(p.x));
  const ys = points.map(p => Number(p.y));
  let xmin = Math.min(...xs), xmax = Math.max(...xs);
  let ymin = Math.min(...ys), ymax = Math.max(...ys);
  if (!Number.isFinite(xmin) || !Number.isFinite(xmax) ||
      !Number.isFinite(ymin) || !Number.isFinite(ymax)) return null;
  if (xmin === xmax) { xmin -= 1; xmax += 1; }
  if (ymin === ymax) { ymin -= 1; ymax += 1; }
  else { const m = (ymax - ymin) * 0.08; ymin -= m; ymax += m; }
  const sx = x => pl + (x - xmin) / (xmax - xmin) * pw;
  const sy = y => pt + ph - (y - ymin) / (ymax - ymin) * ph;
  const mk = (tag, attrs, text) => {
    const el = document.createElementNS(ns, tag);
    for (const [k, v] of Object.entries(attrs || {})) el.setAttribute(k, String(v));
    if (text !== undefined) el.textContent = String(text);
    return el;
  };
  const svg = mk("svg", {viewBox: "0 0 " + w + " " + h, role: "img",
    "aria-label": "Plot of " + exprLabel + " vs " + varLabel});
  svg.append(mk("title", {}, "Plot of " + exprLabel));
  svg.append(mk("rect", {x: 0, y: 0, width: w, height: h, rx: 8,
    fill: "var(--card)", stroke: "var(--line)"}));
  svg.append(mk("text", {x: w / 2, y: 18, "text-anchor": "middle",
    "font-size": 12, "font-weight": 600, fill: "var(--fg)"}, exprLabel));
  for (const frac of [0, 0.25, 0.5, 0.75, 1]) {
    const gy = pt + frac * ph;
    const yv = ymax - frac * (ymax - ymin);
    svg.append(mk("line", {x1: pl, y1: gy.toFixed(1), x2: w - pr, y2: gy.toFixed(1),
      stroke: "var(--line)", "stroke-dasharray": "2,3"}));
    svg.append(mk("text", {x: pl - 6, y: (gy + 4).toFixed(1), "text-anchor": "end",
      "font-size": 10, fill: "var(--fg)"}, yv.toPrecision(3)));
  }
  if (ymin <= 0 && ymax >= 0) {
    const zy = sy(0).toFixed(1);
    svg.append(mk("line", {x1: pl, y1: zy, x2: w - pr, y2: zy,
      stroke: "var(--fg)", opacity: 0.5}));
  }
  if (xmin <= 0 && xmax >= 0) {
    const zx = sx(0).toFixed(1);
    svg.append(mk("line", {x1: zx, y1: pt, x2: zx, y2: pt + ph,
      stroke: "var(--fg)", opacity: 0.5}));
  }
  const d = xs.map((x, i) => sx(x).toFixed(2) + "," + sy(ys[i]).toFixed(2)).join(" ");
  svg.append(mk("polyline", {fill: "none", stroke: "var(--info)",
    "stroke-width": 2, points: d}));
  svg.append(mk("text", {x: pl + pw / 2, y: h - 10, "text-anchor": "middle",
    "font-size": 11, fill: "var(--fg)"}, varLabel));
  return svg;
}
async function runCas(tool, args, plotIt) {
  try {
    const res = await post("/tools/call", {name: tool, arguments: args});
    show("cas-out", res);
    const holder = $("cas-plot");
    if (!plotIt) { holder.replaceChildren(); return; }
    if (res && Array.isArray(res.points) && res.points.length) {
      const svg = renderCasPlotSvg(res.points, args.expression, args.variable);
      holder.replaceChildren(...(svg ? [svg] : []));
    } else {
      holder.replaceChildren();
    }
  } catch (e) {
    show("cas-out", {error: String(e)});
  }
}
const casExpr = () => $("cas-expr").value;
const casVar = () => $("cas-var").value.trim() || "x";
$("cas-simplify").addEventListener("click", () =>
  runCas("symbolic_simplify", {expression: casExpr(), variable: casVar()}, false));
$("cas-diff").addEventListener("click", () =>
  runCas("symbolic_diff", {expression: casExpr(), variable: casVar()}, false));
$("cas-integrate").addEventListener("click", () =>
  runCas("symbolic_integrate", {expression: casExpr(), variable: casVar(),
    lower: Number($("cas-start").value), upper: Number($("cas-stop").value)}, false));
$("cas-taylor").addEventListener("click", () =>
  runCas("taylor_series", {expression: casExpr(), variable: casVar(),
    center: Number($("cas-start").value), order: Number($("cas-order").value)}, false));
$("cas-poly").addEventListener("click", () =>
  runCas("polynomial_info", {expression: casExpr(), variable: casVar()}, false));
$("cas-solve").addEventListener("click", () =>
  runCas("numeric_solve", {expression: casExpr(), variable: casVar(),
    start: Number($("cas-start").value), stop: Number($("cas-stop").value)}, false));
$("cas-equiv").addEventListener("click", () =>
  runCas("expression_equiv", {expression_a: casExpr(),
    expression_b: $("cas-expr-b").value, variable: casVar()}, false));
$("cas-plot-btn").addEventListener("click", () =>
  runCas("plot_samples", {expression: casExpr(), variable: casVar(),
    start: Number($("cas-start").value), stop: Number($("cas-stop").value),
    samples: Number($("cas-samples").value)}, true));
async function loadEvidence() {
  try {
    const d = await get("/evidence");
    if (d.error) { showError("evidence-summary", d.error); return; }
    if (!d.available) {
      $("evidence-summary").textContent = d.note || "Snapshot unavailable.";
      return;
    }
    $("evidence-summary").textContent =
      "Version " + d.version + " · " + d.theorems_total +
      " Lean declarations · " + d.test_methods + " tests (" + d.note + ")";
    const table = document.createElement("table");
    const thead = document.createElement("thead");
    thead.innerHTML = "<tr><th>Module</th><th>Declarations</th></tr>";
    const tbody = document.createElement("tbody");
    for (const m of (d.modules || [])) {
      const tr = document.createElement("tr");
      const tdName = document.createElement("td");
      tdName.textContent = m.module;
      const tdCount = document.createElement("td");
      tdCount.textContent = String(m.declarations);
      tr.append(tdName, tdCount);
      tbody.append(tr);
    }
    table.append(thead, tbody);
    $("evidence-modules").replaceChildren(table);
  } catch (e) {
    showError("evidence-summary", "Evidence load failed: " + String(e));
  }
}

/* Theme toggle: data-theme attribute overrides CSS variables.
   Defaults to system preference when no data-theme is set. */
(function() {
  function safeGetItem(key) {
    try { return localStorage.getItem(key); } catch (e) { return null; }
  }
  function safeSetItem(key, value) {
    try { localStorage.setItem(key, value); } catch (e) { /* ignore */ }
  }
  function applyTheme(theme) {
    if (theme === "dark" || theme === "light") {
      document.documentElement.setAttribute("data-theme", theme);
    } else {
      document.documentElement.removeAttribute("data-theme");
    }
    const label = $("theme-label");
    if (label) {
      const isDark = theme === "dark" ||
        (!theme && window.matchMedia("(prefers-color-scheme: dark)").matches);
      label.textContent = isDark ? "Dark" : "Light";
    }
  }
  const saved = safeGetItem("theme");
  applyTheme(saved);
  $("theme-toggle").addEventListener("click", () => {
    const current = document.documentElement.getAttribute("data-theme") ||
      (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
    const next = current === "dark" ? "light" : "dark";
    applyTheme(next);
    safeSetItem("theme", next);
  });
  // Update label when system preference changes (only if no manual override)
  window.matchMedia("(prefers-color-scheme: dark)").addEventListener("change", () => {
    if (!document.documentElement.hasAttribute("data-theme")) applyTheme(null);
  });
})();

/* Wave 5 navigation: collapsible section sidebar (keyboard "[", session only). */
(function initNavCollapse() {
  const btn = $("nav-toggle"), nav = $("sections-nav");
  if (!btn || !nav) return;
  let collapsed = false;
  try { collapsed = sessionStorage.getItem("hcs-nav-collapsed") === "1"; } catch (e) { /* session only */ }
  function apply() {
    nav.classList.toggle("collapsed", collapsed);
    btn.setAttribute("aria-expanded", String(!collapsed));
    btn.textContent = collapsed ? "☰ Expand sections" : "☰ Collapse sections";
  }
  function toggle() {
    collapsed = !collapsed;
    try { sessionStorage.setItem("hcs-nav-collapsed", collapsed ? "1" : "0"); } catch (e) { /* ignore */ }
    apply();
  }
  apply();
  btn.addEventListener("click", toggle);
  document.addEventListener("keydown", ev => {
    const tag = (ev.target && ev.target.tagName) || "";
    if (ev.key === "[" && !ev.ctrlKey && !ev.metaKey && !ev.altKey &&
        !/^(INPUT|TEXTAREA|SELECT)$/.test(tag)) {
      toggle();
    }
  });
})();

/* Wave 5 navigation: Cmd/Ctrl+K command palette (native dialog, ARIA combobox/
   listbox pattern, fuzzy subsequence filter, frecency ordering, focus return).
   Every palette action mirrors a visible button or section link. */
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
    if (location && typeof location.hash === "string") location.hash = "#" + id;
  }
  function clickIfPresent(id) {
    const el = document.getElementById(id);
    if (el && typeof el.click === "function") el.click();
  }
  const COMMANDS = [
    {id: "go-dashboard", label: "Go to Dashboard", hint: "health, counts, status cards", run: () => goSection("dashboard")},
    {id: "go-theorems", label: "Go to Theorems", hint: "search and list theorem records", run: () => goSection("theorems")},
    {id: "focus-theorem-search", label: "Focus theorem search", hint: "filter theorems by title", run: () => { goSection("theorems"); const q = $("q"); if (q) q.focus(); }},
    {id: "go-campaign", label: "Go to Campaign", hint: "attempt log and chart", run: () => goSection("campaign")},
    {id: "go-statement", label: "Go to Statement check", hint: "fidelity only, not a proof", run: () => goSection("statement")},
    {id: "focus-statement", label: "Focus statement input", hint: "check fidelity", run: () => { goSection("statement"); const s = $("stmt"); if (s) s.focus(); }},
    {id: "go-audit", label: "Go to Audit / kernel", hint: "textual audit and kernel check", run: () => goSection("audit")},
    {id: "focus-audit", label: "Focus Lean source input", hint: "audit or kernel check", run: () => { goSection("audit"); const s = $("src"); if (s) s.focus(); }},
    {id: "go-counter", label: "Go to Counter-prover", hint: "bounded search, absence is not a proof", run: () => goSection("counter")},
    {id: "focus-counter", label: "Focus counterexample input", hint: "bounded counterexample search", run: () => { goSection("counter"); const s = $("cstmt"); if (s) s.focus(); }},
    {id: "go-cas", label: "Go to CAS workbench", hint: "symbolic/numeric tools, never a proof", run: () => goSection("cas")},
    {id: "go-explorer", label: "Go to Tool explorer", hint: "read-only tool schemas and runner", run: () => goSection("explorer")},
    {id: "focus-tool", label: "Focus tool arguments", hint: "edit JSON arguments", run: () => { goSection("explorer"); const s = $("tool-args"); if (s) s.focus(); }},
    {id: "go-evidence", label: "Go to Evidence explorer", hint: "corpus snapshot, not a kernel verdict", run: () => goSection("evidence")},
    {id: "refresh-evidence", label: "Refresh evidence", hint: "reload corpus snapshot summary", run: () => clickIfPresent("refresh-evidence")},
    {id: "refresh-dashboard", label: "Refresh dashboard", hint: "reload health and counts", run: () => clickIfPresent("refresh-dashboard")},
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
        if (p > last) { buffer += cmd.label.slice(last, p); }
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
    rendered.forEach((cmd, i) => {
      const src = scored[i];
      list.appendChild(buildOption(cmd, i, query ? src.positions : []));
    });
    input.setAttribute("aria-activedescendant", "cmdk-opt-" + active);
  }
  function moveActive(delta) {
    if (!rendered.length) return;
    active = (active + delta + rendered.length) % rendered.length;
    render();
    const el = document.getElementById("cmdk-opt-" + active);
    if (el && typeof el.scrollIntoView === "function") el.scrollIntoView({block: "nearest"});
  }
  function runCommand(index) {
    const cmd = rendered[index];
    if (!cmd) return;
    bumpFrecency(cmd.id);
    close();
    try { cmd.run(); } catch (e) { toast("Command failed: " + String(e), "error"); }
  }
  function open() {
    lastFocus = document.activeElement || null;
    input.value = "";
    active = 0;
    if (typeof dlg.showModal === "function") {
      if (!dlg.open) dlg.showModal();
    } else {
      dlg.setAttribute("open", "");
    }
    render();
    input.focus();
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
  document.addEventListener("keydown", ev => {
    if ((ev.ctrlKey || ev.metaKey) && !ev.altKey && (ev.key === "k" || ev.key === "K")) {
      ev.preventDefault();
      if (dlg.open || dlg.hasAttribute("open")) close(); else open();
    }
  });
})();

loadHealth(); loadTheorems().catch(e => { showError("theorem-list", String(e)); });
loadDashboardStats();
loadCampaign(); loadTools(); loadEvidence();
</script>
</body>
</html>
"""


def render_index_html() -> str:
    """Return the complete self-contained UI page (no external assets)."""
    return HTML
