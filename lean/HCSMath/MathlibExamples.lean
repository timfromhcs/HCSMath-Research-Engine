/-
  HCSMath.MathlibExamples — Mathlib-dependent foundation theorems.

  Unlike HCSMath.Basic, this file imports Mathlib and therefore can
  only be checked after Mathlib oleans are available:

      cd lean && lake exe cache get && lake build

  Status (2026-12-15, Wave 2): PENDING_VERIFICATION. No local Mathlib
  clone/build was performed in Wave 2 (heavy); these theorems must not
  be described as formally verified until CI (or a local `lake build`)
  has kernel-checked this exact file. They are elementary, well-known
  facts used as a pipeline smoke test — no novelty is claimed.
-/

import Mathlib

namespace HCSMath

/-- Two is prime (Mathlib's `Nat.prime_two`). -/
theorem prime_two : Nat.Prime 2 :=
  Nat.prime_two

/-- Three is prime, proved by Mathlib's `norm_num`. -/
theorem prime_three : Nat.Prime 3 := by
  norm_num

/-- Five is prime, proved by Mathlib's `norm_num`. -/
theorem prime_five : Nat.Prime 5 := by
  norm_num

/-- The sum of two even natural numbers is even. -/
theorem even_add_even {a b : Nat} (ha : Even a) (hb : Even b) :
    Even (a + b) :=
  Even.add ha hb

end HCSMath

-- Axiom audit for the Mathlib-dependent theorems above. Output is
-- printed during `lake build`; record it in VERIFIED_RESULTS.md
-- before claiming formal verification. Expected: only the standard
-- axioms (propext, Classical.choice, Quot.sound) or none — never
-- the placeholder axiom.
#print axioms HCSMath.prime_two
#print axioms HCSMath.prime_three
#print axioms HCSMath.prime_five
#print axioms HCSMath.even_add_even
