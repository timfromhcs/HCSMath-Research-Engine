## YYYY-MM-DD — <author>: <target name>

Source statement (verbatim, checked YYYY-MM-DD):
"<verbatim quote>"

Source: <primary URL or bibliographic reference, accessed DATE>.
Cross-checks: <secondary source(s) or "none">.

Translation choices:
- domain / types:
- quantifier scope:
- conventions (truncation, division, signed vs unsigned):
- hypotheses added or omitted vs source (with reason):

### Structured fields (machine-checkable, plan V12 G22/G24)

| Field | Value |
|---|---|
| Qualified theorem name | `HCSMath.<name>` |
| File | `lean/HCSMath/<File>.lean` |
| Statement hash (proposition_hash) | `<sha256>` |
| Source locator (page / theorem no. / section) | `<e.g. erdosproblems.com/406, "Statement">` |
| Source checked (ISO date) | `YYYY-MM-DD` |
| Commit (code version) | `<git sha>` |
| Toolchain | `leanprover/lean4:v4.36.0`, Mathlib `<rev>` |
| Kernel evidence (command + exit code) | `lean <file>` / `lake build` -> exit 0 |
| CI run id (if any) | `<run id>` |
| Axiom footprint | `#print axioms` -> `[propext, Classical.choice, Quot.sound]` (or list) |
| Novelty search date + result | `YYYY-MM-DD` -> `none found` / `prior work: <cite>` |
| Scope / non-claims | `<what this does NOT prove>` |
| Prize trace id (if prize-adjacent) | `research/prize_trace/<id>.md` (G23) |
| Eligibility label (G25) | `ineligible` \| `potentially_eligible_pending_review` |
| Reviewer / fidelity verdict | `<name>, date, verdict>` (author != reviewer) |

### Formalization mapping (required when formalizing a *known* result, G24)

| Source proof step | Lean declaration / tactic | Notes |
|---|---|---|
| `<step 1 of the published proof>` | `HCSMath.<lemma>` | `<translation or gap>` |
| `<step 2>` | `<...>` | `<...>` |

Formalized in: lean/HCSMath/<File>.lean following
docs/PROOF_DOCUMENTATION.md. Status at writing: `pending_verification` until the
CI kernel check; no novelty claimed unless sourced above. A kernel-checked
formalization of someone else's proof is labelled as a formalization, never as a
new result (G26).