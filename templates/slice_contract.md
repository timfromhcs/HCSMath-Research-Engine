# Slice contract — <slice id>: <short title>

Fill this in **before** the diff (plan V12 G27). Keep it short; it is a contract,
not an essay. The filled copy travels with the commit/receipt.

## Goal (one paragraph, testable)

<What behaviour must be true when this slice is done? How is it observed?>

## Non-goals (explicit)

- <What this slice deliberately does NOT change (and why).>
- <Any nearby refactor that is tempting but out of scope.>

## Invariants that must still hold

- [ ] Kernel evidence only upgrades a status (G1).
- [ ] No `sorry`/`admit` under `lean/`.
- [ ] `self_audit` 0 failures / 0 warnings.
- [ ] Existing tests stay green (no weakened assertions).
- [ ] <Domain invariant specific to this slice.>

## Allowed files / dependencies

| Allowed paths | Not allowed |
|---|---|
| `<paths>` | `<paths that must not change>` |

New dependencies: `<none | name==version, why, license>`.

## Risk lane

`low` | `medium` | `high` — with the reason:

<Why this lane? What can break if it is wrong? Who is affected?>

## Required evidence

- [ ] `<exact command>` -> exit 0 (log: `<path>`)
- [ ] `<test file>` covers `<requirement>`
- [ ] CI run on the exact commit: `<run id / pending>`
- [ ] Independent review by `<name/role>` (author != reviewer)

## Rollback

<`git revert <sha>` | revert + re-hash | forward fix only, because …>

## Post-merge receipt

- Commit: `<sha>`
- Evidence summary: `<one line>`
- Follow-ups created: `<ids>`