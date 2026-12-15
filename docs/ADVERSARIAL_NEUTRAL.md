# Adversarial neutral profile — Gegenprofil ohne Oracle

DE: Kein Solver, Modell oder externes Claim ist eine Autorität.
EN: No solver, model or external claim is an authority.

## Principle / Prinzip

A proposer (human, AI, search program) only proposes. Trust comes
from independent, reproducible checks of the **exact** proposition:

1. Source statement verbatim + source + date checked.
2. Statement-fidelity: Lean proposition vs source, hash recorded.
3. Lean kernel check, exit code recorded.
4. `#print axioms` readout; any `sorryAx` rejects the claim.
5. Bounded counterexample search; absence within bound is **not** a proof.
6. Assumption audit: every hidden assumption voids or conditions the claim.
7. Independent re-check, not by the author.
8. Label `claimed / unverified` until refereed/sponsor acceptance.

## Implementation

`src/hcsmath/adversarial.py::neutral_profile` flags
`sorry/admit/sorryAx/native_decide/axiom` tokens and oracle phrases
("solver proved", "model proved", …), records statement/Lean hashes,
assumptions and the checklist above. Its verdict can never be
"verified" — by design. Only kernel evidence in
[VERIFIED_RESULTS.md](../VERIFIED_RESULTS.md) can carry that label,
and only for the exact proposition.

## Gegenprofil template (per result)

| Field | Entry |
|---|---|
| Exact proposition | (copy from Lean file) |
| Source + date | |
| Fidelity risk | predicate/definition differences, quantifier scope |
| Counterexample search | bound, result, explicitly not a proof |
| Assumptions | none / list |
| Axioms | readout, no sorryAx |
| Independent check | who/what, command, exit code |
| Status | formally_verified (exact only) / claimed-unverified / conjecture |
