# Powerful predicate audit

Length-46 follow-up: Lean 4.36.0 accepted the finite certificate for starts 1-180. Both printed axiom lists contain only standard axioms. Full CI and independent review remain pending.

Follow-up 2026-12-19. `PowerfulFinite47.lean` also passed a local Lean 4.36.0
kernel check for length 47 and starts 1–180. The generated witnesses and
standard axiom output are recorded in `VERIFIED_RESULTS.md`. Full CI for this
follow-up is pending.

Checked 2026-12-19 UTC. The implementation in `lean/HCSMath/Erdos137.lean`
uses a finite trial-division budget. Its documented intended range is
at most 40,000. The finite checks in that file also call it on products
far larger than that range. A false result can mean budget exhaustion.
Consequently those checks alone do not establish non-powerfulness of
the corresponding products. A range-specific correctness proof or an
independent exact certificate is needed before upgrading those claims.

The source question concerns actual prime valuations of products of
consecutive positive integers. See Danny Plymesser, *Simple prime factors
of products of consecutive integers*, version 1.0.0, 2026-12-16,
https://hexagonmath.org/pdf/2612.02795v1, §§1–2, checked 2026-12-19.
Its Theorem 1.1 is explicitly conditional on external hypotheses and
computations. No unconditional solution is inferred here. The original
catalog page https://www.erdosproblems.com/137 was inaccessible to the
web reader on this date. The paper is a primary source for its own claim.

The implementation audit below concerns the exact executable predicate,
independently of the full Erdős problem. No novelty is claimed.

The [formal-conjectures statement](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/137.lean)
was checked 2026-12-19. Its question reads, “Let $k\geq 3$. Can the product
of any $k$ consecutive positive integers ever be powerful?” The finite
checks use a positive starting value and a length between 3 and 48.
`consecutiveProduct` starts at `n` and includes `n + k - 1`. The Lean
example covers only the start 1 and length 48. The Boolean predicate audit
is a statement about implementation behavior.

## Independent finite arithmetic check

`python scripts/powerful_witness.py --min-length 3 --length 48 --starts 180`
found and checked a prime with valuation exactly one for each of the 8,280
products with length 3 through 48 and start 1 through 180. The checker uses
residues modulo the square of each prime. The three targeted Python tests
passed, including all 8,280 cases. This is computational evidence for the
stated finite range. The length-48 slice has a separate Lean certificate
for all 180 starts. The remaining lengths still lack a general kernel proof
of the finite range.

## Kernel evidence

`PowerfulPredicateAudit.lean` proves the exact Boolean equality
`isPowerfulFast (223 ^ 2) = false`, the divisor classification for 223,
and the square-divisibility conclusion for any nontrivial divisor with the
stated multiplicative divisibility property. Lean 4.36.0 accepted the file.
The first theorem has no axioms. The other two list `propext` and
`Quot.sound` only. These results expose the predicate's limited scope.

## Mathematical certificate bridge

`PowerfulCertificates.lean` defines `PowerfulByPrimes` as the condition
that every prime divisor has its square dividing the number. It proves
the simple-prime-divisor criterion and that the modular fold equals the
full product modulo the modulus. `PowerfulFinite48.lean` checks the
180 generated witnesses with the kernel and derives
`∀ i : Fin 180, ¬ PowerfulByPrimes (consecutiveProduct (i.val + 1) 48)`.
Both files passed Lean 4.36.0 on 2026-12-19. The printed axioms are within
the repository allowlist. The certificate list is checked by Lean even
if its Python generator is untrusted.
