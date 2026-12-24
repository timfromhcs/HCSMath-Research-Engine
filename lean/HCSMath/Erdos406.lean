/-
  HCSMath.Erdos406 — Base-3 digit representation & finite/structural
  sub-lemmas for Erdős Problem #406.

  Statement fidelity record (per AGENTS.md rule 8 & AGENT_PLAN_V7):
  - Source: https://erdosproblems.com/406 (checked 2026-12-16)
  - Verbatim conjecture: "Are there only finitely many powers of 2
    whose base 3 representation contains only the digits 0 and 1?"
    (Known examples: 2^0 = 1, 2^2 = 4 = 11_3, 2^8 = 256 = 100111_3.)
  - Status of full conjecture: OPEN (2026-12-18).
  - Scope of this file: definitions, structural base-3 lemmas and exact
    finite classification for n ≤ 480. The remaining finite checks live
    in HCSMath.Erdos406B..G (seven-module capacity split, 2026-12-18;
    `Erdos406G` added 2026-12-23 extends the classification to n ≤ 1200).
    Erdős #406 is NOT solved here.
  - Check standalone: lean lean/HCSMath/Erdos406.lean
-/

namespace HCSMath

set_option maxRecDepth 100000
set_option exponentiation.threshold 100000
set_option maxHeartbeats 1000000

/-- Fuel-bounded base-3 digit-2 check (structurally recursive for kernel reduction). -/
def hasDigit2Fuel : Nat → Nat → Bool
  | 0, _ => false
  | _ + 1, 0 => false
  | fuel + 1, n => (n % 3 == 2) || hasDigit2Fuel fuel (n / 3)

/-- True iff the base-3 expansion of `n` contains the digit `2`. -/
def hasDigit2 (n : Nat) : Bool :=
  hasDigit2Fuel n n

theorem hasDigit2Fuel_zero_left (n : Nat) : hasDigit2Fuel 0 n = false := rfl

theorem hasDigit2Fuel_zero_right (fuel : Nat) : hasDigit2Fuel fuel 0 = false := by
  cases fuel <;> rfl

theorem hasDigit2Fuel_succ_ge :
    ∀ fuel n, n ≤ fuel → hasDigit2Fuel (fuel + 1) n = hasDigit2Fuel fuel n := by
  intro fuel
  induction fuel with
  | zero =>
    intro n hn
    have : n = 0 := by omega
    subst this; rfl
  | succ fuel ih =>
    intro n hn
    cases n with
    | zero => rfl
    | succ k =>
      simp only [hasDigit2Fuel]
      have hdiv : (k + 1) / 3 ≤ fuel := by omega
      rw [ih ((k + 1) / 3) hdiv]

theorem hasDigit2Fuel_ge :
    ∀ m n, n ≤ m → hasDigit2Fuel m n = hasDigit2Fuel n n := by
  intro m n hm
  induction m with
  | zero =>
    have : n = 0 := by omega
    subst this; rfl
  | succ m ih =>
    by_cases hle : n ≤ m
    · rw [hasDigit2Fuel_succ_ge m n hle, ih hle]
    · have : m + 1 = n := by omega
      rw [this]

theorem hasDigit2_zero : hasDigit2 0 = false := rfl

theorem hasDigit2_one : hasDigit2 1 = false := by
  decide

theorem hasDigit2_two : hasDigit2 2 = true := by
  decide

theorem hasDigit2_mod3_eq_two :
    ∀ n, 0 < n → n % 3 = 2 → hasDigit2 n = true := by
  intro n hpos hmod
  cases n with
  | zero => omega
  | succ k =>
    simp [hasDigit2, hasDigit2Fuel, hmod]

theorem hasDigit2_mul_three_add_two :
    ∀ n, hasDigit2 (3 * n + 2) = true := by
  intro n
  apply hasDigit2_mod3_eq_two <;> omega

