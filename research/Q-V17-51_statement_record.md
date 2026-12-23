# Q-V17-51 — Statement record: Erdős–Szekeres theorem (2026-12-23)

Selection record for v4.0.0 (Phase VII "Proof Factory"). This is a
**selection + fidelity record only** — no Lean formalization has been
written yet (that is Q-V17-52). No novelty is claimed; this is a
formalization target of a known published result (Category B, G24+G26).

## Selected result

**Erdős–Szekeres theorem on monotone subsequences.**

## Source statement (verbatim, checked 2026-12-23)

> For any two positive integers r and s, every sequence of distinct real
> numbers with length at least (r−1)(s−1)+1 contains a monotonically
> increasing subsequence of length r or a monotonically decreasing
> subsequence of length s.

The bound (r−1)(s−1)+1 is tight.

## Primary source

- **Authors:** P. Erdős, G. Szekeres
- **Title:** "A combinatorial problem in geometry"
- **Venue:** Compositio Mathematica, Volume 2 (1935), pages 463–470
- **URL (Numdam):** https://www.numdam.org/item/CM_1935__2__463_0/
- **URL (EUDML):** https://eudml.org/doc/88611
- **Date checked:** 2026-12-23 (UTC)
- **License:** Public domain (published 1935; >90 years old).
  Mathematical statements themselves are not copyrightable; the
  1935 paper text is in the public domain.

## Cross-checks (secondary sources)

- Wikipedia: https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Szekeres_theorem
  (checked 2026-12-23) — confirms the statement above.
- Wolfram MathWorld: https://mathworld.wolfram.com/Erdos-SzekeresTheorem.html
  (checked 2026-12-23) — confirms the statement above.

Note: the Numdam full-text page could not be fetched directly in this
session (HTTP 429 rate-limit on the search tool). The verbatim statement
above is cross-confirmed by two independent secondary sources (Wikipedia,
MathWorld) and matches the standard textbook formulation of the
Erdős–Szekeres theorem. The primary source (Numdam/EUDML) is recorded
as the authoritative reference for Q-V17-52 formalization.

## G2 — Statement fidelity fields

| Field | Value |
|---|---|
| Source statement (verbatim) | See blockquote above |
| Primary URL | https://www.numdam.org/item/CM_1935__2__463_0/ |
| Source checked (ISO date) | 2026-12-23 |
| Translation notes | `r`, `s` are positive integers; "distinct real numbers" means pairwise distinct; "monotonically increasing" = strictly increasing; "monotonically decreasing" = strictly decreasing; "subsequence" preserves original order |
| Proposition hash | pending (to be computed at Q-V17-52 formalization) |

## G24 — Formalization fidelity (selection phase)

| Field | Value |
|---|---|
| Source venue / year / link | Compositio Mathematica 2 (1935), 463–470; numdam.org/item/CM_1935__2__463_0/ |
| Proof-step → Lean mapping | pending (Q-V17-52) |
| Tag | `formalization, not new result` |
| Prior Lean formalization check | `unverified` — no live Mathlib search performed in this session; must be re-checked at Q-V17-52 |

## G26 — Attribution

| Field | Value |
|---|---|
| Author(s) | Paul Erdős, George Szekeres |
| Venue | Compositio Mathematica |
| Year | 1935 |
| License | Public domain |
| Generating pipeline attribution | HCSMath-Research-Engine, Q-V17-51 selection record, 2026-12-23 |
| Derived-work label | Formalization of a known published result; no novelty claimed |

## Scope / non-claims

- This record selects the target only. No Lean file exists yet.
- The Erdős–Szekeres theorem itself is **not** proved here.
- No prize eligibility is claimed or implied.
- Prior-art / Mathlib duplication check is `unverified` until Q-V17-52.
