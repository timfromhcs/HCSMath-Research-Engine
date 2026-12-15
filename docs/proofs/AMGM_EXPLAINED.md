# AM-GM family explained (EN/DE)

Plain-language companion to `lean/HCSMath/AmGm.lean`. Every proof
idea below is the one written into the Lean docstrings; the kernel
evidence (CI runs, axiom audits) is in `VERIFIED_RESULTS.md`.

## English

All of these inequalities come from one humble fact: **a square is
never negative**. `(a - b)² ≥ 0` rearranged gives `4ab ≤ (a+b)²`
(AM-GM squared, all reals). Dividing things by positive denominators
turns the same square into the ratio form `a/b + b/a ≥ 2`, the
reciprocal form `4/(a+b) ≤ 1/a + 1/b`, and — after taking square
roots — the classical `√(ab) ≤ (a+b)/2`. Positivity matters: drop
it and counterexamples appear immediately (independent auditor
pass, 2026-12-15).

**Cauchy-Schwarz** (two and three terms) uses Lagrange's identity:
the gap between the two sides is *exactly* a sum of squares such
as `(ad − bc)²`. **Titu's lemma** (Engel form) repackages
`squares over positives`: `a²/x + b²/y ≥ (a+b)²/(x+y)` — the gap
numerator is the single square `(ay − bx)²`. Applying it twice
gives the three-term version.

**Nesbitt's inequality** `a/(b+c) + b/(c+a) + c/(a+b) ≥ 3/2`
rewrites each fraction as `a²/(a(b+c))`, applies three-term Titu,
and finishes with `(a+b+c)² ≥ 3(ab+bc+ca)` — itself half the sum of
the three pairwise squared differences. Equality in AM-GM holds
exactly when the numbers are equal; the file proves that too.

The **harmonic-geometric-arithmetic chain** `2ab/(a+b) ≤ √(ab) ≤
(a+b)/2` and **quadratic ≥ arithmetic** `(a+b)/2 ≤ √((a²+b²)/2)`
fall out of the same square facts. The **triangle inequality** for
two-term vectors is Cauchy-Schwarz after squaring.

## Deutsch

Alle diese Ungleichungen kommen aus einer einzigen bescheidenen
Tatsache: **Ein Quadrat ist nie negativ.** `(a − b)² ≥ 0` umgestellt
ergibt `4ab ≤ (a+b)²` (AM-GM quadriert, für alle reellen Zahlen).
Teilen durch positive Nenner macht daraus die Quotientenform
`a/b + b/a ≥ 2`, die Kehrwertform `4/(a+b) ≤ 1/a + 1/b` und — nach
Wurzelziehen — das klassische `√(ab) ≤ (a+b)/2`. Positivität ist
wesentlich: ohne sie gibt es sofort Gegenbeispiele (unabhängiger
Auditor-Pass, 15.12.2026).

**Cauchy-Schwarz** (zwei und drei Terme) nutzt die Lagrange-
Identität: Die Differenz beider Seiten ist *exakt* eine Summe von
Quadraten wie `(ad − bc)²`. **Titus Lemma** (Engel-Form) verpackt
`Quadrate durch Positive` neu: `a²/x + b²/y ≥ (a+b)²/(x+y)` — der
Zähler der Lücke ist das eine Quadrat `(ay − bx)²`. Zweimal
angewendet ergibt das die Drei-Term-Version.

Die **Nesbitt-Ungleichung** schreibt jeden Bruch als
`a²/(a(b+c))`, wendet das Drei-Term-Titus an und endet mit
`(a+b+c)² ≥ 3(ab+bc+ca)` — selbst die Hälfte der Summe der drei
paarweisen quadrierten Differenzen. Gleichheit in AM-GM gilt genau
bei gleichen Zahlen; auch das ist im File bewiesen.

Die Kette **harmonisch ≤ geometrisch ≤ arithmetisch**
`2ab/(a+b) ≤ √(ab) ≤ (a+b)/2` und **quadratisch ≥ arithmetisch**
`(a+b)/2 ≤ √((a²+b²)/2)` folgen aus denselben Quadrat-Tricks. Die
**Dreiecksungleichung** für Zwei-Term-Vektoren ist Cauchy-Schwarz
nach dem Quadrieren.
