"""Windows GUI-program launcher for HCSMath (PyInstaller entry point).

Double-clicking the built EXE starts the existing stdlib API/UI server
on loopback and opens the browser at the embedded UI. No new runtime
dependencies; the same `make_handler` serves GUI, HTTP JSON-RPC and
(when run via `python -m hcsmath mcp`) MCP stdio.

Usage:
  HCSMath.exe [--port 8765] [--no-browser]
  HCSMath.exe --check     # start, GET /health, print result, exit 0/1

If the requested port is already in use, the server automatically falls
back to an OS-assigned port (port 0) and reports the actual port on stderr.
Use --port 0 to always let the OS pick a free port.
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
from hcsmath.db import TheoremDB  # noqa: E402


class _OwnedTheoremServer(ThreadingHTTPServer):
    """HTTP server that owns and closes its TheoremDB on every close path."""

    def __init__(self, port: int, db: TheoremDB):
        self.theorem_db = db
        # TCPServer.__init__ calls server_close() when binding fails. Do not
        # close a DB that the fallback will reuse; construction errors are
        # handled by _start instead.
        self._close_db_on_server_close = False
        super().__init__(("127.0.0.1", port), make_handler(db))
        self._close_db_on_server_close = True

    def server_close(self) -> None:
        try:
            super().server_close()
        finally:
            if self._close_db_on_server_close:
                self.theorem_db.close()


def _start(port: int) -> tuple[ThreadingHTTPServer, threading.Thread]:
    # Q-V17-32: graceful port fallback — if the requested port is in use,
    # fall back to port 0 (OS-assigned) and report the actual port.
    # V16-A06: keep one explicitly owned DB across fallback attempts. The
    # server class closes it on server_close; construction failures close it
    # here instead of relying on garbage collection.
    db = TheoremDB()
    server: _OwnedTheoremServer | None = None
    try:
        try:
            server = _OwnedTheoremServer(port, db)
        except OSError as exc:
            if port == 0:
                raise  # port 0 should never fail; surface the real error
            import sys as _sys
            print(f"hcsmath: port {port} in use ({exc}); "
                  f"falling back to an OS-assigned port", file=_sys.stderr)
            server = _OwnedTheoremServer(0, db)
            actual_port = server.server_address[1]
            print(f"hcsmath: listening on http://127.0.0.1:{actual_port}",
                  file=_sys.stderr)
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
    except Exception:
        if server is not None:
            server.server_close()
        else:
            db.close()
        raise
    return server, t


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="HCSMath local GUI server")
    ap.add_argument("--port", type=int, default=8765)
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="start, probe /health, exit (for packaging smoke tests)")
    args = ap.parse_args(argv)
    server, thread = _start(args.port)
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    try:
        if args.check:
            with urllib.request.urlopen(url + "health", timeout=5) as r:
                ok = r.status == 200
            with urllib.request.urlopen(url + "theorems", timeout=5) as r:
                ok = ok and r.status == 200
            print("health and database check OK" if ok else "health check FAILED")
            return 0 if ok else 1
        if not args.no_browser:
            webbrowser.open(url)
        thread.join()
    except KeyboardInterrupt:
        pass
    except OSError as e:
        print(f"health check failed: {e}")
        return 1
    finally:
        server.shutdown()
        server.server_close()
        thread.join()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
