"""GUI launcher port handling (Q-V17-32): --port 0 and busy-port fallback."""
import argparse
import importlib.util
import socket
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "hcsmath_app", ROOT / "packaging" / "hcsmath_app.py")
app = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(app)


def _occupy(port: int = 0) -> socket.socket:
    sock = socket.socket()
    sock.bind(("127.0.0.1", port))
    sock.listen(1)
    return sock


class TestHcsmathAppPorts(unittest.TestCase):
    def test_port_zero_binds_ephemeral_port(self):
        server, thread = app._start(0)
        try:
            self.assertNotEqual(server.server_address[1], 0)
        finally:
            server.shutdown(); server.server_close(); thread.join(timeout=5)

    def test_occupied_port_falls_back_to_successor(self):
        blocker = _occupy()
        busy = blocker.getsockname()[1]
        server = thread = None
        try:
            server, thread = app._start(busy)
            self.assertGreater(server.server_address[1], busy)
        finally:
            blocker.close()
            if server is not None:
                server.shutdown(); server.server_close(); thread.join(timeout=5)

    def test_exhausted_fallback_range_gives_duplicate_hint(self):
        first = _occupy()
        start = first.getsockname()[1]
        second = None
        try:
            try:
                second = _occupy(start + 1)
            except OSError:
                self.skipTest("successor port unavailable on this host")
            with self.assertRaisesRegex(OSError, "another HCSMath instance"):
                app._start(start, hops=2)
        finally:
            first.close()
            if second is not None:
                second.close()

    def test_port_argument_range(self):
        self.assertEqual(app._port("0"), 0)
        self.assertEqual(app._port("65535"), 65535)
        with self.assertRaises(argparse.ArgumentTypeError):
            app._port("65536")
        with self.assertRaises(argparse.ArgumentTypeError):
            app._port("-1")

    def test_main_check_with_port_zero(self):
        # End-to-end smoke: --port 0 --check starts, probes /health, exits 0.
        self.assertEqual(app.main(["--port", "0", "--check"]), 0)


if __name__ == "__main__":
    unittest.main()
