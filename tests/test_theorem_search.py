"""Regression tests for the bounded deterministic theorem searcher
(AGENT_PLAN_V23 Compute Addendum §3 slice, module hcsmath.theorem_search).

Honesty contract under test: ``none_within_bound`` is never a proof,
candidates are only accepted by an injected Lean kernel check, and exact
statement records are captured before any search.
"""
from __future__ import annotations

import json
import shutil
import subprocess
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from hcsmath.ast_nodes import NatLit, Powerful, proposition_hash
from hcsmath.attempts import read_attempts
from hcsmath.fidelity import FidelityReport
from hcsmath.kernel_check import make_lean_checker
from hcsmath.theorem_search import (
    DEFAULT_CANDIDATE_BUDGET,
    DEFAULT_COMPACTION_KEEP,
    DEFAULT_FILTER_LIMIT,
    MAX_BOUND,
    MAX_CANDIDATE_BUDGET,
    MAX_COMPACTION_KEEP,
    MAX_FILTER_LIMIT,
    REPORT_SCHEMA_VERSION,
    CandidateProof,
    SearchReport,
    append_report_log,
    candidate_ladder,
    closed_linear_nat_eq_candidates,
    closed_linear_nat_ineq_candidates,
    compact_attempt_log,
    deduplicate_candidates,
    deterministic_candidates,
    filter_attempts,
    order_candidates,
    record_statement,
    report_from_dict,
    report_to_dict,
    search_statement,
    summarize_attempts,
)
from hcsmath.translator import parse_lean

HAVE_LEAN = shutil.which("lean") is not None


def _accept(target, result):
    return True


def _reject(target, result):
    return False


class TestStatementRecord(unittest.TestCase):
    def test_exact_record_fields(self):
        rec = record_statement("∀ n : Nat, n ≤ n")
        node = parse_lean("∀ n : Nat, n ≤ n")
        self.assertEqual(rec.source_text, "∀ n : Nat, n ≤ n")
        self.assertEqual(rec.parser, "lean")
        self.assertEqual(rec.proposition_hash, proposition_hash(node))
        self.assertEqual(rec.canonical, "(forall n:Nat (<= n n))")
        self.assertTrue(rec.fidelity_ok)
        self.assertEqual(rec.lean_statement, "∀ n : Nat, n ≤ n")
        self.assertTrue(rec.recorded_at.endswith("Z"))

    def test_natural_language_parser_record(self):
        rec = record_statement("for all natural n, n ≤ n",
                               parser="natural_language")
        self.assertEqual(rec.parser, "natural_language")
        self.assertTrue(rec.fidelity_ok)
        self.assertEqual(rec.canonical, "(forall n:Nat (<= n n))")

    def test_unknown_parser_rejected(self):
        with self.assertRaises(ValueError):
            record_statement("n ≤ n", parser="llm")

    def test_empty_text_rejected(self):
        with self.assertRaises(ValueError):
            record_statement("   ")


class TestDeterministicCandidates(unittest.TestCase):
    def test_closed_decidable_gets_decide_candidate(self):
        cands = deterministic_candidates(parse_lean("2 + 2 = 4"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "decide")
        self.assertEqual(cands[0].detail, "decide")
        self.assertEqual(cands[0].origin, "deterministic_ladder")

    def test_quantified_statement_gets_no_candidates(self):
        self.assertEqual(
            deterministic_candidates(parse_lean("∀ n : Nat, n ≤ n")), [])

    def test_powerful_gets_no_candidates(self):
        # Fail closed: no guaranteed Decidable instance for Powerful.
        self.assertEqual(deterministic_candidates(Powerful(NatLit(4))), [])

    def test_free_variable_gets_no_candidates(self):
        self.assertEqual(
            deterministic_candidates(parse_lean("n + 1 = n")), [])


class TestBoundedSearch(unittest.TestCase):
    def test_counterexample_found_for_false_statement(self):
        rep = search_statement("∀ n : Nat, n + 1 = n", bound=10)
        self.assertEqual(rep.status, "counterexample_found")
        self.assertEqual(rep.counterexample, {"n": 0})
        self.assertFalse(rep.warned)
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.candidates, [])
        self.assertIn("evidence, not a kernel-checked refutation", rep.note)

    def test_none_within_bound_is_not_a_proof(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5)
        self.assertEqual(rep.status, "none_within_bound")
        self.assertIsNone(rep.counterexample)
        self.assertFalse(rep.formally_verified)
        self.assertIn("none_within_bound is not a proof", rep.note)

    def test_closed_true_statement_candidate_unverified_without_checker(self):
        rep = search_statement("2 + 2 = 4", bound=3)
        self.assertEqual(rep.status, "none_within_bound")
        # decide (generic ladder) + omega (closed linear Nat eq step)
        self.assertEqual(len(rep.candidates), 2)
        self.assertEqual(rep.candidates[0]["tactic"], "decide")
        self.assertEqual(rep.candidates[1]["tactic"], "omega")
        self.assertIsNone(rep.candidates[0]["kernel_checked"])
        self.assertIsNone(rep.candidates[1]["kernel_checked"])
        self.assertFalse(rep.formally_verified)

    def test_closed_false_statement_refuted_no_candidates(self):
        rep = search_statement("2 + 2 = 5", bound=3)
        self.assertEqual(rep.status, "counterexample_found")
        self.assertEqual(rep.counterexample, {})
        self.assertEqual(rep.candidates, [])
        self.assertIn("refuted within bound", rep.note)

    def test_evaluation_limit_reported(self):
        # 9 free variables exceed the bounded-search variable cap.
        rep = search_statement("a + b + c + d + e + f + g + h + i = 0", bound=3)
        self.assertEqual(rep.status, "evaluation_limit")
        self.assertFalse(rep.formally_verified)
        self.assertIn("evaluation limit", rep.note)

    def test_bound_validation(self):
        for bad in (-1, True, MAX_BOUND + 1, 1.5):
            with self.assertRaises(ValueError):
                search_statement("2 + 2 = 4", bound=bad)


class TestKernelCheckGate(unittest.TestCase):
    def test_accepting_kernel_check_sets_formally_verified(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertTrue(rep.formally_verified)
        self.assertEqual(rep.candidates[0]["kernel_checked"], True)
        self.assertIn("Lean kernel accepted", rep.note)

    def test_rejecting_kernel_check_stays_unverified(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject)
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.candidates[0]["kernel_checked"], False)

    def test_kernel_check_not_run_for_refuted_statement(self):
        calls = []

        def spy(target, result):
            calls.append(target)
            return True

        rep = search_statement("2 + 2 = 5", bound=3, kernel_check=spy)
        self.assertEqual(calls, [])
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.candidates, [])


