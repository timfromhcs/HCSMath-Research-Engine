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
* { box-sizing: border-box; }
body { margin:0; font:16px/1.5 system-ui, sans-serif; background:var(--bg); color:var(--fg); }
header, nav, main, footer { max-width:64rem; margin:0 auto; padding:1rem; }
h1 { font-size:1.4rem; margin:.2rem 0; }
h2 { font-size:1.1rem; margin-top:0; }
.skip-link { position:absolute; left:-9999px; top:auto; width:1px; height:1px; overflow:hidden; }
.skip-link:focus { position:static; width:auto; height:auto; display:inline-block;
  padding:.4rem .8rem; background:var(--card); color:var(--info); border:2px solid var(--info); }
nav a { display:inline-flex; align-items:center; min-height:28px; margin-right:1rem; color:var(--info); }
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
button:disabled { opacity:.65; cursor:default; }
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
.status-card .label { font-size:.85rem; color:var(--fg); opacity:.7; }
.status-card .value { font-size:1.2rem; font-weight:700; margin-top:.25rem; }

/* Error state */
.error-box { background:var(--bg); border:1px solid var(--bad); border-radius:.4rem;
  padding:.75rem; margin:.5rem 0; }
.error-box .error-title { color:var(--bad); font-weight:600; }

/* Theme toggle */
#theme-toggle { position:fixed; top:1rem; right:1rem; z-index:1000; }

/* Responsive */
@media (max-width: 768px) {
  header, nav, main, footer { padding:.5rem; }
  .chart-row { grid-template-columns:5rem minmax(3rem, 1fr) 3rem; }
  nav a { margin-right:.5rem; font-size:.9rem; }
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
  <nav aria-label="Sections">
    <a href="#dashboard">Dashboard</a><a href="#theorems">Theorems</a>
    <a href="#campaign">Campaign</a>
    <a href="#statement">Statement check</a><a href="#audit">Audit / kernel</a>
    <a href="#counter">Counter-prover</a><a href="#explorer">Tool explorer</a>
    <a href="#evidence">Evidence</a>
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

  <section id="explorer" aria-labelledby="explorer-h">
    <div class="section-header">
      <h2 id="explorer-h">Tool explorer</h2>
    </div>
    <p>Inspect registered read-only tools and their input schemas. Results retain
       the evidence status returned by the tool.</p>
    <label for="tool-name">Read-only tool</label>
    <select id="tool-name"><option>Loading tools…</option></select>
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
    $("tool-name").replaceChildren(...readOnlyTools.map(t => {
      const option = document.createElement("option");
      option.value = t.name; option.textContent = t.name; return option;
    }));
    if (readOnlyTools.some(t => t.name === "verify_statement")) $("tool-name").value = "verify_statement";
    $("tool-run").disabled = !readOnlyTools.length;
    showToolSchema();
  } catch (e) {
    show("tool-schema", {error: "Tool discovery failed: " + String(e)});
  }
}
$("tool-name").addEventListener("change", showToolSchema);
$("tool-run").addEventListener("click", async () => {
  try {
    const args = JSON.parse($("tool-args").value);
    if (!args || Array.isArray(args) || typeof args !== "object") throw new Error("Object required");
    show("tool-out", await post("/tools/call", {name: $("tool-name").value, arguments: args}));
  } catch (e) {
    show("tool-out", {error: String(e)});
  }
});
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
