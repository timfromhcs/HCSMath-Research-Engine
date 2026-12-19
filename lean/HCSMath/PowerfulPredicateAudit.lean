/-
  Audit of the bounded executable predicate used in Erdos137.
  The statement below concerns the implementation, not a counterexample
  to Erdős #137. See research/POWERFUL_PREDICATE_AUDIT_2026-12-19.md.
-/
import HCSMath.Erdos137
import Mathlib.Data.Nat.Prime.Defs

namespace HCSMath

set_option maxRecDepth 100000
set_option maxHeartbeats 2000000

/-- The finite budget can reject the square of a prime. -/
theorem powerfulFast_budget_example : isPowerfulFast (223 ^ 2) = false := by
  decide

/-- The only positive divisors of 223 are 1 and 223. -/
theorem divisors_223 (p : Nat) (hd : p ∣ 223) : p = 1 ∨ p = 223 := by
  have hle : p ≤ 223 := Nat.le_of_dvd (by decide) hd
  have h : ∀ i : Fin 224, i.val ∣ 223 → i.val = 1 ∨ i.val = 223 := by decide
  exact h ⟨p, by omega⟩ hd

theorem prime_223 : Nat.Prime 223 :=
  Nat.prime_def.mpr ⟨by decide, divisors_223⟩

/-- A nontrivial prime-like divisor of the square has its square dividing it.
    The multiplicative divisibility property is supplied explicitly. -/
theorem prime_square_powerful_example (p : Nat) (hp : 1 < p)
    (hprime : ∀ a b : Nat, p ∣ a * b → p ∣ a ∨ p ∣ b)
    (hd : p ∣ 223 ^ 2) : p ^ 2 ∣ 223 ^ 2 := by
  have hd' : p ∣ 223 * 223 := hd
  have h : p ∣ 223 := (hprime 223 223 hd').elim id id
  rcases divisors_223 p h with he | he
  · omega
  · subst p
    exact ⟨1, by simp⟩

/-- Product of `k` consecutive naturals beginning at `n`. -/
def consecutiveProduct (n k : Nat) : Nat :=
  (List.range k).foldl (fun acc i => acc * (n + i)) 1

/-- The prime 47 occurs exactly once in the product from 1 through 48. -/
theorem product_1_48_simple_divisor :
    47 ∣ consecutiveProduct 1 48 ∧ ¬ 47 ^ 2 ∣ consecutiveProduct 1 48 := by
  decide

/-- The only positive divisors of 47 are 1 and 47. -/
theorem divisors_47 (p : Nat) (hd : p ∣ 47) : p = 1 ∨ p = 47 := by
  have hle : p ≤ 47 := Nat.le_of_dvd (by decide) hd
  have h : ∀ i : Fin 48, i.val ∣ 47 → i.val = 1 ∨ i.val = 47 := by decide
  exact h ⟨p, by omega⟩ hd

end HCSMath

#print axioms HCSMath.powerfulFast_budget_example
#print axioms HCSMath.divisors_223
#print axioms HCSMath.prime_223
#print axioms HCSMath.prime_square_powerful_example
#print axioms HCSMath.product_1_48_simple_divisor
#print axioms HCSMath.divisors_47
