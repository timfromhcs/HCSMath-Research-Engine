"""Deterministic builds (Q-V17-28): with SOURCE_DATE_EPOCH fixed, two
clean builds of wheel+sdist must be byte-identical."""
from __future__ import annotations

import hashlib
import importlib.util
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EPOCH = "1700000000"  # fixed PNG-free arbitrary instant; only equality matters


def _build_once(outdir: Path) -> dict[str, str]:
    env = {**os.environ, "SOURCE_DATE_EPOCH": EPOCH, "PYTHONHASHSEED": "0"}
    proc = subprocess.run(
        [sys.executable, "-m", "build", "--no-isolation", "--outdir", str(outdir), "."],
        cwd=ROOT, env=env, capture_output=True, text=True, timeout=600)
    if proc.returncode != 0:
        raise AssertionError(
            f"build failed:\n{proc.stdout[-3000:]}\n{proc.stderr[-3000:]}")
    hashes = {}
    for path in sorted(outdir.iterdir()):
        hashes[path.name] = hashlib.sha256(path.read_bytes()).hexdigest()
    return hashes


@unittest.skipUnless(importlib.util.find_spec("build"),
                     "optional dev dep 'build' not installed")
@unittest.skipUnless(importlib.util.find_spec("setuptools"),
                     "setuptools not installed (needed for --no-isolation)")
class TestDeterministicBuild(unittest.TestCase):
    def test_two_builds_byte_identical_with_source_date_epoch(self):
        with tempfile.TemporaryDirectory() as d:
            base = Path(d)
            first = _build_once(base / "one")
            second = _build_once(base / "two")
        self.assertEqual(set(first), set(second))
        self.assertTrue(any(n.endswith(".whl") for n in first), first)
        self.assertTrue(any(n.endswith(".tar.gz") for n in first), first)
        self.assertEqual(first, second)


if __name__ == "__main__":
    unittest.main()
