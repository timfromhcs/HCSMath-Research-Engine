"""Tests for the deterministic offline observatory (plan V12 Q-V12-11)."""

from __future__ import annotations

import json
import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import observatory  # noqa: E402


def make_tree(tmp: Path, data: dict, freeze_lines: int = 2,
              ledger_rows: list[str] | None = None) -> Path:
    web = tmp / "web"
    web.mkdir(parents=True)
    (web / "data.json").write_text(json.dumps(data, sort_keys=True), encoding="utf-8")
    res = tmp / "research"
    res.mkdir()
    lines = ["# header"] + [f"A.lean:HCSMath.t{i}:{'0' * 64}" for i in range(freeze_lines)]
    (res / "CORPUS_FREEZE_v7_2026-12-18.txt").write_text(
        "\n".join(lines) + "\n", encoding="utf-8")
    if ledger_rows is not None:
        d = res / "ledger"
        d.mkdir()
        (d / "x.jsonl").write_text("\n".join(ledger_rows) + "\n", encoding="utf-8")
    return tmp


DATA = {"theorems_by_file": {"B.lean": 3, "A.lean": 5}, "test_methods": 7}


class Determinism(unittest.TestCase):
    def test_two_builds_are_byte_identical(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            self.assertEqual(observatory.build(root), observatory.build(root))

    def test_output_has_no_wall_clock(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            text = observatory.build(root)
            self.assertIsNone(re.search(r"20\d\d-\d\d-\d\dT\d\d:", text))


class Content(unittest.TestCase):
    def test_counts_and_sorted_modules(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            text = observatory.build(root)
            self.assertIn("A.lean", text)
            self.assertLess(text.index("A.lean"), text.index("B.lean"))
            self.assertIn("<td>5</td>", text)
            self.assertIn("<strong>7</strong>", text)  # test count
            self.assertIn(">8</strong>", text)  # 5 + 3 declarations

    def test_freeze_hash_and_count(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA, freeze_lines=4)
            text = observatory.build(root)
            self.assertIn("Pinned declarations: <strong>4</strong>", text)
            self.assertRegex(text, r"Inventory sha256: <span class=\"hash\">[0-9a-f]{64}")

    def test_ledger_analytics(self) -> None:
        rows = [
            json.dumps({"outcome": "closed"}),
            json.dumps({"outcome": "goals"}),
            "not json",
        ]
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA, ledger_rows=rows)
            text = observatory.build(root)
            self.assertIn("rows: 2", text)
            self.assertIn("closed outcomes: 1", text)
            self.assertIn("corrupt lines skipped: 1", text)

    def test_large_ledger_streams_to_aggregates_only(self) -> None:
        # Q-V17-33: >10k synthetic records aggregate without per-row output.
        rows = ([json.dumps({"outcome": "closed"})] * 4000
                + [json.dumps({"outcome": "goals"})] * 8000
                + ["not json"] * 25)
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA, ledger_rows=rows)
            text = observatory.build(root)
            self.assertIn("rows: 12000", text)
            self.assertIn("closed outcomes: 4000", text)
            self.assertIn("corrupt lines skipped: 25", text)
            self.assertLess(len(text), 30000)  # aggregates only, no row dump

    def test_module_table_is_capped(self) -> None:
        big = {"theorems_by_file": {f"M{i:04d}.lean": 1 for i in range(600)},
               "test_methods": 1}
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), big)
            text = observatory.build(root)
            self.assertIn("100 more modules", text)
            self.assertNotIn("M0599.lean", text)

    def test_missing_ledger_is_zero(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            text = observatory.build(root)
            self.assertIn("Ledger files: 0", text)

    def test_self_contained(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            text = observatory.build(root)
            self.assertNotRegex(text, r"<script[^>]+src=")
            self.assertNotRegex(text, r"<link[^>]+href=[\"']https?://")
            self.assertNotRegex(text, r"@import")

    def test_accessibility_basics(self) -> None:
        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            text = observatory.build(root)
            self.assertIn('<html lang="en">', text)
            self.assertIn("<caption>", text)
            self.assertIn('scope="col"', text)
            self.assertIn('scope="row"', text)


class OfflineHttp(unittest.TestCase):
    """The page must be servable and readable with no network dependency."""

    def test_http_200_from_local_server(self) -> None:
        import http.server
        import socketserver
        import threading
        import urllib.request

        with tempfile.TemporaryDirectory() as d:
            root = make_tree(Path(d), DATA)
            out = root / "web" / "observatory.html"
            out.write_text(observatory.build(root), encoding="utf-8")

            handler = lambda *a, **k: http.server.SimpleHTTPRequestHandler(  # noqa: E731
                *a, directory=str(root / "web"), **k)
            with socketserver.TCPServer(("127.0.0.1", 0), handler) as httpd:
                port = httpd.server_address[1]
                thread = threading.Thread(target=httpd.serve_forever, daemon=True)
                thread.start()
                try:
                    with urllib.request.urlopen(
                            f"http://127.0.0.1:{port}/observatory.html",
                            timeout=10) as resp:
                        body = resp.read().decode("utf-8")
                        self.assertEqual(200, resp.status)
                        self.assertIn("HCSMath Research Engine", body)
                finally:
                    httpd.shutdown()


if __name__ == "__main__":
    unittest.main()
