/-
  HCSMath.Chebyshev — Chebyshev's sum inequality (2-element case).

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical theorem (P. L. Chebyshev, 1821–1894).
  - 2-element case: if a₁ ≤ a₂ and b₁ ≤ b₂, then
    a₁*b₁ + a₂*b₂ ≥ a₁*b₂ + a₂*b₁.
  - Equivalently: (a₁ - a₂)*(b₁ - b₂) ≥ 0 (both differences have same sign).
  - Source: Chebyshev, "Sur les fractions continues" (1856) and later works.
  - No prize, no novelty claim. Formalization of a known result.
  - Proof: (a₁ - a₂)*(b₁ - b₂) ≥ 0 expands to the desired inequality.
-/

import Mathlib

namespace HCSMath

/-- **Chebyshev's inequality, 2-element case.** If a₁ ≤ a₂ and b₁ ≤ b₂,
    then a₁*b₁ + a₂*b₂ ≥ a₁*b₂ + a₂*b₁. -/
theorem chebyshev_two {a₁ a₂ b₁ b₂ : ℝ} (ha : a₁ ≤ a₂) (hb : b₁ ≤ b₂) :
    a₁ * b₁ + a₂ * b₂ ≥ a₁ * b₂ + a₂ * b₁ := by
  have h_nonneg : 0 ≤ (a₂ - a₁) * (b₂ - b₁) := by
    have h1 : 0 ≤ a₂ - a₁ := by linarith
    have h2 : 0 ≤ b₂ - b₁ := by linarith
    nlinarith
  nlinarith

/-- Alternative form: (a₁ - a₂)*(b₁ - b₂) ≥ 0 when both differences
    have the same sign. -/
theorem chebyshev_two_diff {a₁ a₂ b₁ b₂ : ℝ} (ha : a₁ ≤ a₂) (hb : b₁ ≤ b₂) :
    0 ≤ (a₂ - a₁) * (b₂ - b₁) := by
  have h1 : 0 ≤ a₂ - a₁ := by linarith
  have h2 : 0 ≤ b₂ - b₁ := by linarith
  nlinarith

/-- Chebyshev for 3 elements (sorted sequences). If a₁ ≤ a₂ ≤ a₃ and
    b₁ ≤ b₂ ≤ b₃, then 3*(a₁b₁ + a₂b₂ + a₃b₃) ≥ (a₁+a₂+a₃)*(b₁+b₂+b₃). -/
theorem chebyshev_three {a₁ a₂ a₃ b₁ b₂ b₃ : ℝ}
    (ha12 : a₁ ≤ a₂) (ha23 : a₂ ≤ a₃) (hb12 : b₁ ≤ b₂) (hb23 : b₂ ≤ b₃) :
    3 * (a₁ * b₁ + a₂ * b₂ + a₃ * b₃) ≥ (a₁ + a₂ + a₃) * (b₁ + b₂ + b₃) := by
  have ha13 : a₁ ≤ a₃ := by linarith
  have hb13 : b₁ ≤ b₃ := by linarith
  -- Use the identity: 3∑aᵢbᵢ - (∑aᵢ)(∑bᵢ) = ∑_{i<j} (aⱼ-aᵢ)(bⱼ-bᵢ)
  -- For 3 elements: = (a₂-a₁)(b₂-b₁) + (a₃-a₁)(b₃-b₁) + (a₃-a₂)(b₃-b₂)
  have h_identity : 3 * (a₁ * b₁ + a₂ * b₂ + a₃ * b₃) - (a₁ + a₂ + a₃) * (b₁ + b₂ + b₃) =
      (a₂ - a₁) * (b₂ - b₁) + (a₃ - a₁) * (b₃ - b₁) + (a₃ - a₂) * (b₃ - b₂) := by
    ring
  have h_nonneg : 0 ≤ (a₂ - a₁) * (b₂ - b₁) + (a₃ - a₁) * (b₃ - b₁) + (a₃ - a₂) * (b₃ - b₂) := by
    have h1 : 0 ≤ (a₂ - a₁) * (b₂ - b₁) := by
      have : 0 ≤ a₂ - a₁ := by linarith
      have : 0 ≤ b₂ - b₁ := by linarith
      nlinarith
    have h2 : 0 ≤ (a₃ - a₁) * (b₃ - b₁) := by
      have : 0 ≤ a₃ - a₁ := by linarith
      have : 0 ≤ b₃ - b₁ := by linarith
      nlinarith
    have h3 : 0 ≤ (a₃ - a₂) * (b₃ - b₂) := by
      have : 0 ≤ a₃ - a₂ := by linarith
      have : 0 ≤ b₃ - b₂ := by linarith
      nlinarith
    nlinarith
  nlinarith

end HCSMath
