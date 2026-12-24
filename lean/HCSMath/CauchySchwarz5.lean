/-
  HCSMath.CauchySchwarz5 — Cauchy-Schwarz inequality for 5 terms.

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical theorem (Cauchy 1821, Schwarz 1885).
  - 5-term case: (∑_{i=1}^5 aᵢbᵢ)² ≤ (∑_{i=1}^5 aᵢ²)(∑_{i=1}^5 bᵢ²).
  - Proof: Lagrange identity — difference equals sum of 10 squares
    ∑_{i<j} (aᵢbⱼ - aⱼbᵢ)² ≥ 0.
  - No prize, no novelty claim.
-/

import Mathlib

namespace HCSMath

/-- **Cauchy-Schwarz inequality, 5 terms.** For all real numbers
    a₁..a₅, b₁..b₅:
    (a₁b₁ + a₂b₂ + a₃b₃ + a₄b₄ + a₅b₅)² ≤
    (a₁² + a₂² + a₃² + a₄² + a₅²)(b₁² + b₂² + b₃² + b₄² + b₅²). -/
theorem cauchy_schwarz_five (a₁ a₂ a₃ a₄ a₅ b₁ b₂ b₃ b₄ b₅ : ℝ) :
    (a₁ * b₁ + a₂ * b₂ + a₃ * b₃ + a₄ * b₄ + a₅ * b₅) ^ 2 ≤
    (a₁ ^ 2 + a₂ ^ 2 + a₃ ^ 2 + a₄ ^ 2 + a₅ ^ 2) *
    (b₁ ^ 2 + b₂ ^ 2 + b₃ ^ 2 + b₄ ^ 2 + b₅ ^ 2) := by
  -- Lagrange identity: (∑aᵢ²)(∑bᵢ²) - (∑aᵢbᵢ)² = ∑_{i<j} (aᵢbⱼ - aⱼbᵢ)²
  have h_identity : (a₁ ^ 2 + a₂ ^ 2 + a₃ ^ 2 + a₄ ^ 2 + a₅ ^ 2) *
      (b₁ ^ 2 + b₂ ^ 2 + b₃ ^ 2 + b₄ ^ 2 + b₅ ^ 2) -
      (a₁ * b₁ + a₂ * b₂ + a₃ * b₃ + a₄ * b₄ + a₅ * b₅) ^ 2 =
      (a₁ * b₂ - a₂ * b₁) ^ 2 + (a₁ * b₃ - a₃ * b₁) ^ 2 +
      (a₁ * b₄ - a₄ * b₁) ^ 2 + (a₁ * b₅ - a₅ * b₁) ^ 2 +
      (a₂ * b₃ - a₃ * b₂) ^ 2 + (a₂ * b₄ - a₄ * b₂) ^ 2 +
      (a₂ * b₅ - a₅ * b₂) ^ 2 + (a₃ * b₄ - a₄ * b₃) ^ 2 +
      (a₃ * b₅ - a₅ * b₃) ^ 2 + (a₄ * b₅ - a₅ * b₄) ^ 2 := by
    ring
  have h_nonneg : 0 ≤ (a₁ * b₂ - a₂ * b₁) ^ 2 + (a₁ * b₃ - a₃ * b₁) ^ 2 +
      (a₁ * b₄ - a₄ * b₁) ^ 2 + (a₁ * b₅ - a₅ * b₁) ^ 2 +
      (a₂ * b₃ - a₃ * b₂) ^ 2 + (a₂ * b₄ - a₄ * b₂) ^ 2 +
      (a₂ * b₅ - a₅ * b₂) ^ 2 + (a₃ * b₄ - a₄ * b₃) ^ 2 +
      (a₃ * b₅ - a₅ * b₃) ^ 2 + (a₄ * b₅ - a₅ * b₄) ^ 2 := by
    positivity
  nlinarith

end HCSMath
