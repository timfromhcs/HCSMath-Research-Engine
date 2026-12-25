# Q-V17-53 Generator Receipt — Harden `scripts/generate_proof_paper.py` (2026-12-24)

## Summary

Final round of hardening `scripts/generate_proof_paper.py` (v4.0.0).
Addressed 2 additional coordinator blockers plus verification scope
honesty requirements. All changes confined to the 3 permitted files.

## Coordinator Blockers — Addressed

### Blocker 1: Default `--wsl-lean-path` points to dirty checkout

**Problem**: Default `/home/tim/hcsmath-current/lean` is a known-dirty
WSL checkout. Building there can verify different source than the
Windows file.

**Fix**:
- Removed the default entirely. `--wsl-lean-path` now has `default=None`
  and is REQUIRED for kernel verification.
- Added `FORBIDDEN_WSL_PATHS` set containing the known-dirty paths.
- Added `validate_wsl_lean_path()` which rejects forbidden paths.
- Added `verify_wsl_file_matches()` which computes SHA-256 of both
  Windows and WSL files and requires them to match.
- Added `get_wsl_lean_version()` which reads `lean-toolchain` from WSL,
  normalizes both `leanprover/lean4:v4.36.0` and bare `4.36.0`, and requires
  pinned version `4.36.0`.
- `check_kernel_wsl()` now refuses to claim verification unless ALL of:
  1. WSL Ubuntu is available
  2. WSL path is explicit and not known-dirty
  3. Target file SHA-256 matches between Windows and WSL
  4. Lean toolchain is pinned 4.36.0
- Never touches or overwrites `/home/tim/hcsmath-current`.

### Blocker 2: `check_axioms_wsl()` ignores write return code

**Problem**: Write subprocess return code was ignored; stale
`Check_*.lean` files could be run.

**Fix**:
- Uses `uuid.uuid4().hex[:12]` for unique temp filenames
- Checks `write_result.returncode != 0` and returns error on failure
- `_cleanup_wsl_file()` called on ALL exit paths (success, parse error,
  exception)
- Best-effort cleanup with `rm -f`

### Verification Scope Honesty

**Problem**: "without sorry or admit" could imply whole-project
verification from a single-file scan.

**Fix**:
- Token scan is explicitly LIMITED TO THE TARGET FILE ONLY
- LaTeX intro claims include "SCOPED TO THE SINGLE SOURCE FILE" in ALL
  branches
- Reproducibility section includes explicit scope limitation:
  "Verification is limited to the single target source file. This paper
  does NOT claim whole-project verification."
- Metadata includes `"verification_scope": "single_target_file_only"`
  and `"token_scan": {"scope": "target_file_only", ...}`

### Dirty-Worktree/File-Hash Status in Metadata

**Added**:
- `get_worktree_status()` — returns `{"dirty": bool, "detail": str}`
- `get_file_head_status()` — returns `{"matches_head": bool,
  "sha256": str, "detail": str}` using git blob hash comparison
- Both included in JSON metadata output

## Files Changed

| File | Status |
|---|---|
| `scripts/generate_proof_paper.py` | Modified (v4.0.0) |
| `tests/test_generate_proof_paper.py` | Modified (51 tests) |
| `research/Q-V17-53_generator_receipt.md` | Modified (this file) |

No other files touched. No commit, push, tag, release, or external
publication performed.

## Commands and Results

### Ruff

```
$ python -m ruff check scripts/generate_proof_paper.py tests/test_generate_proof_paper.py
All checks passed!
```

### Pytest

```
$ python -m pytest tests/test_generate_proof_paper.py -q
51 passed in 1.94s
```

### End-to-End Tests

**Without `--wsl-lean-path`** (correctly refuses kernel check):
```
$ python scripts/generate_proof_paper.py lean/HCSMath/Bernoulli.lean --no-kernel-check
  Kernel status: not_attempted
  Token scan (target file only): clean
  Verification scope: single target file only
```

**With forbidden path** (correctly rejects, using MSYS_NO_PATHCONV=1
to avoid Git Bash path conversion):
```
$ MSYS_NO_PATHCONV=1 python scripts/generate_proof_paper.py \
    lean/HCSMath/Bernoulli.lean \
    --wsl-lean-path /home/tim/hcsmath-current/lean
  not_attempted: WSL path '/home/tim/hcsmath-current/lean' is a
  known-dirty checkout. Provide an explicit, clean export path instead.
```

