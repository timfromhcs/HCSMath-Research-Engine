/-
  HCSMath.Wave13 — core-Lean elementary theorems (Wave 13).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave13.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/Bool/Int/Option/List lemmas in
  Lean core / Mathlib; these are pipeline corpus theorems, not new
  results.
-/

namespace HCSMath

theorem le_of_lt_wave13 {a b : Nat} (h : a < b) : a ≤ b := by omega

theorem add_lt_add_right_wave13 {a b : Nat} (h : a < b) (c : Nat) :
    a + c < b + c := by omega

theorem lt_add_one_wave13 (a : Nat) : a < a + 1 := by omega

theorem max_le_wave13 {a b c : Nat} (h1 : a ≤ c) (h2 : b ≤ c) :
    max a b ≤ c := by omega

theorem gcd_dvd_right_wave13 (a b : Nat) : Nat.gcd a b ∣ b :=
  Nat.gcd_dvd_right a b

theorem bool_or_true_wave13 (b : Bool) : (b || true) = true := by
  cases b <;> rfl

theorem bool_and_comm_wave13 (a b : Bool) : (a && b) = (b && a) := by
  cases a <;> cases b <;> rfl

theorem list_length_singleton_wave13 (a : Nat) : [a].length = 1 := rfl

theorem option_getD_none_wave13 (d : Nat) :
    (Option.none : Option Nat).getD d = d := rfl

theorem option_isNone_none_wave13 :
    (Option.none : Option Nat).isNone = true := rfl

theorem int_add_assoc_wave13 (a b c : Int) :
    a + b + c = a + (b + c) := Int.add_assoc a b c

theorem int_mul_one_wave13 (a : Int) : a * 1 = a := Int.mul_one a

end HCSMath

#print axioms HCSMath.le_of_lt_wave13
#print axioms HCSMath.add_lt_add_right_wave13
#print axioms HCSMath.lt_add_one_wave13
#print axioms HCSMath.max_le_wave13
#print axioms HCSMath.gcd_dvd_right_wave13
#print axioms HCSMath.bool_or_true_wave13
#print axioms HCSMath.bool_and_comm_wave13
#print axioms HCSMath.list_length_singleton_wave13
#print axioms HCSMath.option_getD_none_wave13
#print axioms HCSMath.option_isNone_none_wave13
#print axioms HCSMath.int_add_assoc_wave13
#print axioms HCSMath.int_mul_one_wave13
