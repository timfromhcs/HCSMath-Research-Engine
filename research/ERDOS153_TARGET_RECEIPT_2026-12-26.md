# Research receipt — next theorem target: Erdős Problem #153 (2026-12-26)

**Date checked:** 2026-12-26 (UTC)
**Workstream:** theorems (branch `theorems`, worktree `E:/HCSMath-theorems`)
**Status:** target selected and source-verified; **no proof attempted in this slice**; Erdős #153 remains **OPEN**.

## 1. Target selection (per OPEN_PROBLEMS.md)

`OPEN_PROBLEMS.md` Tier 1 lists smaller achievable targets. This slice re-checked
the live sources before selecting, per the file's own instruction ("Before starting
work on any item, re-check the primary source and literature"):

- **Tier 1 #1 (Compfiles: formalize an unformalized olympiad problem) — EXHAUSTED
  as of 2026-12-26.** A shallow clone of `dwrensha/compfiles` main at commit
  `3bea83daec5469bae39cb4db5e2b2143347548c2` (2026-12-25) contains 404
  `Compfiles/Imo*.lean` files, every one with a `problem` command, and **zero
  `sorry` tokens in any IMO file** (the only `sorry` in `Compfiles/` is in
  `Bulgaria1998P2.lean`, a non-IMO national olympiad problem). The live dashboard
  page `https://dwrensha.github.io/compfiles/problems/Compfiles.Imo2006P6.html`
  claims a complete formalized solution. All 10 candidates in
  `research/COMPFILES_TARGETS.md` (draft of 2026-12-15) are therefore no longer
  open targets. Additional fidelity error found in that draft: it labels
  `Imo2006P6` as "Algebra / polynomial/real-variable bounds", but the official
  IMO 2006 English paper
  (`https://www.imo-official.org/assets/documents/problems/2006/2006_eng.pdf`,
  downloaded and text-extracted 2026-12-26) states Problem 6 verbatim as:
  "Assign to each side b of a convex polygon P the maximum area of a triangle
  that has b as a side and is contained in P. Show that the sum of the areas
  assigned to the sides of P is at least twice the area of P." — a **geometry**
  problem. The draft's candidate list must not be used without re-verification.
