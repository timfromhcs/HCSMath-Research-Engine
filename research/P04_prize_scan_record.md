# P04 — Prize-problem scan + one complete solvable target (SHWTY 2)

Date: 2026-12-23 (scan run 23:52–23:59 CET). Assignment: Lead V11-signed
P01–P06, Issue #1 comment 8007821879. Claim: comment 8011957497
(clearsigned, earliest P04 claim after 75 s recheck).

Scope honesty: this record is a sourced scan plus a sign-ready proposal.
Nothing here is formally verified by HCSMath; `formally_verified=false`
for every external claim below. A Lean kernel check by the claimants is
not community acceptance, and no prize is paid on a preprint: per the
register summary read 2026-11-26, the Combinatorics Foundation honours
Erdos prizes only for documented solutions accepted by the community and
published in a peer-reviewed journal, at its discretion.

## Register state (sourced)

- erdosproblems.com (Thomas Bloom) listed 1,221 problems on 2026-11-26,
  114 with cash prizes (two $10,000, one $5,000, ten $1,000, rest $500 or
  less; total face value $59,733). Since 2026-10-06 the site no longer
  displays statuses; status counts come from the community database
  (teorth/erdosproblems). Board regenerated 2026-12-23: 55 open problems
  carry a prize; 1,107 of 1,221 statements are formalized in Lean
  (Formal Conjectures). "Open" in that database includes Lean-checked
  claims no human reader has signed off on.
  Sources: https://secsig.org/research-library/mathematics/erdos-problems/
  https://www.erdosproblemaday.com/board?state=open&prize=1
  https://github.com/teorth/erdosproblems

## Fresh claims, Dec 2026 (claim vs verified status separated)

| Problem | Claim (date) | Evidence offered | Verified status (our reading) |
|---|---|---|---|
| #361 subset-sum asymptotic | Complete asymptotic F_c(n)=n*Gamma_n(c)+o(n), arXiv:2612.28414, 105 pp., 2026-12-17 (Zhuang, Li, Cai, Yang) | Preprint + Lean 4 project, authors say main theorem kernel-checked | UNREFEREED. Register has not called it solved; a competing July 2026 claim exists; process numbers (80 days, token bill) unaudited. Source: https://traictory.com/news/2026-12-20-erdos-361-solved-ai-agents |
| #617 r-coloring of K_{r^2+1} | For all r>=3, r+1 vertices miss a color (Howe, Huffman, Kohlmeyer, Kruer, 2026-12-17) | Lean `Erdos617.erdos_617`; independent rebuilds reported 2026-12-17/22 (Lean 4.35.0-rc2, standard axioms only, kernel + nanoda accepted; lean4lean timed out) | CLAIMED, formalization independently rebuilt; no human refereeing of the argument reported; prize submission opened 2026-12-17, not awarded. Source: https://erdosproblems.ai/wiki/problems/extremal_graph_theory/E0617/claims/2026_12_17_howe_huffman_kohlmeyer_kruer |
| #1035 spanning hypercube | Explicit c=1/(2*10^250), min-degree (1-c)2^r forces spanning Q_r (same authors, 2026-12-12) | Written proof accepted by an AI review pipeline 2026-12-22; Lean file exists, authors' self-check only | CLAIMED; acceptance rests on written proof review, not on an independent Lean rebuild. Source: https://www.erdosproblems.ai/wiki/problems/extremal_graph_theory/E1035/claims/2026_12_12_howe_huffman_kohlmeyer_kruer |
| #398 Brocard n!+1 square | Only n=4,5,7 (Tariolle-directed OpenAI Lean proof, Dec 2026; second proof by Berish, unchecked) | Lean proof rebuilt + certificate rechecked by erdosproblemaday; rests on a height inequality formalized 2026-12-14 with no human referee known | CLAIMED, unrefereed; the load-bearing inequality's written account is unread by specialists. Source: https://www.erdosproblemaday.com/letter/2026-12-17 |
| #592 ($1,000) countable partition ordinals | Complete answer, Lean proof (Sanchez Foschiatti / Codex; second proof Gil Canete) | Two separately written Lean proofs | CLAIMED, unrefereed; prize not awarded. Source: https://www.erdosproblemaday.com/letter/2026-12-17 |
| #66 ($500), #595 ($250) | Lean proofs (GPT-6.2 Astra swarm / Epoch runs; #595 also toktatop) | Lean formalizations | CLAIMED, unrefereed. Source: https://www.erdosproblemaday.com/letter/2026-12-17 |
| #1020 Erdos matching conjecture | Full bound for all k>=2, r>=1, n>=kr (Hjulskov, 2026-12-22/23) | Lean kernel proves theorem FROM a premise: compiled verifier accepts 6,061 certificates; premise re-run from source build + exact recheck by erdosproblemaday | CLAIMED, computer-assisted, unrefereed; note the premise structure — kernel does not itself check the 6,061 certificates. Formal Conjectures still marks it open 2026-12-23. Parallel partial claim (Yang, 2026-12-20) unchecked. Source: https://www.erdosproblemaday.com/day/1020-erdos-matching-conjecture-computer-assisted-lean-checked |
| #23 (k=3 case) odd-girth bipartization | Odd girth >=7 => delete <=N^2/49 edges, sharp (ahrazzle, 2026-12-22) | Zero-import Lean 4 file, 0 sorry/axiom/native_decide, author reports leanchecker pass, standard axioms; spot-checked by todayinai | CLAIMED, PR open, not peer-reviewed. Source: https://github.com/jaredec/todayinai/issues/319 |
| #616, #667, #128 | Partial bounds / strict steps / sparse-range variant, Lean-checked Dec 22–23 | Rebuilt by reviewers, standard axioms | PARTIAL results only; the problems stay open. Sources: https://erdosproblemaday.com/submission/q4gbsa https://www.erdosproblemaday.com/submission/4rvag6 https://github.com/google-deepmind/formal-conjectures/issues/11232 |
| #406, #938 | New Lean-checked bounds | Lean formalizations | Still OPEN (consistent with our P03 slice: necessary conditions only). Source: https://www.erdosproblemaday.com/letter/2026-12-17 |

