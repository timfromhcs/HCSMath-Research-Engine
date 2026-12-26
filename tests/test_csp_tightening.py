"""Wave 3 CSP tightening gates (UIUX V21 plan, Q-V20-15).

The deployed static site (Vercel) enforces a CSP without
'unsafe-inline': no inline <script> bodies, no <style> blocks and no
style=/on* attributes may exist in the committed web/ pages; the
observatory generator must keep emitting external-stylesheet links.
"""
from __future__ import annotations

import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"


class TestVercelCsp(unittest.TestCase):
    def _csp(self) -> str:
        cfg = json.loads((WEB / "vercel.json").read_text(encoding="utf-8"))
        for block in cfg.get("headers", []):
            for header in block.get("headers", []):
                if header.get("key") == "Content-Security-Policy":
                    return header["value"]
        self.fail("Content-Security-Policy header missing in web/vercel.json")

    def test_no_unsafe_inline_in_script_or_style(self):
        csp = self._csp()
        self.assertNotIn("'unsafe-inline'", csp)
        self.assertIn("script-src 'self' https://cdn.jsdelivr.net 'wasm-unsafe-eval'", csp)
        self.assertIn("style-src 'self'", csp)
        self.assertIn("worker-src 'self' blob: https://cdn.jsdelivr.net", csp)
        self.assertIn("connect-src 'self' https://cdn.jsdelivr.net", csp)
        self.assertIn("img-src 'self' data:", csp)

    def test_security_headers_still_present(self):
        cfg = json.loads((WEB / "vercel.json").read_text(encoding="utf-8"))
        keys = {h["key"] for block in cfg.get("headers", [])
                for h in block.get("headers", [])}
        for expected in ("Content-Security-Policy",
                         "X-Content-Type-Options", "Referrer-Policy",
                         "Strict-Transport-Security",
                         "Cross-Origin-Opener-Policy",
                         "Cross-Origin-Resource-Policy",
                         "Permissions-Policy"):
            self.assertIn(expected, keys)


class TestNoInlineMarkup(unittest.TestCase):
    PAGES = ("index.html", "observatory.html")

    def test_no_inline_script_style_or_handlers(self):
        for name in self.PAGES:
            text = (WEB / name).read_text(encoding="utf-8")
            with self.subTest(page=name):
                self.assertNotRegex(
                    text, r"<script(?![^>]*\bsrc=)[^>]*>[\s\S]*?</script>")
                self.assertNotRegex(text, r"<style[\s>]")
                self.assertNotRegex(text, r"\sstyle=")
                self.assertNotRegex(text, r"\son[a-z]+\s*=")

    def test_pages_link_tokens_and_local_css(self):
        index = (WEB / "index.html").read_text(encoding="utf-8")
        obs = (WEB / "observatory.html").read_text(encoding="utf-8")
        self.assertIn('href="tokens.css"', index)
        self.assertIn('href="demo.css"', index)
        self.assertIn('href="tokens.css"', obs)
        self.assertIn('href="observatory.css"', obs)
        for asset in ("tokens.css", "demo.css", "observatory.css",
                      "fallback.js", "demo.js"):
            self.assertTrue((WEB / asset).is_file(), asset)

    def test_index_references_external_fallback_script(self):
        index = (WEB / "index.html").read_text(encoding="utf-8")
        self.assertRegex(index, r'<script src="fallback\.js"')
        self.assertRegex(index, r'<script src="demo\.js"')
        fallback = (WEB / "fallback.js").read_text(encoding="utf-8")
        self.assertIn("__hcsmathDemoLoaded", fallback)
        self.assertIn("demo.js could not be loaded", fallback)

    def test_observatory_generator_emits_no_inline_style(self):
        source = (ROOT / "scripts" / "observatory.py").read_text(encoding="utf-8")
        self.assertNotIn("<style>", source)
        self.assertIn('href="observatory.css"', source)


if __name__ == "__main__":
    unittest.main()
