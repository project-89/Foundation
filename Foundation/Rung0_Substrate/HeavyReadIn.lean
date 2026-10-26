/-
Rung 0 (the third read-in law: a heavy unit) — A UNIT OF STIFFNESS 1 AND MOBILITY μ AT TEMPERATURE T (STATIONARY
VARIANCE T, WHATEVER μ) CAN TAKE AT MOST A DEPOSIT μ τ d FROM AN INPUT d HELD FOR τ, AND FORGETS IT AS e^{−μ t}; ITS
INFORMATION ABOUT THE PAST INPUT IS AT MOST d² τ² e^{−2} / (T t²), WHATEVER ITS RATE, SO IT FALLS AS 1/t² AND THE LAG IT
CAN STILL TELL GROWS AS T^(−1/2). THE RATE μ = 1/t ATTAINS THE BOUND. THIS SITS BETWEEN THE NORMALIZED UNIT (1/t³,
LAG ∝ T^(−1/3)) AND THE ADDITIVE ONE (1/t, LAG ∝ 1/T) OF ReadInNoise.

THE MODEL: a heavy unit is a mass on a spring of stiffness 1 moving with mobility μ in a bath at temperature T:
dz = −μ (z − d u) dt + √(2 μ T) dW. Its stationary variance is T, independent of μ (equipartition): a heavy (slow) unit
is not quieter, only slower. An input d held for τ moves its mean by d (1 − e^{−μτ}) ≤ μ τ d; read t later the deposit
has decayed by e^{−μ t}. So the Fisher information about d is at most `heavyInfo d μ τ t T = (μ d τ)² e^{−2μt} / T`.
In the organism's discrete bank this is the gain 1 − a with noise sd √(T (1 − a²)) (stationary variance T): the d301d
heavy log-spaced bank (v15/DESIGN.md 11.80, the receipt below) separated histories 12 items back at TEMP 0.05, against 4
for the normalized bank and 16 for a capped additive one (64+ uncapped).

WHAT IS PROVEN (kernel-checked; Mathlib only; self-contained):
* `sq_mul_exp_neg_le`: x² e^{−x} ≤ 4 e^{−2} for x ≥ 0.
* `heavyInfo_le_inv_sq` (THE 1/t² LAW): whatever its mobility, a heavy unit carries at most d² τ² e^{−2} / (T t²) about
  an input d held for τ and read t later.
* `heavy_horizon`: if it still carries information I₀ > 0 at lag t, then t² ≤ d² τ² e^{−2} / (T I₀): the usable lag
  grows as T^(−1/2).
* `heavy_rate_optimal`: the unit whose rate is the reciprocal of the lag, μ = 1/t, attains the bound exactly: a
  log-spaced bank has a unit near the best rate for every lag.

SCOPE: one linear mode and thermal noise only; the deposit is bounded by its small-rate value μ τ d (an upper bound, so
the law is a ceiling). Interference from other items, the readout's pooling over units, and the cost of a heavy unit
(it must be driven by its full input, not a normalized share) are left to the experiment (d301d, DESIGN 11.80).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.HeavyReadIn

open Foundation.Meta

/-- The Fisher information a HEAVY unit (stiffness 1, mobility `μ`, stationary variance `T`) carries about an input `d`
held for `τ` and read `t` later: deposit at most `μ τ d`, decayed by `e^{−μ t}`, over the variance `T`. -/
noncomputable def heavyInfo (d μ τ t T : ℝ) : ℝ := (μ * d * τ) ^ 2 * Real.exp (-2 * μ * t) / T

/-- `x² e^{−x} ≤ 4 e^{−2}` for `x ≥ 0`. -/
theorem sq_mul_exp_neg_le {x : ℝ} (hx : 0 ≤ x) : x ^ 2 * Real.exp (-x) ≤ 4 * Real.exp (-2) := by
  have h := Real.add_one_le_exp (x / 2 - 1)
  have h0 : 0 ≤ x / 2 := by positivity
  have hsq : (x / 2) ^ 2 ≤ Real.exp (x / 2 - 1) ^ 2 := pow_le_pow_left₀ h0 (by linarith) 2
  rw [← Real.exp_nat_mul] at hsq
  have e1 : ((2 : ℕ) : ℝ) * (x / 2 - 1) = x - 2 := by push_cast; ring
  rw [e1] at hsq
  have hx2 : x ^ 2 ≤ 4 * Real.exp (x - 2) := by nlinarith
  calc x ^ 2 * Real.exp (-x) ≤ 4 * Real.exp (x - 2) * Real.exp (-x) :=
        mul_le_mul_of_nonneg_right hx2 (Real.exp_pos _).le
    _ = 4 * Real.exp (-2) := by rw [mul_assoc, ← Real.exp_add]; ring_nf

