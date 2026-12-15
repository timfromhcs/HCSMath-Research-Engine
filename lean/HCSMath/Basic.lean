/-
  HCSMath.Basic — core-Lean foundation theorems.

  This file intentionally has NO Mathlib import, so it can be checked
  standalone with a bare Lean toolchain:

      lean lean/HCSMath/Basic.lean        -- from the repository root
      lean HCSMath/Basic.lean             -- from lean/

  A theorem in this file counts as *formally verified* only for the
  exact proposition stated here, and only once the Lean kernel has
  accepted this file with no placeholder proofs (see ../VERIFIED_RESULTS.md
  for the recorded check). These are elementary, well-known facts about
  natural numbers, restated as a smoke test of the pipeline — no novelty
  is claimed for any of them.
-/

namespace HCSMath

/-- Addition of natural numbers is commutative. -/
theorem add_comm_nat (a b : Nat) : a + b = b + a :=
  Nat.add_comm a b

/-- Addition of natural numbers is associative. -/
theorem add_assoc_nat (a b c : Nat) : a + b + c = a + (b + c) :=
  Nat.add_assoc a b c

/-- Zero is a left identity for addition. -/
theorem zero_add_nat (a : Nat) : 0 + a = a :=
  Nat.zero_add a

/-- Zero is a right identity for addition. -/
theorem add_zero_nat (a : Nat) : a + 0 = a :=
  Nat.add_zero a

/-- Multiplication of natural numbers is commutative. -/
theorem mul_comm_nat (a b : Nat) : a * b = b * a :=
  Nat.mul_comm a b

/-- Multiplication of natural numbers is associative. -/
theorem mul_assoc_nat (a b c : Nat) : a * b * c = a * (b * c) :=
  Nat.mul_assoc a b c

/-- One is a left identity for multiplication. -/
theorem one_mul_nat (a : Nat) : 1 * a = a :=
  Nat.one_mul a

/-- One is a right identity for multiplication. -/
theorem mul_one_nat (a : Nat) : a * 1 = a :=
  Nat.mul_one a

/-- Every natural number divides itself. -/
theorem dvd_refl_nat (a : Nat) : a ∣ a :=
  ⟨1, (Nat.mul_one a).symm⟩

/-- Doubling: `a + a = 2 * a`. Proved by `omega`; the resulting proof
    term is still checked by the Lean kernel. -/
theorem add_self_eq_two_mul_nat (a : Nat) : a + a = 2 * a := by
  omega

/-- Every natural number is at most itself. -/
theorem le_refl_nat (a : Nat) : a ≤ a :=
  Nat.le_refl a

/-- Every natural number is strictly less than its successor. -/
theorem lt_succ_self_nat (a : Nat) : a < a + 1 :=
  Nat.lt_succ_self a

/-- Addition is monotone in both arguments (core lemma, restated). -/
theorem add_le_add_nat {a b c d : Nat} (h₁ : a ≤ b) (h₂ : c ≤ d) :
    a + c ≤ b + d :=
  Nat.add_le_add h₁ h₂

end HCSMath