theorem hasDigit2_mul_three :
    ∀ n, hasDigit2 (3 * n) = hasDigit2 n := by
  intro n
  cases n with
  | zero => rfl
  | succ k =>
    have hmod : (3 * (k + 1) - 1 + 1) % 3 = 0 := by omega
    have hdiv : (3 * (k + 1) - 1 + 1) / 3 = k + 1 := by omega
    have hge : k + 1 ≤ 3 * (k + 1) - 1 := by omega
    simp only [hasDigit2]
    have hsucc : 3 * (k + 1) = (3 * (k + 1) - 1) + 1 := by omega
    rw [hsucc, hasDigit2Fuel, hmod, hdiv]
    · change (false || hasDigit2Fuel (3 * (k + 1) - 1) (k + 1)) = hasDigit2Fuel (k + 1) (k + 1)
      rw [Bool.false_or]
      exact hasDigit2Fuel_ge (3 * (k + 1) - 1) (k + 1) hge
    · omega

theorem hasDigit2_mul_three_add_one :
    ∀ n, hasDigit2 (3 * n + 1) = hasDigit2 n := by
  intro n
  cases n with
  | zero => rfl
  | succ k =>
    have hmod : (3 * (k + 1) + 1) % 3 = 1 := by omega
    have hdiv : (3 * (k + 1) + 1) / 3 = k + 1 := by omega
    have hge : k + 1 ≤ 3 * (k + 1) := by omega
    simp only [hasDigit2]
    rw [hasDigit2Fuel, hmod, hdiv]
    · change (false || hasDigit2Fuel (3 * (k + 1)) (k + 1)) = hasDigit2Fuel (k + 1) (k + 1)
      rw [Bool.false_or]
      exact hasDigit2Fuel_ge (3 * (k + 1)) (k + 1) hge
    · omega

theorem pow2_0_no_digit2 : hasDigit2 (2 ^ 0) = false := by
  decide

theorem pow2_2_no_digit2 : hasDigit2 (2 ^ 2) = false := by
  decide

theorem pow2_8_no_digit2 : hasDigit2 (2 ^ 8) = false := by
  decide

theorem erdos406_le_16 :
    ∀ n, n ≤ 16 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  match n with
  | 0 => decide
  | 1 => decide
  | 2 => decide
  | 3 => decide
  | 4 => decide
  | 5 => decide
  | 6 => decide
  | 7 => decide
  | 8 => decide
  | 9 => decide
  | 10 => decide
  | 11 => decide
  | 12 => decide
  | 13 => decide
  | 14 => decide
  | 15 => decide
  | 16 => decide
  | _ + 17 => omega

theorem pow2_17_has_digit2 : hasDigit2 (2 ^ 17) = true := by
  decide

theorem pow2_18_has_digit2 : hasDigit2 (2 ^ 18) = true := by
  decide

theorem pow2_19_has_digit2 : hasDigit2 (2 ^ 19) = true := by
  decide

theorem pow2_20_has_digit2 : hasDigit2 (2 ^ 20) = true := by
  decide

theorem erdos406_le_20 :
    ∀ n, n ≤ 20 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 16
  · exact erdos406_le_16 n h
  · have h1 : 17 ≤ n := by omega
    match n with
    | 17 => decide
    | 18 => decide
    | 19 => decide
    | 20 => decide
    | _ + 21 => exfalso; omega

theorem pow2_21_has_digit2 : hasDigit2 (2 ^ 21) = true := by
  decide

theorem pow2_22_has_digit2 : hasDigit2 (2 ^ 22) = true := by
  decide

theorem pow2_23_has_digit2 : hasDigit2 (2 ^ 23) = true := by
  decide

theorem pow2_24_has_digit2 : hasDigit2 (2 ^ 24) = true := by
  decide

theorem pow2_25_has_digit2 : hasDigit2 (2 ^ 25) = true := by
  decide

theorem pow2_26_has_digit2 : hasDigit2 (2 ^ 26) = true := by
  decide

theorem pow2_27_has_digit2 : hasDigit2 (2 ^ 27) = true := by
  decide

theorem pow2_28_has_digit2 : hasDigit2 (2 ^ 28) = true := by
  decide

theorem pow2_29_has_digit2 : hasDigit2 (2 ^ 29) = true := by
  decide

theorem pow2_30_has_digit2 : hasDigit2 (2 ^ 30) = true := by
  decide

