# FAILED_APPROACHES.md

Every failed or abandoned approach gets an entry here — failures are
data, and re-trying a known dead end without new information is waste.
This file is for HCSMath approaches only.

## Entries

### 2026-12-23 — Q-V17-52 Erdős–Szekeres: Approach (a) — Derive from Mathlib Theorems100

- Target: Q-V17-52 — Derive List version of Erdős–Szekeres from
  `Theorems100.erdos_szekeres` (Mathlib v4.36.0)
- Approach: Apply `Theorems100.erdos_szekeres` with `α := Fin l.length`,
  `f := l.get`. From the resulting `Finset t` of positions with
  `StrictMonoOn l.get t`, extract a subset of exact size `r`, sort it,
  map `l.get`, and prove the result is a sublist of `l`.
- Evidence:
  - `Theorems100.erdos_szekeres` signature confirmed:
    `{α β} [Fintype α] [LinearOrder α] [LinearOrder β] {f : α → β}
    (hn : r*s < Fintype.card α) (hf : Injective f) :
    (∃ t, r < #t ∧ StrictMonoOn f ↑t) ∨ ∃ t, s < #t ∧ StrictAntiOn f ↑t`
  - `List.nodup_iff_injective_get` exists: `l.Nodup ↔ Function.Injective l.get`
  - `Fintype.card_fin` exists: `Fintype.card (Fin n) = n`
  - `Finset.exists_subset_card_eq` exists: `n ≤ s.card → ∃ t ⊆ s, t.card = n`
  - `Finset.sort` and `Finset.orderEmbOfFin` exist (in `Mathlib.Data.Finset.Sort`)
  - `List.sublist_iff_exists_fin_orderEmbedding_get_eq` exists
  - Core application of the Mathlib theorem (getting `hinj` and `hcard`)
    compiles successfully.
- Failure mode: The proof requires multiple non-trivial conversion layers:
  1. **Typeclass mismatch**: Mathlib needs `[LinearOrder β]` on the element
     type; the target statement only has `[LT α] [DecidableEq α]`.
     Requires changing the statement to `[LinearOrder α]`.
  2. **Finset → List sublist**: Converting a `Finset (Fin l.length)` to a
     sorted list and proving `(sorted.map l.get) <+ l` requires a custom
     lemma `sublist_of_sorted_fin_map_get` that needs induction on the
     sorted list with careful handling of `Fin` indices.
  3. **StrictMonoOn → StrictlyIncreasing**: Converting `StrictMonoOn l.get t`
     on a `Finset` to `StrictlyIncreasing` on the mapped list requires
     additional lemmas connecting the two predicates.
  4. **Exact length**: From `r-1 < #t` we get `r ≤ #t`, then need
     `Finset.exists_subset_card_eq` to get exact size `r`, then
     `Finset.length_sort` to get list length `r`.
  The cumulative complexity (estimated 100+ lines of Lean with several
  helper lemmas) exceeded the scope of this slice after 2-3 focused attempts.
- Cost: ~45 minutes (lemma discovery, proof sketch iterations, WSL builds)
- Retry condition: Needs a dedicated slice with:
  - Statement changed to `[LinearOrder α]` (or proof specialized to `ℝ`)
  - Helper lemma `sublist_of_sorted_fin_map_get` proved by induction
  - Lemma connecting `StrictMonoOn` on Finset to `StrictlyIncreasing` on List
  - Or alternatively: independent pigeonhole proof adapted for lists
- Status: `blocked` — core application works, full conversion chain too complex

### 2026-12-23 — Q-V17-52 Erdős–Szekeres full proof attempt

- Target: Q-V17-52 — Complete Lean 4 formalization of the Erdős–Szekeres theorem
  (List-based formulation matching Q-V17-51 statement record)
- Approach: Attempted to state and prove the full Erdős–Szekeres theorem for
  `List α` with `[LT α] [DecidableEq α]`, using the pigeonhole principle:
  for each element, track (longest increasing subseq ending here, longest
  decreasing subseq ending here). If neither reaches r or s, there are at most
  (r-1)(s-1) distinct pairs but (r-1)(s-1)+1 elements, contradiction.
- Evidence:
  - Mathlib duplicate check FOUND: `Theorems100.erdos_szekeres` already exists in
    `Archive/Wiedijk100Theorems/AscendingDescendingSequences.lean` (Mathlib v4.36.0)
  - The Mathlib proof uses `Finset`/`Fintype`/`StrictMonoOn`/`StrictAntiOn`,
    which is a different style from the List-based approach
  - Attempted to write definitions (`StrictlyIncreasing`, `StrictlyDecreasing`,
    `listLength`) and the theorem statement as a `def` (not `theorem`) to avoid
    `sorry` in the file
  - File compiles successfully with `lean HCSMath/ErdosSzekeres.lean` (exit 0)
- Failure mode: The full proof of the Erdős–Szekeres theorem is non-trivial and
  requires either:
  1. A complete pigeonhole-principle proof adapted for lists (significant effort)
  2. Derivation from the existing Mathlib `Theorems100.erdos_szekeres` via
     List ↔ Finset conversion (also non-trivial)
  Neither was completed in this slice.