**Note**: Git Bash converts `/home/...` paths to Windows paths
(`C:/Program Files/Git/home/...`) before Python sees them. Use
`MSYS_NO_PATHCONV=1` or run from PowerShell/CMD for correct path
handling. This is a shell environment issue, not a code issue — the
code correctly rejects the forbidden path when it receives the
Unix-style path.

## Test Coverage (51 tests, 12 classes)

- `TestAxiomAllowlist` (3): sorryAx never in ALLOWED_AXIOMS
- `TestValidateAxiomsStrict` (4): unknown axioms prevent clean
- `TestTokenScanScoped` (4): sorry/admit detection, word-boundary
- `TestWslPathValidation` (6): forbidden paths rejected, no default,
  explicit clean path accepted
- `TestPinnedToolchain` (5): pinned 4.36.0, real elan toolchain string normalization, file hash verification
- `TestCheckAxiomsWslRobustness` (4): unique filenames, write return
  code checked, cleanup on all paths
- `TestDeterministicDate` (3): 'unknown' fallback, no datetime.now()
- `TestTruthfulProofText` (4): proof text conditional on evidence
- `TestVerificationScopeHonesty` (3): scope limitation in LaTeX,
  token scan scoped to target file
- `TestMetadataHonesty` (4): worktree status, file head status,
  metadata structure
- `TestNoNativeWindowsLake` (2): no native lake execution
- `TestLatexEscaping` (6): Unicode math, special chars
- `TestExtractTheorems` (3): theorem/lemma extraction

## Self-Audit Impact

Test count: **661 → 712** (+51 tests).

```
$ python scripts/self_audit.py
{
  "ok": false,
  "failures": [
    "README test badge != recount 712",
    "web/data.json totals stale vs recount"
  ],
  ...
}
```

**Self-audit FAILS** with 2 failures. Per task instructions, this is
reported honestly. Frozen files (README.md, web/data.json) were NOT
regenerated and tests were NOT weakened.

## Status Boundary

- Local code changes only. No commit, push, tag, release, or external
  publication performed.
- No proofs, citations, CI runs, or novelty claims are made.
- Kernel checks run ONLY in WSL Ubuntu with explicit clean checkout
  path, file hash verification, and pinned Lean 4.36.0 toolchain.
- `/home/tim/hcsmath-current` is never touched or used as a default.
- Verification scope is honestly limited to the single target file.
- Self-audit failure is expected and reported honestly per task
  instructions. Coordinator must update README.md badge (661 → 712)
  and web/data.json test count separately.

## v4.1.1 bundle-disposition addendum (2026-12-24)

The historical v4.0.0 sections above are retained unchanged. The authorized
Q-V17-53 bundle disposition added:

- `GENERATOR_VERSION = 4.1.1` with optional stable ID/status, open-conjecture,
  novelty, license, and copyright metadata;
- `get_mathlib_checkout()` for the pinned `lean/lake-manifest.json` rev;
- `map_verification_status()` for the publication template enum, with
  `formally_verified` only after passed kernel build + clean target-file token
  scan + clean axiom audit;
- standalone DRAFT/HUMAN REVIEW/NOT SUBMITTED labels and open-conjecture /
  no-novelty context in generated LaTeX;
- stable-ID format validation and eight new v4.1.1 regression tests;
- `scripts/manifest.py` POSIX-path output plus two manifest regression tests.
- v4.1.1 independent-review fixes: forbidden axioms map to
  `claimed / unverified`; the "verified clean checkout" overclaim was removed;
  axiom-check failure is distinguished from `NOT PERFORMED`.

Verification: `tests/test_generate_proof_paper.py` -> 64 passed;
`tests/test_manifest.py` -> 2 passed; full suite -> **750 passed, 4 skipped,
207 subtests passed** (754 test methods). P24/P25 were regenerated from clean
worktrees at generator commit `a6406a3e2bdce204a76c51cf7f11a0e8a5d22c39`
with kernel and axiom checks passing. See
`research/Q-V17-53_publication_receipt.md` for the F1 baseline note and exact
CI run IDs.