theorem pow2_31_has_digit2 : hasDigit2 (2 ^ 31) = true := by
  decide

theorem pow2_32_has_digit2 : hasDigit2 (2 ^ 32) = true := by
  decide

theorem erdos406_le_32 :
    ∀ n, n ≤ 32 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 20
  · exact erdos406_le_20 n h
  · have h1 : 21 ≤ n := by omega
    match n with
    | 21 => decide
    | 22 => decide
    | 23 => decide
    | 24 => decide
    | 25 => decide
    | 26 => decide
    | 27 => decide
    | 28 => decide
    | 29 => decide
    | 30 => decide
    | 31 => decide
    | 32 => decide
    | _ + 33 => exfalso; omega

theorem erdos406_le_40 :
    ∀ n, n ≤ 40 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 32
  · exact erdos406_le_32 n h
  · have h1 : 33 ≤ n := by omega
    match n with
    | 33 => decide
    | 34 => decide
    | 35 => decide
    | 36 => decide
    | 37 => decide
    | 38 => decide
    | 39 => decide
    | 40 => decide
    | _ + 41 => exfalso; omega

theorem erdos406_le_48 :
    ∀ n, n ≤ 48 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 40
  · exact erdos406_le_40 n h
  · have h1 : 41 ≤ n := by omega
    match n with
    | 41 => decide
    | 42 => decide
    | 43 => decide
    | 44 => decide
    | 45 => decide
    | 46 => decide
    | 47 => decide
    | 48 => decide
    | _ + 49 => exfalso; omega

theorem erdos406_le_56 :
    ∀ n, n ≤ 56 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 48
  · exact erdos406_le_48 n h
  · have h1 : 49 ≤ n := by omega
    match n with
    | 49 => decide
    | 50 => decide
    | 51 => decide
    | 52 => decide
    | 53 => decide
    | 54 => decide
    | 55 => decide
    | 56 => decide
    | _ + 57 => exfalso; omega

theorem erdos406_le_72 :
    ∀ n, n ≤ 72 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 56
  · exact erdos406_le_56 n h
  · have h1 : 57 ≤ n := by omega
    match n with
    | 57 => decide
    | 58 => decide
    | 59 => decide
    | 60 => decide
    | 61 => decide
    | 62 => decide
    | 63 => decide
    | 64 => decide
    | 65 => decide
    | 66 => decide
    | 67 => decide
    | 68 => decide
    | 69 => decide
    | 70 => decide
    | 71 => decide
    | 72 => decide
    | _ + 73 => exfalso; omega

theorem erdos406_le_88 :
    ∀ n, n ≤ 88 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 72
  · exact erdos406_le_72 n h
  · have h1 : 73 ≤ n := by omega
    match n with
    | 73 => decide
    | 74 => decide
    | 75 => decide
    | 76 => decide
    | 77 => decide
    | 78 => decide
    | 79 => decide
    | 80 => decide
    | 81 => decide
    | 82 => decide
    | 83 => decide
    | 84 => decide
    | 85 => decide
    | 86 => decide
    | 87 => decide
    | 88 => decide
    | _ + 89 => exfalso; omega

/-- n ≤ 104 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_104 :
    ∀ n, n ≤ 104 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 88
  · exact erdos406_le_88 n h
  · have h1 : 89 ≤ n := by omega
    match n with
    | 89 => decide
    | 90 => decide
    | 91 => decide
    | 92 => decide
    | 93 => decide
    | 94 => decide
    | 95 => decide
    | 96 => decide
    | 97 => decide
    | 98 => decide
    | 99 => decide
    | 100 => decide
    | 101 => decide
    | 102 => decide
    | 103 => decide
    | 104 => decide
    | _ + 105 => exfalso; omega

/-- n ≤ 120 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_120 :
    ∀ n, n ≤ 120 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 104
  · exact erdos406_le_104 n h
  · have h1 : 105 ≤ n := by omega
    match n with
    | 105 => decide
    | 106 => decide
    | 107 => decide
    | 108 => decide
    | 109 => decide
    | 110 => decide
    | 111 => decide
    | 112 => decide
    | 113 => decide
    | 114 => decide
    | 115 => decide
    | 116 => decide
    | 117 => decide
    | 118 => decide
    | 119 => decide
    | 120 => decide
    | _ + 121 => exfalso; omega

