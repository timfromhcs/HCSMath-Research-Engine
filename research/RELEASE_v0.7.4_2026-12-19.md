# Release receipt - v0.7.4 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.4` |
| Tagged commit | `62c4bdf` |
| VERSION at tag | `0.7.4` |
| CI on the tagged commit | `50465216982` = **success** |
| Auto Release | `50467615764` = success (auto-release + windows-assets) |
| Assets | wheel, sdist, `SHA256SUMS.txt`, `HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS-windows.txt` |
| Slice contract | `research/contracts/v0.7.4.md` |

## Post-release audit (Q-V13-2 rehearsal)

`python scripts/verify_release.py v0.7.4` -> **exit 0, failures []**:
both manifests `--strict` OK; `gh attestation verify` OK for all four binary
assets — the v4.2.2 attestation pin (`4d101475…`) works end-to-end in both
workflows' release path.

## Content

Attestation action v2 -> v4.2.2 (all four steps); v0.7.3 receipt carry-over.
