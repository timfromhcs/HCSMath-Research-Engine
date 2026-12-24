import HCSMath.Erdos406

/-!
# Erdős #406 — general necessary conditions (P03, SHWTY 2)

Erdős Problem #406 asks: are there only finitely many powers of two
whose base-3 representation contains only the digits `0` and `1`?
(Known examples: `2^0 = 1`, `2^2 = 4 = 11₃`, `2^8 = 256 = 100111₃`.)

Statement fidelity record (2026-12-23): source statement as recorded in
`HCSMath.Erdos406` (erdosproblems.com/406, checked there 2026-12-16)
and the Formal Conjectures formulation (finiteness of the set of
powers of two whose base-3 digits lie in `{0, 1}`, tagged research
open). `CleanPow2 n` below is the repository's existing digit check
`hasDigit2 (2 ^ n) = false`. `Erdos406Statement` is the bounded form
of finiteness, stated, not proved; no equivalence with any other
formulation is claimed here.

This file does **not** solve #406. It proves unconditional general
necessary conditions that any further clean exponent must satisfy,
complementing the finite classification through `n ≤ 1200` in
`HCSMath.Erdos406`–`Erdos406G`:

* a clean exponent is even;
* a clean exponent `n` satisfies `2 ^ n % 9 = 1` or `2 ^ n % 9 = 4`;
* a clean exponent satisfies `n % 6 = 0` or `n % 6 = 2`
  (in particular `n ≡ 4 (mod 6)` is impossible).

December 2026 partial-result claims for #406 (counting bounds and
related Lean packages reported by third parties) are recorded in the
companion research note as `claimed / unverified` and are not used
here.
-/

namespace HCSMath.Erdos406General

/-- `n` is a clean exponent for Erdős #406 if the base-3 expansion of
`2 ^ n` contains no digit `2` (repository digit check). -/
def CleanPow2 (n : Nat) : Prop :=
  hasDigit2 (2 ^ n) = false

/-- Bounded form of the Erdős #406 finiteness question, stated, not
proved. Status: open. -/
def Erdos406Statement : Prop :=
  ∃ N : Nat, ∀ n : Nat, N < n → ¬ CleanPow2 n

theorem cleanPow2_zero : CleanPow2 0 :=
  pow2_0_no_digit2

theorem cleanPow2_two : CleanPow2 2 :=
  pow2_2_no_digit2

theorem cleanPow2_eight : CleanPow2 8 :=
  pow2_8_no_digit2

/-- Even powers of two are `1` modulo `3`. -/
theorem pow2_mod3_even (k : Nat) : (2 ^ (2 * k)) % 3 = 1 := by
  induction k with
  | zero => decide
  | succ k ih =>
    have h : 2 ^ (2 * (k + 1)) = 4 * 2 ^ (2 * k) := by
      rw [show 2 * (k + 1) = 2 * k + 2 from by omega, Nat.pow_add]
      omega
    rw [h]
    omega

/-- Odd powers of two are `2` modulo `3`, so their units ternary
digit is `2`. -/
theorem pow2_mod3_odd (k : Nat) : (2 ^ (2 * k + 1)) % 3 = 2 := by
  have h : 2 ^ (2 * k + 1) = 2 * 2 ^ (2 * k) := by
    rw [Nat.pow_add]
    omega
  have ih := pow2_mod3_even k
  rw [h]
  omega

