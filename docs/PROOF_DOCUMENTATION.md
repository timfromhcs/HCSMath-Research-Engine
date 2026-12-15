# Proof documentation standard

Adopted 2026-12-15 (Lead). Modelled on the Mathlib documentation
style (<https://mathlib.org/contribute/doc.html>, checked 2026-12-15)
plus this repo's evidence rules from `AGENTS.md`. Every new Lean file
and every major theorem in this repo follows it.

## File header (in order)

1. Copyright/license comment (MIT, see `LICENSE`).
2. Module token/imports, grouped and sorted.
3. Module docstring `/-! ... -/` on its own lines:
   - `# Title` (first-level header) + one-paragraph summary of content.
   - `## Main statements` — what is proved here, and its status
     vocabulary in this repo (never upgraded beyond evidence).
   - `## Implementation notes` — proof strategy, key tactics/lemmas,
     any deviation between the mathematical statement and the formal one.
   - `## References` — textbooks/papers/URLs actually consulted,
     with the date checked recorded in `RESEARCH_LOG.md`.
   - `## Tags` — keywords for search.

## Docstrings

- Every definition and major theorem carries a `/-- ... -/` docstring
  (Mathlib requires this; we follow it). Complete sentences end with
  a period; named theorems are bold in the text.
- The docstring states the **mathematical meaning** in English first,
  then any formalization choices (domain restrictions, Nat truncated
  subtraction, division definedness, etc.). If the formal statement
  differs from the informal one, the docstring must say how.
- Proof idea in 1–3 sentences: the key inequality/identity/induction
  step, not a tactic transcript. Tactic names may be mentioned, but
  the mathematics must be readable without running Lean.
- Backticks for declaration names; raw URLs in angle brackets;
  LaTeX via `$...$` where needed.

## Evidence footer (repo-specific, appended to Mathlib style)

At the end of each file, `#print axioms` lines for every theorem in
the file (the existing repo pattern). A theorem may be described as
formally verified only after: kernel exit 0 on the exact file,
axiom output subset of {propext, Classical.choice, Quot.sound},
and a `VERIFIED_RESULTS.md` entry recording command + date.
Until then the module docstring says `pending_verification` —
in plain words, without banned tokens (CI greps `lean/` raw).

## Fidelity record

Before formalizing, `RESEARCH_LOG.md` gets an entry with: the source
statement **verbatim**, source URL, date checked, and translation
choices. The Lean docstring then references that entry. A proof of a
mistranslated statement verifies nothing about the original problem.

## Worked example

`lean/HCSMath/AmGm.lean` (two-variable AM–GM corollaries) is the
reference implementation of this standard in this repo.
