# Release receipt — v0.7.1 (2026-12-19, UTC)

| Item | Value |
|---|---|
| Tag | `v0.7.1` |
| Tagged commit | `fae718e36ddf0e419c8a6900c9324b981d44f69a` |
| `VERSION` at tag | `0.7.1` |
| Release published | 2026-12-19T01:59:06Z |
| CI on the tagged commit | `50427151991` = **success** |
| Packaging | `50427151923` = **success** |
| Auto Release | `50428644520` = success |
| Assets | `hcsmath-0.7.1-py3-none-any.whl`, `hcsmath-0.7.1.tar.gz`, `SHA256SUMS.txt` |
| Slice contract | `research/contracts/v0.7.1.md` |

## Content

- `erdos137_k48_le_180`: no powerful product of 48 consecutive integers for
  1 ≤ n ≤ 180 (finite decidable check; k=47 block + one factor). Local kernel
  check `lean HCSMath/Erdos137.lean` exit 0, 63.8 s; corpus 382.
- Carried: v0.7.0 stable-A receipt + contract post-merge block.

## Independent audit (SHWTY interim, 7858724354)

No blockers. Notes: (1) README said "latest release" before the tag existed —
true once published; (2) contract checkboxes/post-merge placeholders — filled
here; (3) the helper did not reproduce the local kernel claim (static audit only;
CI ran the full build + sweep on the commit).