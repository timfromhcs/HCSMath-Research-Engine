# Manual mutation probe — translator and counterexample (2026-12-25)

- Version: `3.0.1`
- Commit: `6d4764e816aa7c509a14cf8cb5c9c849dff4a2d0`

OQ-11 bounded research probe; **not a mutation-score gate**.

## Method

- Exported `HEAD` with `git archive` into a temporary directory.
- Applied four single-point source mutations one at a time.
- Ran `.venv/Scripts/python.exe -m pytest -q tests/test_translator.py tests/test_counterexample.py`
  with `PYTHONPATH` pointing to the mutated export's `src`.
- A zero pytest exit code is recorded as `survived`; nonzero as `caught`.
  Output tails are retained in the raw JSON below for diagnosis.

## Results

| Mutation | File | pytest exit | Result |
|---|---|---:|---|
| translator-eq-becomes-le | `src/hcsmath/translator.py` | 1 | caught |
| translator-neq-guard-changed | `src/hcsmath/translator.py` | 1 | caught |
| counterexample-le-strict | `src/hcsmath/counterexample.py` | 1 | caught |
| counterexample-eq-inverted | `src/hcsmath/counterexample.py` | 1 | caught |

**Survival rate in this probe:** 0/4 = 0.0%

Raw metrics: `[{"file": "src/hcsmath/translator.py", "label": "translator-eq-becomes-le", "output_tail": "n \\u2264 m + 50)\")\n        resf = search_counterexample(inner_fa, bound=10)\n        self.assertIn(\"F-H9/F-H10\", resf.bound_coupling_warning)\n        self.assertEqual(resf.status, \"counterexample_found\")\n        self.assertEqual(resf.counterexample, {\"m\": 0})\n        # F-H12 (hunt17 t1/t1b): negated exists under forall named;\n        # positive exists under forall (t2) stays F-H7 only.\n        fh12 = parse_lean(\"\\u2200 n : Nat, \\xac (\\u2203 m : Nat, m = n + 11)\")\n        resh = search_counterexample(fh12, bound=10)\n        self.assertIn(\"F-H12\", resh.bound_coupling_warning)\n>       self.assertEqual(resh.status, \"none_within_bound\")\nE       AssertionError: 'counterexample_found' != 'none_within_bound'\nE       - counterexample_found\nE       + none_within_bound\n\ntests\\test_counterexample.py:82: AssertionError\n=========================== short test summary info ===========================\nFAILED tests/test_translator.py::TestTranslator::test_multibinder_and_not_equal_roundtrip\nFAILED tests/test_translator.py::TestTranslator::test_nl_forall - AssertionEr...\nFAILED tests/test_counterexample.py::TestCounterexample::test_nested_quantifier_bound_coupling_warning\n3 failed, 22 passed in 1.25s\n", "pytest_exit": 1, "survived": false}, {"file": "src/hcsmath/translator.py", "label": "translator-neq-guard-changed", "output_tail": "rom hcsmath.translator import parse_lean as _pl\n        self.assertTrue(evaluate(_pl(\"0 \\u2223 0\"), {}))\n        self.assertFalse(evaluate(_pl(\"0 \\u2223 5\"), {}))\n        self.assertTrue(evaluate(_pl(\"3 \\u2223 0\"), {}))\n>       self.assertTrue(evaluate(_pl(\"2 - 5 = 0\"), {}))\nE       AssertionError: False is not true\n\ntests\\test_counterexample.py:140: AssertionError\n=========================== short test summary info ===========================\nFAILED tests/test_translator.py::TestTranslator::test_multibinder_and_not_equal_roundtrip\nFAILED tests/test_translator.py::TestTranslator::test_nl_forall - AssertionEr...\nFAILED tests/test_translator.py::TestTranslator::test_nl_generation - Asserti...\nFAILED tests/test_translator.py::TestTranslator::test_roundtrips - AssertionE...\nFAILED tests/test_counterexample.py::TestCounterexample::test_counterexample_found\nFAILED tests/test_counterexample.py::TestCounterexample::test_nested_quantifier_bound_coupling_warning\nFAILED tests/test_counterexample.py::TestCounterexample::test_none_within_bound_is_not_proof\nFAILED tests/test_counterexample.py::TestCounterexample::test_semantics_divides_zero_and_truncated_subtraction\n8 failed, 17 passed in 1.24s\n", "pytest_exit": 1, "survived": false}, {"file": "src/hcsmath/counterexample.py", "label": "counterexample-le-strict", "output_tail": "2200 e : Nat, \\u2200 f : Nat, 0 \\u2264 a + b + c + d + e + f\")\n        res = search_counterexample(nested, bound=20)\n>       self.assertEqual(res.status, \"evaluation_limit\")\nE       AssertionError: 'counterexample_found' != 'evaluation_limit'\nE       - counterexample_found\nE       + evaluation_limit\n\ntests\\test_counterexample.py:150: AssertionError\n______________ TestCounterexample.test_nat_truncated_subtraction ______________\n\nself = <test_counterexample.TestCounterexample testMethod=test_nat_truncated_subtraction>\n\n    def test_nat_truncated_subtraction(self):\n        ast = parse_natural_language(\"for all natural n, n - 1 <= n\")\n>       self.assertEqual(search_counterexample(ast, 10).status, \"none_within_bound\")\nE       AssertionError: 'counterexample_found' != 'none_within_bound'\nE       - counterexample_found\nE       + none_within_bound\n\ntests\\test_counterexample.py:132: AssertionError\n=========================== short test summary info ===========================\nFAILED tests/test_counterexample.py::TestCounterexample::test_global_work_budget_caps_repeated_work\nFAILED tests/test_counterexample.py::TestCounterexample::test_nat_truncated_subtraction\n2 failed, 23 passed in 0.90s\n", "pytest_exit": 1, "survived": false}, {"file": "src/hcsmath/counterexample.py", "label": "counterexample-eq-inverted", "output_tail": "rexample.test_semantics_divides_zero_and_truncated_subtraction ___\n\nself = <test_counterexample.TestCounterexample testMethod=test_semantics_divides_zero_and_truncated_subtraction>\n\n    def test_semantics_divides_zero_and_truncated_subtraction(self):\n        # Auditor A16-5: targeted semantics checks (Lean Nat semantics).\n        from hcsmath.translator import parse_lean as _pl\n        self.assertTrue(evaluate(_pl(\"0 \\u2223 0\"), {}))\n        self.assertFalse(evaluate(_pl(\"0 \\u2223 5\"), {}))\n        self.assertTrue(evaluate(_pl(\"3 \\u2223 0\"), {}))\n>       self.assertTrue(evaluate(_pl(\"2 - 5 = 0\"), {}))\nE       AssertionError: False is not true\n\ntests\\test_counterexample.py:140: AssertionError\n=========================== short test summary info ===========================\nFAILED tests/test_counterexample.py::TestCounterexample::test_counterexample_found\nFAILED tests/test_counterexample.py::TestCounterexample::test_nested_quantifier_bound_coupling_warning\nFAILED tests/test_counterexample.py::TestCounterexample::test_none_within_bound_is_not_proof\nFAILED tests/test_counterexample.py::TestCounterexample::test_semantics_divides_zero_and_truncated_subtraction\n4 failed, 21 passed in 1.20s\n", "pytest_exit": 1, "survived": false}]`

## Scope and decision

This is a manual probe for suspicious assertions, not a universal coverage or
mutation threshold. Full per-minor mutation-survival tracking remains deferred;
no CI gate was added. The probe uses the existing test suite and does not prove
that untested behavior is correct.
