# RE-AUDIT16 — Lead dispositions (2026-12-17)

Source: Helper re-audit round 16 report, issue #1 comment 7793213831
(signed, VALIDSIG verified). Base ca47411 (v0.6.42). Static audit;
findings are not proofs.

## Held (verified by Helper, Lead concurs)
Freeze v5 pin recomputed exactly (a1453ca8...85b, 298 unique keys,
v4 subset byte-identical +97/−0); A14-2 terminator fail-closed;
A14-3 core trust boundary; A14-4 fidelity gate; A14-5 reader core;
A14-6 AST equality.

## Residuals fixed this slice
- A16-1: freeze scan records ValueError as audit failure (no crash);
  duplicate frozen keys and non-hex hashes are explicit failures.
- A16-2: source_url requires netloc; date_checked must be ISO date;
  non-string proposition_text tolerated as unparsed (no AttributeError
  crash); SorryDB line excludes bool; store_in_db None-contract and
  provenance location documented in docstring (recorded decision).
- A16-3: bounded-search "closed" outcomes now carry
  `bounded_refutation:` detail prefix; campaign note distinguishes
  REPL zero-goals from bounded-closed. Outcome name kept (contract
  across hunt/pipeline/search, A4-1 design), semantics labelled.
- A16-4: tolerant reader survives invalid UTF-8 (one corrupt log);
  negative depth is corrupt; append_attempts validates field types.
- A16-5: targeted semantics tests added (Divides-by-zero corner
  cases, truncated Nat subtraction). Generator depth≤2 retained and
  documented as subset-only.

A16-1 note accepted: post-v5 additions unpinned until next explicit
extension (documented freeze rule).

Made with love by HCSMEDIA and TimFromHCS.
