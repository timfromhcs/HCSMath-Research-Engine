import threading
import re
import unittest
import urllib.request
from http.server import ThreadingHTTPServer

from hcsmath.api import make_handler
from hcsmath.db import TheoremDB
from hcsmath.ui import render_index_html


class TestUIPage(unittest.TestCase):
    def test_element_ids_are_unique_and_audit_binds_button(self):
        html = render_index_html()
        ids = re.findall(r'\bid="([^"]+)"', html.split("<script>", 1)[0])
        self.assertEqual(len(ids), len(set(ids)))
        self.assertIn('$("audit-source").addEventListener', html)
        self.assertNotIn('$("audit").addEventListener', html)

    def test_page_is_self_contained(self):
        html = render_index_html()
        self.assertIn("HCSMath Research Engine", html)
        self.assertIn('id="theorems"', html)
        self.assertIn('id="statement"', html)
        self.assertIn('id="counter"', html)
        self.assertIn('id="campaign"', html)
        self.assertIn("closed (candidate, unverified)", html)
        self.assertIn("not formally verified until kernel check", html)
        self.assertIn("/attempts/summary", html)
        # no external assets/scripts: page must work offline
        self.assertNotIn("src=\"http", html)
        self.assertNotIn("href=\"http", html)
        self.assertNotIn("@import", html)

    def test_status_vocabulary_present(self):
        html = render_index_html()
        for word in ("formally_verified", "pending_verification",
                     "conjecture", "refuted"):
            self.assertIn(word, html)

    def test_accessibility_landmarks_and_targets(self):
        html = render_index_html()
        self.assertIn('class="skip-link"', html)
        self.assertIn('href="#main"', html)
        self.assertIn('<main id="main" tabindex="-1">', html)
        self.assertIn("min-height:28px", html)
        self.assertIn("unsigned local build", html)

    def test_served_at_root(self):
        db = TheoremDB()
        self.addCleanup(db.close)
        server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(db))
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        try:
            port = server.server_address[1]
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/", timeout=5) as r:
                body = r.read().decode("utf-8")
                self.assertEqual(r.status, 200)
                self.assertIn("text/html", r.headers["Content-Type"])
            self.assertIn("HCSMath Research Engine", body)
            self.assertIn('id="evidence"', body)
            import json
            with urllib.request.urlopen(
                    f"http://127.0.0.1:{port}/evidence", timeout=5) as r:
                self.assertEqual(r.status, 200)
                ev = json.loads(r.read().decode("utf-8"))
            self.assertIn("available", ev)
            self.assertIn("modules", ev)
            self.assertIn("theorems_total", ev)
        finally:
            server.shutdown()
            server.server_close()


if __name__ == "__main__":
    unittest.main()
