/-
Rung 0 (the depth law's reading) — THE BAND HAND-OFF. A BANK OF BANDS WHOSE RATES STEP BY 3 ALWAYS HAS ONE BAND INSIDE
A WINDOW OF RATIO 3. SO WITH ONE BAND ADDED PER FACTOR 3 OF DEPTH THE CONTEXT SHARE IS AT LEAST (7/8) w_min / B(D), AND
THE TRAINING BUDGET GROWS AS THE NUMBER OF BANDS: AT MOST LOGARITHMICALLY IN THE DEPTH. A FIXED BANK HAS A SLOW EDGE.

DepthLaw takes the reading's between-context share s²(D) as a hypothesis (H1) and its budget theorem
(`budget_scaling`) assumes that the rate follows a power law in the depth. The hand-off model (DESIGN 11.247, 11.254;
studies/d1247_rung128/sources/law_mechanism_first.md sections 2.2 and 4, a worker's report) says it does not: each of
the B bands (rate r_b = 1/(2·3^b)) carries about 1/B of the reading's power, and inside band b the between-context
share is (7/8) w(z_b), where z_b = (D − 1) r_b and w is a window: near zero once the strike's deviation has fallen
through the floor (z above about 1), small while the strikes of earlier trials still crowd the band (z small). Its
prediction held at 128 back on the development seeds (11.254, line C128-BAND).

DESIGN 11.266 (a post hoc look at stored traces, expectations written first, not blind): at 16, 24, 32, 64 and 128
back the band inside the window z ∈ [5/24, 5/8] has weight 0.21 to 0.30 (cell means; the smallest single run 0.16);
it carries the largest share at four of the five depths (0.90 of the largest at 32 back); every band holds 0.14 to
0.18 of the reading's power; and the weights of all bands and depths fall on one curve in z (rising to about 0.3 near
z = 0.3, at most 0.005 at the twenty points past z = 1). The sum of the six weights falls from 0.59 at 16 back to 0.40
at 128 back (96 per combination), where the band inside the window is the last one.

WHAT IS PROVEN (kernel-checked; Mathlib and the canon ReadingBudget, DepthLaw; no new axiom, no sorry):
* `exists_rung_in_window`: if `z₁ ≤ a`, `a / 3^B ≤ z₂` and `3 z₁ ≤ z₂`, some `a / 3^b` with `b ≤ B` lies in `[z₁, z₂]`.
* `window_sum_ge` (THE HAND-OFF): for a nonnegative window function with `w ≥ w_min` on `[z₁, z₂]`, the weights of the
  bands `b ≤ B` sum to at least `w_min` whenever the fastest band is past the window's lower edge and the slowest is
  not past its upper edge. `window_sum_eq_zero` (THE SLOW EDGE): if `w` vanishes above `z_cap`, every weight is zero
  once the slowest band is past `z_cap`.
* `schedule_arg_lt`, `schedule_sum_ge`: at DepthLaw's schedule (`bandSchedule`: six bands to 304 back, then one more
  per factor 3) the slowest band's argument is below 5/8 at every depth, so for a window with `3 z₁ ≤ z₂` and
  `5/8 ≤ z₂` the weights sum to at least `w_min` at every depth with `2 z₁ ≤ D − 1`.
