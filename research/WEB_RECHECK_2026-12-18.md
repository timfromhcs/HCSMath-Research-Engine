# Web / prize / literature re-check — 2026-12-18 (UTC)

Method: direct HTTP GET of the primary page (no search-engine summaries) unless
marked "secondary". Every row records what was actually served on 2026-12-18.
Nothing here upgrades a status; machine-checked ≠ refereed ≠ prize-eligible.

- **Reviewed 2027-01-02 (freshness gate G22):** live re-fetch of the
  primary pages below confirms the 2026-12-18 facts are unchanged, with
  one addition: CMI published a further update on 2026-12-23
  (`https://www.claymath.org/news/millennium-prize-problems-update-2/`)
  calling the 2026-12-19 Birch–Swinnerton-Dyer release “an event of
  comparable importance” to the Riemann announcement, while stressing
  the “arduous” path to rigorous human understanding and that the prize
  rules’ principles “remain valid” — **no award, no acceptance** (label:
  `open/claimed-unverified`). The Erdős prize index still serves the
  identical totals (US$ 59,733; 1,107 at $0) and Erdős #153 remains
  partial/open (asymptotically-maximum case only; the general case is
  open). All other rows stand as recorded on 2026-12-18; per-row
  openness remains as labelled there (`unverified` where noted).

## 1. Prize landscape

