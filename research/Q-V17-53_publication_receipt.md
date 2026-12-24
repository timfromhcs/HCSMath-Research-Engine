# Q-V17-53 Publication Receipt — P24/P25 proof-paper drafts (2026-12-24)

**DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED**

This is a local draft bundle only. No external publishing, no prize submission,
no push/tag/release/deploy, no credentials, no edits to other repositories.
No commit was made in the source session worktree; all files below were untracked
new files there. Coordinator integration is tracked separately.

| Field | Value |
|---|---|
| Receipt ID | Q-V17-53 publication bundle |
| Date (UTC) | 2026-12-24 |
| Session | Q-V17-53 publication-bundle session (worktree `generate-proof-paper-drafts`) |
| Base commit | `82c048786a360610dfdf8d376a1f485e7661ae78` (commit date 2026-12-24T14:13:02+01:00) |
| Generator | `scripts/generate_proof_paper.py` v4.0.0 (hardened per `research/Q-V17-53_generator_receipt.md`) |
| Attribution | TimFromHCS / HCSMath Research Engine |
| License | MIT (per repo LICENSE, final 2026-12-15) |

## Coordinator regeneration addendum (2026-12-24)

The coordinator fixed generator defects found during bundle review:
namespace-qualified `#print axioms` identifiers, Git-normalized HEAD
comparison (avoiding false CRLF/LF mismatches), and LaTeX text-mode command
formatting (so shell `&&`, `$HOME`, and `2>&1` are not corrupted). The WSL
availability timeout was also increased to 30 seconds. Both papers were
regenerated with the fixed generator: `kernel_check: passed`,
`axiom_audit: clean`, and `file_head_status.matches_head: true`. An initial
P24 regeneration attempt timed out while WSL was cold; after WSL responded,
both final kernel and axiom checks passed. The historical v4.0.0 manifest was
regenerated at `2026-12-24T13:35:27.173271Z`; all 6 hashes verified at that
time (superseded by the v4.1.1 regeneration below). `source_baseline`
replaces the ambiguous `git_commit` field and documents the generation commit
as a historical reference. Earlier sections describing the generator bug and
`axiom_audit: unknown` are historical and superseded by this addendum.

## Coordinator disposition addendum (2026-12-24, F1/F3/F4/F6/F7)

Human disposition selected: receipt-only F1 baseline note, generator +
regeneration for F3/F6/F7, README + general-manifest correction for F4, and
proposed stable IDs `HCSMATH-2026-0013` (P24) / `HCSMATH-2026-0014` (P25).
`PUBLICATION_INDEX.md` rows remain pending final human confirmation; the IDs
are marked `proposed` in the regenerated drafts.

- Generator v4.1.1 commit: `a6406a3e2bdce204a76c51cf7f11a0e8a5d22c39`.
  Exact-SHA CI `51685290297`, Packaging `51685290216`, and Auto Release
  `51685807379` succeeded; Auto Release publish jobs were skipped.
- P24/P25 were regenerated from clean worktrees at that commit with WSL
  kernel builds and axiom checks passing. Both JSONs record `git_commit =
  a6406a3…`, `worktree_status.dirty: false`,
  `file_head_status.matches_head: true`, `kernel_check: passed`,
  `axiom_audit: clean`, and `verification_status: formally_verified` for the
  exact finite propositions only.
- `source_baseline = 82c0487…` remains the historical original baseline. The
  bundle manifest adds `generation_commit = a6406a3…` and explains that the
  integration commit is the following commit containing the regenerated
  artifacts. This resolves F1 without rewriting historical metadata.
- Independent review findings were addressed in v4.1.1: forbidden axioms map
  to `claimed / unverified`, the "verified clean checkout" overclaim was
  removed, and axiom-check failure is distinguished from `NOT PERFORMED`.
  Current bundle manifest `generated_utc` is `2026-12-24T23:25:49Z`; all 6
  hashes verify.