* `budget_of_rate`: for a rate `0 < x_lo ≤ x ≤ x_hi < 1` the least budget lies between `L (1 − x_hi)/(8 x_hi)` and
  `L/(8 x_lo) + 1`, `L = log(t/(t − θ))` (ReadingBudget's `writesNeeded_bounds`).
* `band_budget` (THE BUDGET GROWS AT MOST AS THE NUMBER OF BANDS): if the share is at least `(7/8)/B(D)` times the
  bands' weights and the efficiency at least `ε₀`, the least budget is at most `L B(D)/(ε₀ η w_min) + 1`.
  `band_budget_ge`: if the share is at most `(7/8)/B(D) · S_max` and the efficiency at most `ε₁`, it is at least
  `L (1 − x_hi) B(D)/(ε₁ η S_max)` with `x_hi = ε₁ η S_max/(8 B(D))`.
* `bandSchedule_le_log`, `log_law` (THE LOG LAW): `B(D) ≤ 2 + log₃((D − 1)/(5/4))` once that logarithm is at least 4,
  so the least budget is at most `L (2 + log₃((D − 1)/(5/4)))/(ε₀ η w_min) + 1`.
* `as_built_window`: at 16, 24, 32, 64 and 128 back the bands 3, 3, 3, 4 and 5 are the ones inside `[5/24, 5/8]`;
  `six_band_edge`: with six bands the slowest band is past 5/8 at every depth above 304.

SCOPE (what is NOT shown). The window function is a hypothesis: its lower bound `w_min` on a window of ratio 3 whose
upper edge is at least 5/8, its dependence on z alone, and its form (the report's decay through the floor and
crowding by earlier trials; the statements `dev_closed`, `crowd_moments` and `between_share_block` of the report's
section 4.2 are not formalized). Equal band powers (each band 1/B of the reading) are measured at B = 6 only; no
organism with more than six bands has been run, so the schedule past 304 back is untested. The efficiency bounds
`ε₀ ≤ ε(D) ≤ ε₁` are hypotheses (the report takes the efficiency to depend on the learning stage only). K = 8. The
domain is a world whose interfering items recur; with ever-new items the interference grows with the depth
(ThermalReading's `share_bound_tendsto_zero`). The budget is DepthLaw's certificate budget (the LMS mean's writes),
an upper model of the organism's, which is measured. `window_sum_ge` bounds the sum by one band's weight: it does not
give the measured sum (0.40 to 0.59), and it says nothing at depths below the window's lower edge. `as_built_window`
is arithmetic about which band is inside the window; the weights are measurements (11.266, post hoc).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.ReadingBudget
import Foundation.Rung0_Substrate.DepthLaw

namespace Foundation.Rung0.BandHandoff

open Foundation.Meta

/-- **A LADDER OF RATIO 3 HAS A RUNG IN EVERY WINDOW OF RATIO 3.** If `z₁ ≤ a`, the last rung `a / 3^B` is at most `z₂`
and `3 z₁ ≤ z₂`, some rung `a / 3^b`, `b ≤ B`, lies in `[z₁, z₂]`. -/
theorem exists_rung_in_window {a z₁ z₂ : ℝ} (h3 : 3 * z₁ ≤ z₂) (B : ℕ) (hlo : z₁ ≤ a) (hhi : a / 3 ^ B ≤ z₂) :
    ∃ b, b ≤ B ∧ z₁ ≤ a / 3 ^ b ∧ a / 3 ^ b ≤ z₂ := by
  induction B with
  | zero => exact ⟨0, le_refl 0, by simpa using hlo, by simpa using hhi⟩
  | succ B ih =>
    by_cases h : z₁ ≤ a / 3 ^ (B + 1)
    · exact ⟨B + 1, le_refl _, h, hhi⟩
    · have hlt : a / 3 ^ (B + 1) < z₁ := not_le.mp h
      have e : a / 3 ^ B = 3 * (a / 3 ^ (B + 1)) := by rw [pow_succ]; field_simp
      obtain ⟨b, hb, h1, h2⟩ := ih (by rw [e]; linarith)
      exact ⟨b, Nat.le_succ_of_le hb, h1, h2⟩

/-- **THE HAND-OFF.** Bands of rates `r₀ / 3^b`, `b ≤ B`, each carrying the window weight `w (r_b n)` of a nonnegative
window function that is at least `w_min` on `[z₁, z₂]`, `3 z₁ ≤ z₂`: whenever the fastest band is past the window's
lower edge (`z₁ ≤ a`, `a = r₀ n`) and the slowest is not past its upper edge (`a / 3^B ≤ z₂`), the bands' weights sum
to at least `w_min`. One band is always in the window; which one changes with the depth. -/
theorem window_sum_ge {w : ℝ → ℝ} {a z₁ z₂ wmin : ℝ} (hw0 : ∀ z, 0 ≤ w z)
    (hwin : ∀ z, z₁ ≤ z → z ≤ z₂ → wmin ≤ w z) (h3 : 3 * z₁ ≤ z₂) (B : ℕ) (hlo : z₁ ≤ a)
    (hhi : a / 3 ^ B ≤ z₂) : wmin ≤ ∑ b ∈ Finset.range (B + 1), w (a / 3 ^ b) := by
  obtain ⟨b, hb, h1, h2⟩ := exists_rung_in_window h3 B hlo hhi
  calc wmin ≤ w (a / 3 ^ b) := hwin _ h1 h2
    _ ≤ ∑ b ∈ Finset.range (B + 1), w (a / 3 ^ b) :=
        Finset.single_le_sum (f := fun b => w (a / 3 ^ b)) (fun i _ => hw0 _)
          (Finset.mem_range.mpr (Nat.lt_succ_of_le hb))

/-- **A FIXED BANK HAS A SLOW EDGE.** If the window function vanishes above `z_cap`, then once the slowest band is
past it (`z_cap < a / 3^B`) every band's weight is zero. -/
theorem window_sum_eq_zero {w : ℝ → ℝ} {a zcap : ℝ} (ha : 0 ≤ a) (hcap : ∀ z, zcap < z → w z = 0) (B : ℕ)
    (hpast : zcap < a / 3 ^ B) : ∑ b ∈ Finset.range (B + 1), w (a / 3 ^ b) = 0 := by
  refine Finset.sum_eq_zero fun b hb => hcap _ (lt_of_lt_of_le hpast ?_)
  have hbB : b ≤ B := Nat.lt_succ_iff.mp (Finset.mem_range.mp hb)
  exact div_le_div_of_nonneg_left ha (by positivity) (pow_le_pow_right₀ (by norm_num) hbB)

/-- The as-built ladder at the depth law's schedule: with rates `1/(2·3^b)` and `B(D) = bandSchedule D` bands, the
slowest band's argument `(D − 1)/(2·3^(B(D)−1))` is below `5/8` at every depth. -/
theorem schedule_arg_lt (D : ℕ) : ((D : ℝ) - 1) / 2 / 3 ^ (DepthLaw.bandSchedule D - 1) < 5 / 8 := by
  have h := DepthLaw.bandSchedule_reaches D
  have hpos : (0 : ℝ) < 3 ^ (DepthLaw.bandSchedule D - 1) := by positivity
  rw [div_lt_iff₀ hpos]
  linarith

/-- **THE HAND-OFF AT THE SCHEDULE.** With one band per factor 3 of depth (`bandSchedule`), a window `[z₁, z₂]` with
`3 z₁ ≤ z₂` and `5/8 ≤ z₂`, and a depth past the window's lower edge (`2 z₁ ≤ D − 1`), the bands' weights sum to at
least `w_min`: at every such depth. -/
theorem schedule_sum_ge {w : ℝ → ℝ} {z₁ z₂ wmin : ℝ} (hw0 : ∀ z, 0 ≤ w z)
    (hwin : ∀ z, z₁ ≤ z → z ≤ z₂ → wmin ≤ w z) (h3 : 3 * z₁ ≤ z₂) (hz2 : 5 / 8 ≤ z₂) (D : ℕ)
    (hD : 2 * z₁ ≤ (D : ℝ) - 1) :
    wmin ≤ ∑ b ∈ Finset.range (DepthLaw.bandSchedule D - 1 + 1), w (((D : ℝ) - 1) / 2 / 3 ^ b) :=
  window_sum_ge hw0 hwin h3 _ (by linarith) ((schedule_arg_lt D).le.trans hz2)

/-- **THE BUDGET FROM THE RATE, BOTH WAYS.** For a per-write rate `x` with `0 < x_lo ≤ x ≤ x_hi < 1`, the least budget
whose `8P` writes bring the mean match to `θ` lies between `L (1 − x_hi)/(8 x_hi)` and `L/(8 x_lo) + 1`,
`L = log(t/(t − θ))`. -/
theorem budget_of_rate {t θ xlo xhi x : ℝ} (hθ : 0 < θ) (hθt : θ < t) (hlo : 0 < xlo) (hx : xlo ≤ x)
    (hxhi : x ≤ xhi) (hhi1 : xhi < 1) :
    Real.log (t / (t - θ)) * (1 - xhi) / (8 * xhi) ≤ (DepthLaw.leastBudget (ReadingBudget.writesNeeded t θ x) : ℝ) ∧
      (DepthLaw.leastBudget (ReadingBudget.writesNeeded t θ x) : ℝ) ≤ Real.log (t / (t - θ)) / (8 * xlo) + 1 := by
  have hx0 : 0 < x := lt_of_lt_of_le hlo hx
  have hx1 : x < 1 := lt_of_le_of_lt hxhi hhi1
  have hL := ReadingBudget.log_gap_pos hθ hθt
  obtain ⟨hWlo, hWhi⟩ := ReadingBudget.writesNeeded_bounds hθ hθt hx0 hx1
  have hW0 : 0 ≤ ReadingBudget.writesNeeded t θ x := (ReadingBudget.writesNeeded_pos hθ hθt hx0 hx1).le
  have hspec := (DepthLaw.leastBudget_spec (ReadingBudget.writesNeeded t θ x)).1
  constructor
  · -- L (1 − x_hi)/x_hi ≤ L (1 − x)/x ≤ writesNeeded ≤ 8 · leastBudget
    have hmono : (1 - xhi) / xhi ≤ (1 - x) / x := by
      rw [div_le_div_iff₀ (lt_of_lt_of_le hx0 hxhi) hx0]; nlinarith
    have h1 : Real.log (t / (t - θ)) * ((1 - xhi) / xhi) ≤ Real.log (t / (t - θ)) * ((1 - x) / x) :=
      mul_le_mul_of_nonneg_left hmono hL.le
    have e1 : Real.log (t / (t - θ)) * (1 - xhi) / (8 * xhi)
        = Real.log (t / (t - θ)) * ((1 - xhi) / xhi) / 8 := by
      have : xhi ≠ 0 := (lt_of_lt_of_le hx0 hxhi).ne'
      field_simp
    have e2 : Real.log (t / (t - θ)) * ((1 - x) / x) = Real.log (t / (t - θ)) * (1 - x) / x := by ring
    rw [e1]; linarith
  · have h1 : ReadingBudget.writesNeeded t θ x ≤ Real.log (t / (t - θ)) / xlo :=
      hWhi.trans (div_le_div_of_nonneg_left hL.le hlo hx)
    have hne : xlo ≠ 0 := hlo.ne'
    have e : Real.log (t / (t - θ)) / xlo = 8 * (Real.log (t / (t - θ)) / (8 * xlo)) := by field_simp
    have hceil := Nat.ceil_lt_add_one (show 0 ≤ ReadingBudget.writesNeeded t θ x / 8 by positivity)
    unfold DepthLaw.leastBudget
    linarith

/-- The schedule's band count is at most `2 + log₃((D − 1)/(5/4))` once that logarithm is at least 4 (`D ≥ 103`). -/
theorem bandSchedule_le_log {D : ℕ} (hD : 4 ≤ Real.logb 3 (((D : ℝ) - 1) / (5 / 4))) :
    (DepthLaw.bandSchedule D : ℝ) ≤ 2 + Real.logb 3 (((D : ℝ) - 1) / (5 / 4)) := by
  have hceil := Nat.ceil_lt_add_one (show 0 ≤ Real.logb 3 (((D : ℝ) - 1) / (5 / 4)) by linarith)
  unfold DepthLaw.bandSchedule
  rw [Nat.cast_max]
  refine max_le (by push_cast; linarith) ?_
  push_cast; linarith

/-- **THE BUDGET GROWS AT MOST AS THE NUMBER OF BANDS.** `K = 8`; each of the `B(D) = bandSchedule D` bands carries
`1/B(D)` of the reading's power and, inside it, the between-context share `(7/8) w_b`, so the share is at least
`(7/8)/B(D) · ∑_b w ((D − 1)/(2·3^b))`. With a window `[z₁, z₂]` (`3 z₁ ≤ z₂`, `5/8 ≤ z₂`) on which `w ≥ w_min > 0`
and an efficiency `ε(D) ≥ ε₀ > 0`, the least budget at the rate `x(D) = ε(D) η s²(D)/7` is at most
`L B(D)/(ε₀ η w_min) + 1` at every depth past the window's lower edge. -/
theorem band_budget {t θ ε0 η wmin z₁ z₂ : ℝ} {w : ℝ → ℝ} (ε s2 : ℕ → ℝ) (hθ : 0 < θ) (hθt : θ < t)
    (hε0 : 0 < ε0) (hη : 0 < η) (hwmin : 0 < wmin) (hw0 : ∀ z, 0 ≤ w z)
    (hwin : ∀ z, z₁ ≤ z → z ≤ z₂ → wmin ≤ w z) (h3 : 3 * z₁ ≤ z₂) (hz2 : 5 / 8 ≤ z₂) (hε : ∀ D, ε0 ≤ ε D)
    (hs : ∀ D : ℕ, 7 / 8 / (DepthLaw.bandSchedule D : ℝ)
      * ∑ b ∈ Finset.range (DepthLaw.bandSchedule D - 1 + 1), w (((D : ℝ) - 1) / 2 / 3 ^ b) ≤ s2 D)
    (hx1 : ∀ D, ε D * η * s2 D / 7 < 1) :
    ∀ D : ℕ, 2 * z₁ ≤ (D : ℝ) - 1 →
      (DepthLaw.leastBudget (ReadingBudget.writesNeeded t θ (ε D * η * s2 D / 7)) : ℝ) ≤
        Real.log (t / (t - θ)) * (DepthLaw.bandSchedule D : ℝ) / (ε0 * η * wmin) + 1 := by
  intro D hD
  have hB6 : (6 : ℝ) ≤ (DepthLaw.bandSchedule D : ℝ) := by
    unfold DepthLaw.bandSchedule; exact_mod_cast le_max_left _ _
  have hB : (0 : ℝ) < (DepthLaw.bandSchedule D : ℝ) := by linarith
  have hS := schedule_sum_ge hw0 hwin h3 hz2 D hD
  have hshare : 7 / 8 / (DepthLaw.bandSchedule D : ℝ) * wmin ≤ s2 D :=
    (mul_le_mul_of_nonneg_left hS (by positivity)).trans (hs D)
  have hs0 : 0 ≤ s2 D := le_trans (by positivity) hshare
  have hlo : 0 < ε0 * η * wmin / (8 * (DepthLaw.bandSchedule D : ℝ)) := by positivity
  have hx : ε0 * η * wmin / (8 * (DepthLaw.bandSchedule D : ℝ)) ≤ ε D * η * s2 D / 7 := by
    have h1 : ε0 * η * (7 / 8 / (DepthLaw.bandSchedule D : ℝ) * wmin) ≤ ε D * η * s2 D :=
      mul_le_mul (mul_le_mul_of_nonneg_right (hε D) hη.le) hshare (by positivity)
        (mul_nonneg (hε0.le.trans (hε D)) hη.le)
    have e : ε0 * η * wmin / (8 * (DepthLaw.bandSchedule D : ℝ))
        = ε0 * η * (7 / 8 / (DepthLaw.bandSchedule D : ℝ) * wmin) / 7 := by field_simp
    rw [e]; linarith
  have h := (budget_of_rate hθ hθt hlo hx le_rfl (hx1 D)).2
  have e2 : Real.log (t / (t - θ)) / (8 * (ε0 * η * wmin / (8 * (DepthLaw.bandSchedule D : ℝ))))
      = Real.log (t / (t - θ)) * (DepthLaw.bandSchedule D : ℝ) / (ε0 * η * wmin) := by field_simp
  rw [e2] at h
  exact h

/-- **THE LOG LAW.** Under `band_budget`'s hypotheses the least budget is at most
`L (2 + log₃((D − 1)/(5/4)))/(ε₀ η w_min) + 1` once `log₃((D − 1)/(5/4)) ≥ 4`: with one band added per factor 3 of
depth, the training a fixed accuracy needs grows at most logarithmically in the depth. -/
theorem log_law {t θ ε0 η wmin z₁ z₂ : ℝ} {w : ℝ → ℝ} (ε s2 : ℕ → ℝ) (hθ : 0 < θ) (hθt : θ < t)
    (hε0 : 0 < ε0) (hη : 0 < η) (hwmin : 0 < wmin) (hw0 : ∀ z, 0 ≤ w z)
    (hwin : ∀ z, z₁ ≤ z → z ≤ z₂ → wmin ≤ w z) (h3 : 3 * z₁ ≤ z₂) (hz2 : 5 / 8 ≤ z₂) (hε : ∀ D, ε0 ≤ ε D)
    (hs : ∀ D : ℕ, 7 / 8 / (DepthLaw.bandSchedule D : ℝ)
      * ∑ b ∈ Finset.range (DepthLaw.bandSchedule D - 1 + 1), w (((D : ℝ) - 1) / 2 / 3 ^ b) ≤ s2 D)
    (hx1 : ∀ D, ε D * η * s2 D / 7 < 1) :
    ∀ D : ℕ, 2 * z₁ ≤ (D : ℝ) - 1 → 4 ≤ Real.logb 3 (((D : ℝ) - 1) / (5 / 4)) →
      (DepthLaw.leastBudget (ReadingBudget.writesNeeded t θ (ε D * η * s2 D / 7)) : ℝ) ≤
        Real.log (t / (t - θ)) * (2 + Real.logb 3 (((D : ℝ) - 1) / (5 / 4))) / (ε0 * η * wmin) + 1 := by
  intro D hD hlog
  have h := band_budget ε s2 hθ hθt hε0 hη hwmin hw0 hwin h3 hz2 hε hs hx1 D hD
  have hL := ReadingBudget.log_gap_pos hθ hθt
  have hc : 0 < ε0 * η * wmin := by positivity
  have hmono : Real.log (t / (t - θ)) * (DepthLaw.bandSchedule D : ℝ) / (ε0 * η * wmin)
      ≤ Real.log (t / (t - θ)) * (2 + Real.logb 3 (((D : ℝ) - 1) / (5 / 4))) / (ε0 * η * wmin) :=
    div_le_div_of_nonneg_right (mul_le_mul_of_nonneg_left (bandSchedule_le_log hlog) hL.le) hc.le
  linarith

/-- **AND AT LEAST AS THE NUMBER OF BANDS.** If the share is at most `(7/8)/B(D) · S_max` (each band carries `1/B(D)`
of the reading's power; the bands' weights sum to at most `S_max`) and the efficiency is at most `ε₁`, the least budget
is at least `L (1 − x_hi) B(D)/(ε₁ η S_max)`, `x_hi = ε₁ η S_max/(8 B(D))`: every band added dilutes the share. -/
theorem band_budget_ge {t θ ε1 η Smax : ℝ} (ε s2 : ℕ → ℝ) (hθ : 0 < θ) (hθt : θ < t) (hη : 0 < η)
    (hε1 : 0 < ε1) (hSmax : 0 < Smax) (hεpos : ∀ D, 0 < ε D) (hε : ∀ D, ε D ≤ ε1) (hs0 : ∀ D, 0 < s2 D)
    (hs : ∀ D : ℕ, s2 D ≤ 7 / 8 / (DepthLaw.bandSchedule D : ℝ) * Smax)
    (hsmall : ∀ D : ℕ, ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ)) < 1) :
    ∀ D : ℕ, Real.log (t / (t - θ)) * (1 - ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ)))
        * (DepthLaw.bandSchedule D : ℝ) / (ε1 * η * Smax) ≤
      (DepthLaw.leastBudget (ReadingBudget.writesNeeded t θ (ε D * η * s2 D / 7)) : ℝ) := by
  intro D
  have hB6 : (6 : ℝ) ≤ (DepthLaw.bandSchedule D : ℝ) := by
    unfold DepthLaw.bandSchedule; exact_mod_cast le_max_left _ _
  have hB : (0 : ℝ) < (DepthLaw.bandSchedule D : ℝ) := by linarith
  have hx0 : 0 < ε D * η * s2 D / 7 := by have := hεpos D; have := hs0 D; positivity
  have hxhi : ε D * η * s2 D / 7 ≤ ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ)) := by
    have h1 : ε D * η * s2 D ≤ ε1 * η * (7 / 8 / (DepthLaw.bandSchedule D : ℝ) * Smax) :=
      mul_le_mul (mul_le_mul_of_nonneg_right (hε D) hη.le) (hs D) (hs0 D).le (by positivity)
    have e : ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ))
        = ε1 * η * (7 / 8 / (DepthLaw.bandSchedule D : ℝ) * Smax) / 7 := by field_simp
    rw [e]; linarith
  have h := (budget_of_rate hθ hθt hx0 le_rfl hxhi (hsmall D)).1
  have e2 : Real.log (t / (t - θ)) * (1 - ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ)))
        / (8 * (ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ))))
      = Real.log (t / (t - θ)) * (1 - ε1 * η * Smax / (8 * (DepthLaw.bandSchedule D : ℝ)))
        * (DepthLaw.bandSchedule D : ℝ) / (ε1 * η * Smax) := by field_simp
  rw [e2] at h
  exact h

