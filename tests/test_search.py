import unittest

from hcsmath.api import handle_request
from hcsmath.db import TheoremDB
from hcsmath.search import tactic_search


class FakeSession:
    """Scripted REPL: 'exact trivial' closes; 'intro x' leaves a goal
    that 'omega' then closes; 'bad*' errors; anything else leaves goals."""

    def __enter__(self):
        return self

    def __exit__(self, *exc):
        return False

    def command(self, cmd):
        return {"env": 1, "sorries": [{"proofState": 0, "goal": "⊢ True"}]}

    def tactic(self, tactic, proof_state):
        if tactic.startswith("bad"):
            return {"messages": [{"severity": "error", "data": "boom"}]}
        if tactic == "exact trivial":
            return {"proofState": 90 + proof_state, "goals": []}
        if tactic == "intro x":
            return {"proofState": 50 + proof_state, "goals": ["⊢ x = x"]}
        if tactic == "omega" and proof_state >= 50:
            return {"proofState": 99, "goals": []}
        return {"proofState": 70 + proof_state, "goals": ["⊢ goal"]}


def factory():
    return FakeSession()


class TestTacticSearch(unittest.TestCase):
    def test_depth1_finds_closing_tactic(self):
        ev = tactic_search("theorem t : True := by sorry",
                           session_factory=factory)
        self.assertEqual(ev["found"], ["exact trivial"])
        self.assertFalse(ev["formally_verified"])
        self.assertEqual(ev["attempts"][0]["outcome"], "closed")

    def test_depth2_via_intermediate_goal(self):
        ev = tactic_search("theorem t : True := by sorry",
                           ladder=("intro x", "omega"), max_depth=2,
                           budget=8, session_factory=factory)
        self.assertEqual(ev["found"], ["intro x", "omega"])

    def test_budget_exhausted_records_all_attempts(self):
        ev = tactic_search("theorem t : True := by sorry",
                           ladder=("bad1", "bad2"), max_depth=1, budget=2,
                           session_factory=factory)
        self.assertIsNone(ev["found"])
        self.assertEqual(len(ev["attempts"]), 2)
        self.assertTrue(all(a["outcome"] == "error" for a in ev["attempts"]))

    def test_via_api_fail_closed_without_repl_binary(self):
        with TheoremDB() as db:
            r = handle_request({"method": "repl_search", "params": {
                "theorem": "theorem t : True := by sorry", "budget": 4}}, db)
        if "result" in r:
            self.assertFalse(r["result"]["formally_verified"])
            self.assertEqual(r["result"]["status"], "pending_verification")
        else:
            self.assertIn("error", r)

    def test_api_rejects_bad_ladder(self):
        with TheoremDB() as db:
            r = handle_request({"method": "repl_search", "params": {
                "theorem": "theorem t : True := by sorry", "ladder": [1]}}, db)
        self.assertIn("error", r)

    def test_out_of_range_work_params_rejected(self):
        # Auditor F-H31 (hunt26): tactic_search work-parameter clamps.
        for kwargs in ({"max_depth": 10 ** 6}, {"max_depth": 0},
                       {"max_depth": True}, {"budget": 10 ** 9},
                       {"budget": 0}, {"timeout_s": 10 ** 9},
                       {"timeout_s": 0}, {"timeout_s": True},
                       {"timeout_s": "nope"},
                       {"ladder": tuple(["omega"] * 33)}):
            with self.assertRaises(ValueError, msg=str(kwargs)):
                tactic_search("theorem t : True := by sorry",
                              session_factory=factory, **kwargs)


if __name__ == "__main__":
    unittest.main()
