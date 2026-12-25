# Q-V17-55 independent read-only re-audit (2026-12-25)

> **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED.** This report is an
> independent read-only re-audit of the existing dry-run packet. It is not a
> human accept/reject decision, not a prize submission, and not an external
> publication.

## Scope and baseline

- Packet: `publication/dry-run-q-v17-55/`
- Manifest: `publication/dry-run-q-v17-55/manifest.json` (25 entries)
- Manifest generation baseline used for independent reconstruction:
  `3a73ba85e2f53e5e76036127f0055d49b4ecea49`
- Current main HEAD at audit time: `e97cf0a16adf968744efb203d7370940d6a8c923`

## Independent manifest verification

For every manifest entry, the Git blob at `3a73ba8` was read with `git show`.
SHA-256 was computed both for the raw blob and for the blob normalized to CRLF.
The manifest hashes matched the **CRLF-normalized** form for **25/25 entries**,
with **0 mismatches**. This independently reproduces the raw-byte/CRLF-sensitive
manifest convention without trusting the coordinator receipt.

Disclosure: `publication/README.md` and `scripts/manifest.py` changed after
`3a73ba8` because of later Q-V17-53 generator work. Therefore their hashes differ
between the historical manifest baseline and current HEAD. This does not invalidate
the historical dry-run manifest; it means the packet must not be described as
hash-identical to the current HEAD without regeneration.

## Static and CI evidence

- `grep -R -n -E 'sorry|admit|native_decide' lean/HCSMath/Erdos406*.lean`
  -> no matches (clean).
- GitHub CI run `51582591246` on `dc5a77338cc74747e1d36de04e5a6aece5d52442`:
  workflow `success`; all listed jobs `success`, including Lean core, Lean build
  with pinned toolchain + Mathlib, Python tests, sorry/admit audit, WCAG audit,
  and Ruff.

## Boundaries

- No packet file, Lean file, source file, generated file, or manifest was edited.
- No tag, release, push, prize submission, PyPI/Vercel upload, or other external
  publication was performed.
- The packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**.
  Human accept/reject is still pending.
