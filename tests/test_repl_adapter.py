import sys
import tempfile
import textwrap
import unittest
from pathlib import Path

from hcsmath.api import handle_request
from hcsmath.db import TheoremDB
from hcsmath.repl_adapter import (LeanReplSession, encode_command,
                                  parse_responses, repl_probe, repl_probe_file)

# Fake REPL: blank-line separated JSON in, one JSON line per command out.
FAKE_REPL = textwrap.dedent("""
    import json, sys
    env = 0
    buf = ""
    for line in sys.stdin:
        if line.strip() == "":
            if not buf.strip():
                continue
            req = json.loads(buf); buf = ""
            if "tactic" in req:
                sys.stdout.write(json.dumps({"proofState": 99, "goals": []}) + "\\n")
                sys.stdout.flush()
                continue
            if "path" in req:
                sys.stdout.write(json.dumps(
                    {"tactics": [{"tactic": "nlinarith", "proofState": 0},
                                 {"tactic": "field_simp", "proofState": 1}],
                     "env": 0}) + "\\n")
                sys.stdout.flush()
                continue
            env += 1
            cmd = req.get("cmd", "")
            resp = {"env": env, "messages": []}
            if "sorry" in cmd:
                resp["sorries"] = [{"pos": {"line": 1, "column": 1},
                                    "goal": "True", "proofState": 0}]
            if "badcmd" in cmd:
                resp["messages"] = [{"severity": "error", "data": "boom"}]
            sys.stdout.write(json.dumps(resp) + "\\n"); sys.stdout.flush()
        else:
            buf += line
""")


def _fake_cmd():
    td = tempfile.TemporaryDirectory()
    p = Path(td.name) / "fake_repl.py"
    p.write_text(FAKE_REPL, encoding="utf-8")
    return td, [sys.executable, str(p)]