/-- **AS BUILT: WHICH BAND IS IN THE WINDOW.** With rates `1/(2·3^b)`, the band whose argument `(D − 1)/(2·3^b)` lies in
`[5/24, 5/8]` is band 3 at 16, 24 and 32 back, band 4 at 64 back and band 5 at 128 back. -/
theorem as_built_window :
    (5 / 24 ≤ ((16 : ℝ) - 1) / 2 / 3 ^ 3 ∧ ((16 : ℝ) - 1) / 2 / 3 ^ 3 ≤ 5 / 8) ∧
      (5 / 24 ≤ ((24 : ℝ) - 1) / 2 / 3 ^ 3 ∧ ((24 : ℝ) - 1) / 2 / 3 ^ 3 ≤ 5 / 8) ∧
      (5 / 24 ≤ ((32 : ℝ) - 1) / 2 / 3 ^ 3 ∧ ((32 : ℝ) - 1) / 2 / 3 ^ 3 ≤ 5 / 8) ∧
      (5 / 24 ≤ ((64 : ℝ) - 1) / 2 / 3 ^ 4 ∧ ((64 : ℝ) - 1) / 2 / 3 ^ 4 ≤ 5 / 8) ∧
      (5 / 24 ≤ ((128 : ℝ) - 1) / 2 / 3 ^ 5 ∧ ((128 : ℝ) - 1) / 2 / 3 ^ 5 ≤ 5 / 8) := by
  norm_num

