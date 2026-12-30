# Open Problems Data

- Date checked: 2026-12-15
- Reviewed: 2026-12-30 — Compfiles Reservoir page (last updated 2026-12-26; dashboard, `checkSolution` grader and contributions-welcome text confirmed live) and teorth/erdosproblems GitHub repo (active, 4,680 commits at fetch) re-fetched; no entry below was re-verified individually, so per-item openness remains **unverified** until a per-target re-check (see Selection protocol).
- Rule: a problem is listed as open only as reported by its source on/before the check date. 2026 claimed solutions are **claimed / unverified**, not solved. Before starting work on any item, re-check the primary source and literature — status changes and prior solutions are common failure modes. "Achievable" means plausible formalization/research scope for a small autonomous system, not a guarantee of novelty; novelty is **unverified** until a literature search per target is recorded.

## Tier 0 — Prize problems (track, do not target directly)

See PRIZE_TRACKER_DATA.md for full terms. Summary status 2026-12-15: Poincaré solved/closed; P vs NP, Hodge, Birch–Swinnerton-Dyer open; Riemann, Navier–Stokes, Yang–Mills (partial), Beal subject to 2026 **claimed / unverified** solutions with no sponsor award. Realistic HCSMath role: formalize statements, known special cases, and barriers; monitor claims; never claim a solution without kernel-checked proof + peer review path.

## Tier 1 — Smaller achievable targets (5)

### 1. Compfiles: formalize an unformalized olympiad problem in Lean 4
- What: Compfiles is a catalog of olympiad-style problems formalized in Lean 4, with a per-problem status dashboard; contributions welcome; solutions recorded inline, with problem-extraction and a `checkSolution` grader.
- Reward: none found. Eligibility: open contribution (follow repo conventions). Deadline: none.
- Status: active catalog; pick a problem whose dashboard status is not complete, verify against the live dashboard first (specific open problem **unverified** in this pass — do not assume any named problem is open).
- Source: https://reservoir.lean-lang.org/@dwrensha/compfiles
- Date checked: 2026-12-15. Achievability: high — bounded statement, known solution exists, success = Lean kernel accepts proof with no `sorry`.

### 2. Mathlib: formalize a missing undergraduate theorem
- What: Lean community lists undergraduate mathematics missing from Mathlib (linear algebra, analysis, topology, etc.); note the linked page is Lean-3-era and partly obsolete — re-verify each item against current Mathlib, open PRs, and Zulip discussion before starting, as the page itself instructs.
- Reward: none found. Eligibility: open contribution (Mathlib style/review). Deadline: none.
- Status: list exists; individual items may already be done (**unverified** per item).
- Source: https://leanprover-community.github.io/lean3/undergrad_todo.html ; discussion/examples https://leanprover-community.github.io/archive/stream/113488-general/topic/List.20of.20good.20undergraduate.20projects.html
- Date checked: 2026-12-15. Achievability: medium-high for a small lemma/theorem; upstream acceptance is the real gate.

### 3. Erdős problem with small/no prize, statement already formalized
- What: erdosproblems.com register (~1,221 problems reported late Nov 2026; 114 with prizes, most ≤ $500). Community database (teorth/erdosproblems) tracks prize, status, Lean formalization, OEIS links per problem — e.g. Problem #3 listed open (Lean) with $5,000; Problems #1/#2 listed disproved (Lean). Prefer a low-prize open problem whose statement is already formalized, to reduce statement-fidelity risk.
- Reward: per problem, $0–$10,000 face value; Combinatorics Foundation discretion + peer-reviewed publication required (see PRIZE_TRACKER_DATA.md). Eligibility: as there. Deadline: none found (**unverified**).
- Status: per-problem; must re-check live register + literature before work. Any specific target's openness is **unverified** until then.
- Sources: https://github.com/teorth/erdosproblems ; https://secsig.org/research-library/mathematics/erdos-problems/
- Date checked: 2026-12-15. Achievability: low-medium for a genuine solution; medium for partial results / formalizing known partial results. Do not claim novelty without literature record.

### 4. OEIS conjecture: prove/disprove a small sequence conjecture (computational search + proof)
- What: OEIS entries contain conjectures of widely varying difficulty; e.g. A004001 (Hofstadter–Conway) carries conjectures a(n)=n/2 iff n=2^k etc. (prize historical/closed), and A231201 carries a reported $1,000 Sun prize (**unverified** eligibility — see PRIZE_TRACKER_DATA.md). Suitable HCSMath workflow: exact computation to search for counterexamples/patterns, then Lean proof for elementary cases.
- Reward: usually none; A231201 reported US$1,000 (**unverified**). Eligibility/deadline: **unverified** for A231201; none for generic OEIS work.
- Status: conjectures as stated in OEIS comments; openness per entry **unverified** until literature check.
- Sources: https://oeis.org/A004001/internal ; https://math.llm-reading.com/en/open-problems/fc-bb5eea27e38b2f3a ; collection overview https://cairn-commons.com/collections/oeis
- Date checked: 2026-12-15. Achievability: medium for counterexample search / special cases; proof difficulty unknown per conjecture.

### 5. Formalize a known elementary theorem end-to-end (statement fidelity exercise)
- What: pick a textbook theorem with a short standard proof, formalize in Lean 4 + Mathlib with `#print axioms` audit (standard axioms only), human-readable statement matching the Lean statement, and independent rebuild. This builds the verification pipeline that every harder target depends on. Candidate selection must include a prior-work check (Mathlib/Compfiles may already contain it — if so, it is a reproduction exercise, not a novel formalization, and must be labelled as such).
- Reward: none. Eligibility: n/a. Deadline: none (internal milestone).
- Status: internal target; novelty **unverified** by design until prior-work check recorded.
- Sources (method references): https://reservoir.lean-lang.org/@dwrensha/compfiles ; https://leanprover-community.github.io/lean3/undergrad_todo.html
- Date checked: 2026-12-15. Achievability: high.

## Selection protocol (applies to every target)

1. Record primary source URL, exact statement, and date checked.
2. Literature/prior-work search recorded before claiming openness or novelty; otherwise label **unverified**.
3. Lean statement reviewed for fidelity (quantifiers, edge cases) by a second pass/agent.
4. Accepted proof = clean `lake build`, zero `sorry`, `#print axioms` shows only standard axioms, independent rebuild.
5. Prize eligibility is the sponsor's decision; publication requirements (Clay ≥2 years + qualifying outlet; Beal/Erdős peer-reviewed journal) are part of the timeline, not an afterthought.
