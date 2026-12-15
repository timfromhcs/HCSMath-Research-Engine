# PUBLICATION_INDEX.md

Index of publication artifacts in [`publication/`](publication/).
An artifact is a timestamped, self-contained record (see
[publication/TEMPLATE.md](publication/TEMPLATE.md)). Listing here
does **not** mean external publication happened — the `External`
column records that separately, and external publication requires
human approval.

| ID | Date (UTC) | Title | Verification status | External |
|---|---|---|---|---|
| HCSMATH-2026-0001 | 2026-12-15 | [Discovery note](publication/2026-12-15-discovery-note.md) | `pending_integration` (placeholder; no verified claims) | Not published |

## Rules

- Stable IDs are never reused or renumbered.
- Every artifact carries: UTC ISO 8601 timestamp, git commit (or
  `uncommitted` + file hashes), exact statement(s), verification
  status per [AGENTS.md](AGENTS.md), Lean/Mathlib versions, SHA256
  manifest, provenance.
- Corrections are new artifacts referencing the old ID; artifacts are
  never silently edited after external publication.

| HCSMATH-2026-0001 | 2026-12-15T11:43:57Z | Discovery note | research_note (no theorem claimed) | publication/2026-12-15-discovery-note.md |

Publication blocked 2026-12-15: GitHub App cannot create repositories
(403 Resource not accessible by integration). Local initial commit
68615ae is push-ready pending manual empty-repo creation by TimFromHCS.

| HCSMATH-2026-0002 | 2026-12-15T11:47:36Z | Wave 5 checkpoint | formally_verified (20 Wave5 theorems only) | publication/2026-12-15-wave5-checkpoint.md |

GitHub repo created 2026-12-15: https://github.com/timfromhcs/HCSMath-Research-Engine (public, empty at creation). Snapshot push in Wave 5 integration; remote SHA recorded after push.

## Publication push attempt 2026-12-15T11:48:24Z
- Repo https://github.com/timfromhcs/HCSMath-Research-Engine public, confirmed empty (branches [], commits 409 empty).
- Snapshot push (61 files, main) approved but failed twice: `403 Resource not accessible by integration` on POST git/trees — Muse GitHub App has no write access to this new repo (not in App repository selection).
- Side effect of initialization: remote main now has Initial commit c6e36f26a64b5d0b688a5641ddac92e516190dca with empty README.md. No snapshot files pushed, no sync record advanced.
- Next: Tim adds HCSMath-Research-Engine to Muse GitHub App repository selection, then re-run snapshot push (README replacement intended). CI cannot run until push succeeds.

## Publication push 2026-12-15T11:51:51Z — SUCCESS

- Public: https://github.com/timfromhcs/HCSMath-Research-Engine
- Snapshot commit `dc118a2e7e662828d144ac6716217328962d3d76`
  (59 files, main), plus README `e97ff989c404c34cc0611d5f527043a887c80e87`,
  STATUS `f9c16914444934c9f059ee828e51db87e74078da`.
- Artifacts HCSMATH-2026-0001 and HCSMATH-2026-0002 are now public
  in `publication/` on GitHub.
- Not yet public: `.github/workflows/ci.yml`, `.github/workflows/release.yml`
  (Muse GitHub App lacks `workflows` permission, 403 on git/trees).
  CI has not run; Mathlib remains `pending_verification`.

| HCSMATH-2026-0003 | 2026-12-15T12:00:00Z | Wave6 + auto-release | formally_verified (12 Wave6 theorems) | publication/2026-12-15-wave6-auto-release.md |
- Release v0.1.0: https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v0.1.0 (auto-release workflow, 2026-12-15)

| HCSMATH-2026-0004 | 2026-12-15T12:05:40Z | Wave7 + concurrency | formally_verified (14 Wave7 + 4 Mathlib readout) | publication/2026-12-15-wave7-checkpoint.md |
- Release v0.1.1: auto-release after CI green on VERSION 0.1.1
  (URL recorded after creation; see GitHub releases).

| HCSMATH-2026-0005 | 2026-12-15T12:10:14Z | Wave8 checkpoint | formally_verified (12 Wave8 theorems) | publication/2026-12-15-wave8-checkpoint.md |
- Release v0.1.1: https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v0.1.1 (published 2026-12-15T12:08:17Z)

| HCSMATH-2026-0006 | 2026-12-15T12:13:02Z | Wave9 checkpoint | formally_verified (12 Wave9 theorems) | publication/2026-12-15-wave9-checkpoint.md |
- VERSION unchanged 0.1.2; no new release in this slice.

| HCSMATH-2026-0007 | 2026-12-15T12:17:28Z | Wave10 checkpoint | formally_verified (12 Wave10 theorems) | publication/2026-12-15-wave10-checkpoint.md |
- VERSION unchanged 0.1.2; no new release in this slice.

| HCSMATH-2026-0008 | 2026-12-15T12:20:50Z | Wave11 checkpoint, corpus 111 | formally_verified (12 Wave11 theorems) | publication/2026-12-15-wave11-checkpoint.md |
- VERSION 0.1.3 milestone; auto-release after CI green.

| HCSMATH-2026-0009 | 2026-12-15T12:24:57Z | Wave12 checkpoint, corpus 123 | formally_verified (12 Wave12 theorems) | publication/2026-12-15-wave12-checkpoint.md |
- VERSION unchanged 0.1.3; v0.1.3 auto-release pending Wave11 CI green.

| HCSMATH-2026-0010 | 2026-12-15T12:28:07Z | Wave13 checkpoint, corpus 135 | formally_verified (12 Wave13 theorems) | publication/2026-12-15-wave13-checkpoint.md |
- VERSION unchanged 0.1.3; v0.1.3 published 2026-12-15T12:24:08Z; no new release in this slice.

| HCSMATH-2026-0011 | 2026-12-15T12:30:13Z | Wave14 big problems + graphics + explanations + Gegenprofil | formally_verified (12 Wave14 exact sub-statements only) | publication/2026-12-15-wave14-big-problems.md |
- VERSION 0.2.0 milestone; auto-release after CI green.

| HCSMATH-2026-0012 | 2026-12-15T12:34:39Z | Wave15 checkpoint, corpus 159 | formally_verified (12 Wave15 exact sub-statements only) | publication/2026-12-15-wave15-checkpoint.md |
- VERSION unchanged 0.2.0; no new release in this slice.
