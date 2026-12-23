/-
  HCSMath.Erdos406G — finite base-3 checks for Erdős Problem #406,
  n = 1153 .. 1200 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-23)
  - Status of full conjecture: OPEN (2026-12-23).
  - Scope: exact finite classification for 1153 ≤ n ≤ 1200
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module; this partition keeps every peak low.
-/

import HCSMath.Erdos406F

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 1176 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1176 :
    ∀ n, n ≤ 1176 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1152
  · exact erdos406_le_1152 n h
  · have h1 : 1153 ≤ n := by omega
    match n with
    | 1153 => decide
    | 1154 => decide
    | 1155 => decide
    | 1156 => decide
    | 1157 => decide
    | 1158 => decide
    | 1159 => decide
    | 1160 => decide
    | 1161 => decide
    | 1162 => decide
    | 1163 => decide
    | 1164 => decide
    | 1165 => decide
    | 1166 => decide
    | 1167 => decide
    | 1168 => decide
    | 1169 => decide
    | 1170 => decide
    | 1171 => decide
    | 1172 => decide
    | 1173 => decide
    | 1174 => decide
    | 1175 => decide
    | 1176 => decide
    | _ + 1177 => exfalso; omega

/-- n ≤ 1200 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1200 :
    ∀ n, n ≤ 1200 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1176
  · exact erdos406_le_1176 n h
  · have h1 : 1177 ≤ n := by omega
    match n with
    | 1177 => decide
    | 1178 => decide
    | 1179 => decide
    | 1180 => decide
    | 1181 => decide
    | 1182 => decide
    | 1183 => decide
    | 1184 => decide
    | 1185 => decide
    | 1186 => decide
    | 1187 => decide
    | 1188 => decide
    | 1189 => decide
    | 1190 => decide
    | 1191 => decide
    | 1192 => decide
    | 1193 => decide
    | 1194 => decide
    | 1195 => decide
    | 1196 => decide
    | 1197 => decide
    | 1198 => decide
    | 1199 => decide
    | 1200 => decide
    | _ + 1201 => exfalso; omega

end HCSMath
