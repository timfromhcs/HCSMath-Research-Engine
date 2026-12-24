# DRAFT artifact — Finite classification for Erdős Problem #406, n ≤ 1200, and general necessary conditions

> **DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED**
>
> Local dry-run artifact prepared under queue item Q-V17-55. It has not been
> submitted to erdosproblems.com, any prize sponsor, or any external venue.
> External publication requires explicit human approval (AGENTS.md rule 4).

---

- **Stable ID** *(required)*: `unassigned` — draft only; an ID
  `HCSMATH-YYYY-NNNN` is to be assigned by a human at integration time per
  `publication/TEMPLATE.md` (IDs are never reused; none assigned here).
- **Timestamp (UTC, ISO 8601)** *(required)*: `2026-12-24T12:21:15Z`
  (packet preparation time; not a publication timestamp)
- **Git commit** *(required)*: source baseline `dc5a77338cc74747e1d36de04e5a6aece5d52442`;
  independent audit base `756e593db4938c101252827e51f8d1459cdd5e9f`.
  This draft does not embed a single integration commit; see `manifest.json`
  and `research/Q-V17-55_receipt.md` for the exact provenance.
- **Source** *(required)*: Erdős Problem #406, "Are there only finitely
  many powers of 2 whose base 3 representation contains only the digits 0
  and 1?" — venue: Erdos Problems project (erdosproblems.com, Thomas
  Bloom), <https://erdosproblems.com/406>; statement as recorded in
  `lean/HCSMath/Erdos406.lean` header (checked 2026-12-16), re-checked
  2026-12-18 and 2026-12-24 (`research/prize_trace/erdos-406.md`). Known
  examples on the source page: 2^0 = 1, 2^2 = 4 = 11₃, 2^8 = 256 =
  100111₃. The problem page cites the original Erdős sources Er79/ErGr80
  and Narkiewicz/Saye (bibliography on the problem page, checked
  2026-12-24). Project source data:
  <https://github.com/teorth/erdosproblems> `data/problems.yaml`.
- **Statement** *(required)*: exact Lean propositions as written in the
  files — headline finite classification:
  `erdos406_le_1200 : ∀ n, n ≤ 1200 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8)`
  (`lean/HCSMath/Erdos406G.lean`), together with the cumulative chain
  `erdos406_le_16` … `erdos406_le_1200` across
  `lean/HCSMath/Erdos406.lean` and `Erdos406B`–`Erdos406G`, and the general
  necessary conditions in `lean/HCSMath/Erdos406General.lean`
  (`cleanPow2_even`, `cleanPow2_mod6`, `cleanPow2_mod9`, …). The full
  conjecture `Erdos406Statement` is stated there but **not proved**.
- **Verification status** *(required)*: `formally_verified` **for the exact
  finite propositions listed above only** — per repository kernel records
  (`VERIFIED_RESULTS.md` P06, 2026-12-23: kernel-checked with Lean 4.36.0,
  `#print axioms` = `[propext, Quot.sound]` (no `sorryAx`), no
  `sorry`/`admit`, no `native_decide`) and current exact-SHA CI run
  `51582591246` on commit `dc5a77338cc74747e1d36de04e5a6aece5d52442`
  (pinned Lean build + full axiom sweep + sorry/admit audit all
  `success`, re-verified via `gh run view` 2026-12-24; see
  `research/prize_trace/erdos-406.md`). **Caveats:** this packaging slice
  did not re-run the Lean kernel; the evidence above is cited from those
  records and CI. The header comment fixes in `Erdos406.lean` and
  `Erdos406General.lean` are comment-only edits made after that CI run —
  no theorem statement or proof was changed. The full conjecture and
  `Erdos406Statement` are **not** verified — status `conjecture` / OPEN.
- **Lean version** *(required if Lean involved)*: `leanprover/lean4:v4.36.0`
  per `lean/lean-toolchain`; `lean --version` inside `lean/` reports
  `Lean (version 4.36.0, x86_64-w64-windows-gnu, commit
  611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)` (checked 2026-12-24
  in this slice).
- **Mathlib version** *(required if Mathlib involved)*: **none** — the
  `Erdos406*` modules are Mathlib-free (imports are only the
  `HCSMath.Erdos406` chain and core Lean; verified by grep of `^import` in
  this slice). The repo's `lean/lakefile.toml` pins mathlib `v4.36.0` for
  other modules; it is not a dependency of these files.
