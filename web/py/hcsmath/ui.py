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
  --line:#d8d8d0; --ok:#146c2e; --warn:#8a5a00; --bad:#a11; --info:#2456a6; }
@media (prefers-color-scheme: dark) {
  :root { --bg:#121210; --fg:#ecece6; --card:#1c1c19; --line:#3a3a34;
    --ok:#7ddb9a; --warn:#f0c36d; --bad:#ff9a8a; --info:#9db9ec; } }
* { box-sizing: border-box; }
body { margin:0; font:16px/1.5 system-ui, sans-serif; background:var(--bg); color:var(--fg); }
header, nav, main, footer { max-width:64rem; margin:0 auto; padding:1rem; }
h1 { font-size:1.4rem; margin:.2rem 0; }
h2 { font-size:1.1rem; margin-top:0; }
nav a { margin-right:1rem; color:var(--info); }
section { background:var(--card); border:1px solid var(--line); border-radius:.6rem;
  padding:1rem; margin-bottom:1rem; }
.badge { display:inline-block; padding:.05rem .5rem; border:1px solid currentColor;
  border-radius:1rem; font-size:.85rem; font-weight:600; }
.b-ok { color:var(--ok); } .b-warn { color:var(--warn); }
.b-bad { color:var(--bad); } .b-info { color:var(--info); }
table { border-collapse:collapse; width:100%; }
th, td { border-bottom:1px solid var(--line); text-align:left; padding:.35rem .5rem;
  vertical-align:top; }
code, pre { font-family:ui-monospace, monospace; font-size:.9em; }
pre { white-space:pre-wrap; background:var(--bg); border:1px solid var(--line);
  border-radius:.4rem; padding:.6rem; min-height:2.2rem; }
textarea, input, select { width:100%; padding:.5rem; margin:.3rem 0 .7rem;
  background:var(--card); color:var(--fg); border:1px solid var(--line); border-radius:.4rem; }
button { padding:.5rem 1rem; border:1px solid var(--line); border-radius:.4rem;
  background:var(--card); color:var(--fg); font-weight:600; cursor:pointer; }
:focus-visible { outline:3px solid var(--info); outline-offset:2px; }
.hash { font-size:.8em; word-break:break-all; }
</style>
</head>
<body>
<header>
  <h1>HCSMath Research Engine</h1>
  <p>Local-first research cockpit. A status shown here is only ever as
     strong as its Lean-kernel evidence — this page never upgrades a claim.
     <span class="badge b-info">i pending_verification = unverified until kernel evidence exists</span></p>
  <nav aria-label="Sections">
    <a href="#dashboard">Dashboard</a><a href="#theorems">Theorems</a>
    <a href="#statement">Statement check</a><a href="#audit">Audit / kernel</a>
    <a href="#counter">Counter-prover</a>
  </nav>
</header>
<main>
  <section id="dashboard" aria-labelledby="dashboard-h">
    <h2 id="dashboard-h">Dashboard</h2>
    <div id="health">API health: <span class="badge b-warn">… loading</span></div>
    <p id="counts">Theorems: …</p>
  </section>

  <section id="theorems" aria-labelledby="theorems-h">
    <h2 id="theorems-h">Theorems</h2>
    <label for="q">Search title</label>
    <input id="q" type="search" placeholder="e.g. add">
    <button id="search" type="button">Search</button>
    <div id="theorem-list" aria-live="polite">Loading…</div>
  </section>

  <section id="statement" aria-labelledby="statement-h">
    <h2 id="statement-h">Statement check (fidelity only — not a proof)</h2>
    <label for="stmt">Statement</label>
    <textarea id="stmt" rows="3">for all natural n, n + 0 = n</textarea>
    <label for="fmt">Format</label>
    <select id="fmt"><option value="natural_language">natural language (subset)</option>
    <option value="lean">Lean (subset)</option></select>
    <button id="verify" type="button">Check fidelity</button>
    <pre id="verify-out" aria-live="polite"></pre>
  </section>

  <section id="audit" aria-labelledby="audit-h">
    <h2 id="audit-h">Lean audit &amp; kernel check (evidence only)</h2>
    <label for="src">Lean source</label>
    <textarea id="src" rows="6">theorem add_zero_example : forall n : Nat, n + 0 = n := by sorry</textarea>
    <button id="audit" type="button">Audit source</button>
    <button id="kernel" type="button">Kernel check</button>
    <pre id="audit-out" aria-live="polite"></pre>
  </section>

  <section id="counter" aria-labelledby="counter-h">
    <h2 id="counter-h">Counter-prover (bounded — absence is not a proof)</h2>
    <label for="cstmt">Statement</label>
    <textarea id="cstmt" rows="3">for all natural n, n + 1 = n</textarea>
    <label for="bound">Bound (0..200)</label>
    <input id="bound" type="number" value="20" min="0" max="200">
    <button id="counter-search" type="button">Search counterexample</button>
    <pre id="counter-out" aria-live="polite"></pre>
  </section>
</main>
<footer>
  <p>Verification rule: only Lean kernel-checked exact propositions with a
     clean axiom audit are <em>formally verified</em>. See VERIFIED_RESULTS.md.
     Made with love by HCSMEDIA and TimFromHCS.</p>
</footer>
<script>
"use strict";
const $ = id => document.getElementById(id);
const esc = s => String(s).replace(/[&<>"']/g, c => ({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
function badge(status) {
  const map = { formally_verified: ["b-ok", "\\u2713 formally_verified"],
    pending_verification: ["b-warn", "! pending_verification"],
    conjecture: ["b-info", "? conjecture"], refuted: ["b-bad", "\\u2717 refuted"],
    failed: ["b-bad", "\\u2717 failed"] };
  const m = map[status] || ["b-info", esc(status)];
  return '<span class="badge ' + m[0] + '">' + m[1] + "</span>";
}
async function post(path, body) {
  const r = await fetch(path, {method: "POST", headers: {"Content-Type": "application/json"},
    body: JSON.stringify(body)});
  return r.json();
}
function show(id, obj) { $(id).textContent = JSON.stringify(obj, null, 2); }
function renderTheorems(rows) {
  if (!rows.length) { $("theorem-list").textContent = "No records."; return; }
  let h = "<table><thead><tr><th>Title</th><th>Status</th><th>Proposition hash</th></tr></thead><tbody>";
  for (const t of rows) h += "<tr><td>" + esc(t.title) + "</td><td>" + badge(t.status) +
    '</td><td class="hash">' + esc(t.proposition_hash) + "</td></tr>";
  $("theorem-list").innerHTML = h + "</tbody></table>";
}
async function loadTheorems() {
  const q = $("q").value.trim();
  const r = await fetch("/theorems");
  const data = await r.json();
  let rows = data.theorems || [];
  if (q) rows = rows.filter(t => t.title.includes(q));
  renderTheorems(rows);
  $("counts").textContent = "Theorems shown: " + rows.length;
}
async function loadHealth() {
  try {
    const r = await fetch("/health"); const d = await r.json();
    $("health").innerHTML = 'API health: <span class="badge b-ok">ok ' + esc(d.status) + "</span>";
  } catch (e) {
    $("health").innerHTML = 'API health: <span class="badge b-bad">unreachable</span>';
  }
}
$("search").addEventListener("click", loadTheorems);
$("q").addEventListener("keydown", e => { if (e.key === "Enter") loadTheorems(); });
$("verify").addEventListener("click", async () =>
  show("verify-out", await post("/verify_statement",
    {statement: $("stmt").value, format: $("fmt").value})));
$("audit").addEventListener("click", async () =>
  show("audit-out", await post("/audit_lean", {source: $("src").value})));
$("kernel").addEventListener("click", async () =>
  show("audit-out", await post("/kernel_check", {source: $("src").value})));
$("counter-search").addEventListener("click", async () =>
  show("counter-out", await post("/counterexample_search",
    {statement: $("cstmt").value, bound: Number($("bound").value)})));
loadHealth(); loadTheorems();
</script>
</body>
</html>
"""


def render_index_html() -> str:
    """Return the complete self-contained UI page (no external assets)."""
    return HTML
