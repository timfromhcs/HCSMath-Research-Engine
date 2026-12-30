# Fidelity Notes — 2026-12-30 (for auditor / human review)

- **Purpose:** dated fidelity note documenting review items for auditor /
  human sign-off (AGENTS.md rules 2 and 8). Documentation only — **no Lean
  files, mathematical claims, or registry data were modified** by this note.
- **Verification status of contents:** local repository facts below were
  verified in this checkout on 2026-12-30. Live web statements are recorded
  as reported by the orchestrator and were **not independently re-verified
  in this slice** (no live web access available here); per AGENTS.md rule 2
  they remain `claimed / unverified` until a primary-source re-check.
- Status vocabulary per AGENTS.md.

## 1. Erdős #373 — `Erdos373.lean` header quote vs reported live statement (REVIEW ITEM)

**Local facts (verified in this repo, 2026-12-30):**

- `lean/HCSMath/Erdos373.lean` header quotes the conjecture verbatim
  (source `https://erdosproblems.com/373`, checked 2026-12-16):
  > "Show that the equation n! = a_1! a_2! ... a_k! with n > a_1 ≥ a_2 ≥
  > ... ≥ a_k ≥ 2 has only finitely many nontrivial solutions (i.e.
  > excluding (m!)! = m! (m!-1)!)."
- Header scope note: "n=6 is an explicit exception: 6! = 5!·3!
  (`erdos373_six_factor_two`). Erdős #373 is NOT solved here."
- Theorem `erdos373_six_factor_two` (lines 114–116):
  `fact373 6 = fact373 5 * fact373 3` (by `decide`), with doc comment
  (lines 112–113): "6! = 5!·3! is a genuine 2-factor solution (nontrivial,
  not of the (m!)! = m!(m!-1)! form)."

**Reported live statement (orchestrator report, checked 2026-12-30; NOT
independently re-verified in this slice — no live web access):**

- erdosproblems.com/373 verbatim: `n-1 > a_1 >= ... >= 2`, with the
  trivial-solution exclusion carried by the page note.

**Review questions for the auditor:**

- Arithmetic observation for auditor confirmation (not a changed claim):
  6! = 720 = 3!·5! = 6·120, so the theorem's equation 6! = 5!·3! coincides
  (by commutativity) with the header-quoted trivial family instance
  (m!)! = m!·(m!-1)! at m = 3 — i.e. under the 2026-12-16 header quote the
  solution is the trivial family, making the doc comment "genuine
  nontrivial, not of the (m!)! = m!(m!-1)! form" questionable even under
  the old quote.
- Under the reported live statement (`n-1 > a_1`), the instance
  (n, a_1, a_2) = (6, 5, 3) fails the hypothesis (5 > 5 is false), so
  6! = 5!·3! is excluded by hypothesis — again making the "genuine
  nontrivial" comment questionable.
- **Needed auditor action:** re-check `https://erdosproblems.com/373` live
  (primary source), fix the verbatim statement per AGENTS.md rule 8, and
  decide whether the header quote, scope note, and `erdos373_six_factor_two`
  doc comment in `Erdos373.lean` need a fidelity correction in a separate
  audited slice. No Lean file was modified here.

## 2. IMO 2010 P4 — statement-fidelity audit still PENDING (carried from V23 sweep closure)

**Local facts (verified in this repo, 2026-12-30):**

- `lean/HCSMath/Imo2010P4Bridge.lean:542`:
  `theorem imo2010P4_statement : Imo2010P4Statement`, pinned in freeze v37
  (`research/CORPUS_FREEZE_v37_2026-12-25.txt` line 336).
- `VERIFIED_RESULTS.md:883` section "Imo2010P4 final implication: Euclidean
  statement proved" claims the formalized Euclidean statement is proved
  ("the complete formalized Euclidean statement as recorded in the
  repository").
- Earlier `VERIFIED_RESULTS.md` sections (lines 640–651, 827–856) state the
  slices do NOT prove `Imo2010P4Statement` / IMO 2010 Problem 4;
  `research/SOLVED_PROBLEMS.md` row 12 lists IMO 2010 P4 as **partial**;
  STATUS.md historical checkpoints record the full proof as open.

**Review item:** the statement-fidelity audit of `Imo2010P4Statement`
against the original IMO 2010 Problem 4 text (AGENTS.md rule 8) is still
pending — carried from `research/V23_DOC_DEBT_CLOSED_2026-12-30.md`.
**Needed auditor action:** run/confirm the fidelity audit; if faithful →
registry row 12 may move partial → solved with the exact proved proposition
named; if not faithful → keep "partial" and annotate
`VERIFIED_RESULTS.md:883` that the proved proposition is a variant, not the
full IMO problem. No registry or Lean file was modified here.

## 3. Solved-count 7 vs 6 registry question — PENDING auditor decision (carried from V23 sweep closure)

**Local facts (verified in this repo, 2026-12-30):**

- `README.md:108`: "Solved problems: 7 (AM-GM, Category C, Erdős-Szekeres,
  Schur S(2)=5, Bernoulli, Chebyshev, Cauchy-Schwarz + Sum of Squares)."
- `research/SOLVED_PROBLEMS.md` "Solved" table lists **6 rows** — no
  Cauchy-Schwarz or Sum-of-Squares row.
- `VERIFIED_RESULTS.md` lines 70–92: P19 `CauchySchwarz5`, P16 `SumSquares`,
  P15 `CauchySchwarz4` — all "kernel-checked, 2026-12-23".
- Freeze v37 pins `cauchy_schwarz_two/three` (AmGm.lean, lines 23–24),
  `cauchy_schwarz_four/five` (lines 59–60), and `SumSquares.lean`
  declarations (lines 382–384).

**Review item:** the solved-problems registry is missing Cauchy-Schwarz /
Sum-of-Squares rows relative to README and VERIFIED_RESULTS.md. **Needed
auditor decision** (per `research/DOC_RECONCILIATION_UPDATE_2026-12-26.md`
Blocker 3): add the missing registry rows (a mathematical-claim registry
change) and decide whether the count stays 7 (combined item) or becomes 8
(split rows). Not changed here.

## Verification

- `scripts/self_audit.py` (Python 3.14): ok, 0 failures, 0 warnings
  (656 theorems / 1164 test methods / version 3.18.0).
- No Lean files, mathematical claims, or registry data were modified by
  this note. Nothing committed or pushed.
