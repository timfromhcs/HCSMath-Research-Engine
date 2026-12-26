# Documentation Reconciliation — V23 (Q-V23-1, 2026-12-26)

- **Branch:** `v23-consolidated`
- **Scope:** documentation and plan-pointer cleanup only. No mathematical
  status, proof, citation, release, or count was invented or changed.
- **Hard rule:** `AGENTS.md` overrides; `formally_verified` requires the exact
  Lean-kernel-checked proposition with no `sorry`/`admit`/`sorryAx`.

## Fixed in this slice

| Item | Before | After |
|---|---|---|
| README plan pointer (corpus section) | Linked `AGENT_PLAN_V18.md` as `v3.0.1 → v6.0.0` masterplan (G1–G40) | Links active `AGENT_PLAN_V21.md` (`v3.2.0 → v6.0.0`, G1–G48) and proposed `AGENT_PLAN_V23.md` |
| README roadmap | Active plan V21 with `G1–G46`, only V17/V19/V20 historical | V21 active with `G1–G48`, queue `Q-V21-0..9`; V23 and addenda marked **proposed**, V22 historical |
| README platform matrix: CLI / Python API / MCP | Released `v3.1.0` | Released `v3.2.0` (current GitHub release) |
| README platform matrix: Windows EXE & Installer | Released `v3.1.0`, unsigned | Released `v3.2.0`, unsigned (PGP signing remains human-gated, Q-V23-18) |
| README platform matrix: WebGPU | "Planned (V18 Wave 2)" | Probe implemented locally (Q-V20-7): feature-detected `navigator.gpu` demo + CPU fallback, no performance claim (`web/webgpu_probe.js`, `web/check_dom.mjs`) |
| README platform matrix: Android PWA / APK | "Planned (V18 Wave 2–3)" | Not started — no implementation or release evidence |

## Plan addition in this slice

`AGENT_PLAN_V23_COMPUTE_ADDENDUM_2026-12-26.md` section 11 now records the
requested **unified HCSUDA kernel**: cloud teacher/subagents + HCSMath theorem
research engine + HCSUDA local-first Vulkan/CPU compute reference (HCSIR,
CUDA-source migration, Studio cockpit, Android companion) as one proposed
plan. It is plan-only: `D:/HCSUDA` remains read-only, B-007 OOM halt remains
binding, cloud upload/training remains manifest-gated and was **not**
performed, and no diffusion training is part of the plan.

## Remaining blockers (not fixed — need auditor/owner decision or fresh evidence)

1. **Erdős–Szekeres proved-vs-blocked contradiction.**
   `VERIFIED_RESULTS.md` P01 records the full kernel-checked proof
   (`erdos_szekeres_list`, `erdos_szekeres_real`, PR #9), but the
   `Q-V17-52` section in the same file still says "The full theorem is NOT
   proved", and `STATUS.md` contains both a 2026-12-23 SOLVED entry and a
   later 2026-12-23 BLOCKED entry. The 2026-12-25 close-out says the proof
   pre-existed via PR #9. No edit made: requires Lean-kernel evidence and an
   auditor decision, not documentation guesswork.
2. **IMO 2010 P4 proved-vs-partial contradiction.**
   `VERIFIED_RESULTS.md` line ~873 records "Imo2010P4 final implication:
   Euclidean statement proved", while the same file and
   `research/SOLVED_PROBLEMS.md` row 12 keep IMO 2010 Problem 4 partial/open
   (`STATUS.md`: "Imo2010P4 full proof open"). The exact proved proposition
   must be separated from the open full problem before any status change.
3. **Solved count 7 vs 6 registry rows.**
   README says "Solved problems: 7" (AM-GM, Category C, Erdős-Szekeres,
   Schur S(2)=5, Bernoulli, Chebyshev, Cauchy-Schwarz + Sum of Squares), but
   `research/SOLVED_PROBLEMS.md` lists only 6 solved rows. Cauchy-Schwarz
   (P15/P19) and Sum of Squares (P16) are kernel-checked in
   `VERIFIED_RESULTS.md` but missing from the registry. The registry also
   still shows a stale corpus (523 declarations / 661 test methods, last
   updated 2026-12-24) versus the current 543 / 919. Reconciling requires
   deciding whether to add the missing registry rows and refresh counts in
   one audited commit.
4. **Stale primary-source check dates.**
   `research/OPEN_PROBLEMS_DATA.md` and `research/PRIZE_TRACKER_DATA.md` were
   last checked **2026-12-15**. Prize/claim statuses must be re-checked
   against primary sources before any new target or claim is used.
5. **Release-contract drift.**
   `research/contracts/v6.0.0.md` is a DRAFT slice contract for the v6.0.0
   release horizon (Q-V17-60) and does not match the current V21/V23 release
   train (current release v3.2.0). It needs reconciliation with the active
   plan; no v6.0.0 release is authorized by this slice.

## Explicitly unchanged

- `VERIFIED_RESULTS.md`, `STATUS.md`, `FAILED_APPROACHES.md`, all Lean
  sources, test counts (README badge 919 / `web/data.json`), and all release
  artifacts. No push, tag, or GitHub release was performed.
