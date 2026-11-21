/-
Rung 0 (substrate) — THE PRICE OF LEARNING FAST: THREE STATEMENTS UNDER FIVE MEASURED LAWS (DESIGN 11.318).

A first-order learner moves its couplings by `K̇ = η m(K) · (signal)`: the rate `η` multiplies the drift and the
signal's noise alike. Three consequences, each stated here over finite sums:

A. DISSIPATION (thermodynamic length), FOR POSITIVE MOBILITIES `m e > 0`. A learning path of `n` writes of duration
   `dt` that moves the couplings by `ΔK` in the metric `1/m` dissipates at least `‖ΔK‖²/(η n dt)`
   (`dissipation_ge_distSq`), and at least
   `ℓ²/(η n dt)` for its path length `ℓ` (`dissipation_ge_length`); equality for equal steps
   (`dissipation_eq_of_const`). A dress translated at speed `v` dissipates `(Σ g²/m)/η · v²`
   (`translated_dress_power`): a drag `κ/η`. With energy balance this gives a two-term lower bound on a lifetime,
   `τ ≥ (γ₀ + κ/η) X²/ΔE` (`lifetime_ge_two_term`), and for a coasting body of mass `M` under that drag the
   distance `M η v₀/κ`, linear in the rate (`coast_hasDerivAt`, `coast_speed_law`, `coast_le`, `coast_tendsto`).
   The metric `1/m` grows without bound as a mobility goes to zero: moving a bond that is nearly dead costs without
   limit. At `m e = 0` Lean's division makes the term zero, so the sums are a dissipation and a drag only over bonds
   with `m e > 0`; the inequalities ask for it, `translated_dress_power` does not and says so (DESIGN 11.332).
B. FLUCTUATION (Lyapunov balance). A constant-gain learner `V ↦ (1 − w)² V + Q` rests at `Q/(w(2 − w))`
   (`lyapFixed_fixed`, `lyap_iterate`); when the noise enters through the gain (`Q = w² σ²`) this is `w σ²/(2 − w)`
   (`noise_through_gain`, = `RowAveraging.varFixed`), and lag times spread is `σ²(1 − w)/(2 − w)`, between
   `σ²(1 − w)/2` and `σ²/2` (`lag_times_spread_bounds`); with the relaxation time `1/(−log(1 − w))` of the mean in
   place of the lag, between `σ²(1 − w)/(2 − w)` and `σ²/(2 − w)` (`relax_times_spread_bounds`).
C. INFORMATION (the tracking floor). For ANY gain schedule, error recursion `V ↦ (1 − w)²(V + q) + w² σ²`
   (drift or wear `q` between observations, observation noise `σ²`) never goes below
   `P* = (√(q² + 4qσ²) − q)/2` once it starts above it (`track_floor`); KeyWear's key is one such schedule
   (`wearPower_ge_pstar`); every constant gain rests at or above `P*` (`constGainVar_ge_pstar`) with equality at the
   gain `(P* + q)/(P* + q + σ²)` (`constGainVar_eq_pstar_at_opt`); with no drift each observation adds at most `1/σ²`
   of information (`info_adds`) and no schedule beats the running mean (`every_schedule_ge_mean`).

SCOPE. Deterministic finite sums and second-moment recursions under the independence they state; no probability
space; no lattice or organism is derived here. Which law of the program instantiates which part, and with what
hypotheses, is in DESIGN 11.318 (first written by an Opus worker, 2026-11-19; statements read and compiled again
before it entered the library), not in this file. No single inequality covers the five laws: these are three.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.KeyWear
import Foundation.Rung0_Substrate.RowAveraging
import Foundation.Rung0_Substrate.ReadingBudget

namespace Foundation.Rung0.RateLaw

open Foundation.Meta
open Finset Filter
open scoped Topology

/-! ## A. Dissipation: distance squared over mobility times duration -/

section Dissipation

variable {κ ι : Type*}

/-- The dissipation of a learning path of `s.card` writes, each of duration `dt`, with steps `Δ j` on the bonds of
`B` under the mobility `η m e`: `Σ_j Σ_e (Δ j e)²/(η m_e dt)` (a step's rate is `Δ/dt`, its power
`Σ (Δ/dt)²/(η m)`, times `dt`). -/
noncomputable def dissipation (s : Finset κ) (B : Finset ι) (m : ι → ℝ) (η dt : ℝ) (Δ : κ → ι → ℝ) : ℝ :=
  ∑ j ∈ s, ∑ e ∈ B, Δ j e ^ 2 / (η * m e * dt)

/-- The squared distance between the path's ends in the metric `1/m`: `Σ_e (Σ_j Δ j e)²/m_e`. -/
noncomputable def distSq (s : Finset κ) (B : Finset ι) (m : ι → ℝ) (Δ : κ → ι → ℝ) : ℝ :=
  ∑ e ∈ B, (∑ j ∈ s, Δ j e) ^ 2 / m e

/-- The length of one step in the metric `1/m`. -/
noncomputable def stepLen (B : Finset ι) (m : ι → ℝ) (δ : ι → ℝ) : ℝ := Real.sqrt (∑ e ∈ B, δ e ^ 2 / m e)

theorem dissipation_eq (s : Finset κ) (B : Finset ι) (m : ι → ℝ) (η dt : ℝ) (Δ : κ → ι → ℝ) :
    dissipation s B m η dt Δ = (∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e) / (η * dt) := by
  unfold dissipation
  rw [Finset.sum_comm, Finset.sum_div]
  refine Finset.sum_congr rfl fun e _ => ?_
  rw [Finset.sum_div]
  refine Finset.sum_congr rfl fun j _ => ?_
  ring