## v4.1.2 status-mapping hardening (2026-12-24)

A further SHWTY review note led to `GENERATOR_VERSION = 4.1.2`: when the
kernel build passed and the target-file token scan was clean, axiom statuses
`forbidden`, `failed`, and `unknown_axioms` now map to `claimed / unverified`
instead of `pending_verification`. `unknown`/not-performed remains pending.
Regression assertions were added to the existing status-mapping test. The
current P24/P25 bundle has `axiom_audit: clean`, so this mapping fix does not
require paper or manifest regeneration.

## v4.1.3 stable-ID index guard (2026-12-24)

Addressed the remaining SHWTY note about self-asserted stable-ID status:
`--stable-id-status assigned` now requires the ID to have a table row in
`PUBLICATION_INDEX.md`; otherwise generation exits with code 2 and asks for
`proposed` or an index row first. `proposed` IDs may remain unindexed. Added
`stable_id_is_indexed()` with regression coverage. Current P24/P25 drafts use
`proposed`, so no paper or manifest regeneration is required.

## v4.1.4 final hardening (2026-12-24)

- Known-bad axiom statuses (`forbidden`, `failed`, `unknown_axioms`) now map
  to `claimed / unverified` regardless of kernel state; a regression assertion
  pins `not_attempted + forbidden` to the same result.
- Added an end-to-end CLI regression proving `assigned` without an index row
  exits 2, and documented that index row presence is the assignment signal
  (the index status column is not parsed).
- `scripts/manifest.py --lf-normalize` normalizes CRLF to LF before hashing.
  The general `publication/manifest.json` was regenerated with LF-normalized
  hashes for cross-platform verification; the P24/P25 bundle manifest retains
  its separately disclosed raw-byte convention.

## v4.1.5 CLI/test hardening (2026-12-24)

- Added `--index-path` and `publication_index` metadata so stable-ID guard
  tests are fixture-isolated. The existing CLI regression now covers both a
  negative unindexed-`assigned` case (exit 2 with stable ID, status, and index
  path in stderr) and a positive indexed-`assigned` case.
- Added a CLI-level test for `scripts/manifest.py --lf-normalize` and clarified
  in `publication/README.md` that LF normalization applies to the general
  manifest while bundle manifests may declare raw-byte conventions.

## v4.1.6 final edge-case hardening (2026-12-24)

- Added `stable_id_index_row_count()` and an exactly-one-row guard for
  `assigned` stable IDs; duplicate index rows now exit 2 with an explicit
  duplicate-row error. Regression coverage includes helper and CLI duplicate
  cases.
- `scripts/manifest.py` now streams LF normalization in chunks with a
  chunk-boundary regression test, avoiding whole-file memory use.
- The general publication manifest was regenerated with 35 LF-normalized
  entries, adding the proof-paper generator, manifest tooling, and their
  regression tests to the dependency set.

## v4.1.7 non-canonical index warning (2026-12-24)

Addressed the remaining SHWTY note about operator-supplied `--index-path`:
`assigned` with a custom index now emits a non-canonical warning on stderr,
and metadata includes `index_is_canonical: false`. The positive CLI regression
asserts both the warning and the flag. Default `PUBLICATION_INDEX.md` use
remains canonical; current proposed drafts are unaffected.

## v4.1.8 canonical-index and manifest consistency (2026-12-25)

- Addressed SHWTY report 8050937979: added a hermetic CLI regression for an
  explicit canonical `--index-path` with `assigned`, asserting no warning and
  `index_is_canonical: true` in the generated metadata.
- Added `is_canonical_index()`: an explicit path to the repository's default
  `PUBLICATION_INDEX.md` is canonical and no longer triggers the warning;
  alternate paths remain non-canonical. Regression assertions cover `None`,
  the default path, and an alternate path.
- Regenerated `publication/manifest.json` after the v4.1.7/v4.1.8 generator
  and test changes so all 35 LF-normalized entries again match the committed
  bytes, addressing the SHWTY manifest-consistency finding.
- The added CLI regression brings the live count to 755 test methods; README
  graphics, `web/data.json`, and `web/observatory.html` were regenerated with
  repository tooling. Verification: targeted generator tests `65 passed`;
  full suite `751 passed, 4 skipped, 207 subtests passed`; Ruff clean.