| Item | What the primary source says (2026-12-18) | Consequence for HCSMath |
|---|---|---|
| **Clay — Millennium Prize update, dated 2026-12-04** (`https://www.claymath.org/news/millennium-prize-problems-update/`, HTTP 200, fetched 2026-12-18) | Calls Levent Alpöge's 2026-11-20 announcement of a **formally verified Riemann Hypothesis proof** "a moment of enormous historic significance"; states the journey to "the required state of rigorous human understanding will undoubtedly be arduous", CMI "will monitor it closely"; repeats that the 2000 rules were written when formal verification was far less developed but "the principles … remain valid" (refereed publication, waiting period, community acceptance). On Navier–Stokes it refers to its 2026-09-10 statement recognising the excitement around claims that NS "has been settled". **No award, no acceptance, no new deadline.** | RH/NS stay `claimed / unverified` for our purposes. The B-series formalization workstream (statement fidelity for RH-adjacent lemmas) becomes more valuable, but no prize claim is made. |
| **Erdős Problems — prize index** (`https://erdosproblems.com/prizes`, HTTP 200, fetched 2026-12-18) | Totals served: **US$ 59,733** total; 2 problems at $10,000, 1 at $5,000, 10 at $1,000, 32 at $500, 20 at $250, 31 at $100, 2 at $78, 4 at $50, 2 at $44, 5 at $25, 1 at $24, 4 at $10, **1,107 at $0**. | Sharpens `PRIZE_TRACKER.md`: only 113 of 1,220 listed problems carry money; the formalization track (this repo's actual niche) is almost entirely the $0 tier. No change to eligibility rules. |
| **Erdős #406** (`https://erdosproblems.com/406`, HTTP 200, fetched 2026-12-18) | Statement: finitely many powers of 2 with only digits 0/1 in base 3. Known: 1, 4, 256. Saye verified all ternary digits appear for 16 ≤ n ≤ 5.9·10^21. Narkiewicz bound N(x) ≤ 1.62·x^{log_3 2}. **Proof claims (0)**; page last edited **13 April 2026**; "Formalised statement? Yes"; comments 5 (one contributor: "Looks tractable"). | Our `erdos406_le_*` finite classifications remain sub-lemmas; the conjecture is open; our scope record (G14) stays correct. |
| **Erdős #137** (`https://erdosproblems.com/137`, HTTP 200, fetched 2026-12-18) | Last edited **15 Dec 2026**; **proof claims 0**; formalised Yes. | `erdos137_k47_le_180` is a finite sub-lemma (k=47 since 2026-12-18); the conjecture stays open. |
| **Erdős #373** (`https://erdosproblems.com/373`, HTTP 200, fetched 2026-12-18) | Last edited **15 Dec 2026**; **proof claims 0**; formalised Yes. | unchanged |
| **Erdős #1004** (`https://erdosproblems.com/1004`, HTTP 200, fetched 2026-12-18) | Last edited **12 April 2026**; **proof claims 0**; formalised Yes. | unchanged |
| **Erdős #595** (`https://erdosproblems.com/595`, HTTP 200, fetched 2026-12-18) | Last edited **15 Dec 2026**; **proof claims 0**. | new candidate for the Tier-1 queue (structural, graph/set theory) |
| **Erdős #367** (`https://erdosproblems.com/367`, HTTP 200, fetched 2026-12-18) | Last edited **15 Dec 2026**; **proof claims 0**; "powerful" numbers, upper/lower bounds for r ≥ 3 requested. | strong candidate for a *bounded, honestly-scoped* lemma (bounds are the stated open sub-question) |
| **Erdős #1196** (`https://erdosproblems.com/1196`, HTTP 200, fetched 2026-12-18) | Last edited **12 May 2026**; **proof claims 0**; Lichtman [Li23] proved the conjectured bound with e^γ replacing e^{γ}·something (page text). A 2024 amateur AI-assisted claim exists (**secondary sources only, unverified**). | Do **not** target: literature state is delicate and secondary claims exist. Record as a trap. |
| **Beal / FLT verification page** (`https://math.mit.edu/~drew/beal/`, HTTP 200, fetched 2026-12-18) | Served title "Beal's conjecture and Fermat's Last Theorem: verification status"; content matches the previously recorded 2026-12-15 state (925 modules / 176,218 lines, Lean 4.34.1, Mathlib d13f23b7; all checks pass; statements checked are the challenge files; human review is a separate question). | Still no AMS award, no referee verdict. `claimed / unverified`. |

**New prize-problem candidates surfaced by the 2026-12-18 scan** (all
`claimed / unverified`, secondary reporting only, listed so they are *tracked,
not targeted*):

1. **Hodge Conjecture** — secondary reports of an OpenAI claim were circulating
   on 2026-12-18 (aggregator/rumour tier; **no primary URL recorded** — the
   aggregator page was not archived, so this row carries no citable link).
   No CMI statement, no verification page. Status: `unverified rumour`. Do not
   cite, do not formalize from it.
2. **Erdős unit-distance conjecture** — secondary reports of an AI-produced
   disproof (2026; **no primary URL recorded** in this scan). The erdosproblems
   entries we fetched show no proof claims;
   treat as `claimed / unverified` until the relevant problem page changes.
3. **Erdős problem solved by a startup (2026)** — secondary reporting
   ("open for 30 years", no date in the source; no primary URL recorded; no
   problem number identified). `unverified` (as of 2026-12-18).

## 2. Toolchain / ecosystem

| Item | Source (fetched 2026-12-18) | Fact |
|---|---|---|
| Lean releases | `https://release.lean-lang.org/` HTTP 200 | **v4.37.1** created **2026-12-17T11:26:56Z**; **v4.37.0** created 2026-12-14T17:50:07Z; platform assets for darwin/linux/windows (x86_64 + aarch64). |
| Repo pin | `lean/lean-toolchain`, `lean/lakefile.toml` | stays `leanprover/lean4:v4.36.0` + Mathlib `v4.36.0` (`fc4f59e…`). A toolchain bump is a separate, validated slice (G17: rebuild, cache, axiom sweep, leanchecker, CI timing) — not a drive-by change. |
| Local AI on this APU | `https://www.k8s.it/posts/running-a-local-llm-on-amd-radeon-780m-gfx1103-rocm-and-the-gpu-that-wasnt-supposed-to-work/` (updated 2026-06-07), `https://github.com/ggml-org/llama.cpp/discussions/32165` (2026-11-12), `https://rocm.docs.amd.com/projects/radeon-ryzen/en/latest/` | `gfx1103` works via Vulkan (RADV) and via ROCm with `HSA_OVERRIDE_GFX_VERSION`; decode is bound by LPDDR5 bandwidth; Ryzen APUs are not a listed Windows ROCm target. See `research/HARDWARE_PROFILE_2026-12-18.md`. |

## 3. What changed versus the 2026-12-16/17 records

- New: Erdős prize-index totals ($59,733 / 1,107 at $0) — first time this is
  recorded as a concrete number rather than "many small prizes".
- New: Lean v4.37.0/v4.37.1 exist (previously only "v4.37.1 exists").
- New: #595/#367/#1196 page states + proof-claim counts (0/0/0, edits dated).
- Unchanged (as of 2026-12-18): Clay has not accepted anything; no sponsor has
  paid anything; every 2026 AI claim remains `claimed / unverified`.
- Removed/avoided: no secondary-source claim was promoted into a status row.

## 4. Open questions generated by this re-check

| ID | Question | Why it matters | Owner | As of |
|---|---|---|---|---|
| OQ-W1 | Does the CMI update imply a changed evaluation path for formally verified proofs (e.g. formal artifacts as "publication")? | Affects whether a future `prize_eligible` path exists at all | human | 2026-12-18 |
| OQ-W2 | Is the MIT/Sutherland Beal page still being updated after 2026-12-15? | Determines whether our Beal scope notes need refreshing | Lead (weekly re-check) | 2026-12-18 |
| OQ-W3 | Which Erdős $0-tier problems are both (a) formalised on the site and (b) bounded enough for a kernel-checked sub-lemma? | Directly feeds the Tier-1 sprint queue | Lead + SHWTY | 2026-12-18 |
| OQ-W4 | Does Lean 4.37.x reduce `Erdos406`-class elaboration time/memory enough to justify a bump? | CI capacity (G20) and the 133 KB module | Lead (spike, time-boxed) | 2026-12-18 |