/-- n ≤ 144 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_144 :
    ∀ n, n ≤ 144 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 120
  · exact erdos406_le_120 n h
  · have h1 : 121 ≤ n := by omega
    match n with
    | 121 => decide
    | 122 => decide
    | 123 => decide
    | 124 => decide
    | 125 => decide
    | 126 => decide
    | 127 => decide
    | 128 => decide
    | 129 => decide
    | 130 => decide
    | 131 => decide
    | 132 => decide
    | 133 => decide
    | 134 => decide
    | 135 => decide
    | 136 => decide
    | 137 => decide
    | 138 => decide
    | 139 => decide
    | 140 => decide
    | 141 => decide
    | 142 => decide
    | 143 => decide
    | 144 => decide
    | _ + 145 => exfalso; omega

/-- n ≤ 168 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_168 :
    ∀ n, n ≤ 168 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 144
  · exact erdos406_le_144 n h
  · have h1 : 145 ≤ n := by omega
    match n with
    | 145 => decide
    | 146 => decide
    | 147 => decide
    | 148 => decide
    | 149 => decide
    | 150 => decide
    | 151 => decide
    | 152 => decide
    | 153 => decide
    | 154 => decide
    | 155 => decide
    | 156 => decide
    | 157 => decide
    | 158 => decide
    | 159 => decide
    | 160 => decide
    | 161 => decide
    | 162 => decide
    | 163 => decide
    | 164 => decide
    | 165 => decide
    | 166 => decide
    | 167 => decide
    | 168 => decide
    | _ + 169 => exfalso; omega

/-- n ≤ 192 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_192 :
    ∀ n, n ≤ 192 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 168
  · exact erdos406_le_168 n h
  · have h1 : 169 ≤ n := by omega
    match n with
    | 169 => decide
    | 170 => decide
    | 171 => decide
    | 172 => decide
    | 173 => decide
    | 174 => decide
    | 175 => decide
    | 176 => decide
    | 177 => decide
    | 178 => decide
    | 179 => decide
    | 180 => decide
    | 181 => decide
    | 182 => decide
    | 183 => decide
    | 184 => decide
    | 185 => decide
    | 186 => decide
    | 187 => decide
    | 188 => decide
    | 189 => decide
    | 190 => decide
    | 191 => decide
    | 192 => decide
    | _ + 193 => exfalso; omega

/-- n ≤ 216 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_216 :
    ∀ n, n ≤ 216 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 192
  · exact erdos406_le_192 n h
  · have h1 : 193 ≤ n := by omega
    match n with
    | 193 => decide
    | 194 => decide
    | 195 => decide
    | 196 => decide
    | 197 => decide
    | 198 => decide
    | 199 => decide
    | 200 => decide
    | 201 => decide
    | 202 => decide
    | 203 => decide
    | 204 => decide
    | 205 => decide
    | 206 => decide
    | 207 => decide
    | 208 => decide
    | 209 => decide
    | 210 => decide
    | 211 => decide
    | 212 => decide
    | 213 => decide
    | 214 => decide
    | 215 => decide
    | 216 => decide
    | _ + 217 => exfalso; omega

/-- n ≤ 240 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_240 :
    ∀ n, n ≤ 240 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 216
  · exact erdos406_le_216 n h
  · have h1 : 217 ≤ n := by omega
    match n with
    | 217 => decide
    | 218 => decide
    | 219 => decide
    | 220 => decide
    | 221 => decide
    | 222 => decide
    | 223 => decide
    | 224 => decide
    | 225 => decide
    | 226 => decide
    | 227 => decide
    | 228 => decide
    | 229 => decide
    | 230 => decide
    | 231 => decide
    | 232 => decide
    | 233 => decide
    | 234 => decide
    | 235 => decide
    | 236 => decide
    | 237 => decide
    | 238 => decide
    | 239 => decide
    | 240 => decide
    | _ + 241 => exfalso; omega

