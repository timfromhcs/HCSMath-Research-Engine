"""Tests for the bounded clean-room number-theory workbench."""
from __future__ import annotations

import json
import sys
import unittest
from pathlib import Path

from hcsmath.api import call_tool, handle_request
from hcsmath.db import TheoremDB
from hcsmath.mcp_server import handle_message
from hcsmath.numtheory import (
    collatz_orbit,
    extended_gcd,
    factorize,
    goldbach_pairs,
    is_powerful,
    is_prime,
    run_number_theory,
    totient,
)

_WEB_DIR = Path(__file__).resolve().parents[1] / "web"


class TestNumberTheory(unittest.TestCase):
    def test_primality_deterministic(self):
        for p in (2, 3, 5, 97, 7919, 1_000_000_007, 2_305_843_009_213_693_951):
            self.assertTrue(is_prime(p))
        for c in (0, 1, 4, 9, 561, 341550071728321):
            self.assertFalse(is_prime(c))

    def test_factorize_divisors_totient(self):
        self.assertEqual(factorize(1), [])
        self.assertEqual(factorize(360), [(2, 3), (3, 2), (5, 1)])
        divs = run_number_theory("divisors", n=12)
        self.assertEqual(divs["count_tau"], 6)
        self.assertEqual(divs["sum_sigma"], 28)
        self.assertEqual(divs["divisors"], [1, 2, 3, 4, 6, 12])
        self.assertEqual(totient(1), 1)
        self.assertEqual(totient(12), 4)
        self.assertEqual(totient(97), 96)

    def test_extended_gcd_and_mod_pow(self):
        g, x, y = extended_gcd(240, 46)
        self.assertEqual(g, 2)
        self.assertEqual(240 * x + 46 * y, g)
        gl = run_number_theory("gcd_lcm", a=12, b=18)
        self.assertEqual(gl["gcd"], 6)
        self.assertEqual(gl["lcm"], 36)
        mp = run_number_theory("mod_pow", a=3, b=100, mod=7)
        self.assertEqual(mp["result"], pow(3, 100, 7))
        inv = run_number_theory("mod_pow", a=3, b=-1, mod=11)
        self.assertEqual((inv["result"] * 3) % 11, 1)

    def test_is_powerful(self):
        self.assertTrue(is_powerful(1)["is_powerful"])
        self.assertTrue(is_powerful(72)["is_powerful"])  # 2^3 * 3^2
        self.assertFalse(is_powerful(12)["is_powerful"])  # 2^2 * 3^1

    def test_goldbach_pairs(self):
        res = goldbach_pairs(28)
        self.assertEqual(res["pair_count"], 2)
        self.assertEqual(res["pairs_preview"], [[5, 23], [11, 17]])

    def test_collatz_orbit(self):
        res = collatz_orbit(27, max_steps=200)
        self.assertTrue(res["reached_one"])
        self.assertEqual(res["steps"], 111)
        self.assertEqual(res["max_value"], 9232)

    def test_bounds_and_invalid_inputs(self):
        for fn in (
            lambda: is_prime(-1),
            lambda: is_prime(1 << 64),
            lambda: factorize(0),
            lambda: goldbach_pairs(3),
            lambda: goldbach_pairs(11),
            lambda: collatz_orbit(0),
            lambda: collatz_orbit(5, max_steps=0),
            lambda: run_number_theory("bogus"),
            lambda: run_number_theory("mod_pow", a=2, b=-1, mod=4),
        ):
            with self.assertRaises(ValueError):
                fn()


class TestNumberTheoryTransportParity(unittest.TestCase):
    def setUp(self):
        self.db = TheoremDB()

    def tearDown(self):
        self.db.close()

    def test_cli_rpc_mcp_and_web_parity(self):
        args = {"operation": "goldbach_pairs", "n": 28}
        direct = call_tool("number_theory", args, self.db)
        self.assertEqual(direct["pair_count"], 2)
        self.assertIs(direct["formally_verified"], False)
        self.assertIn("NOT a proof", direct["note"])

        rpc = handle_request(
            {"jsonrpc": "2.0", "id": 1, "method": "tools/call",
             "params": {"name": "number_theory", "arguments": args}},
            self.db,
        )
        self.assertNotIn("error", rpc)
        self.assertEqual(rpc["result"]["pair_count"], 2)

        mcp = handle_message(
            {"jsonrpc": "2.0", "id": 2, "method": "tools/call",
             "params": {"name": "number_theory", "arguments": args}},
            self.db,
        )
        self.assertFalse(mcp["result"]["isError"])
        payload = json.loads(mcp["result"]["content"][0]["text"])
        self.assertEqual(payload["pair_count"], 2)

        sys.path.insert(0, str(_WEB_DIR))
        try:
            import readonly_tools
        finally:
            sys.path.remove(str(_WEB_DIR))
        web_res = readonly_tools.run_readonly_tool("number_theory", json.dumps(args))
        self.assertEqual(web_res["tool"], "number_theory")
        self.assertEqual(web_res["pair_count"], 2)
        self.assertIs(web_res["formally_verified"], False)
