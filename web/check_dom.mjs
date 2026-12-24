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
check("index.html has fails-closed fallback for missing demo.js",
  html.includes("__hcsmathDemoLoaded"));

/* ---------- 2. DOM simulation of demo.js ---------- */

class El {
  constructor(tag = "div") {
    this.tagName = tag; this.children = []; this._listeners = {};
    this.classList = { _s: new Set(), add(c) { this._s.add(c); }, remove(c) { this._s.delete(c); }, contains(c) { return this._s.has(c); } };
    this.attributes = {}; this.value = ""; this.textContent = ""; this.innerHTML = "";
    this.disabled = false; this.className = ""; this.scope = ""; this.colSpan = 0;
  }
  addEventListener(t, f) { (this._listeners[t] ||= []).push(f); }
  async dispatch(t, ev = {}) { for (const f of this._listeners[t] || []) await f(ev); }
  appendChild(c) { this.children.push(c); return c; }
  append(...cs) { this.children.push(...cs); }
  replaceChildren(...cs) { this.children = [...cs]; }
  setAttribute(k, v) { this.attributes[k] = v; }
  removeAttribute(k) { delete this.attributes[k]; }
}
const registry = {};
// Mimic the HTML `disabled` attributes so the fails-closed assertion is real.
for (const id of ["fid-run", "counter-run", "audit-run", "tool-run"]) {
  registry[id] = new El("button"); registry[id].disabled = true;
}
const documentShim = {
  getElementById: id => registry[id] || (registry[id] = new El()),
  createElement: tag => new El(tag),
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

// Node cannot import https URLs, so Pyodide loading fails here — exactly the
// fails-closed path a browser shows when the CDN is unreachable.
await new Promise(r => setTimeout(r, 300));
check("engine fails closed when Pyodide cannot load",
  $("engine-status").className.includes("b-bad") &&
  $("fid-out").textContent.includes("no SRI pin") &&
  $("fid-run").disabled === true && $("tool-run").disabled === true);

console.log(failures === 0 ? "\nWEB DOM CHECK OK" : `\nWEB DOM CHECK FAILED (${failures})`);
process.exit(failures === 0 ? 0 : 1);
