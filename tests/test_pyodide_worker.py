"""Q-V20-6 / UIUX V21 Wave 4: Pyodide Web Worker bridge gates (static)."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"


class TestPyodideWorker(unittest.TestCase):
    def test_worker_bridge_exists_and_is_dom_free(self) -> None:
        worker = (WEB / "pyodide_worker.js").read_text(encoding="utf-8")
        self.assertIn("self.onmessage", worker)
        self.assertIn("readonly_tools.run_readonly_tool", worker)
        self.assertIn("py/modules.json", worker)
        self.assertIn("readonly_tools.py", worker)
        self.assertIn("data.json", worker)
        code = worker.split("*/", 1)[-1]  # ignore the header comment
        self.assertNotIn("document", code)
        self.assertNotIn("window", code)
        self.assertNotIn("SharedArrayBuffer", code)

    def test_worker_protocol_messages(self) -> None:
        worker = (WEB / "pyodide_worker.js").read_text(encoding="utf-8")
        for msg_type in ('"init"', '"ready"', '"run"', '"result"',
                         '"error"', '"init_error"'):
            self.assertIn(msg_type, worker)

    def test_demo_prefers_worker_with_main_thread_fallback(self) -> None:
        demo = (WEB / "demo.js").read_text(encoding="utf-8")
        self.assertIn('new Worker("pyodide_worker.js", { type: "module" })', demo)
        self.assertIn("initEngineWorker", demo)
        self.assertIn("initEngineMainThread", demo)
        self.assertIn('typeof Worker === "function"', demo)
        self.assertIn("engineMode", demo)
        self.assertIn("Web Worker", demo)

    def test_check_dom_simulates_worker_bridge(self) -> None:
        dom = (WEB / "check_dom.mjs").read_text(encoding="utf-8")
        self.assertIn("pyodide_worker.js", dom)
        self.assertIn("FakeWorker", dom)
        self.assertIn("worker bridge reaches ready", dom)

    def test_index_mentions_worker_with_fallback(self) -> None:
        index = (WEB / "index.html").read_text(encoding="utf-8")
        self.assertIn("Web Worker when available", index)
        self.assertIn("main-thread fallback", index)


if __name__ == "__main__":
    unittest.main()