/-- **THE 1/t² LAW OF A HEAVY READ-IN.** Whatever its mobility, a heavy unit carries at most `d² τ² e^{−2} / (T t²)`. -/
theorem heavyInfo_le_inv_sq {d μ τ t T : ℝ} (hμ : 0 < μ) (ht : 0 < t) (hT : 0 < T) :
    heavyInfo d μ τ t T ≤ d ^ 2 * τ ^ 2 * Real.exp (-2) / (T * t ^ 2) := by
  unfold heavyInfo
  have key : μ ^ 2 * Real.exp (-2 * μ * t) ≤ Real.exp (-2) / t ^ 2 := by
    rw [le_div_iff₀ (by positivity)]
    have h := sq_mul_exp_neg_le (x := 2 * μ * t) (by positivity)
    have e : -(2 * μ * t) = -2 * μ * t := by ring
    rw [e] at h
    nlinarith [h]
  calc (μ * d * τ) ^ 2 * Real.exp (-2 * μ * t) / T
      = d ^ 2 * τ ^ 2 * (μ ^ 2 * Real.exp (-2 * μ * t)) / T := by ring
    _ ≤ d ^ 2 * τ ^ 2 * (Real.exp (-2) / t ^ 2) / T := by gcongr
    _ = d ^ 2 * τ ^ 2 * Real.exp (-2) / (T * t ^ 2) := by field_simp

/-- **A HEAVY BANK'S USABLE LAG GROWS AS T^(−1/2).** -/
theorem heavy_horizon {d μ τ t T I₀ : ℝ} (hμ : 0 < μ) (ht : 0 < t) (hT : 0 < T) (hI : 0 < I₀)
    (h : I₀ ≤ heavyInfo d μ τ t T) :
    t ^ 2 ≤ d ^ 2 * τ ^ 2 * Real.exp (-2) / (T * I₀) := by
  have hb := h.trans (heavyInfo_le_inv_sq hμ ht hT)
  rw [le_div_iff₀ (by positivity)] at hb
  rw [le_div_iff₀ (by positivity)]
  nlinarith [hb]

/-- **THE RATE 1/t ATTAINS THE BOUND.** The unit whose rate is the reciprocal of the lag carries exactly
`d² τ² e^{−2} / (T t²)`. -/
theorem heavy_rate_optimal {d τ t T : ℝ} (ht : 0 < t) :
    heavyInfo d (1 / t) τ t T = d ^ 2 * τ ^ 2 * Real.exp (-2) / (T * t ^ 2) := by
  unfold heavyInfo
  have e : -2 * (1 / t) * t = -2 := by field_simp
  rw [e]
  field_simp

/-! ## Bounded theorem-graph surface -/

def node_sq_mul_exp_neg_le : NodeMeta :=
  { decl := ``sq_mul_exp_neg_le, rung := 0, kind := .proven, root := .mathematics,
    title := "x^2 e^-x <= 4 e^-2 for x >= 0",
    paper := "HeavyReadIn.lean" }

def node_heavyInfo_le_inv_sq : NodeMeta :=
  { decl := ``heavyInfo_le_inv_sq, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.80, d301d: a heavy log-spaced bank (gain 1-a, noise sd sqrt(T(1-a^2))) separates histories 12 items back at TEMP 0.05 (normalized 4, capped additive 16, additive 64+)",
                "modelling correspondence: a heavy unit of stiffness 1 and mobility mu has stationary variance T independent of mu, deposit at most mu tau d, decay e^(-mu t)"],
    title := "A heavy unit carries at most d^2 tau^2 e^-2/(T t^2) about a past input whatever its rate: information falls as 1/t^2",
    paper := "HeavyReadIn.lean; v15/DESIGN.md 11.80" }

def node_heavy_horizon : NodeMeta :=
  { decl := ``heavy_horizon, rung := 0, kind := .proven, root := .unrooted,
    imports := ["receipt: DESIGN 11.80, d301d: a heavy log-spaced bank (gain 1-a, noise sd sqrt(T(1-a^2))) separates histories 12 items back at TEMP 0.05 (normalized 4, capped additive 16, additive 64+)"],
    title := "A heavy bank's usable lag grows as T^(-1/2), between the normalized bank's T^(-1/3) and the additive bank's 1/T",
    paper := "HeavyReadIn.lean; ReadInNoise.lean; v15/DESIGN.md 11.80" }

def node_heavy_rate_optimal : NodeMeta :=
  { decl := ``heavy_rate_optimal, rung := 0, kind := .proven, root := .mathematics,
    title := "The heavy unit whose rate is the reciprocal of the lag (mu = 1/t) attains the 1/t^2 bound exactly",
    paper := "HeavyReadIn.lean; v15/DESIGN.md 11.80" }

end Foundation.Rung0.HeavyReadIn