class TestAttemptLog(unittest.TestCase):
    def test_bounded_search_recorded(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("∀ n : Nat, n + 1 = n", bound=10,
                                   attempt_log=log)
            self.assertEqual(rep.attempts_logged, 1)
            rows = read_attempts(log)
            self.assertEqual(len(rows), 1)
            self.assertEqual(rows[0]["tactic"], "bounded_search")
            self.assertEqual(rows[0]["outcome"], "closed")
            self.assertEqual(rows[0]["source"], "pipeline")

    def test_kernel_checked_candidate_recorded(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=_accept, attempt_log=log)
            # bounded_search + decide + omega (closed linear Nat eq step)
            self.assertEqual(rep.attempts_logged, 3)
            rows = read_attempts(log)
            self.assertEqual([r["tactic"] for r in rows],
                             ["bounded_search", "decide", "omega"])
            self.assertEqual(rows[1]["outcome"], "closed")
            self.assertEqual(rows[1]["detail"], "kernel_check:accepted")
            self.assertEqual(rows[2]["outcome"], "closed")
            self.assertEqual(rows[2]["detail"], "kernel_check:accepted")

    def test_rejected_candidate_recorded_as_goals(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_reject, attempt_log=log)
            rows = read_attempts(log)
            self.assertEqual(rows[1]["outcome"], "goals")
            self.assertEqual(rows[1]["detail"], "kernel_check:rejected")


class TestSummarizeAttempts(unittest.TestCase):
    """Bounded attempt-log summary helper (hardening slice).

    Measurements on logged data only: a closed attempt is not
    kernel-verified and ``none_within_bound`` is not a proof.
    """

    def test_counts_by_outcome_and_tactic(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            search_statement("∀ n : Nat, n + 1 = n", bound=10, attempt_log=log)
            summary = summarize_attempts(log)
            # 2 + 2 = 4 logs bounded_search + decide + omega = 3 records;
            # forall refutation logs 1 bounded_search record.
            self.assertEqual(summary["total"], 4)
            self.assertEqual(summary["by_tactic"],
                             {"bounded_search": 2, "decide": 1, "omega": 1})
            self.assertEqual(summary["by_outcome"], {"closed": 3, "goals": 1})
            self.assertEqual(summary["records_dropped"], 0)
            self.assertEqual(summary["corrupt_lines"], 0)
            self.assertTrue(summary["log_present"])
            self.assertIn("not kernel-verified", summary["note"])

    def test_cap_drops_records_and_counts_dropped(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            # 3 records (bounded_search + kernel-checked decide + omega)
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            # +1 record (refuted bounded search) = 4 total
            search_statement("2 + 2 = 5", bound=3, attempt_log=log)
            capped = summarize_attempts(log, cap=2)
            self.assertEqual(capped["total"], 2)
            self.assertEqual(capped["records_dropped"], 2)
            full = summarize_attempts(log)
            self.assertEqual(full["total"], 4)
            self.assertEqual(full["records_dropped"], 0)

    def test_corrupt_jsonl_lines_tolerated(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)  # 1 valid
            with log.open("ab") as f:
                f.write(b"this is not json\n")          # unparseable JSON
                f.write(b"[1, 2, 3]\n")                  # non-dict record
                f.write(b'{"statement_hash": "x"}\n')    # invalid record
                f.write(b"\xff\xfe bad bytes\n")         # undecodable line
            summary = summarize_attempts(log)
            self.assertEqual(summary["total"], 1)
            self.assertEqual(summary["corrupt_lines"], 4)
            self.assertTrue(summary["log_present"])

    def test_missing_log_reported_absent(self):
        with tempfile.TemporaryDirectory() as td:
            summary = summarize_attempts(Path(td) / "missing.jsonl")
            self.assertEqual(summary["total"], 0)
            self.assertEqual(summary["records_dropped"], 0)
            self.assertFalse(summary["log_present"])

    def test_cap_must_be_positive_int(self):
        for bad in (0, -1, True, 1.5):
            with self.assertRaises(ValueError):
                summarize_attempts("unused.jsonl", cap=bad)

    def test_duplicate_records_counted_not_merged(self):
        # Same statement searched twice -> identical (tactic, detail) rows.
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            for _ in range(2):
                search_statement("2 + 2 = 4", bound=3,
                                 kernel_check=_accept, attempt_log=log)
            summary = summarize_attempts(log)
            self.assertEqual(summary["total"], 6)
            self.assertEqual(summary["unique_tactic_detail"], 3)
            self.assertEqual(summary["duplicate_records"], 3)
            # Raw counts stay honest: nothing is merged away.
            self.assertEqual(summary["by_tactic"],
                             {"bounded_search": 2, "decide": 2, "omega": 2})
            self.assertIn("not kernel-verified", summary["note"])
            self.assertIn("counted, not", summary["note"])

    def test_cap_applies_before_dedup_measurement(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            for _ in range(2):
                search_statement("2 + 2 = 4", bound=3,
                                 kernel_check=_accept, attempt_log=log)
            # kept: bounded_search, decide, omega, bounded_search
            capped = summarize_attempts(log, cap=4)
            self.assertEqual(capped["total"], 4)
            self.assertEqual(capped["records_dropped"], 2)
            self.assertEqual(capped["unique_tactic_detail"], 3)
            self.assertEqual(capped["duplicate_records"], 1)

    def test_corrupt_lines_and_duplicates_both_reported(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            # Without a kernel checker only the bounded_search row is logged;
            # searching the same statement twice yields duplicate rows.
            for _ in range(2):
                search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            with log.open("ab") as f:
                f.write(b"not json at all\n")
            summary = summarize_attempts(log)
            self.assertEqual(summary["total"], 2)
            self.assertEqual(summary["corrupt_lines"], 1)
            self.assertEqual(summary["unique_tactic_detail"], 1)
            self.assertEqual(summary["duplicate_records"], 1)


class TestCompactAttemptLog(unittest.TestCase):
    """Regression tests for the bounded attempt-log compaction helper.

    Compaction is log-size hygiene only: it keeps the most recent valid
    records, counts dropped records honestly, and never modifies the
    source log in place. A closed attempt kept by compaction is still
    NOT kernel-verified, and ``none_within_bound`` is not a proof.
    """

    def test_keeps_most_recent_records(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            # 3 records from one search (bounded_search + decide + omega)
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            # +1 record (refuted bounded search) = 4 total
            search_statement("2 + 2 = 5", bound=3, attempt_log=log)
            result = compact_attempt_log(log, keep=2)
            self.assertEqual(result["records_read"], 4)
            self.assertEqual(result["records_kept"], 2)
            self.assertEqual(result["records_dropped"], 2)
            self.assertEqual(result["corrupt_lines"], 0)
            self.assertTrue(result["log_present"])
            self.assertFalse(result["out_written"])
            self.assertIsNone(result["out_path"])
            self.assertIn("not kernel-verified", result["note"])

    def test_keep_larger_than_log_keeps_everything(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)  # 1 record
            result = compact_attempt_log(log, keep=100)
            self.assertEqual(result["records_read"], 1)
            self.assertEqual(result["records_kept"], 1)
            self.assertEqual(result["records_dropped"], 0)

    def test_out_path_writes_compacted_jsonl(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            out = Path(td) / "compacted.jsonl"
            for _ in range(2):
                search_statement("2 + 2 = 4", bound=3,
                                 kernel_check=_accept, attempt_log=log)
            # 6 records total; keep the 3 most recent
            result = compact_attempt_log(log, keep=3, out_path=out)
            self.assertEqual(result["records_read"], 6)
            self.assertEqual(result["records_kept"], 3)
            self.assertEqual(result["records_dropped"], 3)
            self.assertTrue(result["out_written"])
            self.assertEqual(result["out_path"], str(out))
            # The compacted file has exactly 3 valid records.
            rows = read_attempts(out)
            self.assertEqual(len(rows), 3)
            # The source log is untouched (still 6 records).
            self.assertEqual(len(read_attempts(log)), 6)

    def test_corrupt_lines_skipped_and_counted(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)  # 1 valid
            with log.open("ab") as f:
                f.write(b"not json at all\n")
                f.write(b"\xff\xfe bad bytes\n")
            result = compact_attempt_log(log, keep=10)
            self.assertEqual(result["records_read"], 1)
            self.assertEqual(result["records_kept"], 1)
            self.assertEqual(result["corrupt_lines"], 2)

    def test_missing_log_reported_absent(self):
        with tempfile.TemporaryDirectory() as td:
            result = compact_attempt_log(Path(td) / "missing.jsonl")
            self.assertEqual(result["records_read"], 0)
            self.assertEqual(result["records_kept"], 0)
            self.assertEqual(result["records_dropped"], 0)
            self.assertFalse(result["log_present"])
            self.assertFalse(result["out_written"])

    def test_keep_validation_fail_closed(self):
        for bad in (0, -1, True, False, 1.5, "10", None,
                    MAX_COMPACTION_KEEP + 1):
            with self.assertRaises(ValueError):
                compact_attempt_log("unused.jsonl", keep=bad)

    def test_keep_boundary_max_allowed(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            result = compact_attempt_log(log, keep=MAX_COMPACTION_KEEP)
            self.assertEqual(result["records_kept"], 1)
            self.assertEqual(result["records_dropped"], 0)

    def test_keep_one_keeps_only_last_record(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            # 3 records: bounded_search, decide, omega. Keep only the last.
            result = compact_attempt_log(log, keep=1)
            self.assertEqual(result["records_read"], 3)
            self.assertEqual(result["records_kept"], 1)
            self.assertEqual(result["records_dropped"], 2)

    def test_compaction_preserves_honest_labels(self):
        # Even after compaction, the note keeps the honesty contract.
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            result = compact_attempt_log(log, keep=1)
            self.assertIn("not kernel-verified", result["note"])
            self.assertIn("none_within_bound is not a proof", result["note"])
            self.assertIn("dropped count is reported", result["note"])

    def test_default_keep_constant_is_sane(self):
        self.assertGreaterEqual(DEFAULT_COMPACTION_KEEP, 1)
        self.assertGreaterEqual(MAX_COMPACTION_KEEP, DEFAULT_COMPACTION_KEEP)


class TestFilterAttempts(unittest.TestCase):
    """Regression tests for the bounded attempt-log filter helper
    (``filter_attempts``, hardening slice).

    The helper queries/filters a JSONL attempt log by optional
    ``outcome``/``tactic``/``source`` criteria with ``limit``/``offset``
    pagination. It is read-only measurement on logged data: corrupt lines
    are skipped and counted, the source log is never modified, and a
    ``closed`` record returned is still NOT kernel-verified.
    ``none_within_bound`` is not a proof.
    """

    def test_filter_by_outcome(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            search_statement("2 + 2 = 5", bound=3, attempt_log=log)
            # records: bounded_search(goals? no - counterexample), decide(closed),
            # omega(closed), bounded_search(closed for refutation)
            result = filter_attempts(log, outcome="closed")
            self.assertEqual(result["total_matching"], 3)
            self.assertEqual(result["records_returned"], 3)
            self.assertEqual(result["corrupt_lines"], 0)
            self.assertTrue(result["log_present"])
            self.assertEqual(result["filters"]["outcome"], "closed")
            self.assertIn("not kernel-verified", result["note"])

    def test_filter_by_tactic(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            result = filter_attempts(log, tactic="omega")
            self.assertEqual(result["total_matching"], 1)
            self.assertEqual(result["records_returned"], 1)
            self.assertEqual(result["records"][0]["tactic"], "omega")

    def test_filter_by_source(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            result = filter_attempts(log, source="pipeline")
            self.assertEqual(result["total_matching"], 1)
            self.assertEqual(result["records"][0]["source"], "pipeline")

    def test_combined_filters(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            result = filter_attempts(log, outcome="closed", tactic="decide")
            self.assertEqual(result["total_matching"], 1)
            self.assertEqual(result["records"][0]["tactic"], "decide")

    def test_no_filters_returns_all(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            result = filter_attempts(log)
            self.assertEqual(result["total_matching"], 3)
            self.assertEqual(result["records_returned"], 3)
            self.assertEqual(result["filters"],
                             {"outcome": None, "tactic": None, "source": None})

    def test_limit_bounds_returned_records(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            for _ in range(2):
                search_statement("2 + 2 = 4", bound=3,
                                 kernel_check=_accept, attempt_log=log)
            # 6 records total; limit=2 returns only 2
            result = filter_attempts(log, limit=2)
            self.assertEqual(result["total_matching"], 6)
            self.assertEqual(result["records_returned"], 2)
            self.assertEqual(len(result["records"]), 2)

    def test_offset_paginates(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            # 3 records; offset=1, limit=1 returns the second record
            result = filter_attempts(log, limit=1, offset=1)
            self.assertEqual(result["total_matching"], 3)
            self.assertEqual(result["records_returned"], 1)
            self.assertEqual(result["records"][0]["tactic"], "decide")

    def test_offset_beyond_matching_returns_empty(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            result = filter_attempts(log, offset=100)
            self.assertEqual(result["total_matching"], 1)
            self.assertEqual(result["records_returned"], 0)
            self.assertEqual(result["records"], [])

    def test_corrupt_lines_tolerated(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            with log.open("ab") as f:
                f.write(b"not json at all\n")
                f.write(b"\xff\xfe bad bytes\n")
            result = filter_attempts(log)
            self.assertEqual(result["total_matching"], 1)
            self.assertEqual(result["corrupt_lines"], 2)

    def test_missing_log_reported_absent(self):
        with tempfile.TemporaryDirectory() as td:
            result = filter_attempts(Path(td) / "missing.jsonl")
            self.assertEqual(result["total_matching"], 0)
            self.assertEqual(result["records_returned"], 0)
            self.assertFalse(result["log_present"])

    def test_limit_validation_fail_closed(self):
        for bad in (0, -1, True, 1.5, "10", None, MAX_FILTER_LIMIT + 1):
            with self.assertRaises(ValueError):
                filter_attempts("unused.jsonl", limit=bad)

    def test_offset_validation_fail_closed(self):
        for bad in (-1, True, 1.5, "0", None):
            with self.assertRaises(ValueError):
                filter_attempts("unused.jsonl", offset=bad)

    def test_filter_criteria_validation_fail_closed(self):
        for bad in (42, True, [], {}):
            with self.assertRaises(ValueError):
                filter_attempts("unused.jsonl", outcome=bad)
            with self.assertRaises(ValueError):
                filter_attempts("unused.jsonl", tactic=bad)
            with self.assertRaises(ValueError):
                filter_attempts("unused.jsonl", source=bad)

    def test_limit_boundary_max_allowed(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3, attempt_log=log)
            result = filter_attempts(log, limit=MAX_FILTER_LIMIT)
            self.assertEqual(result["records_returned"], 1)

    def test_source_log_never_modified(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            before = len(read_attempts(log))
            filter_attempts(log, outcome="closed", limit=1)
            after = len(read_attempts(log))
            self.assertEqual(before, after)

    def test_default_limit_constant_is_sane(self):
        self.assertGreaterEqual(DEFAULT_FILTER_LIMIT, 1)
        self.assertGreaterEqual(MAX_FILTER_LIMIT, DEFAULT_FILTER_LIMIT)

    def test_honest_labels_in_note(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            search_statement("2 + 2 = 4", bound=3,
                             kernel_check=_accept, attempt_log=log)
            result = filter_attempts(log, outcome="closed")
            self.assertIn("not kernel-verified", result["note"])
            self.assertIn("none_within_bound is not a proof", result["note"])
            self.assertIn("never modified", result["note"])


class TestCandidateDedup(unittest.TestCase):
    """Candidate deduplication hardening (v23-7 slice).

    Same ``(tactic, detail)`` never appears twice in the ladder; dedup is
    ladder hygiene only — kernel-only acceptance and the
    ``none_within_bound`` label are unchanged.
    """

    def test_same_tactic_detail_collapses_to_first(self):
        cands = [
            CandidateProof(tactic="omega", detail="omega", origin="a"),
            CandidateProof(tactic="omega", detail="omega", origin="b"),
            CandidateProof(tactic="decide", detail="decide"),
        ]
        out = deduplicate_candidates(cands)
        self.assertEqual(len(out), 2)
        self.assertEqual(out[0].origin, "a")  # first occurrence wins
        self.assertEqual([c.tactic for c in out], ["omega", "decide"])

    def test_distinct_pairs_kept(self):
        cands = [CandidateProof("decide", "decide"),
                 CandidateProof("omega", "omega")]
        self.assertEqual(len(deduplicate_candidates(cands)), 2)

    def test_same_tactic_different_detail_kept(self):
        cands = [CandidateProof("omega", "omega"),
                 CandidateProof("omega", "omega (focused)")]
        self.assertEqual(len(deduplicate_candidates(cands)), 2)

    def test_empty_and_single_input(self):
        self.assertEqual(deduplicate_candidates([]), [])
        one = [CandidateProof("decide", "decide")]
        self.assertEqual(deduplicate_candidates(one), one)

    def test_ladder_never_repeats_tactic_detail(self):
        dup = [
            CandidateProof(tactic="omega", detail="omega",
                           origin="closed_linear_nat_eq"),
            CandidateProof(tactic="omega", detail="omega",
                           origin="injected_duplicate"),
        ]
        with mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=dup):
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=_accept)
        keys = [(c["tactic"], c["detail"]) for c in rep.candidates]
        self.assertEqual(keys, [("decide", "decide"), ("omega", "omega")])
        self.assertTrue(rep.formally_verified)

    def test_dedup_ladder_logs_each_candidate_once(self):
        dup = [
            CandidateProof(tactic="omega", detail="omega", origin="a"),
            CandidateProof(tactic="omega", detail="omega", origin="b"),
        ]
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            with mock.patch(
                    "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                    return_value=dup):
                search_statement("2 + 2 = 4", bound=3,
                                 kernel_check=_accept, attempt_log=log)
            rows = read_attempts(log)
            self.assertEqual([r["tactic"] for r in rows],
                             ["bounded_search", "decide", "omega"])

    def test_kernel_refusal_fails_closed_and_is_summarized(self):
        def refusing_checker(target, result):
            return False  # kernel refuses every candidate

        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=refusing_checker,
                                   attempt_log=log)
            self.assertFalse(rep.formally_verified)
            self.assertTrue(
                all(c["kernel_checked"] is False for c in rep.candidates))
            rows = read_attempts(log)
            self.assertEqual([r["outcome"] for r in rows],
                             ["goals", "goals", "goals"])
            summary = summarize_attempts(log)
            self.assertEqual(summary["by_outcome"], {"goals": 3})
            self.assertIn("not kernel-verified", summary["note"])

    def test_kernel_timeout_logged_as_error_and_summarized(self):
        def timeout_checker(target, result):
            raise subprocess.TimeoutExpired(cmd=["lean"], timeout=1)

        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=timeout_checker,
                                   attempt_log=log)
            self.assertFalse(rep.formally_verified)
            summary = summarize_attempts(log)
            # bounded_search -> goals; decide + omega -> error (fail closed)
            self.assertEqual(summary["by_outcome"],
                             {"goals": 1, "error": 2})


class TestDeterministicOrdering(unittest.TestCase):
    """Regression tests for the deterministic candidate ordering (v23-8).

    The ladder has a canonical order: the generic ``by decide`` ladder
    ranks before the omega steps, sorted stably by
    ``(rank, origin, tactic, detail)``. Ordering and dedup are ladder
    hygiene only — acceptance remains exclusively through the injected
    Lean kernel check and ``none_within_bound`` keeps its label.
    """

    def test_decide_ladder_ranks_before_omega_steps(self):
        cands = [
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
            CandidateProof("decide", "decide"),
            CandidateProof("omega", "omega", origin="closed_linear_nat_ineq"),
        ]
        out = order_candidates(cands)
        self.assertEqual([c.tactic for c in out], ["decide", "omega", "omega"])
        self.assertEqual(out[0].origin, "deterministic_ladder")
        self.assertEqual(out[1].origin, "closed_linear_nat_eq")
        self.assertEqual(out[2].origin, "closed_linear_nat_ineq")

    def test_stable_sort_keeps_relative_order_of_equal_keys(self):
        # Same (tactic, detail) and same origin -> stable sort preserves
        # the input relative order.
        cands = [
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
            CandidateProof("decide", "decide"),
        ]
        out = order_candidates(cands)
        self.assertEqual([c.tactic for c in out], ["decide", "omega", "omega"])
        # The two omega candidates are indistinguishable by value; stability
        # is observable via identity.
        self.assertIs(out[1], cands[0])
        self.assertIs(out[2], cands[1])

    def test_unknown_origin_sorts_last_fail_closed(self):
        cands = [
            CandidateProof("omega", "omega", origin="mystery_step"),
            CandidateProof("decide", "decide"),
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
        ]
        out = order_candidates(cands)
        self.assertEqual([c.origin for c in out],
                         ["deterministic_ladder", "closed_linear_nat_eq",
                          "mystery_step"])

    def test_empty_and_single_input(self):
        self.assertEqual(order_candidates([]), [])
        one = [CandidateProof("decide", "decide")]
        self.assertEqual(order_candidates(one), one)

    def test_search_order_independent_of_ladder_yield_order(self):
        # Even if the individual ladder steps yield candidates in a
        # shuffled order, search_statement produces the canonical order.
        shuffled_eq = [
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
        ]
        shuffled_ineq = [
            CandidateProof("omega", "omega", origin="closed_linear_nat_ineq"),
        ]
        with mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=shuffled_eq), mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_ineq_candidates",
                return_value=shuffled_ineq):
            rep = search_statement("2 + 2 = 4", bound=3)
        keys = [(c["tactic"], c["detail"], c["origin"])
                for c in rep.candidates]
        # decide (rank 0) first; the eq omega (rank 1) survives dedup over
        # the ineq omega (rank 2) because both share (omega, omega).
        self.assertEqual(keys, [("decide", "decide", "deterministic_ladder"),
                                ("omega", "omega", "closed_linear_nat_eq")])

    def test_dedup_after_order_keeps_lowest_rank_origin(self):
        # Two candidates share (tactic, detail) but differ in origin; after
        # ordering, dedup keeps the lower-ranked (canonical) origin.
        dup = [
            CandidateProof("omega", "omega", origin="closed_linear_nat_ineq"),
            CandidateProof("omega", "omega", origin="closed_linear_nat_eq"),
        ]
        with mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=dup):
            rep = search_statement("2 + 2 = 4", bound=3)
        keys = [(c["tactic"], c["detail"], c["origin"])
                for c in rep.candidates]
        self.assertEqual(keys, [("decide", "decide", "deterministic_ladder"),
                                ("omega", "omega", "closed_linear_nat_eq")])

    def test_ordering_does_not_change_kernel_only_acceptance(self):
        # Ordering is ladder hygiene: only the injected kernel check can
        # set formally_verified, regardless of candidate order.
        rep = search_statement("2 + 2 = 4", bound=3)
        self.assertFalse(rep.formally_verified)
        self.assertTrue(all(c["kernel_checked"] is None
                            for c in rep.candidates))
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject)
        self.assertFalse(rep.formally_verified)
        self.assertTrue(all(c["kernel_checked"] is False
                            for c in rep.candidates))
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertTrue(rep.formally_verified)
        # Canonical order is preserved under acceptance too.
        self.assertEqual([c["tactic"] for c in rep.candidates],
                         ["decide", "omega"])

    def test_none_within_bound_label_unchanged_by_ordering(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5)
        self.assertEqual(rep.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", rep.note)
        self.assertFalse(rep.formally_verified)


class TestSearchEdgeCases(unittest.TestCase):
    def test_fidelity_mismatch_generates_no_candidates(self):
        bad = FidelityReport(False, "0" * 64, None,
                             ["canonical form differs"], "boom")
        with mock.patch("hcsmath.theorem_search.check_fidelity",
                        return_value=bad):
            rep = search_statement("2 + 2 = 4", bound=3)
        self.assertFalse(rep.record.fidelity_ok)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)
        self.assertIn("fidelity check failed", rep.note)

    def test_evaluation_limit_logged_and_summarized(self):
        # 9 free variables exceed the bounded-search variable cap.
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("a + b + c + d + e + f + g + h + i = 0",
                                   bound=3, attempt_log=log)
            self.assertEqual(rep.status, "evaluation_limit")
            self.assertFalse(rep.formally_verified)
            summary = summarize_attempts(log)
            self.assertEqual(summary["total"], 1)
            self.assertEqual(summary["by_tactic"], {"bounded_search": 1})

    def test_kernel_timeout_fails_closed(self):
        def timeout_checker(target, result):
            raise subprocess.TimeoutExpired(cmd=["lean"], timeout=1)

        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=timeout_checker,
                                   attempt_log=log)
            self.assertFalse(rep.formally_verified)
            self.assertEqual(rep.candidates[0]["kernel_checked"], False)
            self.assertIn("fail closed", rep.note)
            rows = read_attempts(log)
            self.assertEqual(rows[1]["outcome"], "error")
            self.assertTrue(
                rows[1]["detail"].startswith("kernel_check:error:"))


class TestClosedLinearNatEqStep(unittest.TestCase):
    """Regression tests for the closed-linear-Nat-equation candidate step.

    The step recognises closed ``Eq`` statements of linear Nat expressions
    (literals with ``+``/``*`` only) and emits an ``omega`` candidate.
    Acceptance remains exclusively through the injected Lean kernel check;
    ``none_within_bound`` stays "not a proof". No new verification semantics.
    """

    def test_closed_linear_nat_eq_gets_omega_candidate(self):
        cands = closed_linear_nat_eq_candidates(parse_lean("2 + 2 = 4"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "omega")
        self.assertEqual(cands[0].detail, "omega")
        self.assertEqual(cands[0].origin, "closed_linear_nat_eq")

    def test_multiplication_gets_omega_candidate(self):
        cands = closed_linear_nat_eq_candidates(parse_lean("2 * 3 = 6"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "omega")

    def test_non_eq_statement_gets_no_candidates(self):
        self.assertEqual(
            closed_linear_nat_eq_candidates(parse_lean("2 + 2 ≤ 4")), [])

    def test_free_variable_gets_no_candidates(self):
        self.assertEqual(
            closed_linear_nat_eq_candidates(parse_lean("n + 1 = n + 1")), [])

    def test_power_operator_gets_no_candidates(self):
        # ^ is not linear arithmetic.
        self.assertEqual(
            closed_linear_nat_eq_candidates(parse_lean("2 ^ 3 = 8")), [])

    def test_truncated_subtraction_gets_no_candidates(self):
        # - is truncated Nat subtraction, not linear Presburger arithmetic.
        self.assertEqual(
            closed_linear_nat_eq_candidates(parse_lean("5 - 2 = 3")), [])

    def test_quantified_gets_no_candidates(self):
        self.assertEqual(
            closed_linear_nat_eq_candidates(parse_lean("∀ n : Nat, n = n")), [])

    def test_search_statement_omega_candidate_accept(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertTrue(omega_entries[0]["kernel_checked"])
        self.assertTrue(rep.formally_verified)

    def test_search_statement_omega_candidate_reject(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertFalse(omega_entries[0]["kernel_checked"])
        self.assertFalse(rep.formally_verified)

    def test_search_statement_omega_candidate_timeout_fails_closed(self):
        def timeout_checker(target, result):
            raise subprocess.TimeoutExpired(cmd=["lean"], timeout=1)

        rep = search_statement("2 + 2 = 4", bound=3,
                               kernel_check=timeout_checker)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertFalse(omega_entries[0]["kernel_checked"])
        self.assertFalse(rep.formally_verified)
        self.assertIn("fail closed", rep.note)

    def test_fidelity_mismatch_generates_no_omega_candidate(self):
        bad = FidelityReport(False, "0" * 64, None,
                             ["canonical form differs"], "boom")
        with mock.patch("hcsmath.theorem_search.check_fidelity",
                        return_value=bad):
            rep = search_statement("2 + 2 = 4", bound=3)
        self.assertFalse(rep.record.fidelity_ok)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)
        self.assertIn("fidelity check failed", rep.note)

    def test_omega_candidate_logged_in_attempt_log(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=_accept, attempt_log=log)
            rows = read_attempts(log)
            omega_rows = [r for r in rows if r["tactic"] == "omega"]
            self.assertEqual(len(omega_rows), 1)
            self.assertEqual(omega_rows[0]["outcome"], "closed")
            self.assertEqual(omega_rows[0]["detail"], "kernel_check:accepted")

    def test_non_linear_equation_gets_no_omega_candidate(self):
        # 2 ^ 3 = 8 uses ^, not a linear Nat expression: only decide.
        rep = search_statement("2 ^ 3 = 8", bound=3, kernel_check=_accept)
        tactics = [c["tactic"] for c in rep.candidates]
        self.assertNotIn("omega", tactics)
        self.assertIn("decide", tactics)


class TestClosedLinearNatIneqStep(unittest.TestCase):
    """Regression tests for the closed-linear-Nat-inequality candidate step.

    The step recognises closed ``Le`` (``<=``/``≥``) statements of linear Nat
    expressions (literals with ``+``/``*`` only) and emits an ``omega``
    candidate. The parser canonicalises ``>=``/``≥`` by swapping sides to
    ``Le``, so only ``Le`` needs recognition. Acceptance remains exclusively
    through the injected Lean kernel check; ``none_within_bound`` stays
    "not a proof". No new verification semantics.
    """

    def test_closed_linear_nat_le_gets_omega_candidate(self):
        cands = closed_linear_nat_ineq_candidates(parse_lean("2 + 2 ≤ 4"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "omega")
        self.assertEqual(cands[0].detail, "omega")
        self.assertEqual(cands[0].origin, "closed_linear_nat_ineq")

    def test_closed_linear_nat_ge_gets_omega_candidate(self):
        # >= is canonicalised by the parser to <= with swapped sides.
        cands = closed_linear_nat_ineq_candidates(parse_lean("4 ≥ 2 + 2"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "omega")
        self.assertEqual(cands[0].origin, "closed_linear_nat_ineq")

    def test_multiplication_gets_omega_candidate(self):
        cands = closed_linear_nat_ineq_candidates(parse_lean("2 * 3 ≤ 6"))
        self.assertEqual(len(cands), 1)
        self.assertEqual(cands[0].tactic, "omega")

    def test_eq_statement_gets_no_ineq_candidates(self):
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("2 + 2 = 4")), [])

    def test_lt_statement_gets_no_ineq_candidates(self):
        # The step covers <=/>= only; strict < is excluded (fail closed).
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("2 + 2 < 4")), [])

    def test_free_variable_gets_no_candidates(self):
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("n + 1 ≤ n + 1")), [])

    def test_power_operator_gets_no_candidates(self):
        # ^ is not linear arithmetic.
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("2 ^ 3 ≤ 8")), [])

    def test_truncated_subtraction_gets_no_candidates(self):
        # - is truncated Nat subtraction, not linear Presburger arithmetic.
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("5 - 2 ≤ 3")), [])

    def test_quantified_gets_no_candidates(self):
        self.assertEqual(
            closed_linear_nat_ineq_candidates(parse_lean("∀ n : Nat, n ≤ n")), [])

    def test_search_statement_ineq_candidate_accept(self):
        rep = search_statement("2 + 2 ≤ 4", bound=3, kernel_check=_accept)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertEqual(omega_entries[0]["origin"], "closed_linear_nat_ineq")
        self.assertTrue(omega_entries[0]["kernel_checked"])
        self.assertTrue(rep.formally_verified)

    def test_search_statement_ineq_candidate_reject(self):
        rep = search_statement("2 + 2 ≤ 4", bound=3, kernel_check=_reject)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertFalse(omega_entries[0]["kernel_checked"])
        self.assertFalse(rep.formally_verified)

    def test_search_statement_ineq_candidate_timeout_fails_closed(self):
        def timeout_checker(target, result):
            raise subprocess.TimeoutExpired(cmd=["lean"], timeout=1)

        rep = search_statement("2 + 2 ≤ 4", bound=3,
                               kernel_check=timeout_checker)
        omega_entries = [c for c in rep.candidates if c["tactic"] == "omega"]
        self.assertEqual(len(omega_entries), 1)
        self.assertFalse(omega_entries[0]["kernel_checked"])
        self.assertFalse(rep.formally_verified)
        self.assertIn("fail closed", rep.note)

    def test_fidelity_mismatch_generates_no_ineq_candidate(self):
        bad = FidelityReport(False, "0" * 64, None,
                             ["canonical form differs"], "boom")
        with mock.patch("hcsmath.theorem_search.check_fidelity",
                        return_value=bad):
            rep = search_statement("2 + 2 ≤ 4", bound=3)
        self.assertFalse(rep.record.fidelity_ok)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)
        self.assertIn("fidelity check failed", rep.note)

    def test_ineq_candidate_logged_in_attempt_log(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            rep = search_statement("2 + 2 ≤ 4", bound=3,
                                   kernel_check=_accept, attempt_log=log)
            rows = read_attempts(log)
            omega_rows = [r for r in rows if r["tactic"] == "omega"]
            self.assertEqual(len(omega_rows), 1)
            self.assertEqual(omega_rows[0]["outcome"], "closed")
            self.assertEqual(omega_rows[0]["detail"], "kernel_check:accepted")

    def test_non_linear_inequality_gets_no_omega_candidate(self):
        # 2 ^ 3 ≤ 8 uses ^, not a linear Nat expression: only decide.
        rep = search_statement("2 ^ 3 ≤ 8", bound=3, kernel_check=_accept)
        tactics = [c["tactic"] for c in rep.candidates]
        self.assertNotIn("omega", tactics)
        self.assertIn("decide", tactics)

    def test_decide_and_omega_both_present_for_closed_le(self):
        # A closed linear Nat inequality gets both the generic decide
        # candidate and the omega inequality candidate.
        rep = search_statement("2 + 2 ≤ 4", bound=3)
        tactics = [c["tactic"] for c in rep.candidates]
        self.assertIn("decide", tactics)
        self.assertIn("omega", tactics)
        self.assertEqual(len(rep.candidates), 2)


class TestCandidateBudget(unittest.TestCase):
    """Regression tests for the bounded candidate budget (v23-9 slice).

    At most ``candidate_budget`` candidates per statement are
    kernel-checked; the rest are labeled ``not_attempted`` and are
    neither checked nor logged as attempts. The budget applies after
    the canonical ordering and deduplication, so the checked prefix is
    deterministic. Kernel-only acceptance and the ``none_within_bound``
    label are unchanged: a candidate beyond the budget can never be
    accepted (fail closed).
    """

    @staticmethod
    def _ladder(n):
        # n candidates with distinct (tactic, detail) pairs so dedup
        # keeps all of them; origin defaults to the rank-0 ladder.
        return [CandidateProof(tactic=f"t{i}", detail=f"d{i}")
                for i in range(n)]

    def test_budget_bounds_kernel_check_calls(self):
        calls = []

        def spy(target, result):
            calls.append(result.tactic)
            return False

        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=spy, candidate_budget=2)
        self.assertEqual(calls, ["t0", "t1"])  # bounded work: exactly 2
        self.assertEqual(len(rep.candidates), 5)
        self.assertTrue(
            all(c["kernel_checked"] is False for c in rep.candidates[:2]))
        self.assertTrue(
            all(c["kernel_checked"] == "not_attempted"
                for c in rep.candidates[2:]))
        self.assertFalse(rep.formally_verified)

    def test_budget_zero_checks_nothing(self):
        calls = []

        def spy(target, result):
            calls.append(result.tactic)
            return True

        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=spy, candidate_budget=0)
        self.assertEqual(calls, [])
        self.assertTrue(
            all(c["kernel_checked"] == "not_attempted"
                for c in rep.candidates))
        self.assertFalse(rep.formally_verified)

    def test_skipped_candidate_can_never_be_accepted(self):
        # Fail closed: a candidate beyond the budget is never checked,
        # so even a checker that would accept it cannot verify it.
        def selective(target, result):
            return result.tactic == "t4"

        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=selective, candidate_budget=2)
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.candidates[4]["kernel_checked"], "not_attempted")
        # With a budget covering the whole ladder the same checker
        # accepts t4: kernel-only acceptance is unchanged.
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=selective, candidate_budget=5)
        self.assertTrue(rep.formally_verified)
        self.assertTrue(rep.candidates[4]["kernel_checked"])

    def test_dedup_happens_before_budget(self):
        # The duplicate (omega, omega) pair must collapse before the
        # budget is applied, so the third distinct candidate still
        # reaches the kernel check.
        with mock.patch(
                "hcsmath.theorem_search.deterministic_candidates",
                return_value=[CandidateProof("decide", "decide")]), mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=[CandidateProof(
                    "omega", "omega", origin="closed_linear_nat_eq")]), \
                mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_ineq_candidates",
                return_value=[
                    CandidateProof("omega", "omega",
                                   origin="closed_linear_nat_ineq"),
                    CandidateProof("alpha", "a", origin="mystery_step"),
                ]):
            calls = []

            def spy(target, result):
                calls.append(result.tactic)
                return False

            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=spy, candidate_budget=3)
        # Canonical ladder after order+dedup: decide, omega(eq), alpha.
        self.assertEqual(calls, ["decide", "omega", "alpha"])
        self.assertEqual([c["origin"] for c in rep.candidates],
                         ["deterministic_ladder", "closed_linear_nat_eq",
                          "mystery_step"])
        self.assertTrue(
            all(c["kernel_checked"] is False for c in rep.candidates))

    def test_checked_prefix_is_canonical_despite_shuffled_yield(self):
        # Regardless of the order the ladder steps yield candidates,
        # the budget checks the same canonical prefix.
        def run(yielded):
            calls = []

            def spy(target, result):
                calls.append(result.tactic)
                return False

            with mock.patch(
                    "hcsmath.theorem_search.deterministic_candidates",
                    return_value=yielded):
                search_statement("2 ^ 3 = 8", bound=3,
                                 kernel_check=spy, candidate_budget=2)
            return calls

        ladder = self._ladder(3)
        self.assertEqual(run([ladder[2], ladder[0], ladder[1]]),
                         ["t0", "t1"])
        self.assertEqual(run([ladder[1], ladder[2], ladder[0]]),
                         ["t0", "t1"])

    def test_budget_validation(self):
        for bad in (True, -1, 1.5, MAX_CANDIDATE_BUDGET + 1):
            with self.assertRaises(ValueError):
                search_statement("2 + 2 = 4", candidate_budget=bad)

    def test_budget_constants_are_sane(self):
        self.assertGreaterEqual(DEFAULT_CANDIDATE_BUDGET, 2)
        self.assertGreaterEqual(MAX_CANDIDATE_BUDGET,
                                DEFAULT_CANDIDATE_BUDGET)

    def test_default_budget_covers_standard_ladder(self):
        # The default budget does not bind the standard two-candidate
        # ladder (decide + omega): both are kernel-checked.
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertEqual(len(rep.candidates), 2)
        self.assertTrue(
            all(c["kernel_checked"] is True for c in rep.candidates))
        self.assertTrue(rep.formally_verified)

    def test_no_checker_budget_has_no_effect(self):
        # Without an injected kernel check there is nothing to bound:
        # all candidates keep kernel_checked None, even with budget 0.
        rep = search_statement("2 + 2 = 4", bound=3, candidate_budget=0)
        self.assertEqual(len(rep.candidates), 2)
        self.assertTrue(
            all(c["kernel_checked"] is None for c in rep.candidates))
        self.assertFalse(rep.formally_verified)

    def test_skipped_candidates_not_logged_as_attempts(self):
        # Only actual kernel checks are logged; not-attempted
        # candidates stay out of the attempt log.
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            with mock.patch(
                    "hcsmath.theorem_search.deterministic_candidates",
                    return_value=self._ladder(3)):
                rep = search_statement("2 ^ 3 = 8", bound=3,
                                       kernel_check=_reject,
                                       candidate_budget=1, attempt_log=log)
            self.assertEqual(rep.attempts_logged, 2)  # bounded_search + t0
            rows = read_attempts(log)
            self.assertEqual([r["tactic"] for r in rows],
                             ["bounded_search", "t0"])

    def test_note_reports_budget_exhaustion(self):
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(3)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=_reject, candidate_budget=1)
        self.assertIn("candidate budget 1 exhausted", rep.note)
        self.assertIn("not_attempted", rep.note)
        self.assertIn("fail closed", rep.note)

    def test_none_within_bound_label_unchanged_with_budget(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5,
                               kernel_check=_accept, candidate_budget=0)
        self.assertEqual(rep.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", rep.note)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)


class TestKernelMetrics(unittest.TestCase):
    """Regression tests for the bounded kernel-check metrics (v23-10 slice).

    ``SearchReport.kernel_metrics`` carries measurement counters over the
    canonical (ordered + deduplicated) candidate ladder: ``total``,
    ``attempted``, ``skipped_not_attempted``, ``accepted``, ``rejected``,
    ``error`` and ``not_checked``. They are measurements only, never
    proof: kernel-only acceptance, the ``none_within_bound`` label and
    fail-closed behavior are unchanged.

    Invariants under test:
    - with a kernel check: ``total == attempted + skipped_not_attempted``
      and ``attempted == accepted + rejected + error``;
    - without a kernel check: ``total == not_checked`` and all other
      counters are 0 (the budget has no effect without a checker);
    - no candidates generated (refuted / fidelity failure / quantified
      statement): all counters are 0.
    """

    ZERO = {"total": 0, "attempted": 0, "skipped_not_attempted": 0,
            "accepted": 0, "rejected": 0, "error": 0, "not_checked": 0}

    @staticmethod
    def _ladder(n):
        # n candidates with distinct (tactic, detail) pairs so dedup
        # keeps all of them; origin defaults to the rank-0 ladder.
        return [CandidateProof(tactic=f"t{i}", detail=f"d{i}")
                for i in range(n)]

    def assert_invariants(self, rep, has_checker):
        m = rep.kernel_metrics
        if has_checker:
            self.assertEqual(m["total"],
                             m["attempted"] + m["skipped_not_attempted"])
            self.assertEqual(m["attempted"],
                             m["accepted"] + m["rejected"] + m["error"])
            self.assertEqual(m["not_checked"], 0)
        else:
            self.assertEqual(m["total"], m["not_checked"])
            for key in ("attempted", "skipped_not_attempted", "accepted",
                        "rejected", "error"):
                self.assertEqual(m[key], 0)

    def test_metrics_keys_complete(self):
        rep = search_statement("2 + 2 = 4", bound=3)
        self.assertEqual(set(rep.kernel_metrics),
                         {"total", "attempted", "skipped_not_attempted",
                          "accepted", "rejected", "error", "not_checked"})

    def test_no_checker_not_checked_equals_total(self):
        rep = search_statement("2 + 2 = 4", bound=3)
        # decide + omega (closed linear Nat eq step)
        self.assertEqual(rep.kernel_metrics["total"], 2)
        self.assertEqual(rep.kernel_metrics["not_checked"], 2)
        self.assert_invariants(rep, has_checker=False)
        self.assertFalse(rep.formally_verified)

    def test_no_checker_budget_has_no_effect_on_metrics(self):
        # Without an injected kernel check the budget does not skip
        # anything: all candidates are not_checked, none skipped.
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3, candidate_budget=0)
        self.assertEqual(rep.kernel_metrics["total"], 5)
        self.assertEqual(rep.kernel_metrics["not_checked"], 5)
        self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 0)
        self.assert_invariants(rep, has_checker=False)

    def test_accepting_checker_metrics(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertEqual(rep.kernel_metrics["total"], 2)
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["accepted"], 2)
        self.assertEqual(rep.kernel_metrics["rejected"], 0)
        self.assertEqual(rep.kernel_metrics["error"], 0)
        self.assert_invariants(rep, has_checker=True)
        self.assertTrue(rep.formally_verified)

    def test_rejecting_checker_metrics(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject)
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["rejected"], 2)
        self.assertEqual(rep.kernel_metrics["accepted"], 0)
        self.assert_invariants(rep, has_checker=True)
        self.assertFalse(rep.formally_verified)

    def test_timeout_checker_metrics_error_not_rejected(self):
        def timeout_checker(target, result):
            raise subprocess.TimeoutExpired(cmd=["lean"], timeout=1)

        rep = search_statement("2 + 2 = 4", bound=3,
                               kernel_check=timeout_checker)
        # Fail closed: a timeout is an error, counted separately from
        # a clean kernel rejection.
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["error"], 2)
        self.assertEqual(rep.kernel_metrics["rejected"], 0)
        self.assertEqual(rep.kernel_metrics["accepted"], 0)
        self.assert_invariants(rep, has_checker=True)
        self.assertFalse(rep.formally_verified)

    def test_mixed_outcomes_metrics(self):
        # First candidate accepted, second raises: metrics split between
        # accepted and error, invariants still hold.
        def flaky_checker(target, result):
            if result.tactic == "decide":
                return True
            raise RuntimeError("boom")

        rep = search_statement("2 + 2 = 4", bound=3,
                               kernel_check=flaky_checker)
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["accepted"], 1)
        self.assertEqual(rep.kernel_metrics["error"], 1)
        self.assertEqual(rep.kernel_metrics["rejected"], 0)
        self.assert_invariants(rep, has_checker=True)
        self.assertTrue(rep.formally_verified)

    def test_budget_metrics_attempted_and_skipped(self):
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=_reject, candidate_budget=2)
        self.assertEqual(rep.kernel_metrics["total"], 5)
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 3)
        self.assertEqual(rep.kernel_metrics["rejected"], 2)
        self.assert_invariants(rep, has_checker=True)

    def test_budget_zero_metrics_all_skipped(self):
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(5)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=_accept, candidate_budget=0)
        self.assertEqual(rep.kernel_metrics["total"], 5)
        self.assertEqual(rep.kernel_metrics["attempted"], 0)
        self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 5)
        self.assertEqual(rep.kernel_metrics["accepted"], 0)
        self.assert_invariants(rep, has_checker=True)
        # Fail closed: even an accepting checker cannot verify anything.
        self.assertFalse(rep.formally_verified)

    def test_budget_covering_ladder_skips_nothing(self):
        with mock.patch("hcsmath.theorem_search.deterministic_candidates",
                        return_value=self._ladder(3)):
            rep = search_statement("2 ^ 3 = 8", bound=3,
                                   kernel_check=_accept, candidate_budget=3)
        self.assertEqual(rep.kernel_metrics["total"], 3)
        self.assertEqual(rep.kernel_metrics["attempted"], 3)
        self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 0)
        self.assert_invariants(rep, has_checker=True)
        self.assertTrue(rep.formally_verified)

    def test_dedup_metrics_count_canonical_ladder_not_raw_yields(self):
        # The raw ladder yields a duplicate (omega, omega) pair; after
        # ordering + dedup the canonical ladder has 2 candidates, and
        # the metrics count 2, not the raw 3.
        dup = [
            CandidateProof(tactic="omega", detail="omega",
                           origin="closed_linear_nat_eq"),
            CandidateProof(tactic="omega", detail="omega",
                           origin="closed_linear_nat_ineq"),
        ]
        with mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=dup):
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=_accept)
        self.assertEqual(rep.kernel_metrics["total"], 2)  # decide + omega
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(len(rep.candidates), 2)
        self.assert_invariants(rep, has_checker=True)

    def test_refuted_statement_metrics_all_zero(self):
        rep = search_statement("2 + 2 = 5", bound=3, kernel_check=_accept)
        self.assertEqual(rep.kernel_metrics, self.ZERO)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)

    def test_quantified_statement_metrics_all_zero(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5,
                               kernel_check=_accept)
        self.assertEqual(rep.kernel_metrics, self.ZERO)
        self.assertEqual(rep.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", rep.note)
        self.assertFalse(rep.formally_verified)

    def test_fidelity_failure_metrics_all_zero(self):
        bad = FidelityReport(False, "0" * 64, None,
                             ["canonical form differs"], "boom")
        with mock.patch("hcsmath.theorem_search.check_fidelity",
                        return_value=bad):
            rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertEqual(rep.kernel_metrics, self.ZERO)
        self.assertEqual(rep.candidates, [])
        self.assertFalse(rep.formally_verified)

    def test_metrics_with_attempt_log_and_corrupt_jsonl(self):
        # The metrics are computed in-memory from the canonical ladder,
        # never from the JSONL log: corrupt log lines cannot distort
        # them, and the log summary stays consistent with the metrics.
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "attempts.jsonl"
            with mock.patch(
                    "hcsmath.theorem_search.deterministic_candidates",
                    return_value=self._ladder(3)):
                rep = search_statement("2 ^ 3 = 8", bound=3,
                                       kernel_check=_reject,
                                       candidate_budget=1, attempt_log=log)
            with log.open("ab") as f:
                f.write(b"not json at all\n")
                f.write(b"\xff\xfe bad bytes\n")
            # Metrics: bounded_search is not a candidate; the ladder has
            # 3 candidates, 1 attempted (rejected), 2 skipped.
            self.assertEqual(rep.kernel_metrics["total"], 3)
            self.assertEqual(rep.kernel_metrics["attempted"], 1)
            self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 2)
            self.assertEqual(rep.kernel_metrics["rejected"], 1)
            self.assert_invariants(rep, has_checker=True)
            # The log summary sees only real attempts (bounded_search +
            # t0), plus 2 corrupt lines tolerated.
            summary = summarize_attempts(log)
            self.assertEqual(summary["total"], 2)
            self.assertEqual(summary["corrupt_lines"], 2)
            self.assertEqual(summary["by_outcome"], {"goals": 2})

    def test_metrics_dedup_with_budget_interaction(self):
        # Dedup happens before the budget: the duplicate collapses, so
        # the budget applies to the canonical 3-candidate ladder.
        with mock.patch(
                "hcsmath.theorem_search.deterministic_candidates",
                return_value=[CandidateProof("decide", "decide")]), mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=[CandidateProof(
                    "omega", "omega", origin="closed_linear_nat_eq")]), \
                mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_ineq_candidates",
                return_value=[
                    CandidateProof("omega", "omega",
                                   origin="closed_linear_nat_ineq"),
                    CandidateProof("alpha", "a", origin="mystery_step"),
                ]):
            rep = search_statement("2 + 2 = 4", bound=3,
                                   kernel_check=_reject, candidate_budget=2)
        # Canonical ladder: decide, omega(eq), alpha -> 3 total.
        self.assertEqual(rep.kernel_metrics["total"], 3)
        self.assertEqual(rep.kernel_metrics["attempted"], 2)
        self.assertEqual(rep.kernel_metrics["skipped_not_attempted"], 1)
        self.assertEqual(rep.kernel_metrics["rejected"], 2)
        self.assert_invariants(rep, has_checker=True)

    def test_none_within_bound_label_unchanged_with_metrics(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5,
                               kernel_check=_accept, candidate_budget=0)
        self.assertEqual(rep.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", rep.note)
        self.assertEqual(rep.kernel_metrics, self.ZERO)
        self.assertFalse(rep.formally_verified)

    def test_metrics_are_measurements_not_proof(self):
        # Even with accepted candidates, the metrics note stays honest:
        # formally_verified comes only from the kernel check, and the
        # metrics themselves carry no verification semantics.
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertTrue(rep.formally_verified)
        self.assertEqual(rep.kernel_metrics["accepted"], 2)
        # Without a checker the same statement stays unverified even
        # though the ladder is identical.
        rep = search_statement("2 + 2 = 4", bound=3)
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.kernel_metrics["not_checked"], 2)


