# README & Release Best Practices — 2026-12-30 (HCS V26 masterplan research)

- **Report file:** `research/README_RELEASE_BEST_PRACTICES_2026-12-30.md` (filename per tasking). Research session spanned 2026-12-30 – 2026-12-31 UTC (the session crossed midnight UTC); each source below carries its own access date.
- **Role:** README/MCP/Skill best-practices researcher for the HCS orchestration tree.
- **Scope:** read-only research plus this one report file. No commit, no push, no tag, no release, no other file edits.
- **Hard-rule compliance:** this report makes **no claims about solved mathematics** and **no claims about frontier-benchmark competitiveness**. Every external claim carries a source URL and access date (UTC); local claims carry file evidence with check timestamp. Labels: **[VERIFIED FACT — REQUIREMENT]** (normative spec language), **[VERIFIED FACT — GUIDANCE]** (official-docs guidance), **[VERIFIED FACT]** (local repo state), **[RECOMMENDATION]** (advice, not yet implemented).

---

## 1. Primary sources (all URLs accessed as noted, UTC)

| # | Source | Accessed (UTC) | Establishes |
|---|--------|----------------|-------------|
| S1 | Semantic Versioning 2.0.0 — https://semver.org/ | 2026-12-30 | Version format `MAJOR.MINOR.PATCH`; released versions MUST NOT be modified; pre-release labels |
| S2 | Conventional Commits 1.0.0 — https://www.conventionalcommits.org/en/v1.0.0/ | 2026-12-31 | Commit message format `<type>[scope][!]: <description>`; `feat`→MINOR, `fix`→PATCH, `BREAKING CHANGE`/`!`→MAJOR; other types (e.g. `docs:`) allowed with no implicit SemVer effect |
| S3 | Keep a Changelog 1.1.0 — https://keepachangelog.com/en/1.1.0/ | 2026-12-31 | `CHANGELOG.md` conventions: curated per-version list, `Unreleased` section, groups Added/Changed/Deprecated/Removed/Fixed/Security, ISO dates, latest first, linkable versions, state whether you follow SemVer; commit-log diffs are a bad changelog |
| S4 | GitHub Docs — About the repository README file — https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes | 2026-12-30 | README should cover getting started only; longer docs belong in wikis/`docs/`; README auto-surfaced from `.github/`, root, or `docs/`; >500 KiB truncated; relative links recommended |
| S5 | GitHub Docs — Managing releases in a repository — https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository | 2026-12-31 | Releases bundle tags + notes + binary assets; draft-first recommended (esp. with immutable releases); "Generate release notes"; pre-release flag; latest label assigned by semantic versioning; `gh release create` |
| S6 | GitHub Docs — Immutable releases — https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases | 2026-12-31 | Immutable releases lock tag and assets after publication; automatically generate a **release attestation** (cryptographically verifiable record of tag, commit SHA, assets); recommended workflow: create draft → attach all assets → publish |
| S7 | GitHub Docs — Exporting an SBOM — https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/export-dependencies-as-sbom | 2026-12-31 | SBOM export from the dependency graph in industry-standard SPDX format; inventories dependencies (versions, identifiers, licenses, transitive paths) |
| S8 | SLSA specification v1.2 — https://slsa.dev/spec/v1.2/ | 2026-12-31 | Supply-chain security levels; **Provenance and Verification Summary (VSA) attestation formats are recommended** (not required); build/source tracks |
| S9 | GitHub Blog — 5 tips for making your GitHub profile page accessible — https://github.blog/developer-skills/github/5-tips-for-making-your-github-profile-page-accessible/ | 2026-12-30 | Accessible README guidance: descriptive links, image alt text, no skipped heading levels, plain language, real list markup, thoughtful emoji use |

---

## 2. Topic-by-topic best practices fitted to this repository

### 2.1 Clear project status and open-problem policy
- **[VERIFIED FACT — GUIDANCE]** (S4) A README should tell visitors what the project does, why it is useful, how to get started, where to get help, and who maintains it.
- **[VERIFIED FACT]** This repo keeps status in `README.md` ("Repository health" table), `STATUS.md`, `OPEN_PROBLEMS.md`, `VERIFIED_RESULTS.md`, and defines an honest status vocabulary in `AGENTS.md` ("Conventions": `formally_verified`, `pending_verification`, `claimed / unverified`, `conjecture`, `blocked`, `unverified`; rule 7: honest status, no fake greens). Checked 2026-12-31T09:50Z.
- **[RECOMMENDATION]** Keep a short "Status" block at the top of the README that states, in the repo's vocabulary: current published version, CI state, and a pointer to `OPEN_PROBLEMS.md`/`STATUS.md`. Every status claim in docs should carry a date (the repo's `scripts/check_freshness.py` already enforces dated claims — see §4).

