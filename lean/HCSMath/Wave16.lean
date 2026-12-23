/-
  HCSMath.Wave16 — Q-V17-24 elementary sub-lemmas.

  These are general, exact natural-number statements. They are elementary
  restatements for pipeline and kernel-audit evidence; no novelty is claimed.
  Check from the repository root with `lake build HCSMath.Wave16` and audit the
  declarations with `scripts/axiom_sweep.py`.
-/

namespace HCSMath

/-- Reassociating and swapping the last two summands. -/
theorem wave16_add_swap_middle (a b c : Nat) : a + b + c = a + c + b := by
  omega

/-- Multiplication distributes over adding one on the right. -/
theorem wave16_mul_add_one (a b : Nat) : a * (b + 1) = a * b + a := by
  rw [Nat.mul_add, Nat.mul_one]

/-- Natural-number division and remainder reconstruct the dividend. -/
theorem wave16_mod_add_div (a b : Nat) : a % b + b * (a / b) = a := by
  exact Nat.mod_add_div a b

/-- A common right factor factors out of a gcd. -/
theorem wave16_gcd_mul_right (a b c : Nat) : Nat.gcd (a * c) (b * c) = Nat.gcd a b * c := by
  exact Nat.gcd_mul_right a c b

/-- The successor-power recurrence for natural numbers. -/
theorem wave16_pow_succ (a n : Nat) : a ^ (n + 1) = a ^ n * a := by
  simpa [Nat.succ_eq_add_one] using Nat.pow_succ a n

end HCSMath

#print axioms HCSMath.wave16_add_swap_middle
#print axioms HCSMath.wave16_mul_add_one
#print axioms HCSMath.wave16_mod_add_div
#print axioms HCSMath.wave16_gcd_mul_right
#print axioms HCSMath.wave16_pow_succ
