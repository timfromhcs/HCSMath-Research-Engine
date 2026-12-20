import unittest

from hcsmath.api import call_tool, handle_request
from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message


class TestToolSchema(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()

    def tearDown(self):
        self.db.close()

    def test_required_and_unknown_arguments(self):
        for arguments in ({}, {"statement": "x", "extra": 1}, [], None):
            with self.subTest(arguments=arguments), self.assertRaises(ValueError):
                call_tool("verify_statement", arguments, self.db)

    def test_types_enums_and_bounds(self):
        cases = [
            ("verify_statement", {"statement": 3}),
            ("verify_statement", {"statement": "x", "format": "unknown"}),
            ("counterexample_search", {"statement": "x", "bound": True}),
            ("counterexample_search", {"statement": "x", "bound": 201}),
            ("kernel_check", {"source": "x", "timeout_s": float("nan")}),
            ("kernel_check", {"source": "x", "timeout_s": 10 ** 400}),
            ("kernel_check", {"source": "x", "timeout_s": 601}),
            ("repl_search", {"theorem": "x", "budget": 257}),
            ("repl_search", {"theorem": "x", "max_depth": 3}),
            ("counterexample_search_z3", {"statement": "x", "seed": -1}),
            ("counterexample_search_z3", {"statement": "x", "seed": 2 ** 32}),
            ("repl_probe", {"commands": [42]}),
        ]
        for name, arguments in cases:
            with self.subTest(name=name, arguments=arguments), self.assertRaises(ValueError):
                call_tool(name, arguments, self.db)

    def test_invalid_ingest_does_not_write(self):
        with self.assertRaises(ValueError):
            call_tool("ingest_conjecture", {"title": "x", "lean_source": "x",
                      "source_url": "https://example.org", "date_checked": "2026-12-19",
                      "store": "false"}, self.db)
        self.assertEqual(self.db.list(), [])

    def test_rpc_and_mcp_report_validation_errors(self):
        params = {"name": "verify_statement", "arguments": {"unexpected": 1}}
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call", "params": params}
        self.assertEqual(handle_request(request, self.db)["error"]["code"], -32602)
        self.assertTrue(handle_message(request, self.db)["result"]["isError"])
        for invalid in ([], None, "x"):
            request["params"]["arguments"] = invalid
            self.assertEqual(handle_request(request, self.db)["error"]["code"], -32602)
        self.assertEqual(handle_request([])["error"]["code"], -32600)
