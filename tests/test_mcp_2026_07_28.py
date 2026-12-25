"""Q-V20-5: MCP 2026-07-28 dual-era fixture suite (spec pages checked 2026-12-26).

Covers the stateless deltas against the stdio server / handle_message:
`server/discover`, per-request `_meta` protocol fields, `resultType`,
serverInfo in `_meta`, caching hints on `tools/list`, and the error codes
-32022 (UnsupportedProtocolVersion) / -32602 (missing clientCapabilities).
Legacy 2025-11-25 behavior stays byte-compatible (no resultType added).
"""

import json
import os
import subprocess
import sys
import unittest
from pathlib import Path

from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message

ROOT = Path(__file__).resolve().parent.parent
VERSION = "2026-07-28"


def _modern_meta(version=VERSION, caps=None, **extra):
    meta = {"io.modelcontextprotocol/protocolVersion": version}
    if caps is not None:
        meta["io.modelcontextprotocol/clientCapabilities"] = caps
    else:
        meta["io.modelcontextprotocol/clientCapabilities"] = {}
    meta["io.modelcontextprotocol/clientInfo"] = {"name": "fixture", "version": "1.0"}
    meta.update(extra)
    return meta


def _msg(method, params=None, rid=1):
    m = {"jsonrpc": "2.0", "method": method}
    if rid is not None:
        m["id"] = rid
    if params is not None:
        m["params"] = params
    return m


class TestDiscover(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.addCleanup(self.db.close)

    def test_discover_with_modern_meta(self):
        r = handle_message(_msg("server/discover",
                                {"_meta": _modern_meta()}), self.db)
        res = r["result"]
        self.assertEqual("complete", res["resultType"])
        self.assertEqual(["2025-11-25", "2026-07-28"], res["supportedVersions"])
        self.assertIn("tools", res["capabilities"])
        self.assertEqual("hcsmath",
                         res["_meta"]["io.modelcontextprotocol/serverInfo"]["name"])
        self.assertGreaterEqual(res["ttlMs"], 0)
        self.assertEqual("public", res["cacheScope"])
        self.assertIsInstance(res["instructions"], str)

    def test_discover_without_meta_is_answered(self):
        # stdio probe lenience: discover without per-request _meta still yields
        # the DiscoverResult (so a modern client can detect a dual-era server).
        r = handle_message(_msg("server/discover"), self.db)
        self.assertIn("result", r)
        self.assertIn(VERSION, r["result"]["supportedVersions"])

    def test_discover_unsupported_version_returns_32022(self):
        meta = _modern_meta(version="1900-01-01")
        r = handle_message(_msg("server/discover", {"_meta": meta}), self.db)
        self.assertNotIn("result", r)
        self.assertEqual(-32022, r["error"]["code"])
        self.assertEqual("1900-01-01", r["error"]["data"]["requested"])
        self.assertEqual(["2025-11-25", "2026-07-28"],
                         r["error"]["data"]["supported"])

    def test_discover_missing_client_capabilities_is_32602(self):
        meta = {"io.modelcontextprotocol/protocolVersion": VERSION}
        r = handle_message(_msg("server/discover", {"_meta": meta}), self.db)
        self.assertEqual(-32602, r["error"]["code"])


class TestModernRequests(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()
        self.addCleanup(self.db.close)

    def test_tools_list_modern_has_result_type_and_cache_hints(self):
        r = handle_message(_msg("tools/list", {"_meta": _modern_meta()}), self.db)
        res = r["result"]
        self.assertEqual("complete", res["resultType"])
        self.assertEqual("public", res["cacheScope"])
        self.assertGreaterEqual(res["ttlMs"], 0)
        self.assertEqual("hcsmath",
                         res["_meta"]["io.modelcontextprotocol/serverInfo"]["name"])
        self.assertIn("kernel_check", {t["name"] for t in res["tools"]})

    def test_tools_call_modern_has_result_type_and_server_info(self):
        r = handle_message(_msg("tools/call", {
            "name": "search_problems", "arguments": {"query": "x"},
            "_meta": _modern_meta(),
        }), self.db)
        res = r["result"]
        self.assertEqual("complete", res["resultType"])
        self.assertFalse(res["isError"])
        self.assertIn("_meta", res)
        self.assertIsInstance(res["structuredContent"], dict)

    def test_unsupported_version_on_regular_request(self):
        meta = _modern_meta(version="1999-01-01")
        r = handle_message(_msg("tools/list", {"_meta": meta}), self.db)
        self.assertEqual(-32022, r["error"]["code"])
        self.assertNotIn("result", r)

    def test_missing_client_capabilities_on_regular_request(self):
        meta = {"io.modelcontextprotocol/protocolVersion": VERSION}
        r = handle_message(_msg("tools/list", {"_meta": meta}), self.db)
        self.assertEqual(-32602, r["error"]["code"])

    def test_modern_initialize_is_unknown_method(self):
        # 2026-07-28 has no handshake: initialize is legacy-only.
        r = handle_message(_msg("initialize", {
            "protocolVersion": VERSION, "_meta": _modern_meta(),
        }), self.db)
        self.assertEqual(-32601, r["error"]["code"])

    def test_legacy_responses_stay_byte_compatible(self):
        # No resultType / serverInfo _meta injected on legacy requests.
        r = handle_message(_msg("tools/list"), self.db)
        res = r["result"]
        self.assertNotIn("resultType", res)
        self.assertNotIn("_meta", res)
        self.assertEqual({"tools"}, set(res))

    def test_legacy_initialize_unchanged(self):
        r = handle_message(_msg("initialize",
                                {"protocolVersion": "2025-11-25"}), self.db)
        self.assertEqual("2025-11-25", r["result"]["protocolVersion"])
        self.assertNotIn("resultType", r["result"])


class TestStdioFixture(unittest.TestCase):
    def test_stdio_discover_probe_then_modern_calls(self):
        env = dict(os.environ)
        env["PYTHONPATH"] = str(ROOT / "src")
        meta = _modern_meta()
        requests = [
            {"jsonrpc": "2.0", "id": "d1", "method": "server/discover",
             "params": {"_meta": meta}},
            {"jsonrpc": "2.0", "id": "d2", "method": "tools/list",
             "params": {"_meta": meta}},
            {"jsonrpc": "2.0", "id": "d3", "method": "tools/call",
             "params": {"name": "audit_lean", "arguments": {"source": "x := 1"},
                        "_meta": meta}},
        ]
        payload = "".join(json.dumps(m) + "\n" for m in requests)
        proc = subprocess.run(
            [sys.executable, "-m", "hcsmath.mcp_server"],
            input=payload, capture_output=True, text=True, timeout=30,
            cwd=str(ROOT), env=env)
        self.assertEqual(proc.returncode, 0, proc.stderr)
        replies = [json.loads(l) for l in proc.stdout.splitlines() if l.strip()]
        self.assertEqual(3, len(replies))
        self.assertEqual("complete", replies[0]["result"]["resultType"])
        self.assertIn(VERSION, replies[0]["result"]["supportedVersions"])
        self.assertEqual("complete", replies[1]["result"]["resultType"])
        self.assertEqual("complete", replies[2]["result"]["resultType"])


if __name__ == "__main__":
    unittest.main()
