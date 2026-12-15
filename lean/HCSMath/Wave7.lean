/-
  HCSMath.Wave7 — core-Lean elementary theorems (Wave 7).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave7.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/List lemmas in Lean core / Mathlib;
  these are pipeline corpus theorems, not new results.
-/

namespace HCSMath

theorem mul_zero_wave7 (n : Nat) : n * 0 = 0 := Nat.mul_zero n

theorem zero_mul_wave7 (n : Nat) : 0 * n = 0 := Nat.zero_mul n

theorem pow_zero_wave7 (n : Nat) : n ^ 0 = 1 := rfl

theorem pow_two_wave7 (n : Nat) : n ^ 2 = n * n := by
  rw [Nat.pow_succ, Nat.pow_one]

theorem add_right_comm_wave7 (a b c : Nat) :
    a + b + c = a + c + b := by omega

theorem mul_add_wave7 (a b c : Nat) :
    a * (b + c) = a * b + a * c := Nat.mul_add a b c

theorem add_mul_wave7 (a b c : Nat) :
    (a + b) * c = a * c + b * c := Nat.add_mul a b c

theorem le_add_right_wave7 (a b : Nat) : a ≤ a + b := by omega

theorem lt_succ_of_le_wave7 {a b : Nat} (h : a ≤ b) : a < b + 1 := by
  omega

theorem dvd_mul_left_wave7 (a b : Nat) : a ∣ b * a := ⟨b, by
  rw [Nat.mul_comm]⟩

theorem sub_self_wave7 (n : Nat) : n - n = 0 := Nat.sub_self n

theorem list_length_nil_wave7 : ([] : List Nat).length = 0 := rfl

theorem list_length_cons_wave7 (x : Nat) (xs : List Nat) :
    (x :: xs).length = xs.length + 1 := rfl

theorem int_add_self_wave7 (a : Int) : a + a = 2 * a := by
  omega

end HCSMath

#print axioms HCSMath.mul_zero_wave7
#print axioms HCSMath.zero_mul_wave7
#print axioms HCSMath.pow_zero_wave7
#print axioms HCSMath.pow_two_wave7
#print axioms HCSMath.add_right_comm_wave7
#print axioms HCSMath.mul_add_wave7
#print axioms HCSMath.add_mul_wave7
#print axioms HCSMath.le_add_right_wave7
#print axioms HCSMath.lt_succ_of_le_wave7
#print axioms HCSMath.dvd_mul_left_wave7
#print axioms HCSMath.sub_self_wave7
#print axioms HCSMath.list_length_nil_wave7
#print axioms HCSMath.list_length_cons_wave7
#print axioms HCSMath.int_add_self_wave7
