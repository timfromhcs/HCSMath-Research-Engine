# GUI campaign-view spec: surfacing `attempts.jsonl` in the embedded UI

Date: 2026-12-15. Author: shwty (Helper, hypothesis/auditor role).
Assignment: signed Lead mega-backlog 7741101922, item 9 (spec only;
Lead builds). Base checked: `main` de333f4 (v0.6.1 prep); the three
source files below are byte-identical blobs at `main` 8002473
(v0.6.2 prep), re-verified before branching.
Files read at that base: `src/hcsmath/attempts.py`, `src/hcsmath/search.py`,
`src/hcsmath/ui.py`, `src/hcsmath/api.py`, `tests/test_attempts.py`.

This is a design note. It changes no code, no status, and no claim.
The one rule that governs everything below: **an attempt outcome is
measurement evidence, never proof evidence.** Only an exact proposition
accepted by the Lean kernel, with a clean axiom audit, is
`formally_verified`. A campaign view that blurs that line is worse than
no campaign view.

## 1. What exists today (verified at de333f4)

### 1.1 Record schema (`attempts.AttemptRecord`)

One JSON object per line, keys sorted on write:

| Field | Type | Values / meaning |
|---|---|---|
| `statement_hash` | string | SHA-256 hex of the full `theorem_cmd` text passed to `search.tactic_search` (see caveat 2.1) |
| `tactic` | string | Last tactic of the attempted path only (not the full path) |
| `outcome` | string | `closed` \| `goals` \| `error` \| `unknown` |
| `depth` | int | Length of the tactic path (1-based in search) |
| `source` | string | `ladder` \| `llm` \| `human` \| `z3` (default `ladder`) |

Not present today: timestamp, campaign/run id, goals-remaining count,
duration, error detail, toolchain or repo commit, statement title/text.
The view must render those as absent, never invent them.

### 1.2 Readers and aggregation

- `read_attempts(path)`: missing file returns `[]`; blank lines are
  skipped; every other line goes through `json.loads` — **one corrupt
  line raises and the whole read fails** (no per-line recovery).
- `summarize(path)`: returns `total`, `by_outcome`, `by_tactic`, and
  `close_rate_by_tactic` (closed / attempts per tactic, rounded to 4
  decimals). There is no per-statement aggregation yet.
- `search.tactic_search` appends records only when `attempt_log` is
  passed. Its result is always `status: pending_verification`,
  `formally_verified: false`, including when `outcome == "closed"`.

### 1.3 UI and API surface

- `ui.py`: one self-contained HTML page (no build step, no CDN, no
  external requests), sections Dashboard / Theorems / Statement check /
  Audit / Counter-prover, `esc()` HTML-escaping, `badge(status)` for
  theorem status, `aria-live` regions, WCAG 2.2 AA target stated in
  the module docstring.
- `api.py`: GET `/`, `/health`, `/theorems`; POST `/verify_statement`,
  `/audit_lean`, `/counterexample_search`, `/kernel_check`,
  `/axiom_audit`. **No route reads the attempt log**, and
  `_repl_search` does not pass `attempt_log`, so searches triggered
  through the API currently write no `attempts.jsonl` records at all.

## 2. Caveats the design must respect

1. **Hash identity is command-text identity.** `statement_hash` hashes
   the whole theorem command including its placeholder proof, so the
   same proposition with different formatting or placeholder hashes
   differently. Per-statement grouping is therefore "per exact command
   text", and the UI must label it that way (short hash + full hash on
   demand), not as a theorem identity. Joining to the theorem DB by
   proposition hash is a separate, later decision for Lead — the two
   hashes must not be silently equated.
2. **`closed` is a REPL outcome, not verification.** It means the REPL
   reported zero goals for that tactic path. Acceptance still requires
   writing the candidate into a file and passing kernel check + axiom
   audit. The word "success" in this view always means "closed in
   search", and the UI copy must say so wherever a rate is shown.
