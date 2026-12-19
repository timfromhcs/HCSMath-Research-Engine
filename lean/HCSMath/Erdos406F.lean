/-
  HCSMath.Erdos406F — finite base-3 checks for Erdős Problem #406,
  n = 1128 .. 1152 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-18)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope: exact finite classification for 1128 ≤ n ≤ 1152
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module (~14 GB for the whole range in one module,
    which exceeds the 16 GB CI runner); this partition keeps every peak low.
-/

import HCSMath.Erdos406E

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 1128 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1128 :
    ∀ n, n ≤ 1128 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1104
  · exact erdos406_le_1104 n h
  · have h1 : 1105 ≤ n := by omega
    match n with
    | 1105 => decide
    | 1106 => decide
    | 1107 => decide
    | 1108 => decide
    | 1109 => decide
    | 1110 => decide
    | 1111 => decide
    | 1112 => decide
    | 1113 => decide
    | 1114 => decide
    | 1115 => decide
    | 1116 => decide
    | 1117 => decide
    | 1118 => decide
    | 1119 => decide
    | 1120 => decide
    | 1121 => decide
    | 1122 => decide
    | 1123 => decide
    | 1124 => decide
    | 1125 => decide
    | 1126 => decide
    | 1127 => decide
    | 1128 => decide
    | _ + 1129 => exfalso; omega

/-- n ≤ 1152 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1152 :
    ∀ n, n ≤ 1152 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1128
  · exact erdos406_le_1128 n h
  · have h1 : 1129 ≤ n := by omega
    match n with
    | 1129 => decide
    | 1130 => decide
    | 1131 => decide
    | 1132 => decide
    | 1133 => decide
    | 1134 => decide
    | 1135 => decide
    | 1136 => decide
    | 1137 => decide
    | 1138 => decide
    | 1139 => decide
    | 1140 => decide
    | 1141 => decide
    | 1142 => decide
    | 1143 => decide
    | 1144 => decide
    | 1145 => decide
    | 1146 => decide
    | 1147 => decide
    | 1148 => decide
    | 1149 => decide
    | 1150 => decide
    | 1151 => decide
    | 1152 => decide
    | _ + 1153 => exfalso; omega

end HCSMath
