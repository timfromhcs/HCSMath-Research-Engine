# Release receipt - v0.7.2 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.2` |
| Tagged commit | `20e07d6` (release v0.7.2: rule-4 autonomous releases incl. EXE/installer, Plan V13, README rewrite, sprint module) |
| VERSION at tag | `0.7.2` |
| Release published | 2026-12-19T08:01:47Z |
| CI on the tagged commit | `50461830463` = **success** |
| Packaging | `50461830401` = **success** |
| Auto Release | `50462884754` = success (auto-release + windows-assets jobs) |
| Assets | wheel, sdist, `SHA256SUMS.txt`, **`HCSMath.exe`, `HCSMath-Setup.exe`, `SHA256SUMS-windows.txt`** (first release with EXE/installer attached) |
| Slice contract | `research/contracts/v0.7.2.md` |

## Post-release verification (Q-V13-1, manual + `scripts/verify_release.py`)

- `HCSMath.exe` / `HCSMath-Setup.exe`: `gh attestation verify` exit 0.
- Wheel of v0.7.2: **no attestation** (404) — the packaging workflow attests a
  different build; fixed as F-H222 in v0.7.3.
- `SHA256SUMS-windows.txt` of v0.7.2 initially contained a
  `../dist-exe/HCSMath.exe` entry (not verifiable from the download dir) —
  F-H223; the asset was replaced in place with bare-filename entries, same
  digests (`475727b6…` EXE, `6688755c…` Setup), verified `--strict` exit 0.
- Python `SHA256SUMS.txt`: verify OK.

## Independent audit

SHWTY Q-V13-7 audit claimed 2026-12-19T07:52Z (issue #1); dispositions
recorded in STATUS.md / issue #1.
