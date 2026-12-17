# HUNT19 + RE-AUDIT17 + DELTA D43 — Lead dispositions (2026-12-17)

Sources: hunt19 report 7793452177, delta v0.6.43 report 7793383948,
re-audit17 report 7793701744 (all signed, VALIDSIG verified).
Nothing here is a proof.

## Hunt19 Runner (bound 10)
All predictions confirmed except hunt18-t2 wording (already corrected
in hunt19 itself: bounded witness n=0 makes status genuinely
none_within_bound; warnings complete). F-H13 holds through
forall/double-exists/shadowing/Or, off under outer negation.
F-H14 short-circuit/guard shapes clean (exit 0, warning null).

## F-H15 fixes (hunt19 s4/e1/e2)
- e1: Sum-cap message no longer interpolates the exact term count
  (2^100000 bound previously blew the int->str digit limit inside
  the message and mistagged as parse_error). Now exit 3.
- e2: BinOp ^ capped by estimated result bit-length
  (EvaluationLimitError). `9^9^9=1` previously hung >15s (Runner
  timeout-confirmed); now exit 3 instantly.
- s4: search_counterexample catches EvaluationLimitError and returns
  status=evaluation_limit with warning + checked preserved;
  hunt.py payload carries bound_coupling_warning/checked, exit 3.

## Re-audit17 (A17-1..A17-5) fixes
- A17-1: URL hostname required (https://@, https://:443 rejected),
  strict YYYY-MM-DD only, SorryDB negative line dropped.
- A17-2: campaign split counters closed_bounded/closed_other;
  tolerant reader requires identity fields; append validates
  non-empty hash/tactic/outcome and record type.
- A17-3: per-line UTF-8 decode (valid records around a bad byte
  survive); OSError on read = corrupt log, not crash.
- A17-4: duplicate current key keeps first hash (failure recorded).
- A17-5: pipeline handlers degrade on malformed ctx (goals +
  fidelity_mismatch label); DB refutation vs attempt logging
  independence is by design (status decided in COUNTEREXAMPLE stage).

## Follow-up (same slice, A17-4 unreadable source)

- A17-4 residual: the freeze scan now reads each Lean file explicitly
  (`_scan_current_theorems`); unreadable/undecodable files record an
  explicit "unreadable Lean source for freeze scan" failure instead of
  surfacing as frozen-missing. Duplicate key still keeps the first hash.
  Regression test: `test_freeze_scan_unreadable_and_duplicate_keys`.

## Delta D43 fixes
- D43-1: STATUS top checkpoint advanced (v0.6.44, receipts #12-#18).
- D43-2: CHANGELOG v0.6.41/42/43 assets/receipt lines + counts.
- D43-3: README CI line extended through v0.6.44.

Made with love by HCSMEDIA and TimFromHCS.