3. **Rates are measurements on logged data**, biased by ladder order,
   budget, depth cap, and which statements were attempted. No ranking
   or quality claim follows from them; small samples must look small
   (always show `closed/attempts` next to any percentage).
4. **Tactic strings are untrusted input** (especially `source: llm`).
   Every rendered field goes through `esc()`; no `innerHTML` with
   unescaped log content, ever.
5. **The log path is server configuration, not browser input.** The
   browser must never supply a filesystem path (path traversal /
   arbitrary-file read). Path comes from server config/env with a
   documented default; the API returns data, not file access.

## 3. Proposed API (Lead to build)

Read-only, additive, fail-closed:

- `GET /attempts/summary` → `summarize()` output plus:
  `by_source`, `by_depth`, `statements` (count of distinct
  `statement_hash`), `log_present` (bool), `corrupt_lines` (count,
  see 3.1), `generated_from` (record count actually read).
- `GET /attempts/statements?limit=50&offset=0` → per-statement rows:
  `statement_hash`, `attempts`, `closed`, `goals`, `error`, `unknown`,
  `close_rate`, `last_depth_max`, `sources` (counts), `tactics_tried`
  (distinct count). Sorted by attempts desc, then hash asc (stable,
  deterministic). `limit` clamped to 1..200.
- `GET /attempts/records?statement_hash=<hex>&limit=100&offset=0` →
  raw records for one statement, in file order (append order is the
  only chronology available until timestamps exist), with the same
  limit clamp. Unknown hash → empty list, not an error.
- All three: missing log file → HTTP 200 with `log_present: false`
  and zeroed aggregates (an empty campaign is a state, not a fault).
  Unreadable/corrupt beyond recovery → HTTP 200 with `corrupt_lines`
  count and aggregates over the readable prefix set (3.1), never a
  stack trace to the browser.

### 3.1 Corrupt-line handling (prerequisite fix)

`read_attempts` currently fails whole-file on one bad line. Before the
UI ships, Lead should add a tolerant reader for display paths:
skip-and-count unparseable lines, return `(records, corrupt_count)`,
keep the strict reader for tests/audits. The UI shows a warning badge
`! N corrupt lines skipped` whenever `corrupt_lines > 0`; silently
dropping data is not allowed, and neither is crashing the view.

### 3.2 Optional schema additions (separate Lead decision)

If Lead extends `AttemptRecord`, append-only and backward compatible
(old lines render missing fields as `—`):

- `timestamp_utc` (ISO 8601) — enables real history ordering and
  "last attempt" instead of file-order inference.
- `campaign_id` — groups one search run / hunt round.
- `goals_remaining` (int, `-1` unknown) — already computed in
  `search._outcome`, currently discarded for the log.
- `duration_ms`, `detail` (truncated error text, length-capped).
- `toolchain` / `repo_commit` — reproducibility of the measurement.

None of these are required for v1 of the view; the spec below works
with today's five fields.

## 4. Proposed UI section: "Campaign" (`#campaign`)

Placement: after Theorems, before Statement check; nav link added.
Same constraints as the rest of `ui.py`: self-contained, no external
assets, semantic landmarks, status never colour-only.

### 4.1 Summary strip

- Total attempts, distinct statements, distinct tactics.
- Outcome counts with outcome badges (4.4): closed / goals / error /
  unknown.
- Overall close rate as `closed/total (pct)` with the fixed caption:
  "Closed = REPL reported zero goals during search. Candidate only —
  not formally verified until kernel check + axiom audit pass."
- `log_present: false` → empty state: "No attempt log yet. Attempts
  are recorded when a search runs with an attempt log configured."
  plus, if Lead wires `_repl_search` to a log, one line saying so.
- Corrupt-line warning badge when applicable (3.1).

### 4.2 Per-statement table

Columns: Statement (short hash, full hash in `title`/expandable),
Attempts, Closed, Close rate (`closed/attempts` + pct), Errors,
Sources, Tactics tried, Max depth. Row action: "History" loads
4.3 for that hash. Client-side filter by hash substring; sorting by
attempts/close-rate with `aria-sort`. Pagination via limit/offset
("Showing X–Y of Z statements"), no infinite scroll.

