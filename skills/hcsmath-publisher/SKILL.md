---
name: hcsmath-publisher
description: Build publication artifacts with SHA-256 manifests and honest status labels. Use for checkpoint artifacts and release preparation. Publishing itself needs explicit human approval.
---

# HCSMath publisher

## Procedure
1. Assemble the artifact under `publication/HCSMATH-YYYY-NNNN` with a
   UTC timestamp and SHA-256 manifest (`scripts/manifest.py` pattern).
2. Every claim in the artifact carries its status from the fixed
   vocabulary; `formally_verified` only with kernel + axiom evidence
   linked per theorem.
3. Prepare release notes via `scripts/auto_release.py` (dry-run default).
4. Stop at the draft: external publication, tags, releases and pushes
   to shared branches follow `AGENT_COMMS.md` lease rules and need
   explicit TimFromHCS approval (`AGENTS.md` rule 4).

## Hard gates
- No credentials, costs, tags, or releases without explicit approval.
- Never upgrade a status in prose; the DB hash guard + evidence decide.
- License is MIT (final, see LICENSE); check per-file licences before
  reusing code from sibling repos.
