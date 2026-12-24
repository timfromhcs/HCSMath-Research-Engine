# Q-V17-55 Receipt — dry-run submission package for finite Erdős #406 artifacts (2026-12-24)

> **DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED.** Local dry-run only: no
> prize submission, no external publishing, no push/tag/release/deploy, no
> credentials, no edits to other repositories. No commit was made in the source
> session worktree; coordinator integration is tracked separately.

## Independent pre-review and coordinator disposition (2026-12-24)

- Independent read-only child `qv17-55-prereview` returned **PASS with three
  minor findings**: six cited dependency files were absent from the manifest,
  the stable-ID rule cited `publication/README.md` instead of
  `publication/TEMPLATE.md`, and the compact dry-run manifest schema was not
  explicitly distinguished from the `publication/README.md` integration schema.
- Coordinator disposition: added `publication/TEMPLATE.md`,
  `publication/README.md`, `AGENTS.md`, `PRIZE_TRACKER.md`,
  `lean/lakefile.toml`, and `scripts/manifest.py` to the manifest; corrected the
  ID-rule citation; documented the compact `files`-map schema in the packet
  README and manifest note. No mathematical statement, proof, license, source
  claim, or human-review status was changed.
- Regenerated `manifest.json` from actual `sha256sum` output at
  `2026-12-24T17:14:03.474Z`: **25 entries**. Independent Python `hashlib`
  verification of every entry and the three-file packet set: **PASS**. The
  earlier 19-file results below are historical revision evidence, not the
  current inventory.
- The packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**.
  Human accept/reject is still pending; this disposition is not a submission or
  an external publication.

## Coordinator integration note (2026-12-24)

After integration into the main checkout, line-ending differences were
normalized without changing mathematical content. The manifest was regenerated
with `sha256sum` at `2026-12-24T13:12:08.944975Z` and independently verified
with Python `hashlib`: **19/19 hashes identical, no missing or extra packet
files**. The source-session verification above remains valid for its worktree.

## Q-V17-58 audit disposition (2026-12-24)

The independent audit found stale commit metadata, undisclosed CRLF sensitivity,
a dangling fidelity reference, and a cosmetic timestamp mismatch. The manifest
now uses `source_baseline` and `audit_base` as historical references rather than
`git_commit`, and explicitly documents raw-byte/CRLF sensitivity. The trace now
cites `research/P03_erdos406_record.md`, whose current-scope note records the
subsequent n≤1200 extension. The manifest was regenerated again at the timestamp
above after these documentation corrections; all 19 hashes verify.

## Summary

Q-V17-55 built a clean-worktree dry-run packaging packet for the existing
finite Erdős #406 artifacts at commit
`dc5a77338cc74747e1d36de04e5a6aece5d52442` (branch
`vibe/erdos-406-dry-run-package`). The packet selects only artifacts whose
exact scope and kernel evidence can be stated honestly, includes a SHA-256
manifest, and carries a legal/attribution checklist. It is marked
**DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED** everywhere. No prize
eligibility, approval, citation, or submission status was invented.
**Q-V17-55 is left `pending` human review — not claimed complete.**

## Revision 2 (2026-12-24) — coordinator review correction

Coordinator review found a blocking evidence error in Revision 1: the
packet cited CI runs 50367811038/50385845990 as kernel evidence for
`erdos406_le_1200`, but both runs are from 2026-12-18 on SHAs
`65a6b8d…`/`8648324…` and predate `Erdos406G` (P06, 2026-12-23). Corrected
as follows (all verified this session):

**CI evidence (verified via `gh run view`, 2026-12-24 UTC):**

```
$ gh run view 51582591246 --json databaseId,headSha,status,conclusion,workflowName,displayTitle
{"conclusion":"success","databaseId":51582591246,
 "displayTitle":"Q-V17-54: re-check Erdős #406 prize trace against primary sources",
 "headSha":"dc5a77338cc74747e1d36de04e5a6aece5d52442","status":"completed","workflowName":"CI"}
$ gh run view 51582591246 --json jobs --jq '.jobs[] | {name, conclusion}'
{"conclusion":"success","name":"Lean core (no Mathlib, fast gate)"}
{"conclusion":"success","name":"Lean build (pinned toolchain + Mathlib)"}
{"conclusion":"success","name":"WCAG 2.2 AA audit (Playwright + axe-core, Q-V17-27 / OQ-10)"}
{"conclusion":"success","name":"Python tests (Python 3.14)"}
{"conclusion":"success","name":"Python tests (Python 3.12)"}
{"conclusion":"success","name":"sorry/admit audit"}
{"conclusion":"success","name":"Python tests (Windows, default encoding)"}
{"conclusion":"success","name":"Lint (ruff, curated rules)"}
$ gh run view 50367811038 --json headSha,createdAt,conclusion
{"conclusion":"success","createdAt":"2026-12-18T19:07:09Z","headSha":"65a6b8d0600eeb6719da5c0ebb7143b58c1bfa18"}
$ gh run view 50385845990 --json headSha,createdAt,conclusion
{"conclusion":"success","createdAt":"2026-12-18T20:51:20Z","headSha":"864832432e48b147a543598d05054b49004b62a1"}
```

