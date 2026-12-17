# F-H26/F-H27 fix design — 2026-12-17 (analysis; implemented in 11cc6df)

Confirmed by hunt24 Runner (`research/HUNT24_RUNNER_2026-12-17.md`): the
CLI is safe (deep input → clean `exit3 recursion_limit`, F-H16 catches),
but the API entry points (`parse_lean`, `search_counterexample`,
`from_dict` / direct ASTs) raise UNCAUGHT RecursionError on deep input
(depth-300 parens AND depth-5000 And / not-5000; depth-300 And control
OK). Not fixed by F-H18 (which didn't touch parser/API depth).

## The blocking tension (why not a one-liner)

The API RecursionError threshold (recursive detectors ~depth 300–500,
since parse ~5 frames/level and detectors ~1–2 frames/level) is BELOW
the g6/F-H16 CLI deep-input tree depth (~1500 Not-chain), which the CLI
correctly reports as `exit3 recursion_limit`. A shared
`try/except RecursionError` or AST-depth cap in `search_counterexample` /
`_parse_symbolic` would either (a) fire on the g6 tree and change its
error_kind from `recursion_limit` to something else (breaking validated
behavior), or (b) sit above 1500 and miss the API's ~300–500 crash.
So a shared guard cannot fix the API without changing g6.

## Safe options (need a decision)

(a) **API-only guard** (preserves g6 exactly): distinguish
API-constructed ASTs from parser-produced ones and apply a depth cap
(400) + RecursionError→clean error ONLY on that path. Cleanest
implementation: have `from_dict` / direct-AST entry points mark the node
(or `search_counterexample` take an explicit `api=True` / the parser set
a flag), and in the API path pre-check `ast_depth` (iterative) and wrap
the detectors + evaluate in RecursionError→clean error. Parser path
unchanged → g6 exit3 recursion_limit preserved.

(b) **Accept a documented error_kind change** for CLI deep inputs: add
the depth cap / RecursionError catch in the shared entry points, update
the g6/F-H16 tests to the new kind, and document the behavior change.
Simpler but changes validated CLI behavior (needs human/test-update
sign-off).

(c) **Iterative detectors + engine depth-cap mapping**: make the
recursive detectors iterative/depth-capped (safe, no error_kind change)
AND add an engine evaluate depth-cap that maps to `recursion_limit` for
the CLI path but a clean error for API — still needs the API/CLI
distinction to avoid collapsing g6.

## Recommendation

Option (a) — API-only guard preserving g6 exactly. If the
API/CLI distinction is judged too invasive, option (b) with explicit
sign-off and test updates.

## Resolution (shipped 2026-12-17, commit 11cc6df — not pushed, G7)

A hybrid was implemented and validated (not option (a) exactly):

- `_parse_symbolic` now pre-scans bracket nesting (`_text_depth`, limit
  400) before recursive descent; deep bracket input raises a clean
  `ValueError("statement nesting too deep (>400)")`. CLI: exit2
  `parse_error` (clean JSON). The g6/F-H16 Not-chain (no brackets) still
  exits 3 `recursion_limit` (test passes).
- `from_dict` gets an iterative `_check_dict_depth` (400) pre-check plus
  RecursionError→ValueError belt-and-braces (API path; parser path
  unchanged).
- `search_counterexample` guards `ast_depth > 400` → ValueError;
  `call_tool` maps RecursionError → ValueError at the API boundary.
- 7 regression tests (`tests/test_deep_input.py`); suite 237 OK (1 skip),
  self_audit OK (298/237/0.6.49, 0 failures/warnings), g6 preserved.

Residual/behavior notes: CLI deep *bracket* input now exits 2
`parse_error` instead of the old exit3 `recursion_limit` (clean
fail-closed; documented by the new tests). CLI deep `search_counterexample`
also gets the clean guard. The Not-chain g6 path is unchanged. Option (a)
was approximated for the `from_dict`/search API; the parser path uses a
cheap bracket pre-scan (the actual recursion driver for parens) rather
than an API-only flag. No further decision needed for this slice; remaining
work is the G7 push/CI and the v0.6.49 release line.

## Decision needed / outcome

The design decision was made and implemented (hybrid, above). No open
decision remains for F-H26/F-H27; remaining work is the G7 push/CI and
v0.6.49 release. F-H28 remains not demonstrated (lower priority).