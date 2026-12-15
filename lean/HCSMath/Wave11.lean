/-
  HCSMath.Wave11 — core-Lean elementary theorems (Wave 11).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave11.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/List/Bool/Int/Option/Prod lemmas in
  Lean core / Mathlib; these are pipeline corpus theorems, not new
  results.
-/

namespace HCSMath

theorem eq_zero_of_not_pos_wave11 {a : Nat} (h : ¬ 0 < a) : a = 0 := by
  omega

theorem pos_of_ne_zero_wave11 {a : Nat} (h : a ≠ 0) : 0 < a := by
  omega

theorem add_lt_add_left_wave11 {a b : Nat} (h : a < b) (c : Nat) :
    c + a < c + b := by omega

theorem min_comm_wave11 (a b : Nat) : min a b = min b a := by omega

theorem max_comm_wave11 (a b : Nat) : max a b = max b a := by omega

theorem gcd_comm_wave11 (a b : Nat) : Nat.gcd a b = Nat.gcd b a :=
  Nat.gcd_comm a b

theorem bool_not_not_wave11 (b : Bool) : (!(!b)) = b := by
  cases b <;> rfl

theorem bool_and_self_wave11 (b : Bool) : (b && b) = b := by
  cases b <;> rfl

theorem option_map_id_wave11 (o : Option Nat) : o.map id = o := by
  cases o <;> rfl

theorem option_map_some_wave11 (a : Nat) :
    (Option.some a).map Nat.succ = Option.some (Nat.succ a) := rfl

theorem prod_fst_snd_wave11 (p : Nat × Nat) : (p.1, p.2) = p := by
  cases p; rfl

theorem int_add_comm_wave11 (a b : Int) : a + b = b + a := by omega

end HCSMath

#print axioms HCSMath.eq_zero_of_not_pos_wave11
#print axioms HCSMath.pos_of_ne_zero_wave11
#print axioms HCSMath.add_lt_add_left_wave11
#print axioms HCSMath.min_comm_wave11
#print axioms HCSMath.max_comm_wave11
#print axioms HCSMath.gcd_comm_wave11
#print axioms HCSMath.bool_not_not_wave11
#print axioms HCSMath.bool_and_self_wave11
#print axioms HCSMath.option_map_id_wave11
#print axioms HCSMath.option_map_some_wave11
#print axioms HCSMath.prod_fst_snd_wave11
#print axioms HCSMath.int_add_comm_wave11
