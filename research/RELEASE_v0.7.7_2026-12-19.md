# Release receipt - v0.7.7 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.7` |
| Tagged commit | `1bf407e` |
| VERSION at tag | `0.7.7` |
| CI on the tagged commit | `50471042574` = **success** |
| Auto Release | `50472109575` = **success, all 3 jobs** |
| Assets (7) | wheel, sdist, **`hcsmath-0.7.7.sbom.cdx.json`**, `SHA256SUMS.txt`, `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS-windows.txt` |
| Slice contract | `research/contracts/v0.7.7.md` |

## Post-release audit

`python scripts/verify_release.py v0.7.7` -> **exit 0, failures []**:
both manifests `--strict` OK; attestation verify OK for wheel, sdist, EXE,
installer **and the SBOM** (Q-V13-4 complete).
