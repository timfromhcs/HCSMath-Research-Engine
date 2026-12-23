"""Q-V17-27: Offline WCAG 2.2 AA audit of the embedded cockpit (ui.py).

Uses Playwright (chromium) + axe-core to load the rendered HTML from
``hcsmath.ui.render_index_html()`` and assert zero critical/serious/
moderate WCAG 2.2 AA violations.

Run: .venv/Scripts/python.exe -m pytest tests/test_wcag_audit.py -v
Skip: set HCSMATH_SKIP_WCAG=1 to skip (e.g. in minimal CI environments).
"""
from __future__ import annotations

import os
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _axe_source() -> str:
    """Locate axe-core.min.js (npm global or local node_modules)."""
    candidates = [
        ROOT / "node_modules" / "axe-core" / "axe.min.js",
        Path(os.environ.get("APPDATA", "")) / "npm" / "node_modules" / "axe-core" / "axe.min.js",
    ]
    for c in candidates:
        if c.is_file():
            return c.read_text(encoding="utf-8")
    return ""


@unittest.skipIf(os.environ.get("HCSMATH_SKIP_WCAG") == "1",
                 "WCAG audit skipped (HCSMATH_SKIP_WCAG=1)")
class TestWCAGAudit(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        try:
            from playwright.sync_api import sync_playwright
        except ImportError:
            raise unittest.SkipTest("playwright not installed") from None
        axe = _axe_source()
        if not axe:
            raise unittest.SkipTest("axe-core not found (npm install axe-core)")
        cls.axe = axe
        cls._pw = sync_playwright().start()
        cls.browser = cls._pw.chromium.launch()

    @classmethod
    def tearDownClass(cls):
        if hasattr(cls, "browser"):
            cls.browser.close()
        if hasattr(cls, "_pw"):
            cls._pw.stop()

    def _audit_html(self, html: str) -> list[dict]:
        from hcsmath.ui import render_index_html  # noqa: F401
        page = self.browser.new_page()
        try:
            page.set_content(html)
            page.add_script_tag(content=self.axe)
            results = page.evaluate(
                """() => {
                    return axe.run(document, {
                        runOnly: {type: 'tag', values: ['wcag2a', 'wcag2aa', 'wcag21aa', 'wcag22aa']}
                    }).then(r => r.violations.map(v => ({
                        id: v.id, impact: v.impact, help: v.help,
                        nodes: v.nodes.length
                    })));
                }"""
            )
            return results
        finally:
            page.close()

    def test_cockpit_zero_critical_serious_moderate(self):
        from hcsmath.ui import render_index_html
        html = render_index_html()
        violations = self._audit_html(html)
        blocking = [v for v in violations
                    if v["impact"] in ("critical", "serious", "moderate")]
        self.assertEqual(
            [], blocking,
            f"WCAG 2.2 AA violations found: {blocking}")

    def test_cockpit_has_skip_link(self):
        from hcsmath.ui import render_index_html
        html = render_index_html()
        self.assertIn("skip-link", html)
        self.assertIn('href="#main"', html)

    def test_cockpit_has_main_landmark(self):
        from hcsmath.ui import render_index_html
        html = render_index_html()
        self.assertIn('<main id="main"', html)
        self.assertIn('tabindex="-1"', html)


if __name__ == "__main__":
    unittest.main()
