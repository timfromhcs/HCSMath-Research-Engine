import importlib.util
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
_spec = importlib.util.spec_from_file_location(
    "benchmark_engine", ROOT / "scripts" / "benchmark_engine.py")
bench = importlib.util.module_from_spec(_spec)
sys.modules["benchmark_engine"] = bench
_spec.loader.exec_module(bench)


class BenchmarkEngine(unittest.TestCase):
    def test_measure_records_warmup_bounds_and_label(self):
        result = bench.measure(lambda: None, runs=3)
        self.assertEqual(result["runs"], 3)
        self.assertIn("warmup_ms", result)
        self.assertLessEqual(result["min_ms"], result["median_ms"])
        self.assertLessEqual(result["median_ms"], result["max_ms"])
        self.assertEqual(result["p95_label"], "max")
        self.assertEqual(bench.measure(lambda: None, runs=20)["p95_label"], "p95")

    def test_compare_guards_missing_median(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.json"
            base.write_text(json.dumps({"schema": 1, "measurements": {
                "parse_render": {"runs": 100}}}), encoding="utf-8")
            with self.assertRaises(SystemExit):
                bench.main(["--runs", "2", "--startup-runs", "1",
                            "--compare", str(base)])

    def test_compare_warns_on_python_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            base = Path(tmp) / "base.json"
            base.write_text(json.dumps({
                "schema": 1, "python": "0.0.0", "platform": "other",
                "measurements": {name: {"median_ms": 1.0} for name in
                                 ("parse_render", "tool_definitions",
                                  "counterexample_bound_20", "process_startup")}}),
                encoding="utf-8")
            import io
            from contextlib import redirect_stderr, redirect_stdout
            err = io.StringIO()
            with redirect_stdout(io.StringIO()), redirect_stderr(err):
                self.assertEqual(bench.main(
                    ["--runs", "1", "--startup-runs", "1",
                     "--compare", str(base)]), 0)
            self.assertIn("warning", err.getvalue())
