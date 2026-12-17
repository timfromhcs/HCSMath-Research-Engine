# HUNT15 + RE-AUDIT13 — Lead Runner/Auditor receipt (2026-12-17)

Base: Helper branches `agent/helper-hunt-round15-1258` (7a6ac4d) and
`agent/helper-reaudit13-1258` (c3f2a1b), merged into Lead branch.
Files: HUNT_ROUND15_HELPER_2026-12-16.md, RE_AUDIT_ROUND13_HELPER_2026-12-16.md.
Nothing here is a proof; `formally_verified` stays false for all hunt targets.

## Hunt round 15 — Runner execution (Lead PC, bound 50, fidelity_ok=true all)

| # | Shape | Runner result | Warning | Verdict |
|---|-------|---------------|---------|---------|
| 1 | `(¬∀n,n≤50)∧¬(∃k,k=100)` | counterexample_found `{}` checked 1 | F-H9/F-H10 \| F-H11 | A12-4 cross-family confirmed |
| 2 | `(∃k,k=100)∨¬(∃k,k=100)` | none_within_bound checked 1 | F-H8 \| F-H11 (A13-2 fix; helper predicted F-H11 only under old code) | both polarities now named |
| 3 | target1 ∧ `∀m,∃j,j=m+100` | counterexample_found `{}` checked 1 | F-H7 \| F-H9/F-H10 \| F-H11 | maximal join confirmed |
| 4 | `(∃k,k=100)∧¬(∃k,k=100)` | counterexample_found `{}` checked 1 | F-H8 \| F-H11 (was F-H11 only) | A13-2 residue closed |
| 5 | Fermat never prime | counterexample_found `{"n":0}` checked 1 | none | control clean, attempt closed path |
| 6 | triangular identity | none_within_bound checked 51 | none | control clean; bounded absence only |

Proposition hashes (Runner): t1 77d67b57…, t2 0d37502b…, t3 48be02a3…,
t4 049fbeb9…, t5 711ee1a1…, t6 2dd36384…. Attempts appended to hunt log.

## Re-audit 13 findings — Lead dispositions

- **A13-1 (medium) FIXED**: `end` suffix match must be the stack-top
  suffix and kind-consistent (multi-part = ns components); unmatched
  `end` raises ValueError (fail closed) instead of silently popping
  intervening scopes. Corpus freeze inventory still matches (tested).
- **A13-2 (low) FIXED**: `_exists_without_forall` returns the polarity
  frozenset; F-H8 and F-H11 appended independently. Hunt15 target 4
  re-run names both.
- **A13-3 (low) FIXED**: `_proof_terminator` tracks `⟨⟩` depth.
- **A13-4 (low) FIXED**: regression tests for end Foo.Bar, phantom
  theorem/end in string literals, literal-space hash sensitivity,
  joined multi-family warnings, both-polarities exists.

## Tests (Lead, PYTHONPATH=src)

- `tests.test_counterexample` + `test_extractor_end_suffix_and_string_literal`: 7 OK.
- `tests.test_self_audit` (incl. corpus freeze + own audit): OK under A13-1.
- Full suite + self-audit + CI: see branch CI run on this commit.

Web mirror `web/py/hcsmath/counterexample.py` synced byte-identical.

Made with love by HCSMEDIA and TimFromHCS.
