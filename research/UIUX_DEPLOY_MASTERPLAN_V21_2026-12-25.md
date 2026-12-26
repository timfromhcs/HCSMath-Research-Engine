# UIUX_DEPLOY_MASTERPLAN_V21-style implementation plan — Secure SOTA look & feel, dual deploy, README (2026-12-25)

> Naming: this is the Wave-1 implementation plan under active masterplan
> `AGENT_PLAN_V20.md` (queue extension Q-V20-13..19, §9). It does not
> supersede V20. Author-ordered 2026-12-25 after 10 web-research rounds
> (recorded in §2 with sources/dates). Better-Design protocol applied:
> existing screens keep their own design tokens (no catalog install);
> UI principle "accessibility" and UX principle "navigation" loaded
> 2026-12-25 and reflected in §5–§6.

## 0. Executive summary

HCSMath already has the hard parts: zero-build static HTML/JS + Pyodide,
offline embedded cockpit (`src/hcsmath/ui.py`), WCAG-oriented tests,
smoke/DOM gates, a Vercel config with an enforcing CSP, and SHA-pinned
release workflows. What is missing is (1) a **complete security-header
set** on the deploy host, (2) a **second deploy channel** (GitHub Pages)
so the demo is never single-host-vendor-locked, (3) a **token-based
visual system** (semantic tokens, light+dark, GOV.UK-grade spacing/type
discipline) replacing ad-hoc per-page CSS, (4) **2026-standard
navigation** (collapsible sidebar + Cmd+K command palette) in the tool
explorer, and (5) a README rebuilt to the 2026 inverted-pyramid standard
(hook → visual proof → ≤3-command quickstart → limits/non-goals).

Hard constraints that every wave must preserve (non-negotiable):
- **Zero build step, zero framework migration.** Plain HTML/CSS/JS +
  Pyodide WASM stays; no React/Vite/Tailwind adoption (supply-chain and
  offline-reproducibility wins outweigh ecosystem fashion).
- **Offline cockpit invariant:** `ui.py` makes zero external requests;
  any redesign applies there first, web demo second.
- **Static = public:** nothing secret may ever enter `web/`; deploy
  artifacts are built from the repo tree only.
- **WCAG 2.2 AA floor** (EN 301 549 v4.1.1 direction, §2.7): contrast
  ≥4.5:1 text / ≥3:1 UI, visible focus, ≥24px targets (44px preferred),
  keyboard-first, `prefers-reduced-motion` honoured, no colour-only
  meaning, aria-live status regions.
- **Deterministic gates:** `node web/check_dom.mjs`, `node web/smoke.mjs`,
  `tests/test_ui.py`, `tests/test_wcag_audit.py` (if present), axe check
  where runnable, `self_audit.py` 0/0 — a wave is done only when these
  are green at the exact commit.

## 1. Current-state audit (measured in-repo, 2026-12-25)

| Surface | State | Gap vs 2026 SOTA |
|---|---|---|
| `web/vercel.json` | `framework:null`, no build, CSP enforced (self + jsDelivr, wasm-unsafe-eval, unsafe-inline), nosniff, no-referrer | No HSTS, COOP, CORP, Permissions-Policy; cache rules implicit; CSP still allows `'unsafe-inline'` scripts (hash migration pending) |
| Deploy channels | Vercel config committed; **no GitHub Pages workflow**; live Vercel deploy human-gated (not done) | Single-host dependency; no Pages fallback; base-path issues untested |
| `web/index.html`/`observatory.html` | Hand-written CSS per page; Pyodide from jsDelivr CDN | No shared token file; light-only design assumptions; inline styles/scripts block CSP tightening |
| `src/hcsmath/ui.py` cockpit | Offline HTML string, WCAG work done in waves (skip-link, targets, aria-live) | Visual language diverges from web demo; no dark mode; tool explorer is a flat select |
| README.md | Badges (tests/decls), platform matrix, build snippets | No hero visual, no `<picture>` light/dark, quickstart not in ≤3-command verified form, limits section thin |
| Tool explorer | Select dropdown (21 browser tools) | No Cmd+K, no grouping/recents, no keyboard-first navigation (Linear/Vercel 2026 baseline) |
| Accessibility | test_ui/test_wcag suites; axe-era checks from V17 Wave C | Contrast tokens ad-hoc; reduced-motion only partial; focus ring token not centralized |

## 2. Research rounds 1–10 (primary sources, checked 2026-12-25)