/-- n ≤ 264 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_264 :
    ∀ n, n ≤ 264 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 240
  · exact erdos406_le_240 n h
  · have h1 : 241 ≤ n := by omega
    match n with
    | 241 => decide
    | 242 => decide
    | 243 => decide
    | 244 => decide
    | 245 => decide
    | 246 => decide
    | 247 => decide
    | 248 => decide
    | 249 => decide
    | 250 => decide
    | 251 => decide
    | 252 => decide
    | 253 => decide
    | 254 => decide
    | 255 => decide
    | 256 => decide
    | 257 => decide
    | 258 => decide
    | 259 => decide
    | 260 => decide
    | 261 => decide
    | 262 => decide
    | 263 => decide
    | 264 => decide
    | _ + 265 => exfalso; omega

/-- n ≤ 288 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_288 :
    ∀ n, n ≤ 288 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 264
  · exact erdos406_le_264 n h
  · have h1 : 265 ≤ n := by omega
    match n with
    | 265 => decide
    | 266 => decide
    | 267 => decide
    | 268 => decide
    | 269 => decide
    | 270 => decide
    | 271 => decide
    | 272 => decide
    | 273 => decide
    | 274 => decide
    | 275 => decide
    | 276 => decide
    | 277 => decide
    | 278 => decide
    | 279 => decide
    | 280 => decide
    | 281 => decide
    | 282 => decide
    | 283 => decide
    | 284 => decide
    | 285 => decide
    | 286 => decide
    | 287 => decide
    | 288 => decide
    | _ + 289 => exfalso; omega

/-- n ≤ 312 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_312 :
    ∀ n, n ≤ 312 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 288
  · exact erdos406_le_288 n h
  · have h1 : 289 ≤ n := by omega
    match n with
    | 289 => decide
    | 290 => decide
    | 291 => decide
    | 292 => decide
    | 293 => decide
    | 294 => decide
    | 295 => decide
    | 296 => decide
    | 297 => decide
    | 298 => decide
    | 299 => decide
    | 300 => decide
    | 301 => decide
    | 302 => decide
    | 303 => decide
    | 304 => decide
    | 305 => decide
    | 306 => decide
    | 307 => decide
    | 308 => decide
    | 309 => decide
    | 310 => decide
    | 311 => decide
    | 312 => decide
    | _ + 313 => exfalso; omega

/-- n ≤ 336 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_336 :
    ∀ n, n ≤ 336 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 312
  · exact erdos406_le_312 n h
  · have h1 : 313 ≤ n := by omega
    match n with
    | 313 => decide
    | 314 => decide
    | 315 => decide
    | 316 => decide
    | 317 => decide
    | 318 => decide
    | 319 => decide
    | 320 => decide
    | 321 => decide
    | 322 => decide
    | 323 => decide
    | 324 => decide
    | 325 => decide
    | 326 => decide
    | 327 => decide
    | 328 => decide
    | 329 => decide
    | 330 => decide
    | 331 => decide
    | 332 => decide
    | 333 => decide
    | 334 => decide
    | 335 => decide
    | 336 => decide
    | _ + 337 => exfalso; omega

/-- n ≤ 360 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_360 :
    ∀ n, n ≤ 360 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 336
  · exact erdos406_le_336 n h
  · have h1 : 337 ≤ n := by omega
    match n with
    | 337 => decide
    | 338 => decide
    | 339 => decide
    | 340 => decide
    | 341 => decide
    | 342 => decide
    | 343 => decide
    | 344 => decide
    | 345 => decide
    | 346 => decide
    | 347 => decide
    | 348 => decide
    | 349 => decide
    | 350 => decide
    | 351 => decide
    | 352 => decide
    | 353 => decide
    | 354 => decide
    | 355 => decide
    | 356 => decide
    | 357 => decide
    | 358 => decide
    | 359 => decide
    | 360 => decide
    | _ + 361 => exfalso; omega

