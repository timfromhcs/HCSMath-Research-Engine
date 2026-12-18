import json
import re
import tempfile
import unittest
from datetime import datetime, timezone
from pathlib import Path
from hcsmath.experiments import manifest, run_experiment

class TestExperiments(unittest.TestCase):
    def test_reproducible_id_and_artifact(self):
        now = datetime(2026, 12, 15, 12, 0, tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as d:
            r = run_experiment("prime-count", {"bound": 10},
                               lambda rng: {"sample": rng.randint(0, 10**6)},
                               seed=42, artifact_dir=d, now=now)
            self.assertRegex(r.result_id, r"^HCSMATH-EXP-20261215-[0-9a-f]{8}$")
            self.assertEqual(r.timestamp_utc, "2026-12-15T12:00:00Z")
            artifact = json.loads(Path(r.artifact_path).read_text())
            self.assertEqual(artifact["result_id"], r.result_id)
            r2 = run_experiment("prime-count", {"bound": 10},
                                lambda rng: {"sample": rng.randint(0, 10**6)},
                                seed=42, now=now)
            self.assertEqual(r.result_id, r2.result_id)
            self.assertEqual(r.outputs, r2.outputs)  # same seed -> same output
            self.assertEqual(set(r.manifest), {"inputs", "outputs"})

    def test_manifest(self):
        m = manifest({"a": {"x": 1}, "b": "text"})
        self.assertTrue(all(re.fullmatch(r"[0-9a-f]{64}", v) for v in m.values()))

if __name__ == "__main__":
    unittest.main()
