# Q-V17-24 — statement records (2026-12-23)

These are agent-formulated elementary natural-number lemmas, not claims from an
external paper. No primary literature source was used and no novelty is claimed.
The verbatim Lean commands below were fixed before writing `Wave16.lean`; the
hash is SHA-256 of the UTF-8 command string shown on the same row. Translation
choices: `Nat` is used for natural numbers, `/` and `%` are Lean natural-number
division and remainder, and `Nat.gcd` is the natural-number gcd. The statements
are general exact propositions, not bounded searches or prize-problem claims.

| Declaration | Verbatim Lean command | SHA-256 |
|---|---|---|
| `HCSMath.wave16_add_swap_middle` | `theorem wave16_add_swap_middle (a b c : Nat) : a + b + c = a + c + b` | `8633f954926aee76b4a6981b14fd3306bfdd1860c1e4c2fcaa6705e97516597a` |
| `HCSMath.wave16_mul_add_one` | `theorem wave16_mul_add_one (a b : Nat) : a * (b + 1) = a * b + a` | `3c4dae60b77bd5d47d78ad9b97452ad45c263d9f0606952f83ae214a635461bc` |
| `HCSMath.wave16_mod_add_div` | `theorem wave16_mod_add_div (a b : Nat) : a % b + b * (a / b) = a` | `ccd81a789a7581c5366d7517c2c055418154fd7fd3056c14bf781c8f8e2d81fc` |
| `HCSMath.wave16_gcd_mul_right` | `theorem wave16_gcd_mul_right (a b c : Nat) : Nat.gcd (a * c) (b * c) = Nat.gcd a b * c` | `67ef5aa7d6dd8953b0881d1c3843d5a3f9a46fc0c1bc5621f58d24a93281143e` |
| `HCSMath.wave16_pow_succ` | `theorem wave16_pow_succ (a n : Nat) : a ^ (n + 1) = a ^ n * a` | `af07f38fa34dfad8c2ec26a8dce39989dfa9239769ebaf6dcf7f5791bacc8625` |

Source/date checked: agent formulation, 2026-12-23 (UTC); local Lean core API
checked with the pinned `leanprover/lean4:v4.36.0` toolchain on the same date.
No external URL is applicable because these are not literature claims. The
statements were checked against the existing corpus by declaration/name and by
statement-text search; no exact duplicate was found.