class TestReportSerialization(unittest.TestCase):
    """Regression tests for the bounded SearchReport export helper
    (``report_to_dict``/``report_from_dict``, schema v1).

    Honesty contract under test: the round-trip preserves the honest
    labels verbatim (``formally_verified`` only via an injected kernel
    check, ``none_within_bound`` is not a proof, metrics are
    measurements), and validation is fail-closed on both sides.
    """

    def _payload(self, **kwargs):
        return report_to_dict(search_statement("2 + 2 = 4", bound=3, **kwargs))

    def test_round_trip_none_within_bound_no_checker(self):
        rep = search_statement("∀ n : Nat, n ≤ n", bound=5)
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        self.assertEqual(restored.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", restored.note)
        self.assertFalse(restored.formally_verified)

    def test_round_trip_kernel_accept(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
        self.assertTrue(rep.formally_verified)
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        self.assertTrue(restored.formally_verified)
        self.assertEqual(restored.kernel_metrics["accepted"], 2)

    def test_round_trip_kernel_reject(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject)
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        self.assertFalse(restored.formally_verified)
        self.assertEqual(restored.kernel_metrics["rejected"], 2)

    def test_round_trip_budget_not_attempted(self):
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_reject,
                               candidate_budget=1)
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        labels = [c["kernel_checked"] for c in restored.candidates]
        self.assertIn("not_attempted", labels)
        self.assertEqual(restored.kernel_metrics["skipped_not_attempted"], 1)

    def test_round_trip_error_outcome(self):
        def crash(target, result):
            raise RuntimeError("boom")
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=crash)
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        # Errored checks are recorded as kernel_checked False but counted
        # under "error", not "rejected" — the round-trip keeps that.
        self.assertEqual(restored.kernel_metrics["error"], 2)
        self.assertEqual(restored.kernel_metrics["rejected"], 0)
        self.assertTrue(all(c["kernel_checked"] is False
                            for c in restored.candidates))

    def test_round_trip_refuted_counterexample(self):
        rep = search_statement("2 + 2 = 5", bound=3)
        self.assertEqual(rep.status, "counterexample_found")
        restored = report_from_dict(report_to_dict(rep))
        self.assertEqual(restored, rep)
        self.assertEqual(restored.counterexample, rep.counterexample)

    def test_to_dict_is_json_safe(self):
        payload = self._payload(kernel_check=_accept)
        restored = report_from_dict(json.loads(json.dumps(payload)))
        self.assertEqual(restored.formally_verified, True)
        self.assertEqual(restored.kernel_metrics["accepted"], 2)

    def test_schema_version_constant(self):
        self.assertEqual(REPORT_SCHEMA_VERSION, 1)
        self.assertEqual(self._payload()["schema"], REPORT_SCHEMA_VERSION)

    def test_from_dict_rejects_non_dict(self):
        for bad in (None, [], "payload", 42):
            with self.assertRaises(ValueError):
                report_from_dict(bad)

    def test_from_dict_rejects_wrong_schema(self):
        for bad_schema in (2, 0, "1", True, None):
            payload = self._payload()
            payload["schema"] = bad_schema
            with self.assertRaises(ValueError):
                report_from_dict(payload)

    def test_from_dict_rejects_wrong_keys(self):
        payload = self._payload()
        del payload["note"]
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["surprise"] = 1
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_from_dict_rejects_bad_record(self):
        payload = self._payload()
        payload["record"] = dict(payload["record"])
        del payload["record"]["parser"]
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["record"] = dict(payload["record"])
        payload["record"]["fidelity_ok"] = "yes"
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["record"] = "not a dict"
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_from_dict_rejects_bad_bound(self):
        for bad_bound in (True, -1, MAX_BOUND + 1, "3", 3.0):
            payload = self._payload()
            payload["bound"] = bad_bound
            with self.assertRaises(ValueError):
                report_from_dict(payload)

    def test_from_dict_rejects_bad_status(self):
        for bad_status in ("proved", "", None, 1):
            payload = self._payload()
            payload["status"] = bad_status
            with self.assertRaises(ValueError):
                report_from_dict(payload)

    def test_from_dict_rejects_bad_metrics_structure(self):
        payload = self._payload()
        payload["kernel_metrics"] = dict(payload["kernel_metrics"])
        del payload["kernel_metrics"]["error"]
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["kernel_metrics"] = dict(payload["kernel_metrics"])
        payload["kernel_metrics"]["total"] = -1
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["kernel_metrics"] = dict(payload["kernel_metrics"])
        payload["kernel_metrics"]["total"] = True
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_from_dict_rejects_metrics_invariant_violation(self):
        # total != attempted + skipped_not_attempted
        payload = self._payload(kernel_check=_reject)
        payload["kernel_metrics"] = dict(payload["kernel_metrics"])
        payload["kernel_metrics"]["total"] += 1
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        # without a checker, not_checked must equal total and the rest 0
        payload = self._payload()
        payload["kernel_metrics"] = dict(payload["kernel_metrics"])
        payload["kernel_metrics"]["accepted"] = 1
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_from_dict_rejects_candidate_label_mismatch(self):
        # candidates length must equal kernel_metrics.total
        payload = self._payload(kernel_check=_reject)
        payload["candidates"] = payload["candidates"][:1]
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        # label counts must match the metrics (accepted vs rejected)
        payload = self._payload(kernel_check=_reject)
        payload["candidates"] = [dict(c) for c in payload["candidates"]]
        payload["candidates"][0]["kernel_checked"] = True
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_from_dict_rejects_bad_kernel_checked_label(self):
        for bad_label in (1, 0, "yes", "not_attempted "):
            payload = self._payload(kernel_check=_reject)
            payload["candidates"] = [dict(c) for c in payload["candidates"]]
            payload["candidates"][0]["kernel_checked"] = bad_label
            with self.assertRaises(ValueError):
                report_from_dict(payload)

    def test_from_dict_rejects_bad_scalar_fields(self):
        payload = self._payload()
        payload["formally_verified"] = "true"
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["attempts_logged"] = -1
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["warned"] = 1
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["warning"] = 42
        with self.assertRaises(ValueError):
            report_from_dict(payload)
        payload = self._payload()
        payload["counterexample"] = "not a dict"
        with self.assertRaises(ValueError):
            report_from_dict(payload)

    def test_to_dict_rejects_malformed_report(self):
        # A hand-built report with uninitialised kernel_metrics violates
        # the schema invariants; to_dict fails closed instead of emitting
        # a payload from_dict would reject.
        rep = SearchReport(
            record=record_statement("2 + 2 = 4"),
            bound=3,
            status="none_within_bound",
            counterexample=None,
            warned=False,
            warning=None,
        )
        with self.assertRaises(ValueError):
            report_to_dict(rep)
        with self.assertRaises(ValueError):
            report_to_dict({"not": "a SearchReport"})

    def test_honest_labels_survive_json_round_trip(self):
        rep = search_statement("2 + 2 = 4", bound=5)
        self.assertEqual(rep.status, "none_within_bound")
        restored = report_from_dict(json.loads(json.dumps(
            report_to_dict(rep))))
        self.assertEqual(restored.status, "none_within_bound")
        self.assertIn("none_within_bound is not a proof", restored.note)
        self.assertFalse(restored.formally_verified)
        self.assertEqual(restored.kernel_metrics["not_checked"], 2)


