# README / MCP / Skill Best-Practices Research — 2026-12-30

- **Date:** 2026-12-30 (UTC). All web sources fetched 2026-12-30 ~16:13–16:40 UTC via `mcp_fetch` / `web_search` (second pass same day incorporated an additional official-source digest; third pass same day applied a freshness correction: release v3.18.1 published 2026-12-30T16:08:35Z, verified via GitHub API ~16:45 UTC).
- **Role:** README/MCP/Skill best-practices researcher for the HCS orchestration tree (scout/research branch).
- **Scope:** read-only research plus this one report file. No commit, no push, no publish, no other file edits.
- **Hard-rule compliance:** no invented proofs, citations, sources, dates, novelty, or prize claims. Every external claim below carries a source URL and fetch date. Local claims carry file:line evidence.
- **Labeling legend:**
  - **[VERIFIED FACT — REQUIREMENT]** — normative statement from a specification using RFC 2119 keywords (MUST/SHOULD/MAY) or an explicit "required" constraint.
  - **[VERIFIED FACT — GUIDANCE]** — recommendation/guidance from official docs (non-normative).
  - **[VERIFIED FACT]** — checked local repo/skill state with file:line evidence.
  - **[RECOMMENDATION]** — my interpretation/advice; not yet implemented, not a requirement.
- **Delivery:** this file is the report; it is handed to the orchestrator via the normal session final response (no direct agent-to-agent channel is used or claimed).

---

> **Line-reference corrections (2026-12-30):** L4, L5, L13 and the §3 row-1
> citation were already updated to the post-publication state by a helper
> edit at 17:25 UTC (see entries). The remaining stale references — L12's
> agent count (15 → 16 agents after the clonefix2 roster update) and its
> shifted `hcs-orchestration` SKILL.md line numbers — are corrected in this
> pass and marked [CORRECTED 2026-12-30].

## 1. Verified local state (repo + skills), 2026-12-30

