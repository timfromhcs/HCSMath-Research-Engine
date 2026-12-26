# Freeze v38 re-hash decision (Q-V21-5, 2026-12-26)

**Decision: DEFER to the v3.3.0 minor release (defer-with-reason per
Q-V21-5), not re-hashed in v3.2.0.**

## Current state

- Active inventory: `research/CORPUS_FREEZE_v37_2026-12-25.txt`
  (pinned in `scripts/self_audit.py` as `ACTIVE_FREEZE` with its
  content hash).
- Live corpus: **543 declarations** (v37 pins 535 + 8 CollatzAffine
  additions from P06, kernel-checked, axiom sweep clean, adopted in
  `68d53eb` and released in v3.2.0).
- `scripts/freeze_inventory.py --check` reports the 8 additions as
  unpinned, which the G9 policy explicitly allows for new declarations;
  statement changes to pinned entries still fail `self_audit`.

## Reason for deferral

1. **Avoid double re-pinning inside one day.** v3.3.0 is the next
   minor and will land the already-prepared Wave 4 (Pyodide Worker),
   Wave 5 (navigation) and Wave 6 (README hero) branches; any Lean
   additions from those or the Lean 4.37.1 spike (Q-V21-4) would force
   another freeze file shortly after.
2. **No drift risk in the meantime.** The 8 additions are append-only,
   already kernel-checked in CI and listed in `VERIFIED_RESULTS.md`;
   v37 still guards every previously pinned statement hash.
3. **Cost of re-hash.** A new `CORPUS_FREEZE_v38_*.txt` requires
   updating `ACTIVE_FREEZE` + its pinned SHA-256 in `self_audit.py`,
   plus regenerating the observatory/data snapshots — cheap, but it
   should be a single deliberate act with its own slice contract and
   green CI on the exact commit, not a drive-by edit.

## Trigger / acceptance for the deferred act

At the v3.3.0 prep commit: run
`python scripts/freeze_inventory.py --out research/CORPUS_FREEZE_v38_2026-12-26.txt`,
update `ACTIVE_FREEZE` and `_FREEZE_SHA256` in `scripts/self_audit.py`,
regenerate `web/observatory.html`/`web/data.json`, verify
`self_audit` 0/0 and CI green on that commit, and record the receipt in
STATUS.md. Until then v37 remains the active pin.

## Scope note

This is a documented decision only; no freeze file or hash was changed
in this slice.
