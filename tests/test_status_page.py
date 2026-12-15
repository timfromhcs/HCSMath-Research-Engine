"""Wave 5 engine slice: scripts/status_page.py (stdlib, escaped HTML)."""
import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "status_page", ROOT / "scripts" / "status_page.py")
status_page = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(status_page)


def _write_sources(root: Path) -> None:
    (root / "STATUS.md").write_text(
        "# STATUS.md\n\nCheckpoint **2026-12-15**.\n\n"
        "- Wave <script>alert(1)</script> done\n"
        "- See [roadmap](ROADMAP.md) and [evil](javascript:alert(1))\n",
        encoding="utf-8")
    (root / "VERIFIED_RESULTS.md").write_text(
        "# VERIFIED_RESULTS.md\n\n| Theorem | Proposition |\n|---|---|\n"
        "| `add_comm_nat` | `a + b = b + a` |\n", encoding="utf-8")
    (root / "PRIZE_TRACKER.md").write_text(
        "# PRIZE_TRACKER.md\n\n- Clay: claimed / unverified\n",
        encoding="utf-8")


class TestStatusPage(unittest.TestCase):
    def test_build_renders_all_sections_escaped(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_sources(root)
            out = status_page.build_status_page(root)
            self.assertEqual(out, root / "publication" / "status.html")
            page = out.read_text(encoding="utf-8")
        self.assertIn("<!DOCTYPE html>", page)
        for anchor in ('id="status"', 'id="verified"', 'id="prize"'):
            self.assertIn(anchor, page)
        self.assertIn("<strong>2026-12-15</strong>", page)
        self.assertIn("<code>add_comm_nat</code>", page)
        self.assertIn("<table>", page)
        self.assertIn("claimed / unverified", page)
        # Escaping / link safety: no raw script, no javascript: href.
        self.assertNotIn("<script>alert(1)</script>", page)
        self.assertIn("&lt;script&gt;", page)
        self.assertNotIn("javascript:", page)
        self.assertIn('href="ROADMAP.md"', page)

    def test_render_is_deterministic(self):
        sections = [("status", "Status", "# S\n\nhello **world**\n")]
        self.assertEqual(status_page.render_status_page(sections),
                         status_page.render_status_page(sections))

    def test_missing_source_raises(self):
        with tempfile.TemporaryDirectory() as tmp:
            with self.assertRaises(FileNotFoundError):
                status_page.build_status_page(Path(tmp))

    def test_main_cli_with_tmp_root(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            _write_sources(root)
            out = root / "custom.html"
            self.assertEqual(
                status_page.main(["--root", str(root), "--out", str(out)]), 0)
            self.assertTrue(out.is_file())


if __name__ == "__main__":
    unittest.main()