| # | Fact | Evidence |
|---|------|----------|
| L1 | `VERSION` file contains `3.18.1` | `VERSION` (repo root) |
| L2 | `pyproject.toml` version matches | `pyproject.toml:7`: `version = "3.18.1"  # keep in sync with VERSION` |
| L3 | `web/data.json` version matches `VERSION` | `web/data.json:75`: `"version": "3.18.1"` — **in sync as of 2026-12-30** |
| L4 | README health table — published state (updated by helper 2026-12-30 17:25 UTC) | `README.md:46` now reads: "Latest published release | **v3.18.1** (2026-12-30T16:08:35Z, per GitHub release; GitHub tag `v3.18.1` -> `0ad9668` …); current version **v3.18.1** (`VERSION` == `pyproject.toml` == published release)". Matches GitHub API S12 (published 2026-12-30T16:08:35Z). Supersedes the earlier "publication pending / latest published v3.18.0" wording |
| L5 | README prose line — published state (updated by helper 2026-12-30 17:25 UTC) | `README.md:224` now reads: "Current release: **v3.18.1** — published 2026-12-30T16:08:35Z (tag `v3.18.1`, target commit `0ad9668`; 8 assets: wheel, sdist, EXE, installer, checksums, SBOMs — verified via `gh release view` 2026-12-30; source-digest verification exit 0 per releaser log). Latest published release = current version = **v3.18.1** (`VERSION` == `pyproject.toml`)." Supersedes the earlier "version prepared / publication pending / latest published remains v3.18.0" wording |
| L6 | README freshness gate exists and is CI-enforced | `scripts/check_readme_freshness.py` (docstring): badges = live recount; prose counts = live recount; `web/data.json` parses, `theorems_total`/`test_methods` = live recount, **`version` must equal `VERSION`**, honesty note present; honesty/disclaimer strings verbatim in README. Exit 0/1/2. Tests `tests/test_check_readme_freshness.py` include `test_WebDataVersionMismatchFails` and `test_RealRepoPasses`; CI runs `python -m unittest discover -s tests -v` (`.github/workflows/ci.yml:48,68`) |
| L7 | Claim-freshness gate exists | `scripts/check_freshness.py` (plan V12 gate G22): watched files need a date ≤ `--max-age-days` (default 14); table rows making factual statements need ISO dates; `--strict-rows` promotes undated rows to failures; fail-closed |
| L8 | Repo hard rules | `AGENTS.md` rules 1 (kernel-checked only), 2 (never invent), 3 (no `sorry`/`admit`), 4 (release only with green CI on exact commit + `release_gate.py` exit 0 + self_audit 0/0 + slice contract), 7 (honest status, no fake greens, blocked after ≤3 fix attempts), 8 (statement fidelity) |
| L9 | Release gate script | `scripts/release_gate.py` exists; README `README.md:64` documents `python scripts/release_gate.py --offline --require-contract` |
| L10 | Axiom sweep in CI | `.github/workflows/ci.yml:253`: `python ../scripts/axiom_sweep.py`; `lean/HCSMath/AxiomAudit.lean` checked at line 250 |
| L11 | `blood` skill is version-pinned | `C:/Users/hcsme/.vibe/skills/blood/.version` = `0.0.28`; `SKILL.md` states "The `v0.0.28` snapshot matches the syntax below"; has `references/{language,errors,traps,packages}.md`, `examples/`, generated `std.sig`/`pkg.sig`; contains a "Validierung gegen den Reference Compiler (Oracle-Pattern)" section (adopted 2026-12-30, P6) and a trap-vs-fail decision table |
| L12 | `hcs-orchestration` skill carries the hard rules | `C:/Users/hcsme/.vibe/skills/hcs-orchestration/SKILL.md` (edited 2026-12-30 17:21 UTC, roster update later same day): active masterplan **`AGENT_PLAN_V25.md`** (supersedes V24; 16-agent Tree-of-Waves, Branches A–E incl. clonefix2 under Branch B [CORRECTED 2026-12-30]); hard rules "Keine erfundenen Beweise, Zitate, Novelty- oder Prize-Claims; kernel-geprüfte exakte Aussagen nur über Lean" and "Alle Blood-Ergebnisse computational-only gelabelt" (skill lines 65–69 [CORRECTED — line shift]); Anchor-Regel (line 73); outcome vocabulary pass/check_pass/check_error/trap/fail/skip and trap ≠ fail rule (lines 74–75); **P8 Strict-Outscore-RSI** (line 80) [line refs CORRECTED 2026-12-30]: skill/playbook changes adopted only if they strictly out-score an unchanged incumbent copy on the same promotion world (tie/error/no-run → incumbent stays) |
| L13 | README mentions MCP surface | `README.md:121` (helper edit 2026-12-30 17:25 UTC): "CLI / Python API / MCP — Released (`v3.18.1`) — Stdlib-only base; 24 local tools on working tree". The earlier "Released (v3.18.0)" qualifier has been updated to v3.18.1 |

---

## 2. Web research findings (primary sources, all fetched 2026-12-30 UTC)

### 2.1 GitHub README best practices
Source: GitHub Docs, "About the repository README file"
https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes

- **[VERIFIED FACT — GUIDANCE]** A README typically includes: what the project does, why it is useful, how to get started, where to get help, who maintains/contributes.
- **[VERIFIED FACT — GUIDANCE]** GitHub auto-surfaces a README placed in `.github/`, root, or `docs/` (priority: `.github` → root → `docs`).
- **[VERIFIED FACT — REQUIREMENT]** Content beyond **500 KiB** is truncated in the rendered view (platform limit).
- **[VERIFIED FACT — GUIDANCE]** **Relative links** are recommended for intra-repo files; GitHub rewrites them per branch. Absolute links may break in clones.
- **[VERIFIED FACT — GUIDANCE]** "A README should only contain information necessary for developers to get started using and contributing to your project. Longer documentation is best suited for wikis."

