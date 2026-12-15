# CONTRIBUTING.md

Thanks for your interest. This project is in an early foundation
stage (see [STATUS.md](STATUS.md)); the license is MIT, final since 2026-12-15; it was previously a
proposal pending approval (see [LICENSE](LICENSE)). Please check
[STATUS.md](STATUS.md) before investing significant work.

## Ground rules

- **Verification honesty.** Only kernel-checked exact propositions
  (no `sorry`/`admit`, no `sorryAx`) may be called formally verified.
  Label everything else `pending_verification`,
  `claimed / unverified`, or `conjecture`. See [AGENTS.md](AGENTS.md).
- **No invented citations or novelty.** Every external fact needs a
  source + date checked. Novelty needs a recorded literature search.
- **Statement fidelity.** Formalizations must record the source
  statement verbatim and note translation choices.

## Development

Python tests:

```bash
PYTHONPATH=src python3 -m unittest discover -s tests -v
```

Lean (requires [elan](https://github.com/leanprover/elan); toolchain
is pinned in `lean/lean-toolchain`):

```bash
lean lean/HCSMath/Basic.lean   # core check, no Mathlib needed
cd lean && lake exe cache get && lake build
lake env lean HCSMath/AxiomAudit.lean
grep -rnwE 'sorry|admit' lean/ --include='*.lean'   # must be empty
```

CI runs all of the above; a red CI is a blocker, not a suggestion.
Do not weaken tests or audits to get green.

## Pull requests

- One logical change per PR; describe evidence (commands + output).
- New theorems: include axiom-audit output and update
  [VERIFIED_RESULTS.md](VERIFIED_RESULTS.md) only with kernel evidence.
- Failed approaches belong in [FAILED_APPROACHES.md](FAILED_APPROACHES.md).
