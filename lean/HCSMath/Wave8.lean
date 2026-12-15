/-
  HCSMath.Wave8 — core-Lean elementary theorems (Wave 8).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave8.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/List/Int lemmas in Lean core /
  Mathlib; these are pipeline corpus theorems, not new results.
-/

namespace HCSMath

theorem min_le_left_wave8 (a b : Nat) : min a b ≤ a := by omega

theorem le_max_left_wave8 (a b : Nat) : a ≤ max a b := by omega

theorem add_sub_cancel_wave8 (a b : Nat) : a + b - b = a := by omega

theorem sub_le_wave8 (a b : Nat) : a - b ≤ a := by omega

theorem one_pow_wave8 (n : Nat) : 1 ^ n = 1 := by
  induction n with
  | zero => rfl
  | succ k ih => rw [Nat.pow_succ, ih, Nat.mul_one]

theorem zero_pow_succ_wave8 (n : Nat) : 0 ^ (n + 1) = 0 := by
  rw [Nat.pow_succ, Nat.mul_zero]

theorem list_append_nil_wave8 (xs : List Nat) : xs ++ [] = xs := by
  simp

theorem bool_and_true_wave8 (b : Bool) : (b && true) = b := by
  cases b <;> rfl

theorem int_neg_neg_wave8 (a : Int) : -(-a) = a := by omega

theorem int_sub_self_wave8 (a : Int) : a - a = 0 := by omega

theorem one_dvd_wave8 (n : Nat) : 1 ∣ n := ⟨n, by simp⟩

theorem mod_lt_wave8 (n m : Nat) (h : 0 < m) : n % m < m :=
  Nat.mod_lt n h

end HCSMath

#print axioms HCSMath.min_le_left_wave8
#print axioms HCSMath.le_max_left_wave8
#print axioms HCSMath.add_sub_cancel_wave8
#print axioms HCSMath.sub_le_wave8
#print axioms HCSMath.one_pow_wave8
#print axioms HCSMath.zero_pow_succ_wave8
#print axioms HCSMath.list_append_nil_wave8
#print axioms HCSMath.bool_and_true_wave8
#print axioms HCSMath.int_neg_neg_wave8
#print axioms HCSMath.int_sub_self_wave8
#print axioms HCSMath.one_dvd_wave8
#print axioms HCSMath.mod_lt_wave8