/-- **THE SIX-BAND EDGE.** With six bands the slowest band's argument `(D − 1)/(2·3^5)` is past `5/8` at every depth
above 304. -/
theorem six_band_edge {D : ℕ} (hD : 304 < D) : 5 / 8 < ((D : ℝ) - 1) / 2 / 3 ^ 5 := by
  have h : (305 : ℝ) ≤ (D : ℝ) := by exact_mod_cast hD
  rw [lt_div_iff₀ (by norm_num)]
  norm_num
  linarith

/-! ## Bounded theorem-graph surface -/

def node_exists_rung_in_window : NodeMeta :=
  { decl := ``exists_rung_in_window, rung := 0, kind := .proven, root := .mathematics,
    title := "A geometric ladder of ratio 3 has a rung in every window of ratio at least 3 that lies between its first and last rung",
    paper := "BandHandoff.lean" }

def node_window_sum_ge : NodeMeta :=
  { decl := ``window_sum_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "THE HAND-OFF: for bands whose rates step by 3 and a nonnegative window function that is at least w_min on a window of ratio 3, the bands' weights sum to at least w_min at every depth between the fastest band's entry and the slowest band's exit",
    paper := "BandHandoff.lean; v15/DESIGN.md 11.247, 11.254, 11.266" }

def node_window_sum_eq_zero : NodeMeta :=
  { decl := ``window_sum_eq_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A FIXED BANK HAS A SLOW EDGE: if the window function vanishes above z_cap, every band's weight is zero once the slowest band is past z_cap",
    paper := "BandHandoff.lean" }

