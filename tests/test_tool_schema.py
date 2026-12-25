import unittest

from hcsmath.api import TOOL_REGISTRY, call_tool, handle_request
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

    def test_handler_defaults_are_advertised(self):
        # V16-A04 note 1/3: schemas carry the handler defaults (notably
        # ingest store=True) and enum fields are typed strings.
        props = {n: m["inputSchema"]["properties"] for n, m in TOOL_REGISTRY.items()}
        self.assertIs(props["ingest_conjecture"]["store"]["default"], True)
        self.assertEqual(props["ingest_conjecture"]["origin"]["default"],
                         "formal_conjectures")
        self.assertEqual(props["ingest_conjecture"]["origin"]["type"], "string")
        self.assertEqual(props["verify_statement"]["format"]["default"],
                         "natural_language")
        self.assertEqual(props["verify_statement"]["format"]["type"], "string")
        self.assertEqual(props["counterexample_search"]["bound"]["default"], 10)
        self.assertEqual(props["counterexample_search_z3"]["bound"]["default"], 50)
        self.assertEqual(props["counterexample_search_z3"]["seed"]["default"], 0)
        self.assertEqual(props["counterexample_search_z3"]["timeout_ms"]["default"],
                         10000)
        self.assertEqual(props["kernel_check"]["timeout_s"]["default"], 60)
        self.assertEqual(props["llm_propose"]["timeout_s"]["default"], 30)
        self.assertEqual(props["llm_propose"]["mode"]["default"], "tactics")
        self.assertEqual(props["repl_search"]["timeout_s"]["default"], 120)
        self.assertEqual(props["repl_search"]["max_depth"]["default"], 2)
        self.assertEqual(props["repl_search"]["budget"]["default"], 32)
        self.assertEqual(props["search_problems"]["query"]["default"], "")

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

    def test_max_length_and_max_items_bounds(self):
        # V17 Q-V17-18 (A04/A14 deferred): strings and arrays have explicit caps.
        cases = [
            ("search_problems", {"query": "q" * 513}),
            ("verify_statement", {"statement": "x" * 65537}),
            ("audit_lean", {"source": "a" * 262145}),
            ("axiom_audit", {"source": "theorem t : True := trivial", "theorem_name": "n" * 257}),
            ("repl_probe", {"commands": ["ok"] * 65}),
            ("repl_probe", {"commands": ["c" * 1025]}),
            ("repl_search", {"theorem": "t", "ladder": ["simp"] * 65}),
            ("ingest_conjecture", {"title": "t" * 257, "lean_source": "x",
                                   "source_url": "https://example.org",
                                   "date_checked": "2026-12-23"}),
            ("ingest_conjecture", {"title": "t", "lean_source": "x",
                                   "source_url": "https://example.org/" + "u" * 2049,
                                   "date_checked": "2026-12-23"}),
            ("ingest_conjecture", {"title": "t", "lean_source": "x",
                                   "source_url": "https://example.org",
                                   "date_checked": "2" * 33}),
        ]
        for name, arguments in cases:
            with self.subTest(name=name), self.assertRaises(ValueError):
                call_tool(name, arguments, self.db)

    def test_mcp_annotations_include_open_world_hint(self):
        from hcsmath.api import tool_definitions
        defs = {t["name"]: t["annotations"] for t in tool_definitions()}
        self.assertTrue(defs["llm_propose"]["openWorldHint"])
        self.assertTrue(defs["ingest_conjecture"]["openWorldHint"])
        self.assertFalse(defs["verify_statement"]["openWorldHint"])
        self.assertTrue(defs["verify_statement"]["readOnlyHint"])
        for ann in defs.values():
            self.assertFalse(ann["destructiveHint"])

    def test_tool_definitions_freeze_hash(self):
        # OQ-19 / Q-V17-16: freeze a SHA-256 of the canonical tool definitions
        # so accidental description/schema drift is caught in review.
        # Update PINNED_HASH only when definitions change intentionally.
        import hashlib
        import json

        from hcsmath.api import tool_definitions
        canonical = json.dumps(tool_definitions(), sort_keys=True)
        digest = hashlib.sha256(canonical.encode()).hexdigest()
        # Pinned at 2026-12-25 (23 tools: 6 CAS tools + matrix_ops + number_theory). Update on intentional change.
        PINNED_HASH = "061dedadd594832b93d22822e54f9bf30efc143216a49515d3bc3003a0cef691"
        self.assertEqual(digest, PINNED_HASH,
                         f"Tool definitions changed: {digest}. "
                         "Update PINNED_HASH if intentional.")

    def test_tool_descriptions_no_injection_patterns(self):
        # OQ-19: scan tool descriptions for prompt-injection / external-URL
        # patterns that could hijack host agents.
        import re

        from hcsmath.api import tool_definitions
        suspicious = re.compile(
            r"ignore\s+(all\s+)?(previous|above)\s+instructions|"
            r"system\s+prompt|jailbreak|"
            r"https?://(?!github\.com/timfromhcs)",
            re.IGNORECASE)
        for t in tool_definitions():
            desc = t.get("description", "")
            self.assertIsNone(suspicious.search(desc),
                              f"Suspicious pattern in {t['name']}: {desc}")
