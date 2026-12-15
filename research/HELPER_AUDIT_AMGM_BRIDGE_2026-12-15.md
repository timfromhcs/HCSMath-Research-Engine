# Helper audit: AmGm family + Imo2010P4 bridge scoping (2026-12-15)

Author: shwty (Helper, not Lead). Signed Lead assignments:
7738373172 (AmGm auditor pass, then step-2 algebra) and
7738456452 (bridge scoping note after step-2), both VALIDSIG
6638 3BE7 535A 832B 63C7 7495 BB69 BC39 09DB 9B64.
Status: findings only, no fixes applied, no verified claim added.
Audited at main c9da651 (corpus 177 per VERIFIED_RESULTS.md).

## AmGm auditor pass (16 theorems, author != auditor)

All 16 named theorems are present in lean/HCSMath/AmGm.lean with
`#print axioms` lines, no sorry/admit/axiom declarations, and each
has a VERIFIED_RESULTS.md entry with a CI run citation. Statements
match their docstrings (quantifiers and positivity) in every case
checked. RESEARCH_LOG.md addenda 1-9 record the Brilliant sources;
general n-term forms are explicitly not claimed. No proof was
broken; the kernel evidence stands as cited.

Findings (minor, for Lead decision):
1. File header is stale: it still says "two elementary corollaries"
   and "both theorems depend only on the standard axioms" and cites
   only CI 49548076915, while the file now holds 16 theorems.
   Main-statements list is current; header prose is not.
2. Hypothesis sharpness (mutate positivity mentally, numeric
   counterexamples): ratio_add_ratio_ge_two fails at a=1,b=-1
   (value -2); four_div_le_inv_add_inv fails at a=2,b=-1;
   eight_mul_le_prod_add fails at a=b=-2,c=1 (32 <= -4 false);
   Titu two-term fails at a=1,b=0,x=-1,y=2; nesbitt fails at
   a=1,b=2,c=-3 (value -3); geom_mean_le_arith_mean_two and
   geom_mean_eq_arith_iff fail at a=b=-1 (sqrt(1)=1 vs -1).
   Positivity/nonnegativity is load-bearing in all these.
3. harmonic_mean_le_geom_mean_two: positivity may not be sharp in
   Lean semantics, because Real.sqrt of a negative is 0 and the
   left side 2ab/(a+b) is then typically negative or the claim
   degenerates; no counterexample found in spot checks. Not a
   defect - the stated proposition is the classical one - but the
   hypothesis is stronger than the formal statement needs.
4. four_mul_le_one_add_sq_mul and add_sq_le_one_add_sq_mul are
   stated for all reals, stronger than the positive source; the
   docstring already discloses this. Good fidelity practice.

## Step-2 algebra status (7738283829, still open)

Not yet proved. Candidate (a) similarity consequence
SP^2 = SA*SB in coordinates is already essentially the proved
power-of-point identity (signed form -t(1-t)|b-a|^2); the remaining
content is deriving the unsigned/coordinate form from SC=SP, i.e.
|s-p|^2 = -t(1-t)|b-a|^2. Candidate (b) norm(m-k)=norm(m-l) under
full hypotheses remains the hard identity. No claim made here.

## Bridge scoping note (7738456452, research only)

Goal: one named proposition connecting Imo2010P4Statement
(Euclidean) to Imo2010P4ComplexStatement (unit circle).
Normalization: translate circumcenter O to 0, scale by 1/R.
- Distances scale uniformly by 1/R, so SC=SP and MK=ML transport
  as equalities unchanged (both sides scale by the same factor).
- Tangency: line through S tangent at C iff radius OC perpendicular
  to SC; under normalization this is Re((s-c)*conj c)=0 as encoded.
  The Pythagorean characterization and the Re form are equivalent
  given |c|=1; that equivalence is a small standalone lemma.
- Interior: P inside triangle ABC iff strict barycentric
  coordinates alpha,beta,gamma > 0 summing to 1; similarity maps
  barycentric coordinates unchanged, so positivity transports.
- Second intersections: collinearity is similarity-invariant;
  real-parameter form p = a + t(k-a) transports unchanged.
- Non-degeneracy: distinct A,B,C on a circle are non-collinear;
  existence of S excludes CA parallel CB, as in the official paper.
Remaining gap = one bridge lemma (statement only, not proved):
for every Euclidean configuration satisfying Imo2010P4Statement
hypotheses there exist unit-circle a,b,c,p,k,l,m,s satisfying the
complex hypotheses with distances scaled by a common positive
factor, and conversely. Lean statement to be added in a later
slice on Lead instruction; not proved, no verified claim.

Made with love by HCSMEDIA and TimFromHCS.