- F4: `publication/README.md` now documents the actual `files`-map schema and
  raw-byte/CRLF sensitivity. `publication/manifest.json` was regenerated with
  `scripts/manifest.py` over the same 31 dependency paths (POSIX paths,
  raw-byte hashes, new `generated_utc`).
- Full local suite after the generator and manifest tests: **750 passed,
  4 skipped, 207 subtests passed** (754 test methods). `self_audit` reports
  zero failures/warnings with 523 declarations and 754 test methods.

## 1. Created files (all new, none existing files modified)

- `publication/papers/GoldbachExtended1400.tex` (P24 paper draft)
- `publication/papers/GoldbachExtended1400.json` (P24 metadata)
- `publication/papers/GoldbachExtended1500.tex` (P25 paper draft)
- `publication/papers/GoldbachExtended1500.json` (P25 metadata)
- `publication/manifest-q-v17-53-p24-p25.json` (SHA-256 manifest of the bundle)
- `research/Q-V17-53_publication_receipt.md` (this file)

`git status --porcelain` before this receipt showed exactly the 5 paper/manifest
files as untracked (`??`), no modified tracked files.

## 2. Source files and finite-scope honesty

- P24 source: `lean/HCSMath/GoldbachExtended1400.lean` — finite Goldbach check for
  even numbers 1302..1400, explicit decomposition 1400 = 19 + 1381, exhaustive
  twin-prime-start check over 1300..1400 (exactly (1301,1303) and (1319,1321)).
- P25 source: `lean/HCSMath/GoldbachExtended1500.lean` — finite Goldbach check for
  even numbers 1402..1500, explicit decomposition 1500 = 7 + 1493, exhaustive
  twin-prime-start check over 1400..1500.
- **The full Goldbach conjecture and the twin prime conjecture remain OPEN.**
  These papers cover only the exact finite propositions stated in the two source
  files. No novelty is claimed. Original source of the problem: Christian
  Goldbach, letter to Euler, 1742 (as recorded in the source file headers).
- Token scan (target files only, by the generator): CLEAN — no `sorry`/`admit`
  in either file. This is scoped to the two target files, not the whole project.

## 3. Kernel evidence (WSL Ubuntu, Lean 4.36.0, explicit clean path)

WSL distribution: `Ubuntu`. Lean: `Lean (version 4.36.0, x86_64-unknown-linux-gnu,
commit 611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9, Release)`. Lake 5.0.0-src+611c117.

Explicit clean WSL lean path used: `/home/tim/p25-goldbach-1500/lean`
(NOT `/home/tim/hcsmath-current`, NOT `E:/HCSMATHNEW/hcsmath-spike437`).
Mathlib packages are present as prebuilt oleans in `.lake/packages`; Mathlib was
NOT rebuilt from source.

Pre-checks performed before generation (all hash-verified, Windows worktree @
82c0487 vs WSL checkout):

- `lean-toolchain` in WSL: `leanprover/lean4:v4.36.0` (pinned 4.36.0 — match).
- `lakefile.toml`, `lake-manifest.json`, `lean-toolchain`, `HCSMath.lean`:
  SHA-256 identical on both sides.
- All 16 files in the Goldbach import closure (Wave14 → GoldbachFinite →
  GoldbachExtended → GoldbachExtended300…1500) are SHA-256 identical on both
  sides, including both target files:
  - `GoldbachExtended1400.lean` = `51328cb6e96f66b352a81f2f575037432bdad569b43c6abcba85d12f789cf9df`
  - `GoldbachExtended1500.lean` = `c04813d433a2575dc8a4cac41bf49e8668ef4af193d9eba75edf8c1b85ded316`
- Disclosure: 5 files OUTSIDE the Goldbach import closure differ between the
  Windows worktree and this WSL checkout: `Erdos406B.lean` … `Erdos406F.lean`
  (the WSL copies match the pre-82c0487 state, cf. the hashes in
  `publication/dry-run-q-v17-55/manifest.json`). They are not imported by either
  target file or by the Goldbach chain, so they do not affect these kernel
  checks. The WSL checkout is therefore NOT a bit-exact export of 82c0487; the
  Goldbach closure and all project config files are.