class TestCandidateLadderIntrospection(unittest.TestCase):
    """Regression tests for the candidate-ladder introspection helper
    (``candidate_ladder``, hardening slice).

    The helper lists the canonical (ordered + deduplicated) candidate
    ladder of a statement — origins, ladder ranks, tactics and details —
    WITHOUT executing any kernel check and WITHOUT running the bounded
    counterexample search. It is pure introspection: no candidate is
    checked, accepted or rejected through it, and acceptance remains
    exclusively through the injected Lean kernel check in
    ``search_statement``. Kernel-only acceptance, the
    ``none_within_bound`` label and fail-closed behavior are unchanged.
    """

    def test_closed_linear_nat_eq_ladder(self):
        ladder = candidate_ladder("2 + 2 = 4")
        self.assertEqual(ladder, [
            {"rank": 0, "origin": "deterministic_ladder",
             "tactic": "decide", "detail": "decide"},
            {"rank": 1, "origin": "closed_linear_nat_eq",
             "tactic": "omega", "detail": "omega"},
        ])

    def test_closed_linear_nat_ineq_ladder(self):
        ladder = candidate_ladder("2 + 2 ≤ 4")
        self.assertEqual([c["tactic"] for c in ladder], ["decide", "omega"])
        self.assertEqual(ladder[0]["rank"], 0)
        self.assertEqual(ladder[1]["origin"], "closed_linear_nat_ineq")
        self.assertEqual(ladder[1]["rank"], 2)

    def test_quantified_statement_empty_ladder(self):
        self.assertEqual(candidate_ladder("∀ n : Nat, n ≤ n"), [])

    def test_non_linear_statement_only_decide(self):
        # 2 ^ 3 = 8 is not linear Presburger arithmetic: only decide.
        ladder = candidate_ladder("2 ^ 3 = 8")
        self.assertEqual(len(ladder), 1)
        self.assertEqual(ladder[0]["tactic"], "decide")

    def test_refuted_statement_still_lists_syntactic_ladder(self):
        # Introspection is syntactic: it does not run the bounded
        # counterexample search, so a refuted statement still lists the
        # ladder its syntax generates. Refutation within a bound is
        # search_statement's job, not this helper's.
        ladder = candidate_ladder("2 + 2 = 5")
        self.assertEqual([c["tactic"] for c in ladder], ["decide", "omega"])

    def test_entries_have_exact_keys(self):
        for entry in candidate_ladder("2 + 2 = 4"):
            self.assertEqual(set(entry), {"rank", "origin", "tactic",
                                          "detail"})

    def test_matches_search_statement_canonical_ladder(self):
        # The introspected ladder is exactly the ladder search_statement
        # orders and deduplicates (before the candidate budget applies).
        rep = search_statement("2 + 2 = 4", bound=3)
        self.assertEqual(
            [(c["origin"], c["tactic"], c["detail"])
             for c in rep.candidates],
            [(c["origin"], c["tactic"], c["detail"])
             for c in candidate_ladder("2 + 2 = 4")])

    def test_no_kernel_check_parameter(self):
        # Fail closed by construction: the helper has no kernel_check
        # parameter at all, so nothing can be checked, accepted or
        # rejected through it.
        import inspect
        params = inspect.signature(candidate_ladder).parameters
        self.assertNotIn("kernel_check", params)

    def test_does_not_run_bounded_search_or_fidelity(self):
        # Pure introspection: neither the bounded counterexample search
        # nor the fidelity check runs inside the helper.
        with mock.patch("hcsmath.theorem_search.search_counterexample",
                        side_effect=AssertionError("must not run")), \
                mock.patch("hcsmath.theorem_search.check_fidelity",
                           side_effect=AssertionError("must not run")):
            ladder = candidate_ladder("2 + 2 = 4")
        self.assertEqual(len(ladder), 2)

    def test_dedup_applied_in_introspection(self):
        # The duplicate (omega, omega) pair collapses exactly as in
        # search_statement; the lower-ranked origin wins.
        dup = [
            CandidateProof("omega", "omega",
                           origin="closed_linear_nat_ineq"),
            CandidateProof("omega", "omega",
                           origin="closed_linear_nat_eq"),
        ]
        with mock.patch(
                "hcsmath.theorem_search.closed_linear_nat_eq_candidates",
                return_value=dup):
            ladder = candidate_ladder("2 + 2 = 4")
        self.assertEqual([c["tactic"] for c in ladder], ["decide", "omega"])
        self.assertEqual(ladder[1]["origin"], "closed_linear_nat_eq")

    def test_unknown_origin_rank_falls_back(self):
        # Fail closed: an unknown origin gets the fallback rank (99) and
        # can never jump ahead of a known ladder step.
        with mock.patch(
                "hcsmath.theorem_search.deterministic_candidates",
                return_value=[CandidateProof("alpha", "a",
                                             origin="mystery_step")]):
            ladder = candidate_ladder("2 ^ 3 = 8")
        self.assertEqual(ladder[0]["rank"], 99)
        self.assertEqual(ladder[0]["origin"], "mystery_step")

    def test_unknown_parser_rejected(self):
        with self.assertRaises(ValueError):
            candidate_ladder("2 + 2 = 4", parser="llm")

    def test_empty_text_rejected(self):
        with self.assertRaises(ValueError):
            candidate_ladder("   ")

    def test_natural_language_parser(self):
        ladder = candidate_ladder("for all natural n, n ≤ n",
                                  parser="natural_language")
        self.assertEqual(ladder, [])  # quantified: no decidable candidates


