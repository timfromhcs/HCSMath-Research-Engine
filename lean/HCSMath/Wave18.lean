/-
  HCSMath.Wave18 — elementary exact divisibility, modular arithmetic, and
  algebraic identities.

  Pure core Lean 4 (zero Mathlib imports). Checked locally with Lean 4.33.1;
  pinned Lean 4.36.0 / CI verification remains pending until run on that
  toolchain. No novelty is claimed.
-/

namespace HCSMath

/-- Divisibility is reflexive on natural numbers. -/
theorem wave18_dvd_refl (n : Nat) : n ∣ n :=
  Nat.dvd_refl n

/-- Divisibility is transitive on natural numbers. -/
theorem wave18_dvd_trans (a b c : Nat) (hab : a ∣ b) (hbc : b ∣ c) : a ∣ c :=
  Nat.dvd_trans hab hbc

/-- Divisibility is closed under addition on natural numbers. -/
theorem wave18_dvd_add (a b c : Nat) (hab : a ∣ b) (hac : a ∣ c) : a ∣ b + c :=
  Nat.dvd_add hab hac

/-- Modulo is idempotent on natural numbers. -/
theorem wave18_mod_mod (a m : Nat) : a % m % m = a % m :=
  Nat.mod_mod a m

/-- Binomial square expansion identity on natural numbers. -/
theorem wave18_sq_add (a b : Nat) :
    (a + b) * (a + b) = a * a + 2 * (a * b) + b * b := by
  rw [Nat.add_mul, Nat.mul_add, Nat.mul_add, Nat.mul_comm b a]
  omega

/-- The gcd of 1 with any natural number is 1. -/
theorem wave18_gcd_one_left (n : Nat) : Nat.gcd 1 n = 1 :=
  Nat.gcd_one_left n

end HCSMath

#print axioms HCSMath.wave18_dvd_refl
#print axioms HCSMath.wave18_dvd_trans
#print axioms HCSMath.wave18_dvd_add
#print axioms HCSMath.wave18_mod_mod
#print axioms HCSMath.wave18_sq_add
#print axioms HCSMath.wave18_gcd_one_left
