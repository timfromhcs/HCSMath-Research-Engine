# SECURITY.md

## Reporting

Report security issues privately to the maintainers (HCSMEDIA /
TimFromHCS) rather than opening a public issue with exploit details.
Include: affected file/commit, reproduction steps, and impact. There
is no bug-bounty program; no payment is promised.

## Scope and policy

- **No credentials in the repo.** Tokens, keys, and passwords must
  never be committed, logged, or pasted into issues/PRs. If one is
  exposed, rotate it immediately and notify the maintainers.
- **No paid infrastructure** is used by default; CI uses standard
  GitHub-hosted runners only when the repo is pushed with approval.
- **Supply chain:** Lean toolchain and Mathlib are pinned
  (`lean/lean-toolchain`, `lean/lakefile.toml`); pin updates are
  reviewed changes, verified by a full CI build + axiom audit.
  Python code should prefer the standard library; new dependencies
  need justification and pinning.
- **Mathematical integrity is a security property here:** a forged
  "verified" claim is treated as a serious defect. The sorry/admit
  audit, axiom audits, and [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md)
  evidence requirements exist to prevent it.
