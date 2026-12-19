import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))
from replay_evaluation import replay  # noqa: E402


def packet():
    return {"source": "fixture", "prompt": "prove identity", "config": {"seed": 2},
            "raw_response": "saved proposal", "original_lean": "∀ n : Nat, n + 0 = n",
            "candidate_lean": "∀ n : Nat, n + 0 = n"}


class ReplayEvaluation(unittest.TestCase):
    def test_calibration_fixtures(self):
        for name, expected in (("identity.json", True), ("changed_operator.json", False)):
            data = json.loads((ROOT / "research/calibration" / name).read_text(encoding="utf-8"))
            self.assertEqual(replay(data)["fidelity"]["ok"], expected)

    def test_replay_is_deterministic_and_never_a_proof(self):
        report = replay(packet())
        self.assertEqual(report, replay(packet()))
        self.assertTrue(report["fidelity"]["ok"])
        self.assertFalse(report["formally_verified"])

    def test_changed_input_changes_identity_and_fails_fidelity(self):
        changed = packet()
        changed["candidate_lean"] = "∀ n : Nat, n * 0 = n"
        report = replay(changed)
        self.assertFalse(report["fidelity"]["ok"])
        self.assertNotEqual(report["packet_sha256"], replay(packet())["packet_sha256"])

    def test_invalid_packet_rejected(self):
        for changed in ({}, {**packet(), "config": []}, {**packet(), "source": ""},
                        {**packet(), "raw_response": "x" * 1_000_001}):
            with self.assertRaises(ValueError):
                replay(changed)

    def test_cli_exit_codes(self):
        with tempfile.TemporaryDirectory() as td:
            path = Path(td) / "packet.json"
            cmd = [sys.executable, str(ROOT / "scripts/replay_evaluation.py"), str(path)]
            path.write_text(json.dumps(packet()), encoding="utf-8")
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 0)
            changed = {**packet(), "candidate_lean": "∃ n : Nat, n + 0 = n"}
            path.write_text(json.dumps(changed), encoding="utf-8")
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 1)
            path.write_text("{", encoding="utf-8")
            self.assertEqual(subprocess.run(cmd, capture_output=True).returncode, 2)