### 2.2 Accessible README/status documentation
Source: GitHub Blog, "5 tips for making your GitHub profile page accessible" (2023-10-26)
https://github.blog/developer-skills/github/5-tips-for-making-your-github-profile-page-accessible/

- **[VERIFIED FACT — GUIDANCE]** Use **descriptive link text** (no "click here"); avoid duplicate link texts.
- **[VERIFIED FACT — GUIDANCE]** Add **alt text** to images (succinct, descriptive; include image text; "screenshot of …" is appropriate context).
- **[VERIFIED FACT — GUIDANCE]** Use a **proper heading hierarchy**; never skip levels (e.g. `##` → `####`).
- **[VERIFIED FACT — GUIDANCE]** Use **plain language**; structure lists with real Markdown list markup (`*`, `-`), not decorative characters.
- **[VERIFIED FACT — GUIDANCE]** Use **emoji thoughtfully**: screen readers read emoji names aloud; avoid runs of emoji.

### 2.3 MCP server specification, documentation & testing

**Current specification revision (Requirements):**
Sources:
- https://modelcontextprotocol.io/specification/2026-07-28
- GitHub source tree: https://github.com/modelcontextprotocol/modelcontextprotocol/tree/main/docs/specification/2026-07-28 (path existence verified 2026-12-30 via GitHub API `api.github.com/repos/modelcontextprotocol/modelcontextprotocol/contents/docs/specification/2026-07-28`; direct `/tree/` fetch is disallowed by GitHub robots.txt)

- **[VERIFIED FACT — REQUIREMENT]** The 2026-07-28 revision "defines the authoritative protocol requirements, based on the TypeScript schema in schema.ts". Normative keywords (MUST/SHOULD/MAY in all caps) are interpreted per BCP 14 / RFC 2119 / RFC 8174.
- **[VERIFIED FACT — REQUIREMENT]** Base protocol: JSON-RPC 2.0 messages; **stateless, self-contained requests**; per-request capability negotiation.
- **[VERIFIED FACT — REQUIREMENT]** Security & trust principles: user consent and control; data privacy (hosts must obtain explicit consent before exposing user data); tool safety — tool descriptions/annotations **should be considered untrusted unless obtained from a trusted server**; hosts must obtain explicit user consent before invoking any tool.
- **[VERIFIED FACT — REQUIREMENT]** Extensions (Tasks, Skills over MCP, MCP Apps, …) are **opt-in** and require explicit support from both client and server, negotiated through capabilities.

**Testing tooling (Guidance):**
Sources:
- https://modelcontextprotocol.io/docs/tools/inspector (current canonical inspector doc; same content as era-versioned URL)
- https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector and https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli.md
- https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging

- **[VERIFIED FACT — GUIDANCE]** The MCP Inspector (`@modelcontextprotocol/inspector`) is "the reference developer tool for testing and debugging MCP servers"; three clients behind one binary: Web, CLI (`--cli`, scriptable/machine-readable for CI), TUI. Requires Node.js 22.23.4+ / 24.22.1+ / 26.12.1+.
- **[VERIFIED FACT — GUIDANCE]** CI pattern: `npx @modelcontextprotocol/inspector --cli <server> --method tools/list` — each run connects, invokes one request, prints the result, exits; fits CI pipelines.
- **[VERIFIED FACT — GUIDANCE]** CI gates with distinct exit codes (CLI reference): `--strict` (with `tools/list`) exits **6** on error-severity tool-schema portability findings; `--verify` (with `skills/list`/`skills/get`) exits **7** on violation, **8** when read bounds stopped the check, **13** when no skills returned; `--require-digests` exits **9**; load thresholds exit **10**; usage errors exit **1**. Example gate: `mcp-inspector --cli <server> --method tools/list --strict > /dev/null`.
- **[VERIFIED FACT — GUIDANCE]** Debugging: Inspector first stop; **structured logs to stderr** (stdio) or **OpenTelemetry** (all transports); logging over the protocol (`notifications/message`) is **deprecated** as of `2026-07-28`.