- **Evidence** *(required for `formally_verified`)*: cited from records —
  `VERIFIED_RESULTS.md` P06 (kernel-checked 2026-12-23, Lean 4.36.0, build
  95 s in WSL Ubuntu, axioms `[propext, Quot.sound]`, no `sorry`/`admit`,
  no `native_decide`); current exact-SHA CI run `51582591246` on commit
  `dc5a77338cc74747e1d36de04e5a6aece5d52442` (jobs `Lean build (pinned
  toolchain + Mathlib)`, `Lean core (no Mathlib, fast gate)`, and
  `sorry/admit audit` all `success`, re-verified via `gh run view`
  2026-12-24; older runs 50367811038/50385845990 of 2026-12-18 predate
  `Erdos406G` and are historical only); standalone `lean` checks per
  module headers. Fresh checks in this slice (2026-12-24): grep for
  `sorry`/`admit`/`native_decide` across all eight `Erdos406*.lean` files
  — no matches; exact commands and output in
  `research/Q-V17-55_receipt.md`. **The Lean kernel was not re-run in this
  slice.**
- **Novelty** *(required)*: `unverified — no novelty claimed`. No
  literature search for novelty was performed in this slice; the artifacts
  are formalizations of finite sub-lemmas of a known open conjecture, not
  new mathematical results.
- **Provenance** *(required)*: HCSMath-Research-Engine multi-agent system
  under human direction (TimFromHCS); artifacts built in waves V7–V17
  (finite checks 2026-12-16 → 2026-12-23, capacity-split modules per
  `research/ERDOS406_MEMORY_2026-12-18.md`, general conditions P03 per
  `research/P03_erdos406_record.md`); prize trace per
  `research/prize_trace/erdos-406.md`. **Human approvals obtained: none.**
  No submission, no prize claim, no external publishing.
- **SHA256 manifest** *(required)*: `manifest.json` in this directory
  (hashes of all files this artifact depends on; generated with
  `sha256sum`, independently re-verified with `scripts/manifest.py` — see
  `research/Q-V17-55_receipt.md`). Hashes are raw-byte and CRLF-sensitive;
  normalize line endings before cross-platform comparison.

## Body

Erdős Problem #406 asks whether only finitely many powers of two have a
base-3 representation using only the digits 0 and 1. This repository
kernel-checks (per its records, Lean 4.36.0):

1. **Finite classification, all `n ≤ 1200`:** for every `n ≤ 1200`, the
   base-3 expansion of `2^n` contains the digit 2 unless `n ∈ {0, 2, 8}`
   (the three known examples). Top theorem `erdos406_le_1200` in
   `lean/HCSMath/Erdos406G.lean`; cumulative chain across seven
   Mathlib-free modules (`Erdos406`, `Erdos406B`–`Erdos406G`, capacity
   split to keep CI memory within limits — see
   `research/ERDOS406_MEMORY_2026-12-18.md`).
2. **General necessary conditions (all `n`, unconditional):** any further
   "clean" exponent must be even, must satisfy `n % 6 = 0` or `n % 6 = 2`,
   and must satisfy `2^n % 9 = 1` or `2^n % 9 = 4`
   (`lean/HCSMath/Erdos406General.lean`, 11 theorems). A fourth clean
   exponent would therefore have to exceed 1200 and lie in the surviving
   residue classes.

What is proved: items 1 and 2, exactly as stated above. What is computed:
the finite digit checks are decidable `decide`-based kernel computations.
What is conjectured: the full finiteness conjecture — **OPEN**.

## Limitations

- This artifact does **not** prove the full Erdős #406 conjecture; it
  proves no infinite statement. `Erdos406Statement` is stated, not proved.
- The finite classification covers `n ≤ 1200` only; exponents > 1200 are
  not classified here.
- No novelty claim; no literature search for novelty performed.
- December 2026 third-party partial-result claims for #406 (counting
  bounds etc., reported by erdosproblemaday.com reviewers) are recorded in
  `research/P03_erdos406_record.md` as **claimed / unverified**; they are
  not used as premises here and do not settle the conjecture.
- Kernel evidence is cited from repository records and CI (current
  exact-SHA run 51582591246 on `dc5a773`); it was not re-run in this
  packaging slice. The Lean header comment fixes in this revision are
  comment-only edits after that CI run; no theorem statement or proof
  was changed.
- Prize status: #406 carries **no bounty** (primary evidence:
  `data/problems.yaml` in `github.com/teorth/erdosproblems`, `prize: "no"`
  for #406, checked 2026-12-24; no prize amount on the problem page;
  "Proof claims (0)"). Repository eligibility label: `ineligible`
  (`research/prize_trace/erdos-406.md`). No submission is made or
  planned; no prize eligibility, approval, or submission status is
  claimed by this draft.