### 4.3 Per-statement history

Ordered list/table of raw records in file order: index, tactic
(escaped, monospace), outcome badge, depth, source. If timestamps
land later (3.2), show them and sort by them, labelled as such.
Cap rendering at the API limit; "load more" fetches the next page.
A `closed` row may offer "candidate tactic" copy affordance, labelled
"unverified candidate — run kernel check + axiom audit".

### 4.4 Badges discipline (hard rules)

- Outcome badges are a **separate** vocabulary from theorem-status
  badges and must not reuse their labels or checkmark:
  - `closed` → info/neutral badge, text `closed (candidate, unverified)`;
    never `✓`, never `formally_verified`, never the `b-ok` green
    reserved for kernel evidence.
  - `goals` → neutral `goals remain`; `error` → warn `error`;
    `unknown` → warn `unknown`.
- Theorem-status badges (`formally_verified`, `pending_verification`,
  `conjecture`, `refuted`, `failed`) appear only where the API
  supplies an evidence-derived theorem status; the campaign view
  never derives one from attempts.
- Every badge carries text (not colour-only), consistent with the
  existing `badge()` pattern; unknown outcome strings render escaped
  as-is with a neutral badge (forward compatibility).
- Percentages always paired with raw counts; a 1/1 close rate must
  not visually outrank 90/100 (no "top tactic" trophy UI in v1).

### 4.5 States and limits

- Loading, empty (no log / zero records), corrupt-lines warning,
  API-unreachable (mirror the health badge pattern), and
  large-log behaviour (server aggregates; browser only ever receives
  one page of rows — never the whole JSONL).
- Refresh is explicit (button) plus initial load; no polling loop
  against the local API in v1.

## 5. Acceptance tests for the Lead implementation

Fixture-driven, no Lean required:

1. Missing log → summary zeros + `log_present: false`; UI empty state.
2. Known fixture (mixed outcomes/sources/depths, two statements):
   summary, per-statement rows, and close rates match hand-computed
   values exactly, including rounding.
3. Corrupt line in the middle → readable records still served,
   `corrupt_lines == 1`, warning badge rendered; strict reader
   behaviour unchanged.
4. XSS fixture: tactic string containing HTML/script markup renders
   escaped in history and tables.
5. Badge regression: no campaign-view markup contains
   `formally_verified` or a checkmark badge for `closed`; grep-level
   test like the existing UI assertions.
6. Limit clamping: `limit=0` and `limit=100000` are clamped;
   offset beyond end returns empty page with correct total.
7. Hash caveat: two records differing only in placeholder text group
   as two statements (documented behaviour, test pins it).
8. Path safety: no request parameter can change which file is read.

## 6. Rollout order suggested to Lead

1. Tolerant reader + `corrupt_lines` (3.1), tests first.
2. Aggregation helpers (per-statement/source/depth) in `attempts.py`,
   pure functions over records, unit-tested against fixtures.
3. API routes (section 3) with config-fixed log path.
4. UI section (section 4) + badge/escaping tests (section 5).
5. Optional, separately decided: wire `_repl_search` to append to the
   configured log; schema additions (3.2); theorem-DB join by a
   proposition-level hash.

## 7. Open decisions for Lead (signed)

- Default log path and config mechanism (env var name, repo-local
  default, or none until configured).
- Whether API-triggered search should write attempts by default.
- Schema additions in 3.2: which, if any, before the view ships.
- Whether per-statement rows should later join theorem titles, and
  by which hash, given caveat 2.1.

Helper note: no UI/API code was written for this item, per assignment
("Spec only, I build it"). Nothing here upgrades any claim; attempt
outcomes remain measurements, kernel evidence remains the only path
to `formally_verified`.

Made with love by HCSMEDIA and TimFromHCS.
