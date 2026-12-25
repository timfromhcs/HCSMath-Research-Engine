"""Windows GUI-program launcher for HCSMath (PyInstaller entry point).

Double-clicking the built EXE starts the existing stdlib API/UI server
on loopback and opens the browser at the embedded UI. No new runtime
dependencies; the same `make_handler` serves GUI, HTTP JSON-RPC and
(when run via `python -m hcsmath mcp`) MCP stdio.

Usage:
  HCSMath.exe [--port 8765] [--no-browser]
  HCSMath.exe --check     # start, GET /health, print result, exit 0/1

``--port 0`` lets the OS pick a free ephemeral port. If the requested
port is already in use (Q-V17-32: double-clicking the EXE twice), the
launcher tries the next ports and says so instead of crashing; if the
whole fallback range is busy it exits 2 with a duplicate-instance hint.
"""
from __future__ import annotations

import argparse
import secrets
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

from hcsmath.api import make_server  # noqa: E402

#: Requested port plus this many successors are tried before giving up.
PORT_FALLBACK_HOPS = 10
# BSD/Linux EADDRINUSE, Windows WSAEADDRINUSE; 10013 covers Windows
# excluded ephemeral ranges that can neighbour a busy requested port.
_ADDR_IN_USE = {48, 98, 10048, 10013}


def _is_addr_in_use(exc: OSError) -> bool:
    return (exc.errno in _ADDR_IN_USE
            or getattr(exc, "winerror", None) in _ADDR_IN_USE)


def _start(port: int,
           hops: int = PORT_FALLBACK_HOPS) -> tuple[ThreadingHTTPServer, threading.Thread]:
    """Bind loopback, falling back to successor ports when busy.

    ``port == 0`` binds one OS-chosen ephemeral port (no fallback loop).
    Raises ``OSError`` with a duplicate-instance hint if every candidate
    port in the fallback range is already in use.
    """
    candidates = [0] if port == 0 else [port + i for i in range(max(1, hops))]
    last: OSError | None = None
    for candidate in candidates:
        if not 0 <= candidate <= 65535:
            break
        try:
            # Q-V17-31: ephemeral per-process GUI token; the served
            # cockpit page embeds it for same-origin POSTs, any other
            # local process without it is rejected fail-closed.
            server = make_server("127.0.0.1", candidate,
                                 gui_token=secrets.token_urlsafe(32))
        except OSError as exc:
            if not _is_addr_in_use(exc):
                raise
            last = exc
            continue
        actual = server.server_address[1]
        if candidate and actual != candidate:
            print(f"HCSMath GUI: port {candidate} busy, using {actual} instead.",
                  file=sys.stderr)
        t = threading.Thread(target=server.serve_forever, daemon=True)
        t.start()
        return server, t
    raise OSError(
        f"HCSMath GUI port(s) {candidates[0]}..{candidates[-1]} already in use "
        "— another HCSMath instance may already be running; open its GUI "
        "window or close it, then retry."
    ) from last


def _port(value: str) -> int:
    port = int(value)
    if not 0 <= port <= 65535:
        raise argparse.ArgumentTypeError(
            f"port must be between 0 and 65535, got {port}")
    return port


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="HCSMath local GUI server")
    ap.add_argument("--port", type=_port, default=8765,
                    help="loopback port (default 8765; 0 = OS-chosen free port)")
    ap.add_argument("--no-browser", action="store_true")
    ap.add_argument("--check", action="store_true",
                    help="start, probe /health, exit (for packaging smoke tests)")
    args = ap.parse_args(argv)
    try:
        server, thread = _start(args.port)
    except OSError as exc:
        print(str(exc), file=sys.stderr)
        return 2
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"HCSMath GUI: {url}")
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
