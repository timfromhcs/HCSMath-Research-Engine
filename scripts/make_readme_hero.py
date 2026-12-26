#!/usr/bin/env python3
"""Render the README hero screenshots (Wave 6, Q-V20-18).

Starts the local cockpit (`hcsmath.api.make_handler` + an in-memory
TheoremDB) on an ephemeral loopback port, opens it in headless
Chromium via Playwright at a fixed viewport, and writes light + dark
JPEG screenshots to `docs/assets/cockpit-{light,dark}.jpg`.

Deterministic inputs: fixed viewport (1200x760), fixed device scale (1),
system colour scheme emulation per theme, JPEG quality 82, no clock or
network data in the image. Fonts come from the host system, so pixel
output can differ slightly between machines; the README alt text and
tests treat the images as illustrative screenshots of the offline
cockpit, not as reproducible artifacts.

Usage:
    python scripts/make_readme_hero.py [--out-dir docs/assets] [--max-kb 200]
"""
from __future__ import annotations

import argparse
import sys
import threading
from http.server import ThreadingHTTPServer
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if str(ROOT / "src") not in sys.path:
    sys.path.insert(0, str(ROOT / "src"))

VIEWPORT = {"width": 1200, "height": 760}
QUALITY = 82


def capture(out_dir: Path, max_kb: int) -> list[tuple[Path, int]]:
    from playwright.sync_api import sync_playwright

    from hcsmath.api import make_handler
    from hcsmath.db import TheoremDB

    out_dir.mkdir(parents=True, exist_ok=True)
    db = TheoremDB()
    server = ThreadingHTTPServer(("127.0.0.1", 0), make_handler(db))
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    written: list[tuple[Path, int]] = []
    try:
        with sync_playwright() as pw:
            browser = pw.chromium.launch()
            try:
                for theme in ("light", "dark"):
                    context = browser.new_context(
                        viewport=VIEWPORT, device_scale_factor=1,
                        color_scheme=theme)
                    page = context.new_page()
                    page.goto(url, wait_until="load", timeout=30_000)
                    page.wait_for_selector("#health .badge.b-ok", timeout=15_000)
                    page.wait_for_function(
                        "() => document.querySelectorAll('#tool-name option').length > 0",
                        timeout=15_000)
                    page.wait_for_timeout(250)
                    out = out_dir / f"cockpit-{theme}.jpg"
                    page.screenshot(path=str(out), type="jpeg", quality=QUALITY)
                    context.close()
                    size = out.stat().st_size
                    written.append((out, size))
                    if size > max_kb * 1024:
                        raise SystemExit(
                            f"{out} is {size} bytes (> {max_kb} KB); lower JPEG quality")
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join(timeout=5)
        db.close()
    return written


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--out-dir", type=Path, default=ROOT / "docs" / "assets")
    ap.add_argument("--max-kb", type=int, default=200)
    args = ap.parse_args(argv)
    for path, size in capture(args.out_dir.resolve(), args.max_kb):
        print(f"wrote {path} ({size} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
