# Release receipt - v0.7.3 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.3` |
| Tagged commit | `08bb5ae` |
| VERSION at tag | `0.7.3` |
| CI on the tagged commit | `50463380511` = **success** |
| Packaging | `50463380491` = **success** |
| Auto Release | `50464860384` = success (incl. windows-assets job) |
| Assets | wheel, sdist, `SHA256SUMS.txt`, `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS-windows.txt` |
| Slice contract | `research/contracts/v0.7.3.md` |

## Post-release audit (Q-V13-1)

`python scripts/verify_release.py v0.7.3` -> **exit 0, failures []**:

- both checksum manifests verify `--strict` from the download directory
  (F-H223 fix; bare filenames),
- `gh attestation verify` OK for **all four** binary assets — wheel, sdist,
  EXE, installer (F-H222 fix; the auto-release workflow now attests the exact
  bytes it uploads).

## Content

F-H222 (auto-release attestation), F-H223 (portable windows manifest),
`scripts/verify_release.py` + 7 tests (SHWTY, Q-V13-1), v0.7.2 receipt and
post-merge contract blocks.
