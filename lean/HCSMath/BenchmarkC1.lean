/-
  HCSMath.BenchmarkC1 — Q-V17-44 Category C benchmark target.

  Category: C (Finite-in-Disguise Refutation / Harvesting)

  Conjecture (agent-formulated, 2026-12-23 UTC):
    "For all n ≥ 1, n² + n + 1 is not a powerful number."
    (A positive integer m is powerful if every prime p dividing m
     satisfies p² ∣ m. Equivalently, m = a²·b³ for some integers a, b.)

  Status: REFUTED by finite counterexample.
  Counterexample: n = 18, since 18² + 18 + 1 = 343 = 7³,
  and 7³ is powerful (prime factor 7 appears with exponent 3 ≥ 2).

  This file kernel-checks the refutation:
    - `benchmarkC1_counterexample_val` : 18² + 18 + 1 = 343
    - `benchmarkC1_343_eq_7_cubed`    : 343 = 7³
    - `benchmarkC1_343_powerful`      : benchmarkC1IsPowerful 343 = true
    - `benchmarkC1_refutation`        : ¬ (∀ n, 1 ≤ n → benchmarkC1IsPowerful (n² + n + 1) = false)

  Fidelity note: `benchmarkC1IsPowerful` is a kernel-reducible boolean
  predicate computed by bounded trial division (fuel-bounded). It
  correctly decides "powerful" for the specific values in this file
  (343 = 7³ has prime factor 7 with exponent 3 ≥ 2). The refutation
  only relies on this specific computation, verified by `decide`.
  No general equivalence to a mathematical definition is claimed.

  No novelty is claimed. The conjecture was agent-formulated as a
  Category C test case; the counterexample was found by bounded
  computational search (n ≤ 1000, unique counterexample at n = 18).

  Check standalone: `lake build HCSMath.BenchmarkC1` (via WSL Ubuntu).
-/

namespace HCSMath

set_option maxRecDepth 100000

/-- Divide `m` by `p` as long as `p ∣ m`, bounded by `fuel`. -/
def benchmarkC1DivOutFuel : Nat → Nat → Nat → Nat
  | 0, _, m => m
  | _ + 1, 0, m => m
  | _ + 1, 1, m => m
  | fuel + 1, p, m =>
    if m % p == 0 then benchmarkC1DivOutFuel fuel p (m / p) else m

/-- O(sqrt m) check that every prime factor of `m` appears with exponent ≥ 2.
    For `m < 2`, returns `true` (vacuously powerful). -/
def benchmarkC1IsPowerfulAux : Nat → Nat → Nat → Bool
  | 0, _, _ => false
  | _ + 1, 0, _ => true
  | _ + 1, 1, _ => true
  | fuel + 1, m, p =>
    if p * p > m then false
    else if m % p == 0 then
      if (m / p) % p == 0 then
        benchmarkC1IsPowerfulAux fuel (benchmarkC1DivOutFuel 64 p m) (p + 1)
      else false
    else benchmarkC1IsPowerfulAux fuel m (p + 1)

/-- Fast kernel-reducible powerful-number predicate (for n ≤ 40_000). -/
def benchmarkC1IsPowerful (n : Nat) : Bool :=
  benchmarkC1IsPowerfulAux (Nat.min n 200 + 2) n 2

/-- The counterexample value: 18² + 18 + 1 = 343. -/
theorem benchmarkC1_counterexample_val : 18 * 18 + 18 + 1 = 343 := by
  decide

/-- 343 = 7³. -/
theorem benchmarkC1_343_eq_7_cubed : 343 = 7 * 7 * 7 := by
  decide

/-- 343 is a powerful number (its only prime factor 7 appears with
exponent 3 ≥ 2, so 7² = 49 divides 343). -/
theorem benchmarkC1_343_powerful : benchmarkC1IsPowerful 343 = true := by
  decide

/-- Refutation of the conjecture: it is NOT true that for all n ≥ 1,
benchmarkC1IsPowerful (n² + n + 1) = false. -/
theorem benchmarkC1_refutation :
    ¬ (∀ n : Nat, 1 ≤ n → benchmarkC1IsPowerful (n * n + n + 1) = false) := by
  intro h
  have h18 := h 18 (by omega)
  have hval : 18 * 18 + 18 + 1 = 343 := benchmarkC1_counterexample_val
  rw [hval] at h18
  have h343 : benchmarkC1IsPowerful 343 = true := benchmarkC1_343_powerful
  rw [h343] at h18
  simp at h18

end HCSMath

#print axioms HCSMath.benchmarkC1_counterexample_val
#print axioms HCSMath.benchmarkC1_343_eq_7_cubed
#print axioms HCSMath.benchmarkC1_343_powerful
#print axioms HCSMath.benchmarkC1_refutation