*Requirements vs interpretation note:* the specification pages state protocol **requirements**; the Inspector/docs pages are **tooling guidance** for meeting them. Recommendations R7/R8 below are interpretation, not spec requirements.

### 2.4 SKILL.md authoring & testing
Sources:
- Agent Skills Open Standard specification: https://agentskills.io/specification and https://agentskills.io/specification.md (both variants fetched, identical content)
- Skill evaluation pattern: https://agentskills.io/skill-creation/evaluating-skills.md
- Validator repo: https://github.com/agentskills/agentskills/tree/main/skills-ref
- Mistral Vibe skills docs: https://docs.mistral.ai/vibe/code/cli/skills
- OpenCode skills docs: https://opencode.ai/docs/skills/

**Format requirements:**
- **[VERIFIED FACT — REQUIREMENT]** A skill is a directory with a required `SKILL.md` (YAML frontmatter + Markdown body); optional `scripts/`, `references/`, `assets/`.
- **[VERIFIED FACT — REQUIREMENT]** `name`: required, 1–64 chars, lowercase alphanumerics + hyphens only, no leading/trailing/consecutive hyphens, **must match the parent directory name**.
- **[VERIFIED FACT — REQUIREMENT]** `description`: required, 1–1024 chars, non-empty; should state what the skill does **and when to use it**.
- **[VERIFIED FACT — REQUIREMENT]** Optional fields: `license`, `compatibility` (≤500 chars), `metadata` (e.g. `version`), `allowed-tools` (experimental).

**Progressive disclosure & validation (Guidance):**
- **[VERIFIED FACT — GUIDANCE]** Metadata (~100 tokens) loaded at startup; SKILL.md body **< 5000 tokens recommended**; **keep SKILL.md under 500 lines**; heavy material goes to `references/` loaded on demand; keep file references one level deep.
- **[VERIFIED FACT — GUIDANCE]** Validation: `skills-ref validate ./my-skill` checks frontmatter validity and naming conventions.

**Eval-driven skill testing (Guidance, new):**
- **[VERIFIED FACT — GUIDANCE]** Store test cases in `evals/evals.json` inside the skill directory: each case has a realistic **prompt**, an **expected_output** description, and optional input **files**. Start with 2–3 cases; vary phrasing/formality; cover at least one edge case.
- **[VERIFIED FACT — GUIDANCE]** Run each case twice — **with the skill** and **without it** (or with a snapshot of the previous version as baseline). Workspace layout: `<skill>-workspace/iteration-N/<case>/with_skill/` and `without_skill/`, each with `outputs/`, `timing.json` (`total_tokens`, `duration_ms`), `grading.json`; aggregated `benchmark.json`.
- **[VERIFIED FACT — GUIDANCE]** Assertions are verifiable statements graded PASS/FAIL **with quoted evidence**; avoid vague ("output is good") or brittle (exact-phrase) assertions. Each run starts from a **clean context** (fresh subagent/session).

**Platform specifics (Guidance):**
- **[VERIFIED FACT — GUIDANCE]** Vibe follows the Agent Skills specification. Vibe-specific frontmatter: `user-invocable` (default true → slash command), `disable-model-invocation`, `allowed-tools` (**read but NOT enforced** — "a skill can call any tool the active agent allows").
- **[VERIFIED FACT — GUIDANCE]** Vibe discovery order: config `skill_paths` → project `./.vibe/skills/` or `./.agents/skills/` (trusted folders only) → user `~/.vibe/skills/` or `~/.agents/skills/`. `/skills` lists installed skills and shows **"Failed to load"** entries with file + reason; `/reload` picks up edits. Guidance: review skills before enabling if they can call write-capable tools; to limit what a skill can do, **restrict the agent's tools/permissions**.
- **[VERIFIED FACT — GUIDANCE]** OpenCode: skills in `.opencode/skills/<skill-id>/SKILL.md`; **ID derives from file path**; portable IDs should be unique lowercase kebab-case 1–64 chars matching `^[a-z0-9]+(-[a-z0-9]+)*$` aligned with the directory (V2 does not enforce); `metadata.opencode/autoinvoke: false` or `disable-model-invocation: true` hides from the model; documented source precedence; per-skill `allow`/`ask`/`deny` permissions; **MCP skills** via the `io.modelcontextprotocol/skills` extension appear as `<server>:<skill>` and every file is checked against the size and digest the server listed.

