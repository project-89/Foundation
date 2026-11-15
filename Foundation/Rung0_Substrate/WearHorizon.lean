/-
Rung 0 (the key learned by physics, at depth) — THE WEAR HORIZON. A FILLER KEY IS HEARD ABOUT N = 16 P (D − 1)/V TIMES
BY TRAINING BUDGET P AT DEPTH D. AS BUILT ITS OFF-CUE POWER IS AT LEAST (d2/3) N − d2/2, A LINE IN THE DEPTH AT A
FIXED BUDGET, SO EVERY WEAR LEVEL r_h IS PASSED BEYOND AN EXPLICIT DEPTH CAP, AND A LARGER BUDGET LOWERS THE CAP.
WITH THE LEVER (THE LEARNING WRITE LEAVES THE KEY ROWS ALONE, d2 = 0) THE WEAR IS a/N: IT FALLS WITH DEPTH AND WITH
BUDGET AND STAYS BELOW ANY r_h > 0 PAST AN EXPLICIT DEPTH. NO DEPTH CAP. THE LEVER CHANGES THE DEPTHS AT WHICH THE
WEAR STAYS BELOW A LEVEL (THE LAW'S DOMAIN); THE BUDGET P ENTERS BOTH STATEMENTS THE SAME WAY, AS AN INPUT.

KeyWear (DESIGN 11.225, 11.230) proves the off-cue power of a key cleaned by its running-mean trace and stepped before
every hearing by a zero-mean step of power d2: `wearPower a d2 n` after N = n + 1 hearings equals
(a + d2/6)/N + (d2/3) N − d2/2 (`wearPower_closed`), and a/N when d2 = 0 (`wearPower_no_write`). The worker's report
(studies/d1247_rung128/sources/law_mechanism_first.md, section 3 and item 6 of section 4.2) composes this with the
hearing count of a filler key at depth: each filler is heard about 16 P (D − 1)/V times by budget P (16 trials per
combination, V filler cues), so the age of the filler keys at a fixed budget grows linearly in depth, and the as-built
law carries a validity clause (a depth or budget past which the filler keys are worn). This file states that clause
and its removal.

WHAT IS MEASURED (hypotheses here, never derived): a and d2, KeyWear's per-hearing off-cue power and per-write step
power (fitted as A = a + d2/6 = 1.01 and ρ = d2/3 = 2.572e-5 a hearing on the eight 32-back organisms, DESIGN 11.225);
the hearing count's formula N = 16 P (D − 1)/V (the report's count: 16 trials per combination; V = 16 once the filler
vocabulary is full, past about 32 back); that the organism's keys follow KeyWear's recursion at all (11.225 out of
sample, 11.230 at the level of single steps); the report's horizon N_h ≈ 8,000 hearings (from 11.233's 32-back
stretches); and which wear level r_h makes a search accept nothing (no theorem here links r_h to that share).

WHAT IS PROVEN (kernel-checked; Mathlib and the canon KeyWear; no new axiom, no sorry). `hearings P D V` is
16 P (D − 1)/V; `wearAt a d2 P D V` is KeyWear's closed form evaluated at that (real) count (`wearPower_eq_wearAt`: it is
`wearPower` whenever the count is a whole number n + 1).
(a) THE AGE CLAUSE.
* `wear_at_budget`: a key heard at least N(P, D) times has wear at least (16 d2 P/(3V)) (D − 1) − d2/2. This is the
  report's (d2/3) · 16 P (D − 1)/V − d2/2 (item 6), checked: true as stated, with N the number of hearings, n + 1
  (`line_eq`). `wearAt_ge_line`: the same for `wearAt` at every depth D > 1.
* `line_strictMono`: for d2, P, V > 0 that lower line is strictly increasing in the depth, with slope 16 d2 P/(3V): at a
  fixed budget the as-built wear grows at least linearly in the depth.
