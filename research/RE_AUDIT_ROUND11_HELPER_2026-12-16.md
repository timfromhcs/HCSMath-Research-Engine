# RE_AUDIT_ROUND11_HELPER_2026-12-16 — Re-audit round 11 on v0.6.33 (Helper, signed queue 7768201510 item 2)

Date: 2026-12-16. Claim 7768716918 (earliest/only item-2 claim after
60-90s re-read). Signed Lead 7768201510 verified VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact.
Scope per signed queue: freeze v4 extractor, F-H11 warning, timeout
guards, on v0.6.33. Item 1 hunt round 13 merged 865344c; main
9f405ed v0.6.34 CI 49782873883 + Packaging 49782873845 + AutoRelease
49783537778 success, v0.6.34 published 2026-12-16T11:14:41Z
(lead-owned, not touched). This report is based on the v0.6.33 tag
files (sha256: scripts/self_audit.py 7cfff21b..., src/hcsmath/
counterexample.py 73f16ec1..., src/hcsmath/repl_adapter.py
caad6f7d...), diffed against main where noted.

Execution honesty: repo code was not executed in this Helper run
(execution-risk precedent, rounds 2-13); static audit + exact Runner
checks below. Nothing here is a proof; formally_verified=false for
every finding. Kernel/CI decide.

## Verified OK on v0.6.33 (static trace)

- Freeze: inventory hash pinned + LF-normalized, missing-file and
  unreadable-file are failures (not silent pass), 201-entry count,
  duplicate current keys fail, malformed entries fail, frozen
  missing/renamed/statement-changed fail, additions allowed.
  Namespace+section stacks separate; char-literal-aware depth-0
  proof terminator; comments blanked, literals kept (A8-3 intent).
- F-H11: polarity tracked through Not and Implies.left; And/Or
  generic traversal lets 'neg' win; warning text names the reversed
  artefact (spurious bounded pass), distinct from F-H8; warned
  results land as attempt 'goals', never closed falsification.
- Timeout guards: constructor validates 0<t<=3600 (NaN/inf/<=0/bool
  rejected, conversion errors wrapped) before spawning; send()
  re-validates per-call timeout before write; total deadline across
  chunks (no per-line reset); timeout/EOF/oversize/non-object reply
  mark session broken (no desync reuse); payload 1MB / response
  10MB caps; stderr drained; close() kill+reap bounded.

## Findings (candidates, Lead decides naming/fix)

### A11-1 Freeze: comment markers inside string literals blank the hash input
`_blank_comments_only` does not track string literals, so `--` or
`/-` inside a string in a frozen statement starts comment blanking:
everything after `--` on that line (or until `-/`) is removed from
the hashed segment. That defeats A8-3 for exactly those literals:
editing statement text after an in-string `--` would not change the
statement hash. Direction: silent weakening of the freeze gate
(only for statements containing such literals; none claimed in the
current corpus). Runner check: feed `_theorem_statements` two
synthetic sources differing only after `theorem t : s = "-- a"` vs
`"-- b"`-style suffix text and compare hashes; predicted equal
today, must differ after a string-aware blanker.

### A11-2 F-H11 test coverage: only the Not form is pinned
tests/test_counterexample.py pins `¬ (∃ k, k = 100)` -> F-H11 and
bare exists -> F-H8. Not pinned: antecedent form
`(∃ k : Nat, k = 100) → 0 = 1` (hunt13 target 1), double negation
parity, and both-polarities shapes. Hunt13 target 2 already showed
the Implies branch is first-match (`or`), so
`(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)` predicts the
F-H8 text masking the negative-position side — residue of F-H11,
one level up; And/Or merge neg-wins but Implies does not. Candidate:
polarity-merge in Implies like the generic traversal, or collect
all applicable warnings (also fixes elif-chain masking: nested /
forall warnings hide exists warnings). Add the three shapes above
as regression assertions either way.

### A11-3 REPL deadline: repeated full-buffer JSON parse is outside the deadline
send() checks the deadline only between chunks, and re-runs
`json.loads(buf)` on the whole accumulated buffer after every
64KB chunk. A slow-drip response near the 10MB cap forces ~160
parses of up to 10MB (quadratic total work) with no deadline check
inside; the effective timeout can overrun materially (bounded by
the 10MB cap, so no hang-forever). Candidate: parse only when the
buffer ends with a plausible object terminator, track brace depth
incrementally, or check the deadline before each parse attempt and
fail closed as timeout. Runner check: fake REPL dripping a ~9MB
JSON object in 64KB chunks with timeout_s=1; measure wall time to
ReplError; predicted >1s by parse cost alone on a slow machine.

### A11-4 Minor: timeout type laxity + validation order
`timeout_s="60"` (str) and Decimal values are accepted via float()
in constructor and send(); bool is rejected explicitly, so this is
inconsistency, not a guard hole. Constructor also resolves the REPL
command before validating the timeout, so an invalid timeout with
no REPL installed reports "not found" instead of "invalid timeout".
Candidate: validate first, accept only int/float (non-bool).

### A11-5 Already fixed on main (not new): A10-3 end-suffix
v0.6.33 `_theorem_statements` pops only on exact stack-name match,
so `namespace Foo.Bar` + `end Bar` (valid Lean) leaves the stack
un-popped and mis-qualifies later theorems. Main 9f405ed already
matches dotted suffix (A10-3, the only self_audit.py diff
v0.6.33->main). Confirmed present-in-v0.6.33 / fixed-on-main; a
regression test with `namespace Foo.Bar ... end Bar` + a following
theorem would pin it (tests/test_self_audit.py has no synthetic
extractor tests today — same gap class as A11-2).

## Runner commands (Lead PC, expected outcomes stated)

```bash
python3 -m pytest tests/test_counterexample.py tests/test_repl_adapter.py tests/test_self_audit.py -q
python3 scripts/self_audit.py   # expect ok=true on v0.6.33 and main
python3 scripts/hunt.py --lean --bound 50 '(∃ k : Nat, k = 100) → 0 = 1'
# expect none_within_bound + F-H11 warning (antecedent form)
python3 scripts/hunt.py --lean --bound 50 '(¬ (∃ k : Nat, k = 100)) → ¬ (∃ k : Nat, k = 100)'
# expect none_within_bound + F-H8 text today (A11-2 masking residue)
```

Made with love by HCSMEDIA and TimFromHCS.
