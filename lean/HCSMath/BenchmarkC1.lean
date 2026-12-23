/-
  HCSMath.BenchmarkC1 — Q-V17-44 Category C benchmark target.

  Category: C (Finite-in-Disguise Refutation / Harvesting)

  Conjecture (agent-formulated, 2026-12-23 UTC):
    "For all n ≥ 1, n² + n + 1 is not a powerful number."
    (A positive integer m is powerful if every prime p dividing m
     satisfies p² ∣ m.)

  Status: REFUTED by finite counterexample.
  Counterexample: n = 18, since 18² + 18 + 1 = 343 = 7³,
  and 7³ is powerful (prime factor 7 appears with exponent 3 ≥ 2).

  Uses the repo's canonical predicate `PowerfulByPrimes` from
  `HCSMath.PowerfulCertificates` (prime-divisor definition).

  This file kernel-checks the refutation:
    - `benchmarkC1_counterexample_val` : 18² + 18 + 1 = 343
    - `benchmarkC1_343_eq_7_cubed`    : 343 = 7³
    - `benchmarkC1_343_powerful`      : PowerfulByPrimes 343
    - `benchmarkC1_refutation`        : ¬ (∀ n, 1 ≤ n → ¬ PowerfulByPrimes (n² + n + 1))

  No novelty is claimed. The conjecture was agent-formulated as a
  Category C test case; the counterexample was found by bounded
  computational search (n ≤ 1000, unique counterexample at n = 18).

  Check standalone: `lake build HCSMath.BenchmarkC1` (via WSL Ubuntu).
-/

import HCSMath.PowerfulCertificates

namespace HCSMath

set_option maxRecDepth 100000

/-- The counterexample value: 18² + 18 + 1 = 343. -/
theorem benchmarkC1_counterexample_val : 18 * 18 + 18 + 1 = 343 := by
  decide

/-- 343 = 7³. -/
theorem benchmarkC1_343_eq_7_cubed : 343 = 7 * 7 * 7 := by
  decide

/-- 343 is a powerful number: its only prime factor is 7, and 7² = 49
    divides 343. Uses the repo's canonical `PowerfulByPrimes` predicate. -/
theorem benchmarkC1_343_powerful : PowerfulByPrimes 343 := by
  intro p hp hd
  have h343 : (343 : Nat) = 7 * 7 * 7 := by decide
  rw [h343] at hd
  -- hd : p ∣ 7*7*7 = (7*7)*7, hp : Nat.Prime p
  -- Using prime divisibility: p ∣ a*b → p ∣ a ∨ p ∣ b
  have hp7 : p = 7 := by
    have h7prime : Nat.Prime 7 := by decide
    -- p ∣ (7*7)*7, apply prime divisibility
    have h1 := (hp.dvd_mul).mp hd
    rcases h1 with h | h
    · -- p ∣ 7*7
      have h2 := (hp.dvd_mul).mp h
      rcases h2 with h' | h'
      · exact (Nat.prime_dvd_prime_iff_eq hp h7prime).mp h'
      · exact (Nat.prime_dvd_prime_iff_eq hp h7prime).mp h'
    · -- p ∣ 7
      exact (Nat.prime_dvd_prime_iff_eq hp h7prime).mp h
  subst hp7
  -- Now: 7^2 ∣ 7*7*7
  exact ⟨7, by decide⟩

/-- Refutation of the conjecture: it is NOT true that for all n ≥ 1,
    n² + n + 1 is not powerful. -/
theorem benchmarkC1_refutation :
    ¬ (∀ n : Nat, 1 ≤ n → ¬ PowerfulByPrimes (n * n + n + 1)) := by
  intro h
  have h18 := h 18 (by decide)
  have hval : 18 * 18 + 18 + 1 = 343 := benchmarkC1_counterexample_val
  rw [hval] at h18
  exact h18 benchmarkC1_343_powerful

end HCSMath

#print axioms HCSMath.benchmarkC1_counterexample_val
#print axioms HCSMath.benchmarkC1_343_eq_7_cubed
#print axioms HCSMath.benchmarkC1_343_powerful
#print axioms HCSMath.benchmarkC1_refutation