### 2.5 Versioning & documentation freshness
Source: Semantic Versioning 2.0.0, https://semver.org/

- **[VERIFIED FACT — REQUIREMENT]** Version format `MAJOR.MINOR.PATCH`; once a version is released its contents **MUST NOT be modified** — changes ship as a new version; pre-release labels (e.g. `-alpha.1`) possible. This supports the repo's single-source `VERSION` file + sync checks (L1–L3, L6).

---

## 3. Session lessons mapped to repo state (2026-12-30)

| Lesson | Status in repo | Evidence |
|---|---|---|
| README "Current release" must match `VERSION` | **README wording updated; prose-version gating still open.** `web/data.json` version sync is gated (L6), and `README.md:46`/`:224` now state published = v3.18.1 (helper edit 2026-12-30 17:25 UTC; GitHub API S12), but README prose version mentions are still only covered for badges/corpus counts — `scripts/check_readme_freshness.py` does not yet gate prose version strings | `scripts/check_readme_freshness.py` docstring (unchanged since 2026-12-26); `README.md:46`,`:224`; GitHub API S12 |
| `web/data.json` version must match `VERSION` | **Enforced in CI** via `check_readme_freshness.py` + `test_WebDataVersionMismatchFails`/`test_RealRepoPasses` in `unittest discover` | L6; `.github/workflows/ci.yml:48,68` |
| Release gates require green CI + slice contract | **Enforced by rule** (AGENTS.md rule 4) and tooling (`release_gate.py --require-contract`, README:64) | L8, L9 |
| Mathematical claims require Lean kernel evidence | **Enforced by rule + CI** (no `sorry`/`admit`, `#print axioms`, `axiom_sweep.py`) | L8 (rules 1–3), L10 |
| Blood outputs are computational-only | **Rule exists** in `hcs-orchestration` skill; `web/data.json` note already states "Not a Lean kernel verdict" | L12; `web/data.json:2` |
| No fake greens | **Rule exists** (AGENTS.md rule 7: honest status, blocked after ≤3 attempts); `check_freshness.py` makes staleness visible and fails closed | L7, L8 |

---

## 4. Prioritized recommendations [RECOMMENDATION]

Priority order: P0 = honesty/correctness (act first), P1 = README quality, P2 = MCP, P3 = skills, P4 = process. All items below are interpretation/advice, not spec requirements.

### P0 — honesty & version correctness

- **R1 (P0). Gate README prose version mentions (the wording update itself is already done).**
  - *Verified fact:* release v3.18.1 was published 2026-12-30T16:08:35Z, target commit `0ad9668d569bc5fe9d6825b484872b70d434b39a`, 8 assets (GitHub API, S12, fetched ~16:45 UTC; `verify_release.py --source-digest` exit 0 per user directive). The README wording update is already complete: `README.md:46`, `:121` and `:224` now state published = v3.18.1 (helper edit 2026-12-30 17:25 UTC) (L4, L5, L13).
  - *Recommendation (remaining gap only):* extend `scripts/check_readme_freshness.py` (unchanged since 2026-12-26) so any README prose version mention (e.g. `Current release: vX.Y.Z`, `current version vX.Y.Z`, `Released (vX.Y.Z)`) must (a) equal the `VERSION` file and (b) carry an explicit published/pending qualifier consistent with the GitHub release state. Add unit tests mirroring `test_WebDataVersionMismatchFails`.
  - *Validation:* `python scripts/check_readme_freshness.py` (exit 0) + `python -m unittest discover -s tests -p "test_check_readme_freshness.py" -v`.
