# Legal / attribution checklist — DRAFT dry-run packet (Erdős #406, Q-V17-55)

> **DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED**
>
> Checklist for human review of the dry-run packet in this directory. Every
> item below must be confirmed (or corrected) by a human before any external
> use. Nothing here has been submitted anywhere.

## 1. License

- [ ] **MIT License** — repo `LICENSE`: "MIT License, Copyright (c) 2026
  HCSMEDIA / TimFromHCS". All packet contents (draft artifact, checklist,
  manifest) and the referenced repository files are covered by the same
  MIT license. Confirm the copyright holder naming is current.
- [ ] No third-party or copied content is included in the packet; all
  referenced files are original repository files (hashes in
  `manifest.json`).

## 2. Authors / attribution

- [ ] **Authors:** `HCSMEDIA` and `TimFromHCS` per `CITATION.cff`
  (`title: "HCSMath Research Engine"`, authors HCSMEDIA, TimFromHCS,
  license MIT, repository <https://github.com/timfromhcs/HCSMath-Research-Engine>).
- [ ] Produced by the repository's multi-agent system under human
  direction (TimFromHCS); agent roles per `AGENTS.md` (Lead/Runner,
  Helper/SHWTY, auditor). No individual agent is named as an author;
  attribution is to the project per `CITATION.cff`.
- [ ] Suggested citation wording (per `CITATION.cff`): *HCSMath Research
  Engine*, HCSMEDIA / TimFromHCS, 2026, MIT License,
  <https://github.com/timfromhcs/HCSMath-Research-Engine>.

## 3. Source venue / year / link (the mathematical problem)

- [ ] **Problem:** Erdős Problem #406 — "Are there only finitely many
  powers of 2 whose base 3 representation contains only the digits 0 and
  1?"
- [ ] **Venue / link:** Erdos Problems project (erdosproblems.com,
  Thomas Bloom) — <https://erdosproblems.com/406>. Statement checked
  2026-12-16 (recorded in `lean/HCSMath/Erdos406.lean` header), re-checked
  2026-12-18 and 2026-12-24 (`research/prize_trace/erdos-406.md`).
- [ ] **Original sources:** the problem page's bibliography cites the
  original Erdős sources **Er79/ErGr80** and **Narkiewicz/Saye**
  (checked 2026-12-24). Any citation of the original problem should
  reference those entries as listed on the problem page; exact years/
  venues beyond that are **not** asserted by this packet.
- [ ] **Project data:** <https://github.com/teorth/erdosproblems>
  (`data/problems.yaml`), checked 2026-12-24.

## 4. Formalization ≠ new result (required wording)

- [ ] The packet must state, and does state (see
  `draft-erdos-406-artifact.md`), verbatim in substance:
  **"These artifacts are formalizations of finite sub-lemmas and general
  necessary conditions of a known open conjecture (Erdős #406). They are
  not new mathematical results; no novelty is claimed. The full conjecture
  remains OPEN."**
- [ ] No wording in the packet claims or implies a solution of #406, a
  proof of any infinite statement, or prize eligibility.

## 5. Open-conjecture status

- [ ] **Erdős #406 full conjecture: OPEN.** Finite classification is
  kernel-checked (per repo records) for `n ≤ 1200` only; exponents
  > 1200 are not classified; `Erdos406Statement` is stated, not proved.
- [ ] December 2026 third-party partial-result claims for #406 are
  **claimed / unverified** (recorded in `research/P03_erdos406_record.md`);
  they are not relied on and do not settle the conjecture.
- [ ] Other Erdős problems referenced in the repo (#137, #373, #1004)
  also remain OPEN per `PRIZE_TRACKER.md`; they are out of scope of this
  packet.

## 6. Prize status (no eligibility claimed)

- [ ] **No bounty on #406** — direct primary evidence: `data/problems.yaml`
  in `github.com/teorth/erdosproblems` lists `prize: "no"` for problem 406
  (checked 2026-12-24); no prize amount displayed on the problem page;
  prize index lists a USD 0 tier (`https://erdosproblems.com/prizes`,
  checked 2026-12-24). Repository eligibility label: `ineligible`
  (`research/prize_trace/erdos-406.md`).
- [ ] **No submission has been made** — not to erdosproblems.com, not to
  any sponsor, not to any venue. "Proof claims (0)" on the problem page as
  of 2026-12-24 refers to the site's community board, not to this repo.
- [ ] No prize eligibility, approval, deadline, or submission status is
  asserted by this packet; none was invented.

## 7. Process / authorization

- [ ] This packet is a **local dry run only**: no push, tag, release,
  deploy, external publishing (PyPI/Vercel/arXiv/Zenodo etc.), prize
  submission, credentials use, or edits to other repositories.
- [ ] Any external use requires **explicit human approval** per AGENTS.md
  rule 4; the standing release authorization in rule 4 does not cover
  prize submissions or external publishing.
- [ ] Human review of this packet: **PENDING** — Q-V17-55 is not claimed
  complete until a human accepts or rejects the packet.

## Review record (to be filled by the human reviewer)

| Reviewer | Date (UTC) | Decision (accept / reject / changes requested) | Notes |
|---|---|---|---|
| _pending_ | _pending_ | _pending_ | _pending_ |