- Cost: ~30 minutes (Mathlib duplicate check, Lean file authoring, WSL build attempts)
- Retry condition: Either (a) derive the List version from Mathlib's Finset version,
  or (b) complete an independent pigeonhole proof. Both require substantial Lean work.
- Status: `blocked` — statement recorded as `def`, definitions and helper lemmas
  kernel-checked, full theorem proof pending.

### 2026-12-23 — Q-V17-44 BenchmarkC1 initial proof attempt

- Target: Q-V17-44 Category C benchmark — refutation of "∀ n ≥ 1, n²+n+1 is not powerful"
- Approach: First draft used `native_decide` for arithmetic and a manual `Powerful` Prop with a `sorry` for the prime-divisor argument
- Evidence: WSL `lake build HCSMath.BenchmarkC1` failed with:
  - `native_decide` not allowed per AGENTS.md (adds compiler trust axiom)
  - `sorry` in `benchmarkC1_343_powerful` proof
  - `Bool.false_ne_true h18` type mismatch (h18 : true = false, expected false = true)
- Failure mode: Wrong tactic choice (`native_decide` instead of `decide`), incomplete proof term, wrong lemma direction
- Cost: ~2 minutes (WSL build attempt)
- Retry condition: Use `decide` for decidable Nat arithmetic, `simp` for Bool contradiction — already fixed
- Status: superseded by corrected proof in `lean/HCSMath/BenchmarkC1.lean` (build exit 0)

### 2026-12-23 — Wave16 gcd_mul_right wrong argument order

- Target: Q-V17-24 sub-lemma `gcd_mul_right` (Wave16.lean)
- Approach: `exact Nat.gcd_mul_right a b c` with wrong argument order
- Evidence: `attempts.jsonl` record with `outcome: error`, detail
  "temporary candidate rejected by Lean: wrong gcd_mul_right argument order"
- Failure mode: Lean kernel rejected the proof term due to incorrect
  argument order in `Nat.gcd_mul_right`
- Cost: ~9s kernel check (recorded in attempts.jsonl)
- Retry condition: use correct argument order (already fixed in Wave16.lean)
- Status: superseded by corrected proof in `lean/HCSMath/Wave16.lean`

### 2026-12-24 — P25 initial WSL lake build

- Target: P25 finite Goldbach/twin-prime verification for 1402..1500 and
  twin-prime starts 1400..1500.
- Approach: Initial `lake build` in a separate WSL directory timed out while
  resolving/building dependencies. The retry used the existing dependency
  oleans with `LEAN_PATH=.olean` and direct `lean` checks.
- Evidence: The sub-session reported the initial timeout; the final
  `wsl_check_final.sh` returned RC 0 in 30s, and all three new theorems
  reported no axioms.
- Failure mode: WSL dependency/build setup timeout, not a counterexample or
  a rejected theorem statement.
- Cost: Local WSL only; no paid compute.
- Retry condition: Reuse the pinned dependency oleans or the cached CI build.
- Status: superseded by the successful direct kernel check in
  `lean/HCSMath/GoldbachExtended1500.lean`.

### 2026-12-25 — Q-V17-52 approaches (a)/(b) superseded by completed labels-route proof

- Target: Q-V17-52 — full Erdős–Szekeres List formalization.
- Superseded entries: the two 2026-12-23 `blocked` entries above
  (Theorems100-Finset derivation; first independent pigeonhole attempt).
- Evidence: `lean/HCSMath/ErdosSzekeres.lean` (556 lines, landed via
  PR #9 / commit `07cc846`) proves `HCSMath.erdos_szekeres_list`
  (`[LinearOrder α]`, `l.Nodup`, `(r-1)*(s-1)+1 ≤ l.length` →
  strictly-increasing subsequence of length `r` or strictly-decreasing
  of length `s`, via `(inc,dec)` labels from the right + pigeonhole)
  and the classical real corollary `erdos_szekeres_real`.
  Both are in freeze v37 (`research/CORPUS_FREEZE_v37_2026-12-25.txt`
  lines 265–266) and `VERIFIED_RESULTS.md` (axioms:
  propext/Classical.choice/Quot.sound); imported by `lean/HCSMath.lean`.
- Status: **superseded by completed proof**. Remaining Q-V17-52-adjacent
  work is independent fidelity/axiom audit sign-off (Q-V17-53, Q-V20-11),
  not proof construction. V20 Q-V20-2/3 closed on this evidence
  (discovered 2026-12-25 during Q-V20-2 inspection — premise was stale).

## Template

```markdown
### YYYY-MM-DD — <short title>

- Target: <problem/statement, link to OPEN_PROBLEMS.md entry>
- Approach: <what was tried, tools/versions, bounds/seeds>
- Evidence: <command + output, file paths, or source>
- Failure mode: <where/why it failed — timeout, wrong statement,
  missing lemma, counterexample found, literature already solved it>
- Cost: <time/compute, must be $0 unless approved otherwise>
- Retry condition: <what would have to change to try again, or "never">
- Status: abandoned | blocked | superseded by <link>
```