- **R2 (P0). Keep `web/data.json` ↔ `VERSION` sync gate; extend the same pattern to other generated/status docs.**
  - *Verified fact:* the sync is already CI-enforced for `web/data.json` (L3, L6).
  - *Recommendation:* if `STATUS.md`, `VERIFIED_RESULTS.md`, or release notes carry version numbers, add them to the freshness/watchlist checks so a version bump cannot leave them stale silently.
- **R3 (P0). Label every Blood-derived number "computational-only".**
  - *Verified fact:* the rule exists in the `hcs-orchestration` skill (L12) and `web/data.json:2` carries the note.
  - *Recommendation:* enforce via the Anchor-Regel pattern in `check_readme_freshness.py`-style checks: any doc table citing Blood test/case counts must include the label and a source+command+date.
- **R4 (P0). No fake greens — keep status vocabulary enforced.**
  - *Verified fact:* AGENTS.md rule 7 and status vocabulary (`formally_verified`, `pending_verification`, `claimed / unverified`, `conjecture`, `blocked`, `unverified`) are defined in AGENTS.md "Conventions".
  - *Recommendation:* add a lint check that status docs use only this vocabulary and that every "done/verified" claim carries dated evidence (complements `check_freshness.py --strict-rows`).

### P1 — README quality (GitHub docs)

- **R5 (P1). Keep README getting-started-focused; use relative links; stay < 500 KiB.**
  - *Verified fact:* GitHub Docs guidance (2.1). The current README already uses relative links (e.g. `[AGENTS.md](AGENTS.md)` at README:71, Documentation section README:69–77) and dynamic shields.io badges for release/CI.
  - *Recommendation:* keep long-form material in `docs/` (already the pattern: `docs/REPRODUCIBILITY.md` etc., README:76).
- **R6 (P1). Accessibility pass on README.**
  - *Verified fact:* GitHub Blog guidance (2.2). Current README has alt text on badges and the cockpit screenshot (README:3–20) — good; headings use emoji prefixes (`## 🚀 Quick Start`, `## 📊 Repository health`, …).
  - *Recommendation:* reduce emoji in headings (screen readers read emoji names aloud); keep one logical heading hierarchy without skipped levels; keep link text descriptive (e.g. "Reproducibility guide" instead of "here").

### P2 — MCP server documentation/testing

- **R7 (P2). Document MCP testing with the official Inspector CLI, including a CI gate.**
  - *Verified fact:* Inspector CLI is the reference tool; `--strict` exits 6 on schema portability errors; structured stderr/OTel logging is the supported debug path; `notifications/message` logging is deprecated (2.3).
  - *Recommendation:* for the repo's "24 local tools" MCP surface (L13), add a docs section + CI step:
    ```bash
    npx @modelcontextprotocol/inspector --cli <mcp-server-cmd> --method tools/list --strict
    ```
    and document exit codes 1/6/7/8/9/10/13 from the CLI reference.
- **R8 (P2). Treat the 2026-07-28 specification as the requirements baseline for any MCP change.**
  - *Verified fact:* the spec defines stateless per-request operation, consent/privacy/tool-safety principles, and opt-in extension negotiation (2.3).
  - *Recommendation:* when changing the repo's MCP tools, check each change against the spec's MUST/SHOULD keywords and record the spec URL + date in the change note (Anchor-Regel style).

### P3 — SKILL.md authoring & testing

- **R9 (P3). Validate every skill with the open spec validator.**
  - *Verified fact:* `skills-ref validate ./my-skill` checks frontmatter + naming (2.4). Local check: `blood` and `hcs-orchestration` directory names match their frontmatter `name` fields (L11, L12) — compliant.
  - *Recommendation:* run `skills-ref validate` on each directory in `C:/Users/hcsme/.vibe/skills/` in CI or pre-release checks.