1. **Vercel static + security headers** (vercel.com/docs, 2026-12-16):
   CSP via header on HTML; test with `Content-Security-Policy-Report-Only`
   before enforcing; avoid `'unsafe-inline'`/`'unsafe-eval'` (hashes for
   fixed inline scripts); Cache-Control: immutable only for hashed
   assets, `max-age=0, s-maxage` pattern for HTML; production checklist
   demands CSP + Deployment Protection.
2. **GitHub Pages via Actions** (docs.github.com): `configure-pages` →
   `upload-pages-artifact` → `deploy-pages` with `pages: write` +
   `id-token: write`, `github-pages` environment; **no custom headers**
   (no CSP/HSTS/Cache-Control — meta-tag CSP covers only some
   directives) and fixed `max-age=600` caching; base-path trap for
   project sites (custom domain or `base_path` from configure-pages).
3. **README 2026 guide** (pushpen.dev 2026-06-25; quilldown/playbook):
   inverted pyramid — one-sentence hook, ≤5 verifiable badges, hero
   visual with `<picture>` light/dark + real alt text, ≤3-command
   quickstart verified on a clean machine, usage table, **limits &
   non-goals section** (highest trust/line), license last. Claims must
   name the command that re-verifies them.
4. **GOV.UK Design System + Service Manual** (design-system.service.gov.uk):
   WCAG 2.2 AA minimum; typography defines spacing (one uni-directional
   margin scale); semantic HTML/landmarks, labels on every field,
   focus states, touch targets, progressive enhancement, test with
   keyboard + assistive tech per feature.
5. **USWDS 3.0** (designsystem.digital.gov): discrete design-token
   scales (7 measure tokens etc.) instead of arbitrary values;
   principles: real user needs, earn trust, embrace accessibility,
   continuity; incremental adoption model (principles → guidance → code).
6. **Enterprise design systems compared** (Dec 2026 teardowns):
   semantic tokens named by role (`--background`, `--foreground`,
   `--ring` in shadcn/ui; Carbon `$background`/`$text-primary`);
   theme switched **once at root** (class/data-attribute/provider);
   Carbon best for dense tables/forms, Fluent 2 calm enterprise,
   Material 3 friendly/spacious; Primer (GitHub) MIT, dense dev-tool UI.
7. **Accessibility law 2026** (AccessibleEU 2026-09-07; EAA enforcement
   trackers): EN 301 549 **v4.1.1 (Sep 2026) adopts WCAG 2.2**; legal
   reference remains v3.2.1 (WCAG 2.1 AA) until OJ citation (expected
   2027-01-22 per ETSI schedule) — target WCAG 2.2 AA now; overlays do
   not count as fixes; manual + automated testing required.
8. **shadcn/ui token model** (ui.shadcn.com/docs/theming): semantic CSS
   custom properties in `:root`/`.dark` (`--background`, `--card`,
   `--primary`, `--muted-foreground`, `--border`, `--ring`, `--chart-*`);
   dark = flip class on root; contrast must be re-checked per token pair
   (4.5:1 body, 3:1 large/UI). Base UI became shadcn default Jul 2026;
   Radix primitives carry ARIA/keyboard behaviour (our zero-build
   constraint: copy the *token pattern*, not the React stack).