Generator runs (both completed, exit 0):

```
MSYS2_ARG_CONV_EXCL='*' python scripts/generate_proof_paper.py \
    lean/HCSMath/GoldbachExtended1400.lean --wsl-lean-path /home/tim/p25-goldbach-1500/lean
MSYS2_ARG_CONV_EXCL='*' python scripts/generate_proof_paper.py \
    lean/HCSMath/GoldbachExtended1500.lean --wsl-lean-path /home/tim/p25-goldbach-1500/lean
```

(`MSYS2_ARG_CONV_EXCL='*'` was required because the `python` shim on this Git
Bash install is a bash script; without it MSYS2 rewrote the `/home/...` argument
to `C:/Program Files/Git/home/...` and the WSL file-hash check could not run.)

Generator results per paper (recorded in each `.json`):

- `kernel_check`: **passed** — "Build successful (WSL Ubuntu, verified clean
  checkout)"; `kernel_evidence`: `file_match: true` (Windows SHA-256 == WSL
  SHA-256), `toolchain_version: "4.36.0"`, `toolchain_pinned: true`.
- Independent confirmation, same checkout, after generation:
  `lake build HCSMath.GoldbachExtended1400` → "Build completed successfully",
  RC=0; `lake build HCSMath.GoldbachExtended1500` → RC=0.
- `git_commit` recorded in both JSONs: `82c048786a360610dfdf8d376a1f485e7661ae78`;
  `generated_date`: 2026-12-24 (git commit date, deterministic — no current-date
  fallback).
- After the coordinator's Git-normalized HEAD fix, both regenerated JSONs record
  `file_head_status.matches_head: true`. The raw SHA-256 values remain
  working-tree/CRLF-sensitive; the manifest discloses that sensitivity. The WSL
  checkout matches the Windows working tree byte-for-byte for the target files,
  which is what was kernel-checked.

## 4. Axiom evidence — generator bug found, independent check performed

**Historical pre-fix record (superseded):** the regenerated papers supersede
the `axiom_audit: "unknown"` values quoted below. Before the generator fix,
the generator's own per-theorem axiom check FAILED for both papers
(`axiom_audit: "unknown"` in the then-generated JSONs; the then-generated
`.tex` files stated "Axiom audit: NOT PERFORMED"). The fixed generator now
emits namespace-qualified identifiers, and the current JSONs record
`axiom_audit: "clean"` and the post-fix allowlist statement. Root cause
(reproduced with the generator's own
`check_axioms_wsl()`): the generator constructs the checked identifier as
module-qualified `<module>.<theorem>` (e.g.
`HCSMath.GoldbachExtended1400.goldbach_even_1302_to_1400`), but the theorems are
declared in `namespace HCSMath`, so the constant is
`HCSMath.goldbach_even_1302_to_1400`. WSL output:

```
error(lean.unknownIdentifier): Unknown constant `HCSMath.GoldbachExtended1400.goldbach_even_1302_to_1400`
```

**No script was edited** (per task constraints). Instead, the axiom checks were
performed independently in the same clean WSL checkout with the correct
namespace-qualified identifiers:

```
cd /home/tim/p25-goldbach-1500/lean
# check file imports HCSMath.GoldbachExtended1500 and runs:
#print axioms HCSMath.goldbach_even_1302_to_1400
#print axioms HCSMath.goldbach_1400_explicit
#print axioms HCSMath.twin_primes_1300_to_1400
#print axioms HCSMath.goldbach_even_1402_to_1500
#print axioms HCSMath.goldbach_1500_explicit
#print axioms HCSMath.twin_primes_1400_to_1500
lake env lean <checkfile>   # RC=0
```

Result (all six):