/-- No odd exponent is clean: the units ternary digit of `2 ^ (2k+1)`
is `2`. -/
theorem not_cleanPow2_odd (k : Nat) : ¬ CleanPow2 (2 * k + 1) := by
  intro h
  have h' : hasDigit2 (2 ^ (2 * k + 1)) = false := h
  have htrue := hasDigit2_mod3_eq_two (2 ^ (2 * k + 1))
    (Nat.two_pow_pos _) (pow2_mod3_odd k)
  rw [h'] at htrue
  cases htrue

/-- Every clean exponent is even. -/
theorem cleanPow2_even {n : Nat} (h : CleanPow2 n) :
    ∃ k : Nat, n = 2 * k := by
  match hpar : n % 2 with
  | 0 => exact ⟨n / 2, by omega⟩
  | 1 =>
    exfalso
    have hn : n = 2 * (n / 2) + 1 := by omega
    rw [hn] at h
    exact not_cleanPow2_odd (n / 2) h
  | r + 2 =>
    exfalso
    have hlt : n % 2 < 2 := Nat.mod_lt n (by decide)
    omega

/-- A clean exponent satisfies `2 ^ n % 9 = 1` or `2 ^ n % 9 = 4`:
the two lowest ternary digits lie in `{0, 1}` and the units digit
of an even power of two is `1`. -/
theorem cleanPow2_mod9 {n : Nat} (h : CleanPow2 n) :
    (2 ^ n) % 9 = 1 ∨ (2 ^ n) % 9 = 4 := by
  cases cleanPow2_even h with
  | intro k hk =>
    subst hk
    have h' : hasDigit2 (2 ^ (2 * k)) = false := h
    have hmod3 : (2 ^ (2 * k)) % 3 = 1 := pow2_mod3_even k
    have hm : 2 ^ (2 * k) = 3 * (2 ^ (2 * k) / 3) + 1 := by omega
    have hq : hasDigit2 (2 ^ (2 * k) / 3) = false := by
      rw [hm, hasDigit2_mul_three_add_one] at h'
      exact h'
    have hqmod : (2 ^ (2 * k) / 3) % 3 ≠ 2 := by
      intro h2
      match hq0 : 2 ^ (2 * k) / 3 with
      | 0 => omega
      | q + 1 =>
        have htrue := hasDigit2_mod3_eq_two (2 ^ (2 * k) / 3)
          (by omega) h2
        rw [hq] at htrue
        cases htrue
    omega

/-- `64 ^ q` is `1` modulo `9` for every `q`. -/
theorem pow64_mod9 (q : Nat) : (64 ^ q) % 9 = 1 := by
  induction q with
  | zero => decide
  | succ q ih =>
    have h : 64 ^ (q + 1) = 64 * 64 ^ q := by
      rw [Nat.pow_add]
      omega
    rw [h]
    omega

/-- An exponent `n ≡ 4 (mod 6)` gives `2 ^ n % 9 = 7`. -/
theorem pow2_mod9_of_mod6_eq_four {n : Nat} (hn : n % 6 = 4) :
    (2 ^ n) % 9 = 7 := by
  have hex : ∃ q : Nat, n = 6 * q + 4 := ⟨n / 6, by omega⟩
  cases hex with
  | intro q hq =>
    subst hq
    have h : 2 ^ (6 * q + 4) = 16 * 64 ^ q := by
      rw [Nat.pow_add, Nat.pow_mul]
      change 64 ^ q * 16 = 16 * 64 ^ q
      omega
    have ih := pow64_mod9 q
    rw [h]
    omega

/-- Every clean exponent satisfies `n % 6 = 0` or `n % 6 = 2`.
Combined with the finite classification up to `1200`, a fourth clean
exponent would have to exceed `1200` and be `0` or `2` modulo `6`. -/
theorem cleanPow2_mod6 {n : Nat} (h : CleanPow2 n) :
    n % 6 = 0 ∨ n % 6 = 2 := by
  have hmod9 := cleanPow2_mod9 h
  have hlt : n % 6 < 6 := Nat.mod_lt n (by decide)
  match hr : n % 6 with
  | 0 => exact Or.inl rfl
  | 1 =>
    exfalso
    have hn : n = 2 * (n / 2) + 1 := by omega
    rw [hn] at h
    exact not_cleanPow2_odd (n / 2) h
  | 2 => exact Or.inr rfl
  | 3 =>
    exfalso
    have hn : n = 2 * (n / 2) + 1 := by omega
    rw [hn] at h
    exact not_cleanPow2_odd (n / 2) h
  | 4 =>
    exfalso
    have h7 := pow2_mod9_of_mod6_eq_four hr
    omega
  | 5 =>
    exfalso
    have hn : n = 2 * (n / 2) + 1 := by omega
    rw [hn] at h
    exact not_cleanPow2_odd (n / 2) h
  | r + 6 => omega

end HCSMath.Erdos406General