- **R10 (P3). Keep SKILL.md bodies small; use `references/`.**
  - *Verified fact:* spec guidance recommends SKILL.md < 500 lines / < 5000 tokens with on-demand `references/` (2.4). The `blood` skill already follows this (`references/{language,errors,traps,packages}.md`, generated `std.sig`/`pkg.sig`).
  - *Recommendation:* apply the same split to any SKILL.md approaching the limit.
- **R11 (P3). Version-pin skills and record the tested-against version.**
  - *Verified fact:* the `blood` skill pins `.version` = `0.0.28` and states the snapshot match in SKILL.md (L11); the spec supports `metadata.version`.
  - *Recommendation:* give every skill a `.version` file (or `metadata.version`) plus a "tested against" line, following the blood pattern.
- **R12 (P3). Use platform load-tests; don't rely on `allowed-tools`.**
  - *Verified fact:* Vibe shows "Failed to load" reasons via `/skills` and picks up edits via `/reload`; Vibe reads but does not enforce `allowed-tools` — restriction must come from agent tool/permission config (2.4, docs.mistral.ai). OpenCode enforces per-skill `allow`/`ask`/`deny` permissions and digest-checks MCP skill files (2.4, opencode.ai).
  - *Recommendation:* after editing any skill, run `/skills` in Vibe and confirm no "Failed to load" entries; configure permissions explicitly rather than trusting `allowed-tools`.
- **R13 (P3). Adopt eval-driven skill testing (with_skill vs without_skill baseline).**
  - *Verified fact:* the Agent Skills docs prescribe `evals/evals.json` test cases run with and without the skill (or against a snapshot of the previous version), with PASS/FAIL assertions backed by quoted evidence (2.4).
  - *Recommendation:* this maps directly onto the repo's existing **P8 Strict-Outscore-RSI** rule (L12: adopt skill changes only if they strictly out-score an unchanged incumbent copy; tie/error/no-run → incumbent stays). Concrete step: for each skill change proposal, snapshot the incumbent skill, define 2–3 eval cases in `evals/evals.json`, run both variants in clean contexts, and record `grading.json`/`benchmark.json` as the adoption evidence.

### P4 — process

- **R14 (P4). Keep the freshness gates green in CI.**
  - *Verified fact:* `check_readme_freshness.py` and `check_freshness.py` are exercised through `unittest discover` in CI (L6, L7); `check_freshness.py` defaults to 14-day max age and `--strict-rows`.
  - *Recommendation:* run `python scripts/check_freshness.py --strict-rows` explicitly in CI if it is not already a dedicated step, so staleness fails the build rather than only the unit tests.
- **R15 (P4). Follow semver for version bumps.**
  - *Verified fact:* semver 2.0.0 rules (2.5); repo already keeps `VERSION` == `pyproject.toml` (L1, L2).
  - *Recommendation:* bump `VERSION`, `pyproject.toml`, and `web/data.json` atomically in one commit; the existing gate will catch a miss.

---

## 5. Concrete validation commands (run from repo root `E:/HCSPlans/HCSMATH/HCSMath-Research-Engine`)

