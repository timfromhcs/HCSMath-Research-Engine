"""Q-V20-7 WebGPU probe gates (static): feature detection, CPU fallback,
honest labels, no SharedArrayBuffer dependency, external script only."""
from __future__ import annotations

import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"


class TestWebGpuProbe(unittest.TestCase):
    def test_probe_script_exists_and_is_external(self) -> None:
        probe = (WEB / "webgpu_probe.js").read_text(encoding="utf-8")
        index = (WEB / "index.html").read_text(encoding="utf-8")
        self.assertIn('<script src="webgpu_probe.js" defer></script>', index)
        self.assertNotRegex(index, r"<script(?![^>]*\bsrc=)[^>]*>[\s\S]*?</script>")
        self.assertIn("navigator.gpu", probe)
        self.assertIn("requestAdapter", probe)
        self.assertIn("cpu_fallback", probe)
        self.assertIn("WGSL", probe)
        code = probe.split("*/", 1)[-1]  # ignore the header comment
        self.assertNotIn("SharedArrayBuffer", code)
        self.assertNotIn("style=", index)

    def test_markup_and_honest_labels(self) -> None:
        index = (WEB / "index.html").read_text(encoding="utf-8")
        for needle in ('id="webgpu-status"', 'id="webgpu-run"',
                       'id="webgpu-out"', "WebGPU probe", "not a proof",
                       "no performance claim", "CPU fallback"):
            self.assertIn(needle, index)
        probe = (WEB / "webgpu_probe.js").read_text(encoding="utf-8")
        self.assertIn("not a proof; no performance claim", probe)
        self.assertIn("webgpu_mismatch_cpu_fallback", probe)

    def test_check_dom_covers_cpu_fallback_path(self) -> None:
        dom = (WEB / "check_dom.mjs").read_text(encoding="utf-8")
        self.assertIn("webgpu_probe.js", dom)
        self.assertIn("CPU fallback", dom)
        self.assertIn("cpu_fallback", dom)


if __name__ == "__main__":
    unittest.main()
