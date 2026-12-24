# DRAFT dry-run submission packet — Erdős #406 finite artifacts (Q-V17-55)

> **DRAFT — HUMAN REVIEW REQUIRED — NOT SUBMITTED**
>
> This is a local dry-run packaging packet only. No prize submission, no
> external publishing, no push/tag/release/deploy, no credentials, and no
> edits to other repositories were made or are authorized by this packet.
> Nothing in this directory has been sent to erdosproblems.com, any prize
> sponsor, or any other external party. Human review and explicit human
> approval are required before any of this could leave the repository.

## Purpose

Assemble, in one clean-worktree packet, the existing finite Erdős Problem
#406 artifacts with an honest statement of their exact scope, their kernel
evidence (as recorded in this repository), a SHA-256 manifest, and a
legal/attribution checklist. This packet does not claim, and must not be
read as claiming, prize eligibility, sponsor approval, novelty, or
submission status.

## Packet contents

| File | Role |
|---|---|
| `draft-erdos-406-artifact.md` | Draft publication artifact (per `publication/TEMPLATE.md` fields), marked DRAFT / NOT SUBMITTED |
| `legal-attribution-checklist.md` | Legal/attribution checklist: license, authors, source venue/year/link, formalization-not-new-result wording, open-conjecture status |
| `manifest.json` | SHA-256 manifest of the packet files and every repository file they depend on |

## Artifact scope (honest statement)

- **Included:** finite classification of powers of two without ternary
  digit 2 for all `n ≤ 1200` — top theorem `erdos406_le_1200`
  (`∀ n, n ≤ 1200 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8)`)
  across seven Mathlib-free Lean modules `HCSMath.Erdos406` +
  `Erdos406B`–`Erdos406G`; plus the general (all-`n`) necessary conditions
  in `HCSMath.Erdos406General` (11 theorems: clean exponent is even,
  `n % 6 ∈ {0, 2}`, `2^n % 9 ∈ {1, 4}`, etc.).
- **Not included / not claimed:** a proof of the full Erdős #406
  conjecture. `Erdos406Statement` is *stated, not proved*. The full
  conjecture remains **OPEN**. No infinite statement is proved. No novelty
  is claimed. No prize eligibility is claimed (label per
  `research/prize_trace/erdos-406.md`: `ineligible` — no bounty on #406).
- **Kernel evidence:** current exact-SHA CI run `51582591246` on commit
  `dc5a77338cc74747e1d36de04e5a6aece5d52442` (re-verified via
  `gh run view` in this revision: conclusion `success`; jobs `Lean build
  (pinned toolchain + Mathlib)`, `Lean core (no Mathlib, fast gate)`, and
  `sorry/admit audit` all `success`), plus `VERIFIED_RESULTS.md` P06
  (2026-12-23: kernel-checked, Lean 4.36.0, axioms `[propext, Quot.sound]`,
  no `sorryAx`, no `native_decide`). Older CI runs 50367811038/50385845990
  (2026-12-18) predate `Erdos406G` and are historical only. This packaging
  session did **not** re-run the Lean kernel; it re-ran only the cheap
  static checks recorded in `research/Q-V17-55_receipt.md`. Note: the
  header comment fixes in `Erdos406.lean`/`Erdos406General.lean` are
  comment-only edits made after that CI run; no theorem statement or
  proof was changed.

## Manifest

`manifest.json` in this directory lists SHA-256 hashes (repo-relative
paths) of the three packet files above and of every repository file the
packet depends on, including `publication/TEMPLATE.md`,
`publication/README.md`, `AGENTS.md`, `PRIZE_TRACKER.md`,
`lean/lakefile.toml`, and `scripts/manifest.py`. `manifest.json` itself is
not hashed (self-reference is impossible). Hashes were produced with
`sha256sum` and independently re-verified with `scripts/manifest.py`
(hashlib); exact commands and results are in `research/Q-V17-55_receipt.md`.
The compact `files` map is intentional for this local dry-run packet and
differs from the `artifacts[]` integration schema documented in
`publication/README.md`; it is not a `publication/manifest.json` integration
manifest. `source_baseline` and `audit_base` are historical references, not
a claim that this manifest is embedded in either commit. Hashes are raw-byte
SHA-256 and therefore CRLF-sensitive: normalize line endings before
comparing across platforms.

## Status

- Packet status: **DRAFT — pending human review**
- Submission status: **NOT SUBMITTED** (no submission of any kind)
- Q-V17-55 slice status: **pending human review** — not claimed complete
