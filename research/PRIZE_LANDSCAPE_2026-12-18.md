# Prize landscape snapshot — 2026-12-18 (G23 baseline)

Every entry was fetched on 2026-12-18 unless stated otherwise. This file is the
**baseline for prize traces** (`research/prize_trace/<id>.md`): working near money
without a trace is how false prize claims happen (G23). Nothing here is a claim
that HCSMath is eligible for anything.

## 1. Programs, rules, money

| Program | Money | Who decides | Submission mechanics | Deadline | Checked |
|---|---|---|---|---|---|
| **Clay Millennium** (CMI) | USD 1,000,000 × 7 (Poincaré closed; RH, P/NP, BSD, Hodge, NS, Yang–Mills open) | CMI + referees + community acceptance | *No direct submission*: qualifying refereed publication, ≥2 years, general acceptance | none | 2026-12-18 (`claymath.org/news/millennium-prize-problems-update/`, dated 2026-12-04) |
| **Justin Sun Prize** (est. 2026) | USD 1,000,000 per **Pinnacle Problem** (RH, P/NP, BSD, Hodge, NS, Yang–Mills, Global Langlands); further bounties on a public problem list (MathDB, `has_bounty=true`) | The Prize (zero-trust, "proved, then paid"; public review period) | **GitHub PR** with a complete Lean proof, or a complete written proof + authorship evidence; explicit "no distinction between human and AI contributors"; PRs to `github.com/TheJustinSunPrize` | rolling (laureates announced 2026-10-05) | 2026-12-18 (`hejustinsun.com/prize`, `…/prize/pinnacle`; page published 2026-12-16 21:20 UTC) |
| **Erdős Problems** (Bloom) | USD 59,733 total across the listed bounties (2×$10k, 1×$5k, 10×$1k, 32×$500, 20×$250, 31×$100, … **1,107 problems at $0**) | problem-specific (site/community/referee) | proof claims are recorded on the problem page; a claim ≠ a solution | problem-specific | 2026-12-18 (`erdosproblems.com/prizes`) |
| **Beal (AMS)** | USD 1,000,000 | AMS + referees | refereed publication of proof or counterexample | none | 2026-12-18 (`math.mit.edu/~drew/beal/`, last updated 2026-12-15) |

## 2. What the Justin Sun Prize changes for this repository

1. **Formalization is a first-class deliverable.** The Prize states it recognises
   "solutions, formalizations and expositions" and offers a submission path
   "I have a complete Lean proof". A faithful Lean formalization of a published
   proof is therefore a *creditable artifact*, not a consolation prize.
2. **No human/AI distinction.** Pipeline-generated proofs are admissible in
   principle — but attribution (G26) and honesty (G6/G16) still apply, and the
   Prize's public review can reject anything that misrepresents its provenance.
3. **Eligibility is reviewed per submission.** The site warns that submitting,
   merging a PR, or passing public review does **not** automatically produce an
   award, and that solutions and formalizations are reviewed and timed
   separately. So: `potentially_eligible_pending_review` is the strongest label
   we may ever attach without sponsor evidence (G25).
4. **The problem list is the gate.** The public problem list (MathDB /
   `TheJustinSunPrize` repo) decides what is bounty-bearing. We must read it
   before starting work on any target (OQ-15/OQ-16 are exactly this).

## 3. Eligibility analysis for HCSMath (honest)

| Category of our work | Prize relevance | Label |
|---|---|---|
| Finite sub-lemmas (`erdos406_le_*`, `erdos137_k*`) | not a solution of the conjecture; the sites list 0 proof claims and our scope blocks say "not solved" | `ineligible` |
| Formalization of a **published** solution (Category B) | matches the "complete Lean proof" path **if** the statement is the exact published one and attribution is correct | `potentially_eligible_pending_review` (after OQ-15) |
| Refutation of a formalized statement (Category C) | could be a genuine result if the statement is the source's and the refutation is kernel-checked | `potentially_eligible_pending_review` |
| Millennium problems | no credible path; 2026 claims unverified | `ineligible` |
| Tooling/pipeline artifacts | not prize-bearing | `ineligible` |

## 4. Open questions this snapshot creates

- OQ-15: does the Prize accept *third-party* formalizations of someone else's
  proof, and under which attribution?
- OQ-16: MathDB bounty mechanics (eligibility, payout in USDT/USDC only).
- OQ-19: is an `omega`/`decide`-only formalization "complete" for review?
- OQ-20: what counts as proof that no prior Lean formalization exists?

## 5. Do-not-do list

- No submission, PR, or claim to any sponsor without explicit human approval.
- No "we solved X" framing anywhere in the repo, docs or issues.
- No work on a bounty target before its prize trace exists (G23).
- No assumption that a machine-checked artifact is a prize-winning artifact.