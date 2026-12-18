# Release receipt — v0.6.115 (2026-12-18, UTC)

Gates: G4 (CI green on `ce8e0e5`), G9 (freeze v7), G10 (assets), G12 (docs),
G13 (tag/VERSION), G19/G20 (timing/capacity), G23 (prize trace), G27/G28.

## Identity

| Item | Value |
|---|---|
| Tag | `v0.6.115` |
| Tagged commit | `ce8e0e51b1eb2ddce7597cd15f6bdc12168f7458` |
| `VERSION` at tag | `0.6.115` |
| Release published | 2026-12-18T21:33:23Z |
| CI on the tagged commit | `50392834033` = **success** (includes lint + `leanchecker` replay of `Erdos406`) |
| Packaging | `50392833676` = **success** |
| Auto Release | `50393516153` = success (validated `head_sha`, CI assertion, `--target`) |
| Assets | wheel, sdist, `SHA256SUMS.txt` |

## What shipped

- **Freeze v7**: `research/CORPUS_FREEZE_v7_2026-12-18.txt` pins all **381**
  declarations; `scripts/freeze_inventory.py` (generator + `--check` drift mode,
  6 tests); `self_audit` pins the new content hash (`6f62311c…`) and count 381;
  the v5 inventory remains as history.
- **Second kernel pilot**: `HCSMath.Erdos406` replayed through `leanchecker` in
  CI (run `50390902850` green); the other five chain modules stay on
  `lake build` + axiom sweep until their replay cost is measured.
- **G23 prize trace**: template, validator (`scripts/prize_trace_gate.py`,
  11 tests) and the first real trace `research/prize_trace/erdos-406.md`
  (`ineligible`; no submission planned).
- Carried from the previous commits in this train: ledger v3, LoopRunner v3 with
  a real Lean kernel check, harvester + triage, the loop demo (5 closed).

## Comparability note

Counts at the tag: corpus **381**, tests **427**, `self_audit` 381/427/0.6.115
(0 failures / 0 warnings, 4 informational permission notes), `ruff` clean.
No Lean statement was changed in this release; the freeze v7 pinning is the
change that makes any future statement edit fail CI.