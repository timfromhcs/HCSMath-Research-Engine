/-
  HCSMath.Wave12 — core-Lean elementary theorems (Wave 12).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave12.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/Bool/Int/Option lemmas in
  Lean core / Mathlib; these are pipeline corpus theorems, not new
  results.
-/

namespace HCSMath

theorem le_trans_wave12 {a b c : Nat} (h1 : a ≤ b) (h2 : b ≤ c) :
    a ≤ c := by omega

theorem lt_trans_wave12 {a b c : Nat} (h1 : a < b) (h2 : b < c) :
    a < c := by omega

theorem add_le_add_left_wave12 {a b : Nat} (h : a ≤ b) (c : Nat) :
    c + a ≤ c + b := by omega

theorem min_le_right_wave12 (a b : Nat) : min a b ≤ b := by omega

theorem le_max_right_wave12 (a b : Nat) : b ≤ max a b := by omega

theorem gcd_dvd_left_wave12 (a b : Nat) : Nat.gcd a b ∣ a :=
  Nat.gcd_dvd_left a b

theorem bool_or_self_wave12 (b : Bool) : (b || b) = b := by
  cases b <;> rfl

theorem bool_and_false_wave12 (b : Bool) : (b && false) = false := by
  cases b <;> rfl

theorem option_getD_some_wave12 (a d : Nat) :
    (Option.some a).getD d = a := rfl

theorem option_isSome_some_wave12 (a : Nat) :
    (Option.some a).isSome = true := rfl

theorem int_mul_comm_wave12 (a b : Int) : a * b = b * a :=
  Int.mul_comm a b

theorem int_sub_add_cancel_wave12 (a b : Int) : a - b + b = a := by
  omega

end HCSMath

#print axioms HCSMath.le_trans_wave12
#print axioms HCSMath.lt_trans_wave12
#print axioms HCSMath.add_le_add_left_wave12
#print axioms HCSMath.min_le_right_wave12
#print axioms HCSMath.le_max_right_wave12
#print axioms HCSMath.gcd_dvd_left_wave12
#print axioms HCSMath.bool_or_self_wave12
#print axioms HCSMath.bool_and_false_wave12
#print axioms HCSMath.option_getD_some_wave12
#print axioms HCSMath.option_isSome_some_wave12
#print axioms HCSMath.int_mul_comm_wave12
#print axioms HCSMath.int_sub_add_cancel_wave12
