
## 2026-12-15 — Helper: Imo2010P4 complex model (statement only)

Lead signed decision (Issue #1 comment 7736700707, VALIDSIG
6638...9B64 exact): coordinate/complex unit-circle model is the
primary proof route; directed angles are the fallback. This slice
adds `lean/HCSMath/Imo2010P4Complex.lean` with
`Imo2010P4ComplexStatement` (a, b, c on |z| = 1 pairwise distinct,
p strict barycentric interior, k/l/m second intersections via
real-parameter collinearity, s on line AB with tangent condition
Re((s - c) * conj c) = 0, |s - c| = |s - p| implies
|m - k| = |m - l|) and the power-of-point skeleton
`Imo2010P4PowerOfPoint` (|s - c|^2 = -t(1 - t)|b - a|^2 for
s = a + t(b - a), signed SA * SB). Statement only: no proof, no
verified claim, and equivalence with the Euclidean
`Imo2010P4Statement` is explicitly not claimed yet — that bridge
is its own later lemma. Derivation of the power identity
(tangency gives Re(s * conj c) = 1, so |s - c|^2 = |s|^2 - 1,
then expand |(1 - t)a + tb|^2) is in the Lean file header.
