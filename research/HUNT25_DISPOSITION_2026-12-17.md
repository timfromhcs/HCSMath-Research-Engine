# HUNT25 disposition (Q-H2) — 2026-12-17

Helper hunt25 (claim `7796859323`, done `7796966222`, base
`605b06b` v0.6.52/301/237), full report
`research/HUNT25_HELPER_2026-12-17.md` (helper-local, uncommitted).
Local only, no push/tag/release (G7). Nothing here is a proof;
`formally_verified=false`; no prize/v1/v2 claim.

## Findings

- **F-H29 candidate — breadth/node-count uncapped; uncharged pre-scans
  dominate.** Only depth > 400 is capped. Balanced And (leaves 1=1),
  bound 5: depth 18 (~524,287 nodes) 4.406 s → `evaluation_limit`
  checked=1; depth 19 (~1,048,575) 8.470 s. Phase depth 18:
  `ast_depth` 0.550 s + `free_variables` 0.323 s + 5 detectors 3.210 s
  (all uncharged, before budget) vs evaluate budget-abort 0.270 s. The
  500k work budget does not bound total work. Fix proposal (lead
  decision): iterative node-count cap alongside the depth cap in
  `search_counterexample` / `from_dict`/`_check_dict_depth`, or charge
  detector traversals to the budget.
- **F-H28 retest — DEMONSTRATED (mild).** Sum 0..2000 (hi-lo > 1000
  triggers scan), body `Or(0=0, balanced Or-tree depth d of 1=2)`,
  short-circuit evaluate cheap, scan full+uncharged, under ForAll bound
  20: d=0 0.059 s, d=12 ~8k nodes 0.335 s, d=14 ~32k nodes 1.078 s.
  Same root family as F-H29; a node-count cap or charging
  `_contains_expensive` closes both. Mild at these sizes; linear in body
  nodes × outer repeats.
- **F-H30 candidate — semantic negation via Eq(Prop, Nat): UNWARNED
  spurious counterexample.** `from_dict`/`search_counterexample` accept
  type-confused ASTs (no Prop/Nat position check; bool==int coercion).
  `Eq(ForAll(y, y<=10), 0)` bound 10 → `counterexample_found {}`
  checked=1, no warning (true Nat semantics: forall false, Eq-to-0 true;
  bounded forall manufactures spurious witness; Eq is not syntactic
  Not/Implies-left, so F-H9/F-H10 miss it). `Eq(Sum(...,Exists(y,y=100)),
  0)` and `Eq(Exists(y,y=100), 0)` → spurious pass; F-H8 warning present
  but direction wording mismatches the pass artefact. Controls
  `Not(ForAll)` / `Exists` warned correctly. `to_lean` raises TypeError
  on the Prop argument, so the CLI pipeline is unreachable; exposure is
  direct API/`from_dict` search/evaluate. Fix proposal (lead decision):
  type-check AST positions in `from_dict`/search entry (Expr vs Stmt),
  reject Prop in Eq/Le/Lt/Divides/BinOp/Sum-body/Prime positions; and/or
  treat Eq/Le against 0 as polarity flip in detectors (weaker).
- **F-H26/F-H27 regression clean:** parens-1000 / from_dict depth-5000 /
  search And-depth-5000 → clean ValueError nesting > 400; no
  RecursionError.

## Gates / state

- Hunt CLI control ok (`∀ n, n+1=n`, bound 5 → counterexample n=0,
  fidelity_ok=true, formally_verified=false).
- Base self_audit 301/237/0.6.52 ok; sorry/admit grep clean; Lean not
  re-run locally (no `.lake`); main CI AutoRelease 49987765039 success.
- **v0.6.53 prep `c9a7a33`** (local, not pushed; includes `3e87f1c`/
  `522cf89`, VERSION 0.6.53): clean worktree self_audit **302/237/0.6.53**
  (287 files), no sorry/admit. Tag/push pending (G7).
- Q-H1 patch `7796798372` (helper) awaiting apply/merge; my F2/F3
  doc-sync `1968f12` is already in `3e87f1c`/`c9a7a33` (ancestry OK), so
  the patch may be redundant/additional — lead to confirm.
- A18 `6287f05` still deferred (v0.6.54 per commit message).

## Decisions needed (lead, not shipped)

1. F-H29/F-H28: node-count cap (iterative, alongside depth) vs charging
   detector/pre-scan traversals — design + validation + G7.
2. F-H30: AST position type-check (Expr vs Stmt, reject Prop in
   operator positions) vs Eq/Le-vs-0 polarity flip — design + validation
   + G7.
3. Confirm whether Q-H1 patch `7796798372` is needed given `1968f12`.

No push/tag/release/publish by the Lead; G7.