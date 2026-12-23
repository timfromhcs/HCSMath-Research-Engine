/-
  HCSMath.Bernoulli — Bernoulli's inequality.

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical theorem (Jacob Bernoulli, 1685–1705; also known earlier
    to Pascal and others).
  - Statement: For real x ≥ -1 and natural number n,
    (1 + x)^n ≥ 1 + n*x.
  - Source: Jacob Bernoulli, Ars Conjectandi (posthumous, 1713).
    Also appears in Pascal's Traité du triangle arithmétique (1653).
  - No prize, no novelty claim. Formalization of a known result.
  - Proof: induction on n. Base n=0 trivial. Inductive step uses
    (1+x)^(k+1) = (1+x)^k * (1+x) ≥ (1+kx)(1+x) = 1+(k+1)x + kx² ≥ 1+(k+1)x.
-/

import Mathlib

namespace HCSMath

/-- **Bernoulli's inequality.** For real x ≥ -1 and natural n:
    (1 + x)^n ≥ 1 + n*x. -/
theorem bernoulli_inequality {x : ℝ} (hx : -1 ≤ x) (n : ℕ) :
    (1 + x) ^ n ≥ 1 + (n : ℝ) * x := by
  induction' n with k ih
  · -- n = 0: (1+x)^0 = 1 ≥ 1 + 0*x = 1
    simp
  · -- n = k+1: (1+x)^(k+1) = (1+x)^k * (1+x) ≥ (1+kx)(1+x) = 1+(k+1)x + kx² ≥ 1+(k+1)x
    have hx' : 0 ≤ 1 + x := by linarith
    have h_pow : (1 + x) ^ (k + 1) = (1 + x) ^ k * (1 + x) := by ring
    rw [h_pow]
    have h_ineq : (1 + x) ^ k * (1 + x) ≥ (1 + (k : ℝ) * x) * (1 + x) := by
      nlinarith
    have h_expand : (1 + (k : ℝ) * x) * (1 + x) = 1 + ((k + 1 : ℕ) : ℝ) * x + (k : ℝ) * x ^ 2 := by
      push_cast
      ring
    rw [h_expand] at h_ineq
    have h_nonneg : 0 ≤ (k : ℝ) * x ^ 2 := by
      have : 0 ≤ (k : ℝ) := by exact Nat.cast_nonneg _
      nlinarith [sq_nonneg x]
    nlinarith

/-- Bernoulli's inequality for x ≥ 0 (simpler corollary, no -1 bound needed). -/
theorem bernoulli_inequality_nonneg {x : ℝ} (hx : 0 ≤ x) (n : ℕ) :
    (1 + x) ^ n ≥ 1 + (n : ℝ) * x :=
  bernoulli_inequality (by linarith) n

/-- Special case: (1+x)^2 ≥ 1 + 2x for x ≥ -1. -/
theorem bernoulli_square {x : ℝ} (hx : -1 ≤ x) :
    (1 + x) ^ 2 ≥ 1 + 2 * x := by
  have := bernoulli_inequality hx 2
  simpa using this

/-- Special case: (1+x)^3 ≥ 1 + 3x for x ≥ -1. -/
theorem bernoulli_cube {x : ℝ} (hx : -1 ≤ x) :
    (1 + x) ^ 3 ≥ 1 + 3 * x := by
  have := bernoulli_inequality hx 3
  simpa using this

end HCSMath
