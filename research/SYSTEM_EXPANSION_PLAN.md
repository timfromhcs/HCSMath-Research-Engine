# System Expansion Plan: Making HCSMath More Proofable

## Current State Assessment

**Corpus:** 425 Lean declarations, 636 Python tests, 514 files scanned.
**Solved:** 2 problems (AM-GM, Category C refutation).
**Partial:** 7 problems (Erdős #406/#137/#373/#1004, Collatz, IMO 2010 P4, Green-Tao).
**In Progress:** 1 problem (Erdős-Szekeres, SHWTY 2 cloud P01).

## What Makes a Problem "Proofable" for HCSMath?

### Difficulty Tiers

| Tier | Description | Examples | Feasibility |
|---|---|---|---|
| 1 | Elementary inequalities, finite checks | AM-GM, Erdős #406 finite checks | ✅ Done/extendable |
| 2 | Small olympiad problems | IMO 2010 P4 (partial) | 🟡 Partial, completable |
| 3 | Known theorems not in Mathlib | Need literature scan | 🔍 Research needed |
| 4 | Medium Erdős problems | #373, #1004 (partial) | 🟡 Partial |
| 5 | Hard open problems | Collatz, Goldbach, Erdős #406 full | ❌ Not feasible |
| 6 | Millennium Prize | Riemann, P vs NP, etc. | ❌ Never feasible |

### Proofability Factors

1. **Statement simplicity** — Can it be stated in Lean without complex definitions?
2. **Proof length** — Is the proof < 100 lines or > 1000 lines?
3. **Mathlib dependency** — Does Mathlib already have key lemmas?
4. **Computational vs conceptual** — `decide`-able or requires deep insight?
5. **Novelty** — Is it already in Mathlib (duplicate) or genuinely new?

## Expansion Strategies

### Strategy A: Extend Finite Checks (Easiest, Highest ROI)

**Target:** Erdős #406 finite checks (currently n ≤ 1152).
- Extend to n ≤ 1200, 1300, ...
- Each 24-value chunk = 1 new module, 2 new theorems
- Mechanical generation via script
- Corpus grows by ~2 declarations per chunk
- **ROI:** High (mechanical, predictable)

**Target:** Erdős #137 powerful numbers (currently lengths 46,47; starts 1..180).
- Extend starts to 1..360
- Same generation pattern
- **ROI:** High

### Strategy B: Complete Partial Olympiad Problems

**Target:** IMO 2010 Problem 4 — currently has statement + bridge + complex formula.
- Complete the full proof
- Needs: Euclidean geometry → unit circle normalization bridge
- **ROI:** Medium (some already done, needs completion)

**Target:** Find similar IMO Shortlist problems that are fully solvable.
- Research: which IMO/ISL problems have clean Lean proofs?
- **ROI:** Medium (research + proof)

### Strategy C: Formalize Known Theorems Not in Mathlib

**Approach:** Scan for undergraduate theorems missing from Mathlib.
- Candidates: specific number theory lemmas, combinatorial identities
- Each becomes a "solved" entry in the registry
- **ROI:** Medium (research + proof, but adds corpus value)

### Strategy D: Improve Proof Automation

**Current bottleneck:** Writing Lean proofs is slow and error-prone.

**Improvements:**
1. **Proof scaffolding** — `scripts/proof_scaffold.py` exists, could be extended
2. **Tactic suggestions** — use `lake env lean` to test proof fragments
3. **Error-driven development** — write statement, let Lean guide the proof
4. **Template library** — reusable proof patterns for common scenarios

**ROI:** High (helps all future proof work)

## Recommended Next Steps (Priority Order)

1. **Extend Erdős #406** from 1152 to 1200 (2 new modules, 4 new theorems)
2. **Extend Erdős #137** from starts 1..180 to 1..360
3. **Complete IMO 2010 P4** full proof
4. **Research:** Find 3-5 new small Erdős/olympiad targets
5. **Improve proof scaffolding** tooling

## Success Metrics

- Corpus growth: +20-50 declarations per month
- Solved problems: 2 → 5-10 per quarter
- Partial → solved transitions: IMO 2010 P4, Erdos-Szekeres
- CI time: stays < 20 min (capacity constraint)