/-- n ≤ 384 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_384 :
    ∀ n, n ≤ 384 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 360
  · exact erdos406_le_360 n h
  · have h1 : 361 ≤ n := by omega
    match n with
    | 361 => decide
    | 362 => decide
    | 363 => decide
    | 364 => decide
    | 365 => decide
    | 366 => decide
    | 367 => decide
    | 368 => decide
    | 369 => decide
    | 370 => decide
    | 371 => decide
    | 372 => decide
    | 373 => decide
    | 374 => decide
    | 375 => decide
    | 376 => decide
    | 377 => decide
    | 378 => decide
    | 379 => decide
    | 380 => decide
    | 381 => decide
    | 382 => decide
    | 383 => decide
    | 384 => decide
    | _ + 385 => exfalso; omega

/-- n ≤ 408 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_408 :
    ∀ n, n ≤ 408 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 384
  · exact erdos406_le_384 n h
  · have h1 : 385 ≤ n := by omega
    match n with
    | 385 => decide
    | 386 => decide
    | 387 => decide
    | 388 => decide
    | 389 => decide
    | 390 => decide
    | 391 => decide
    | 392 => decide
    | 393 => decide
    | 394 => decide
    | 395 => decide
    | 396 => decide
    | 397 => decide
    | 398 => decide
    | 399 => decide
    | 400 => decide
    | 401 => decide
    | 402 => decide
    | 403 => decide
    | 404 => decide
    | 405 => decide
    | 406 => decide
    | 407 => decide
    | 408 => decide
    | _ + 409 => exfalso; omega

/-- n ≤ 432 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_432 :
    ∀ n, n ≤ 432 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 408
  · exact erdos406_le_408 n h
  · have h1 : 409 ≤ n := by omega
    match n with
    | 409 => decide
    | 410 => decide
    | 411 => decide
    | 412 => decide
    | 413 => decide
    | 414 => decide
    | 415 => decide
    | 416 => decide
    | 417 => decide
    | 418 => decide
    | 419 => decide
    | 420 => decide
    | 421 => decide
    | 422 => decide
    | 423 => decide
    | 424 => decide
    | 425 => decide
    | 426 => decide
    | 427 => decide
    | 428 => decide
    | 429 => decide
    | 430 => decide
    | 431 => decide
    | 432 => decide
    | _ + 433 => exfalso; omega

/-- n ≤ 456 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_456 :
    ∀ n, n ≤ 456 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 432
  · exact erdos406_le_432 n h
  · have h1 : 433 ≤ n := by omega
    match n with
    | 433 => decide
    | 434 => decide
    | 435 => decide
    | 436 => decide
    | 437 => decide
    | 438 => decide
    | 439 => decide
    | 440 => decide
    | 441 => decide
    | 442 => decide
    | 443 => decide
    | 444 => decide
    | 445 => decide
    | 446 => decide
    | 447 => decide
    | 448 => decide
    | 449 => decide
    | 450 => decide
    | 451 => decide
    | 452 => decide
    | 453 => decide
    | 454 => decide
    | 455 => decide
    | 456 => decide
    | _ + 457 => exfalso; omega

/-- n ≤ 480 finite check: classification of powers of two without
    digit 2 (decidable; not the full conjecture). -/
theorem erdos406_le_480 :
    ∀ n, n ≤ 480 → (hasDigit2 (2 ^ n) = false ↔ n = 0 ∨ n = 2 ∨ n = 8) := by
  intro n hn
  by_cases h : n ≤ 456
  · exact erdos406_le_456 n h
  · have h1 : 457 ≤ n := by omega
    match n with
    | 457 => decide
    | 458 => decide
    | 459 => decide
    | 460 => decide
    | 461 => decide
    | 462 => decide
    | 463 => decide
    | 464 => decide
    | 465 => decide
    | 466 => decide
    | 467 => decide
    | 468 => decide
    | 469 => decide
    | 470 => decide
    | 471 => decide
    | 472 => decide
    | 473 => decide
    | 474 => decide
    | 475 => decide
    | 476 => decide
    | 477 => decide
    | 478 => decide
    | 479 => decide
    | 480 => decide
    | _ + 481 => exfalso; omega

end HCSMath
