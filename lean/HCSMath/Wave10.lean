/-
  HCSMath.Wave10 — core-Lean elementary theorems (Wave 10).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave10.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/List/Bool/Int lemmas in Lean core /
  Mathlib; these are pipeline corpus theorems, not new results.
-/

namespace HCSMath

theorem sub_self_wave10 (a : Nat) : a - a = 0 := by omega

theorem sub_zero_wave10 (a : Nat) : a - 0 = a := by omega

theorem add_eq_zero_left_wave10 {a b : Nat} (h : a + b = 0) : a = 0 := by
  omega

theorem le_antisymm_wave10 {a b : Nat} (h1 : a ≤ b) (h2 : b ≤ a) :
    a = b := by omega

theorem lt_irrefl_wave10 (a : Nat) : ¬ a < a := by omega

theorem succ_add_wave10 (a b : Nat) :
    Nat.succ a + b = Nat.succ (a + b) := by omega

theorem add_succ_wave10 (a b : Nat) :
    a + Nat.succ b = Nat.succ (a + b) := by omega

theorem list_map_id_wave10 (xs : List Nat) : xs.map id = xs := by
  simp

theorem list_append_nil_wave10 (xs : List Nat) : xs ++ [] = xs := by
  simp

theorem bool_and_true_wave10 (b : Bool) : (b && true) = b := by
  cases b <;> rfl

theorem int_neg_neg_wave10 (a : Int) : -(-a) = a := by omega

theorem dvd_add_wave10 {a b c : Nat} (h1 : a ∣ b) (h2 : a ∣ c) :
    a ∣ b + c :=
  Nat.dvd_add h1 h2

end HCSMath

#print axioms HCSMath.sub_self_wave10
#print axioms HCSMath.sub_zero_wave10
#print axioms HCSMath.add_eq_zero_left_wave10
#print axioms HCSMath.le_antisymm_wave10
#print axioms HCSMath.lt_irrefl_wave10
#print axioms HCSMath.succ_add_wave10
#print axioms HCSMath.add_succ_wave10
#print axioms HCSMath.list_map_id_wave10
#print axioms HCSMath.list_append_nil_wave10
#print axioms HCSMath.bool_and_true_wave10
#print axioms HCSMath.int_neg_neg_wave10
#print axioms HCSMath.dvd_add_wave10
