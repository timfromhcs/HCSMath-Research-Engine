# V14-6 — Saved proposal replay

## Goal

Re-evaluate saved statement proposals deterministically without model calls.

## Non-goals

No proof execution, model calls, external datasets or status upgrades.

## Invariants

Include the prompt, configuration and raw response in the packet digest.
Reject invalid input and preserve the distinction between fidelity and proof.

## Allowed files

Replay script, calibration fixtures, tests, documentation and count displays.

## Risk lane

low — offline checks on the supported statement syntax.

## Required evidence

- [ ] `python -m unittest tests.test_replay_evaluation` passes
- [ ] `python scripts/replay_evaluation.py research/calibration/identity.json` exits 0
- [ ] `python scripts/replay_evaluation.py research/calibration/changed_operator.json` exits 1
- [ ] `python scripts/self_audit.py` reports zero failures and warnings

## Rollback

Revert the replay script, fixtures, tests and documentation together.
