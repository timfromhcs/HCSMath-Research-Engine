# Q-V20-12 — Cherry-pick inspection receipt (2026-12-26)

Source inventory: `research/BRANCH_DISPOSITION_V19.md` (2026-12-25)
"Cherry-pick candidates" table. Method: read-only `git diff
origin/main...<branch>` / `git show` against `origin/main` = `6a8aa0f`
(Wave 2 tokens); no branch was merged, rewritten, or deleted in this
slice. Each candidate gets an explicit adopt / re-evaluate /
superseded verdict.

## 1. `origin/agent/lead-v10-20day-draft` (32 ahead / 303 behind)

- Already inspected 2026-12-25 (STATUS.md entry "Q-V20-12
  side-finding"): docs-only drafts (STATUS addenda, V10 plan edits,
  SHWTY queue draft).
- Verdict: **archive-as-ref, no cherry-pick** (recorded earlier; no
  new content on re-check).

## 2. `origin/shwty2/p06-collatz-affine` / `-rebased`

- `-rebased` tip `de3e965` adds `lean/HCSMath/CollatzAffine.lean`
  (113 lines, 8 theorems: `halfStep_of_even`, `halfStep_of_odd`,
  `halfStep_pos`, `iter_pos`, `parityPrefix_length`,
  `halfStep_shift_pow`, `iter_affine_shift`, `iter_27_example`) plus
  the `import HCSMath.CollatzAffine` line in `lean/HCSMath.lean`.
  Original branch adds the same file plus a fidelity record
  (`research/P06_collatz_affine_record.md`) and stale web count edits.
- Compatibility check: every symbol it depends on (`halfStep`,
  `parityPrefix`, `halfStep_shift`) exists on main in
  `lean/HCSMath/CollatzPrefix.lean`; no `sorry`/`admit`/`axiom`
  occurrences; header carries explicit scope honesty (no termination
  or descent claim; Collatz remains open).
- Local kernel check: **not run in this inspection** — the inspection
  worktree has no materialized `lean/.lake` oleans
  (`CollatzPrefix.olean` absent locally, `lake env lean` on the
  extracted file fails with "object file ... does not exist"). CI
  would be the first kernel evidence.
- Verdict: **adopt via SHWTY protocol/PR** (prefer `-rebased`, which
  is the clean 2-file diff; drop the stale web count edits from the
  original branch). No cherry-pick in this docs slice; requires a
  Lean build + `axiom_sweep` + freeze re-hash slice.

## 3. `origin/agent/lead-hunt26-fh31` (2 ahead / 308 behind)

Two commits: F-H31 (`repl_search` work-parameter clamps in
`src/hcsmath/search.py`) and F-H36/F-H37 (translator round-trips).

- **F-H31 clamps**: main's `src/hcsmath/registry.py` already declares
  schema bounds for `repl_search` (`max_depth` 1..2, `budget` 1..256,
  `timeout_s` ≤600, `ladder` `maxItems`), enforced by the shared
  schema validator before dispatch (`tests/test_tool_schema.py`).
  The branch's clamps live inside `tactic_search()` itself, so direct
  Python callers bypassing the registry are still unguarded on main —
  defense-in-depth gap only, not an API defect.
- **F-H36/F-H37 translator**: main's translator has since been
  reworked (F-H652 parenthesis-aware NL connectives + `is prime`/
  `is powerful` generation, F-H653 identifier checks), which
  supersedes the branch's NL/Latex-generation hunks. Two residual
  hunks were reproduced on main (`6a8aa0f`) during this inspection and
  are worth a dedicated small slice: (a) LaTeX exponent braces —
  `to_latex(parse_lean("forall n : Nat, n ^ 10 = n ^ 10"))` emits
  `n^10 = n^10` instead of `n^{10}`; (b) bracket-free chain —
  `parse_natural_language("not " * 1000 + "n = n")` raises an uncaught
  `RecursionError` on main (the post-parse depth cap only runs after
  the recursion). Both are small, testable translator fixes.
- Verdict: **do not merge wholesale**; re-evaluate the two residual
  hunks in an own tested translator slice (with negative tests) and
  treat F-H31 as optional defense-in-depth inside `tactic_search`.

## 4. `origin/rec109` / `origin/rec110` (1 and 4 ahead)

- Both only touch `.github/workflows/ci.yml` + `STATUS.md`: raise the
  Lean job/step timeout to 60 min, restrict leanchecker replay to
  core modules, and remove an invalid `lake build -j 1`.
- Main's current `ci.yml` already has the superseding design:
  85-minute job cap with step budgets, 45-minute sequential corpus
  build (`LEAN_NUM_THREADS=1`), and core-only leanchecker replay with
  the heavy-module segfault rationale in comments.
- Verdict: **superseded, no cherry-pick**.

## 5. `codex/v17-q32-port-fallback` (10 ahead / 219 behind, local + remote)

- This is the V17 stacked branch (Q-V17-14/20/21/22/28/29/30/31/32/33/34).
  Every one of those rows is marked done on main via independent
  implementations (V17 plan §8; main has `MAX_RESPONSE_BYTES` +
  pagination, `B` ruff rules, observatory streaming, CDN trust note,
  port fallback, SOURCE_DATE_EPOCH, etc.).
- Verdict: **superseded, archive-as-ref**; no cherry-pick, branch may
  be deleted in a later cleanup slice.

## Summary

| Candidate | Verdict |
|---|---|
| `lead-v10-20day-draft` | archive-as-ref (docs drafts) |
| `shwty2/p06-collatz-affine-rebased` | adopt via SHWTY PR (Lean slice) |
| `agent/lead-hunt26-fh31` | no wholesale merge; 2 residual translator hunks re-evaluate |
| `rec109` / `rec110` | superseded by current ci.yml |
| `codex/v17-q32-port-fallback` | superseded by main's V17 slices |

No branch was modified or deleted; all evidence is read-only against
`origin/main` `6a8aa0f`.
