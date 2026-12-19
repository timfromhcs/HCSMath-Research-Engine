/-
  HCSMath.Erdos406E — finite base-3 checks for Erdős Problem #406,
  n = 1008 .. 1104 (capacity split, see research/ERDOS406_MEMORY_2026-12-18.md).

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V11):
  - Source: https://erdosproblems.com/406 (checked 2026-12-18)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope: exact finite classification for 1008 ≤ n ≤ 1104
    (0, 2, 8 only). Erdős #406 is NOT solved here.
  - Split reason: retained elaboration memory grows with the sum of the
    exponents checked per module (~14 GB for the whole range in one module,
    which exceeds the 16 GB CI runner); this partition keeps every peak low.
-/

import HCSMath.Erdos406D

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- n ≤ 1008 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1008 :
    ∀ n, n ≤ 1008 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 984
  · exact erdos406_le_984 n h
  · have h1 : 985 ≤ n := by omega
    match n with
    | 985 => decide
    | 986 => decide
    | 987 => decide
    | 988 => decide
    | 989 => decide
    | 990 => decide
    | 991 => decide
    | 992 => decide
    | 993 => decide
    | 994 => decide
    | 995 => decide
    | 996 => decide
    | 997 => decide
    | 998 => decide
    | 999 => decide
    | 1000 => decide
    | 1001 => decide
    | 1002 => decide
    | 1003 => decide
    | 1004 => decide
    | 1005 => decide
    | 1006 => decide
    | 1007 => decide
    | 1008 => decide
    | _ + 1009 => exfalso; omega

/-- n ≤ 1032 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1032 :
    ∀ n, n ≤ 1032 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1008
  · exact erdos406_le_1008 n h
  · have h1 : 1009 ≤ n := by omega
    match n with
    | 1009 => decide
    | 1010 => decide
    | 1011 => decide
    | 1012 => decide
    | 1013 => decide
    | 1014 => decide
    | 1015 => decide
    | 1016 => decide
    | 1017 => decide
    | 1018 => decide
    | 1019 => decide
    | 1020 => decide
    | 1021 => decide
    | 1022 => decide
    | 1023 => decide
    | 1024 => decide
    | 1025 => decide
    | 1026 => decide
    | 1027 => decide
    | 1028 => decide
    | 1029 => decide
    | 1030 => decide
    | 1031 => decide
    | 1032 => decide
    | _ + 1033 => exfalso; omega

/-- n ≤ 1056 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1056 :
    ∀ n, n ≤ 1056 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1032
  · exact erdos406_le_1032 n h
  · have h1 : 1033 ≤ n := by omega
    match n with
    | 1033 => decide
    | 1034 => decide
    | 1035 => decide
    | 1036 => decide
    | 1037 => decide
    | 1038 => decide
    | 1039 => decide
    | 1040 => decide
    | 1041 => decide
    | 1042 => decide
    | 1043 => decide
    | 1044 => decide
    | 1045 => decide
    | 1046 => decide
    | 1047 => decide
    | 1048 => decide
    | 1049 => decide
    | 1050 => decide
    | 1051 => decide
    | 1052 => decide
    | 1053 => decide
    | 1054 => decide
    | 1055 => decide
    | 1056 => decide
    | _ + 1057 => exfalso; omega

/-- n ≤ 1080 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1080 :
    ∀ n, n ≤ 1080 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1056
  · exact erdos406_le_1056 n h
  · have h1 : 1057 ≤ n := by omega
    match n with
    | 1057 => decide
    | 1058 => decide
    | 1059 => decide
    | 1060 => decide
    | 1061 => decide
    | 1062 => decide
    | 1063 => decide
    | 1064 => decide
    | 1065 => decide
    | 1066 => decide
    | 1067 => decide
    | 1068 => decide
    | 1069 => decide
    | 1070 => decide
    | 1071 => decide
    | 1072 => decide
    | 1073 => decide
    | 1074 => decide
    | 1075 => decide
    | 1076 => decide
    | 1077 => decide
    | 1078 => decide
    | 1079 => decide
    | 1080 => decide
    | _ + 1081 => exfalso; omega

/-- n ≤ 1104 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_1104 :
    ∀ n, n ≤ 1104 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 1080
  · exact erdos406_le_1080 n h
  · have h1 : 1081 ≤ n := by omega
    match n with
    | 1081 => decide
    | 1082 => decide
    | 1083 => decide
    | 1084 => decide
    | 1085 => decide
    | 1086 => decide
    | 1087 => decide
    | 1088 => decide
    | 1089 => decide
    | 1090 => decide
    | 1091 => decide
    | 1092 => decide
    | 1093 => decide
    | 1094 => decide
    | 1095 => decide
    | 1096 => decide
    | 1097 => decide
    | 1098 => decide
    | 1099 => decide
    | 1100 => decide
    | 1101 => decide
    | 1102 => decide
    | 1103 => decide
    | 1104 => decide
    | _ + 1105 => exfalso; omega

end HCSMath
