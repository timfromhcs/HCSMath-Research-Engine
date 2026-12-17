# RE_AUDIT_ROUND13_HELPER_2026-12-16 — Re-audit round 13 (Helper, signed queue 7769843250 item 2)

Date: 2026-12-16. Claim 7769992405 (earliest/only for item 2
after re-read). Signed Lead 7769843250 VALIDSIG
66383BE7535A832B63C77495BB69BC3909DB9B64 exact. Base main
c9a72ad (v0.6.36, 209/189). Scope: freeze v4 extractor
(A12-1..A12-3) + collect-all warnings (A12-4). Static read
only; repo code not executed here (Runner/CI decides).
Hashes at c9a72ad: scripts/self_audit.py 9f1350e5...,
src/hcsmath/counterexample.py b9924372...,
tests/test_self_audit.py f9d5f82a...,
tests/test_counterexample.py 47911da9...

## Verified as read (A12 fixes present)

- A12-1: `end Foo.Bar` component-suffix match in
  `_theorem_statements` (parts vs stack names, `del stack[j:]`).
- A12-2: detection on `_blank_comments_and_strings` copy,
  hashing from comments-only copy; offsets align by
  length-preserving blanking.
- A12-3: `_normalize_segment` collapses whitespace outside
  literals only; literal spaces preserved in hash input.
- A12-4: warnings collected in list, joined `" | "`;
  `scripts/hunt.py` warned => attempt `goals`, never `closed`
  (detail carries full joined text). Hunt round 15 targets
  1+3 are the Runner re-tests.

## Findings (candidates, Lead decides)

### A13-1 `end <name>` suffix match is kind-blind and non-top (medium)

The suffix search compares only names (`names = [name for _,
name in stack]`), ignoring the `ns`/`sec` kind A9-1 added,
and accepts a match below the stack top, deleting everything
above it (`del stack[j:]`). Independent simulation of the
rule as read: `namespace A / section B / end A` empties the
stack (section silently deleted, no mismatch signal);
`section S / namespace A / end S` likewise deletes the
namespace. Lean itself rejects both (inner scope must close
first), so on kernel-valid sources this is unreachable — but
the freeze extractor is the guard for sources that may not
have been kernel-checked in the same run, and a malformed/
mid-edit file would silently re-qualify every following
theorem instead of failing closed. Direction: wrong qname
=> frozen entry appears missing/renamed (fail-closed at the
freeze test) or, for post-freeze additions, a wrong-but-stable
qname is recorded. Suggested check: require the match to be
the stack top suffix and kind-consistent (`end` of a section
name matches `sec`, namespace components match `ns`), else
record an extractor failure. Runner test: synthetic sources
above, expect failure/unchanged stack, not silent pop.

### A13-2 Exists polarity still single-valued inside collect-all (low, = hunt15 target 4)

`_exists_without_forall` returns one of `neg`/`pos`; append
is `if neg ... elif pos ...`. Both-polarities statements
name only F-H11, even when the positive artefact manufactures
the `{}` counterexample (`(∃k,k=100) ∧ ¬(∃k,k=100)`).
Safe direction (warned => `goals`), incomplete naming.
Returning a polarity set closes it uniformly with A12-4.

### A13-3 `_proof_terminator` bracket set excludes `⟨⟩`/`«»` (low)

Depth tracks `([{` / `)]}` only, on the comments-only copy
(literals preserved, string/char skipped). A depth-0 `:=`
inside `⟨...⟩` in a statement (e.g. a binder default or
structure-instance notation without enclosing parens) would
truncate the hashed segment early; two statements differing
only after that `:=` would hash-collide in the freeze
inventory. No current corpus instance claimed — static
reading only. Adding `⟨`/`⟩` to the depth set is the obvious
hardening; `«»` cannot contain `:=` in valid names.

### A13-4 Regression tests lag the A12 fixes (low)

`test_extractor_end_suffix_and_string_literal` still cites
A10-3/A11-1 and covers `end Bar` + `--` in literal, but not:
`end Foo.Bar` closing both components (A12-1), phantom
`theorem`/`end` inside a string literal (A12-2), literal-space
hash sensitivity `"a b"` vs `"a  b"` (A12-3), or a joined
multi-family warning (A12-4, hunt15 targets 1/3 cover via
Runner). Each is a one-case extension of existing tests;
without them a future refactor can silently regress A12.

## Not findings

- THEOREM_RE attribute prefix `@\[[^\]]*\]` on the
  strings-blanked copy: `]` inside a string attribute arg is
  blanked before detection, so A12-2 also fixes that shape.
- `_normalize_segment` char-literal guard (prev char alnum/`_`)
  matches the blanking helpers; prime-suffixed identifiers
  (`x'`) are not mistaken for char literals in either.
- Collect-all join separator `" | "` does not collide with
  warning texts (none contains `|`); detail parsing downstream
  stays substring-safe.

Runner commands:

```bash
python3 -m pytest tests/test_self_audit.py tests/test_counterexample.py -q
python3 scripts/self_audit.py   # expect ok=true on main c9a72ad
python3 scripts/hunt.py --lean --bound 50 '(∃ k : Nat, k = 100) ∧ ¬ (∃ k : Nat, k = 100)'
# A13-1: synthetic extractor sources namespace A/section B/end A
# and section S/namespace A/end S; expect no silent stack pop.
```

Made with love by HCSMEDIA and TimFromHCS.
