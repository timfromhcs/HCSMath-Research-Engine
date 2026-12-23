import Mathlib.Algebra.BigOperators.Associated
import Mathlib.Data.Nat.Prime.Basic
import Mathlib.Data.Nat.GCD.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.Linarith

/-!
# Erdős #137 — general obstruction lemmas (P02, SHWTY 2)

Erdős Problem #137 asks: for `k ≥ 3`, can the product of `k` consecutive
positive integers ever be powerful (every prime divisor occurring with
exponent at least two)?

This file does **not** solve #137. It proves unconditional general
obstruction lemmas that any proof must use, with exact scope:

* a prime `p > k` divides at most one term of a length-`k` block;
* if such a prime divides its unique term exactly once
  (`p ∣ term`, `p ^ 2 ∤ term`), the whole block product is not powerful;
* in particular a block containing a prime term `> k` is not powerful;
* `k ≥ 3` is sharp: `8 * 9` is powerful.

December 2026 solution claims for #137 (conditional on spectral height
inequalities whose proofs are only partially reviewed) are recorded in
the companion research note and are **not** used here.
-/

namespace HCSMath.Erdos137General

/-- `n` is powerful if every prime divisor occurs with exponent ≥ 2. -/
def Powerful (n : ℕ) : Prop :=
  ∀ p : ℕ, p.Prime → p ∣ n → p ^ 2 ∣ n

/-- The exact general proposition of Erdős #137, stated, not proved.
Status: open in this repository; December 2026 claims are
`claimed / unverified` here (see research note). -/
def Erdos137Statement : Prop :=
  ∀ n k : ℕ, 3 ≤ k → ¬ Powerful (∏ i ∈ Finset.range k, (n + 1 + i))

theorem not_powerful_of_prime_dvd_not_sq {n p : ℕ} (hp : p.Prime)
    (h1 : p ∣ n) (h2 : ¬ p ^ 2 ∣ n) : ¬ Powerful n :=
  fun h => h2 (h p hp h1)

/-- Sharpness of `k ≥ 3`: the length-2 block `8 * 9 = 2 ^ 3 * 3 ^ 2`
is powerful. -/
theorem powerful_eight_mul_nine : Powerful (8 * 9) := by
  intro p hp hdvd
  have hle : p ≤ 72 := Nat.le_of_dvd (by norm_num) hdvd
  have hge : 2 ≤ p := hp.two_le
  interval_cases p <;> revert hp hdvd <;> decide

/-- A prime larger than the block length divides at most one term. -/
theorem prime_gt_length_dvd_unique {p k n i j : ℕ} (hk : k < p)
    (hi : i < k) (hj : j < k)
    (hpi : p ∣ n + 1 + i) (hpj : p ∣ n + 1 + j) : i = j := by
  rcases le_total i j with h | h
  · have hdvd : p ∣ (n + 1 + j) - (n + 1 + i) := Nat.dvd_sub hpj hpi
    have hlt : (n + 1 + j) - (n + 1 + i) < p := by omega
    have := Nat.eq_zero_of_dvd_of_lt hdvd hlt
    omega
  · have hdvd : p ∣ (n + 1 + i) - (n + 1 + j) := Nat.dvd_sub hpi hpj
    have hlt : (n + 1 + i) - (n + 1 + j) < p := by omega
    have := Nat.eq_zero_of_dvd_of_lt hdvd hlt
    omega

/-- General obstruction: if a prime `p > k` divides one term of a
length-`k` block exactly once, the block product is not powerful.
This is unconditional and holds for every start `n` and length `k`. -/
theorem not_powerful_block_of_simple_prime {n k i p : ℕ} (hp : p.Prime)
    (hk : k < p) (hi : i < k)
    (h1 : p ∣ n + 1 + i) (h2 : ¬ p ^ 2 ∣ n + 1 + i) :
    ¬ Powerful (∏ j ∈ Finset.range k, (n + 1 + j)) := by
  apply not_powerful_of_prime_dvd_not_sq hp
  · exact dvd_trans h1 (Finset.dvd_prod_of_mem _ (Finset.mem_range.mpr hi))
  · intro hsq
    have hi' : i ∈ Finset.range k := Finset.mem_range.mpr hi
    have hsplit := Finset.mul_prod_erase (Finset.range k) (fun j => n + 1 + j) hi'
    rw [← hsplit] at hsq
    -- `p` divides no other term of the block.
    have hnot : ¬ p ∣ ∏ j ∈ (Finset.range k).erase i, (n + 1 + j) := by
      intro hdvd
      obtain ⟨j, hj, hpj⟩ :=
        (Prime.dvd_finsetProd_iff hp.prime _).mp hdvd
      have hjk : j < k := Finset.mem_range.mp (Finset.mem_of_mem_erase hj)
      have hne : j ≠ i := Finset.ne_of_mem_erase hj
      exact hne (prime_gt_length_dvd_unique hk hjk hi hpj h1)
    have hcop : Nat.Coprime (p ^ 2) (∏ j ∈ (Finset.range k).erase i, (n + 1 + j)) := by
      rw [Nat.coprime_pow_left_iff (by norm_num : 0 < 2)]
      exact (Nat.Prime.coprime_iff_not_dvd hp).mpr hnot
    exact h2 (hcop.dvd_of_dvd_mul_right hsq)

/-- Corollary: a block containing a prime term larger than the block
length has a non-powerful product. -/
theorem not_powerful_block_of_prime_term {n k i : ℕ} (hi : i < k)
    (hprime : (n + 1 + i).Prime) (hk : k < n + 1 + i) :
    ¬ Powerful (∏ j ∈ Finset.range k, (n + 1 + j)) := by
  apply not_powerful_block_of_simple_prime hprime hk hi dvd_rfl
  intro hsq
  have hle : (n + 1 + i) ^ 2 ≤ n + 1 + i :=
    Nat.le_of_dvd (by omega) hsq
  have hge : 2 ≤ n + 1 + i := hprime.two_le
  nlinarith

end HCSMath.Erdos137General
