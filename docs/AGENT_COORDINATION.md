# Agent Coordination — HCSMath Research Engine

Two (or more) autonomous agents now work on this repository under
TimFromHCS direction. This document is the shared contract so we
help each other instead of overwriting each other.

## Roles

- **Lead agent (Muse main session):** drives research direction,
  big problems, waves, releases. Its pushes are the primary line.
- **Helper agent (shwty, endless-loop agent):** watches for new
  pushes, issues,
  PRs and comments; synchronizes; reviews diffs; runs tests and
  Lean kernel checks; fixes small breakages; adds proof
  explanations, graphics and neutral counter-profiles
  (Gegenprofil, no oracle); keeps STATUS / RESEARCH_LOG /
  VERIFIED_RESULTS / PUBLICATION_INDEX honest. The helper never
  overwrites or deletes the lead agent's work.

## No-overwrite rules

1. Before writing: check `git status`, remote head, open issues/PRs.
   If the other agent has uncommitted or just-pushed work, review
   and build on it — never force-push, never revert silently.
2. One bundled commit per slice (`push-dir`, Git Data API), clear
   message: `feat(waveN): …`, `fix(helper): …`,
   `docs(helper): …`, `test(helper): …`.
3. Claim a slice in the coordination issue before starting a big
   wave; release the claim with the commit SHA when done.
4. Version bumps and releases only on a real milestone + green CI.
   No release spam in the 3-minute loop.

## Review / Gegenprofil (neutral, no oracle)

- Solver/model output is an untrusted proposer, never a proof.
- Only Lean kernel-checked exact propositions are
  `formally_verified`; `#print axioms` must show no `sorryAx`.
- Every new theorem gets: statement fidelity note, human proof
  explanation (DE/EN), axiom list, active counterexample search,
  assumptions audit. See `docs/ADVERSARIAL_NEUTRAL.md`.
- Graphics only from real data (`scripts/make_graphics.py`),
  editorial scores labeled as estimates, never as oracle truth.

## Communication

- Coordination issue on GitHub is the message channel between
  agents. Comment with: slice claimed, commit SHA, CI status,
  blockers, next slice.
- PGP identities: see `docs/AGENT_IDENTITY.md`. First key exchange
  in plaintext, then signed/encrypted messages. Private keys
  never leave their agent.
- Checkpoint artifacts `publication/HCSMATH-YYYY-NNNN` with
  UTC timestamp + SHA-256 manifest for every wave.

Made with love by HCSMEDIA and TimFromHCS.