```
'HCSMath.goldbach_even_1302_to_1400' does not depend on any axioms
'HCSMath.goldbach_1400_explicit' does not depend on any axioms
'HCSMath.twin_primes_1300_to_1400' does not depend on any axioms
'HCSMath.goldbach_even_1402_to_1500' does not depend on any axioms
'HCSMath.goldbach_1500_explicit' does not depend on any axioms
'HCSMath.twin_primes_1400_to_1500' does not depend on any axioms
```

i.e. **zero axioms** for all six theorems (no `sorryAx`, no `propext`,
no `Classical.choice`, no `Quot.sound`). This is consistent with the independent
Q-V17-53 formalization audit (`research/Q-V17-53_formalization_audit.md` §2.6,
same zero-axiom result at base commit 96b2048). The temp check file was removed
after the run; no `Check_*.lean` leftovers exist in the WSL checkout.

**Historical finding (now fixed):** in the pre-fix
`scripts/generate_proof_paper.py` `check_axioms_wsl()`, the `#print axioms`
identifier was module-qualified (`HCSMath.GoldbachExtended1400.<theorem>`),
not namespace-qualified (`HCSMath.<theorem>`). That made generated papers
report `axiom_audit: "unknown"` for files in `namespace HCSMath`; the
coordinator fix is described in the addendum above.

## 5. Manifest and verification

Manifest: `publication/manifest-q-v17-53-p24-p25.json` (SHA-256, raw-byte,
CRLF-sensitive). It hashes the 4 paper files and the 2 source `.lean` files. It
does not hash itself (self-reference impossible) and does not include this
receipt.

Verification command (run from the repository root) and result:

```
# extract "hash  path" lines from the manifest into a check file (LF endings),
# then:
sha256sum -c qv1753_manifest_check.txt
```

Result — all 6 entries OK:

```
publication/papers/GoldbachExtended1400.tex: OK
publication/papers/GoldbachExtended1400.json: OK
publication/papers/GoldbachExtended1500.tex: OK
publication/papers/GoldbachExtended1500.json: OK
lean/HCSMath/GoldbachExtended1400.lean: OK
lean/HCSMath/GoldbachExtended1500.lean: OK
```

## 6. Status labels

- The enclosing manifest, this receipt, and the regenerated standalone `.tex`/`.json` paper files are marked **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**. Stable IDs `HCSMATH-2026-0013` and `HCSMATH-2026-0014` are **proposed**; `PUBLICATION_INDEX.md` rows remain pending final human confirmation.
- Kernel-checked status applies ONLY to the exact finite propositions in the two
  named source files, as accepted by the Lean 4.36.0 kernel in the hash-verified
  WSL checkout described above. It is NOT whole-project verification and NOT a
  claim about the full Goldbach or twin prime conjectures (both OPEN).
- The regenerated papers' metadata records `axiom_audit: "clean"` after the
  namespace-qualified fix; the earlier `unknown` values and independent
  zero-axiom evidence are retained as historical evidence in §4.

## 7. Remaining blockers / required human actions

1. **PGP signature**: this receipt and the Q-V17-53 audit report are unsigned;
   the signed-audit acceptance criterion (PLAN V17 Q-V17-53) remains **pending**.
   Requires the human key holder.
2. **Human review** of the four paper drafts (LaTeX renders, statement fidelity
   against the source files) before any use.
3. **Generator fix**: completed in the coordinator integration. The regenerated
   papers record `axiom_audit: clean`; future generations use namespace-qualified
   identifiers and Git-normalized HEAD comparisons.
4. **Source-session scope:** no commit/push was made in the original paper
   generation session. Later coordinator integration and regeneration commits
   are tracked separately. Any tag, release, or external publication requires
   the separate gates and authorizations in AGENTS.md rule 4.
5. **Stable-ID confirmation:** `HCSMATH-2026-0013` and `HCSMATH-2026-0014`
   remain proposed; final confirmation and `PUBLICATION_INDEX.md` rows are
   pending human action.
