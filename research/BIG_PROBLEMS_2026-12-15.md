# Big Problems — research scan 2026-12-15

Date checked: **2026-12-15**. This is a sourced status scan, not a
solution claim. Every 2026 AI-assisted resolution found in secondary
sources is labelled **`claimed / unverified`** until a sponsor or the
mathematical community accepts it through refereed publication and the
sponsor's waiting/acceptance rules. A Lean kernel check of a formal
statement is not, by itself, proof that the formal statement is the
intended problem (statement fidelity), nor a prize award.

## Top list

| Problem | Exact statement (short exact form) | Source (checked 2026-12-15) | Reward / status | Difficulty 1-10* | Formalizable sub-step | Next attack point |
|---|---|---|---|---:|---|---|
| Riemann Hypothesis | Every nontrivial zero of ζ(s) has Re(s)=1/2 | https://cairn-commons.com/guides/millennium-prize-problems-status-2026 ; https://en.wikipedia.org/wiki/Millennium_Prize_Problems | Clay US$1,000,000; Poincaré only Clay-solved; 2026 RH claims `claimed / unverified`, no award | 10 | ζ / zero statement fidelity vs Formal Conjectures | Independent statement audit of claimed Lean artifact, no oracle trust |
| Navier–Stokes | Smooth finite-energy 3D solutions exist globally or blow up (Clay statements A–D) | https://cairn-commons.com/guides/millennium-prize-problems-status-2026 | Clay US$1,000,000; 2026 blow-up claims `claimed / unverified`, no award | 10 | Formalize one Clay clause exactly | Clause-by-clause fidelity checklist |
| Yang–Mills + mass gap | Construct quantum Yang–Mills on R⁴ with mass gap > 0 | https://secsig.org/research-library/mathematics/millennium-prize-problems/ | Clay US$1,000,000; existence-half claim `claimed / unverified`, mass gap open in sources | 10 | Separate existence vs mass-gap statements | Track which half any artifact actually proves |
| P vs NP | Is P = NP? | https://en.wikipedia.org/wiki/Millennium_Prize_Problems | Clay US$1,000,000; open, no accepted resolution in sources | 10 | Turing-machine / complexity definitions in Lean | Barrier literature (relativization/algebraization) formal notes |
| Hodge Conjecture | Hodge classes on smooth projective varieties are rational combinations of algebraic cycle classes | https://en.wikipedia.org/wiki/Millennium_Prize_Problems | Clay US$1,000,000; open | 10 | Special cases / definitions | Literature map of known special cases |
| Birch–Swinnerton-Dyer | rank E(Q) = order of vanishing of L(E,s) at s=1 | https://en.wikipedia.org/wiki/Millennium_Prize_Problems | Clay US$1,000,000; open, partial results | 10 | Elliptic-curve rank examples | Compute small curves, formalize definitions |
| Beal Conjecture | A^x+B^y=C^z, A,B,C,x,y,z positive integers, x,y,z>2 ⇒ A,B,C have a common prime factor | https://en.wikipedia.org/wiki/Beal_conjecture ; https://jointmathematicsmeetings.org/grants-awards/prizes-awards/palist.cgi | AMS US$1,000,000 for refereed proof/counterexample; Dec 2026 OpenAI claim `claimed / unverified`, no award | 9 | Finite exponent/base search; example 3³+6³=3⁵ | Adversarial statement audit; bounded counterexample search (not a proof) |
| Erdős problems (register) | 1,221 problems; e.g. #3: A⊂N, Σ_{n∈A}1/n=∞ ⇒ A contains arbitrarily long arithmetic progressions | https://secsig.org/research-library/mathematics/erdos-problems/ ; https://www.erdosproblemaday.com/board?state=open&prize=1 | 114 prizes, total face value US$59,733 in source; #3 US$5,000, #142 US$10,000 listed open/no proof in board source; payment needs peer-reviewed acceptance | 5-10 | Pick one small open statement already formalized | Re-check live register per target before work |
| Collatz | Iterating n→n/2 (even), 3n+1 (odd) reaches 1 for every positive integer | https://www.mathgod.org/top-20/ ; https://cairn-commons.com/fields/number-theory | No prize found in sources; open; checked to large bound in sources (secondary) | 9 | Step function, even/odd lemmas, finite orbits | Wave14: kernel-checked step lemmas + orbit of 27 (partial only) |
| Goldbach (strong) | Every even integer >2 is sum of two primes | https://cairn-commons.com/fields/number-theory ; https://www.mathgod.org/top-20/ | No prize found in sources; open; verified to 4·10¹⁸ in secondary source | 9 | Finite ranges, prime-check predicate | Wave14: 100=47+53 and even 4..20 finite check (partial only) |
| Twin Prime | Infinitely many primes p with p+2 prime | https://cairn-commons.com/fields/number-theory | No prize found; open; bounded gap ≤246 in published work per source, smaller 2026 values `claimed / unverified` | 9 | Explicit twin pairs, gap definitions | Wave14: (11,13) pair; next: prime-gap data graphic |
| abc Conjecture | ∀ε>0, finitely many coprime a+b=c with c>rad(abc)^(1+ε) | https://cairn-commons.com/fields/number-theory ; https://thedailydiff.dev/video/2026-12-13-openai-abc-lean/ | No prize found; Dec 2026 claims `claimed / unverified`, expert check pending in sources | 10 | rad / quality for concrete triples | Concrete triple computations with exact rad definition |
| Schanuel / Vojta / Bombieri–Lang | Algebraic independence / height inequalities (see sources) | https://vwulf.github.io/ettuge/FP/lean-ai-formalization.html ; https://thedailydiff.dev/video/2026-12-13-openai-abc-lean/ | No prize found; Dec 2026 Lean-backed claims `claimed / unverified` in secondary sources | 10 | Statement-fidelity audit only | Do not target proof; monitor independent builds |
| AI/Lean formalization scale | Industrial-scale Lean artifacts, explanation scarcity | https://vwulf.github.io/ettuge/FP/lean-ai-formalization.html ; https://novumindex.org/entries/compressing-lean-rh-proof-human-2026 | Research direction, no prize | 6 | Proof explanation + neutral adversarial profile | This wave: graphics, explanations, no-oracle Gegenprofil |

\* Difficulty/formalizability scores in `docs/graphics/problem-map.svg`
are HCSMath editorial estimates for planning, explicitly **not an
oracle** and not a mathematical result.

## Selected attack targets (this wave)

1. **Large, partial result:** Goldbach/Collatz/Twin-Prime/Beal
   sub-lemmas in `lean/HCSMath/Wave14.lean` — exact finite/step
   statements only. They do **not** solve the big problems.
2. **Medium:** Erdős/Compfiles-style small target next: re-check the
   live register, choose one statement already formalized, record
   statement verbatim + source + date before proving anything.
3. **Reachable:** Square-nonnegativity and binomial expansion lemmas
   with full explanations and neutral counter-profile.

## What would change status

Refereed publication, sponsor acceptance after its waiting period,
and independent statement-fidelity review. Until then: `claimed /
unverified`, however impressive a machine check sounds.
