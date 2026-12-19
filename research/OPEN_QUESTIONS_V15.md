# Open questions for V15

Checked 2026-12-19 UTC. The pinned Formal Conjectures files below are sources
for their formal statements and catalog labels. Original problem pages and
current literature need a separate check before a proof or novelty claim.

| Target | Question and source | Decision |
| --- | --- | --- |
| Erdős 137 | [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/137.lean) asks whether a product of at least three consecutive positive integers can be powerful. Catalog labels it open. | Continue finite prime-divisor certificates. Length 48 and starts 1–180 have Lean evidence. General case remains unverified. |
| Erdős 406 | [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/7db2ea3b91bfbd0ab620215163e6c488bbb916d5/FormalConjectures/ErdosProblems/406.lean) asks whether only finitely many powers of two use digits 0 and 1 in base 3. Catalog labels it open. | Extend finite certificates when resources allow. Finite checks do not prove finiteness. |
| Erdős 595 | [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/590af12ac995ed3a4ce9b10f3797838eb476d415/FormalConjectures/ErdosProblems/595.lean) includes a graph question about countable unions of triangle-free graphs. | Check the exact graph hypotheses and existing lemmas before selecting a structural subgoal. Full status unverified here. |
| Erdős 789 | [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/6db7c07924877fb79795d24585973200f9213d6b/FormalConjectures/ErdosProblems/789.lean) records the question whether the defined h(n) is Θ(√n). It also records solved bounds. | Study the cited bounds and prior formalizations first. No new proof claimed. |
| Erdős 367 | [Pinned statement](https://github.com/google-deepmind/formal-conjectures/blob/56ad78430e5c7c7beb6f49e234a1976e1f430bcc/FormalConjectures/ErdosProblems/367.lean) distinguishes two questions on products of full parts. The catalog labels the first open and second solved. | Keep conditional hypotheses explicit. Check the original source and existing proofs before formalization. |

The [catalog milestone](https://github.com/google-deepmind/formal-conjectures/milestone/1)
tracks formalization work. A formalized statement does not by itself establish
that the problem is solved or that a result is novel.

For project documentation, the [GitHub repository guidance](https://docs.github.com/en/repositories/creating-and-managing-repositories/best-practices-for-repositories)
was checked on the same date. The README links installation, verification,
contribution, security, citation and license information. No external service
was enabled by this documentation change.