class TestAppendReportLog(unittest.TestCase):
    """Regression tests for the append-only JSONL report writer
    (``append_report_log``, hardening slice).

    The helper persists a ``SearchReport`` as one schema-v1 JSONL line in
    an append-only log: existing content is never truncated or
    overwritten, each line is exactly what ``report_from_dict`` accepts,
    and honest labels (``formally_verified`` only via an injected kernel
    check, ``none_within_bound`` is not a proof, metrics are measurements)
    are preserved verbatim. Validation is fail-closed: an invalid report
    is rejected before anything is written.
    """

    def test_appends_one_report_creates_file(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3)
            receipt = append_report_log(rep, log)
            self.assertTrue(log.exists())
            self.assertTrue(receipt["appended"])
            self.assertEqual(receipt["schema"], REPORT_SCHEMA_VERSION)
            self.assertEqual(receipt["report_log"], str(log))
            self.assertEqual(receipt["status"], rep.status)
            self.assertEqual(receipt["formally_verified"],
                             rep.formally_verified)
            self.assertEqual(receipt["proposition_hash"],
                             rep.record.proposition_hash)
            self.assertIn("never overwritten", receipt["note"])
            self.assertIn("not a proof", receipt["note"])

    def test_appends_multiple_reports_never_overwrites(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep1 = search_statement("2 + 2 = 4", bound=3)
            rep2 = search_statement("2 + 2 ≤ 4", bound=3)
            rep3 = search_statement("∀ n : Nat, n ≤ n", bound=5)
            append_report_log(rep1, log)
            append_report_log(rep2, log)
            append_report_log(rep3, log)
            lines = log.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 3)  # all three appended, none lost
            payloads = [json.loads(line) for line in lines]
            self.assertEqual([p["record"]["source_text"] for p in payloads],
                             ["2 + 2 = 4", "2 + 2 ≤ 4", "∀ n : Nat, n ≤ n"])

    def test_existing_content_preserved(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            log.write_text('{"pre": "existing"}\n', encoding="utf-8")
            rep = search_statement("2 + 2 = 4", bound=3)
            append_report_log(rep, log)
            lines = log.read_text(encoding="utf-8").splitlines()
            self.assertEqual(len(lines), 2)
            self.assertEqual(json.loads(lines[0]), {"pre": "existing"})
            self.assertEqual(json.loads(lines[1])["schema"],
                             REPORT_SCHEMA_VERSION)

    def test_each_line_is_schema_v1_payload(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
            append_report_log(rep, log)
            payload = json.loads(log.read_text(encoding="utf-8").strip())
            self.assertEqual(payload["schema"], REPORT_SCHEMA_VERSION)
            self.assertEqual(set(payload), {
                "schema", "record", "bound", "status", "counterexample",
                "warned", "warning", "candidates", "formally_verified",
                "attempts_logged", "note", "kernel_metrics"})

    def test_each_line_restores_via_report_from_dict(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
            append_report_log(rep, log)
            payload = json.loads(log.read_text(encoding="utf-8").strip())
            restored = report_from_dict(payload)
            self.assertEqual(restored, rep)
            self.assertTrue(restored.formally_verified)

    def test_round_trip_preserves_honest_labels(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("∀ n : Nat, n ≤ n", bound=5)
            append_report_log(rep, log)
            payload = json.loads(log.read_text(encoding="utf-8").strip())
            self.assertEqual(payload["status"], "none_within_bound")
            self.assertIn("none_within_bound is not a proof",
                          payload["note"])
            self.assertFalse(payload["formally_verified"])
            restored = report_from_dict(payload)
            self.assertEqual(restored.status, "none_within_bound")
            self.assertFalse(restored.formally_verified)

    def test_kernel_accepted_report_logged_honestly(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3, kernel_check=_accept)
            self.assertTrue(rep.formally_verified)
            append_report_log(rep, log)
            payload = json.loads(log.read_text(encoding="utf-8").strip())
            self.assertTrue(payload["formally_verified"])
            self.assertEqual(payload["kernel_metrics"]["accepted"], 2)

    def test_malformed_report_fails_closed_no_write(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            # Hand-built report with uninitialised kernel_metrics violates
            # the schema invariants; append must fail closed before writing.
            bad = SearchReport(
                record=record_statement("2 + 2 = 4"),
                bound=3,
                status="none_within_bound",
                counterexample=None,
                warned=False,
                warning=None,
            )
            with self.assertRaises(ValueError):
                append_report_log(bad, log)
            self.assertFalse(log.exists())  # nothing was written

    def test_malformed_report_preserves_existing_log(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3)
            append_report_log(rep, log)
            before = log.read_text(encoding="utf-8")
            bad = SearchReport(
                record=record_statement("2 + 2 = 4"),
                bound=3,
                status="none_within_bound",
                counterexample=None,
                warned=False,
                warning=None,
            )
            with self.assertRaises(ValueError):
                append_report_log(bad, log)
            self.assertEqual(log.read_text(encoding="utf-8"), before)

    def test_parent_directory_created(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "nested" / "dir" / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3)
            append_report_log(rep, log)
            self.assertTrue(log.exists())

    def test_log_is_pure_jsonl(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            for text in ("2 + 2 = 4", "2 + 2 ≤ 4", "∀ n : Nat, n ≤ n"):
                append_report_log(search_statement(text, bound=3), log)
            content = log.read_text(encoding="utf-8")
            self.assertTrue(content.endswith("\n"))
            for line in content.splitlines():
                json.loads(line)  # each line is valid JSON, no exceptions

    def test_receipt_note_honesty_contract(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            rep = search_statement("2 + 2 = 4", bound=3)
            receipt = append_report_log(rep, log)
            self.assertIn("kernel check", receipt["note"])
            self.assertIn("not a proof", receipt["note"])
            self.assertIn("measurements only", receipt["note"])

    def test_non_searchreport_rejected(self):
        with tempfile.TemporaryDirectory() as td:
            log = Path(td) / "reports.jsonl"
            with self.assertRaises(ValueError):
                append_report_log({"not": "a report"}, log)
            self.assertFalse(log.exists())


@unittest.skipUnless(HAVE_LEAN, "lean binary not on PATH")
class TestRealLeanKernel(unittest.TestCase):
    def test_decide_candidate_accepted_by_real_kernel(self):
        checker = make_lean_checker(timeout_s=120)
        rep = search_statement("2 + 2 = 4", bound=3, kernel_check=checker)
        self.assertTrue(rep.formally_verified)
        self.assertEqual(rep.candidates[0]["kernel_checked"], True)

    def test_false_statement_never_verified(self):
        checker = make_lean_checker(timeout_s=120)
        rep = search_statement("2 + 2 = 5", bound=3, kernel_check=checker)
        self.assertFalse(rep.formally_verified)
        self.assertEqual(rep.status, "counterexample_found")


if __name__ == "__main__":
    unittest.main()