def node_schedule_sum_ge : NodeMeta :=
  { decl := ``schedule_sum_ge, rung := 0, kind := .proven, root := .mathematics,
    title := "At the depth law's band schedule (one band per factor 3 of depth) the slowest band is inside any window whose upper edge is at least 5/8, so the weights sum to at least w_min at every depth past the window's lower edge",
    paper := "BandHandoff.lean; DepthLaw.lean" }

def node_budget_of_rate : NodeMeta :=
  { decl := ``budget_of_rate, rung := 0, kind := .proven, root := .mathematics,
    title := "The least training budget at a per-write rate x in [x_lo, x_hi] lies between L (1 - x_hi)/(8 x_hi) and L/(8 x_lo) + 1",
    paper := "BandHandoff.lean; ReadingBudget.lean" }

def node_band_budget : NodeMeta :=
  { decl := ``band_budget, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the window function and its lower bound w_min on a window of ratio 3 with upper edge at least 5/8 (hypothesis; measured 0.21 to 0.30 at 16 to 128 back, DESIGN 11.266, post hoc)",
                "equal band powers: each of the B(D) bands carries 1/B(D) of the reading's power (hypothesis; measured at six bands only)",
                "the efficiency is at least eps_0 at every depth (hypothesis; measured)",
                "DepthLaw's H2: the organism's rows follow the LMS mean at the rate x = eps eta s^2/7 (hypothesis)"],
    title := "THE BUDGET GROWS AT MOST AS THE NUMBER OF BANDS: with the hand-off's share (7/8) w_min / B(D), the least budget is at most L B(D)/(eps_0 eta w_min) + 1",
    paper := "BandHandoff.lean; DepthLaw.lean; v15/DESIGN.md 11.266" }

