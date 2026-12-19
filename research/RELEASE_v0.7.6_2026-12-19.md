# Release receipt - v0.7.6 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.6` |
| Tagged commit | `f1ea131` |
| VERSION at tag | `0.7.6` |
| CI on the tagged commit | `50469494524` = **success** |
| Auto Release | `50470751996` = **success, all 3 jobs** (draft → windows-assets → publish-release) |
| Published | 2026-12-19T09:28:58Z (`isDraft=false`, flipped by the publish job itself) |
| Slice contract | `research/contracts/v0.7.6.md` |

## Post-release audit

`python scripts/verify_release.py v0.7.6` -> **exit 0, failures []**
(both manifests `--strict` OK; attestations OK wheel/sdist/EXE/installer).

First release published entirely by the three-job draft-then-publish flow —
Q-V13-3 closed (v0.7.5 proved fail-closed; v0.7.6 proved the happy path).
