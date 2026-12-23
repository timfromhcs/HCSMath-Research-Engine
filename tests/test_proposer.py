import unittest

from hcsmath.api import handle_request
from hcsmath.db import TheoremDB
from hcsmath.proposer import check_loopback_url, parse_assignment, propose


def fake_transport_ok(url, payload, timeout):
    assert url.endswith("/v1/chat/completions")
    mode_text = payload["messages"][0]["content"]
    if "counterexample" in mode_text:
        content = '{"n": 0}'
    else:
        content = "nlinarith [sq_nonneg (a - b)]"
    return {"choices": [{"message": {"content": content}}]}


def fake_transport_down(url, payload, timeout):
    raise ConnectionError("connection refused (simulated)")


class TestProposer(unittest.TestCase):
    def test_tactics_proposal_is_unverified(self):
        ev = propose("theorem t (a b : ℝ) : (a+b)^2 ≥ 4*a*b := by",
                     transport=fake_transport_ok)
        self.assertTrue(ev["proposer_available"])
        self.assertEqual(ev["status"], "proposal_unverified")
        self.assertFalse(ev["formally_verified"])
        self.assertIn("nlinarith", ev["raw"])

    def test_counterexample_assignment_parsed(self):
        ev = propose("for all natural n, n + 1 = n", mode="counterexample",
                     transport=fake_transport_ok)
        self.assertEqual(ev["assignment"], {"n": 0})

    def test_unreachable_fails_closed(self):
        ev = propose("anything", transport=fake_transport_down)
        self.assertFalse(ev["proposer_available"])
        self.assertFalse(ev["formally_verified"])
        self.assertIn("unreachable", ev["note"])

    def test_non_loopback_rejected(self):
        for bad in ["https://api.openai.com/v1", "http://192.168.1.5:1234",
                    "http://example.com", "ftp://127.0.0.1"]:
            with self.assertRaises(ValueError, msg=bad):
                check_loopback_url(bad)
        self.assertEqual(check_loopback_url("http://127.0.0.1:11434"),
                         "http://127.0.0.1:11434")
        self.assertEqual(check_loopback_url("http://localhost:8080/"),
                         "http://localhost:8080")

    def test_unknown_mode_rejected(self):
        with self.assertRaises(ValueError):
            propose("x", mode="prove_it", transport=fake_transport_ok)

    def test_parse_assignment_edges(self):
        self.assertEqual(parse_assignment('here: {"n": 3, "m": 1} done'),
                         {"n": 3, "m": 1})
        self.assertIsNone(parse_assignment("no json here"))
        self.assertIsNone(parse_assignment('{"n": "x"}'))

    def test_via_api_tool_fail_closed_without_server(self):
        with TheoremDB() as db:
            r = handle_request({"method": "llm_propose", "params": {
                "statement": "theorem t : True := by", "timeout_s": 2}}, db)
        if "result" in r:
            self.assertFalse(r["result"]["formally_verified"])
            self.assertEqual(r["result"]["status"], "proposal_unverified")
        else:
            self.assertIn("error", r)


if __name__ == "__main__":
    unittest.main()
