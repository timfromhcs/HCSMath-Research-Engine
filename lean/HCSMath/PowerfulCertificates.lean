/-
  The mathematical predicate below follows the prime-divisor definition
  recorded in research/POWERFUL_PREDICATE_AUDIT_2026-12-19.md.
  The modular fold models the residue calculation in powerful_witness.py.
-/
import HCSMath.PowerfulPredicateAudit
import Mathlib.Data.Nat.Prime.Defs

namespace HCSMath

/-- Every prime divisor of `n` occurs at least twice. This predicate also
    holds for 0 and 1. Apply it to positive products for the usual definition
    of a powerful number. -/
def PowerfulByPrimes (n : Nat) : Prop :=
  ∀ p : Nat, p.Prime → p ∣ n → p ^ 2 ∣ n

theorem powerful_223_square : PowerfulByPrimes (223 ^ 2) := by
  intro p hp hd
  exact prime_square_powerful_example p hp.one_lt
    (fun _ _ h => hp.dvd_mul.mp h) hd

/-- A prime occurring exactly once rules out powerfulness. -/
theorem not_powerful_of_simple_prime {n p : Nat} (hp : p.Prime)
    (hd : p ∣ n) (hs : ¬ p ^ 2 ∣ n) : ¬ PowerfulByPrimes n := by
  intro h
  exact hs (h p hp hd)

/-- Reducing after each multiplication preserves the final residue. -/
theorem foldl_mod_mul (xs : List Nat) (f : Nat → Nat) (m a : Nat) :
    xs.foldl (fun x i => x * f i % m) (a % m) =
      (xs.foldl (fun x i => x * f i) a) % m := by
  induction xs generalizing a with
  | nil => rfl
  | cons b bs ih =>
    simpa only [List.foldl_cons, Nat.mod_mul_mod] using ih (a * f b)

/-- Residue of a consecutive product, computed with bounded intermediates. -/
def productResidue (n k m : Nat) : Nat :=
  (List.range k).foldl (fun acc i => acc * (n + i) % m) (1 % m)

theorem productResidue_eq (n k m : Nat) :
    productResidue n k m = consecutiveProduct n k % m :=
  foldl_mod_mul (List.range k) (fun i => n + i) m 1

/-- A checked pair of residues certifies non-powerfulness of the product. -/
theorem not_powerful_of_product_residues {n k p : Nat} (hp : p.Prime)
    (hd : productResidue n k p = 0)
    (hs : productResidue n k (p ^ 2) ≠ 0) :
    ¬ PowerfulByPrimes (consecutiveProduct n k) := by
  apply not_powerful_of_simple_prime hp
  · exact Nat.dvd_iff_mod_eq_zero.mpr ((productResidue_eq n k p) ▸ hd)
  · intro h
    apply hs
    rw [productResidue_eq]
    exact Nat.dvd_iff_mod_eq_zero.mp h

/-- The length-48 example also excludes mathematical powerfulness. -/
theorem not_powerful_product_1_48 : ¬ PowerfulByPrimes (consecutiveProduct 1 48) := by
  have hp : Nat.Prime 47 := Nat.prime_def.mpr ⟨by decide, divisors_47⟩
  exact not_powerful_of_simple_prime hp product_1_48_simple_divisor.1
    product_1_48_simple_divisor.2

end HCSMath

#print axioms HCSMath.powerful_223_square
#print axioms HCSMath.not_powerful_of_simple_prime
#print axioms HCSMath.foldl_mod_mul
#print axioms HCSMath.productResidue_eq
#print axioms HCSMath.not_powerful_of_product_residues
#print axioms HCSMath.not_powerful_product_1_48
