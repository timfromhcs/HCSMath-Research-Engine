import unittest

from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message
from hcsmath.registry import call_tool, handle_request, tool_definitions


class TestCasTools(unittest.TestCase):
    def setUp(self) -> None:
        self.db = TheoremDB()

    def tearDown(self) -> None:
        self.db.close()

    def test_symbolic_diff_tool(self) -> None:
        result = call_tool("symbolic_diff",
                           {"expression": "x^3 + 2*x", "variable": "x"}, self.db)
        self.assertEqual(result["derivative"], "3 * x ^ 2 + 2")
        self.assertFalse(result["formally_verified"])
        self.assertIn("NOT a proof", result["note"])

    def test_numeric_eval_tool(self) -> None:
        result = call_tool("numeric_eval",
                           {"expression": "x^2 + 1", "assignments": ["x=2"]},
                           self.db)
        self.assertEqual(result["result"], "5")
        self.assertEqual(result["precision"], 28)
        self.assertFalse(result["formally_verified"])

    def test_plot_samples_tool(self) -> None:
        result = call_tool("plot_samples",
                           {"expression": "x^2", "variable": "x",
                            "start": 0, "stop": 1, "samples": 3}, self.db)
        self.assertEqual(result["points"], [
            {"x": "0", "y": "0"},
            {"x": "0.5", "y": "0.25"},
            {"x": "1", "y": "1"},
        ])

    def test_tool_validation(self) -> None:
        cases = [
            ("symbolic_diff", {"expression": "x^x", "variable": "x"}),
            ("numeric_eval", {"expression": "x", "precision": 0}),
            ("numeric_eval", {"expression": "x", "assignments": ["x"]}),
            ("plot_samples", {"expression": "x", "variable": "x",
                              "start": 0, "stop": 1, "samples": 1}),
            ("plot_samples", {"expression": "x", "variable": "x",
                              "start": 0, "stop": 1, "precision": 101}),
        ]
        for name, arguments in cases:
            with self.subTest(name=name), self.assertRaises(ValueError):
                call_tool(name, arguments, self.db)

    def test_rpc_and_mcp_parity(self) -> None:
        request = {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
                   "params": {"name": "symbolic_diff",
                              "arguments": {"expression": "x^2", "variable": "x"}}}
        rpc = handle_request(request, self.db)
        self.assertEqual(rpc["result"]["derivative"], "2 * x")
        mcp = handle_message(request, self.db)
        self.assertFalse(mcp["result"]["isError"])
        self.assertEqual(mcp["result"]["structuredContent"]["derivative"], "2 * x")

    def test_tool_definitions_include_read_only_cas_tools(self) -> None:
        definitions = {tool["name"]: tool for tool in tool_definitions()}
        self.assertEqual(len(definitions), 24)
        for name in ("symbolic_diff", "numeric_eval", "plot_samples",
                     "symbolic_simplify", "symbolic_integrate", "taylor_series",
                     "polynomial_info", "numeric_solve", "expression_equiv",
                     "matrix_ops", "number_theory"):
            self.assertTrue(definitions[name]["annotations"]["readOnlyHint"])
            self.assertFalse(definitions[name]["annotations"]["openWorldHint"])


if __name__ == "__main__":
    unittest.main()
