/-
  HCSMath.Wave6 — core-Lean elementary theorems (Wave 6, auto-release round).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave6.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder axiom.
-/

namespace HCSMath

/-- Doubling a natural number. -/
def doubleNat (n : Nat) : Nat := n + n

theorem doubleNat_eq_two_mul (n : Nat) : doubleNat n = 2 * n := by
  simp [doubleNat]; omega

theorem even_doubleNat (n : Nat) : ∃ k, doubleNat n = 2 * k :=
  ⟨n, doubleNat_eq_two_mul n⟩

theorem succ_ne_self (n : Nat) : n + 1 ≠ n := by omega

theorem le_succ_self (n : Nat) : n ≤ n + 1 := by omega

theorem add_le_add_right_nat {a b : Nat} (h : a ≤ b) (c : Nat) :
    a + c ≤ b + c := by omega

theorem mul_le_mul_left_nat {a b : Nat} (h : a ≤ b) (c : Nat) :
    c * a ≤ c * b := Nat.mul_le_mul_left c h

theorem dvd_mul_right_nat (a b : Nat) : a ∣ a * b := ⟨b, rfl⟩

theorem dvd_add_nat_wave6 {a b c : Nat} (hb : a ∣ b) (hc : a ∣ c) :
    a ∣ b + c := by
  obtain ⟨x, rfl⟩ := hb
  obtain ⟨y, rfl⟩ := hc
  exact ⟨x + y, by simp [Nat.mul_add]⟩

theorem pow_one_nat_wave6 (n : Nat) : n ^ 1 = n := by simp

theorem sq_nonneg_nat_wave6 (n : Nat) : 0 ≤ n * n := Nat.zero_le _

theorem list_length_append_wave6 (xs ys : List Nat) :
    (xs ++ ys).length = xs.length + ys.length :=
  List.length_append

theorem list_reverse_reverse_wave6 (xs : List Nat) :
    xs.reverse.reverse = xs :=
  List.reverse_reverse xs

end HCSMath

#print axioms HCSMath.doubleNat_eq_two_mul
#print axioms HCSMath.even_doubleNat
#print axioms HCSMath.succ_ne_self
#print axioms HCSMath.le_succ_self
#print axioms HCSMath.add_le_add_right_nat
#print axioms HCSMath.mul_le_mul_left_nat
#print axioms HCSMath.dvd_mul_right_nat
#print axioms HCSMath.dvd_add_nat_wave6
#print axioms HCSMath.pow_one_nat_wave6
#print axioms HCSMath.sq_nonneg_nat_wave6
#print axioms HCSMath.list_length_append_wave6
#print axioms HCSMath.list_reverse_reverse_wave6
