# Release receipt — v0.7.0 "Audit-Hardened Pipeline Stable" (stable-A), 2026-12-19

| Item | Value |
|---|---|
| Tag | `v0.7.0` |
| Tagged commit | `554111a9a04094bee549a9431807b5a5b4469f99` |
| `VERSION` at tag | `0.7.0` |
| Release published | 2026-12-19T01:42:19Z |
| CI on the tagged commit | `50425479445` = **success** (Lean build 01:29:02–01:42; lint, Python Linux/Windows, sorry audit, lean core green) |
| Packaging | `50425479287` = success |
| Auto Release | `50426935298` = success; log: 3 × `SKIPPED` notes, `release gate: OK`, `tagging 554111a…` |
| Assets | `hcsmath-0.7.0-py3-none-any.whl`, `hcsmath-0.7.0.tar.gz`, `SHA256SUMS.txt` |
| Slice contract | `research/contracts/v0.7.0.md` |
| Independent audit | T8 (SHWTY, comment 7857873948): **PASS WITH NOTES**, notes closed in `5bd0f7c` |

## Phase II exit criteria (stable-A) — evidence

1. **Accepted findings closed or explicitly disposed**: F-H652..F-H691 implemented
   with tests; F-H184..F-H198 **deferred** (hardening-stack commits absent from
   origin — verified), F-H208 fixed (EXE/installer attestation). Plan §14.9.
2. **Freeze v7**: 381 declarations pinned (`CORPUS_FREEZE_v7_2026-12-18.txt`,
   sha256 `6f62311c…`), generator + drift check.
3. **CI green on the release commit** (run above) incl. the new `lint` job.
4. **Second-kernel replay**: core modules + `Erdos406` in the `leanchecker` list
   (run `50390902850` green); remaining chain modules documented as build+sweep.
5. **Release integrity**: `release_gate.py` enforced inside auto-release
   (clean tree, VERSION == pyproject, CHANGELOG heading, tag absent, CI success
   assertion, slice contract), `--target` pins the validated commit, SKIPPED
   checks reported.
6. **Independent audit sign-off**: T8 PASS WITH NOTES, all notes closed.
7. **Zero P0 blockers**; no prize claim; no external publication beyond the
   standing auto-release line.

## Honest notes

- F-H184..F-H198 are not claimed (deferred, artifact absent).
- `v0.6.116` was never tagged (gate blocked on a dirty worktree; fixed order).
- F-H221: `gh release create --target` returns 403 if workflow files differ
  between the tagged commit and default-branch HEAD; release must run before any
  further push.
- The Lean axiom audit / sweep / leanchecker ran only in CI (no local Mathlib
  build).