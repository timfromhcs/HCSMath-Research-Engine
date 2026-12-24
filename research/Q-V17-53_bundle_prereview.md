# Q-V17-53 P24/P25 publication bundle — independent pre-review

**Status: PRE-REVIEW COMPLETE / HUMAN DISPOSITION AND PGP SIGNATURE PENDING.**

This is a read-only tooling/publication review, not a new kernel-checked
mathematical verification claim and not a SHWTY attestation. No bundle file was edited by
this review. The packet remains **DRAFT / HUMAN REVIEW REQUIRED / NOT SUBMITTED**.

## Independent checks performed

- Coordinator hash check with Python `hashlib`: **6/6 manifest entries match**
  the current working tree; no missing files.
- Independent read-only child `qv17-53-bundle-prereview` recomputed all six
  SHA-256 hashes and the finite arithmetic/list contents. It confirmed the
  P24/P25 finite lists and statement fidelity, with no `sorry`/`admit` tokens.
- Coordinator Git inspection:
  - `dff10b8d559a9d26923468e7519a10c1fddc529f` =
    `Q-V17-53: integrate proof-paper generator and P24/P25 drafts`;
  - its parent is exactly
    `82c048786a360610dfdf8d376a1f485e7661ae78` (`source_baseline`);
  - `git merge-base --is-ancestor 82c0487… dff10b8d…` returned 0.
- The child could not execute git, WSL, Lean, CI, or external web checks under
  its approval policy. Kernel/axiom/CI claims remain cited from the existing
  receipt and are not re-verified by this pre-review.

## Findings requiring disposition

### F1 — moderate: integration commit and generated metadata are not reconciled

The manifest records `source_baseline = 82c0487…`, while the bundle was
subsequently integrated by `dff10b8d…` and is now on later `main` history. The
JSONs contain `worktree_status.dirty: true` and
`file_head_status.matches_head: true`, describing the generation worktree, not
necessarily the current worktree. The coordinator observed a clean `main` tree
at `3a73ba8`; the child did not independently verify current dirtiness. The
receipt's session-scoped statements that
no commit was made are not explicitly reconciled with `dff10b8d`.

**Decision needed:** retain the historical generation baseline with an explicit
integration-commit/metadata-scope note, or regenerate the bundle and metadata
against the chosen integration commit using the reviewed generator. Do not
silently rewrite the generated JSONs.

### F2 — moderate: paper files lack their own DRAFT/NOT SUBMITTED labels

The four `.tex`/`.json` paper files do not contain `DRAFT`, `NOT SUBMITTED`, or
`HUMAN REVIEW`; those labels occur in the manifest and receipt. Receipt §6 can
therefore be read as implying labels that the papers themselves do not carry.

**Decision needed:** add the labels through the generator and regenerate, or
 explicitly narrow the receipt wording to say that labels are supplied only by
the enclosing manifest/receipt.

### F3 — minor: template/required-field gaps

- No stable ID in the `HCSMATH-YYYY-NNNN` scheme and no row in
  `PUBLICATION_INDEX.md` (the template requires the row at integration).
- Mathlib version/revision is not recorded even though the kernel checkout used
  prebuilt Mathlib oleans.
- Metadata uses `kernel_check: passed` rather than the template's verification
  status enum (`formally_verified`, `pending_verification`, etc.).

**Decision needed:** human stable-ID/index assignment at integration, and a
choice whether to record the Mathlib rev and map the metadata to the template
enum through the generator.

### F4 — minor: publication README is stale and schemas differ

`publication/README.md` says `manifest.json` does not exist yet, although
`publication/manifest.json` exists. The bundle uses a `files` map plus
`source_baseline`; `publication/manifest.json` also uses a `files` map but has
neither `source_baseline` nor `git_commit`. Neither follows the README's
`artifacts[]` schema.

**Decision needed:** update the general publication documentation or explicitly
scope the compact dry-run/bundle schema as a documented exception.

### F5 — minor: receipt §4 uses misleading present tense

The receipt says the current `.tex` files state `Axiom audit: NOT PERFORMED`;
the regenerated files instead contain the post-fix allowlist statement. The
addendum marks earlier sections historical, but §4 remains present-tense.

**Decision needed:** documentation-only correction to mark §4 explicitly as
historical or update the wording.

### F6 — minor: attribution/license naming is inconsistent

`LICENSE` names `Copyright (c) 2026 HCSMEDIA / TimFromHCS`; the papers use
`\author{TimFromHCS / HCSMath Research Engine}` and carry no separate license
notice. The receipt's license-date statement was not independently verified by
the child.

**Decision needed:** human confirmation of the attribution/copyright wording
and whether a license notice should be added to the paper drafts.

### F7 — minor: standalone papers omit open-conjecture/no-novelty context

The `.tex` files state single-file scope but do not themselves state that the
full Goldbach and twin-prime conjectures remain OPEN or that no novelty is
claimed. Those disclaimers occur in the Lean headers and receipt, but not in the
standalone papers.

**Decision needed:** add the disclaimers through the generator and regenerate,
or explicitly accept that the papers are only meaningful together with the
manifest/receipt.

## Verification boundary

The 6/6 hash check and the independent arithmetic review are positive, but they
do not resolve F1–F7. No Lean kernel, WSL build, CI run, PGP signature, human
review, external publication, prize submission, tag, or release was performed
by this pre-review. Q-V17-53 remains open pending the decisions above, the
required SHWTY PGP-signed report, and human review.
