/-
  HCSMath.Wave17 — elementary exact number-theory and algebra identities.

  Pure core Lean 4 (zero Mathlib imports). Checked locally with Lean 4.33.1;
  pinned Lean 4.36.0 / CI verification remains pending until run on that
  toolchain. No novelty is claimed.
-/

namespace HCSMath

/-- The gcd of any natural number with itself is itself. -/
theorem wave17_gcd_self (n : Nat) : Nat.gcd n n = n :=
  Nat.gcd_self n

/-- Greatest common divisor is commutative on natural numbers. -/
theorem wave17_gcd_comm (a b : Nat) : Nat.gcd a b = Nat.gcd b a :=
  Nat.gcd_comm a b

/-- Least common multiple is commutative on natural numbers. -/
theorem wave17_lcm_comm (a b : Nat) : Nat.lcm a b = Nat.lcm b a :=
  Nat.lcm_comm a b

/-- Exponent addition law on natural numbers. -/
theorem wave17_pow_add (a m n : Nat) : a ^ (m + n) = a ^ m * a ^ n :=
  Nat.pow_add a m n

/-- Exponent multiplication law on natural numbers. -/
theorem wave17_pow_mul (a m n : Nat) : a ^ (m * n) = (a ^ m) ^ n :=
  Nat.pow_mul a m n

/-- Difference of squares identity on natural numbers for `b ≤ a`. -/
theorem wave17_sq_diff_factor (a b : Nat) (h : b ≤ a) :
    (a + b) * (a - b) = a * a - b * b := by
  have h1 : b * b ≤ b * a := Nat.mul_le_mul_left b h
  have h2 : a * b ≤ a * a := Nat.mul_le_mul_left a h
  have hcomm : b * a = a * b := Nat.mul_comm b a
  rw [Nat.add_mul, Nat.mul_sub_left_distrib, Nat.mul_sub_left_distrib, hcomm]
  omega

end HCSMath

#print axioms HCSMath.wave17_gcd_self
#print axioms HCSMath.wave17_gcd_comm
#print axioms HCSMath.wave17_lcm_comm
#print axioms HCSMath.wave17_pow_add
#print axioms HCSMath.wave17_pow_mul
#print axioms HCSMath.wave17_sq_diff_factor