9. **Dashboard SOTA 2026** (Linear/Vercel/Stripe teardowns, Dec 2026):
   hideable/resizable sidebar (Vercel Feb 2026 redesign), **Cmd+K as
   primary navigation** (context-scoped, frecency-ranked, fuzzy with
   highlight), quiet chrome + one accent, theme from a few tokens,
   dense rows with progressive disclosure ("quiet first, dense when
   digging"), consistent status language (icon+text, never colour-only).
10. **2027 interface direction + platform capabilities** (multiple
    Dec-2026 surveys): OKLCH colour, native view transitions,
    scroll-driven animation **with reduced-motion brake**, popover API,
    `:has()` parent styling, container queries, dark-mode-by-default
    tooling, performance as visible feature; Pyodide-in-Worker is the
    documented pattern (pyodide.org v314.0.8); WebGPU needs
    `navigator.gpu` feature-detect + CPU fallback; `SharedArrayBuffer`
    needs COOP `same-origin` + COEP `require-corp` (Dec-2026 matrix:
    only COOP+COEP works across Chrome 158/Firefox 159/Safari 27.2).

## 3. Target architecture

### 3.1 Deploy: dual-channel static (same `web/` source)
- **Primary: Vercel** (project root = `web/`, framework preset Other,
  no build/install commands — already in `vercel.json`). Production
  deploy stays **human-gated** (Tim explicitly enables + approves;
  G40). Preview deployments per branch are acceptable once enabled.
- **Fallback: GitHub Pages** via Actions artifact workflow (§7 Wave 1):
  `configure-pages` (base_path aware) → upload `web/` → deploy-pages.
  Enablement (Settings → Pages → Source: GitHub Actions) is a human
  click; workflow lands first, disabled-by-absence until then.
- Both channels serve the **identical artifact tree**; parity check =
  `web/smoke.mjs` + header-diff script results recorded per release.
- Base-path discipline: all internal refs relative (`./`, `data.json`),
  never root-absolute — required for project-site subpath serving.

### 3.2 Security headers matrix (target, per host capability)
| Header | Vercel (Wave 1) | GitHub Pages | Cockpit (local) |
|---|---|---|---|
| CSP (enforced) | tighten in Wave 3 (hashes, drop `'unsafe-inline'`) | meta-tag equivalent only | n/a (local string, escaped output already) |
| HSTS `max-age=63072000; includeSubDomains` | ✅ Wave 1 | host-provided | n/a |
| COOP `same-origin` | ✅ Wave 1 | not settable | n/a |
| CORP `same-origin` | ✅ Wave 1 | not settable | n/a |
| COEP `require-corp` | **Wave 4 only** (with Worker/SAB need; breaks non-CORP CDN embeds — audit jsDelivr CORP first) | not settable | n/a |
| Permissions-Policy `camera=(), microphone=(), geolocation=()` | ✅ Wave 1 | not settable | n/a |
| X-Content-Type-Options, Referrer-Policy | already present | host/meta | n/a |
| Cache-Control | HTML `max-age=0, s-maxage=86400`; `py/` modules short TTL (unhashed names — never `immutable`) | fixed 600 (host) | n/a |

### 3.3 Design tokens (single source, copied pattern not framework)
New `web/tokens.css` (and mirrored inline `:root` in `ui.py` cockpit):
semantic tokens only — `--background`, `--foreground`, `--card`,
`--card-foreground`, `--primary`, `--primary-foreground`, `--muted`,
`--muted-foreground`, `--accent`, `--border`, `--input`, `--ring`,
`--success`, `--warning`, `--danger`, `--chart-1..3` — with `.dark`
re-pointing under `@media (prefers-color-scheme: dark)` **and**
`[data-theme="dark"]` (user override wins). Rules:
- No component hardcodes hex outside tokens.css (lint via grep gate).
- Text pairs verified ≥4.5:1, UI boundaries ≥3:1 (axe + manual pairs).
- Disabled = muted tokens, never raw `opacity` on text.
- Spacing: GOV.UK-style uni-directional scale (4/8/12/16/24/32/48),
  typography-defined margins; type scale 14/16/18/20/24/32 with
  line-height 1.5 body; system font stack first (offline!), optional
  `@font-face` self-hosted only if added later — **no Google Fonts**
  (offline + privacy + CSP).
- Radius: one scale (6/10/16px); motion: 120–200ms ease-out for
  hover/focus only, `@media (prefers-reduced-motion: reduce)` disables
  all non-essential animation; native view transitions behind
  `document.startViewTransition?.()` progressive check.

### 3.4 Navigation & interaction (Linear/Vercel 2026 pattern, zero-build)
- **Collapsible sidebar** in cockpit + web demo: full (icon+label) ↔
  rail (icon+tooltip), keyboard `[` toggle, persisted in
  `localStorage` (web) / session only (cockpit, no storage guarantee).
- **Cmd+K palette**: modal dialog (native `<dialog>` + Popover API
  where supported, ARIA combobox/listbox pattern), fuzzy match with
  `<mark>` highlight, frecency (localStorage counts), context-scoped
  ordering, Esc returns focus to invoker, `aria-activedescendant`.
  Every palette action mirrors a visible button (no hidden-only paths —
  accessibility gate: visible without searching).
- Status language: icon + text + colour triple-coded (✓/!/✕ shapes
  via inline SVG, never emoji-only, never colour-only).
- Tool explorer grouped by domain (CAS / linalg / numtheory / evidence /
  diagnostics) with section headers, replacing flat select.

### 3.5 README target structure (2026 inverted pyramid)
1. H1 + one-sentence hook (what/who/different) — exists, sharpen.
2. Badge row ≤5, each verifiable (CI, version=latest release, license,
   tests count from G42, Lean decls) — prune vanity.
3. Hero visual: cockpit/demo screenshot in `<picture>` light/dark with
   descriptive alt text + adjacent terminal text block (a11y).
4. Quickstart ≤3 commands, each with expected output, verified clean.
5. Platform matrix (existing, keep) + tool table (24 tools).
6. **Limits & non-goals** (new section): what HCSMath does NOT do
   (benchmarks, prize solving, external publishing) — trust anchor.
7. Docs map, roadmap pointer (V20), contributing, security, license.

## 4. Waves (each = one slice, contract + gates, no big-bang rewrite)

### Wave 1 — Deploy hardening (this slice)
`web/vercel.json` headers (HSTS/COOP/CORP/Permissions-Policy), new
`.github/workflows/pages.yml` (SHA-pinned configure/upload/deploy-pages,
`web/` artifact, paths-filtered), this plan file, STATUS/V20-queue link.
Acceptance: YAML parses, pins are full SHAs, self_audit 0/0, smoke/DOM
green, no behavior change to pages. Human follow-ups recorded:
enable Pages source, enable Vercel project (both G40).

### Wave 2 — Token foundation
`web/tokens.css` + cockpit `:root` mirror; refactor `web/index.html`,
`web/observatory.html`, `ui.py` styles to tokens; light/dark via
media query + `data-theme` toggle (persisted); focus-ring token
everywhere; disabled-via-token. Acceptance: axe/manual contrast pairs
recorded, `test_ui`/`test_wcag_audit` green, visual-diff screenshots
(light+dark) attached to receipt, zero hardcoded hex outside tokens
(grep gate evidence).

### Wave 3 — CSP tightening
Remove `'unsafe-inline'` (script/style hashes or externalize inline
assets to hashed files), Report-Only soak on preview, then enforce.
Acceptance: CSP report-only clean over full smoke flow, then enforced;
fallback documented if a directive must stay (recorded exception).
**Status 2026-12-26 (branch `codex/v21-wave3-csp`):** inline code
externalized (`fallback.js`, `observatory.css`), CSP in `vercel.json`
tightened to `script-src 'self' https://cdn.jsdelivr.net
'wasm-unsafe-eval'` + `style-src 'self'`, guarded by
`tests/test_csp_tightening.py` + updated `web/check_dom.mjs`; smoke and
DOM checks green locally. Human-gated remainder: preview header check +
Report-Only soak before enforcing on the live Vercel project (G40).

### Wave 4 — Worker + COEP (with Q-V20-6)
Pyodide into Web Worker (message bridge to `readonly_tools.py`
dispatch), then evaluate COEP `require-corp` + SAB only if a measured
need exists (parallel compute); jsDelivr CORP audit first.
Acceptance: main-thread never blocked during tool runs (smoke timing),
fallback path tested with Worker disabled.
**Status 2026-12-26 (branch `codex/v20-6-pyodide-worker`, stacked on
WebGPU/Wave 3):** `web/pyodide_worker.js` module worker + worker-preferred
`demo.js` with unchanged main-thread fallback; `check_dom.mjs` FakeWorker
bridge simulation and `tests/test_pyodide_worker.py` green. COEP/SAB
remain deferred (no measured need); live browser worker timing not
measured locally.

### Wave 5 — Navigation upgrade
Sidebar collapse + Cmd+K palette + grouped tool explorer in both
surfaces (cockpit first). Acceptance: full keyboard-only path test,
focus-return tests, palette a11y pattern checks, smoke green.
**Status 2026-12-26 (branch `codex/v20-17-navigation`, stacked on
Worker/WebGPU/Wave 3):** cockpit (`ui.py`) and web demo (`index.html`,
`demo.js`, `demo.css`) ship the collapsible sidebar (visible button +
keyboard `[`), the Cmd/Ctrl+K palette (`<dialog>` + ARIA
combobox/listbox + `aria-activedescendant`, fuzzy `<mark>` filter,
frecency, focus return, visible mirror button) and the grouped tool
explorer (`<optgroup>` by domain). check_dom simulates palette
open/filter/Escape and nav toggle; `tests/test_navigation_upgrade.py`
locks the pattern. Real-browser keyboard walkthrough still to run.

### Wave 6 — README rebuild + hero visual
Screenshot pipeline (headless render of cockpit/demo at fixed
viewport, light+dark `<picture>`, optimized <200KB), structure per
§3.5, quickstart verified from clean checkout, limits section.
Acceptance: README renders (markdown lint), counts G42-consistent,
links checked, alt texts present.
**Status 2026-12-26 (branch `codex/v20-18-readme-hero`, stacked on Wave
5):** `scripts/make_readme_hero.py` renders the real cockpit headless
(light+dark JPEG, 67/66 KB < 200 KB), README gains the `<picture>` hero
with `prefers-color-scheme` dark source + alt text and a "Limits &
non-goals" section; plan/release pointers updated (V20 / v3.1.0);
`tests/test_readme_hero.py` green. Clean-checkout quickstart rerun and
markdown-link lint remain open.

### Wave 7 — WebGPU probe (Q-V20-7, optional last)
`navigator.gpu` detect → tiny WGSL matmul demo panel, CPU fallback
labelled honestly; never gates anything. Acceptance: fallback test in
GPU-less headless browser, no perf claims without measured numbers.
**Status 2026-12-26 (branch `codex/v20-7-webgpu-probe`, stacked on Wave
3):** `web/webgpu_probe.js` + probe section in `index.html` (status
badge, run button, JSON output, honest "not a proof; no performance
claim" note); CPU-fallback path exercised by `web/check_dom.mjs` in the
DOM shim; `tests/test_webgpu_probe.py` static gates. Live GPU path is
feature-detected but was not exercised locally (no browser/GPU).

## 5. Accessibility acceptance checklist (every wave, GOV.UK/USWDS-derived)
- [ ] Keyboard-only completion of every flow; visible focus always.
- [ ] Contrast pairs measured (text 4.5:1 / large+UI 3:1) per surface.
- [ ] Targets ≥24px (44px primary actions), separated risky neighbours.
- [ ] aria-live for async results; status never colour-only.
- [ ] Reduced-motion honoured; zoom 400% reflow without loss.
- [ ] Heading/landmark order logical in DOM; labels on all fields.
- [ ] Automated axe run recorded (violations = 0 critical/serious).

## 6. Security checklist (every wave)
- [ ] No secrets/new endpoints in static tree; `web/` contains only
      public artifacts (diff reviewed).
- [ ] Headers per §3.2 matrix verified by curl on preview (Vercel) /
      recorded as host-limitation (Pages).
- [ ] New workflows: least-privilege `permissions:`, full-SHA pins,
      `persist-credentials: false`, no PR-triggered deploy jobs.
- [ ] CSP changes soak in Report-Only before enforcing (Wave 3).
- [ ] Package supply chain unchanged: stdlib-only, no new npm deps.

## 7. Risks & non-goals
- COEP can break CDN subresources without CORP → Wave 4 gate, not Wave 1.
- GitHub Pages cannot set headers → Vercel remains the hardened primary;
  Pages is availability fallback, security parity is explicitly partial.
- No framework/build migration under any wave (offline + reproducibility).
- No live-deploy claims until human enables + URL verified (G35/G40).
- Screenshot hero must not stale-date: regenerate per release (link to
  release receipt) or drop the claim.

## 8. Sources (checked 2026-12-25)
Vercel docs: security-headers/CSP, production checklist, cache-control
(2026-12-16). GitHub Docs: Pages custom workflows + custom domains.
README guides: pushpen.dev (2026-06-25), quilldown template, readme-
playbook (alyekypo). GOV.UK Design System + Service Manual (WCAG 2.2).
USWDS designsystem.digital.gov (principles/tokens/components).
Design-system teardowns Dec 2026 (modeinspect, ingotui, lawrencebros).
AccessibleEU EN 301 549 v4.1.1 news (2026-09-07) + EAA enforcement
trackers (Oct–Dec 2026). shadcn/ui theming docs (ui.shadcn.com);
Radix accessibility overview. Dashboard teardowns: thekitbase
(2026-12-04, Linear/Vercel/Stripe), tekural (2026-06-02), Vercel
changelog 2026-02-26. Trends: inspireca (2026-12-23), cuelore
(2026-12-24), setproduct (2026-12-24) — directional only, labelled.
Pyodide webworker docs (v314.0.8); COOP/COEP browser matrix Dec 2026
(devinside.cloud — secondary). In-repo: web/vercel.json, ui.py,
README.md, docs/AGENT_CHECKS.md, Q-V20 queue (AGENT_PLAN_V20.md).

## 9. Queue extension (under V20)
Q-V20-13 Wave 1 deploy hardening (this slice) · Q-V20-14 tokens ·
Q-V20-15 CSP tightening · Q-V20-16 Worker/COEP (≡Q-V20-6) ·
Q-V20-17 navigation/Cmd+K · Q-V20-18 README rebuild · Q-V20-19 WebGPU
probe (≡Q-V20-7). Human-gated: Vercel project enable, Pages source
enable, any custom domain/DNS — per G40, tracked not assumed.
