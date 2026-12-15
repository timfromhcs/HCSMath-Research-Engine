/-
  HCSMath.Wave9 — core-Lean elementary theorems (Wave 9).

  No Mathlib import; check standalone:
      lean lean/HCSMath/Wave9.lean
  Elementary, well-known mathematics; no novelty claimed. Formally
  verified only for the exact propositions stated, once the Lean
  kernel accepts this file and the axiom audit shows no placeholder
  axiom. Prior art: standard Nat/List/Bool/Int lemmas in Lean core /
  Mathlib; these are pipeline corpus theorems, not new results.
-/

namespace HCSMath

theorem le_add_right_wave9 (a b : Nat) : a ≤ a + b := by omega

theorem le_add_left_wave9 (a b : Nat) : b ≤ a + b := by omega

theorem add_assoc_wave9 (a b c : Nat) : (a + b) + c = a + (b + c) := by omega

theorem mul_zero_wave9 (a : Nat) : a * 0 = 0 := by simp

theorem zero_mul_wave9 (a : Nat) : 0 * a = 0 := by simp

theorem mul_add_wave9 (a b c : Nat) : a * (b + c) = a * b + a * c :=
  Nat.left_distrib a b c

theorem add_mul_wave9 (a b c : Nat) : (a + b) * c = a * c + b * c :=
  Nat.right_distrib a b c

theorem list_length_append_wave9 (xs ys : List Nat) :
    (xs ++ ys).length = xs.length + ys.length := by
  simp

theorem list_reverse_reverse_wave9 (xs : List Nat) :
    xs.reverse.reverse = xs := by
  simp

theorem bool_or_false_wave9 (b : Bool) : (b || false) = b := by
  cases b <;> rfl

theorem int_add_neg_wave9 (a : Int) : a + (-a) = 0 := by omega

theorem div_le_self_wave9 (n m : Nat) : n / m ≤ n :=
  Nat.div_le_self n m

end HCSMath

#print axioms HCSMath.le_add_right_wave9
#print axioms HCSMath.le_add_left_wave9
#print axioms HCSMath.add_assoc_wave9
#print axioms HCSMath.mul_zero_wave9
#print axioms HCSMath.zero_mul_wave9
#print axioms HCSMath.mul_add_wave9
#print axioms HCSMath.add_mul_wave9
#print axioms HCSMath.list_length_append_wave9
#print axioms HCSMath.list_reverse_reverse_wave9
#print axioms HCSMath.bool_or_false_wave9
#print axioms HCSMath.int_add_neg_wave9
#print axioms HCSMath.div_le_self_wave9
