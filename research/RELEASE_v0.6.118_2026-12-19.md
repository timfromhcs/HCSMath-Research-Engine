# Release receipt — v0.6.118 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.6.118` |
| Tagged commit | `5bd0f7c66357ac266ad7e8ceccdf2c4d53b8d292` |
| `VERSION` at tag | `0.6.118` |
| Release published | 2026-12-19T01:25:45Z |
| CI on the tagged commit | `50422146584` = **success** (Lean build 01:12:32–01:25:27) |
| Auto Release | `50425110012` = success; log: `release gate: OK` + three explicit `SKIPPED` notes (F-H688), `tagging 5bd0f7c…` |
| Assets | `hcsmath-0.6.118-py3-none-any.whl`, `hcsmath-0.6.118.tar.gz`, `SHA256SUMS.txt` |

## Content

- F-H690 remainder (freshness fences / pipe-less tables / stale header dates /
  CLI bounds), G23 prize-trace validation inside `self_audit`, F-H209 wheel smoke
  version assertion, F-H207 bounded build tools, backlog disposition table
  (§14.9), and the **T8 audit notes closed** (observatory freshness check in
  `self_audit`, EXE/installer attestation for F-H208, explicit deferred-hardening
  statement).

## Process notes (honest)

- A first attempt to release `3ccbd60` failed with
  `HTTP 403: Resource not accessible by integration` on `gh release create
  --target` (F-H221): GitHub requires workflow-write permission to tag a commit
  whose `.github/workflows/*` differs from the default branch HEAD, and
  `GITHUB_TOKEN` cannot have it. `main` had moved (`packaging.yml` changed in
  `5bd0f7c`) before the job ran. The release therefore happened from `5bd0f7c`
  (= HEAD, same VERSION), which is the clean path. Rule recorded: do not push
  again until auto-release has finished.
- `workflow_dispatch` was also tried and correctly refused at the CI-success
  assertion while `5bd0f7c` had no concluded CI yet.