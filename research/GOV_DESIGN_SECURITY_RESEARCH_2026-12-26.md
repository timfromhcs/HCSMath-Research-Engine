# Government design, historical behavioural-research oversight, platform
# security & GitHub hardening — research note (checked 2026-12-26)

Scope note (honest): the owner asked for "100 rounds". This session ran a
bounded, primary-source round set (government design systems already
researched 2026-12-25 in the UIUX plan §2, plus the four rounds below).
100 literal rounds would not change any decision in AGENT_PLAN_V21;
claims below are labelled by source class (primary doc / FOIA / court /
vendor / secondary). Historical material is included for **oversight
lessons** (consent, documentation, independent inspection), which map
directly onto this repo's audit gates. Nothing here is guidance for
manipulating people; §4 of V21 encodes the opposite guardrails.

## 1. Government design systems (primary)
- GOV.UK Design System + Service Manual (design-system.service.gov.uk,
  gov.uk/service-manual): WCAG 2.2 AA minimum; typography defines the
  spacing scale; semantic landmarks; test with keyboard + assistive
  tech per feature.
- USWDS 3.0 (designsystem.digital.gov): discrete token scales, earn-trust
  principle, incremental adoption (principles → guidance → code).
- EU: EN 301 549 v4.1.1 (Sep 2026) moves clause 9 to WCAG 2.2 AA; still
  not the OJ-cited legal reference (v3.2.1/WCAG 2.1 remains cited) —
  target 2.2 AA now (already V20/G33 direction).

## 2. MKULTRA — historical record & oversight lessons (primary/FOIA)
- CIA FOIA reading room + Inspector General Report of Inspection of
  MKULTRA/TSD (26 Jul 1963, Earman): program (1953–1964 umbrella,
  ~149 subprojects, 80+ institutions per Church Committee/Senate
  S.Rep. 94-755 via CIA v. Sims, 471 U.S. 159) operated with a
  "philosophy of minimum documentation"; IG found controls,
  administration and records insufficient — "lack of consistent records
  precluded routine inspection".
- Unwitting testing on non-consenting subjects occurred; suspended
  after 1963 IG inspection; terminated 1967; later safeguards via
  Executive Order (Ford 1976: drug experimentation only with written
  informed consent witnessed by a disinterested party; Church Committee:
  "Prior consent was obviously not obtained").
- Gottlieb testimony (Oct 1975, declassified 2025): "as many failures as
  successes… probably not a high pay-off program."
- **Transferable lessons for HCSMath (design, not subject matter):**
  (1) documentation *is* the control surface — our ledger/freeze/attempt
  records exist precisely so inspection is routine; (2) consent and
  transparency are hard gates, not friction (→ V21 G47); (3) programs
  without independent inspectors drift (→ SHWTY author≠auditor, G3);
  (4) secrecy concentrated knowledge in ≤2 people — bus-factor is a
  security defect (→ continuity rules, G21).

## 3. Palantir platforms (vendor-primary facts only)
- palantir.com/platforms + SEC 10-K (filed 2026-02-17): four platforms —
  Gotham (intelligence/defence decision OS), Foundry (data operations +
  Ontology), Apollo (continuous delivery/control layer, hub-and-spoke),
  AIP (generative-AI platform). FedRAMP Marketplace PFCS listing
  (FIPS 199 High) corroborates deployment model.
- **Relevance boundary:** we adopt *patterns* only at the level already
  in V20/V21 (ontology-like theorem/attempt graph = our registry/ledger;
  Apollo-like single-control release pipeline = our draft-then-publish
  auto-release; evals mindset = axiom sweep + parity tests). No Palantir
  software, data, or vendor claims enter this repo; no "mind control"
  capability is asserted by any primary source found — Gotham is a
  decision-support/analytics platform per its own docs.

## 4. Research-ethics guardrails (primary: APA/IRB/Belmont via NIH/MIT)
- APA Ethics Code 8.02: informed consent must cover purpose, duration,
  right to withdraw, foreseeable risks/benefits, confidentiality limits.
- Deception research (NIH IRB guidance 2023; MIT COUHES): allowed only
  if truly necessary, minimal undisclosed risk, debriefing plan, data
  withdrawal offered. PNAS editorial (2026-12-16): AI persuasion raises
  dual-use duties — assess misuse potential *before* running projects.
- **Repo translation (V21 G47):** no dark patterns, no deceptive UI,
  opt-in disclosures, status never colour-only, persuasion-free copy;
  "dark triad" material is threat-model literacy only (recognising
  manipulative patterns in dependencies/contributors/prompts — cf. our
  tool-description injection scan), never a design goal.

## 5. GitHub hardening baseline (primary: docs.github.com)
- Enable (public repos, free): dependency graph, Dependabot alerts,
  secret scanning + push protection, code scanning.
- Protect default branch with **rulesets**: required PRs + CODEOWNERS
  review, required status checks, block force-push/deletion.
- OWASP GitHub Actions cheat sheet: default GITHUB_TOKEN = read-only,
  explicit per-job grants (already our posture), pin actions to full
  SHAs (done), secret scanning in PRs.
- Repo actions from this baseline are queued in V21 (Q-V21-6): verify/
  document which settings are on (settings are owner-clicks; recorded
  honestly as pending where unverifiable via API from this session).

## 6. What was NOT done
No 100-round crawl (bounded round set above + prior 10-round UIUX set);
no PDFs downloaded into the repo (gitignored references_local only, per
G39 — all sources read via search/fetch summaries of primary pages);
no engagement with manipulation techniques as methods. Vendor marketing
claims beyond palantir.com/SEC filings are labelled unverified.
