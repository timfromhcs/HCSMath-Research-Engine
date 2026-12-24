# Q-V17-53 — bundle disposition proposal (2026-12-24)

**Status: HUMAN DISPOSITION SELECTED (2026-12-24); implementation recorded in
`research/Q-V17-53_publication_receipt.md`.** The selected options were
receipt-only F1 baseline note, generator + regeneration for F3/F6/F7,
README + general-manifest correction for F4, and proposed stable IDs
`HCSMATH-2026-0013` / `HCSMATH-2026-0014` (index rows pending final
confirmation). The bundle remains **DRAFT / HUMAN REVIEW REQUIRED / NOT
SUBMITTED**.

Current `main` at the time of this proposal: `bbb52b91de12316db0a66bc89afa053823cdf2ff`.

## Already resolved — no further action

- **F2/F5:** receipt wording now scopes DRAFT/HUMAN REVIEW/NOT SUBMITTED labels
  to the enclosing manifest/receipt and marks pre-fix axiom wording as
  historical. See `research/Q-V17-53_documentation_followup.md`.
- **Audit §7 discrepancies 1–3:** already corrected by integration commit
  `1903c9b26803b65de8ef2856f2d57d80a7d5fb0c`; see
  `research/Q-V17-53_audit_discrepancy_disposition.md`.

## Remaining findings and recommended dispositions

### F1 — integration commit and generated metadata baseline

The bundle manifest records `source_baseline = 82c0487…`; the bundle was later
integrated by `dff10b8d…` and current `main` is newer. The JSON fields
`worktree_status.dirty` and `file_head_status.matches_head` describe the
generation worktree, not necessarily current `main`.

**Recommended disposition:** documentation-only receipt addendum retaining the
historical baseline and explicitly recording the integration commit and the
scope of those metadata fields. Do not rewrite generated JSONs silently.

**Human decision:** approve the receipt-only option, or choose regeneration
against a newly selected integration commit.

**Regeneration impact:** none for the receipt-only option; the receipt is not
hashed by the P24/P25 bundle manifest. Regeneration would require new paper
metadata and a new bundle manifest.

### F3 — stable ID/index, Mathlib revision, verification-status mapping

The papers have no `HCSMATH-YYYY-NNNN` stable ID or row in
`PUBLICATION_INDEX.md`. Mathlib revision is not recorded even though prebuilt
Mathlib oleans were used. Metadata uses `kernel_check: passed` rather than the
template verification-status enum.

**Recommended disposition:** human assigns stable IDs and index rows at
integration. A separate generator slice should record the pinned Mathlib rev
and emit a scoped template verification status (`formally_verified` only for
the exact kernel-checked finite propositions).

**Human decision:** stable IDs/index rows and whether to regenerate the bundle
with the extended generator.

**Regeneration impact:** generator + regression tests + four paper files +
bundle manifest; stable-ID/index assignment is a separate integration decision.

### F4 — publication README/schema and general manifest

`publication/README.md` says `manifest.json` does not exist yet and documents
an `artifacts[]` shape, while the actual general manifest uses a `files` map.
The README hash is recorded in `publication/manifest.json`.

**Recommended disposition:** update `publication/README.md` to document the
actual compact `files`-map schema and label the `artifacts[]` example as a
legacy/alternative shape only if still supported; then regenerate the general
manifest with the repository manifest tooling rather than hand-editing hashes.

**Human decision:** approve the schema/documentation correction and the required
general-manifest regeneration.

**Regeneration impact:** `publication/README.md` plus `publication/manifest.json`.
The P24/P25 bundle manifest is unaffected unless paper files also change.

### F6 — attribution/license naming

`LICENSE` names `Copyright (c) 2026 HCSMEDIA / TimFromHCS`; the papers use
`\author{TimFromHCS / HCSMath Research Engine}` and carry no separate license
notice.

**Recommended disposition:** human confirms the attribution/copyright wording;
if approved, add an MIT license notice through the generator and regenerate.

**Human decision:** attribution wording and whether standalone license notices
are required.

**Regeneration impact:** generator + paper files + bundle manifest if approved.

### F7 — standalone open-conjecture/no-novelty context

The standalone `.tex` files state single-file scope but do not themselves state
that full Goldbach and twin-prime conjectures remain OPEN or that no novelty is
claimed. Those disclaimers occur in Lean headers and the receipt.

**Recommended disposition:** add standalone DRAFT/NOT SUBMITTED labels and the
open-conjecture/no-novelty disclaimers through the generator and regenerate.
The alternative is to explicitly accept that the papers are meaningful only
together with the enclosing manifest/receipt.

**Human decision:** choose generator regeneration or enclosing-only labels.

**Regeneration impact:** generator + four paper files + bundle manifest.

## Suggested execution order after human approval

1. Assign stable IDs and `PUBLICATION_INDEX.md` rows at integration.
2. Implement the approved generator/documentation changes with regression tests.
3. Regenerate papers and affected manifests with repository tooling.
4. Re-run independent hash, kernel, axiom, and scope checks.
5. Obtain PGP signature and human review before any use; external publication
   still requires explicit approval under AGENTS.md rule 4.

## Boundaries

This proposal changes only research documentation. It does not authorize a
commit of generated artifacts, a tag, a release, a PyPI upload, a prize
submission, or any other external publication.
