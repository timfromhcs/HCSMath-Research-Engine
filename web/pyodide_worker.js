/* Pyodide module Web Worker bridge (Q-V20-6, UIUX V21 Wave 4).
   Runs the read-only HCSMath engine off the main thread so synchronous
   Python never blocks the UI. The DOM stays on the main thread; this
   worker only touches Pyodide/FS and the read-only tool dispatcher.

   Message protocol (main -> worker):
     {type:"init", pyodideUrl, indexURL}   -> {type:"ready"} | {type:"init_error", message}
     {type:"run", id, name, args}          -> {type:"result", id, result} | {type:"error", id, message}

   Same fail-closed semantics as the main-thread path: every result is
   NOT a proof and carries formally_verified: false (from
   readonly_tools.py). No SharedArrayBuffer/COEP dependency. */
"use strict";

let pyodide = null;

async function boot(cfg) {
  const { loadPyodide } = await import(cfg.pyodideUrl);
  const py = await loadPyodide({ indexURL: cfg.indexURL });
  const names = await (await fetch("py/modules.json")).json();
  py.FS.mkdir("/pkg");
  py.FS.mkdir("/pkg/hcsmath");
  for (const name of names) {
    const code = await (await fetch("py/hcsmath/" + name)).text();
    py.FS.writeFile("/pkg/hcsmath/" + name, code);
  }
  const tools = await (await fetch("readonly_tools.py")).text();
  py.FS.writeFile("/pkg/readonly_tools.py", tools);
  try {
    const dataText = await (await fetch("data.json")).text();
    py.FS.writeFile("/pkg/data.json", dataText);
  } catch { /* snapshot tools fail closed with an honest error */ }
  await py.runPythonAsync(
    "import sys; sys.path.insert(0, '/pkg'); import readonly_tools");
  return py;
}

self.onmessage = async (ev) => {
  const msg = ev.data || {};
  try {
    if (msg.type === "init") {
      pyodide = await boot(msg);
      self.postMessage({ type: "ready" });
    } else if (msg.type === "run") {
      if (!pyodide) throw new Error("engine not ready");
      pyodide.globals.set("tool_name", msg.name);
      pyodide.globals.set("tool_args", JSON.stringify(msg.args));
      const out = await pyodide.runPythonAsync(
        "readonly_tools.run_readonly_tool(tool_name, tool_args)");
      const result = out.toJs({ dict_converter: Object.fromEntries });
      self.postMessage({ type: "result", id: msg.id, result });
    }
  } catch (e) {
    const message = String(e && e.message || e);
    if (msg.type === "run") {
      self.postMessage({ type: "error", id: msg.id, message });
    } else {
      self.postMessage({ type: "init_error", message });
    }
  }
};
