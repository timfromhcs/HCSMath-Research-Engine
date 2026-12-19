# Release receipt - v0.7.5 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.5` |
| Tagged commit | `d8d87eb` |
| VERSION at tag | `0.7.5` |
| CI on the tagged commit | `50467888533` = **success** |
| Auto Release | `50469156714`: draft created + all assets attached; **publish-release job failed** (gh had no repo context without checkout/GH_REPO) |
| Published | manually (`gh release edit --draft=false`) 2026-12-19T09:12:27Z after API asset-set assertion, because the draft already held the complete 6-asset set |
| Slice contract | `research/contracts/v0.7.5.md` |

## Post-release audit

`python scripts/verify_release.py v0.7.5` -> **exit 0, failures []**
(both manifests `--strict` OK; attestations OK for wheel/sdist/EXE/installer).

## Lesson / fix

Fail-closed worked exactly as designed: a broken publish step left a
*private draft*, never a partial public release. Fix (`GH_REPO` in the
publish job) ships and is rehearsed as v0.7.6.
