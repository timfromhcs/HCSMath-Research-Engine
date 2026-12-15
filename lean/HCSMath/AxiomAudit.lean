/-
  HCSMath.AxiomAudit — axiom audit for the core-Lean theorems.

  Run with (from lean/, after `lake build`, or standalone with
  HCSMath.Basic compiled to an olean on LEAN_PATH):

      lake env lean HCSMath/AxiomAudit.lean

  Every theorem below must depend only on the standard Lean axioms
  (`propext`, `Classical.choice`, `Quot.sound`) or on no axioms at
  all. Any appearance of the placeholder axiom means the corresponding result is
  NOT formally verified and must be removed from VERIFIED_RESULTS.md.

  This file is deliberately not imported by HCSMath.lean, so the
  audit output is produced on demand rather than on every build.
  Mathlib-dependent theorems are audited at the end of
  HCSMath/MathlibExamples.lean.
-/

import HCSMath.Basic

#print axioms HCSMath.add_comm_nat
#print axioms HCSMath.add_assoc_nat
#print axioms HCSMath.zero_add_nat
#print axioms HCSMath.add_zero_nat
#print axioms HCSMath.mul_comm_nat
#print axioms HCSMath.mul_assoc_nat
#print axioms HCSMath.one_mul_nat
#print axioms HCSMath.mul_one_nat
#print axioms HCSMath.dvd_refl_nat
#print axioms HCSMath.add_self_eq_two_mul_nat
#print axioms HCSMath.le_refl_nat
#print axioms HCSMath.lt_succ_self_nat
#print axioms HCSMath.add_le_add_nat
