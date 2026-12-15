"""Windows GUI-program launcher for HCSMath (PyInstaller entry point).

Double-clicking the built EXE starts the existing stdlib API/UI server
on loopback and opens the browser at the embedded UI. No new runtime
dependencies; the same `make_handler` serves GUI, HTTP JSON-RPC and
(when run via `python -m hcsmath mcp`) MCP stdio.

Usage:
  HCSMath.exe [--port 8765] [--no-browser]
  HCSMath.exe --check     # start, GET /health, print result, exit 0/1
"""
from __future__ import annotations

import argparse
import sys
import threading
import urllib.request
import webbrowser
from http.server import ThreadingHTTPServer
from pathlib import Path

if not getattr(sys, "frozen", False):
    _src = Path(__file__).resolve().parent.parent / "src"
    if _src.is_dir():
        sys.path.insert(0, str(_src))

from hcsmath.api import make_handler  # noqa: E402


def _start(port: int) -> ThreadingHTTPServer:
    server = ThreadingHTTPServer(("127.0.0.1", port), make_handler())
    t = threading.Thread(target=server.serve_forever, daemon=True)
    t.start()
    return server


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="HCSMath local GUI server")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="start, probe /health, exit (for packaging smoke tests)")
    args = ap.parse_args(argv)
    server = _start(args.port)
    url = f"http://127.0.0.1:{args.port}/"
    if args.check:
        try:
            with urllib.request.urlopen(url + "health", timeout=5) as r:
                ok = r.status == 200
        except Exception as e:  # noqa: BLE001 - smoke test reports any failure
            print(f"health check failed: {e}")
            return 1
        print("health check OK" if ok else "health check FAILED")
        return 0 if ok else 1
    if not args.no_browser:
        webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