### 2.2 No benchmark-competitiveness claims
- **[VERIFIED FACT]** `AGENTS.md` rule 2: "Never invent proofs, citations, sources, dates, prize terms, or novelty… A claim found in a secondary source is `claimed / unverified` until a primary source confirms it." Rule 7 forbids fake greens. (Local, checked 2026-12-31T09:50Z.)
- **[RECOMMENDATION]** Add an explicit README/release-notes policy line: no performance, benchmark, or competitiveness claims unless each number carries a primary source, method, and UTC date; otherwise label `unverified`. Keep such claims out of `CHANGELOG.md` and GitHub release notes (S3: changelogs are "for humans" and should be a consistent single source of truth). This report itself makes no such claims.

### 2.3 Readable longer README structure
- **[VERIFIED FACT — GUIDANCE]** (S4) README should contain only getting-started information; longer documentation belongs in `docs/`/wikis. GitHub auto-surfaces README from `.github/`, root, or `docs/`; content beyond 500 KiB is truncated; use relative links for intra-repo files.
- **[VERIFIED FACT — GUIDANCE]** (S9) Accessibility: descriptive link text, alt text on images, no skipped heading levels, plain language, real list markup, limited emoji.
- **[VERIFIED FACT]** This repo already follows the split: README links to `docs/REPRODUCIBILITY.md`, `docs/SPEC8_PYPI_CHECKLIST.md`, `docs/PYPI_RELEASE.md`, `AGENTS.md`, plan files, `STATUS.md` (README "Documentation" section, lines 69–77, checked 2026-12-31T09:50Z).
- **[RECOMMENDATION]** Keep the README as the getting-started + status front door; move long-form material (research logs, plan history) into `docs/` and link relatively. Run an accessibility pass (S9) when restructuring.