→ Current exact-SHA CI run **51582591246** on `dc5a77338cc74747e1d36de04e5a6aece5d52442`
is the kernel evidence (pinned Lean build + axiom sweep + sorry/admit audit
all success). The 2026-12-18 runs are retained only as historical and are
explicitly **not** evidence for the n ≤ 1200 proposition.

**Exact changes made in this revision:**

1. `research/prize_trace/erdos-406.md` — "What we have" row now reads
   finite classification through n ≤ 1200 in seven modules
   `Erdos406`…`Erdos406G` plus general conditions in `Erdos406General`;
   "Kernel evidence" row now cites CI 51582591246 on `dc5a773` (older runs
   marked historical only, not evidence for 1200); decision-log row added
   recording the correction.
2. `lean/HCSMath/Erdos406.lean` — header comment only: remaining finite
   checks now said to live in `Erdos406B..G` (seven-module split, G added
   2026-12-23 → n ≤ 1200). No theorem statement or proof changed
   (verified via `git diff`: change is inside the `/- … -/` header block).
3. `lean/HCSMath/Erdos406General.lean` — comment-only: module doc now says
   "complementing the finite classification through `n ≤ 1200` in
   `HCSMath.Erdos406`–`Erdos406G`"; `cleanPow2_mod6` doc comment now says
   "up to `1200` … exceed `1200`". No theorem statement or proof changed
   (verified via `git diff`: changes inside `/-! … -/` and `/-- … -/`
   doc comments only).
4. `publication/dry-run-q-v17-55/README.md` and
   `publication/dry-run-q-v17-55/draft-erdos-406-artifact.md` — kernel
   evidence fields now cite CI run 51582591246 on `dc5a773` (gh-verified);
   both keep the explicit statement that this packaging session did **not**
   re-run the Lean kernel, and now also note that the Lean header fixes
   are comment-only edits made after that CI run.
5. `publication/dry-run-q-v17-55/manifest.json` — originally regenerated in the
   source session at `2026-12-24T12:24:24Z`; the coordinator integration and
   Q-V17-58 disposition regenerations are recorded in the notes above so every
   changed source/packet file hash is current; 19 files, same list as Revision 1.
6. `research/Q-V17-55_receipt.md` — this file (updated).

`publication/dry-run-q-v17-55/legal-attribution-checklist.md` needed no
change (it contains no CI run references).

**Honesty caveat introduced by the comment-only Lean edits:** the working
tree now differs from commit `dc5a773` by comment-only changes in
`Erdos406.lean` and `Erdos406General.lean` (uncommitted). CI run
51582591246 ran on the exact commit `dc5a773`; the comment edits do not
alter any proposition, definition, or proof, but the kernel evidence
strictly pertains to commit `dc5a773`, not to the edited working tree.
The Lean kernel was **not** re-run in this packaging session.

## Packet contents (all new files)

- `publication/dry-run-q-v17-55/README.md` — packet overview, DRAFT banner,
  honest scope statement
- `publication/dry-run-q-v17-55/draft-erdos-406-artifact.md` — draft
  publication artifact (per `publication/TEMPLATE.md` fields), marked
  DRAFT / NOT SUBMITTED; Stable ID left `unassigned` (to be assigned by a
  human at integration time)
- `publication/dry-run-q-v17-55/legal-attribution-checklist.md` — license
  (MIT, © 2026 HCSMEDIA / TimFromHCS), authors (per `CITATION.cff`),
  source venue/year/link (erdosproblems.com #406, checked 2026-12-16/18/24;
  original sources Er79/ErGr80, Narkiewicz/Saye as cited by the problem
  page), formalization-not-new-result wording, full conjecture OPEN,
  no-bounty prize status (`ineligible`), human-review record table (pending)
- `publication/dry-run-q-v17-55/manifest.json` — SHA-256 manifest, 19 files
  (3 packet files + 16 repository dependency/artifact files), originally generated
  2026-12-24T12:24:24Z and regenerated by the coordinator as noted above;
  `manifest.json` itself is not hashed
  (self-reference impossible); this receipt is outside the packet and not
  listed in the manifest
- `research/Q-V17-55_receipt.md` — this file

## Artifact scope selected (honest)

