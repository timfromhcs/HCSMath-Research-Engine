/-
  HCSMath — root module of the HCSMath Research Engine Lean library.

  Imports the core-Lean foundation (HCSMath.Basic, checkable without
  Mathlib) and the Mathlib-dependent examples
  (HCSMath.MathlibExamples, requires Mathlib oleans via
  `lake exe cache get`).

  Verification policy: a result is "formally verified" only for the
  exact proposition stated in Lean, only after the Lean kernel has
  accepted the file containing it, and only with no placeholder proofs
  and no the placeholder axiom in its axiom audit. See ../VERIFIED_RESULTS.md.
-/

import HCSMath.Basic
import HCSMath.Wave5
import HCSMath.Wave6
import HCSMath.Wave7
import HCSMath.Wave8
import HCSMath.Wave9
import HCSMath.Wave10
import HCSMath.Wave11
import HCSMath.Wave12
import HCSMath.Wave13
import HCSMath.Wave14
import HCSMath.Wave15
import HCSMath.Wave16
import HCSMath.Wave17
import HCSMath.Wave18
import HCSMath.MathlibExamples
import HCSMath.AmGm
import HCSMath.Imo2010P4
import HCSMath.Imo2010P4Complex
import HCSMath.Imo2010P4Bridge
import HCSMath.Erdos406
import HCSMath.Erdos406B
import HCSMath.Erdos406C
import HCSMath.Erdos406D
import HCSMath.Erdos406E
import HCSMath.Erdos406F
import HCSMath.Erdos406G
import HCSMath.Erdos406General
import HCSMath.Erdos137
import HCSMath.Erdos137General
import HCSMath.PowerfulPredicateAudit
import HCSMath.PowerfulCertificates
import HCSMath.PowerfulFinite48
import HCSMath.PowerfulFinite49
import HCSMath.PowerfulFinite50
import HCSMath.PowerfulFinite47
import HCSMath.PowerfulFinite46
import HCSMath.Erdos373
import HCSMath.Erdos1004
import HCSMath.Sidon
import HCSMath.Erdos153
import HCSMath.Erdos153Gap
import HCSMath.Erdos153Struct
import HCSMath.GreenAdditive
import HCSMath.BealBounds
import HCSMath.CollatzPrefix
import HCSMath.CollatzAffine
import HCSMath.BenchmarkC1
import HCSMath.ErdosSzekeres
import HCSMath.SchurS2
import HCSMath.GoldbachFinite
import HCSMath.GoldbachExtended
import HCSMath.Bernoulli
import HCSMath.GoldbachExtended300
import HCSMath.Chebyshev
import HCSMath.GoldbachExtended400
import HCSMath.GoldbachExtended500
import HCSMath.GoldbachExtended600
import HCSMath.GoldbachExtended700
import HCSMath.CauchySchwarz4
import HCSMath.SumSquares
import HCSMath.GoldbachExtended800
import HCSMath.GoldbachExtended900
import HCSMath.CauchySchwarz5
import HCSMath.GoldbachExtended1000
import HCSMath.GoldbachExtended1100
import HCSMath.GoldbachExtended1200
import HCSMath.GoldbachExtended1300
import HCSMath.GoldbachExtended1400
import HCSMath.GoldbachExtended1500
import HCSMath.Usa1972P2
import HCSMath.Usa1972P5
