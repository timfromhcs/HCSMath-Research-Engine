# Proof explanations / Proof-Erklärungen — Wave 15

Wave 15 deepens the Wave 14 big-problem partial lemmas. Every entry
is an exact finite/step sub-statement; **no big problem is solved**.
DE/EN idea, Lean mechanism, axioms from the `#print axioms` readout
in `lean/HCSMath/Wave15.lean` (Lean 4.36.0, exit 0, no `sorryAx`),
and the neutral counter-profile (Gegenprofil, no oracle).

1. `collatz_reach_1_to_50_wave15` — DE: Jeder Startwert 1..50
   erreicht 1 in höchstens 200 Collatz-Schritten; der Kernel rechnet
   die endliche Liste exakt nach (`decide`). EN: every start 1..50
   reaches 1 within 200 steps, by kernel computation. Axioms: none.
   Gegenprofil: 50 Startwerte, Collatz allgemein bleibt offen.
2. `collatz_reach_97_wave15` — 97 braucht 118 Schritte (längste
   Bahn unter 100 in unserer Rechnung), Fuel 200 reicht. Axioms:
   none. Gegenprofil: ein Startwert; die 118 ist unsere
   Python-Rechnung, bewiesen ist nur „erreicht 1 in ≤200".
3. `goldbach_even_4_to_50_wave15` — jede gerade Zahl 4..50 ist
   Summe zweier `primeCheck15`-Zahlen, endliche Liste per `decide`.
   Axioms: none. Gegenprofil: Schranke 50, `primeCheck15` ist unser
   Trial-Division-Prädikat, nicht Mathlib `Nat.Prime`.
4. `goldbach_1000_wave15` — 1000 = 47 + 953, beide bestehen
   `primeCheck15` (Rekursionstiefe explizit erhöht, Kernel prüft
   trotzdem exakt). Axioms: none. Gegenprofil: eine Zahl.
5. `twin_prime_pairs_wave15` — (11,13), (17,19), (29,31), (41,43)
   sind Twin-Paare unter `primeCheck15`. Axioms: none.
   Gegenprofil: vier Paare, Unendlichkeit nicht berührt.
6. `primeCheck15_rejects_91_221_wave15` — adversariale Falle:
   91 = 7·13 und 221 = 13·17 sehen prim aus, das Prädikat lehnt
   beide ab. Axioms: none. Gegenprofil: genau solche
   Schein-Primzahlen muss eine neutrale Prüfung aktiv suchen.
7. `primeCheck15_no_divisor_wave15` — DE: Besteht n den Check, hat
   n keinen Teiler d mit 2 ≤ d < n; Beweis durch Entfalten der
   Definition und `List.all`. EN: soundness direction of the
   predicate. Axioms: propext, Quot.sound. Gegenprofil: nur diese
   Richtung; Äquivalenz zu `Nat.Prime` ist noch nicht bewiesen.
8. `beal_bounded_box_wave15` — endliche Box: Basen 1..5,
   Exponenten 3..4; jede Lösung A^x+B^y=C^z in der Box hat
   gcd(A, gcd(B,C)) ≠ 1. Axioms: none. Gegenprofil: Abwesenheit in
   der Box ist **kein** Beal-Beweis; die Dez-2026-Beal-Behauptung
   bleibt `claimed / unverified`.
9. `abc_example_1_8_9_wave15` — 1+8=9, gcd(1,8)=1, 9 > 2·3
   (Produkt der verschiedenen Primteiler von 1·8·9). Axioms: none.
   Gegenprofil: konkrete Arithmetik, keine rad/quality-Definition
   behauptet oder bewiesen.
10. `ap_spacing_wave15` — allgemeine AP-Abstände (a+d)−a = d und
    (a+2d)−(a+d) = d per `omega`. Axioms: propext, Quot.sound.
    Gegenprofil: Sub-Lemma im Erdős-AP-Kontext, Erdős #3 unberührt.
11. `prime_gap_113_127_wave15` — 113 und 127 bestehen den Check,
    alles dazwischen (114..126) fällt durch: eine Primzahllücke
    der Länge 14. Axioms: none. Gegenprofil: eine Lücke, keine
    Aussage über maximale Lücken.
12. `int_sub_sq_expand_wave15` — (a−b)² = a² − 2ab + b² per
    `grind`. Axioms: propext, Classical.choice, Quot.sound.
    Gegenprofil: Standardidentität, keine Neuheit.

## Neutral rule

No oracle: solver/model/search output (including our own Python
bounded search in `src/hcsmath/adversarial.py`) is a proposal.
Verification = kernel check + axiom audit + statement fidelity +
independent re-check. Bounded absence of counterexamples is never
upgraded to a proof. See [../ADVERSARIAL_NEUTRAL.md](../ADVERSARIAL_NEUTRAL.md).