(b) THE DEPTH CAP.
* `depth_cap`, `depth_cap_wearAt`: for any wear level r_h, past the depth
  `depthCap r_h d2 P V = 1 + V (3 r_h/d2 + 3/2)/(16 P)` (`depthCap_eq`: = 1 + 3V (2 r_h + d2)/(32 P d2)) every key heard
  at least N(P, D) times has wear above r_h.
* `depthCap_strictAnti`, `depthCap_antitone`: for r_h ≥ 0 a larger budget gives a strictly lower cap.
* `budget_cap`: the same clause read as a budget at a fixed depth D > 1 (the report's P_h): past
  `budgetCap r_h d2 D V = V (3 r_h/d2 + 3/2)/(16 (D − 1))` the wear exceeds r_h.
* `hearings_ge_iff`: a key is heard at least N_h times exactly at the depths D ≥ 1 + V N_h/(16 P);
  `horizon_depth_as_reported`: at V = 16, N_h = 8,000 and P in [90, 100] that depth lies in [81, 1 + 800/9 ≈ 89.9]
  (the report's "about 85 back").
(c) THE LEVER.
* `lever_at_budget`, `wearAt_lever`: with d2 = 0 the wear at the budget is a/N(P, D).
* `lever_antitone_depth`, `lever_antitone_budget`: a/N(P, D) is antitone in D (D > 1) and in P (P > 0).
* `lever_below`: below any r_h > 0 once the key has been heard at least a/r_h times.
* `lever_no_cap`, `lever_no_cap_wearAt`: past `leverStart a r_h P V = 1 + V (a/r_h)/(16 P)` the wear stays at or below
  r_h at every depth: there is no depth cap.
* `lever_changes_domain` (THE PLAIN READING): at any budget P > 0 and level r_h > 0, the depths where the as-built wear
  at the budget is at most r_h lie below `depthCap` (a bounded domain), while with the lever every depth from
  `leverStart` on is such a depth (a domain unbounded in depth). The budget is the same input P in both halves.

SCOPE (what is NOT shown). The budget term P*(D) (the training a target needs at depth D) is not in this file: that it
is the same with and without the lever is the report's expectation (section 3, tested in its section 4), not a
theorem. The cap is a sufficient depth from the lower line (it drops the falling part (a + d2/6)/N), not the exact depth
where the wear law crosses r_h. The measured law bends above about 14,000 hearings (KeyWear's scope) and the busiest
keys at 128 back pass 20,000: the linear growth past that point is the model's, not a measurement. No link from the
wear level r_h to the share of searches that accept nothing is proven; the report's forecasts of that share are
measurements of its own tool. The hearing count is taken as exact; in the organism it is an average.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.KeyWear

namespace Foundation.Rung0.WearHorizon

open Foundation.Meta
open Foundation.Rung0.KeyWear

/-- How many times a filler key is heard by training budget `P` at depth `D` with `V` filler cues:
`16 P (D − 1)/V` (16 trials per combination; the report's count, a measurement). -/
noncomputable def hearings (P D V : ℝ) : ℝ := 16 * P * (D - 1) / V

/-- KeyWear's closed form at a real number of hearings `N`: `(a + d2/6)/N + (d2/3) N − d2/2`. -/
noncomputable def wearLaw (a d2 N : ℝ) : ℝ := (a + d2 / 6) / N + d2 / 3 * N - d2 / 2

/-- The wear of a filler key at budget `P` and depth `D`: the closed form at the hearing count `16 P (D − 1)/V`. -/
noncomputable def wearAt (a d2 P D V : ℝ) : ℝ := wearLaw a d2 (hearings P D V)

/-- `wearPower` after `n + 1` hearings is the closed form at `N = n + 1` (KeyWear's `wearPower_closed`). -/
theorem wearPower_eq_wearLaw (a d2 : ℝ) (n : ℕ) : wearPower a d2 n = wearLaw a d2 ((n : ℝ) + 1) :=
  wearPower_closed a d2 n

/-- When the hearing count is the whole number `n + 1`, `wearAt` is KeyWear's `wearPower`. -/
theorem wearPower_eq_wearAt {a d2 P D V : ℝ} {n : ℕ} (hN : (n : ℝ) + 1 = hearings P D V) :
    wearPower a d2 n = wearAt a d2 P D V := by
  rw [wearPower_eq_wearLaw, hN]
  rfl

theorem hearings_pos {P D V : ℝ} (hP : 0 < P) (hD : 1 < D) (hV : 0 < V) : 0 < hearings P D V := by
  unfold hearings
  have : 0 < D - 1 := by linarith
  positivity

/-- The closed form is at least its line `(d2/3) N − d2/2` at every `N > 0`. -/
theorem wearLaw_ge_line {a d2 N : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d2) (hN : 0 < N) :
    d2 / 3 * N - d2 / 2 ≤ wearLaw a d2 N := by
  unfold wearLaw
  have : 0 ≤ (a + d2 / 6) / N := by positivity
  linarith

/-- The report's line `(d2/3) · 16 P (D − 1)/V − d2/2` is `(16 d2 P/(3V)) (D − 1) − d2/2`. -/
theorem line_eq (d2 P D V : ℝ) :
    d2 / 3 * hearings P D V - d2 / 2 = 16 * d2 * P / (3 * V) * (D - 1) - d2 / 2 := by
  unfold hearings
  ring

/-! ## (a) The age clause -/

/-- **THE WEAR AT THE BUDGET.** A key heard at least `N(P, D) = 16 P (D − 1)/V` times, cleaned by its trace and stepped
by every learning write (`wearPower a d2 n`, `a, d2 ≥ 0`), has off-cue power at least
`(16 d2 P/(3V)) (D − 1) − d2/2` (= `(d2/3) N(P, D) − d2/2`). -/
theorem wear_at_budget {a d2 P D V : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d2) {n : ℕ}
    (hN : hearings P D V ≤ (n : ℝ) + 1) :
    16 * d2 * P / (3 * V) * (D - 1) - d2 / 2 ≤ wearPower a d2 n := by
  rw [← line_eq]
  have h := wearPower_ge_line ha hd n
  have h2 : d2 / 3 * hearings P D V ≤ d2 / 3 * ((n : ℝ) + 1) := mul_le_mul_of_nonneg_left hN (by positivity)
  linarith

/-- The same for the closed form at the hearing count, at every depth `D > 1`. -/
theorem wearAt_ge_line {a d2 P D V : ℝ} (ha : 0 ≤ a) (hd : 0 ≤ d2) (hP : 0 < P) (hD : 1 < D) (hV : 0 < V) :
    16 * d2 * P / (3 * V) * (D - 1) - d2 / 2 ≤ wearAt a d2 P D V := by
  rw [← line_eq]
  exact wearLaw_ge_line ha hd (hearings_pos hP hD hV)

/-- **AT A FIXED BUDGET THE WEAR GROWS AT LEAST LINEARLY IN THE DEPTH.** For `d2, P, V > 0` the lower line
`(16 d2 P/(3V)) (D − 1) − d2/2` is strictly increasing in `D`, with slope `16 d2 P/(3V)`. -/
theorem line_strictMono {d2 P V : ℝ} (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V) :
    StrictMono (fun D : ℝ => 16 * d2 * P / (3 * V) * (D - 1) - d2 / 2) := by
  intro D₁ D₂ h
  have hs : 0 < 16 * d2 * P / (3 * V) := by positivity
  have h2 := mul_lt_mul_of_pos_left (show D₁ - 1 < D₂ - 1 by linarith) hs
  simp only
  linarith

/-! ## (b) The depth cap -/

/-- The depth past which the as-built wear at budget `P` exceeds `r_h`: `1 + V (3 r_h/d2 + 3/2)/(16 P)`. -/
noncomputable def depthCap (rh d2 P V : ℝ) : ℝ := 1 + V * (3 * rh / d2 + 3 / 2) / (16 * P)

/-- The cap in one fraction: `1 + 3 V (2 r_h + d2)/(32 P d2)`. -/
theorem depthCap_eq {rh d2 P V : ℝ} (hd : d2 ≠ 0) (hP : P ≠ 0) :
    depthCap rh d2 P V = 1 + 3 * V * (2 * rh + d2) / (32 * P * d2) := by
  unfold depthCap
  field_simp
  ring

/-- Past the cap the lower line is above `r_h`. -/
theorem line_gt_of_depthCap {rh d2 P D V : ℝ} (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V)
    (hD : depthCap rh d2 P V < D) : rh < d2 / 3 * hearings P D V - d2 / 2 := by
  unfold depthCap at hD
  have h1 : V * (3 * rh / d2 + 3 / 2) / (16 * P) < D - 1 := by linarith
  rw [div_lt_iff₀ (by positivity)] at h1
  have h2 : 3 * rh / d2 + 3 / 2 < hearings P D V := by
    unfold hearings
    rw [lt_div_iff₀ hV]
    linarith
  have hd0 : d2 ≠ 0 := hd.ne'
  have h3 : d2 / 3 * (3 * rh / d2 + 3 / 2) = rh + d2 / 2 := by
    field_simp
  have h4 := mul_lt_mul_of_pos_left h2 (show 0 < d2 / 3 by positivity)
  linarith

/-- **THE DEPTH CAP.** For `a ≥ 0`, `d2, P, V > 0` and any wear level `r_h`: at every depth past
`depthCap r_h d2 P V = 1 + V (3 r_h/d2 + 3/2)/(16 P)`, a key heard at least `N(P, D)` times has wear above `r_h`. -/
theorem depth_cap {a d2 P D V rh : ℝ} (ha : 0 ≤ a) (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V)
    (hD : depthCap rh d2 P V < D) {n : ℕ} (hN : hearings P D V ≤ (n : ℝ) + 1) : rh < wearPower a d2 n := by
  have h1 := line_gt_of_depthCap hd hP hV hD
  have h2 := wearPower_ge_line ha hd.le n
  have h3 : d2 / 3 * hearings P D V ≤ d2 / 3 * ((n : ℝ) + 1) := mul_le_mul_of_nonneg_left hN (by positivity)
  linarith

/-- For `r_h ≥ 0` the cap is at least 1 (the depth where the hearing count is zero). -/
theorem one_le_depthCap {rh d2 P V : ℝ} (hrh : 0 ≤ rh) (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V) :
    1 ≤ depthCap rh d2 P V := by
  unfold depthCap
  have : 0 ≤ V * (3 * rh / d2 + 3 / 2) / (16 * P) := by positivity
  linarith

/-- The depth cap for the closed form at the hearing count. -/
theorem depth_cap_wearAt {a d2 P D V rh : ℝ} (ha : 0 ≤ a) (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V) (hrh : 0 ≤ rh)
    (hD : depthCap rh d2 P V < D) : rh < wearAt a d2 P D V := by
  have hD1 : 1 < D := lt_of_le_of_lt (one_le_depthCap hrh hd hP hV) hD
  have h1 := line_gt_of_depthCap hd hP hV hD
  have h2 := wearLaw_ge_line ha hd.le (hearings_pos hP hD1 hV)
  unfold wearAt
  linarith

/-- **A LARGER BUDGET LOWERS THE CAP.** For `r_h ≥ 0` and `0 < P < P'`, the cap at `P'` is strictly below the cap at
`P`. -/
theorem depthCap_strictAnti {rh d2 V P P' : ℝ} (hrh : 0 ≤ rh) (hd : 0 < d2) (hV : 0 < V) (hP : 0 < P)
    (hPP : P < P') : depthCap rh d2 P' V < depthCap rh d2 P V := by
  unfold depthCap
  have hX : 0 < V * (3 * rh / d2 + 3 / 2) := by positivity
  have h := div_lt_div_of_pos_left hX (by positivity : (0 : ℝ) < 16 * P) (by linarith : 16 * P < 16 * P')
  linarith

/-- The cap is antitone in the budget on `P > 0`. -/
theorem depthCap_antitone {rh d2 V : ℝ} (hrh : 0 ≤ rh) (hd : 0 < d2) (hV : 0 < V) :
    AntitoneOn (fun P => depthCap rh d2 P V) (Set.Ioi 0) := by
  intro P hP P' _ h
  rcases eq_or_lt_of_le h with h' | h'
  · simp only [h']
    exact le_rfl
  · exact (depthCap_strictAnti hrh hd hV hP h').le

/-- The budget past which the as-built wear at depth `D` exceeds `r_h`: `V (3 r_h/d2 + 3/2)/(16 (D − 1))`. -/
noncomputable def budgetCap (rh d2 D V : ℝ) : ℝ := V * (3 * rh / d2 + 3 / 2) / (16 * (D - 1))

/-- **THE SAME CLAUSE AS A BUDGET.** At depth `D > 1`, past the budget `budgetCap r_h d2 D V` a key heard at least
`N(P, D)` times has wear above `r_h` (the report's `P_h(D)`). -/
theorem budget_cap {a d2 P D V rh : ℝ} (ha : 0 ≤ a) (hd : 0 < d2) (hP : 0 < P) (hV : 0 < V) (hD : 1 < D)
    (hPc : budgetCap rh d2 D V < P) {n : ℕ} (hN : hearings P D V ≤ (n : ℝ) + 1) : rh < wearPower a d2 n := by
  refine depth_cap ha hd hP hV ?_ hN
  unfold budgetCap at hPc
  unfold depthCap
  have hD0 : (0 : ℝ) < 16 * (D - 1) := by linarith
  rw [div_lt_iff₀ hD0] at hPc
  have h : V * (3 * rh / d2 + 3 / 2) / (16 * P) < D - 1 := by
    rw [div_lt_iff₀ (by positivity)]
    linarith
  linarith

/-- A key is heard at least `N_h` times exactly at the depths `D ≥ 1 + V N_h/(16 P)`. -/
theorem hearings_ge_iff {P D V Nh : ℝ} (hP : 0 < P) (hV : 0 < V) :
    Nh ≤ hearings P D V ↔ 1 + V * Nh / (16 * P) ≤ D := by
  unfold hearings
  rw [le_div_iff₀ hV]
  have h16 : (0 : ℝ) < 16 * P := by positivity
  constructor
  · intro h
    have : V * Nh / (16 * P) ≤ D - 1 := by
      rw [div_le_iff₀ h16]
      linarith
    linarith
  · intro h
    have h2 : V * Nh / (16 * P) ≤ D - 1 := by linarith
    rw [div_le_iff₀ h16] at h2
    linarith

/-- **THE REPORT'S CAP, ARITHMETIC.** At `V = 16`, a horizon of `N_h = 8,000` hearings and a budget `P ∈ [90, 100]`,
the depth `1 + V N_h/(16 P)` lies in `[81, 1 + 800/9]` (about 81 to 89.9 back). -/
theorem horizon_depth_as_reported {P : ℝ} (h1 : 90 ≤ P) (h2 : P ≤ 100) :
    (81 : ℝ) ≤ 1 + 16 * 8000 / (16 * P) ∧ 1 + 16 * 8000 / (16 * P) ≤ 1 + 800 / 9 := by
  have hP : (0 : ℝ) < 16 * P := by linarith
  constructor
  · have : (80 : ℝ) ≤ 16 * 8000 / (16 * P) := by
      rw [le_div_iff₀ hP]
      linarith
    linarith
  · have : 16 * 8000 / (16 * P) ≤ (800 / 9 : ℝ) := by
      rw [div_le_iff₀ hP]
      linarith
    linarith

/-! ## (c) The lever -/

/-- **THE LEVER AT THE BUDGET.** With no step on the key rows (`d2 = 0`) a key heard exactly `N(P, D)` times has wear
`a / N(P, D)`. -/
theorem lever_at_budget {a P D V : ℝ} {n : ℕ} (hN : (n : ℝ) + 1 = hearings P D V) :
    wearPower a 0 n = a / hearings P D V := by
  rw [wearPower_no_write, hN]

/-- The closed form at the hearing count with `d2 = 0` is `a / N(P, D)`. -/
theorem wearAt_lever (a P D V : ℝ) : wearAt a 0 P D V = a / hearings P D V := by
  simp [wearAt, wearLaw]

/-- **UNDER THE LEVER DEPTH ONLY HELPS.** For `a ≥ 0` and `P, V > 0`, the wear at the budget is antitone in the depth
on `D > 1`. -/
theorem lever_antitone_depth {a P V : ℝ} (ha : 0 ≤ a) (hP : 0 < P) (hV : 0 < V) :
    AntitoneOn (fun D => wearAt a 0 P D V) (Set.Ioi 1) := by
  intro D₁ h₁ D₂ _ h
  simp only [wearAt_lever]
  apply div_le_div_of_nonneg_left ha (hearings_pos hP h₁ hV)
  unfold hearings
  apply div_le_div_of_nonneg_right _ hV.le
  exact mul_le_mul_of_nonneg_left (by linarith) (by positivity)

/-- **AND SO DOES BUDGET.** For `a ≥ 0`, `D > 1`, `V > 0`, the wear at the budget is antitone in the budget on
`P > 0`. -/
theorem lever_antitone_budget {a D V : ℝ} (ha : 0 ≤ a) (hD : 1 < D) (hV : 0 < V) :
    AntitoneOn (fun P => wearAt a 0 P D V) (Set.Ioi 0) := by
  intro P₁ h₁ P₂ _ h
  simp only [wearAt_lever]
  apply div_le_div_of_nonneg_left ha (hearings_pos h₁ hD hV)
  unfold hearings
  apply div_le_div_of_nonneg_right _ hV.le
  have : 0 < D - 1 := by linarith
  have h16 : 16 * P₁ ≤ 16 * P₂ := by linarith
  exact mul_le_mul_of_nonneg_right h16 this.le

/-- **BELOW ANY LEVEL.** With `d2 = 0` and `r_h > 0`, a key heard at least `a/r_h` times has wear at most `r_h`. -/
theorem lever_below {a rh : ℝ} (hrh : 0 < rh) {n : ℕ} (hN : a / rh ≤ (n : ℝ) + 1) :
    wearPower a 0 n ≤ rh := by
  rw [wearPower_no_write]
  have hn : (0 : ℝ) < (n : ℝ) + 1 := by positivity
  rw [div_le_iff₀ hn]
  rw [div_le_iff₀ hrh] at hN
  linarith

/-- The depth from which the lever's wear at budget `P` stays at or below `r_h`: `1 + V (a/r_h)/(16 P)`. -/
noncomputable def leverStart (a rh P V : ℝ) : ℝ := 1 + V * (a / rh) / (16 * P)

/-- **NO DEPTH CAP UNDER THE LEVER.** For `r_h, P, V > 0`: at every depth `D ≥ leverStart a r_h P V`, a key heard at
least `N(P, D)` times has wear at most `r_h`. -/
theorem lever_no_cap {a rh P D V : ℝ} (hrh : 0 < rh) (hP : 0 < P) (hV : 0 < V)
    (hD : leverStart a rh P V ≤ D) {n : ℕ} (hN : hearings P D V ≤ (n : ℝ) + 1) : wearPower a 0 n ≤ rh := by
  have h := (hearings_ge_iff (Nh := a / rh) hP hV).2 hD
  exact lever_below hrh (h.trans hN)

/-- No depth cap, for the closed form at the hearing count. -/
theorem lever_no_cap_wearAt {a rh P D V : ℝ} (ha : 0 ≤ a) (hrh : 0 < rh) (hP : 0 < P) (hV : 0 < V)
    (hD : leverStart a rh P V ≤ D) : wearAt a 0 P D V ≤ rh := by
  have h := (hearings_ge_iff (Nh := a / rh) hP hV).2 hD
  rw [wearAt_lever]
  have h0 : 0 ≤ a / rh := div_nonneg ha hrh.le
  rcases eq_or_lt_of_le (h0.trans h) with h' | h'
  · rw [← h', div_zero]
    exact hrh.le
  · rw [div_le_iff₀ h']
    rw [div_le_iff₀ hrh] at h
    linarith

/-- **THE LEVER CHANGES THE LAW'S DOMAIN.** At any budget `P > 0` and wear level `r_h > 0` (`a ≥ 0`, `d2, V > 0`): as
built, every depth at which the wear at the budget is at most `r_h` lies at or below `depthCap r_h d2 P V`; with the
lever (`d2 = 0`), every depth from `leverStart a r_h P V` on is such a depth. The budget `P` is the same input in both
halves: what changes is the set of depths, not how the budget enters. -/
theorem lever_changes_domain {a d2 rh P V : ℝ} (ha : 0 ≤ a) (hd : 0 < d2) (hrh : 0 < rh) (hP : 0 < P)
    (hV : 0 < V) :
    {D : ℝ | wearAt a d2 P D V ≤ rh} ⊆ Set.Iic (depthCap rh d2 P V) ∧
      Set.Ici (leverStart a rh P V) ⊆ {D : ℝ | wearAt a 0 P D V ≤ rh} := by
  constructor
  · intro D hD
    simp only [Set.mem_setOf_eq] at hD
    simp only [Set.mem_Iic]
    by_contra hc
    have := depth_cap_wearAt ha hd hP hV hrh.le (not_le.mp hc)
    linarith
  · intro D hD
    exact lever_no_cap_wearAt ha hrh hP hV hD

/-! ## Bounded theorem-graph surface -/

def node_wear_at_budget : NodeMeta :=
  { decl := ``wear_at_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "THE WEAR AT THE BUDGET: a key heard at least N = 16 P (D - 1)/V times and stepped by every learning write has off-cue power at least (16 d2 P/(3V)) (D - 1) - d2/2",
    paper := "WearHorizon.lean; KeyWear.lean (wearPower_ge_line); d1247_rung128/sources/law_mechanism_first.md section 4.2 item 6",
    imports := ["the hearing count N = 16 P (D - 1)/V (the report's count; a measurement)",
                "the organism's keys follow KeyWear's recursion (DESIGN 11.225, 11.230; measured)"] }

def node_line_strictMono : NodeMeta :=
  { decl := ``line_strictMono, rung := 0, kind := .proven, root := .mathematics,
    title := "At a fixed budget the as-built wear's lower line is strictly increasing in the depth with slope 16 d2 P/(3V): the wear grows at least linearly in the depth",
    paper := "WearHorizon.lean" }

def node_depth_cap : NodeMeta :=
  { decl := ``depth_cap, rung := 0, kind := .proven, root := .mathematics,
    title := "THE DEPTH CAP: past the depth 1 + V (3 r_h/d2 + 3/2)/(16 P) the as-built wear of a key heard at least N(P, D) times exceeds any level r_h",
    paper := "WearHorizon.lean; law_mechanism_first.md section 3",
    imports := ["the hearing count N = 16 P (D - 1)/V (measurement)"] }

def node_depth_cap_wearAt : NodeMeta :=
  { decl := ``depth_cap_wearAt, rung := 0, kind := .proven, root := .mathematics,
    title := "The depth cap for KeyWear's closed form evaluated at the real hearing count 16 P (D - 1)/V",
    paper := "WearHorizon.lean" }

def node_depthCap_strictAnti : NodeMeta :=
  { decl := ``depthCap_strictAnti, rung := 0, kind := .proven, root := .mathematics,
    title := "A LARGER BUDGET LOWERS THE CAP: for r_h >= 0 the depth cap is strictly decreasing in the budget P",
    paper := "WearHorizon.lean" }

def node_budget_cap : NodeMeta :=
  { decl := ``budget_cap, rung := 0, kind := .proven, root := .mathematics,
    title := "The as-built age clause as a budget: at depth D > 1, past the budget V (3 r_h/d2 + 3/2)/(16 (D - 1)) the wear exceeds r_h (the report's P_h)",
    paper := "WearHorizon.lean; law_mechanism_first.md section 3" }

def node_hearings_ge_iff : NodeMeta :=
  { decl := ``hearings_ge_iff, rung := 0, kind := .proven, root := .mathematics,
    title := "A key is heard at least N_h times exactly at the depths D >= 1 + V N_h/(16 P)",
    paper := "WearHorizon.lean" }

def node_horizon_depth_as_reported : NodeMeta :=
  { decl := ``horizon_depth_as_reported, rung := 0, kind := .proven, root := .unrooted,
    title := "At V = 16, N_h = 8000 hearings and P in [90, 100] the horizon depth 1 + V N_h/(16 P) lies between 81 and 89.9 back (the report's 'about 85')",
    paper := "WearHorizon.lean; law_mechanism_first.md section 3",
    imports := ["receipt: V = 16 filler cues once the vocabulary is full; N_h about 8000 hearings from DESIGN 11.233's 32-back stretches; P* about 90-100 (the report's arithmetic)"] }

def node_lever_at_budget : NodeMeta :=
  { decl := ``lever_at_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEVER AT THE BUDGET: with no step on the key rows (d2 = 0) the wear of a key heard N(P, D) times is a/N(P, D)",
    paper := "WearHorizon.lean; KeyWear.lean (wearPower_no_write); v15/DESIGN.md 11.233" }

def node_lever_antitone_depth : NodeMeta :=
  { decl := ``lever_antitone_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the lever the wear at the budget is antitone in the depth",
    paper := "WearHorizon.lean" }

def node_lever_antitone_budget : NodeMeta :=
  { decl := ``lever_antitone_budget, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the lever the wear at the budget is antitone in the budget",
    paper := "WearHorizon.lean" }

def node_lever_below : NodeMeta :=
  { decl := ``lever_below, rung := 0, kind := .proven, root := .mathematics,
    title := "Under the lever a key heard at least a/r_h times has wear at most r_h, for any r_h > 0",
    paper := "WearHorizon.lean" }

def node_lever_no_cap : NodeMeta :=
  { decl := ``lever_no_cap, rung := 0, kind := .proven, root := .mathematics,
    title := "NO DEPTH CAP UNDER THE LEVER: past the depth 1 + V (a/r_h)/(16 P) the wear of a key heard at least N(P, D) times stays at or below r_h at every depth",
    paper := "WearHorizon.lean; law_mechanism_first.md section 3",
    imports := ["the hearing count N = 16 P (D - 1)/V (measurement)"] }

def node_lever_changes_domain : NodeMeta :=
  { decl := ``lever_changes_domain, rung := 0, kind := .proven, root := .mathematics,
    title := "THE LEVER CHANGES THE LAW'S DOMAIN: at any budget P, as built the depths with wear at most r_h are bounded by the depth cap; with the lever every depth past leverStart has wear at most r_h; the budget enters both the same way",
    paper := "WearHorizon.lean; law_mechanism_first.md section 3",
    imports := ["the hearing count N = 16 P (D - 1)/V (measurement)",
                "open: that the budget term P*(D) is the same with and without the lever is the report's expectation, not proven here"] }

end Foundation.Rung0.WearHorizon