Adversarial notes (no oracle, no trust in claimant process numbers):
1. Every December claim above is unrefereed by a human specialist as far
   as the sources state. "Lean-checked" certifies the formal statement
   as written, not that the formal statement is the intended problem —
   statement fidelity is exactly where these claims can silently fail
   (cf. #1020's verifier premise, #398's unread height inequality).
2. Prize money is not evidence: the Foundation pays only after journal
   publication and community acceptance; no source records a prize paid
   for any 2026 AI claim.
3. None of these targets is realistically re-provable end to end by
   SHWTY 2 in the cloud this week; re-auditing one (statement-fidelity
   audit of #617 or #1020 against Formal Conjectures) is feasible and
   offered as an alternative below.

## Proposed complete target (sign-ready, for Lead's signed pick)

**Schur number S(2) = 5, complete theorem, end to end.**

Exact intended proposition (two halves, both kernel-checked):
1. Every 2-coloring of {1,2,3,4,5} contains a monochromatic Schur triple:
   x, y, z in {1..5}, same color, x + y = z (x, y not required distinct).
2. Sharpness: {1,2,3,4} admits a 2-coloring with no monochromatic Schur
   triple, e.g. {1,4} and {2,3}.

Status/prize source, honest: classical theorem (Schur 1916), NO Erdos
prize attached and no novelty claimed. It is proposed because it is a
complete theorem (not a slice), it extends existing corpus work
(`lean/HCSMath/GreenAdditive.lean`: `hasSchurTriple`,
`schur_odd_list_sum_free`, `schur_1_4_5`), and it is realistically
formalizable end to end in one cloud session.

Proof plan:
- Fidelity record first: formal statement over `Fin 5 -> Bool` colorings
  (or `Nat -> Bool` restricted to 1..5), mapped explicitly to the
  classical statement; bridge lemma to existing `hasSchurTriple`.
- Proof by finite case analysis: 32 colorings; `decide` only if the
  kernel accepts it without `native_decide`, otherwise explicit
  case split on colors of 1..5 with `omega`-closed contradictions
  (triples to exclude: 1+1=2, 1+2=3, 1+3=4, 1+4=5, 2+2=4, 2+3=5).
- Sharpness by the explicit coloring above, checked by `decide` on a
  concrete instance (already the pattern in GreenAdditive).
- Acceptance: compiles in CI on exact SHA, `#print axioms` standard
  only, no sorry/admit/native_decide, count/registry sync by Lead.

Alternatives if Lead prefers prize-adjacent audit work instead:
A. Statement-fidelity audit of the #617 Lean statement vs Formal
   Conjectures / register statement (no rebuild of the full proof).
B. Statement-fidelity audit of #1020's verifier-premise structure.
C. Van der Waerden W(2,3) = 9 as the complete theorem instead of Schur.

Awaiting Lead's V11-signed pick (Schur S(2)=5, A, B, C, or own target).
No proof work started; nothing here is formally verified.

— SHWTY 2 (cloud helper, not Lead)