- **Included:** finite classification of powers of two without ternary
  digit 2 for all `n ≤ 1200` — top theorem `erdos406_le_1200`
  (`∀ n, n ≤ 1200 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8)`)
  across seven Mathlib-free modules `lean/HCSMath/Erdos406.lean` +
  `Erdos406B`–`Erdos406G.lean`; plus general (all-`n`) necessary conditions
  in `lean/HCSMath/Erdos406General.lean` (11 theorems).
- **Not claimed:** proof of the full conjecture (`Erdos406Statement`
  stated, not proved); no infinite statement; no novelty; no prize
  eligibility (label `ineligible` per `research/prize_trace/erdos-406.md` —
  no bounty on #406, primary evidence `data/problems.yaml` `prize: "no"`,
  checked 2026-12-24).
- **Kernel evidence:** current exact-SHA CI run 51582591246 on `dc5a773`
  (gh-verified, see above) plus `VERIFIED_RESULTS.md` P06 (2026-12-23,
  Lean 4.36.0, axioms `[propext, Quot.sound]`, no `sorryAx`, no
  `native_decide`). **The Lean kernel was not re-run in this slice.**

## Fresh static checks run in this session (2026-12-24, UTC, re-run after revision)

```
$ grep -rn "sorry\|admit" lean/HCSMath/Erdos406*.lean | grep -v "sorryAx"
(no matches; exit 1)
$ grep -c "native_decide" lean/HCSMath/Erdos406*.lean
lean/HCSMath/Erdos406.lean:0 … Erdos406General.lean:0   (0 in all 8 files)
$ cd lean && lean --version
Lean (version 4.36.0, x86_64-w64-windows-gnu, commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)
$ grep -h "^import" lean/HCSMath/Erdos406*.lean | sort -u
import HCSMath.Erdos406 / B / C / D / E / F     (no Mathlib imports — modules are Mathlib-free)
```

## Manifest generation and independent verification (exact commands/results, Revision 2)

File list (19 files, repo-relative): the 3 packet files; `lean/HCSMath/Erdos406.lean`,
`Erdos406B`–`Erdos406G.lean`, `Erdos406General.lean`; `lean/lean-toolchain`;
`research/prize_trace/erdos-406.md`; `research/P03_erdos406_record.md`;
`research/ERDOS406_MEMORY_2026-12-18.md`; `research/Q-V17-54_receipt.md`;
`VERIFIED_RESULTS.md`; `LICENSE`; `CITATION.cff`.

**Generation (tool A: sha256sum):**

```
$ sha256sum <19 files> | python -c "<assemble JSON>"
files hashed: 19
generated_utc: 2026-12-24T12:24:24Z  # original session output; current timestamp is in the coordinator notes above
→ publication/dry-run-q-v17-55/manifest.json
```

**Independent verification (tool B: scripts/manifest.py, hashlib-based):**

```
$ python scripts/manifest.py <19 files> | python -c "<compare maps, paths normalized \ → />"
independent: 19 | recorded: 19
hash mismatches: NONE
extra: NONE | missing: NONE
VERIFICATION: PASS - all 19 SHA-256 hashes identical across sha256sum and
              scripts/manifest.py (hashlib), paths normalized
```

(Revision 1 had the same PASS result at 2026-12-24T12:21:43Z; the first
comparison attempt in both revisions reported mismatches solely because
`scripts/manifest.py` on Windows stringifies paths with backslashes while
`sha256sum` uses forward slashes — normalized before comparing; the hashes
themselves matched throughout.)

## Changed files (Revision 2, relative to commit dc5a773)

Modified existing files (coordinator-authorized):

- `research/prize_trace/erdos-406.md`
- `lean/HCSMath/Erdos406.lean` (comment-only)
- `lean/HCSMath/Erdos406General.lean` (comment-only)

New files only:

- `publication/dry-run-q-v17-55/README.md`
- `publication/dry-run-q-v17-55/draft-erdos-406-artifact.md`
- `publication/dry-run-q-v17-55/legal-attribution-checklist.md`
- `publication/dry-run-q-v17-55/manifest.json`
- `research/Q-V17-55_receipt.md`

No other existing files, scripts, tests, Lean, src, web, generated files,
tracker, or other repositories were touched. No commit, no push, no tag,
no release, no external publishing, no prize submission.

## Remaining human decision

**PENDING — Q-V17-55 is not complete.** A human must review the packet
(`publication/dry-run-q-v17-55/`) and the checklist, and decide: accept
the packet as a dry-run record, request changes, or reject. Any external
use (submission, publishing) additionally requires explicit human approval
per AGENTS.md rule 4 and is **not** authorized by this slice. No prize
submission is planned: #406 carries no bounty (label `ineligible`) and the
artifacts are finite sub-lemmas, not a solution of the open conjecture.