```bash
# Version sync: VERSION == pyproject == web/data.json
cat VERSION
grep -n '^version' pyproject.toml
python -c "import json; print(json.load(open('web/data.json'))['version'])"

# README/data freshness gate (badges, counts, data.json version == VERSION, honesty strings)
python scripts/check_readme_freshness.py            # exit 0 = fresh, 1 = drift, 2 = usage

# Claim freshness (dated claims, optional strict rows)
python scripts/check_freshness.py --strict-rows

# Repo self-audit + release gate
python scripts/self_audit.py
python scripts/release_gate.py --offline --require-contract

# Full local test suite (as CI runs it)
python -m unittest discover -s tests -v

# Skill validation (open Agent Skills spec; requires skills-ref tooling)
skills-ref validate C:/Users/hcsme/.vibe/skills/blood
skills-ref validate C:/Users/hcsme/.vibe/skills/hcs-orchestration

# Skill eval pattern (per agentskills.io/skill-creation/evaluating-skills.md):
# define cases in <skill>/evals/evals.json, then run each prompt with_skill and
# without_skill (or against a snapshot of the previous version) in clean contexts,
# recording outputs/, timing.json, grading.json per run.

# MCP server smoke test + CI gate (exit 6 on schema portability errors)
npx @modelcontextprotocol/inspector --cli <your-mcp-server-command> --method tools/list --strict

# Vibe skill load test (in Vibe CLI): /skills  then  /reload  after edits
```

---

## 6. Sources (all fetched 2026-12-30 UTC)

1. GitHub Docs — About the repository README file: https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes
2. GitHub Blog — 5 tips for making your GitHub profile page accessible (2023-10-26): https://github.blog/developer-skills/github/5-tips-for-making-your-github-profile-page-accessible/
3. Agent Skills Open Standard — Specification: https://agentskills.io/specification and https://agentskills.io/specification.md ; validator repo: https://github.com/agentskills/agentskills/tree/main/skills-ref
4. Agent Skills — Evaluating skill output quality (eval-driven testing): https://agentskills.io/skill-creation/evaluating-skills.md
5. Mistral Vibe docs — Skills: https://docs.mistral.ai/vibe/code/cli/skills
6. OpenCode docs — Skills: https://opencode.ai/docs/skills/
7. MCP specification, current revision 2026-07-28 (authoritative requirements): https://modelcontextprotocol.io/specification/2026-07-28 ; source tree https://github.com/modelcontextprotocol/modelcontextprotocol/tree/main/docs/specification/2026-07-28 (path verified via GitHub API 2026-12-30)
8. MCP docs — Inspector: https://modelcontextprotocol.io/docs/tools/inspector and https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector
9. MCP docs — Inspector CLI reference (methods, exit codes, CI gates): https://modelcontextprotocol.io/docs/2026-07-28/tools/inspector/cli.md
10. MCP docs — Debugging: https://modelcontextprotocol.io/docs/2026-07-28/tools/debugging
11. Semantic Versioning 2.0.0: https://semver.org/
12. GitHub API — release v3.18.1 (timfromhcs/HCSMath-Research-Engine): https://api.github.com/repos/timfromhcs/HCSMath-Research-Engine/releases/tags/v3.18.1 — fetched 2026-12-30 ~16:45 UTC; confirms `published_at` 2026-12-30T16:08:35Z, `target_commitish` 0ad9668d569bc5fe9d6825b484872b70d434b39a, 8 assets (wheel, sdist, HCSMath.exe, HCSMath-Setup.exe, 2 SBOMs, 2 SHA256SUMS). Human page: https://github.com/timfromhcs/HCSMath-Research-Engine/releases/tag/v3.18.1

Local evidence: repo files at `E:/HCSPlans/HCSMATH/HCSMath-Research-Engine/` (VERSION, pyproject.toml:7, web/data.json:2,75, README.md:46,64,121,224, AGENTS.md, scripts/check_readme_freshness.py, scripts/check_freshness.py, scripts/release_gate.py, .github/workflows/ci.yml:48,68,250,253, tests/test_check_readme_freshness.py) and skills at `C:/Users/hcsme/.vibe/skills/blood/` (SKILL.md, .version) and `C:/Users/hcsme/.vibe/skills/hcs-orchestration/SKILL.md`.

*End of report. Prepared 2026-12-30 UTC (second pass same day; third pass same day applied the v3.18.1 publication freshness correction, GitHub-API-verified). Recommendations R1–R15 are not yet implemented; no repository files were modified except this report. No commits or publishing performed.*