class TestReplAdapter(unittest.TestCase):
    def test_encode_and_parse(self):
        wire = encode_command({"cmd": "def f := 2"})
        self.assertTrue(wire.endswith("\n\n"))
        parsed = parse_responses(['{"env": 1,\n', ' "sorries": []}\n', "\n"])
        self.assertEqual(parsed, [{"env": 1, "sorries": []}])

    def test_parse_responses_rejects_non_objects(self):
        # Auditor R-R3: a bare JSON number is not a REPL response.
        from hcsmath.repl_adapter import ReplError
        with self.assertRaises(ReplError):
            parse_responses(["123\n"])

    def test_session_command_mode_env_chaining(self):
        td, cmd = _fake_cmd()
        self.addCleanup(td.cleanup)
        with LeanReplSession(cmd, timeout_s=10) as s:
            r1 = s.command("def f := 2")
            self.assertEqual(r1["env"], 1)
            r2 = s.command("theorem t : True := by sorry")
            self.assertEqual(r2["env"], 2)
            self.assertEqual(len(r2["sorries"]), 1)

    def test_tactic_mode_roundtrip(self):
        td, cmd = _fake_cmd()
        self.addCleanup(td.cleanup)
        with LeanReplSession(cmd, timeout_s=10) as s:
            opened = s.command("theorem t : True := by sorry")
            ps = opened["sorries"][0]["proofState"]
            after = s.tactic("exact trivial", ps)
            self.assertEqual(after["goals"], [])

    def test_probe_file_counts_tactics(self):
        td, cmd = _fake_cmd()
        self.addCleanup(td.cleanup)
        ev = repl_probe_file("HCSMath/AmGm.lean", repl_cmd=cmd)
        self.assertTrue(ev["repl_available"])
        self.assertEqual(ev["tactics"], 2)
        self.assertEqual(ev["sorries"], 0)
        self.assertFalse(ev["formally_verified"])

    def test_timeout_desyncs_session(self):
        # Stub that answers slowly: first send times out, session must
        # refuse reuse instead of misreading the late reply as the
        # answer to the next command (helper auditor finding).
        slow = textwrap.dedent("""
            import json, sys, time
            buf = ""
            for line in sys.stdin:
                if line.strip() == "":
                    if not buf.strip():
                        continue
                    buf = ""
                    time.sleep(2)
                    sys.stdout.write(json.dumps({"env": 1}) + "\\n")
                    sys.stdout.flush()
                else:
                    buf += line
        """)
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        p = Path(td.name) / "slow_repl.py"
        p.write_text(slow, encoding="utf-8")
        from hcsmath.repl_adapter import LeanReplSession, ReplError
        with LeanReplSession([sys.executable, str(p)], timeout_s=0.3) as s:
            with self.assertRaises(ReplError):
                s.command("def slow := 1")
            with self.assertRaisesRegex(ReplError, "desynced"):
                s.command("def other := 2")

    def test_slow_drip_hits_total_deadline(self):
        # Auditor R1: lines arriving drip-by-drip must not reset timeout.
        import time as _time
        drip = textwrap.dedent("""
            import json, sys, time
            buf = ""
            for line in sys.stdin:
                if line.strip() == "":
                    if not buf.strip():
                        continue
                    buf = ""
                    for frag in ['{"env":', ' 1', ', "messages": []}\\n']:
                        sys.stdout.write(frag); sys.stdout.flush()
                        time.sleep(0.3)
                else:
                    buf += line
        """)
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        p = Path(td.name) / "drip_repl.py"
        p.write_text(drip, encoding="utf-8")
        from hcsmath.repl_adapter import LeanReplSession, ReplError
        with LeanReplSession([sys.executable, str(p)], timeout_s=0.5) as s:
            t0 = _time.monotonic()
            with self.assertRaises(ReplError):
                s.command("def drip := 1")
            self.assertLess(_time.monotonic() - t0, 1.2)

    def test_non_object_response_breaks_session(self):
        # Auditor R2: a bare JSON number reply must fail closed + break.
        weird = textwrap.dedent("""
            import json, sys
            buf = ""
            for line in sys.stdin:
                if line.strip() == "":
                    if not buf.strip():
                        continue
                    buf = ""
                    sys.stdout.write("123\\n"); sys.stdout.flush()
                else:
                    buf += line
        """)
        td = tempfile.TemporaryDirectory()
        self.addCleanup(td.cleanup)
        p = Path(td.name) / "weird_repl.py"
        p.write_text(weird, encoding="utf-8")
        from hcsmath.repl_adapter import LeanReplSession, ReplError
        with LeanReplSession([sys.executable, str(p)], timeout_s=5) as s:
            with self.assertRaises(ReplError):
                s.command("def w := 1")
            with self.assertRaisesRegex(ReplError, "desynced"):
                s.command("def w2 := 2")

    def test_nan_timeout_rejected(self):
        # Auditor A5-4: NaN timeout must not silently disable deadlines.
        td, cmd = _fake_cmd()
        self.addCleanup(td.cleanup)
        from hcsmath.repl_adapter import ReplError
        with LeanReplSession(cmd, timeout_s=10) as s:
            with self.assertRaisesRegex(ReplError, "invalid REPL timeout"):
                s.send({"cmd": "def f := 2"}, timeout_s=float("nan"))

    def test_probe_evidence_never_verified(self):
        td, cmd = _fake_cmd()
        self.addCleanup(td.cleanup)
        ev = repl_probe(["def f := 2", "badcmd here"], repl_cmd=cmd)
        self.assertTrue(ev["repl_available"])
        self.assertEqual(ev["responses"], 2)
        self.assertEqual(ev["errors"], 1)
        self.assertFalse(ev["formally_verified"])

    def test_probe_via_api_fails_closed_without_repl(self):
        with TheoremDB() as db:
            r = handle_request({"method": "repl_probe", "params": {
                "commands": ["def f := 2"]}}, db)
        # Either a real REPL is found (CI may build one later) or the
        # adapter fails closed; both must keep formally_verified False.
        if "result" in r:
            self.assertFalse(r["result"]["formally_verified"])
        else:
            self.assertIn("error", r)

    def test_probe_rejects_non_string_commands(self):
        with TheoremDB() as db:
            r = handle_request({"method": "repl_probe", "params": {
                "commands": [1, 2]}}, db)
        self.assertIn("error", r)


if __name__ == "__main__":
    unittest.main()
