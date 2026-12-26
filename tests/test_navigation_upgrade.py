"""Wave 5 navigation upgrade gates (Q-V20-17): collapsible sidebar,
Cmd/Ctrl+K command palette with ARIA combobox/listbox pattern, and a
domain-grouped tool explorer in the cockpit and the web demo."""
from __future__ import annotations

import unittest
from pathlib import Path

from hcsmath.registry import TOOL_REGISTRY
from hcsmath.ui import render_index_html

ROOT = Path(__file__).resolve().parent.parent
WEB = ROOT / "web"


class TestCockpitNavigation(unittest.TestCase):
    def setUp(self) -> None:
        self.html = render_index_html()

    def test_nav_toggle_and_sidebar_markup(self) -> None:
        html = self.html
        self.assertIn('id="nav-toggle"', html)
        self.assertIn('aria-controls="sections-nav"', html)
        self.assertIn('aria-expanded="true"', html)
        self.assertIn('<nav id="sections-nav" class="sidebar"', html)
        self.assertIn('class="nav-icon"', html)
        self.assertIn('class="nav-label"', html)

    def test_command_palette_aria_pattern(self) -> None:
        html = self.html
        self.assertIn('<dialog id="cmdk"', html)
        self.assertIn('role="combobox"', html)
        self.assertIn('aria-controls="cmdk-list"', html)
        self.assertIn('aria-autocomplete="list"', html)
        self.assertIn('aria-activedescendant=""', html)
        self.assertIn('id="cmdk-list" role="listbox"', html)
        self.assertIn('id="cmdk-open"', html)  # visible mirror button
        self.assertIn('id="cmdk-close"', html)

    def test_palette_and_nav_behaviour_present(self) -> None:
        html = self.html
        self.assertIn("function initNavCollapse()", html)
        self.assertIn("function initCommandPalette()", html)
        self.assertIn("function fuzzyMatch(", html)
        self.assertIn('ev.key === "["', html)
        self.assertIn('ev.key === "k" || ev.key === "K"', html)
        self.assertIn("showModal", html)
        self.assertIn('dlg.addEventListener("cancel"', html)
        self.assertIn("localStorage.getItem(\"hcs-cmdk-frecency\")", html)
        self.assertIn("sessionStorage", html)

    def test_tool_explorer_is_grouped_by_domain(self) -> None:
        html = self.html
        self.assertIn("TOOL_DOMAINS", html)
        self.assertIn('document.createElement("optgroup")', html)
        read_only = [n for n, t in TOOL_REGISTRY.items() if t.get("read_only")]
        for name in read_only:
            self.assertIn(f'"{name}"', html, name)

    def test_page_remains_self_contained(self) -> None:
        self.assertNotIn('src="http', self.html)
        self.assertNotIn('href="http', self.html)
        self.assertNotIn("@import", self.html)


class TestWebDemoNavigation(unittest.TestCase):
    def test_index_has_palette_and_nav_toggle(self) -> None:
        index = (WEB / "index.html").read_text(encoding="utf-8")
        for needle in ('id="nav-toggle"', 'aria-controls="page-nav"',
                       '<nav id="page-nav" class="sidebar"', 'id="cmdk-open"',
                       '<dialog id="cmdk"', 'role="combobox"',
                       'aria-controls="cmdk-list"', 'role="listbox"',
                       'aria-activedescendant=""'):
            self.assertIn(needle, index)
        # CSP: no inline scripts/styles/handlers
        self.assertNotRegex(index, r"<script(?![^>]*\bsrc=)[^>]*>[\s\S]*?</script>")
        self.assertNotRegex(index, r"<style[\s>]")
        self.assertNotRegex(index, r"\sstyle=")

    def test_demo_js_palette_and_nav_behaviour(self) -> None:
        js = (WEB / "demo.js").read_text(encoding="utf-8")
        for needle in ("initNavCollapse", "initCommandPalette", "fuzzyMatch",
                       "hcs-cmdk-frecency", "aria-activedescendant",
                       'ev.key === "["', 'ev.key === "k" || ev.key === "K"'):
            self.assertIn(needle, js)

    def test_css_uses_tokens_and_check_dom_covers_palette(self) -> None:
        css = (WEB / "demo.css").read_text(encoding="utf-8")
        self.assertIn("dialog#cmdk", css)
        self.assertIn("nav.sidebar.collapsed .nav-label", css)
        self.assertIn("var(--ring)", css)
        dom = (WEB / "check_dom.mjs").read_text(encoding="utf-8")
        self.assertIn("command palette opens via the visible Commands button", dom)
        self.assertIn("command palette closes on Escape", dom)
        self.assertIn("nav toggle collapses the section sidebar", dom)
        # aria-activedescendant is set to a real option id in demo.js
        js = (WEB / "demo.js").read_text(encoding="utf-8")
        self.assertRegex(js, r'"cmdk-opt-" \+ ')


if __name__ == "__main__":
    unittest.main()