- **Selected next target: Tier 1 #3 — Erdős problem with small/no prize, statement
  already formalized.** Live register (`teorth/erdosproblems`, commit
  `73d784cdcf6437a9f6964dbc903fcf424934d425`, 2026-12-26, `data/problems.yaml`,
  1221 problems): 539 problems are `open` with the statement already formalized
  in `google-deepmind/formal-conjectures`; 493 of those carry no prize.
  **Erdős #153** was selected: open, no prize, solution unformalized, statement
  formalized, elementary additive-combinatorics statement, and HCSMath already
  has Sidon-set predicate infrastructure (`lean/HCSMath/Sidon.lean`, built for
  #707). Problems #137, #373, #406, #1004 are already covered by existing
  `lean/HCSMath/Erdos*.lean` files and were not re-selected.

## 2. Verbatim statement (primary source)

From <https://erdosproblems.com/153> (fetched 2026-12-26):

> Let $A$ be a finite Sidon set and $A+A=\{s_1<\cdots<s_t\}$. Is it true that
> $$\frac{1}{t}\sum_{1\leq i<t}(s_{i+1}-s_i)^2 \to \infty$$
> as $\lvert A\rvert\to \infty$?
>
> A similar problem can be asked for infinite Sidon sets.

- **Source URL:** https://erdosproblems.com/153
- **Date checked:** 2026-12-26
- **Register entry** (`data/problems.yaml` @ `73d784c`, checked 2026-12-26):
  prize `no`; `informal_status.state = open` (last_update 2025-08-31);
  `formal_status.state = unformalized` (no solution formalized anywhere);
  statement `formalized.state = yes` (2026-01-08); tags: sidon sets.
- **Primary literature reference cited by the source:** ESS94 — P. Erdős,
  A. Sárközy, T. Sós, "On Sum Sets of Sidon Sets, I", Journal of Number
  Theory (1994), 329–347.
- **Proof claims:** the register records 1 forum proof claim
  (<https://www.erdosproblems.com/forum/thread/153/proof-claims>, checked
  2026-12-26, by Rajveer Kapoor, submitted 2026-08-21). It is explicitly a
  **partial** result ("Not claimed: the general case"; "the status of #153
  should not change") and is **claimed / unverified** — not examined in this
  slice. It does not change the open status.

## 3. Translation choices (statement fidelity, AGENTS.md rule 8)

Reference formalization: `FormalConjectures/ErdosProblems/153.lean` in
`google-deepmind/formal-conjectures` (fetched 2026-12-26), which formalizes the
statement as `theorem erdos_153 : Tendsto f atTop atTop` (category: research,
open, question, AMS 5) with `sorry`. Translation choices recorded there, and to
be reused by any HCSMath formalization:

1. **Sidon set:** `IsSidon (A : Set ℕ)` from `FormalConjecturesUtil`
   (standard Sidon predicate). HCSMath's own predicate `isSidonList` on
   `List Nat` (`lean/HCSMath/Sidon.lean`) is the local equivalent for
   decidable finite checks; the two must be shown equivalent before mixing.
2. **Sumset:** `A + A` via pointwise addition on `Finset ℕ`
   (`open scoped Pointwise`).
3. **Sorted enumeration** $s_1<\cdots<s_t$ of $A+A$: `(A.1 + A).orderIsoOfFin rfl`
   — an order isomorphism `Fin t ≃ A+A` requiring the cardinality witness.
4. **Sum range:** $\sum_{1\le i<t}$ is encoded as `∑ i : Set.Ico 1 ((A.1 + A).card)`
   over consecutive differences `(s ⟨i, …⟩ - s ⟨i-1, …⟩)^2`.
5. **Normalization:** division by `((A.1 + A).card : ℝ)`, i.e. $1/t$ with
   $t = |A+A|$.
6. **"as |A| → ∞":** `f(n)` is defined as the **infimum** over all Sidon sets
   `A` with `A.card = n` of the normalized sum, and the conjecture is
   `Tendsto f atTop atTop`. (Sidon sets of every cardinality exist, e.g. powers
   of two, so the infimum is over a nonempty set for each `n`.)
7. **Infinite Sidon sets variant:** explicitly marked `#TODO` in the source
   formalization — out of scope unless separately assigned.

## 4. Scope and non-claims

- This slice records the target, its verbatim statement, sources, check dates,
  and translation choices only. **No Lean proof was attempted**; no Lean file
  was created or modified; `FAILED_APPROACHES.md` has no new entry.
- Erdős #153 is **OPEN**. The partial forum proof claim is claimed/unverified.
  No novelty is claimed; prior work recorded: ESS94 and the 2026-08-21 partial
  claim (code at <https://github.com/RajveerKapoor/erdos-work>).
- `VERIFIED_RESULTS.md` was **not** edited — nothing in this slice is
  kernel-checked. Any future proof of (part of) #153 requires the standard
  gates: clean `lake build`, zero `sorry`/`admit`, `#print axioms` audit,
  independent rebuild.

## 5. Suggested next slice (coordinator decision)

If a proof slice is desired, the natural first step is **not** the full
conjecture but finite/structural sub-lemmas in the style of the existing
`Erdos*.lean` files, e.g.: basic properties of `isSidonList` vs `IsSidon`,
the exact cardinality $|A+A| = n(n+1)/2$ for a Sidon set of size $n$ (all
sums $a+b$ with $a\le b$ are distinct), and finite computational checks of
the normalized gap sum for small explicit Sidon sets. Statement fidelity gate: copy the statement from
<https://erdosproblems.com/153> (or its LaTeX source
<https://erdosproblems.com/latex/153>) at the time of that slice.
