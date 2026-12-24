/-
  HCSMath.CauchySchwarz4 — Cauchy-Schwarz inequality for 4 terms.

  Statement fidelity record (per AGENTS.md rule 8):
  - Classical theorem (A. L. Cauchy, 1789–1857; also B. Schwarz, 1865–1945).
  - 4-term case: (a₁b₁ + a₂b₂ + a₃b₃ + a₄b₄)² ≤
    (a₁² + a₂² + a₃² + a₄²)(b₁² + b₂² + b₃² + b₄²).
  - Source: Cauchy, "Cours d'analyse" (1821); Schwarz (1885).
  - No prize, no novelty claim. Formalization of a known result.
  - Proof: Lagrange identity — difference equals sum of squares
    ∑_{i<j} (aᵢbⱼ - aⱼbᵢ)² ≥ 0.
-/

import Mathlib

namespace HCSMath

/-- **Cauchy-Schwarz inequality, 4 terms.** For all real numbers
    a₁, a₂, a₃, a₄, b₁, b₂, b₃, b₄:
    (a₁b₁ + a₂b₂ + a₃b₃ + a₄b₄)² ≤
    (a₁² + a₂² + a₃² + a₄²)(b₁² + b₂² + b₃² + b₄²). -/
theorem cauchy_schwarz_four (a₁ a₂ a₃ a₄ b₁ b₂ b₃ b₄ : ℝ) :
    (a₁ * b₁ + a₂ * b₂ + a₃ * b₃ + a₄ * b₄) ^ 2 ≤
    (a₁ ^ 2 + a₂ ^ 2 + a₃ ^ 2 + a₄ ^ 2) * (b₁ ^ 2 + b₂ ^ 2 + b₃ ^ 2 + b₄ ^ 2) := by
  -- Lagrange identity: (∑aᵢ²)(∑bᵢ²) - (∑aᵢbᵢ)² = ∑_{i<j} (aᵢbⱼ - aⱼbᵢ)²
  have h_identity : (a₁ ^ 2 + a₂ ^ 2 + a₃ ^ 2 + a₄ ^ 2) * (b₁ ^ 2 + b₂ ^ 2 + b₃ ^ 2 + b₄ ^ 2) -
      (a₁ * b₁ + a₂ * b₂ + a₃ * b₃ + a₄ * b₄) ^ 2 =
      (a₁ * b₂ - a₂ * b₁) ^ 2 + (a₁ * b₃ - a₃ * b₁) ^ 2 + (a₁ * b₄ - a₄ * b₁) ^ 2 +
      (a₂ * b₃ - a₃ * b₂) ^ 2 + (a₂ * b₄ - a₄ * b₂) ^ 2 + (a₃ * b₄ - a₄ * b₃) ^ 2 := by
    ring
  have h_nonneg : 0 ≤ (a₁ * b₂ - a₂ * b₁) ^ 2 + (a₁ * b₃ - a₃ * b₁) ^ 2 +
      (a₁ * b₄ - a₄ * b₁) ^ 2 + (a₂ * b₃ - a₃ * b₂) ^ 2 +
      (a₂ * b₄ - a₄ * b₂) ^ 2 + (a₃ * b₄ - a₄ * b₃) ^ 2 := by
    positivity
  nlinarith

end HCSMath