/-- **DISTANCE SQUARED OVER MOBILITY TIMES DURATION.** For positive mobilities, rate and step duration, a path of
`n = s.card ≥ 1` writes dissipates at least `‖ΔK‖²_{1/m}/(η n dt)`. -/
theorem dissipation_ge_distSq (s : Finset κ) (B : Finset ι) (m : ι → ℝ) {η dt : ℝ} (Δ : κ → ι → ℝ)
    (hm : ∀ e ∈ B, 0 < m e) (hη : 0 < η) (hdt : 0 < dt) (hs : s.Nonempty) :
    distSq s B m Δ / (η * (s.card * dt)) ≤ dissipation s B m η dt Δ := by
  have hn : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have key : distSq s B m Δ ≤ s.card * ∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e := by
    unfold distSq
    rw [Finset.mul_sum]
    refine Finset.sum_le_sum fun e he => ?_
    have h1 := sq_sum_le_card_mul_sum_sq (s := s) (f := fun j => Δ j e)
    rw [← Finset.sum_div, mul_div_assoc']
    exact div_le_div_of_nonneg_right h1 (hm e he).le
  rw [dissipation_eq, div_le_div_iff₀ (by positivity) (by positivity)]
  calc distSq s B m Δ * (η * dt) ≤ (s.card * ∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e) * (η * dt) :=
        mul_le_mul_of_nonneg_right key (by positivity)
    _ = (∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e) * (η * (s.card * dt)) := by ring

/-- **EQUALITY FOR EQUAL STEPS.** If every write takes the same step `δ`, the dissipation is exactly
`‖ΔK‖²/(η n dt)`: the straight path at constant speed. -/
theorem dissipation_eq_of_const (s : Finset κ) (B : Finset ι) (m : ι → ℝ) {η dt : ℝ} (δ : ι → ℝ)
    (hη : 0 < η) (hdt : 0 < dt) (hs : s.Nonempty) (hm : ∀ e ∈ B, m e ≠ 0) :
    dissipation s B m η dt (fun _ => δ) = distSq s B m (fun _ => δ) / (η * (s.card * dt)) := by
  have hn : (s.card : ℝ) ≠ 0 := by exact_mod_cast hs.card_pos.ne'
  rw [dissipation_eq]
  unfold distSq
  simp only [Finset.sum_const, nsmul_eq_mul, Finset.sum_div]
  refine Finset.sum_congr rfl fun e he => ?_
  have := hm e he
  field_simp

/-- **PATH LENGTH SQUARED OVER MOBILITY TIMES DURATION.** The same with the path's length in place of the chord. -/
theorem dissipation_ge_length (s : Finset κ) (B : Finset ι) (m : ι → ℝ) {η dt : ℝ} (Δ : κ → ι → ℝ)
    (hm : ∀ e ∈ B, 0 < m e) (hη : 0 < η) (hdt : 0 < dt) (hs : s.Nonempty) :
    (∑ j ∈ s, stepLen B m (Δ j)) ^ 2 / (η * (s.card * dt)) ≤ dissipation s B m η dt Δ := by
  have hn : (0 : ℝ) < s.card := by exact_mod_cast hs.card_pos
  have hsq : ∀ j ∈ s, stepLen B m (Δ j) ^ 2 = ∑ e ∈ B, Δ j e ^ 2 / m e := fun j _ =>
    Real.sq_sqrt (Finset.sum_nonneg fun e he => div_nonneg (sq_nonneg _) (hm e he).le)
  have h1 := sq_sum_le_card_mul_sum_sq (s := s) (f := fun j => stepLen B m (Δ j))
  rw [Finset.sum_congr rfl hsq, Finset.sum_comm] at h1
  rw [dissipation_eq, div_le_div_iff₀ (by positivity) (by positivity)]
  calc (∑ j ∈ s, stepLen B m (Δ j)) ^ 2 * (η * dt)
      ≤ (s.card * ∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e) * (η * dt) :=
        mul_le_mul_of_nonneg_right h1 (by positivity)
    _ = (∑ e ∈ B, ∑ j ∈ s, Δ j e ^ 2 / m e) * (η * (s.card * dt)) := by ring

/-- **A TRANSLATED DRESS COSTS A DRAG κ/η.** Bonds that change at `−v g_e` (a dress of gradient `g` carried at speed
`v`) dissipate `(Σ g²/m)/η · v²` under the mobility `η m`.

No hypothesis asks that a mobility `m e` or the rate `η` is positive. Where `m e = 0` (a dead bond) Lean's division
gives zero on both sides, so the identity holds and says nothing about that bond: it adds no drag here, although a
bond of zero mobility cannot change at the rate `−v g e` at all. The sum is a drag only over bonds with `m e > 0`
(DESIGN 11.332). -/
theorem translated_dress_power (B : Finset ι) (m g : ι → ℝ) (η v : ℝ) :
    ∑ e ∈ B, (v * g e) ^ 2 / (η * m e) = (∑ e ∈ B, g e ^ 2 / m e) / η * v ^ 2 := by
  rw [Finset.sum_div, Finset.sum_mul]
  refine Finset.sum_congr rfl fun e _ => ?_
  ring

/-- **ONE SUM, TWO LAWS (the drag half).** A dress of gradient `g` carried at speed `v` under a first-order rule of
rate `η` (mobility one) dissipates `Σ (v g)²/η`; the drag coefficient, that power over `v²`, times the rate is `Σ g²`. -/
theorem drag_rate_eq_sum (B : Finset ι) (g : ι → ℝ) {η v : ℝ} (hη : η ≠ 0) (hv : v ≠ 0) :
    η * ((∑ e ∈ B, (v * g e) ^ 2 / η) / v ^ 2) = ∑ e ∈ B, g e ^ 2 := by
  have h : ∑ e ∈ B, (v * g e) ^ 2 / η = v ^ 2 / η * ∑ e ∈ B, g e ^ 2 := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun e _ => by ring
  rw [h]; field_simp

/-- **ONE SUM, TWO LAWS (the inertia half).** If the couplings have inertia `μ`, the same dress carried at speed `v`
holds the kinetic energy `Σ (μ/2)(v g)²`; the inertia it adds, twice that over `v²`, per unit `μ` is the same `Σ g²`.
So the first-order rule's drag times its rate and the second-order rule's added inertia per unit of coupling
inertia are one number, read off the dress at rest (DESIGN 11.316: 0.002303 and 0.002255 against 0.002286). -/
theorem added_inertia_eq_sum (B : Finset ι) (g : ι → ℝ) {μ v : ℝ} (hμ : μ ≠ 0) (hv : v ≠ 0) :
    2 * (∑ e ∈ B, μ / 2 * (v * g e) ^ 2) / (μ * v ^ 2) = ∑ e ∈ B, g e ^ 2 := by
  have h : ∑ e ∈ B, μ / 2 * (v * g e) ^ 2 = μ / 2 * v ^ 2 * ∑ e ∈ B, g e ^ 2 := by
    rw [Finset.mul_sum]; exact Finset.sum_congr rfl fun e _ => by ring
  rw [h]; field_simp

end Dissipation

/-- **THE TWO-TERM LOWER BOUND ON A LIFETIME.** A move of a defect by `X` in time `τ` whose phase part dissipates at
least `ℓ_θ²/τ` and whose coupling part at least `ℓ_K²/(η τ)` (the bounds above), with lengths at least `√γ₀ X` and
`√κ X`, paid for by a released energy `ΔE ≥ W_θ + W_K`, takes at least `(γ₀ + κ/η) X²/ΔE`. -/
theorem lifetime_ge_two_term {γ₀ κ η X τ ΔE Wθ WK ℓθ ℓK : ℝ} (hη : 0 < η) (hτ : 0 < τ) (hE : 0 < ΔE)
    (hWθ : ℓθ ^ 2 / τ ≤ Wθ) (hWK : ℓK ^ 2 / (η * τ) ≤ WK)
    (hℓθ : γ₀ * X ^ 2 ≤ ℓθ ^ 2) (hℓK : κ * X ^ 2 ≤ ℓK ^ 2) (hbal : Wθ + WK ≤ ΔE) :
    (γ₀ + κ / η) * X ^ 2 / ΔE ≤ τ := by
  have h1 : γ₀ * X ^ 2 / τ ≤ ℓθ ^ 2 / τ := div_le_div_of_nonneg_right hℓθ hτ.le
  have h2 : κ * X ^ 2 / (η * τ) ≤ ℓK ^ 2 / (η * τ) := div_le_div_of_nonneg_right hℓK (by positivity)
  have hsplit : (γ₀ + κ / η) * X ^ 2 / τ = γ₀ * X ^ 2 / τ + κ * X ^ 2 / (η * τ) := by
    field_simp
  have h3 : (γ₀ + κ / η) * X ^ 2 / τ ≤ ΔE := by linarith
  rw [div_le_iff₀ hτ] at h3
  rw [div_le_iff₀ hE]
  linarith

/-- The bound is `τ₀ + c/η` with `τ₀ = γ₀ X²/ΔE`, `c = κ X²/ΔE`, and `c/τ₀ = κ/γ₀` whatever the geometry. -/
theorem two_term_split (γ₀ κ η X ΔE : ℝ) :
    (γ₀ + κ / η) * X ^ 2 / ΔE = γ₀ * X ^ 2 / ΔE + κ * X ^ 2 / ΔE / η := by ring

/-! ### A coasting body under the learning drag: the distance is linear in the rate -/

/-- Position of a body of mass `M` kicked to `v₀` under the drag `κ/η`. -/
noncomputable def coastX (M η κ v₀ t : ℝ) : ℝ := M * η * v₀ / κ * (1 - Real.exp (-(κ / (M * η) * t)))

/-- Its speed. -/
noncomputable def coastV (M η κ v₀ t : ℝ) : ℝ := v₀ * Real.exp (-(κ / (M * η) * t))

theorem coast_hasDerivAt {M η κ : ℝ} (v₀ : ℝ) (hM : 0 < M) (hη : 0 < η) (hκ : 0 < κ) (t : ℝ) :
    HasDerivAt (coastX M η κ v₀) (coastV M η κ v₀ t) t := by
  have h1 : HasDerivAt (fun s : ℝ => -(κ / (M * η) * s)) (-(κ / (M * η))) t := by
    have h := (hasDerivAt_id t).const_mul (-(κ / (M * η)))
    convert h using 1
    · funext s; simp [neg_mul]
    · simp
  have h2 := ((h1.exp).const_sub 1).const_mul (M * η * v₀ / κ)
  unfold coastX coastV
  convert h2 using 1
  field_simp

/-- **THE DRAG LAW.** `M v' = −(κ/η) v`. -/
theorem coast_speed_law {M η κ : ℝ} (v₀ : ℝ) (hM : 0 < M) (hη : 0 < η) (t : ℝ) :
    HasDerivAt (coastV M η κ v₀) (-(κ / η) / M * coastV M η κ v₀ t) t := by
  have h1 : HasDerivAt (fun s : ℝ => -(κ / (M * η) * s)) (-(κ / (M * η))) t := by
    have h := (hasDerivAt_id t).const_mul (-(κ / (M * η)))
    convert h using 1
    · funext s; simp [neg_mul]
    · simp
  have h2 := (h1.exp).const_mul v₀
  unfold coastV
  convert h2 using 1
  field_simp

/-- The body never passes `M η v₀/κ`. -/
theorem coast_le {M η κ v₀ t : ℝ} (hM : 0 < M) (hη : 0 < η) (hκ : 0 < κ) (hv : 0 ≤ v₀) :
    coastX M η κ v₀ t ≤ M * η * v₀ / κ := by
  unfold coastX
  have h0 : 0 ≤ M * η * v₀ / κ := by positivity
  have he : 0 < Real.exp (-(κ / (M * η) * t)) := Real.exp_pos _
  nlinarith

/-- **THE DISTANCE.** The body comes to rest at `M η v₀/κ`: linear in the rate. -/
theorem coast_tendsto {M η κ v₀ : ℝ} (hM : 0 < M) (hη : 0 < η) (hκ : 0 < κ) :
    Tendsto (coastX M η κ v₀) atTop (𝓝 (M * η * v₀ / κ)) := by
  have ha : 0 < κ / (M * η) := by positivity
  have h1 : Tendsto (fun t : ℝ => Real.exp (-(κ / (M * η) * t))) atTop (𝓝 0) :=
    Real.tendsto_exp_neg_atTop_nhds_zero.comp (tendsto_id.const_mul_atTop ha)
  have h2 := (h1.const_sub 1).const_mul (M * η * v₀ / κ)
  have h3 : Tendsto (fun t => M * η * v₀ / κ * (1 - Real.exp (-(κ / (M * η) * t)))) atTop
      (𝓝 (M * η * v₀ / κ)) := by simpa using h2
  exact h3

theorem coast_range_linear (M η κ v₀ c : ℝ) : M * (c * η) * v₀ / κ = c * (M * η * v₀ / κ) := by ring

/-! ## B. Fluctuation: the Lyapunov balance of a constant-gain learner -/

/-- One write's second moment: the error shrinks by `1 − w` and gains the noise `Q`. -/
def lyapStep (w Q V : ℝ) : ℝ := (1 - w) ^ 2 * V + Q

/-- The resting second moment `Q/(w(2 − w))`. -/
noncomputable def lyapFixed (w Q : ℝ) : ℝ := Q / (w * (2 - w))

theorem lyapFixed_fixed {w Q : ℝ} (h0 : 0 < w) (h2 : w < 2) : lyapStep w Q (lyapFixed w Q) = lyapFixed w Q := by
  unfold lyapStep lyapFixed
  have : (2 - w) ≠ 0 := by linarith
  field_simp
  ring

theorem lyap_iterate {w Q : ℝ} (h0 : 0 < w) (h2 : w < 2) (V₀ : ℝ) (n : ℕ) :
    (lyapStep w Q)^[n] V₀ - lyapFixed w Q = ((1 - w) ^ 2) ^ n * (V₀ - lyapFixed w Q) := by
  induction n with
  | zero => simp
  | succ n ih =>
    rw [Function.iterate_succ_apply', pow_succ]
    have hf := lyapFixed_fixed (Q := Q) h0 h2
    have : lyapStep w Q ((lyapStep w Q)^[n] V₀) - lyapStep w Q (lyapFixed w Q) =
        (1 - w) ^ 2 * ((lyapStep w Q)^[n] V₀ - lyapFixed w Q) := by unfold lyapStep; ring
    rw [hf] at this
    rw [this, ih]
    ring

/-- **NOISE THROUGH THE GAIN.** When the signal's noise `σ²` enters multiplied by the gain (`Q = w² σ²`), the
resting second moment is `w σ²/(2 − w)`: proportional to the rate for small rates. It is `RowAveraging.varFixed`. -/
theorem noise_through_gain {w : ℝ} (σ2 : ℝ) (h0 : 0 < w) (h2 : w < 2) :
    lyapFixed w (w ^ 2 * σ2) = w * σ2 / (2 - w) ∧
      lyapFixed w (w ^ 2 * σ2) = Foundation.Rung0.RowAveraging.varFixed w σ2 := by
  have h : lyapFixed w (w ^ 2 * σ2) = w * σ2 / (2 - w) := by
    unfold lyapFixed
    have : (2 - w) ≠ 0 := by linarith
    field_simp
  exact ⟨h, by rw [h]; rfl⟩

/-- **LAG TIMES SPREAD.** The steady lag of the mean behind a unit ramp is `(1 − w)/w` writes; times the resting
spread it is `σ²(1 − w)/(2 − w)`, between `σ²(1 − w)/2` and `σ²/2`: free of the rate to first order. -/
theorem lag_times_spread_bounds {w σ2 : ℝ} (h0 : 0 < w) (h1 : w ≤ 1) (hσ : 0 ≤ σ2) :
    lyapFixed w (w ^ 2 * σ2) * ((1 - w) / w) = σ2 * (1 - w) / (2 - w) ∧
      σ2 * (1 - w) / 2 ≤ lyapFixed w (w ^ 2 * σ2) * ((1 - w) / w) ∧
        lyapFixed w (w ^ 2 * σ2) * ((1 - w) / w) ≤ σ2 / 2 := by
  have hw2 : 0 < 2 - w := by linarith
  have he : lyapFixed w (w ^ 2 * σ2) * ((1 - w) / w) = σ2 * (1 - w) / (2 - w) := by
    rw [(noise_through_gain σ2 h0 (by linarith)).1]
    field_simp
  refine ⟨he, ?_, ?_⟩
  · rw [he, div_le_div_iff₀ (by norm_num) hw2]
    have : 0 ≤ σ2 * (1 - w) := mul_nonneg hσ (by linarith)
    nlinarith
  · rw [he, div_le_div_iff₀ hw2 (by norm_num)]
    nlinarith

/-- **RELAXATION TIME TIMES SPREAD.** With the mean's relaxation time `1/(−log(1 − w))` (writes per e-fold, which
`ReadingBudget.writesNeeded` multiplies by the log-gap) in place of the lag: between `σ²(1 − w)/(2 − w)` and
`σ²/(2 − w)`. -/
theorem relax_times_spread_bounds {w σ2 : ℝ} (h0 : 0 < w) (h1 : w < 1) (hσ : 0 ≤ σ2) :
    σ2 * (1 - w) / (2 - w) ≤ lyapFixed w (w ^ 2 * σ2) * (1 / -Real.log (1 - w)) ∧
      lyapFixed w (w ^ 2 * σ2) * (1 / -Real.log (1 - w)) ≤ σ2 / (2 - w) := by
  obtain ⟨hlo, hhi⟩ := Foundation.Rung0.ReadingBudget.neg_log_one_sub_bounds h1
  have hL : 0 < -Real.log (1 - w) := lt_of_lt_of_le h0 hlo
  have hw2 : 0 < 2 - w := by linarith
  rw [(noise_through_gain σ2 h0 (by linarith)).1]
  have e : w * σ2 / (2 - w) * (1 / -Real.log (1 - w)) = σ2 / (2 - w) * (w / -Real.log (1 - w)) := by ring
  rw [e]
  have hA : 0 ≤ σ2 / (2 - w) := div_nonneg hσ hw2.le
  constructor
  · have hb : 1 - w ≤ w / -Real.log (1 - w) := by
      rw [le_div_iff₀ hL]
      have h1w : 0 < 1 - w := by linarith
      have := mul_le_mul_of_nonneg_left hhi h1w.le
      rw [mul_div_cancel₀ _ h1w.ne'] at this
      linarith
    calc σ2 * (1 - w) / (2 - w) = σ2 / (2 - w) * (1 - w) := by ring
      _ ≤ σ2 / (2 - w) * (w / -Real.log (1 - w)) := mul_le_mul_of_nonneg_left hb hA
  · have hb : w / -Real.log (1 - w) ≤ 1 := by rw [div_le_one hL]; exact hlo
    calc σ2 / (2 - w) * (w / -Real.log (1 - w)) ≤ σ2 / (2 - w) * 1 := mul_le_mul_of_nonneg_left hb hA
      _ = σ2 / (2 - w) := mul_one _

/-- **DRAG TIMES SPREAD IS RATE-FREE (continuous time, the linear learner `K̇ = −η h (K − K*) + η ξ`).** Its drag on
a carried dress is `κ/η`, its resting variance `η D/(2h)`, its relaxation time `1/(η h)`: drag × variance and
relaxation time × variance do not depend on `η`. -/
theorem rate_free_products {κ η D h : ℝ} (hη : η ≠ 0) (hh : h ≠ 0) :
    κ / η * (η * D / (2 * h)) = κ * D / (2 * h) ∧ 1 / (η * h) * (η * D / (2 * h)) = D / (2 * h ^ 2) := by
  constructor <;> field_simp

/-! ## C. Information: no gain schedule tracks below the Riccati floor -/

/-- One observation's step for any gain `w`: drift or wear `q`, then a fresh reading of noise `σ²` at weight `w`. -/
def trackStep (q σ2 w V : ℝ) : ℝ := (1 - w) ^ 2 * (V + q) + w ^ 2 * σ2

/-- **THE BEST WEIGHT.** For `P ≥ 0`, `σ² > 0` and any `w`: `(1 − w)² P + w² σ² ≥ P σ²/(P + σ²)`, equality at
`w = P/(P + σ²)`. -/
theorem gain_step_ge {P σ2 : ℝ} (w : ℝ) (hP : 0 ≤ P) (hσ : 0 < σ2) :
    P * σ2 / (P + σ2) ≤ (1 - w) ^ 2 * P + w ^ 2 * σ2 := by
  have hS : 0 < P + σ2 := by linarith
  rw [div_le_iff₀ hS]
  nlinarith [sq_nonneg ((P + σ2) * w - P)]

/-- The Riccati floor `P* = (√(q² + 4 q σ²) − q)/2`. -/
noncomputable def pstar (q σ2 : ℝ) : ℝ := (Real.sqrt (q ^ 2 + 4 * q * σ2) - q) / 2

theorem pstar_quad {q σ2 : ℝ} (hq : 0 ≤ q) (hσ : 0 ≤ σ2) : pstar q σ2 ^ 2 + q * pstar q σ2 = q * σ2 := by
  have hs : Real.sqrt (q ^ 2 + 4 * q * σ2) ^ 2 = q ^ 2 + 4 * q * σ2 := Real.sq_sqrt (by positivity)
  unfold pstar
  linear_combination (1 / 4 : ℝ) * hs

theorem pstar_nonneg {q σ2 : ℝ} (hq : 0 ≤ q) (hσ : 0 ≤ σ2) : 0 ≤ pstar q σ2 := by
  unfold pstar
  have : q ≤ Real.sqrt (q ^ 2 + 4 * q * σ2) := by
    rw [Real.le_sqrt hq (by positivity)]
    nlinarith [mul_nonneg hq hσ]
  linarith

theorem pstar_le {q σ2 : ℝ} (hq : 0 ≤ q) (hσ : 0 ≤ σ2) : pstar q σ2 ≤ σ2 := by
  have hquad := pstar_quad hq hσ
  have h0 := pstar_nonneg hq hσ
  by_contra h
  push Not at h
  nlinarith [mul_le_mul_of_nonneg_left h.le hq]

/-- One step from at or above the floor stays at or above it, whatever the weight. -/
theorem trackStep_ge_pstar {q σ2 : ℝ} (hq : 0 ≤ q) (hσ : 0 < σ2) (w : ℝ) {V : ℝ} (hV : pstar q σ2 ≤ V) :
    pstar q σ2 ≤ trackStep q σ2 w V := by
  have h0 := pstar_nonneg hq hσ.le
  have hquad := pstar_quad hq hσ.le
  have hle := pstar_le hq hσ.le
  have hVq : 0 ≤ V + q := by linarith
  have h1 := gain_step_ge w hVq hσ
  have h2 : pstar q σ2 ≤ (V + q) * σ2 / (V + q + σ2) := by
    rw [le_div_iff₀ (by linarith)]
    nlinarith [mul_le_mul_of_nonneg_right hV (by linarith : (0 : ℝ) ≤ σ2 - pstar q σ2)]
  unfold trackStep
  linarith

/-- **THE TRACKING FLOOR.** Whatever the weights `w n`, an error that starts at or above `P*` stays there. -/
theorem track_floor {q σ2 : ℝ} (hq : 0 ≤ q) (hσ : 0 < σ2) (w V : ℕ → ℝ)
    (hrec : ∀ n, V (n + 1) = trackStep q σ2 (w n) (V n)) (h0 : pstar q σ2 ≤ V 0) (n : ℕ) :
    pstar q σ2 ≤ V n := by
  induction n with
  | zero => exact h0
  | succ n ih => rw [hrec]; exact trackStep_ge_pstar hq hσ (w n) ih

/-- **KEYWEAR'S KEY IS ONE SCHEDULE.** The running-mean key stepped by the write (`KeyWear.wearPower`, weight
`1/(n + 2)`, wear `d2`, hearing noise `a`) never has off-cue power below `P*(d2, a)`. -/
theorem wearPower_ge_pstar {a d2 : ℝ} (ha : 0 < a) (hd : 0 ≤ d2) (n : ℕ) :
    pstar d2 a ≤ Foundation.Rung0.KeyWear.wearPower a d2 n := by
  refine track_floor hd ha (fun n => 1 / ((n : ℝ) + 2)) (Foundation.Rung0.KeyWear.wearPower a d2) ?_ ?_ n
  · intro k
    have h2 : ((k : ℝ) + 2) ≠ 0 := by positivity
    simp only [Foundation.Rung0.KeyWear.wearPower, trackStep]
    field_simp
    ring
  · simp only [Foundation.Rung0.KeyWear.wearPower]
    exact pstar_le hd ha.le

/-- The resting error of a constant gain with drift: `((1 − w)² q + w² σ²)/(w(2 − w))`. -/
noncomputable def constGainVar (q σ2 w : ℝ) : ℝ := ((1 - w) ^ 2 * q + w ^ 2 * σ2) / (w * (2 - w))

theorem constGainVar_fixed {q σ2 w : ℝ} (h0 : 0 < w) (h2 : w < 2) :
    trackStep q σ2 w (constGainVar q σ2 w) = constGainVar q σ2 w := by
  unfold trackStep constGainVar
  have : (2 - w) ≠ 0 := by linarith
  field_simp
  ring

/-- **EVERY CONSTANT GAIN RESTS AT OR ABOVE THE FLOOR.** -/
theorem constGainVar_ge_pstar {q σ2 w : ℝ} (hq : 0 ≤ q) (hσ : 0 < σ2) (h0 : 0 < w) (h2 : w < 2) :
    pstar q σ2 ≤ constGainVar q σ2 w := by
  set V := constGainVar q σ2 w with hVdef
  have hV0 : 0 ≤ V := by
    rw [hVdef]; unfold constGainVar
    apply div_nonneg (by positivity)
    have : 0 < 2 - w := by linarith
    positivity
  have hfix := constGainVar_fixed (q := q) (σ2 := σ2) h0 h2
  rw [← hVdef] at hfix
  have h1 := gain_step_ge w (by linarith : 0 ≤ V + q) hσ
  have hle : (V + q) * σ2 / (V + q + σ2) ≤ V := by unfold trackStep at hfix; linarith
  rw [div_le_iff₀ (by linarith)] at hle
  have hquad := pstar_quad hq hσ.le
  have hp0 := pstar_nonneg hq hσ.le
  by_contra h
  push Not at h
  nlinarith [mul_pos (by linarith : 0 < pstar q σ2 - V) (by linarith : 0 < V + pstar q σ2 + q)]

/-- **AND THE BEST CONSTANT GAIN REACHES IT.** At `w* = (P* + q)/(P* + q + σ²)` the resting error is `P*`. -/
theorem constGainVar_eq_pstar_at_opt {q σ2 : ℝ} (hq : 0 < q) (hσ : 0 < σ2) :
    constGainVar q σ2 ((pstar q σ2 + q) / (pstar q σ2 + q + σ2)) = pstar q σ2 := by
  have hp0 := pstar_nonneg hq.le hσ.le
  have hquad := pstar_quad hq.le hσ.le
  set P := pstar q σ2
  have hS : 0 < P + q + σ2 := by linarith
  set w := (P + q) / (P + q + σ2) with hw
  have hw0 : 0 < w := by rw [hw]; exact div_pos (by linarith) hS
  have hw1 : w < 1 := by rw [hw, div_lt_one hS]; linarith
  -- P is a fixed point of the step at w, and the fixed point is unique
  have hPfix : trackStep q σ2 w P = P := by
    unfold trackStep
    rw [hw]
    field_simp
    linear_combination (-(P + q + σ2)) * hquad
  have hVfix := constGainVar_fixed (q := q) (σ2 := σ2) hw0 (by linarith)
  have hc : (1 - (1 - w) ^ 2) * (constGainVar q σ2 w - P) = 0 := by
    have : trackStep q σ2 w (constGainVar q σ2 w) - trackStep q σ2 w P =
        (1 - w) ^ 2 * (constGainVar q σ2 w - P) := by unfold trackStep; ring
    rw [hVfix, hPfix] at this
    linarith
  have hne : 1 - (1 - w) ^ 2 ≠ 0 := by nlinarith
  have := (mul_eq_zero.1 hc).resolve_left hne
  linarith

/-! ### No drift: information adds, and the running mean is the best schedule -/

/-- **EACH OBSERVATION ADDS AT MOST `1/σ²` OF INFORMATION.** -/
theorem info_adds {σ2 V : ℝ} (w : ℝ) (hσ : 0 < σ2) (hV : 0 < V) :
    0 < trackStep 0 σ2 w V ∧ 1 / trackStep 0 σ2 w V ≤ 1 / V + 1 / σ2 := by
  have h1 := gain_step_ge w hV.le hσ
  have hpos : 0 < V * σ2 / (V + σ2) := by positivity
  have ht : trackStep 0 σ2 w V = (1 - w) ^ 2 * V + w ^ 2 * σ2 := by unfold trackStep; ring
  rw [ht]
  refine ⟨lt_of_lt_of_le hpos h1, ?_⟩
  calc 1 / ((1 - w) ^ 2 * V + w ^ 2 * σ2) ≤ 1 / (V * σ2 / (V + σ2)) := one_div_le_one_div_of_le hpos h1
    _ = 1 / V + 1 / σ2 := by field_simp; ring

/-- **NO SCHEDULE BEATS THE RUNNING MEAN.** From one reading (`V 0 = σ²`), whatever the weights, the error after
`n` more is at least `σ²/(n + 1)`, which the running mean attains (`KeyWear.wearPower_no_write`). -/
theorem every_schedule_ge_mean {σ2 : ℝ} (hσ : 0 < σ2) (w V : ℕ → ℝ)
    (hrec : ∀ n, V (n + 1) = trackStep 0 σ2 (w n) (V n)) (h0 : V 0 = σ2) (n : ℕ) :
    σ2 / ((n : ℝ) + 1) ≤ V n := by
  have key : ∀ n : ℕ, 0 < V n ∧ 1 / V n ≤ ((n : ℝ) + 1) / σ2 := by
    intro n
    induction n with
    | zero => rw [h0]; exact ⟨hσ, by simp⟩
    | succ k ih =>
      obtain ⟨hpos, hinfo⟩ := info_adds (w k) hσ ih.1
      rw [hrec]
      refine ⟨hpos, ?_⟩
      calc 1 / trackStep 0 σ2 (w k) (V k) ≤ 1 / V k + 1 / σ2 := hinfo
        _ ≤ ((k : ℝ) + 1) / σ2 + 1 / σ2 := by linarith [ih.2]
        _ = (((k + 1 : ℕ) : ℝ) + 1) / σ2 := by push_cast; ring
  obtain ⟨hpos, hinfo⟩ := key n
  rw [div_le_iff₀ (by positivity)]
  rw [div_le_div_iff₀ hpos hσ] at hinfo
  linarith

/-! ### The measured constants -/

/-- **THE FLOOR AS MEASURED.** With KeyWear's fitted `A = 1.01`, `ρ = 2.572e-5` (`d2 = 3ρ`, `a = A − d2/6`;
DESIGN 11.225), the Riccati floor lies in `(0.00878, 0.00880)`, below the running mean's best
`2√(Aρ) − d2/2 ∈ (0.01015, 0.01016)`. -/
theorem floors_as_measured :
    (0.00878 : ℝ) < pstar (3 * 2572 / 100000000) (101 / 100 - 2572 / 200000000) ∧
      pstar (3 * 2572 / 100000000) (101 / 100 - 2572 / 200000000) < 0.00880 ∧
      (0.01015 : ℝ) < 2 * Real.sqrt (101 / 100 * (2572 / 100000000)) - 3 * 2572 / 100000000 / 2 ∧
      2 * Real.sqrt (101 / 100 * (2572 / 100000000)) - 3 * 2572 / 100000000 / 2 < 0.01016 := by
  unfold pstar
  refine ⟨?_, ?_, ?_, ?_⟩
  · have : (0.01763716 : ℝ) < Real.sqrt ((3 * 2572 / 100000000) ^ 2 +
        4 * (3 * 2572 / 100000000) * (101 / 100 - 2572 / 200000000)) := by
      rw [Real.lt_sqrt (by norm_num)]; norm_num
    linarith
  · have : Real.sqrt ((3 * 2572 / 100000000) ^ 2 +
        4 * (3 * 2572 / 100000000) * (101 / 100 - 2572 / 200000000)) < (0.01767716 : ℝ) := by
      rw [Real.sqrt_lt' (by norm_num)]; norm_num
    linarith
  · have : (0.0050965 : ℝ) < Real.sqrt (101 / 100 * (2572 / 100000000)) := by
      rw [Real.lt_sqrt (by norm_num)]; norm_num
    linarith
  · have : Real.sqrt (101 / 100 * (2572 / 100000000)) < (0.0050970 : ℝ) := by
      rw [Real.sqrt_lt' (by norm_num)]; norm_num
    linarith

/-! ## D. Any nonnegative averaging learner: spread against lag -/

/-- **THE LEGENDRE BOUND.** For weights `g ≥ 0` on a finite set of lags and any `a, b`, with `φ k ≥ a − b k` on the
set: `Σ g² ≥ 2a Σ g − 2b Σ k g − Σ φ²`. With `Σ g = 1` and mean lag `ℓ = Σ k g`, choosing `φ = (a − b k)⁺` with
`b = a/(3ℓ)` gives the triangular kernel's bound, `Σ g² ≳ 4/(9ℓ)` for large `ℓ` (pencil in ratelaw_opus.md). -/
theorem sumsq_ge_legendre (s : Finset ℕ) (g φ : ℕ → ℝ) (a b : ℝ) (hg : ∀ k ∈ s, 0 ≤ g k)
    (hφ : ∀ k ∈ s, a - b * k ≤ φ k) :
    2 * a * ∑ k ∈ s, g k - 2 * b * ∑ k ∈ s, (k : ℝ) * g k - ∑ k ∈ s, φ k ^ 2 ≤ ∑ k ∈ s, g k ^ 2 := by
  have h : ∀ k ∈ s, 2 * a * g k - 2 * b * ((k : ℝ) * g k) - φ k ^ 2 ≤ g k ^ 2 := by
    intro k hk
    have h1 := mul_le_mul_of_nonneg_left (hφ k hk) (hg k hk)
    nlinarith [sq_nonneg (g k - φ k)]
  have := Finset.sum_le_sum h
  rw [Finset.sum_sub_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum, ← Finset.mul_sum] at this
  linarith

/-- `6 Σ_{k<L} k² = L (L − 1)(2L − 1)`, over the reals. -/
theorem six_sum_sq (L : ℕ) : 6 * ∑ k ∈ Finset.range L, ((k : ℝ)) ^ 2 = (L : ℝ) * ((L : ℝ) - 1) * (2 * (L : ℝ) - 1) := by
  induction L with
  | zero => simp
  | succ n ih =>
    rw [Finset.sum_range_succ, mul_add, ih]
    push_cast
    ring

/-- `Σ_{k<L} (a − a k/L)² = a² (L + 1)(2L + 1)/(6L)` for `L ≥ 1`: the triangular kernel's square sum. -/
theorem tri_sum_sq {L : ℕ} (hL : 1 ≤ L) (a : ℝ) :
    ∑ k ∈ Finset.range L, (a - a / L * k) ^ 2 = a ^ 2 * (((L : ℝ) + 1) * (2 * L + 1) / (6 * L)) := by
  have hL1 : (1 : ℝ) ≤ L := by exact_mod_cast hL
  have hL0 : (L : ℝ) ≠ 0 := ne_of_gt (by linarith)
  have h1 : ∑ k ∈ Finset.range L, (k : ℝ) = (L : ℝ) * ((L : ℝ) - 1) / 2 := by
    have := Finset.sum_range_id_mul_two L
    have h2 : ((∑ k ∈ Finset.range L, k : ℕ) : ℝ) * 2 = (L : ℝ) * ((L : ℝ) - 1) := by
      rw [← Nat.cast_ofNat, ← Nat.cast_mul, this]
      rcases Nat.eq_zero_or_pos L with h | h
      · simp [h]
      · rw [Nat.cast_mul, Nat.cast_sub h]; push_cast; ring
    push_cast at h2
    linarith
  have h2 := six_sum_sq L
  have e : ∀ k : ℕ, (a - a / L * k) ^ 2 = a ^ 2 - 2 * a ^ 2 / L * k + a ^ 2 / L ^ 2 * (k : ℝ) ^ 2 := by
    intro k; field_simp; ring
  simp only [e, Finset.sum_add_distrib, Finset.sum_sub_distrib, Finset.sum_const, Finset.card_range, nsmul_eq_mul,
    ← Finset.mul_sum, h1]
  have h3 : ∑ k ∈ Finset.range L, ((k : ℝ)) ^ 2 = (L : ℝ) * ((L : ℝ) - 1) * (2 * (L : ℝ) - 1) / 6 := by
    rw [← h2]; ring
  rw [h3]
  field_simp
  ring

/-- **SPREAD AGAINST LAG, FOR ANY NONNEGATIVE AVERAGER.** A learner whose estimate is `Σ g_k y_{n−k}` with weights
`g ≥ 0` summing to one (an averager of past readings, each with independent noise `σ²`) has noise `σ² Σ g²` and lags a
unit ramp by `ℓ = Σ k g_k`. For every integer `L ≥ ℓ`, `Σ g² ≥ (1 − ℓ/L)² · 6L/((L + 1)(2L + 1))`; at `L ≈ 3ℓ` this
is about `4/(9ℓ)`: spread × lag ≥ about `(4/9) σ²`, the triangular kernel's value. A first-order learner (a fixed
step) has spread × lag `σ²(1 − w)/(2 − w) → σ²/2`, 9/8 of it (`lag_times_spread_bounds`). -/
theorem spread_lag_bound {L : ℕ} (hL : 1 ≤ L) (s : Finset ℕ) (g : ℕ → ℝ) (hg : ∀ k ∈ s, 0 ≤ g k)
    (h1 : ∑ k ∈ s, g k = 1) (hℓ : ∑ k ∈ s, (k : ℝ) * g k ≤ L) :
    (1 - (∑ k ∈ s, (k : ℝ) * g k) / L) ^ 2 / (((L : ℝ) + 1) * (2 * L + 1) / (6 * L)) ≤ ∑ k ∈ s, g k ^ 2 := by
  have hLr : (1 : ℝ) ≤ L := by exact_mod_cast hL
  have hL0 : (0 : ℝ) < L := by linarith
  set ℓ := ∑ k ∈ s, (k : ℝ) * g k
  set c := ((L : ℝ) + 1) * (2 * L + 1) / (6 * L) with hc
  have hc0 : 0 < c := by positivity
  have hu : 0 ≤ 1 - ℓ / L := by rw [sub_nonneg, div_le_one hL0]; exact hℓ
  set a := (1 - ℓ / L) / c
  have ha : 0 ≤ a := div_nonneg hu hc0.le
  set φ : ℕ → ℝ := fun k => max (a - a / L * k) 0
  have hφ : ∀ k ∈ s, a - a / L * k ≤ φ k := fun k _ => le_max_left _ _
  have hleg := sumsq_ge_legendre s g φ a (a / L) hg hφ
  -- the φ's square sum over s is at most the triangle's
  have hφ0 : ∀ k, L ≤ k → φ k = 0 := by
    intro k hk
    have hk' : (L : ℝ) ≤ k := by exact_mod_cast hk
    apply max_eq_right
    have : a / L * L ≤ a / L * k := mul_le_mul_of_nonneg_left hk' (div_nonneg ha hL0.le)
    rw [div_mul_cancel₀ a hL0.ne'] at this
    linarith
  have hsum : ∑ k ∈ s, φ k ^ 2 ≤ ∑ k ∈ Finset.range L, (a - a / L * k) ^ 2 := by
    calc ∑ k ∈ s, φ k ^ 2 = ∑ k ∈ s.filter (· < L), φ k ^ 2 := by
          rw [Finset.sum_filter_of_ne]
          intro k _ hne
          by_contra hlt
          exact hne (by rw [hφ0 k (not_lt.1 hlt)]; ring)
      _ ≤ ∑ k ∈ Finset.range L, φ k ^ 2 := by
          apply Finset.sum_le_sum_of_subset_of_nonneg
          · intro k hk; simp only [Finset.mem_filter] at hk; exact Finset.mem_range.2 hk.2
          · intro _ _ _; exact sq_nonneg _
      _ ≤ ∑ k ∈ Finset.range L, (a - a / L * k) ^ 2 := by
          apply Finset.sum_le_sum
          intro k hk
          have hk' : (k : ℝ) < L := by exact_mod_cast Finset.mem_range.1 hk
          have hpos : 0 ≤ a - a / L * k := by
            have : a / L * k ≤ a / L * L := mul_le_mul_of_nonneg_left hk'.le (div_nonneg ha hL0.le)
            rw [div_mul_cancel₀ a hL0.ne'] at this
            linarith
          simp only [φ, max_eq_left hpos, le_refl]
  rw [tri_sum_sq hL a] at hsum
  rw [h1] at hleg
  have hval : 2 * a * 1 - 2 * (a / L) * ℓ - a ^ 2 * c = (1 - ℓ / L) ^ 2 / c := by
    simp only [a]
    field_simp
    ring
  have hfin : (1 - ℓ / L) ^ 2 / c ≤ ∑ k ∈ s, g k ^ 2 := by
    rw [← hval]
    linarith
  exact hfin

/-! ### Registry records -/

def node_dissipation_ge_distSq : NodeMeta :=
  { decl := ``dissipation_ge_distSq, rung := 0, kind := .proven, root := .mathematics,
    title := "DISTANCE SQUARED OVER MOBILITY TIMES DURATION: a path of n writes that moves the couplings by ΔK dissipates at least ‖ΔK‖²/(η n dt) in the metric 1/m, with equality for equal steps, for positive mobilities m (the metric diverges as a mobility goes to zero); a dress carried at speed v dissipates (Σ g²/m)/η · v², a drag κ/η over the bonds of positive mobility (finite sums; no lattice is derived)",
    paper := "this file (RateLaw.lean); dissipation_ge_length, dissipation_eq_of_const, translated_dress_power, lifetime_ge_two_term; DESIGN 11.318" }

def node_added_inertia_eq_sum : NodeMeta :=
  { decl := ``added_inertia_eq_sum, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a dress of fixed shape carried at a steady speed; couplings with mobility one (first-order rule) or with their own inertia (second-order rule)"],
    title := "ONE SUM, TWO LAWS: the first-order rule's drag times its rate, and the inertia a second-order rule adds per unit of coupling inertia, are both the sum of the squared gradient of the dress at rest",
    paper := "this file (RateLaw.lean); drag_rate_eq_sum, translated_dress_power; DESIGN 11.315 (line LINK), 11.316" }

def node_coast_tendsto : NodeMeta :=
  { decl := ``coast_tendsto, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a body of inertia M under the drag κ/η alone (a first-order rule's couplings following it)"],
    title := "A COASTING BODY UNDER THE LEARNING DRAG STOPS AFTER M η v₀/κ: the distance is linear in the rate",
    paper := "this file (RateLaw.lean); coast_hasDerivAt, coast_speed_law, coast_le, coast_range_linear; DESIGN 11.316, 11.318" }

def node_lag_times_spread_bounds : NodeMeta :=
  { decl := ``lag_times_spread_bounds, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: a fixed-gain learner whose second moment follows V ↦ (1 − w)²V + w²σ² (independent readings; no probability space)"],
    title := "LAG TIMES SPREAD DOES NOT DEPEND ON THE RATE TO FIRST ORDER: for a fixed gain w the resting spread times the lag behind a unit ramp is σ²(1 − w)/(2 − w), between σ²(1 − w)/2 and σ²/2",
    paper := "this file (RateLaw.lean); lyapFixed_fixed, lyap_iterate, noise_through_gain, relax_times_spread_bounds, rate_free_products; DESIGN 11.318" }

def node_track_floor : NodeMeta :=
  { decl := ``track_floor, rung := 0, kind := .proven, root := .mathematics,
    imports := ["the model: error V ↦ (1 − w)²(V + q) + w²σ², drift or wear q between readings of noise σ² (independence assumed, not derived)"],
    title := "THE TRACKING FLOOR: whatever the gains, an error that starts at or above P* = (√(q² + 4qσ²) − q)/2 stays there; a constant gain reaches it; with no drift no schedule beats the running mean; KeyWear's key is one schedule and sits above the floor",
    paper := "this file (RateLaw.lean); trackStep_ge_pstar, wearPower_ge_pstar, constGainVar_ge_pstar, constGainVar_eq_pstar_at_opt, info_adds, every_schedule_ge_mean, floors_as_measured; DESIGN 11.318" }

def node_spread_lag_bound : NodeMeta :=
  { decl := ``spread_lag_bound, rung := 0, kind := .proven, root := .mathematics,
    title := "SPREAD AGAINST LAG FOR ANY NONNEGATIVE AVERAGER: weights g ≥ 0 summing to one with mean lag ℓ ≤ L have Σ g² ≥ (1 − ℓ/L)²·6L/((L + 1)(2L + 1)), about 4/(9ℓ) at L = 3ℓ",
    paper := "this file (RateLaw.lean); sumsq_ge_legendre, tri_sum_sq, six_sum_sq; DESIGN 11.318" }

end Foundation.Rung0.RateLaw