### 2.4 Semantic versioning
- **[VERIFIED FACT — REQUIREMENT]** (S1) Version numbers MUST be `X.Y.Z` non-negative integers without leading zeroes; once a version is released its contents MUST NOT be modified — changes ship as a new version; pre-release labels (e.g. `-alpha.1`) are allowed and have lower precedence than the normal version.
- **[VERIFIED FACT]** This repo uses a single source of truth: `VERSION` file = `pyproject.toml` version = `web/data.json` version = `3.18.1`, with CI-enforced sync (`scripts/check_readme_freshness.py`, `tests/test_check_readme_freshness.py`; checked 2026-12-31T09:50Z). `CHANGELOG.md` header states the release-line policy (v0.1.0 foundation → v1.0.0 only after Mathlib CI green plus stable corpus).
- **[RECOMMENDATION]** Keep the atomic bump of `VERSION` + `pyproject.toml` + `web/data.json` in one commit; use pre-release labels while CI/verification is pending (consistent with the repo's existing CHANGELOG policy).

### 2.5 Conventional commits
- **[VERIFIED FACT — REQUIREMENT]** (S2) Commits MUST be prefixed with a type, optional scope, optional `!`, and a colon; `feat` MUST be used for new features, `fix` for bug fixes; breaking changes MUST be marked with `!` or a `BREAKING CHANGE:` footer. Types other than `feat`/`fix` (e.g. `docs:`, `ci:`, `chore:`) MAY be used and have **no implicit SemVer effect** unless they include a breaking change.
- **[VERIFIED FACT — REQUIREMENT]** (S2) The convention "dovetails with SemVer": `fix` correlates with PATCH, `feat` with MINOR, breaking changes with MAJOR.
- **[RECOMMENDATION]** Adopt Conventional Commits for repo history so release automation can derive changelog entries and version bumps mechanically. In particular, documentation-only changes should use the `docs:` type (see §2.10).

### 2.6 Changelog
- **[VERIFIED FACT — GUIDANCE]** (S3) Use a `CHANGELOG.md` with an `Unreleased` section at top; group entries under Added/Changed/Deprecated/Removed/Fixed/Security; latest version first; ISO dates (`YYYY-MM-DD`); versions and sections linkable; state whether you follow SemVer. "Commit log diffs" make a bad changelog — entries should describe noteworthy differences, not raw commit noise.
- **[VERIFIED FACT]** This repo already has `CHANGELOG.md` with a release-line policy header and per-version entries (e.g. `## v3.18.1 - 2026-12-30`; checked 2026-12-31T09:50Z).
- **[RECOMMENDATION]** Keep `CHANGELOG.md` as the curated human changelog with an `Unreleased` section; at release time, move `Unreleased` entries into the new version section (S3). Do not auto-fill it with raw commit diffs.

### 2.7 GitHub releases
- **[VERIFIED FACT — GUIDANCE]** (S5) Releases bundle a git tag, release notes, and binary assets; **draft-first** is recommended (mandatory before immutability, see S6); "Generate release notes" can auto-draft notes; a pre-release flag marks unstable releases; the "latest" label is assigned based on semantic versioning; `gh release create TAG` works from CLI.
- **[VERIFIED FACT]** This repo has release automation: `.github/workflows/release.yml`, `auto-release.yml`, `scripts/auto_release.py` (dry-run by default; release only when `VERSION` has no existing tag and CI is green — per `CHANGELOG.md` header), `scripts/release_gate.py`, `scripts/verify_release.py` (checked 2026-12-31T09:50Z). Release v3.18.1 was published 2026-12-30T16:08:35Z with 8 assets (GitHub API, verified 2026-12-30).
- **[RECOMMENDATION]** Keep the draft → attach all assets → publish flow for every release; use the pre-release flag while gates are pending; let the latest label follow SemVer rather than manual selection.

### 2.8 CI gates
- **[VERIFIED FACT]** This repo enforces gates in CI (`.github/workflows/ci.yml`): `python -m unittest discover -s tests -v` (includes `test_self_audit.py`, `test_check_readme_freshness.py`, `test_check_freshness.py`), `scripts/check_change.py`, `check_errors.py`, `dark_pattern_scan.py`, `lease_audit.py`, `validate_workflows.py`, `axiom_sweep.py`, toolchain-pin checks; release additionally requires `scripts/release_gate.py` exit 0 + slice contract (AGENTS.md rule 4). Checked 2026-12-31T09:50Z.
- **[RECOMMENDATION]** Keep release gated on green CI on the exact release commit plus the offline release gate; never publish over a red gate (repo rule 4). Document the gate commands in the README "Verify locally" section (already present) and keep them running in CI.

### 2.9 Provenance / SBOM / attestations (where appropriate)
- **[VERIFIED FACT — REQUIREMENT/GUIDANCE]** (S8) SLSA v1.2 defines supply-chain security levels; **Provenance and VSA attestation formats are recommended** (not required) by the specification.
- **[VERIFIED FACT — GUIDANCE]** (S6) GitHub **immutable releases** lock the tag and assets after publication and automatically generate a **release attestation** — a cryptographically verifiable record of the release tag, commit SHA, and assets. Recommended workflow: create draft → attach all assets → publish.
- **[VERIFIED FACT — GUIDANCE]** (S7) GitHub can export an SBOM from the dependency graph in SPDX format (dependency inventory: versions, package identifiers, licenses, transitive paths).
- **[VERIFIED FACT]** This repo already produces release provenance artifacts: `scripts/make_sbom.py`, `scripts/checksums.py`, `scripts/verify_release.py`, and README documents SLSA attestations among release assets (checked 2026-12-31T09:50Z).
- **[RECOMMENDATION]** Where appropriate for this repo: keep producing SBOMs + checksums + attestations with each release (existing scripts), verify them with `verify_release.py` before publish, and consider enabling GitHub immutable releases so each release gets a release attestation (S6). Treat SLSA provenance as recommended hardening, not a blocker for documentation-only changes.

### 2.10 Documentation-only checkpoint behavior
- **[VERIFIED FACT — REQUIREMENT]** (S2) The `docs:` commit type MAY be used and has **no implicit SemVer effect** (unless it carries a breaking change).
- **[VERIFIED FACT — GUIDANCE]** (S3) A changelog should not be a raw commit-log diff; documentation-only changes are exactly the "noise" that does not belong in release notes.
- **[VERIFIED FACT]** This repo already supports safe docs-only checkpoints: `scripts/check_readme_freshness.py` (README/data freshness gate, exit 0/1/2) and `scripts/check_freshness.py` (dated-claim freshness, fail-closed) run in CI via `unittest discover` (checked 2026-12-31T09:50Z).
- **[RECOMMENDATION]** Define a documentation-only checkpoint as: `docs:`-type commit(s) touching README/docs/CHANGELOG only, with the freshness gates green and **no version bump and no release**. Version bumps and releases happen only through the SemVer + CI-gate path (§2.4, §2.8).

---

## 3. Prioritized recommendations [RECOMMENDATION]

1. **R1 (high).** Adopt Conventional Commits (`type(scope)!: description`) repo-wide so changelog/release automation can derive entries and SemVer bumps mechanically (S2).
2. **R2 (high).** Keep `CHANGELOG.md` curated with an `Unreleased` section and ISO-dated, grouped entries; never auto-generate it from raw commit diffs (S3). Repo already has the file — align its format to S3.
3. **R3 (high).** Keep releases draft-first: attach all assets (wheel, sdist, EXE, installer, checksums, SBOMs, attestations) to the draft, verify with `scripts/verify_release.py`, then publish; use pre-release flag while gates are pending (S5, S6). Consider enabling GitHub immutable releases to get automatic release attestations (S6).
4. **R4 (high).** Keep the CI gate set green on the exact release commit plus `release_gate.py` before any tag/release (repo rule 4; §2.8 local evidence).
5. **R5 (medium).** Add an explicit README/release-notes honesty policy: no benchmark-competitiveness or novelty claims without primary source + method + UTC date, else label `unverified` (repo rules 2/7; §2.2).
6. **R6 (medium).** Keep README as getting-started + status front door with relative links into `docs/`; apply the accessibility checklist when editing (S4, S9).
7. **R7 (medium).** Maintain the atomic version bump (`VERSION` + `pyproject.toml` + `web/data.json`) under SemVer, using pre-release labels while verification is pending (S1; §2.4).
8. **R8 (medium).** Continue producing SBOM + checksums + SLSA-style attestations per release with the existing scripts; treat provenance as recommended hardening per SLSA v1.2 (S7, S8).
9. **R9 (low).** Formalize "documentation-only checkpoint" as `docs:` commits with freshness gates green and no version bump/release (S2, S3; §2.10).

---

## 4. Local evidence (read-only, checked 2026-12-31T09:50:39Z)

- `VERSION` = `3.18.1`; `pyproject.toml:7` = `version = "3.18.1"`; `web/data.json:75` = `"version": "3.18.1"`.
- `CHANGELOG.md` exists with release-line policy header and `## v3.18.1 - 2026-12-30` entry.
- `scripts/`: `auto_release.py`, `checksums.py`, `make_sbom.py`, `release_gate.py`, `verify_release.py`, `check_readme_freshness.py`, `check_freshness.py`, `self_audit.py`.
- `.github/workflows/`: `ci.yml`, `release.yml`, `auto-release.yml`, `packaging.yml`, `pages.yml`, `pypi-release.yml`, `lean-4371-spike.yml`.
- `AGENTS.md` rules 2, 4, 7 and "Conventions" status vocabulary (hard rules unchanged by the 2026-12-30 V25 masterplan edit).
- Release v3.18.1 published 2026-12-30T16:08:35Z, target `0ad9668d569bc5fe9d6825b484872b70d434b39a`, 8 assets (GitHub API `api.github.com/repos/timfromhcs/HCSMath-Research-Engine/releases/tags/v3.18.1`, accessed 2026-12-30 UTC).

---

## 5. Sources (URLs + access dates, UTC)

1. https://semver.org/ — Semantic Versioning 2.0.0 — accessed 2026-12-30
2. https://www.conventionalcommits.org/en/v1.0.0/ — Conventional Commits 1.0.0 — accessed 2026-12-31
3. https://keepachangelog.com/en/1.1.0/ — Keep a Changelog 1.1.0 — accessed 2026-12-31
4. https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes — GitHub Docs: About the repository README file — accessed 2026-12-30
5. https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository — GitHub Docs: Managing releases in a repository — accessed 2026-12-31
6. https://docs.github.com/en/code-security/concepts/supply-chain-security/immutable-releases — GitHub Docs: Immutable releases — accessed 2026-12-31
7. https://docs.github.com/en/code-security/how-tos/secure-your-supply-chain/establish-provenance-and-integrity/export-dependencies-as-sbom — GitHub Docs: Exporting an SBOM — accessed 2026-12-31
8. https://slsa.dev/spec/v1.2/ — SLSA specification v1.2 — accessed 2026-12-31
9. https://github.blog/developer-skills/github/5-tips-for-making-your-github-profile-page-accessible/ — GitHub Blog: accessible README tips (2023-10-26) — accessed 2026-12-30
10. https://api.github.com/repos/timfromhcs/HCSMath-Research-Engine/releases/tags/v3.18.1 — GitHub API release v3.18.1 — accessed 2026-12-30

*End of report. Prepared for the HCS V26 masterplan research slice. This report makes no claims about solved mathematics and no claims about frontier-benchmark competitiveness. Recommendations R1–R9 are not yet implemented; no repository files were modified except this report. No commit, push, tag, or release performed.*
