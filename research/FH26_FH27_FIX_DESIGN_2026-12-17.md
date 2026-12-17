# F-H26/F-H27 fix design — 2026-12-17 (analysis; no code shipped)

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

## Decision needed

Choose (a), (b), or (c) (or another approach). This is a design
decision (human/lead), not a safe autonomous change — consistent with
the F-H18 budget tension. Once chosen, implement + validate (suite 230,
g6/F-H16 exit3 recursion_limit preserved for (a); self_audit/sweep) and
push via G7. No code shipped this slice.