def node_band_budget_ge : NodeMeta :=
  { decl := ``band_budget_ge, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the share is at most (7/8) S_max / B(D) and the efficiency at most eps_1 (hypotheses)"],
    title := "The least budget is at least L (1 - x_hi) B(D)/(eps_1 eta S_max): every band added dilutes the share",
    paper := "BandHandoff.lean" }

def node_log_law : NodeMeta :=
  { decl := ``log_law, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the hypotheses of band_budget (the window function, equal band powers, the efficiency, DepthLaw's H2)",
                "open: no organism with more than six bands has been run; the schedule past 304 back is untested"],
    title := "THE LOG LAW: with one band added per factor 3 of depth, the least training budget is at most L (2 + log_3((D - 1)/(5/4)))/(eps_0 eta w_min) + 1: logarithmic in the depth",
    paper := "BandHandoff.lean; v15/DESIGN.md 11.213, 11.266" }

def node_as_built_window : NodeMeta :=
  { decl := ``as_built_window, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.266 (post hoc look at stored traces): the band inside the window carries weight 0.21 to 0.30 at 16, 24, 32, 64 and 128 back and the largest between-context share at four of the five depths"],
    title := "As built (rates 1/(2 3^b)): the band inside the window [5/24, 5/8] is band 3 at 16, 24 and 32 back, band 4 at 64 back and band 5 at 128 back",
    paper := "BandHandoff.lean; v15/DESIGN.md 11.266" }

def node_six_band_edge : NodeMeta :=
  { decl := ``six_band_edge, rung := 0, kind := .proven, root := .unrooted,
    imports := ["the as-built bank has six bands, the slowest of rate 1/486 (organism.py; DepthLaw's header)"],
    title := "With six bands the slowest band is past the window's upper edge 5/8 at every depth above 304: the hand-off's guarantee ends there",
    paper := "BandHandoff.lean; DepthLaw.lean" }

end Foundation.Rung0.BandHandoff
