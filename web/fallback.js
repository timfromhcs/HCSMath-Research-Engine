/* Fails closed if demo.js never executed (missing file, 404, syntax error):
   placeholders must never stay stuck at "Loading…" silently. demo.js sets
   globalThis.__hcsmathDemoLoaded as its first statement; a slow data.json
   fetch or Pyodide download is NOT affected because the flag is set at
   script start, not after the engine is ready.
   Externalized Wave 3 (CSP: no 'unsafe-inline' script-src). */
setTimeout(function () {
  if (globalThis.__hcsmathDemoLoaded) return;
  var msg = "Demo script demo.js could not be loaded — check that demo.js is deployed next to index.html. No engine result is produced.";
  ["counts", "trust", "corpus-count"].forEach(function (id) {
    var el = document.getElementById(id);
    if (el && /Loading|Not loaded|Engine loading/.test(el.textContent)) {
      el.textContent = msg;
      el.classList.add("state-error");
    }
  });
  var status = document.getElementById("engine-status");
  if (status && /loading/i.test(status.textContent)) {
    status.textContent = "engine unavailable: demo.js not loaded (kein Lean-Kernel)";
    status.className = "badge b-bad";
  }
}, 5000);
