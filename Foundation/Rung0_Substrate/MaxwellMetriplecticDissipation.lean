/-
Rung 0 (substrate) — THE MAXWELL STEP (PART 2 OF 3):
`su2Profile : CLRProfile` & DIRECT `S²` ASCENT, SIGNED-CLR NEUTRALITY OBSTRUCTION,
DUAL OPPONENT NONNEGATIVE CHANNELS & BESSEL VS. `R_gww` STATIONARY IGNORANCE,
PHYSICAL-TIME FAST DEPLETION & 3-TIER ARCHIVE COOLING CLOCK,
ACTIVITY–FATIGUE NON-GRADIENT OBSTRUCTIONS, ROTATING COMPLEX BELLS,
AND MULTI-THREAD LIVE-COUPLING PRECESSING CAP SEPARATION.

Part 2 of the Phase 2 Lean 4 formalization of `docs/MAXWELL_UNIFIED_DERIVATION.md` (Nodes 7–9 of 13):
  7. `su2_clr_profile_opponent_channels_and_signed_spine_obstruction` (`.rooted`, `spine_law_strict`)
  8. `physical_time_depletion_archive_sleep_and_spine_cooling_clock` (`.rooted`, `spine_law_strict`)
  9. `activity_fatigue_bells_and_live_context_cap_mathematics` (`.mathematics`, `standalone_mathematics`)

Strictly Rung 0 (zero Rung-2 imports), zero `sorry`, zero `admit`, zero `native_decide`,
standard Lean axioms `[propext, Classical.choice, Quot.sound]` only.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CliffordMotherPrimitive
import Foundation.Rung0_Substrate.LivingLLGGyrotropicCoherence
import Foundation.Rung0_Substrate.BellTransport

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.MaxwellMetriplecticDissipation

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.Spine
open Foundation.Rung0.SpineSU2
open Foundation.Rung0.SpineCoherenceAscent
open Foundation.Rung0.JointCoherenceAscent
open Foundation.Rung0.CliffordMotherPrimitive
open Foundation.Rung0.CrystallizedL2WitnessLattice
open Foundation.Rung0.ContinuousThoughtAndOscillatorRoutingLaws
open Foundation.Rung0.FiniteStepAlternatingCoherenceAscent
open Foundation.Rung0.LivingLLGGyrotropicCoherence
open Foundation.Bessel
open Filter Topology
open scoped BigOperators Matrix Quaternion RealInnerProductSpace

noncomputable section

/-! ## Section 1 — `su2Profile : CLRProfile`, Direct `S²` Ascent, Signed Obstruction & Opponent Channels -/

section SU2ProfileAndOpponentChannels

/-- Moment identity 1 via FTC-2 on `e^{x cos θ} sin(2θ)`:
`x * ∫₀^π e^{x cos θ} sin²θ cos θ dθ = π * I₂(x)`. -/
private lemma poisson_moment1 (x : ℝ) :
    x * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ =
      Real.pi * In 2 x := by
  have hIA : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (2 * θ))
      MeasureTheory.volume 0 Real.pi :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (2 * θ)).intervalIntegrable _ _
  have hIB : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * (Real.cos (2 * θ) * 2))
      MeasureTheory.volume 0 Real.pi :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * (Real.cos (2 * θ) * 2)).intervalIntegrable _ _
  have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) Real.pi,
      HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin (2 * y))
        (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (2 * θ) +
          Real.exp (x * Real.cos θ) * (Real.cos (2 * θ) * 2)) θ := by
    intro θ _
    have hs : HasDerivAt (fun y => Real.sin (2 * y)) (Real.cos (2 * θ) * 2) θ := by
      simpa only [mul_one, id_eq] using ((hasDerivAt_id θ).const_mul (2 : ℝ)).sin
    exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul hs
  have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)
  have hsin2π : Real.sin (2 * Real.pi) = 0 := by simp
  simp only [hsin2π, Real.sin_zero, mul_zero, sub_zero] at hftc
  rw [intervalIntegral.integral_add hIA hIB] at hftc
  have hA : ∫ θ in (0 : ℝ)..Real.pi,
        Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin (2 * θ) =
      -(2 * x) * ∫ θ in (0 : ℝ)..Real.pi,
        Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun θ _ => ?_
    rw [Real.sin_two_mul]; ring
  have hB : ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * (Real.cos (2 * θ) * 2) =
      2 * (Real.pi * In 2 x) := by
    unfold In
    have hπ : (Real.pi : ℝ) ≠ 0 := Real.pi_ne_zero
    have hcongr : ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * (Real.cos (2 * θ) * 2) =
        2 * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.cos ((2 : ℕ) * θ) := by
      rw [← intervalIntegral.integral_const_mul]
      refine intervalIntegral.integral_congr fun θ _ => by push_cast; ring
    rw [hcongr]
    field_simp [hπ]
  rw [hA, hB] at hftc
  linarith

/-- Moment identity 2 via FTC-2 on `e^{x cos θ} sin³θ`:
`x * ∫₀^π e^{x cos θ} sin⁴θ dθ = 3 * ∫₀^π e^{x cos θ} sin²θ cos θ dθ`. -/
private lemma poisson_moment2 (x : ℝ) :
    x * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 =
      3 * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ := by
  have hIA : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 3)
      MeasureTheory.volume 0 Real.pi :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 3).intervalIntegrable _ _
  have hIB : IntervalIntegrable
      (fun θ => Real.exp (x * Real.cos θ) * (3 * Real.sin θ ^ 2 * Real.cos θ))
      MeasureTheory.volume 0 Real.pi :=
    (by fun_prop : Continuous fun θ =>
      Real.exp (x * Real.cos θ) * (3 * Real.sin θ ^ 2 * Real.cos θ)).intervalIntegrable _ _
  have hd : ∀ θ ∈ Set.uIcc (0 : ℝ) Real.pi,
      HasDerivAt (fun y => Real.exp (x * Real.cos y) * Real.sin y ^ 3)
        (Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 3 +
          Real.exp (x * Real.cos θ) * (3 * Real.sin θ ^ 2 * Real.cos θ)) θ := by
    intro θ _
    have hs3 : HasDerivAt (fun y => Real.sin y ^ 3) (3 * Real.sin θ ^ 2 * Real.cos θ) θ := by
      simpa using (Real.hasDerivAt_sin θ).fun_pow 3
    exact (((Real.hasDerivAt_cos θ).const_mul x).exp).mul hs3
  have hftc := intervalIntegral.integral_eq_sub_of_hasDerivAt hd (hIA.add hIB)
  simp only [Real.sin_pi, Real.sin_zero, zero_pow (by norm_num : (3 : ℕ) ≠ 0), mul_zero,
    sub_zero] at hftc
  rw [intervalIntegral.integral_add hIA hIB] at hftc
  have hA : ∫ θ in (0 : ℝ)..Real.pi,
        Real.exp (x * Real.cos θ) * (x * -Real.sin θ) * Real.sin θ ^ 3 =
      -x * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun θ _ => by ring
  have hB : ∫ θ in (0 : ℝ)..Real.pi,
        Real.exp (x * Real.cos θ) * (3 * Real.sin θ ^ 2 * Real.cos θ) =
      3 * ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ := by
    rw [← intervalIntegral.integral_const_mul]
    refine intervalIntegral.integral_congr fun θ _ => by ring
  rw [hA, hB] at hftc
  linarith

/-- Variance / Cauchy–Schwarz non-negativity for the `SU(2)` Poisson measure:
`I₂(x)² ≤ I₁(x)² - (3 / x) I₁(x) I₂(x)` for all `x > 0`. -/
private lemma su2_poisson_variance_nonneg {x : ℝ} (hx : 0 < x) :
    0 ≤ In 1 x ^ 2 - (3 / x) * In 1 x * In 2 x - In 2 x ^ 2 := by
  let Z : ℝ := ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2
  let M1 : ℝ := ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ
  let M2 : ℝ := ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2
  have hZ : x * Z = Real.pi * In 1 x := by
    have hp := In_one_poisson x
    have hπ : (Real.pi : ℝ) ≠ 0 := Real.pi_ne_zero
    field_simp [hπ] at hp
    linarith
  have hM1 : x * M1 = Real.pi * In 2 x := poisson_moment1 x
  have hM2 : x * M2 = Real.pi * (In 1 x - (3 / x) * In 2 x) := by
    have hsin4 : ∫ θ in (0 : ℝ)..Real.pi, Real.exp (x * Real.cos θ) * Real.sin θ ^ 4 =
        Z - M2 := by
      have hInt1 : IntervalIntegrable (fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2)
          MeasureTheory.volume 0 Real.pi :=
        (by fun_prop : Continuous fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2).intervalIntegrable _ _
      have hInt2 : IntervalIntegrable
          (fun θ => Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2)
          MeasureTheory.volume 0 Real.pi :=
        (by fun_prop : Continuous fun θ =>
          Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2).intervalIntegrable _ _
      rw [← intervalIntegral.integral_sub hInt1 hInt2]
      refine intervalIntegral.integral_congr fun θ _ => ?_
      have hcs := Real.sin_sq_add_cos_sq θ
      linear_combination (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) * hcs
    have hm2 := poisson_moment2 x
    rw [hsin4] at hm2
    change x * (Z - M2) = 3 * M1 at hm2
    have hx_ne : x ≠ 0 := hx.ne'
    have hmul : x * (x * Z) - x * (x * M2) = 3 * (x * M1) := by nlinarith [hm2]
    rw [hZ, hM1] at hmul
    field_simp [hx_ne] at hmul ⊢
    linarith
  have hZ_pos : 0 < Z := by
    have hI1 : 0 < In 1 x := by rw [In_one]; exact I1_pos x hx
    have hπ : 0 < Real.pi := Real.pi_pos
    nlinarith [hZ]
  have hcs : 0 ≤ Z * M2 - M1 ^ 2 := by
    have hquad_nn : 0 ≤ ∫ θ in (0 : ℝ)..Real.pi,
        (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) * (M1 - Z * Real.cos θ) ^ 2 := by
      refine intervalIntegral.integral_nonneg Real.pi_pos.le fun θ _ => ?_
      exact mul_nonneg (mul_nonneg (Real.exp_pos _).le (sq_nonneg _)) (sq_nonneg _)
    have hexp : ∫ θ in (0 : ℝ)..Real.pi,
          (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) * (M1 - Z * Real.cos θ) ^ 2 =
        Z * (Z * M2 - M1 ^ 2) := by
      have hI0 : IntervalIntegrable
          (fun θ => M1 ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2))
          MeasureTheory.volume 0 Real.pi :=
        (by fun_prop : Continuous fun θ =>
          M1 ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2)).intervalIntegrable _ _
      have hI1 : IntervalIntegrable
          (fun θ => (2 * M1 * Z) * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ))
          MeasureTheory.volume 0 Real.pi :=
        (by fun_prop : Continuous fun θ =>
          (2 * M1 * Z) * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ)).intervalIntegrable _ _
      have hI2 : IntervalIntegrable
          (fun θ => Z ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2))
          MeasureTheory.volume 0 Real.pi :=
        (by fun_prop : Continuous fun θ =>
          Z ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2)).intervalIntegrable _ _
      have hcongr : ∫ θ in (0 : ℝ)..Real.pi,
            (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) * (M1 - Z * Real.cos θ) ^ 2 =
          ∫ θ in (0 : ℝ)..Real.pi,
            (M1 ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2) -
             (2 * M1 * Z) * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ) +
             Z ^ 2 * (Real.exp (x * Real.cos θ) * Real.sin θ ^ 2 * Real.cos θ ^ 2)) :=
        intervalIntegral.integral_congr fun θ _ => by ring
      rw [hcongr, intervalIntegral.integral_add (hI0.sub hI1) hI2,
        intervalIntegral.integral_sub hI0 hI1, intervalIntegral.integral_const_mul,
        intervalIntegral.integral_const_mul, intervalIntegral.integral_const_mul]
      change M1 ^ 2 * Z - 2 * M1 * Z * M1 + Z ^ 2 * M2 = Z * (Z * M2 - M1 ^ 2)
      ring
    rw [hexp] at hquad_nn
    nlinarith
  have hscaled : 0 ≤ (x * Z) * (x * M2) - (x * M1) ^ 2 := by nlinarith [sq_nonneg x]
  rw [hZ, hM2, hM1] at hscaled
  have hπ2 : 0 < Real.pi ^ 2 := pow_pos Real.pi_pos 2
  nlinarith

private lemma R_SU2_zero : R_SU2 0 = 0 := by
  unfold R_SU2; simp [In2_zero]

private lemma R_SU2_continuousOn : ContinuousOn R_SU2 (Set.Ici (0 : ℝ)) := by
  intro k hk
  rcases eq_or_lt_of_le (Set.mem_Ici.mp hk) with rfl | hpos
  · rw [Metric.continuousWithinAt_iff]
    intro ε hε
    refine ⟨2 * ε, by linarith, fun y hy hdist => ?_⟩
    rw [Real.dist_eq, R_SU2_zero, sub_zero]
    rw [Real.dist_eq, sub_zero] at hdist
    rcases eq_or_lt_of_le (Set.mem_Ici.mp hy) with rfl | hypos
    · simpa [R_SU2_zero] using hε
    · rw [abs_of_pos (R_SU2_pos hypos)]
      rw [abs_of_pos hypos] at hdist
      linarith [R_SU2_lt_half hypos]
  · have hI1ne : In 1 (2 * k) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * k) (by positivity)).ne'
    have hR : ContinuousAt R_SU2 k :=
      ((continuous_In 2).comp (continuous_const.mul continuous_id)).continuousAt.div
        ((continuous_In 1).comp (continuous_const.mul continuous_id)).continuousAt hI1ne
    exact hR.continuousWithinAt

private lemma R_SU2_monotoneOn : MonotoneOn R_SU2 (Set.Ici (0 : ℝ)) := by
  refine monotoneOn_of_deriv_nonneg (convex_Ici 0) R_SU2_continuousOn ?_ ?_
  · intro k hk
    rw [interior_Ici] at hk
    have hk' : 0 < k := hk
    have h2k : 0 < 2 * k := by positivity
    have hI1ne : In 1 (2 * k) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * k) h2k).ne'
    have hd2 : HasDerivAt (fun t => In 2 (2 * t)) (In 1 (2 * k) + In 3 (2 * k)) k := by
      have h2 := (hasDerivAt_In2 (2 * k)).comp k ((hasDerivAt_id k).const_mul 2)
      rw [← In_one] at h2
      refine h2.congr_deriv ?_; ring
    have hd1 : HasDerivAt (fun t => In 1 (2 * t)) (2 * (In 2 (2 * k) + In 1 (2 * k) / (2 * k))) k := by
      have hfn : (fun t => In 1 (2 * t)) = fun t => I1 (2 * t) := funext fun t => In_one (2 * t)
      rw [hfn]
      have h1 := (hasDerivAt_I1 (2 * k) h2k.ne').comp k ((hasDerivAt_id k).const_mul 2)
      have hrec := In_recurrence 0 (2 * k)
      simp only [Nat.cast_zero, zero_add, one_mul] at hrec
      rw [In_zero, In_one] at hrec
      refine h1.congr_deriv ?_
      rw [In_one]
      have h2k_ne : 2 * k ≠ 0 := h2k.ne'
      field_simp [h2k_ne] at hrec ⊢
      linarith
    exact (hd2.div hd1 hI1ne).differentiableAt.differentiableWithinAt
  · intro k hk
    rw [interior_Ici] at hk
    have hk' : 0 < k := hk
    have h2k : 0 < 2 * k := by positivity
    have hI1pos : 0 < In 1 (2 * k) := by rw [In_one]; exact I1_pos (2 * k) h2k
    have hd2 : HasDerivAt (fun t => In 2 (2 * t)) (In 1 (2 * k) + In 3 (2 * k)) k := by
      have h2 := (hasDerivAt_In2 (2 * k)).comp k ((hasDerivAt_id k).const_mul 2)
      rw [← In_one] at h2
      refine h2.congr_deriv ?_; ring
    have hd1 : HasDerivAt (fun t => In 1 (2 * t)) (2 * (In 2 (2 * k) + In 1 (2 * k) / (2 * k))) k := by
      have hfn : (fun t => In 1 (2 * t)) = fun t => I1 (2 * t) := funext fun t => In_one (2 * t)
      rw [hfn]
      have h1 := (hasDerivAt_I1 (2 * k) h2k.ne').comp k ((hasDerivAt_id k).const_mul 2)
      have hrec := In_recurrence 0 (2 * k)
      simp only [Nat.cast_zero, zero_add, one_mul] at hrec
      rw [In_zero, In_one] at hrec
      refine h1.congr_deriv ?_
      rw [In_one]
      have h2k_ne : 2 * k ≠ 0 := h2k.ne'
      field_simp [h2k_ne] at hrec ⊢
      linarith
    have hq : HasDerivAt R_SU2
        (((In 1 (2 * k) + In 3 (2 * k)) * In 1 (2 * k) -
          In 2 (2 * k) * (2 * (In 2 (2 * k) + In 1 (2 * k) / (2 * k)))) / In 1 (2 * k) ^ 2) k :=
      hd2.div hd1 hI1pos.ne'
    rw [hq.deriv]
    refine div_nonneg ?_ (sq_nonneg _)
    have hrec1 := In_recurrence 1 (2 * k)
    norm_num at hrec1
    have hvar := su2_poisson_variance_nonneg h2k
    have h2k_ne : 2 * k ≠ 0 := h2k.ne'
    have hnum : (In 1 (2 * k) + In 3 (2 * k)) * In 1 (2 * k) -
          In 2 (2 * k) * (2 * (In 2 (2 * k) + In 1 (2 * k) / (2 * k))) =
        2 * (In 1 (2 * k) ^ 2 - 3 / (2 * k) * In 1 (2 * k) * In 2 (2 * k) - In 2 (2 * k) ^ 2) := by
      field_simp [h2k_ne] at hrec1 ⊢
      nlinarith [hrec1]
    rw [hnum]
    linarith

/-- Smooth non-Abelian `SU(2)` Bessel profile `su2Profile : CLRProfile` (`R := R_SU2`, `C := 1/2`),
placing `R_U1 = R0` and `R_SU2 = I₂(2K)/I₁(2K)` under one unified `CLRProfile` interface! -/
def su2Profile : CLRProfile where
  R := R_SU2
  C := 1 / 2
  hC_pos := by norm_num
  zero_eq := R_SU2_zero
  pos_on_pos := fun hk => R_SU2_pos hk
  lt_one := fun {k} hk => by
    rcases eq_or_lt_of_le hk with rfl | hpos
    · rw [R_SU2_zero]; norm_num
    · exact R_SU2_lt_one hpos
  mono := fun ha hab => R_SU2_monotoneOn ha (le_trans ha hab) hab
  cont := R_SU2_continuousOn
  le_linear := fun {k} hk => by
    rcases eq_or_lt_of_le hk with rfl | hpos
    · rw [R_SU2_zero]; norm_num
    · linarith [R_SU2_lt_half hpos]

/-- Exact continuity of the zero-extended cost slope `profileCostSlopeExt su2Profile r` on `[0, ∞)`
with finite origin limit `4 / r` (discharging the admissible-cost hypothesis for `su2Profile`). -/
lemma su2Profile_costSlopeExt_continuousOn {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt su2Profile r) (Set.Ici (0 : ℝ)) := by
  intro k hk
  rcases eq_or_lt_of_le (Set.mem_Ici.mp hk) with rfl | hpos
  · rw [Metric.continuousWithinAt_iff]
    intro ε hε
    let δ : ℝ := min 1 (Real.sqrt (min 1 (ε * r / 4)))
    have hδ_pos : 0 < δ := by
      apply lt_min one_pos
      apply Real.sqrt_pos.mpr
      exact lt_min one_pos (by positivity)
    refine ⟨δ, hδ_pos, fun y hy hdist => ?_⟩
    rw [Real.dist_eq]
    rw [Real.dist_eq, sub_zero] at hdist
    rcases eq_or_lt_of_le (Set.mem_Ici.mp hy) with rfl | hypos
    · simpa [profileCostSlopeExt] using hε
    · rw [abs_of_pos hypos] at hdist
      have hy_lt1 : y < 1 := lt_of_lt_of_le hdist (min_le_left _ _)
      have hy_sq : y ^ 2 < ε * r / 4 := by
        have h1 : y < Real.sqrt (min 1 (ε * r / 4)) := lt_of_lt_of_le hdist (min_le_right _ _)
        have hnn : 0 ≤ min 1 (ε * r / 4) := le_min zero_le_one (by positivity)
        have hsq : y ^ 2 < min 1 (ε * r / 4) := by
          have := mul_self_lt_mul_self hypos.le h1
          rw [Real.mul_self_sqrt hnn] at this
          simpa [pow_two] using this
        exact lt_of_lt_of_le hsq (min_le_right _ _)
      have hslope_eq : profileCostSlopeExt su2Profile r y = 2 * y / (r * R_SU2 y) := by
        simp [profileCostSlopeExt, hypos.ne', profileCostSlope, su2Profile]
      have h0_eq : profileCostSlopeExt su2Profile r 0 = 4 / r := by simp [profileCostSlopeExt]
      rw [hslope_eq, h0_eq]
      have hR_pos : 0 < R_SU2 y := R_SU2_pos hypos
      have hR_ub : R_SU2 y < y / 2 := R_SU2_lt_half hypos
      have hR_lb : (y / 2) * (1 - 4 * y ^ 2 / 15) ≤ R_SU2 y := R_SU2_ge_lower_bound hypos
      have h1m : 1 / 2 < 1 - 4 * y ^ 2 / 15 := by nlinarith [sq_nonneg y]
      have hlow : 4 / r < 2 * y / (r * R_SU2 y) := by
        rw [div_lt_div_iff₀ hr (mul_pos hr hR_pos)]
        nlinarith
      have hhigh : 2 * y / (r * R_SU2 y) - 4 / r < ε := by
        have hdiff_le : 2 * y / (r * R_SU2 y) - 4 / r ≤ (4 / r) * (8 * y ^ 2 / 15) := by
          have h1 : 2 * y / (r * R_SU2 y) ≤ 4 / (r * (1 - 4 * y ^ 2 / 15)) := by
            rw [div_le_div_iff₀ (mul_pos hr hR_pos) (mul_pos hr (by linarith))]
            nlinarith
          have h2 : 4 / (r * (1 - 4 * y ^ 2 / 15)) - 4 / r =
              (4 / r) * ((4 * y ^ 2 / 15) / (1 - 4 * y ^ 2 / 15)) := by
            have h15 : 15 - 4 * y ^ 2 ≠ 0 := by nlinarith
            have hdenom : 1 - 4 * y ^ 2 / 15 ≠ 0 := by linarith
            field_simp [hr.ne', hdenom, h15]
            ring
          have h3 : (4 * y ^ 2 / 15) / (1 - 4 * y ^ 2 / 15) ≤ 8 * y ^ 2 / 15 := by
            rw [div_le_iff₀ (by linarith)]
            nlinarith [sq_nonneg y]
          have h4 : (4 / r) * ((4 * y ^ 2 / 15) / (1 - 4 * y ^ 2 / 15)) ≤ (4 / r) * (8 * y ^ 2 / 15) :=
            mul_le_mul_of_nonneg_left h3 (by positivity)
          linarith
        have h5 : (4 / r) * (8 * y ^ 2 / 15) < ε := by
          have : (4 / r) * (8 * y ^ 2 / 15) < (4 / r) * (ε * r / 4) := by
            apply mul_lt_mul_of_pos_left _ (by positivity)
            nlinarith [sq_nonneg y]
          have hcancel : (4 / r) * (ε * r / 4) = ε := by field_simp [hr.ne']
          linarith
        linarith
      rw [abs_of_pos (by linarith)]
      exact hhigh
  · have hslope_cont : ContinuousAt (profileCostSlope su2Profile r) k := by
      have hI1ne : In 1 (2 * k) ≠ 0 := by rw [In_one]; exact (I1_pos (2 * k) (by positivity)).ne'
      have hRcont : ContinuousAt R_SU2 k :=
        ((continuous_In 2).comp (continuous_const.mul continuous_id)).continuousAt.div
          ((continuous_In 1).comp (continuous_const.mul continuous_id)).continuousAt hI1ne
      have hden_ne : r * R_SU2 k ≠ 0 := (mul_pos hr (R_SU2_pos hpos)).ne'
      exact (continuousAt_const.mul continuousAt_id).div (continuousAt_const.mul hRcont) hden_ne
    have hev : profileCostSlopeExt su2Profile r =ᶠ[nhds k] profileCostSlope su2Profile r := by
      filter_upwards [eventually_ne_nhds hpos.ne'] with y hy
      simp [profileCostSlopeExt, hy]
    exact (hslope_cont.congr hev.symm).continuousWithinAt

private lemma su2Profile_cost0_hasDerivAt {r k : ℝ} (hr : 0 < r) (hk : 0 < k) :
    HasDerivAt (profileCost0 su2Profile r) (profileCostSlope su2Profile r k) k := by
  have hcont := su2Profile_costSlopeExt_continuousOn hr
  have hint : IntervalIntegrable (profileCostSlopeExt su2Profile r) MeasureTheory.volume 0 k :=
    (hcont.mono (by rw [Set.uIcc_of_le hk.le]; exact Set.Icc_subset_Ici_self)).intervalIntegrable
  have hmem : Set.Ici (0 : ℝ) ∈ nhds k := Ici_mem_nhds hk
  have hmeas : StronglyMeasurableAtFilter (profileCostSlopeExt su2Profile r) (nhds k)
      MeasureTheory.volume :=
    (hcont.mono Set.Ioi_subset_Ici_self).stronglyMeasurableAtFilter isOpen_Ioi k hk
  have hcAt : ContinuousAt (profileCostSlopeExt su2Profile r) k := hcont.continuousAt hmem
  have hd := intervalIntegral.integral_hasDerivAt_right hint hmeas hcAt
  have heq : profileCostSlopeExt su2Profile r k = profileCostSlope su2Profile r k := by
    simp [profileCostSlopeExt, hk.ne']
  rwa [heq] at hd

private lemma s2NetworkFreeCap_eq_sdNetworkFreeCap_local (P : CLRProfile) {n m : ℕ}
    (g : BondGraph n m) (r : ℝ) (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ)
    (hx : ∀ i, vecNormSq (x i) = 1) (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) :
    s2NetworkFreeCap P g r h x hx k = sdNetworkFreeCap P g r h x k := by
  have hinner : ∀ u v : Fin 3 → ℝ, ⟪spinQuat u, spinQuat v⟫ = dotProduct u v := by
    intro u v
    rw [Quaternion.inner_def]
    unfold spinQuat dotProduct
    rw [Fin.sum_univ_three]
    simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
      Quaternion.imK_star]
    ring
  have hsu2 :
      SpineSU2.su2Energy (bondCoupling g (fun e => (k e).toNNReal)) (spinSU2State x hx) =
        -2 * ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
    unfold spinSU2State
    rw [su2Energy_ofQuat]
    unfold quatEnergy Kr bondCoupling
    simp only [NNReal.coe_one, one_smul, one_mul, NNReal.coe_sum, hinner]
    rw [mul_neg, show -(2 : ℝ) * _ = -(2 * _) by ring, neg_inj, Finset.mul_sum]
    have hterm : ∀ (e : Fin m) (i j : Fin n),
        ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ) *
          dotProduct (x i) (x j) =
        if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0 := by
      intro e i j
      by_cases h1 : g.src e = i <;> by_cases h2 : g.dst e = j <;>
        simp [h1, h2, Real.coe_toNNReal (k e) (hk e)]
    have hsum : ∑ i : Fin n, ∑ j : Fin n,
          (∑ e : Fin m, ((if g.src e = i ∧ g.dst e = j then (k e).toNNReal else 0 : NNReal) : ℝ)) *
            dotProduct (x i) (x j) =
        ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
      simp_rw [Finset.sum_mul, hterm]
      calc
        ∑ i : Fin n, ∑ j : Fin n, ∑ e : Fin m,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0)
          = ∑ i : Fin n, ∑ e : Fin m, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_congr rfl fun _ _ => Finset.sum_comm
        _ = ∑ e : Fin m, ∑ i : Fin n, ∑ j : Fin n,
            (if g.dst e = j then (if g.src e = i then k e * dotProduct (x i) (x j) else 0) else 0) :=
              Finset.sum_comm
        _ = ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
              refine Finset.sum_congr rfl fun e _ => ?_
              simp [Finset.sum_ite_eq]
    rw [← Finset.mul_sum, hsum]
  unfold s2NetworkFreeCap sdNetworkFreeCap
  rw [hsu2]
  ring

/-- Direct continuous-time whole-network `S²` Living LLG + `su2Profile` free-capital ascent theorem
on `s2NetworkFreeCap su2Profile` (rooted directly in `SpineSU2.su2Energy`). -/
private lemma su2Profile_s2_continuous_ascent {n m : ℕ} (g : BondGraph n m) (r α : ℝ)
    (h : Fin n → Fin 3 → ℝ) (γ : Fin n → ℝ) (η : Fin m → ℝ)
    (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
    (k : ℝ → Fin m → ℝ) (t : ℝ)
    (hr : 0 < r) (hα : 0 ≤ α) (hη : ∀ e, 0 ≤ η e) (hk : ∀ e, 0 < k t e)
    (dx : ∀ i, HasDerivAt (fun s => x s i)
      (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) t)
    (dk : ∀ e, HasDerivAt (fun s => k s e)
      (vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) :
    let rate :=
      α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
      ∑ e : Fin m, η e * R_SU2 (k t e) *
        (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) ^ 2
    HasDerivAt (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) rate t ∧
    0 ≤ deriv (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) t := by
  intro rate
  have hk_ev : ∀ᶠ s in nhds t, ∀ e : Fin m, 0 < k s e := by
    have hcont : ∀ e : Fin m, ContinuousAt (fun s => k s e) t := fun e => (dk e).continuousAt
    have h1 : ∀ e : Fin m, ∀ᶠ s in nhds t, 0 < k s e := fun e => (hcont e).eventually (lt_mem_nhds (hk e))
    exact eventually_all.mpr h1
  have hfn_ev : (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) =ᶠ[nhds t]
      (fun s => sdNetworkFreeCap su2Profile g r h (x s) (k s)) := by
    filter_upwards [hk_ev] with s hs
    exact s2NetworkFreeCap_eq_sdNetworkFreeCap_local su2Profile g r h (x s) (hx s) (k s)
      fun e => (hs e).le
  -- Compute derivative of `sdNetworkFreeCap su2Profile` at `t`.
  have hdot_d : ∀ (u v : ℝ → Fin 3 → ℝ) (u' v' : Fin 3 → ℝ),
      HasDerivAt u u' t → HasDerivAt v v' t →
      HasDerivAt (fun s => dotProduct (u s) (v s))
        (dotProduct u' (v t) + dotProduct (u t) v') t := by
    intro u v u' v' du dv
    have hcoord : ∀ a : Fin 3, HasDerivAt (fun s => u s a * v s a)
        (u' a * v t a + u t a * v' a) t := fun a =>
      (hasDerivAt_pi.mp du a).mul (hasDerivAt_pi.mp dv a)
    have hs := HasDerivAt.fun_sum (u := Finset.univ) fun a _ => hcoord a
    refine hs.congr_deriv ?_
    unfold dotProduct; rw [Finset.sum_add_distrib]
  have hbond_d : HasDerivAt (fun s => ∑ e : Fin m, k s e * dotProduct (x s (g.src e)) (x s (g.dst e)))
      (∑ e : Fin m,
        (vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
            dotProduct (x t (g.src e)) (x t (g.dst e)) +
          k t e * (dotProduct (llgRHS (γ (g.src e)) α (x t (g.src e)) (effField g (k t) h (x t) (g.src e)))
              (x t (g.dst e)) +
            dotProduct (x t (g.src e))
              (llgRHS (γ (g.dst e)) α (x t (g.dst e)) (effField g (k t) h (x t) (g.dst e)))))) t :=
    HasDerivAt.fun_sum fun e _ =>
      (dk e).mul (hdot_d _ _ _ _ (dx (g.src e)) (dx (g.dst e)))
  have hext_d : HasDerivAt (fun s => ∑ i : Fin n, dotProduct (h i) (x s i))
      (∑ i : Fin n, dotProduct (h i) (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i))) t := by
    refine HasDerivAt.fun_sum fun i _ => ?_
    have hd := hdot_d (fun _ => h i) (fun s => x s i) 0 _ (hasDerivAt_const t (h i)) (dx i)
    refine hd.congr_deriv ?_; simp
  have hcost_d : HasDerivAt (fun s => ∑ e : Fin m, profileCost0 su2Profile r (k s e))
      (∑ e : Fin m, profileCostSlope su2Profile r (k t e) *
        vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t :=
    HasDerivAt.fun_sum fun e _ => by
      change HasDerivAt (profileCost0 su2Profile r ∘ fun s => k s e) _ t
      exact (su2Profile_cost0_hasDerivAt hr (hk e)).comp t (dk e)
  have hsd_d : HasDerivAt (fun s => sdNetworkFreeCap su2Profile g r h (x s) (k s)) rate t := by
    have hraw := (hbond_d.add hext_d).sub hcost_d
    refine hraw.congr_deriv ?_
    -- Split spin part and bond part cleanly
    have hspin_sum :
        (∑ e : Fin m, k t e *
          (dotProduct (llgRHS (γ (g.src e)) α (x t (g.src e)) (effField g (k t) h (x t) (g.src e)))
              (x t (g.dst e)) +
            dotProduct (x t (g.src e))
              (llgRHS (γ (g.dst e)) α (x t (g.dst e)) (effField g (k t) h (x t) (g.dst e))))) +
        (∑ i : Fin n, dotProduct (h i) (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i))) =
        ∑ i : Fin n, dotProduct (effField g (k t) h (x t) i)
          (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) := by
      let v : Fin n → Fin 3 → ℝ := fun i => llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)
      have he_eq : ∑ i : Fin n, dotProduct (siteField g (k t) (x t) i) (v i) =
          ∑ e : Fin m, k t e * (dotProduct (v (g.src e)) (x t (g.dst e)) +
            dotProduct (x t (g.src e)) (v (g.dst e))) := by
        unfold siteField
        have hpt : ∀ i : Fin n,
            dotProduct (∑ e : Fin m, ((if g.src e = i then k t e else 0) • x t (g.dst e) +
              (if g.dst e = i then k t e else 0) • x t (g.src e))) (v i) =
            ∑ e : Fin m, ((if g.src e = i then k t e * dotProduct (v i) (x t (g.dst e)) else 0) +
              (if g.dst e = i then k t e * dotProduct (x t (g.src e)) (v i) else 0)) := by
          intro i
          rw [sum_dotProduct]
          refine Finset.sum_congr rfl fun e _ => ?_
          rw [add_dotProduct, smul_dotProduct, smul_dotProduct, smul_eq_mul, smul_eq_mul,
            dotProduct_comm (x t (g.dst e)) (v i)]
          split_ifs <;> ring
        simp_rw [hpt]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun e _ => ?_
        rw [Finset.sum_add_distrib, Finset.sum_ite_eq, Finset.sum_ite_eq]
        simp [mul_add]
      have htot_spin : ∑ i : Fin n, dotProduct (effField g (k t) h (x t) i) (v i) =
          (∑ i : Fin n, dotProduct (siteField g (k t) (x t) i) (v i)) +
          (∑ i : Fin n, dotProduct (h i) (v i)) := by
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun i _ => by unfold effField; rw [add_dotProduct]
      rw [htot_spin, he_eq]
    have hllg_dot : ∀ i : Fin n,
        dotProduct (effField g (k t) h (x t) i)
          (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) =
        α * vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) := by
      intro i
      set m_i := x t i
      set H_i := effField g (k t) h (x t) i
      have hm_i : vecNormSq m_i = 1 := hx t i
      unfold vecNormSq dotProduct at hm_i
      rw [Fin.sum_univ_three] at hm_i
      unfold llgRHS tangentProjVec vecNormSq cross3 dotProduct
      simp only [Fin.sum_univ_three, Pi.sub_apply, Pi.smul_apply, smul_eq_mul,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
      linear_combination
        α * (H_i 0 ^ 2 + H_i 1 ^ 2 + H_i 2 ^ 2 -
          (m_i 0 * H_i 0 + m_i 1 * H_i 1 + m_i 2 * H_i 2) ^ 2) * hm_i
    have hbond_term : ∀ e : Fin m,
        vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) =
        η e * R_SU2 (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) ^ 2 := by
      intro e
      have hdot_le : |dotProduct (x t (g.src e)) (x t (g.dst e))| ≤ 1 := by
        have hcs : (dotProduct (x t (g.src e)) (x t (g.dst e))) ^ 2 ≤
            vecNormSq (x t (g.src e)) * vecNormSq (x t (g.dst e)) := by
          unfold vecNormSq dotProduct
          simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ
            (x t (g.src e)) (x t (g.dst e))
        rw [hx t (g.src e), hx t (g.dst e), mul_one] at hcs
        have hsq := Real.sqrt_le_sqrt hcs
        rwa [Real.sqrt_sq_eq_abs, Real.sqrt_one] at hsq
      have hcos : Real.cos (vecBondAngle (x t (g.src e)) (x t (g.dst e))) =
          dotProduct (x t (g.src e)) (x t (g.dst e)) :=
        Real.cos_arccos (abs_le.mp hdot_le).1 (abs_le.mp hdot_le).2
      have hclr_eq : vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) =
          η e * R_SU2 (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) := by
        unfold vecProfileClr profileClr profileCostSlope su2Profile
        rw [hcos]
        have hRne : R_SU2 (k t e) ≠ 0 := (R_SU2_pos (hk e)).ne'
        field_simp [hr.ne', hRne]
      rw [hclr_eq]; ring
    have hsplit :
        (∑ e : Fin m,
          (vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
              dotProduct (x t (g.src e)) (x t (g.dst e)) +
            k t e * (dotProduct (llgRHS (γ (g.src e)) α (x t (g.src e)) (effField g (k t) h (x t) (g.src e)))
                (x t (g.dst e)) +
              dotProduct (x t (g.src e))
                (llgRHS (γ (g.dst e)) α (x t (g.dst e)) (effField g (k t) h (x t) (g.dst e)))))) +
        (∑ i : Fin n, dotProduct (h i) (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i))) -
        (∑ e : Fin m, profileCostSlope su2Profile r (k t e) *
          vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) =
        (∑ i : Fin n, dotProduct (effField g (k t) h (x t) i)
          (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i))) +
        (∑ e : Fin m,
          vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e))) := by
      rw [Finset.sum_add_distrib, ← hspin_sum]
      have hdiff :
          (∑ e : Fin m, vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
              dotProduct (x t (g.src e)) (x t (g.dst e))) -
          (∑ e : Fin m, profileCostSlope su2Profile r (k t e) *
              vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) =
          ∑ e : Fin m, vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e) *
            (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) := by
        rw [← Finset.sum_sub_distrib]
        exact Finset.sum_congr rfl fun e _ => by ring
      linarith
    rw [hsplit]
    simp_rw [hllg_dot, hbond_term, ← Finset.mul_sum]
    rfl
  have hs2_d : HasDerivAt (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) rate t :=
    hsd_d.congr_of_eventuallyEq hfn_ev
  refine ⟨hs2_d, ?_⟩
  rw [hs2_d.deriv]
  have h1 : 0 ≤ α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) :=
    mul_nonneg hα (Finset.sum_nonneg fun i _ => by
      unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun a _ => mul_self_nonneg _)
  have h2 : 0 ≤ ∑ e : Fin m, η e * R_SU2 (k t e) *
      (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) ^ 2 :=
    Finset.sum_nonneg fun e _ =>
      mul_nonneg (mul_nonneg (hη e) (R_SU2_pos (hk e)).le) (sq_nonneg _)
  linarith

private lemma signed_clr_gronwall_no_cross {η r M : ℝ} (hη : 0 ≤ η) (hr : 0 < r) (hM : 0 ≤ M)
    (c W : ℝ → ℝ) (hc : ∀ t, |c t| ≤ M)
    (hW : ∀ t, HasDerivAt W (η * (c t * R0 |W t| - 2 * W t / r)) t) :
    (W 0 = 0 → ∀ t, W t = 0) ∧
    (0 < W 0 → ∀ t, 0 < W t) ∧
    (W 0 < 0 → ∀ t, W t < 0) := by
  let L : ℝ := η * (M / 2 + 2 / r)
  have hbound : ∀ t : ℝ, |η * (c t * R0 |W t| - 2 * W t / r)| ≤ L * |W t| := by
    intro t
    have hR : 0 ≤ R0 |W t| ∧ R0 |W t| ≤ |W t| / 2 := by
      rcases eq_or_lt_of_le (abs_nonneg (W t)) with h0 | hpos
      · rw [← h0, Foundation.Rung0.R0_zero]; constructor <;> norm_num
      · exact ⟨(div_pos (I1_pos _ hpos) (I0_pos _)).le, (SettledLattice.R0_lt_half hpos).le⟩
    calc |η * (c t * R0 |W t| - 2 * W t / r)|
        = η * |c t * R0 |W t| - 2 * W t / r| := by rw [abs_mul, abs_of_nonneg hη]
      _ ≤ η * (|c t * R0 (|W t|)| + |2 * W t / r|) :=
            mul_le_mul_of_nonneg_left (abs_sub _ _) hη
      _ = η * (|c t| * R0 |W t| + (2 / r) * |W t|) := by
            rw [abs_mul, abs_of_nonneg hR.1, abs_div, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2),
              abs_of_pos hr]; ring
      _ ≤ η * (M * (|W t| / 2) + (2 / r) * |W t|) := by
            apply mul_le_mul_of_nonneg_left _ hη
            have h1 : |c t| * R0 |W t| ≤ M * (|W t| / 2) :=
              mul_le_mul (hc t) hR.2 hR.1 hM
            linarith
      _ = L * |W t| := by dsimp only [L]; ring
  have hzero_all : ∀ t₀ : ℝ, W t₀ = 0 → ∀ t : ℝ, W t = 0 := by
    intro t₀ hW0 t
    rcases le_or_gt t₀ t with hle | hgt
    · -- Forward Grönwall: `g(s) = W(s)^2 * exp(-2 L s)` is antitone
      let g : ℝ → ℝ := fun s => W s ^ 2 * Real.exp (-(2 * L * s))
      have hdg : ∀ s, HasDerivAt g
          ((2 * W s * (η * (c s * R0 |W s| - 2 * W s / r)) - 2 * L * W s ^ 2) *
            Real.exp (-(2 * L * s))) s := by
        intro s
        have h1 : HasDerivAt (fun u => W u ^ 2)
            (2 * W s * (η * (c s * R0 |W s| - 2 * W s / r))) s := by
          simpa using (hW s).fun_pow 2
        have h2 : HasDerivAt (fun u => Real.exp (-(2 * L * u)))
            (Real.exp (-(2 * L * s)) * (-(2 * L))) s := by
          have := ((hasDerivAt_id s).const_mul (2 * L)).neg.exp
          refine this.congr_deriv ?_; simp only [Pi.neg_apply, id_eq]; ring
        have h3 := h1.mul h2
        refine h3.congr_deriv ?_; ring
      have hanti : Antitone g := antitone_of_deriv_nonpos
        (fun s => (hdg s).differentiableAt) fun s => by
          rw [(hdg s).deriv]
          refine mul_nonpos_of_nonpos_of_nonneg ?_ (Real.exp_pos _).le
          have hb := hbound s
          have hprod : W s * (η * (c s * R0 |W s| - 2 * W s / r)) ≤ L * W s ^ 2 := by
            calc W s * (η * (c s * R0 |W s| - 2 * W s / r))
                ≤ |W s * (η * (c s * R0 |W s| - 2 * W s / r))| := le_abs_self _
              _ = |W s| * |η * (c s * R0 |W s| - 2 * W s / r)| := abs_mul _ _
              _ ≤ |W s| * (L * |W s|) := mul_le_mul_of_nonneg_left hb (abs_nonneg _)
              _ = L * (|W s| * |W s|) := by ring
              _ = L * W s ^ 2 := by rw [abs_mul_abs_self, sq]
          linarith
      have hle_g := hanti hle
      have hg0 : g t₀ = 0 := by simp [g, hW0]
      rw [hg0] at hle_g
      have hnn : 0 ≤ g t := mul_nonneg (sq_nonneg _) (Real.exp_pos _).le
      have hgt0 : W t ^ 2 * Real.exp (-(2 * L * t)) = 0 := le_antisymm hle_g hnn
      have hsq0 : W t ^ 2 = 0 := (mul_eq_zero.mp hgt0).resolve_right (Real.exp_pos _).ne'
      exact sq_eq_zero_iff.mp hsq0
    · -- Backward Grönwall: `h(s) = W(s)^2 * exp(2 L s)` is monotone
      let h : ℝ → ℝ := fun s => W s ^ 2 * Real.exp (2 * L * s)
      have hdh : ∀ s, HasDerivAt h
          ((2 * W s * (η * (c s * R0 |W s| - 2 * W s / r)) + 2 * L * W s ^ 2) *
            Real.exp (2 * L * s)) s := by
        intro s
        have h1 : HasDerivAt (fun u => W u ^ 2)
            (2 * W s * (η * (c s * R0 |W s| - 2 * W s / r))) s := by
          simpa using (hW s).fun_pow 2
        have h2 : HasDerivAt (fun u => Real.exp (2 * L * u))
            (Real.exp (2 * L * s) * (2 * L)) s := by
          have := ((hasDerivAt_id s).const_mul (2 * L)).exp
          refine this.congr_deriv ?_; simp only [id_eq]; ring
        have h3 := h1.mul h2
        refine h3.congr_deriv ?_; ring
      have hmono : Monotone h := monotone_of_deriv_nonneg
        (fun s => (hdh s).differentiableAt) fun s => by
          rw [(hdh s).deriv]
          refine mul_nonneg ?_ (Real.exp_pos _).le
          have hb := hbound s
          have hprod : -(L * W s ^ 2) ≤ W s * (η * (c s * R0 |W s| - 2 * W s / r)) := by
            have habs : |W s * (η * (c s * R0 |W s| - 2 * W s / r))| ≤ L * W s ^ 2 := by
              calc |W s * (η * (c s * R0 |W s| - 2 * W s / r))|
                  = |W s| * |η * (c s * R0 |W s| - 2 * W s / r)| := abs_mul _ _
                _ ≤ |W s| * (L * |W s|) := mul_le_mul_of_nonneg_left hb (abs_nonneg _)
                _ = L * (|W s| * |W s|) := by ring
                _ = L * W s ^ 2 := by rw [abs_mul_abs_self, sq]
            exact (abs_le.mp habs).1
          linarith
      have hle_h := hmono hgt.le
      have hh0 : h t₀ = 0 := by simp [h, hW0]
      rw [hh0] at hle_h
      have hnn : 0 ≤ h t := mul_nonneg (sq_nonneg _) (Real.exp_pos _).le
      have hht0 : W t ^ 2 * Real.exp (2 * L * t) = 0 := le_antisymm hle_h hnn
      have hsq0 : W t ^ 2 = 0 := (mul_eq_zero.mp hht0).resolve_right (Real.exp_pos _).ne'
      exact sq_eq_zero_iff.mp hsq0
  have hcontW : Continuous W := continuous_iff_continuousAt.mpr fun s => (hW s).continuousAt
  refine ⟨hzero_all 0, ?_, ?_⟩
  · intro hpos t
    by_contra hle
    have hWt : W t ≤ 0 := not_lt.mp hle
    rcases le_or_gt 0 t with h0t | ht0
    · obtain ⟨t₁, _, ht₁⟩ := intermediate_value_Icc' h0t hcontW.continuousOn ⟨hWt, hpos.le⟩
      exact hpos.ne' (hzero_all t₁ ht₁ 0)
    · obtain ⟨t₁, _, ht₁⟩ := intermediate_value_Icc ht0.le hcontW.continuousOn ⟨hWt, hpos.le⟩
      exact hpos.ne' (hzero_all t₁ ht₁ 0)
  · intro hneg t
    by_contra hge
    have hWt : 0 ≤ W t := not_lt.mp hge
    rcases le_or_gt 0 t with h0t | ht0
    · obtain ⟨t₁, _, ht₁⟩ := intermediate_value_Icc h0t hcontW.continuousOn ⟨hneg.le, hWt⟩
      exact hneg.ne (hzero_all t₁ ht₁ 0)
    · obtain ⟨t₁, _, ht₁⟩ := intermediate_value_Icc' ht0.le hcontW.continuousOn ⟨hneg.le, hWt⟩
      exact hneg.ne (hzero_all t₁ ht₁ 0)

/-- Two-site single-bond graph (`src 0 = 0`, `dst 0 = 1`) for the exact `s2NetworkFreeCap` cusp witness. -/
def singleBondGraph : BondGraph 2 1 where
  src _ := 0
  dst _ := 1

/-- Two orthogonal unit `S²` spins (`e₀`, `e₁`) so their bond inner product vanishes identically. -/
def orthSpins : Fin 2 → Fin 3 → ℝ :=
  ![![1, 0, 0], ![0, 1, 0]]

lemma orthSpins_unit : ∀ i : Fin 2, vecNormSq (orthSpins i) = 1 := by
  intro i
  fin_cases i <;>
    simp [orthSpins, vecNormSq, dotProduct, Fin.sum_univ_three]

private lemma r0Profile_costSlopeExt_continuousOn {r : ℝ} (hr : 0 < r) :
    ContinuousOn (profileCostSlopeExt r0Profile r) (Set.Ici (0 : ℝ)) := by
  have hR0_div : Tendsto (fun s : ℝ => R0 s / s) (𝓝[>] 0) (nhds (1 / 2 : ℝ)) := by
    have hlo : Tendsto (fun s : ℝ => (1 - R0 s ^ 2) / 2) (𝓝[>] 0) (nhds (1 / 2 : ℝ)) := by
      have hc : Continuous (fun s : ℝ => (1 - R0 s ^ 2) / 2) :=
        ((continuous_const.sub (Bessel.continuous_R0.pow 2)).div_const 2)
      have h0 := (hc.continuousAt (x := (0 : ℝ))).tendsto.mono_left
        (nhdsWithin_le_nhds (s := Set.Ioi (0 : ℝ)))
      simpa [Foundation.Rung0.R0_zero] using h0
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo tendsto_const_nhds ?_ ?_
    · filter_upwards [self_mem_nhdsWithin] with s hs
      have hsc := Foundation.Bessel.scha_sharp s hs
      rw [div_le_div_iff₀ (by norm_num : (0 : ℝ) < 2) hs]
      linarith
    · filter_upwards [self_mem_nhdsWithin] with s hs
      have hlt := SettledLattice.R0_lt_half hs
      rw [div_le_div_iff₀ hs (by norm_num : (0 : ℝ) < 2)]
      linarith
  have hslope_lim : Tendsto (profileCostSlopeExt r0Profile r) (𝓝[>] 0) (nhds (4 / r)) := by
    have hinv : Tendsto (fun s : ℝ => (2 / r) / (R0 s / s)) (𝓝[>] 0) (nhds ((2 / r) / (1 / 2 : ℝ))) :=
      tendsto_const_nhds.div hR0_div (by norm_num)
    have hval : (2 / r) / (1 / 2 : ℝ) = 4 / r := by field_simp [hr.ne']; ring
    rw [hval] at hinv
    refine hinv.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with s hs
    have hs_pos : 0 < s := hs
    have hRne : R0 s ≠ 0 := (div_pos (I1_pos s hs_pos) (I0_pos s)).ne'
    unfold profileCostSlopeExt profileCostSlope r0Profile
    rw [if_neg hs_pos.ne']
    field_simp [hr.ne', hs_pos.ne', hRne]
  intro x hx
  rcases eq_or_lt_of_le (show (0 : ℝ) ≤ x from hx) with rfl | hpos
  · rw [ContinuousWithinAt, profileCostSlopeExt, if_pos rfl]
    have hsplit : 𝓝[Set.Ici (0 : ℝ)] (0 : ℝ) = 𝓝[>] (0 : ℝ) ⊔ pure (0 : ℝ) := by
      have : Set.Ici (0 : ℝ) = Set.Ioi (0 : ℝ) ∪ {(0 : ℝ)} := by ext y; simp [le_iff_lt_or_eq, eq_comm]
      rw [this, nhdsWithin_union, nhdsWithin_singleton]
    rw [hsplit, tendsto_sup]
    refine ⟨hslope_lim, ?_⟩
    rw [tendsto_pure_left]
    intro s hs
    rw [profileCostSlopeExt, if_pos rfl]
    exact mem_of_mem_nhds hs
  · have hcont : ContinuousAt (fun s => 2 * s / (r * R0 s)) x :=
      (continuousAt_id.const_mul 2).div (Bessel.continuous_R0.continuousAt.const_mul r)
        (mul_ne_zero hr.ne' (div_pos (I1_pos x hpos) (I0_pos x)).ne')
    have hev : profileCostSlopeExt r0Profile r =ᶠ[𝓝 x] fun s => 2 * s / (r * R0 s) := by
      filter_upwards [Ioi_mem_nhds hpos] with s hs
      have hs_pos : 0 < s := hs
      simp [profileCostSlopeExt, profileCostSlope, r0Profile, hs_pos.ne']
    exact (hcont.congr hev.symm).continuousWithinAt

/-- Signed-cost origin cusp for `r0Profile` directly on `s2NetworkFreeCap` (`SpineSU2.su2Energy`):
at orthogonal spins (`e₀ ⊥ e₁`, zero field), `s2NetworkFreeCap r0Profile = -profileCost0 r0Profile r |W|`,
which has distinct right and left one-sided derivatives `∓ 4 / r` at `W = 0` and is non-differentiable. -/
private lemma r0Profile_abs_cost_cusp {r : ℝ} (hr : 0 < r) :
    (∀ W : ℝ, s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|] =
      -profileCost0 r0Profile r |W|) ∧
    HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (4 / r) (Set.Ici 0) 0 ∧
    HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (-(4 / r)) (Set.Iic 0) 0 ∧
    HasDerivWithinAt (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
      (-(4 / r)) (Set.Ici 0) 0 ∧
    HasDerivWithinAt (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
      (4 / r) (Set.Iic 0) 0 ∧
    ¬ DifferentiableAt ℝ (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|]) 0 := by
  have hs2_eq : ∀ W : ℝ,
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|] =
        -profileCost0 r0Profile r |W| := by
    intro W
    rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_local r0Profile singleBondGraph r (fun _ => 0)
      orthSpins orthSpins_unit ![|W|] (fun e => by fin_cases e; exact abs_nonneg W)]
    unfold sdNetworkFreeCap
    have horth : dotProduct (orthSpins 0) (orthSpins 1) = 0 := by
      simp [orthSpins, dotProduct, Fin.sum_univ_three]
    simp [singleBondGraph, horth]
  have hcont := r0Profile_costSlopeExt_continuousOn hr
  have hright_raw : HasDerivWithinAt (profileCost0 r0Profile r) (4 / r) (Set.Ici 0) 0 := by
    rw [hasDerivWithinAt_iff_tendsto_slope, Metric.tendsto_nhds]
    intro ε hε
    have hcont0 : ContinuousWithinAt (profileCostSlopeExt r0Profile r) (Set.Ici 0) 0 :=
      hcont 0 Set.self_mem_Ici
    rw [Metric.continuousWithinAt_iff] at hcont0
    obtain ⟨δ, hδ, hδ_ball⟩ := hcont0 (ε / 2) (half_pos hε)
    rw [Filter.eventually_iff_exists_mem]
    refine ⟨Set.Ioo (0 : ℝ) δ, ?_, fun k hk => ?_⟩
    · have hset : Set.Ioo (0 : ℝ) δ = (Set.Ici (0 : ℝ) \ {(0 : ℝ)}) ∩ Set.Iio δ := by
        ext x; simp [lt_iff_le_and_ne, ne_comm]
      rw [hset]
      exact inter_mem_nhdsWithin _ (Iio_mem_nhds hδ)
    · have hk_pos : 0 < k := hk.1
      have hk_lt : k < δ := hk.2
      have hcost0 : profileCost0 r0Profile r 0 = 0 := by
        unfold profileCost0; exact intervalIntegral.integral_same
      have hint_f : IntervalIntegrable (profileCostSlopeExt r0Profile r) MeasureTheory.volume 0 k :=
        (hcont.mono (by rw [Set.uIcc_of_le hk_pos.le]; exact Set.Icc_subset_Ici_self)).intervalIntegrable
      have hdiff : profileCost0 r0Profile r k - profileCost0 r0Profile r 0 - (4 / r) * k =
          ∫ u in (0 : ℝ)..k, (profileCostSlopeExt r0Profile r u - 4 / r) := by
        rw [hcost0, sub_zero, profileCost0, intervalIntegral.integral_sub hint_f intervalIntegrable_const,
          intervalIntegral.integral_const, smul_eq_mul, sub_zero]
        ring
      have hbound : ‖∫ u in (0 : ℝ)..k, (profileCostSlopeExt r0Profile r u - 4 / r)‖ ≤
          (ε / 2) * |k - 0| := by
        apply intervalIntegral.norm_integral_le_of_norm_le_const
        intro u hu
        rw [Set.uIoc_of_le hk_pos.le] at hu
        have hu_ge : (0 : ℝ) ≤ u := hu.1.le
        have hu_dist : dist u 0 < δ := by
          rw [Real.dist_eq, sub_zero, abs_of_nonneg hu_ge]
          exact lt_of_le_of_lt hu.2 hk_lt
        have hcl := hδ_ball hu_ge hu_dist
        have h0_eq : profileCostSlopeExt r0Profile r 0 = 4 / r := by simp [profileCostSlopeExt]
        rw [Real.dist_eq, h0_eq] at hcl
        simpa [Real.norm_eq_abs] using hcl.le
      rw [Real.dist_eq, slope_def_field, sub_zero, hcost0, sub_zero]
      have hrew : profileCost0 r0Profile r k / k - 4 / r =
          (profileCost0 r0Profile r k - profileCost0 r0Profile r 0 - (4 / r) * k) / k := by
        rw [hcost0]; field_simp [hk_pos.ne']; ring
      rw [hrew, hdiff, abs_div, abs_of_pos hk_pos]
      rw [Real.norm_eq_abs, sub_zero, abs_of_pos hk_pos] at hbound
      have hdiv_le : |∫ u in (0 : ℝ)..k, (profileCostSlopeExt r0Profile r u - 4 / r)| / k ≤ ε / 2 := by
        rw [div_le_iff₀ hk_pos]; linarith
      linarith
  have hright_abs : HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (4 / r) (Set.Ici 0) 0 :=
    hright_raw.congr (fun W hW => by simp [abs_of_nonneg (Set.mem_Ici.mp hW)]) (by simp)
  have hleft_abs : HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (-(4 / r)) (Set.Iic 0) 0 := by
    have hcomp : HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r (-W))
        ((4 / r) * (-1)) (Set.Iic 0) 0 := by
      have hneg : HasDerivWithinAt (fun W : ℝ => -W) (-1) (Set.Iic 0) 0 :=
        (hasDerivAt_neg (0 : ℝ)).hasDerivWithinAt
      have hmaps : Set.MapsTo (fun W : ℝ => -W) (Set.Iic (0 : ℝ)) (Set.Ici (0 : ℝ)) :=
        fun W hW => Set.mem_Ici.mpr (neg_nonneg.mpr (Set.mem_Iic.mp hW))
      have hright_neg0 : HasDerivWithinAt (profileCost0 r0Profile r) (4 / r) (Set.Ici 0) (-(0 : ℝ)) := by
        rwa [neg_zero]
      exact hright_neg0.comp 0 hneg hmaps
    have hcomp' : HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r (-W)) (-(4 / r)) (Set.Iic 0) 0 := by
      simpa using hcomp
    exact hcomp'.congr (fun W hW => by simp [abs_of_nonpos (Set.mem_Iic.mp hW)]) (by simp)
  have hs2_right : HasDerivWithinAt (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
      (-(4 / r)) (Set.Ici 0) 0 := by
    simpa only [hs2_eq] using hright_abs.fun_neg
  have hs2_left : HasDerivWithinAt (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
      (4 / r) (Set.Iic 0) 0 := by
    simpa only [hs2_eq, neg_neg] using hleft_abs.fun_neg
  have hndiff : ¬ DifferentiableAt ℝ (fun W : ℝ =>
      s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|]) 0 := by
    rintro ⟨f', hf'⟩
    have hd := hf'.hasDerivAt
    have h1 : f' 1 = -(4 / r) := by
      rw [← (hd.hasDerivWithinAt (s := Set.Ici (0 : ℝ))).derivWithin (uniqueDiffWithinAt_Ici (0 : ℝ)),
        hs2_right.derivWithin (uniqueDiffWithinAt_Ici (0 : ℝ))]
    have h2 : f' 1 = 4 / r := by
      rw [← (hd.hasDerivWithinAt (s := Set.Iic (0 : ℝ))).derivWithin (uniqueDiffWithinAt_Iic (0 : ℝ)),
        hs2_left.derivWithin (uniqueDiffWithinAt_Iic (0 : ℝ))]
    have hpos : (0 : ℝ) < 4 / r := by positivity
    linarith
  exact ⟨hs2_eq, hright_abs, hleft_abs, hs2_right, hs2_left, hndiff⟩

/-- **Node 7 (`su2_clr_profile_opponent_channels_and_signed_spine_obstruction`, `.rooted`,
`spine_law_strict`):**
Unifies `R_U1` (`Spine.clr`) and `R_SU2` (`su2Profile`) under one `CLRProfile` interface, proves the
signed-CLR neutrality obstruction (including the non-differentiable `± 4 / r` cost cusp at `W = 0` on
`s2NetworkFreeCap`), and establishes the dual opponent-channel Stationary Ignorance dichotomy separating
sublinear Bessel profiles (`r0Profile`, `su2Profile`) from bistable `gwwProfile` (every leaf genuinely
rooted in `s2NetworkFreeCap` or `Spine.clr`, with zero token anchors):
1. **`su2Profile` Direct `S²` Living LLG Ascent:** `ContinuousOn (profileCostSlopeExt su2Profile r) (Ici 0)`
   with origin slope `4 / r`, AND direct continuous-time Free Coherence Capital ascent on
   `s2NetworkFreeCap su2Profile` (`SpineSU2.su2Energy`) along coupled Living LLG + `su2Profile` dynamics.
2. **Signed-CLR Neutrality Obstruction on `Spine.clr` & `s2NetworkFreeCap` (Theorem 3.1):**
   (a) Odd-`R₀` PSD failure at `r = 8, c = 1, W = -1`: `R0 (-1) < 0` and `Spine.clr η (1/8) 0 (-1) < 0`
       for `η > 0`;
   (b) Exact `± 4 / r` origin cost cusp on `s2NetworkFreeCap r0Profile` at orthogonal spins
       (`HasDerivWithinAt ... ∓(4/r)` on `Ici 0` / `Iic 0` and `¬ DifferentiableAt ... 0`);
   (c) Grönwall finite-time non-crossing & zero-invariance for even-mobility signed `R₀(|W|)` flow
       (bridged to `Spine.clr` on `k ≥ 0`), proving `W(0) = 0 → ∀ t, W(t) = 0`,
       `W(0) > 0 → ∀ t, W(t) > 0`, and `W(0) < 0 → ∀ t, W(t) < 0`.
3. **Dual Nonnegative Opponent Channels `(k⁺, k⁻)` & Bessel vs. `gwwProfile` Stationary Ignorance:**
   (a) `Spine.clr` equilibrium complementarity: any nonnegative equilibrium pair `(k⁺, k⁻)` on
       `(c, -c)` satisfies rest-point invariance on BOTH channels, `k⁺ * k⁻ = 0`,
       `0 < k⁺ → 4 / r⁺ < c`, and `0 < k⁻ → c < -(4 / r⁻)` (universal arbitrary-`CLRProfile` pair
       complementarity sits cleanly in Node 9 `.mathematics`);
   (b) Closed Bessel Stationary Ignorance window `-(4 / r⁻) ≤ c ≤ 4 / r⁺` on BOTH `Spine.clr`
       (`r0Profile`) and `su2Profile` (strictly negative drift on every positive channel);
   (c) Explicit `gwwProfile` sub-threshold positive equilibrium witness at `c = 1, r = 88/27 < 4`
       (`R_gww 1 = 27/44`, exact positive equilibrium `k* = 1`) contrasted with strict negativity of
       `Spine.clr η (88/27)⁻¹ 0 k < 0` for every `k > 0`. -/
theorem su2_clr_profile_opponent_channels_and_signed_spine_obstruction :
    (∀ {n m : ℕ} (g : BondGraph n m) (r α : ℝ) (h : Fin n → Fin 3 → ℝ)
      (γ : Fin n → ℝ) (η : Fin m → ℝ)
      (x : ℝ → Fin n → Fin 3 → ℝ) (hx : ∀ s i, vecNormSq (x s i) = 1)
      (k : ℝ → Fin m → ℝ) (t : ℝ),
      0 < r → 0 ≤ α → (∀ e, 0 ≤ η e) → (∀ e, 0 < k t e) →
      (∀ i, HasDerivAt (fun s => x s i)
        (llgRHS (γ i) α (x t i) (effField g (k t) h (x t) i)) t) →
      (∀ e, HasDerivAt (fun s => k s e)
        (vecProfileClr su2Profile (η e) r (x t (g.src e)) (x t (g.dst e)) (k t e)) t) →
      ContinuousOn (profileCostSlopeExt su2Profile r) (Set.Ici (0 : ℝ)) ∧
      let rate :=
        α * ∑ i : Fin n, vecNormSq (tangentProjVec (x t i) (effField g (k t) h (x t) i)) +
        ∑ e : Fin m, η e * R_SU2 (k t e) *
          (dotProduct (x t (g.src e)) (x t (g.dst e)) - profileCostSlope su2Profile r (k t e)) ^ 2
      HasDerivAt (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) rate t ∧
      0 ≤ deriv (fun s => s2NetworkFreeCap su2Profile g r h (x s) (hx s) (k s)) t) ∧
    ((∀ {η : ℝ}, 0 < η → R0 (-1) < 0 ∧ Spine.clr η (1 / 8) 0 (-1) < 0) ∧
     (∀ {r : ℝ}, 0 < r →
      (∀ W : ℝ, s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|] =
        -profileCost0 r0Profile r |W|) ∧
      HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (4 / r) (Set.Ici 0) 0 ∧
      HasDerivWithinAt (fun W : ℝ => profileCost0 r0Profile r |W|) (-(4 / r)) (Set.Iic 0) 0 ∧
      HasDerivWithinAt (fun W : ℝ =>
        s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
        (-(4 / r)) (Set.Ici 0) 0 ∧
      HasDerivWithinAt (fun W : ℝ =>
        s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|])
        (4 / r) (Set.Iic 0) 0 ∧
      ¬ DifferentiableAt ℝ (fun W : ℝ =>
        s2NetworkFreeCap r0Profile singleBondGraph r (fun _ => 0) orthSpins orthSpins_unit ![|W|]) 0) ∧
     (∀ {η r M : ℝ} (c W : ℝ → ℝ),
      0 ≤ η → 0 < r → 0 ≤ M → (∀ t, |c t| ≤ M) →
      (∀ t, HasDerivAt W (η * (c t * R0 |W t| - 2 * W t / r)) t) →
      (∀ Δφ k, 0 ≤ k → η * (Real.cos Δφ * R0 |k| - 2 * k / r) = Spine.clr η r⁻¹ Δφ k) ∧
      (W 0 = 0 → ∀ t, W t = 0) ∧
      (0 < W 0 → ∀ t, 0 < W t) ∧
      (W 0 < 0 → ∀ t, W t < 0))) ∧
    ((∀ (ηpos ηneg rpos rneg c kpos kneg : ℝ),
      0 < ηpos → 0 < ηneg → 0 < rpos → 0 < rneg → -1 ≤ c → c ≤ 1 →
      0 ≤ kpos → 0 ≤ kneg →
      Spine.clr ηpos rpos⁻¹ (Real.arccos c) kpos = 0 →
      Spine.clr ηneg rneg⁻¹ (Real.arccos (-c)) kneg = 0 →
      Spine.clr ηpos rpos⁻¹ (Real.arccos c) 0 = 0 ∧
      Spine.clr ηneg rneg⁻¹ (Real.arccos (-c)) 0 = 0 ∧
      kpos * kneg = 0 ∧
      (0 < kpos → 4 / rpos < c) ∧
      (0 < kneg → c < -(4 / rneg))) ∧
     (∀ (ηpos ηneg rpos rneg c kpos kneg : ℝ),
      0 < ηpos → 0 < ηneg → 0 < rpos → 0 < rneg →
      -(4 / rneg) ≤ c → c ≤ 4 / rpos → -1 ≤ c → c ≤ 1 →
      (0 < kpos → Spine.clr ηpos rpos⁻¹ (Real.arccos c) kpos < 0 ∧
        profileClr su2Profile ηpos rpos⁻¹ (Real.arccos c) kpos < 0) ∧
      (0 < kneg → Spine.clr ηneg rneg⁻¹ (Real.arccos (-c)) kneg < 0 ∧
        profileClr su2Profile ηneg rneg⁻¹ (Real.arccos (-c)) kneg < 0)) ∧
     (∀ {η : ℝ}, 0 < η →
      R_gww 1 = 27 / 44 ∧
      (88 / 27 : ℝ) < 4 ∧
      profileClr gwwProfile η (88 / 27 : ℝ)⁻¹ 0 1 = 0 ∧
      (∀ k : ℝ, 0 < k → Spine.clr η (88 / 27 : ℝ)⁻¹ 0 k < 0))) := by
  refine ⟨?_, ⟨?_, fun hr => r0Profile_abs_cost_cusp hr, ?_⟩, ⟨?_, ?_, ?_⟩⟩
  · intro n m g r α h γ η x hx k t hr hα hη hk dx dk
    have hasc := su2Profile_s2_continuous_ascent g r α h γ η x hx k t hr hα hη hk dx dk
    exact ⟨su2Profile_costSlopeExt_continuousOn hr, hasc.1, hasc.2⟩
  · intro η hη
    have hodd : R0 (-1) = -R0 1 := by
      unfold R0
      have hI0_even : I0 (-1) = I0 1 := by
        unfold I0
        have hcongr : ∫ θ in (0 : ℝ)..Real.pi, Real.exp ((-1) * Real.cos θ) =
            ∫ θ in (0 : ℝ)..Real.pi, Real.exp (1 * Real.cos (Real.pi - θ)) :=
          intervalIntegral.integral_congr fun θ _ => by rw [Real.cos_pi_sub]; ring_nf
        rw [hcongr]
        simpa using intervalIntegral.integral_comp_sub_left
          (fun u => Real.exp (1 * Real.cos u)) Real.pi (a := 0) (b := Real.pi)
      have hI1_odd : I1 (-1) = -I1 1 := by
        unfold I1
        have hcongr : ∫ θ in (0 : ℝ)..Real.pi, Real.exp ((-1) * Real.cos θ) * Real.cos θ =
            -(∫ θ in (0 : ℝ)..Real.pi, Real.exp (1 * Real.cos (Real.pi - θ)) * Real.cos (Real.pi - θ)) := by
          rw [← intervalIntegral.integral_neg]
          refine intervalIntegral.integral_congr fun θ _ => by rw [Real.cos_pi_sub]; ring_nf
        rw [hcongr]
        have hsub := intervalIntegral.integral_comp_sub_left
          (fun u => Real.exp (1 * Real.cos u) * Real.cos u) Real.pi (a := 0) (b := Real.pi)
        simp only [sub_zero, sub_self] at hsub
        rw [hsub]; ring
      rw [hI1_odd, hI0_even, neg_div]
    have hR0_1 : (1 / 4 : ℝ) < R0 1 := by
      have hs := Foundation.Bessel.scha_sharp 1 one_pos
      have hR_lt : R0 1 < 1 := R0_lt_one 1
      have hR_pos : 0 < R0 1 := div_pos (I1_pos 1 one_pos) (I0_pos 1)
      nlinarith
    refine ⟨by linarith, ?_⟩
    unfold Spine.clr
    rw [Real.cos_zero, mul_one, hodd]
    exact mul_neg_of_pos_of_neg hη (by linarith)
  · intro η r M c W hη hr hM hc hW
    have hbridge : ∀ Δφ k, 0 ≤ k → η * (Real.cos Δφ * R0 |k| - 2 * k / r) = Spine.clr η r⁻¹ Δφ k := by
      intro Δφ k hk
      unfold Spine.clr
      rw [abs_of_nonneg hk]
      ring
    have hg := signed_clr_gronwall_no_cross hη hr hM c W hc hW
    exact ⟨hbridge, hg.1, hg.2.1, hg.2.2⟩
  · intro ηpos ηneg rpos rneg c kpos kneg hηp hηn hrp hrn hc1 hc2 hkp hkn heqp heqn
    have h0p : Spine.clr ηpos rpos⁻¹ (Real.arccos c) 0 = 0 := by
      unfold Spine.clr; rw [Foundation.Rung0.R0_zero]; ring
    have h0n : Spine.clr ηneg rneg⁻¹ (Real.arccos (-c)) 0 = 0 := by
      unfold Spine.clr; rw [Foundation.Rung0.R0_zero]; ring
    have hthr_p : 0 < kpos → 4 / rpos < c := by
      intro hkpos
      unfold Spine.clr at heqp
      rw [Real.cos_arccos hc1 hc2] at heqp
      have hbal : R0 kpos * c - 2 * rpos⁻¹ * kpos = 0 := (mul_eq_zero.mp heqp).resolve_left hηp.ne'
      have hR_pos : 0 < R0 kpos := div_pos (I1_pos kpos hkpos) (I0_pos kpos)
      have hR_lt : R0 kpos < kpos / 2 := SettledLattice.R0_lt_half hkpos
      have hc_pos : 0 < c := by
        have hrhs : 0 < 2 * rpos⁻¹ * kpos := by positivity
        nlinarith
      have hstrict : 2 * rpos⁻¹ * kpos < c * (kpos / 2) := by nlinarith
      have h4 : 4 * rpos⁻¹ < c := by nlinarith
      simpa [div_eq_mul_inv] using h4
    have hthr_n : 0 < kneg → c < -(4 / rneg) := by
      intro hkneg
      unfold Spine.clr at heqn
      rw [Real.cos_arccos (by linarith) (by linarith)] at heqn
      have hbal : R0 kneg * (-c) - 2 * rneg⁻¹ * kneg = 0 := (mul_eq_zero.mp heqn).resolve_left hηn.ne'
      have hR_pos : 0 < R0 kneg := div_pos (I1_pos kneg hkneg) (I0_pos kneg)
      have hR_lt : R0 kneg < kneg / 2 := SettledLattice.R0_lt_half hkneg
      have hc_neg : 0 < -c := by
        have hrhs : 0 < 2 * rneg⁻¹ * kneg := by positivity
        nlinarith
      have hstrict : 2 * rneg⁻¹ * kneg < (-c) * (kneg / 2) := by nlinarith
      have h4 : 4 * rneg⁻¹ < -c := by nlinarith
      have : 4 / rneg < -c := by simpa [div_eq_mul_inv] using h4
      linarith
    have hcomp : kpos * kneg = 0 := by
      by_contra hne
      have hkp_pos : 0 < kpos := lt_of_le_of_ne hkp (fun h => hne (by rw [← h, zero_mul]))
      have hkn_pos : 0 < kneg := lt_of_le_of_ne hkn (fun h => hne (by rw [← h, mul_zero]))
      have h1 : 4 / rpos < c := hthr_p hkp_pos
      have h2 : c < -(4 / rneg) := hthr_n hkn_pos
      have hp1 : 0 < 4 / rpos := by positivity
      have hp2 : 0 < 4 / rneg := by positivity
      linarith
    exact ⟨h0p, h0n, hcomp, hthr_p, hthr_n⟩
  · intro ηpos ηneg rpos rneg c kpos kneg hηp hηn hrp hrn hcl hcu hc1 hc2
    constructor
    · intro hkp
      have hcos : Real.cos (Real.arccos c) = c := Real.cos_arccos hc1 hc2
      have hR0_pos : 0 < R0 kpos := div_pos (I1_pos kpos hkp) (I0_pos kpos)
      have hR0_lt : R0 kpos < kpos / 2 := SettledLattice.R0_lt_half hkp
      have hRsu2_pos : 0 < R_SU2 kpos := R_SU2_pos hkp
      have hRsu2_lt : R_SU2 kpos < kpos / 2 := R_SU2_lt_half hkp
      have hmul : c * (kpos / 2) ≤ 2 * rpos⁻¹ * kpos := by
        have h1 : c / 2 ≤ 2 * rpos⁻¹ := by
          rw [div_le_iff₀ (by norm_num : (0 : ℝ) < 2)]
          rw [div_eq_mul_inv] at hcu; linarith
        nlinarith
      constructor
      · unfold Spine.clr; rw [hcos]
        apply mul_neg_of_pos_of_neg hηp
        by_cases hc0 : 0 < c
        · nlinarith
        · have : c * R0 kpos ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (not_lt.mp hc0) hR0_pos.le
          have : 0 < 2 * rpos⁻¹ * kpos := by positivity
          linarith
      · unfold profileClr su2Profile; rw [hcos]
        apply mul_neg_of_pos_of_neg hηp
        by_cases hc0 : 0 < c
        · nlinarith
        · have : R_SU2 kpos * c ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hRsu2_pos.le (not_lt.mp hc0)
          have : 0 < 2 * rpos⁻¹ * kpos := by positivity
          linarith
    · intro hkn
      have hcos : Real.cos (Real.arccos (-c)) = -c := Real.cos_arccos (by linarith) (by linarith)
      have hR0_pos : 0 < R0 kneg := div_pos (I1_pos kneg hkn) (I0_pos kneg)
      have hR0_lt : R0 kneg < kneg / 2 := SettledLattice.R0_lt_half hkn
      have hRsu2_pos : 0 < R_SU2 kneg := R_SU2_pos hkn
      have hRsu2_lt : R_SU2 kneg < kneg / 2 := R_SU2_lt_half hkn
      have hcu' : -c ≤ 4 / rneg := by linarith
      have hmul : (-c) * (kneg / 2) ≤ 2 * rneg⁻¹ * kneg := by
        have h1 : (-c) / 2 ≤ 2 * rneg⁻¹ := by
          rw [div_le_iff₀ (by norm_num : (0 : ℝ) < 2)]
          rw [div_eq_mul_inv] at hcu'; linarith
        nlinarith
      constructor
      · unfold Spine.clr; rw [hcos]
        apply mul_neg_of_pos_of_neg hηn
        by_cases hc0 : 0 < -c
        · nlinarith
        · have : (-c) * R0 kneg ≤ 0 := mul_nonpos_of_nonpos_of_nonneg (not_lt.mp hc0) hR0_pos.le
          have : 0 < 2 * rneg⁻¹ * kneg := by positivity
          linarith
      · unfold profileClr su2Profile; rw [hcos]
        apply mul_neg_of_pos_of_neg hηn
        by_cases hc0 : 0 < -c
        · nlinarith
        · have : R_SU2 kneg * (-c) ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hRsu2_pos.le (not_lt.mp hc0)
          have : 0 < 2 * rneg⁻¹ * kneg := by positivity
          linarith
  · intro η hη
    have hgww1 : R_gww 1 = 27 / 44 := by unfold R_gww; norm_num
    refine ⟨hgww1, by norm_num, ?_, ?_⟩
    · unfold profileClr; dsimp only [gwwProfile]; rw [Real.cos_zero, hgww1]; ring
    · intro k hk
      unfold Spine.clr
      rw [Real.cos_zero, mul_one]
      have hlt := SettledLattice.R0_lt_half hk
      exact mul_neg_of_pos_of_neg hη (by linarith)

end SU2ProfileAndOpponentChannels

/-! ## Section 2 — Physical-Time Fast Depletion & 3-Tier Living `CliffordCLR` Archive Clock -/

section DepletionAndArchiveClock

/-- Depletion-augmented `S²` free coherence capital directly rooted in `s2NetworkFreeCap`
(`SpineSU2.su2Energy`): `F_tot = s2NetworkFreeCap - (κ/2) ∑_i ξ_i²`. -/
def depNetworkFreeCap (P : CLRProfile) {n m : ℕ} (g : BondGraph n m) (r : ℝ)
    (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) (κ : ℝ) (ξ : Fin n → ℝ) : ℝ :=
  s2NetworkFreeCap P g r h x hx k - (κ / 2) * ∑ i : Fin n, (ξ i) ^ 2

/-- Zero-padding embedding of a depletion vector `ξ : Fin N → ℝ` into `Fin (N + M) → ℝ`. -/
def padDepletion {N M : ℕ} (ξ : Fin N → ℝ) : Fin (N + M) → ℝ :=
  fun i => if h : i.val < N then ξ ⟨i.val, h⟩ else 0

/-- Embed an `N`-site bond graph into `N + M` sites without adding bonds on the `M` unused vocabulary
slots. -/
def padBondGraph {N m : ℕ} (M : ℕ) (g : BondGraph N m) : BondGraph (N + M) m where
  src e := Fin.castAdd M (g.src e)
  dst e := Fin.castAdd M (g.dst e)

/-- Zero-pad external fields on `M` unused vocabulary slots. -/
def padField {N : ℕ} (M : ℕ) (h : Fin N → Fin 3 → ℝ) : Fin (N + M) → Fin 3 → ℝ :=
  fun i => if hi : i.val < N then h ⟨i.val, hi⟩ else 0

/-- Pad `N` unit spins to `N + M` unit spins using `e₀ = ![1, 0, 0]` on unused slots. -/
def padSpin {N : ℕ} (M : ℕ) (x : Fin N → Fin 3 → ℝ) : Fin (N + M) → Fin 3 → ℝ :=
  fun i => if hi : i.val < N then x ⟨i.val, hi⟩ else ![1, 0, 0]

lemma padSpin_unit {N : ℕ} (M : ℕ) {x : Fin N → Fin 3 → ℝ} (hx : ∀ i, vecNormSq (x i) = 1) :
    ∀ i : Fin (N + M), vecNormSq (padSpin M x i) = 1 := by
  intro i
  unfold padSpin
  split_ifs with hi
  · exact hx ⟨i.val, hi⟩
  · simp [vecNormSq, dotProduct, Fin.sum_univ_three]

/-- Guarded 3-tier archive page transition built directly on `Spine.clr`:
`RETIRED` (`retired = true`) annihilates any bond weight `k₀` to `0` regardless of alignment `Δφ`;
active pages (`retired = false`) advance by exact `Spine.clr` step `k + Spine.clr η r⁻¹ Δφ k`. -/
def guardedSpineArchiveStep (η r Δφ : ℝ) (st : ℝ × Bool) : ℝ × Bool :=
  if st.2 then (0, true) else (st.1 + Spine.clr η r⁻¹ Δφ st.1, false)

/-- Iterated `T`-step guarded `Spine.clr` archive trajectory. -/
def guardedSpineArchiveTraj (η r Δφ : ℝ) : ℕ → ℝ × Bool → ℝ × Bool
  | 0, st => st
  | T + 1, st => guardedSpineArchiveTraj η r Δφ T (guardedSpineArchiveStep η r Δφ st)

private lemma padDepletion_sum_sq {N M : ℕ} (ξ : Fin N → ℝ) :
    ∑ i : Fin (N + M), (padDepletion (M := M) ξ i) ^ 2 = ∑ i : Fin N, (ξ i) ^ 2 := by
  have heq : ∑ i : Fin (N + M), (padDepletion (M := M) ξ i) ^ 2 =
      ∑ i : Fin N ⊕ Fin M, (padDepletion (M := M) ξ (finSumFinEquiv i)) ^ 2 :=
    (Fintype.sum_equiv finSumFinEquiv _ _ (fun _ => rfl)).symm
  rw [heq, Fintype.sum_sum_type]
  have hL : ∑ i : Fin N, (padDepletion (M := M) ξ (finSumFinEquiv (Sum.inl i))) ^ 2 =
      ∑ i : Fin N, (ξ i) ^ 2 := by
    refine Finset.sum_congr rfl fun i _ => ?_
    simp [padDepletion, finSumFinEquiv, Fin.castAdd, i.isLt]
  have hR : ∑ j : Fin M, (padDepletion (M := M) ξ (finSumFinEquiv (Sum.inr j))) ^ 2 = 0 := by
    refine Finset.sum_eq_zero fun j _ => ?_
    have hnot : ¬ (N + j.val < N) := by omega
    simp [padDepletion, finSumFinEquiv, Fin.natAdd, hnot]
  rw [hL, hR, add_zero]

private lemma depNetworkFreeCap_pad_eq (P : CLRProfile) {N m : ℕ} (M : ℕ)
    (g : BondGraph N m) (r : ℝ) (h : Fin N → Fin 3 → ℝ)
    (x : Fin N → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
    (k : Fin m → ℝ) (hk : ∀ e, 0 ≤ k e) (κ : ℝ) (ξ : Fin N → ℝ) :
    depNetworkFreeCap P (padBondGraph M g) r (padField M h) (padSpin M x) (padSpin_unit M hx)
      k κ (padDepletion (M := M) ξ) = depNetworkFreeCap P g r h x hx k κ ξ := by
  unfold depNetworkFreeCap
  rw [s2NetworkFreeCap_eq_sdNetworkFreeCap_local P (padBondGraph M g) r (padField M h)
        (padSpin M x) (padSpin_unit M hx) k hk,
      s2NetworkFreeCap_eq_sdNetworkFreeCap_local P g r h x hx k hk,
      padDepletion_sum_sq]
  unfold sdNetworkFreeCap
  have hbond : ∑ e : Fin m, k e * dotProduct (padSpin M x ((padBondGraph M g).src e))
        (padSpin M x ((padBondGraph M g).dst e)) =
      ∑ e : Fin m, k e * dotProduct (x (g.src e)) (x (g.dst e)) := by
    refine Finset.sum_congr rfl fun e _ => ?_
    simp [padBondGraph, padSpin, Fin.castAdd, (g.src e).isLt, (g.dst e).isLt]
  have hfield : ∑ i : Fin (N + M), dotProduct (padField M h i) (padSpin M x i) =
      ∑ i : Fin N, dotProduct (h i) (x i) := by
    have heq : ∑ i : Fin (N + M), dotProduct (padField M h i) (padSpin M x i) =
        ∑ i : Fin N ⊕ Fin M,
          dotProduct (padField M h (finSumFinEquiv i)) (padSpin M x (finSumFinEquiv i)) :=
      (Fintype.sum_equiv finSumFinEquiv _ _ (fun _ => rfl)).symm
    rw [heq, Fintype.sum_sum_type]
    have hL : ∑ i : Fin N, dotProduct (padField M h (finSumFinEquiv (Sum.inl i)))
          (padSpin M x (finSumFinEquiv (Sum.inl i))) =
        ∑ i : Fin N, dotProduct (h i) (x i) := by
      refine Finset.sum_congr rfl fun i _ => ?_
      simp [padField, padSpin, finSumFinEquiv, Fin.castAdd, i.isLt]
    have hR : ∑ j : Fin M, dotProduct (padField M h (finSumFinEquiv (Sum.inr j)))
          (padSpin M x (finSumFinEquiv (Sum.inr j))) = 0 := by
      refine Finset.sum_eq_zero fun j _ => ?_
      have hnot : ¬ (N + j.val < N) := by omega
      simp [padField, finSumFinEquiv, Fin.natAdd, hnot]
    rw [hL, hR, add_zero]
  rw [hbond, hfield]

private lemma vocab_coupled_retention_tendsto_one (T : ℕ) :
    Tendsto (fun n : ℕ => ((n : ℝ) / ((n : ℝ) + 1)) ^ T) atTop (nhds (1 : ℝ)) := by
  have hbase : Tendsto (fun n : ℕ => (n : ℝ) / ((n : ℝ) + 1)) atTop (nhds (1 : ℝ)) := by
    have h1 : Tendsto (fun n : ℕ => (1 : ℝ) - 1 / ((n : ℝ) + 1)) atTop (nhds (1 - 0)) :=
      tendsto_const_nhds.sub (tendsto_one_div_add_atTop_nhds_zero_nat)
    rw [sub_zero] at h1
    refine h1.congr' ?_
    filter_upwards [eventually_ge_atTop 1] with n _
    have hpos : (n : ℝ) + 1 ≠ 0 := by positivity
    field_simp [hpos]; ring
  simpa only [one_pow] using hbase.pow T

/-- Iterated `T`-step spine `c = 0` (`Δφ = π/2`) cooling trajectory directly on `Spine.clr`. -/
def spineCoolingTraj (η r : ℝ) (T : ℕ) (k₀ : ℝ) : ℝ :=
  (fun k => k + Spine.clr η r⁻¹ (Real.pi / 2) k)^[T] k₀

private lemma cooling_traj_closed_form (P : CLRProfile) (η r : ℝ) (T : ℕ) (k₀ : ℝ) :
    profileBondTraj P η r⁻¹ (Real.pi / 2) T k₀ = (1 - 2 * η / r) ^ T * k₀ := by
  induction T generalizing k₀ with
  | zero => simp [profileBondTraj]
  | succ T ih =>
    simp only [profileBondTraj, profileBondStep, profileClr, Real.cos_pi_div_two, mul_zero, zero_sub]
    rw [ih]
    rw [pow_succ]; ring

private lemma spineCoolingTraj_closed_form (η r : ℝ) (T : ℕ) (k₀ : ℝ) :
    spineCoolingTraj η r T k₀ = (1 - 2 * η / r) ^ T * k₀ := by
  induction T generalizing k₀ with
  | zero => simp [spineCoolingTraj]
  | succ T ih =>
    rw [spineCoolingTraj, Function.iterate_succ_apply]
    change spineCoolingTraj η r T (k₀ + Spine.clr η r⁻¹ (Real.pi / 2) k₀) = _
    rw [ih]
    unfold Spine.clr
    rw [Real.cos_pi_div_two, pow_succ]
    ring

private lemma guardedSpineArchiveTraj_retired (η r Δφ k₀ : ℝ) (T : ℕ) :
    guardedSpineArchiveTraj η r Δφ (T + 1) (k₀, true) = (0, true) := by
  induction T generalizing k₀ with
  | zero => simp [guardedSpineArchiveTraj, guardedSpineArchiveStep]
  | succ T ih =>
    simp only [guardedSpineArchiveTraj, guardedSpineArchiveStep, ↓reduceIte]
    exact ih 0

private lemma guardedSpineArchiveTraj_active (η r Δφ k₀ : ℝ) (T : ℕ) :
    guardedSpineArchiveTraj η r Δφ T (k₀, false) =
      ((fun k => k + Spine.clr η r⁻¹ Δφ k)^[T] k₀, false) := by
  induction T generalizing k₀ with
  | zero => simp [guardedSpineArchiveTraj]
  | succ T ih =>
    simp only [guardedSpineArchiveTraj, guardedSpineArchiveStep, Bool.false_eq_true, ↓reduceIte,
      Function.iterate_succ_apply]
    exact ih _

/-- **Node 8 (`physical_time_depletion_archive_sleep_and_spine_cooling_clock`, `.rooted`,
`spine_law_strict`):**
Certifies physical-time fast depletion (curing `Phase 12C`'s vocabulary-size trap) and the 3-tier
living `CliffordCLR` archive sleep clock directly on Foundation's spine objects (`s2NetworkFreeCap`
and `Spine.clr`, with every leaf genuinely rooted and zero token anchors):
1. **Physical-Time Fast Depletion on `depNetworkFreeCap` (`s2NetworkFreeCap`):**
   With `τ_ref := Δt / log(1 + 1 / s)` (`Δt > 0, s ≥ 1`) coupled directly into
   `ξ_i(u) = ξ₀ i * exp(-u / τ_ref)`:
   (a) `0 < τ_ref`, `ξ̇_i = -ξ_i / τ_ref`, and exact per-tick decay `ξ_i(t + Δt) = (s / (s + 1)) ξ_i(t)`;
   (b) `depNetworkFreeCap` ascends at rate `(κ / τ_ref) ∑ ξ_i² ≥ 0`, with strict ascent `> 0` whenever
       `∃ i, ξ₀ i ≠ 0`;
   (c) Exact full-capital and dynamical invariance under zero-padded vocabulary expansion
       `Fin n → Fin (n + M)` (`padBondGraph`, `padField`, `padSpin`, `padDepletion`).
   (The pure-analysis `Phase 12C` real lockup `(N / (N + 1))^T → 1` and 42-tick witness sit cleanly in
   Node 9 `.mathematics`.)
2. **3-Tier Living `CliffordCLR` Archive Dichotomy & Cooling Clock on `Spine.clr` & `su2Profile`:**
   (a) `HOT` (`c = 1, r > 4`): unique supercritical positive equilibrium `K* > 0` for BOTH `Spine.clr`
       (`r0Profile`) and `cliffordCLR_SU2` (`su2Profile`, with bracket `1 - 4/r < K* < r/2`);
   (b) `COLD_AUDIT` (`c = 0`, `Δφ = π/2`): universal profile-independent cooling matching
       `Spine.clr η r⁻¹ (π/2) k = -(2 η / r) k`, closed-form iterated decay `(1 - 2 η / r)^T k₀`,
       physical nonnegativity, strict monotone contraction (`η < r / 2`), and asymptotic extinction
       `Tendsto ... atTop (nhds 0)` for `0 < η ≤ r / 2, 0 < k₀`, plus exact 12-step clock separation
       `4 (3/4)^12 < 7/20 < 4 (5/6)^12` (`r = 8` vs `r = 12`);
   (c) `RETIRED` permanence directly on `guardedSpineArchiveTraj` (`Spine.clr`): annihilates ANY
       initial weight `k₀` to `(0, true)` at step `T + 1`, matches iterated `Spine.clr` on active pages
       (`retired = false`), and separates retired vs. active pages on concrete cooling (`(4, false) ↦ (3, false)`
       vs `(4, true) ↦ (0, true)`) and supercritical (`Δφ = 0`, active `> 0` vs retired `= 0`) witnesses. -/
theorem physical_time_depletion_archive_sleep_and_spine_cooling_clock :
    (∀ (P : CLRProfile) {n m : ℕ} (M : ℕ) (g : BondGraph n m) (r κ Δt s : ℝ)
      (h : Fin n → Fin 3 → ℝ) (x : Fin n → Fin 3 → ℝ) (hx : ∀ i, vecNormSq (x i) = 1)
      (k : Fin m → ℝ) (ξ₀ : Fin n → ℝ) (t : ℝ),
      0 < κ → 0 < Δt → 1 ≤ s → (∀ e, 0 ≤ k e) →
      let τ_ref : ℝ := Δt / Real.log (1 + 1 / s)
      let ξ : ℝ → Fin n → ℝ := fun u i => ξ₀ i * Real.exp (-(u / τ_ref))
      0 < τ_ref ∧
      (∀ i, HasDerivAt (fun u => ξ u i) (-(ξ t i) / τ_ref) t) ∧
      (∀ i, ξ (t + Δt) i = (s / (s + 1)) * ξ t i) ∧
      HasDerivAt (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u))
        ((κ / τ_ref) * ∑ i : Fin n, (ξ t i) ^ 2) t ∧
      0 ≤ deriv (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u)) t ∧
      ((∃ i, ξ₀ i ≠ 0) → 0 < deriv (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u)) t) ∧
      depNetworkFreeCap P (padBondGraph M g) r (padField M h) (padSpin M x) (padSpin_unit M hx)
        k κ (padDepletion (M := M) (ξ t)) = depNetworkFreeCap P g r h x hx k κ (ξ t) ∧
      (∀ u i, padDepletion (M := M) (ξ u) i =
        padDepletion (M := M) ξ₀ i * Real.exp (-(u / τ_ref)))) ∧
    ((∀ (η r : ℝ), 0 < η → 4 < r →
      (∃! K : ℝ, 0 < K ∧ Spine.clr η (1 / r) 0 K = 0) ∧
      (∃! K : ℝ, 0 < K ∧ cliffordCLR_SU2 η (1 / r) K = 0 ∧ (1 - 4 / r < K ∧ K < r / 2))) ∧
     (∀ (P : CLRProfile) (η r k₀ : ℝ) (T : ℕ),
      profileClr P η r⁻¹ (Real.pi / 2) k₀ = Spine.clr η r⁻¹ (Real.pi / 2) k₀ ∧
      Spine.clr η r⁻¹ (Real.pi / 2) k₀ = -(2 * η / r) * k₀ ∧
      profileBondTraj P η r⁻¹ (Real.pi / 2) T k₀ = spineCoolingTraj η r T k₀ ∧
      spineCoolingTraj η r T k₀ = (1 - 2 * η / r) ^ T * k₀) ∧
     (∀ (η r k₀ : ℝ), 0 < η → 0 < r → η ≤ r / 2 → 0 < k₀ →
      (∀ T, 0 ≤ spineCoolingTraj η r T k₀) ∧
      (η < r / 2 → StrictAnti (fun T => spineCoolingTraj η r T k₀)) ∧
      Tendsto (fun T => spineCoolingTraj η r T k₀) atTop (nhds 0)) ∧
     (spineCoolingTraj 1 8 12 4 = 4 * (3 / 4 : ℝ) ^ 12 ∧
      spineCoolingTraj 1 12 12 4 = 4 * (5 / 6 : ℝ) ^ 12 ∧
      Spine.clr 1 (8 : ℝ)⁻¹ (Real.pi / 2) 4 = -1 ∧
      spineCoolingTraj 1 8 12 4 < (7 / 20 : ℝ) ∧
      (7 / 20 : ℝ) < spineCoolingTraj 1 12 12 4) ∧
     ((∀ (η r Δφ k₀ : ℝ) (T : ℕ),
       guardedSpineArchiveTraj η r Δφ (T + 1) (k₀, true) = (0, true) ∧
       guardedSpineArchiveTraj η r Δφ T (k₀, false) =
         ((fun k => k + Spine.clr η r⁻¹ Δφ k)^[T] k₀, false)) ∧
      guardedSpineArchiveTraj 1 8 (Real.pi / 2) 1 (4, false) = (3, false) ∧
      guardedSpineArchiveTraj 1 8 (Real.pi / 2) 1 (4, true) = (0, true) ∧
      0 < (guardedSpineArchiveTraj 1 8 0 1 (1, false)).1 ∧
      (guardedSpineArchiveTraj 1 8 0 1 (1, true)).1 = 0)) := by
  refine ⟨?_, ⟨?_, ?_, ?_, ?_, ?_⟩⟩
  · intro P n m M g r κ Δt s h x hx k ξ₀ t hκ hΔ hs hk τ_ref ξ
    have hs_pos : 0 < s := by linarith
    have h1s_gt1 : 1 < 1 + 1 / s := by linarith [div_pos one_pos hs_pos]
    have hlog_pos : 0 < Real.log (1 + 1 / s) := Real.log_pos h1s_gt1
    have hτ : 0 < τ_ref := div_pos hΔ hlog_pos
    have hξd : ∀ i : Fin n, HasDerivAt (fun u => ξ u i) (-(ξ t i) / τ_ref) t := by
      intro i
      have hexp : HasDerivAt (fun u => Real.exp (-(u / τ_ref)))
          (Real.exp (-(t / τ_ref)) * (-(1 / τ_ref))) t := by
        have h1 := ((hasDerivAt_id t).div_const τ_ref).neg.exp
        refine h1.congr_deriv ?_; simp only [Pi.neg_apply, id_eq, one_div]
      have h2 := hexp.const_mul (ξ₀ i)
      refine h2.congr_deriv ?_; dsimp only [ξ]; ring
    have hexp_tick : Real.exp (-(Δt / τ_ref)) = s / (s + 1) := by
      have hdiv : -(Δt / τ_ref) = -Real.log (1 + 1 / s) := by
        dsimp only [τ_ref]; field_simp [hΔ.ne', hlog_pos.ne']
      rw [hdiv, Real.exp_neg, Real.exp_log (by linarith)]
      field_simp [hs_pos.ne', (show s + 1 ≠ 0 by linarith)]
    have htick_ξ : ∀ i : Fin n, ξ (t + Δt) i = (s / (s + 1)) * ξ t i := by
      intro i
      dsimp only [ξ]
      have hadd : -((t + Δt) / τ_ref) = -(t / τ_ref) + -(Δt / τ_ref) := by ring
      rw [hadd, Real.exp_add, hexp_tick]; ring
    have hdep_d : HasDerivAt (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u))
        ((κ / τ_ref) * ∑ i : Fin n, (ξ t i) ^ 2) t := by
      unfold depNetworkFreeCap
      have hsum : HasDerivAt (fun u => ∑ i : Fin n, (ξ u i) ^ 2)
          (∑ i : Fin n, 2 * ξ t i * (-(ξ t i) / τ_ref)) t :=
        HasDerivAt.fun_sum fun i _ => by simpa using (hξd i).fun_pow 2
      have htot := (hasDerivAt_const t (s2NetworkFreeCap P g r h x hx k)).sub (hsum.const_mul (κ / 2))
      refine htot.congr_deriv ?_
      rw [zero_sub, ← neg_mul, Finset.mul_sum, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => by ring
    have hnn : 0 ≤ deriv (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u)) t := by
      rw [hdep_d.deriv]
      exact mul_nonneg (by positivity) (Finset.sum_nonneg fun i _ => sq_nonneg _)
    have hstrict : (∃ i, ξ₀ i ≠ 0) →
        0 < deriv (fun u => depNetworkFreeCap P g r h x hx k κ (ξ u)) t := by
      rintro ⟨i₀, hi₀⟩
      rw [hdep_d.deriv]
      have hterm_pos : 0 < (ξ t i₀) ^ 2 := by
        have hne : ξ t i₀ ≠ 0 := mul_ne_zero hi₀ (Real.exp_pos _).ne'
        exact sq_pos_of_ne_zero hne
      have hsum_pos : 0 < ∑ i : Fin n, (ξ t i) ^ 2 :=
        lt_of_lt_of_le hterm_pos
          (Finset.single_le_sum (fun i _ => sq_nonneg (ξ t i)) (Finset.mem_univ i₀))
      exact mul_pos (div_pos hκ hτ) hsum_pos
    have hpad_dyn : ∀ u i, padDepletion (M := M) (ξ u) i =
        padDepletion (M := M) ξ₀ i * Real.exp (-(u / τ_ref)) := by
      intro u i
      unfold padDepletion
      split_ifs with hi
      · rfl
      · simp
    exact ⟨hτ, hξd, htick_ξ, hdep_d, hnn, hstrict,
      depNetworkFreeCap_pad_eq P M g r h x hx k hk κ (ξ t), hpad_dyn⟩
  · intro η r hη hr
    have hu1 := (cliffordCLR_U1_existsUnique_iff hη (by linarith : 0 < r)).mpr hr
    have hu1' : ∃! K : ℝ, 0 < K ∧ Spine.clr η (1 / r) 0 K = 0 := by
      simpa only [cliffordCLR_U1_eq_spine_clr] using hu1
    exact ⟨hu1', cliffordCLR_SU2_existsUnique_bracket hη hr⟩
  · intro P η r k₀ T
    refine ⟨?_, ?_, ?_, spineCoolingTraj_closed_form η r T k₀⟩
    · unfold profileClr Spine.clr; rw [Real.cos_pi_div_two]; ring
    · unfold Spine.clr; rw [Real.cos_pi_div_two]; ring
    · rw [cooling_traj_closed_form, spineCoolingTraj_closed_form]
  · intro η r k₀ hη hr hηle hk₀
    have hq_nn : 0 ≤ 1 - 2 * η / r := by
      have : 2 * η / r ≤ 1 := by rw [div_le_one hr]; linarith
      linarith
    have hq_lt1 : 1 - 2 * η / r < 1 := by
      have : 0 < 2 * η / r := by positivity
      linarith
    refine ⟨fun T => ?_, fun hlt => ?_, ?_⟩
    · rw [spineCoolingTraj_closed_form]
      exact mul_nonneg (pow_nonneg hq_nn T) hk₀.le
    · have hq_pos : 0 < 1 - 2 * η / r := by
        have : 2 * η / r < 1 := by rw [div_lt_one hr]; linarith
        linarith
      intro a b hab
      simp only [spineCoolingTraj_closed_form]
      exact mul_lt_mul_of_pos_right (pow_lt_pow_right_of_lt_one₀ hq_pos hq_lt1 hab) hk₀
    · have htend : Tendsto (fun T : ℕ => (1 - 2 * η / r) ^ T) atTop (nhds 0) :=
        tendsto_pow_atTop_nhds_zero_of_lt_one hq_nn hq_lt1
      have hmul := htend.mul_const k₀
      rw [zero_mul] at hmul
      simpa only [spineCoolingTraj_closed_form] using hmul
  · have h8 : spineCoolingTraj 1 8 12 4 = 4 * (3 / 4 : ℝ) ^ 12 := by
      rw [spineCoolingTraj_closed_form]; norm_num
    have h12 : spineCoolingTraj 1 12 12 4 = 4 * (5 / 6 : ℝ) ^ 12 := by
      rw [spineCoolingTraj_closed_form]; norm_num
    refine ⟨h8, h12, ?_, ?_, ?_⟩
    · unfold Spine.clr; rw [Real.cos_pi_div_two]; norm_num
    · rw [h8]; norm_num
    · rw [h12]; norm_num
  · refine ⟨fun η r Δφ k₀ T =>
      ⟨guardedSpineArchiveTraj_retired η r Δφ k₀ T,
       guardedSpineArchiveTraj_active η r Δφ k₀ T⟩, ?_, ?_, ?_, ?_⟩
    · simp only [guardedSpineArchiveTraj, guardedSpineArchiveStep, Bool.false_eq_true, ↓reduceIte]
      unfold Spine.clr; rw [Real.cos_pi_div_two]; norm_num
    · simp [guardedSpineArchiveTraj, guardedSpineArchiveStep]
    · simp only [guardedSpineArchiveTraj, guardedSpineArchiveStep, Bool.false_eq_true, ↓reduceIte]
      unfold Spine.clr; rw [Real.cos_zero, mul_one]
      have hR_pos : 0 < R0 1 := div_pos (I1_pos 1 one_pos) (I0_pos 1)
      linarith
    · simp [guardedSpineArchiveTraj, guardedSpineArchiveStep]

end DepletionAndArchiveClock

/-! ## Section 3 — Activity–Fatigue Non-Gradient Obstructions, Rotating Bells & Live Context Caps -/

section FatigueBellsAndContextCaps

/-- Counter-clockwise 2D quarter-turn skew matrix `J₂ = [[0, -1], [1, 0]]` representing `i` on `ℂ ≅ ℝ²`. -/
def matJ2 : Matrix (Fin 2) (Fin 2) ℝ :=
  !![0, -1; 1, 0]

/-- Rotating complex bell state `b(s) = exp(-r_b s) · r₀ (cos(ω s + φ₀), sin(ω s + φ₀))`. -/
def rotBell (r₀ ω r_b φ₀ s : ℝ) : Fin 2 → ℝ :=
  ![BellTransport.trace r₀ r_b s * Real.cos (ω * s + φ₀),
    BellTransport.trace r₀ r_b s * Real.sin (ω * s + φ₀)]

/-- Rotating bell quadratic storage energy `H_b(b) = (κ / 2) ‖b‖²`. -/
def bellEnergy (κ : ℝ) (b : Fin 2 → ℝ) : ℝ :=
  (κ / 2) * vecNormSq b

/-- Genuine `C²` diagonal-mobility activity–fatigue obstruction (Theorem 3.2(i)–(ii)) via Schwarz
symmetry (`second_derivative_symmetric`): under nonnegative diagonal mobilities `(mp, mξ)` that either
depend only on their own coordinate (`∂_ξ mp = 0 ∧ ∂_p mξ = 0`) OR are evaluated at a rest point
(`∇F = 0`), the cross-responses `(∂_ξ ṗ)(∂_p ξ̇)` are nonnegative, ruling out opposite-sign
activity–fatigue coupling. -/
private lemma c2_activity_fatigue_diagonal_obstruction
    (F : ℝ × ℝ → ℝ) (F' : ℝ × ℝ → (ℝ × ℝ →L[ℝ] ℝ))
    (F2 : ℝ × ℝ →L[ℝ] ℝ × ℝ →L[ℝ] ℝ)
    (mp mξ : ℝ × ℝ → ℝ) (mp' mξ' : ℝ) (p ξ : ℝ)
    (hF : ∀ w, HasFDerivAt F (F' w) w)
    (hF2 : HasFDerivAt F' F2 (p, ξ))
    (hmp_nn : 0 ≤ mp (p, ξ)) (hmξ_nn : 0 ≤ mξ (p, ξ))
    (hmp_d : HasDerivAt (fun s => mp (p, ξ + s)) mp' 0)
    (hmξ_d : HasDerivAt (fun s => mξ (p + s, ξ)) mξ' 0)
    (hcond : (mp' = 0 ∧ mξ' = 0) ∨ (F' (p, ξ) (1, 0) = 0 ∧ F' (p, ξ) (0, 1) = 0)) :
    let vp : ℝ × ℝ → ℝ := fun w => mp w * F' w (1, 0)
    let vξ : ℝ × ℝ → ℝ := fun w => mξ w * F' w (0, 1)
    HasDerivAt (fun s => vp (p, ξ + s)) (mp (p, ξ) * F2 (0, 1) (1, 0)) 0 ∧
    HasDerivAt (fun s => vξ (p + s, ξ)) (mξ (p, ξ) * F2 (0, 1) (1, 0)) 0 ∧
    0 ≤ deriv (fun s => vp (p, ξ + s)) 0 * deriv (fun s => vξ (p + s, ξ)) 0 ∧
    ¬ (deriv (fun s => vp (p, ξ + s)) 0 < 0 ∧ 0 < deriv (fun s => vξ (p + s, ξ)) 0) := by
  intro vp vξ
  have hsym : F2 (1, 0) (0, 1) = F2 (0, 1) (1, 0) :=
    second_derivative_symmetric hF hF2 (1, 0) (0, 1)
  have hline_ξ : HasDerivAt (fun s : ℝ => (p, ξ + s)) (0, 1) 0 :=
    (hasDerivAt_const (0 : ℝ) p).prodMk ((hasDerivAt_id (0 : ℝ)).const_add ξ)
  have hpt_ξ : (p, ξ + (0 : ℝ)) = (p, ξ) := by simp
  have hF2_ξ : HasFDerivAt F' F2 (p, ξ + (0 : ℝ)) := by rwa [hpt_ξ]
  have hd_Fp : HasDerivAt (fun s : ℝ => F' (p, ξ + s) (1, 0)) (F2 (0, 1) (1, 0)) 0 := by
    have h1 : HasDerivAt (fun s : ℝ => F' (p, ξ + s)) (F2 (0, 1)) 0 :=
      hF2_ξ.comp_hasDerivAt (0 : ℝ) hline_ξ
    exact (h1.clm_apply (hasDerivAt_const (0 : ℝ) ((1 : ℝ), (0 : ℝ)))).congr_deriv (by simp)
  have hline_p : HasDerivAt (fun s : ℝ => (p + s, ξ)) (1, 0) 0 :=
    ((hasDerivAt_id (0 : ℝ)).const_add p).prodMk (hasDerivAt_const (0 : ℝ) ξ)
  have hpt_p : (p + (0 : ℝ), ξ) = (p, ξ) := by simp
  have hF2_p : HasFDerivAt F' F2 (p + (0 : ℝ), ξ) := by rwa [hpt_p]
  have hd_Fξ : HasDerivAt (fun s : ℝ => F' (p + s, ξ) (0, 1)) (F2 (0, 1) (1, 0)) 0 := by
    have h1 : HasDerivAt (fun s : ℝ => F' (p + s, ξ)) (F2 (1, 0)) 0 :=
      hF2_p.comp_hasDerivAt (0 : ℝ) hline_p
    exact (h1.clm_apply (hasDerivAt_const (0 : ℝ) ((0 : ℝ), (1 : ℝ)))).congr_deriv (by simp [hsym])
  have hdvp_raw := hmp_d.mul hd_Fp
  have hdvξ_raw := hmξ_d.mul hd_Fξ
  have hdvp : HasDerivAt (fun s => vp (p, ξ + s)) (mp (p, ξ) * F2 (0, 1) (1, 0)) 0 := by
    refine hdvp_raw.congr_deriv ?_
    rcases hcond with ⟨h1, _⟩ | ⟨h1, _⟩ <;> simp [h1]
  have hdvξ : HasDerivAt (fun s => vξ (p + s, ξ)) (mξ (p, ξ) * F2 (0, 1) (1, 0)) 0 := by
    refine hdvξ_raw.congr_deriv ?_
    rcases hcond with ⟨_, h2⟩ | ⟨_, h2⟩ <;> simp [h2]
  have hprod : 0 ≤ deriv (fun s => vp (p, ξ + s)) 0 * deriv (fun s => vξ (p + s, ξ)) 0 := by
    rw [hdvp.deriv, hdvξ.deriv]
    have hrew : mp (p, ξ) * F2 (0, 1) (1, 0) * (mξ (p, ξ) * F2 (0, 1) (1, 0)) =
        mp (p, ξ) * mξ (p, ξ) * (F2 (0, 1) (1, 0)) ^ 2 := by ring
    rw [hrew]
    exact mul_nonneg (mul_nonneg hmp_nn hmξ_nn) (sq_nonneg _)
  exact ⟨hdvp, hdvξ, hprod, fun ⟨h1, h2⟩ => by nlinarith [h1, h2, hprod]⟩

private lemma sym_pd_2x2_discriminant_nonneg (a b c x y z : ℝ)
    (ha : 0 < a) (hdet : 0 < a * c - b ^ 2) :
    let M : Matrix (Fin 2) (Fin 2) ℝ := !![a, b; b, c]
    let H : Matrix (Fin 2) (Fin 2) ℝ := !![x, y; y, z]
    0 ≤ (Matrix.trace (M * H)) ^ 2 - 4 * (M * H).det := by
  intro M H
  have htr : Matrix.trace (M * H) = a * x + 2 * b * y + c * z := by
    simp [M, H, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]; ring
  have hdetMH : (M * H).det = (a * c - b ^ 2) * (x * z - y ^ 2) := by
    rw [Matrix.det_mul, Matrix.det_fin_two, Matrix.det_fin_two]
    simp [M, H]; ring
  rw [htr, hdetMH]
  have hid : a ^ 2 * ((a * x + 2 * b * y + c * z) ^ 2 - 4 * (a * c - b ^ 2) * (x * z - y ^ 2)) =
      (a ^ 2 * x + 2 * a * b * y + (2 * b ^ 2 - a * c) * z) ^ 2 +
        4 * (a * c - b ^ 2) * (a * y + b * z) ^ 2 := by ring
  have hrhs : 0 ≤ (a ^ 2 * x + 2 * a * b * y + (2 * b ^ 2 - a * c) * z) ^ 2 +
      4 * (a * c - b ^ 2) * (a * y + b * z) ^ 2 := by
    have h1 := sq_nonneg (a ^ 2 * x + 2 * a * b * y + (2 * b ^ 2 - a * c) * z)
    have h2 : 0 ≤ 4 * (a * c - b ^ 2) * (a * y + b * z) ^ 2 := by
      exact mul_nonneg (by linarith) (sq_nonneg _)
    linarith
  have ha2 : 0 < a ^ 2 := pow_pos ha 2
  nlinarith [hid, hrhs, ha2]

private lemma rotBell_ode_and_energy (κ r₀ ω r_b φ₀ s : ℝ) (hκ : κ ≠ 0) :
    let b := rotBell r₀ ω r_b φ₀
    let L : Matrix (Fin 2) (Fin 2) ℝ := (ω / κ) • matJ2
    let M : Matrix (Fin 2) (Fin 2) ℝ := (r_b / κ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)
    let gradH : Fin 2 → ℝ := κ • b s
    matJ2ᵀ = -matJ2 ∧
    dotProduct gradH (L *ᵥ gradH) = 0 ∧
    (∀ i : Fin 2, HasDerivAt (fun u => b u i) ((L *ᵥ gradH - M *ᵥ gradH) i) s) ∧
    bellEnergy κ (b s) = κ * ((BellTransport.trace r₀ r_b s) ^ 2 / 2) ∧
    bellEnergy κ (b s) = bellEnergy κ (b 0) * Real.exp (-(2 * r_b * s)) := by
  intro b L M gradH
  have hJ2 : matJ2ᵀ = -matJ2 := by ext i j; fin_cases i <;> fin_cases j <;> simp [matJ2]
  have hL_neut : dotProduct gradH (L *ᵥ gradH) = 0 := by
    rw [Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul]
    have h0 : dotProduct gradH (matJ2 *ᵥ gradH) = 0 := by
      simp [matJ2, Matrix.mulVec, dotProduct, Fin.sum_univ_two]
      ring
    rw [h0, mul_zero]
  have htr_d : HasDerivAt (fun u => BellTransport.trace r₀ r_b u)
      (-r_b * BellTransport.trace r₀ r_b s) s := by
    unfold BellTransport.trace
    have hexp : HasDerivAt (fun u => Real.exp (-(r_b * u)))
        (Real.exp (-(r_b * s)) * (-r_b)) s := by
      have := ((hasDerivAt_id s).const_mul r_b).neg.exp
      refine this.congr_deriv ?_; simp only [Pi.neg_apply, id_eq]; ring
    refine (hexp.const_mul r₀).congr_deriv ?_; ring
  have hθ : HasDerivAt (fun u => ω * u + φ₀) ω s := by
    simpa using ((hasDerivAt_id s).const_mul ω).add_const φ₀
  have hode : ∀ i : Fin 2, HasDerivAt (fun u => b u i) ((L *ᵥ gradH - M *ᵥ gradH) i) s := by
    intro i
    fin_cases i
    · have hd := htr_d.mul hθ.cos
      refine hd.congr_deriv ?_
      simp only [Fin.zero_eta, L, M, gradH, matJ2, b, rotBell, Matrix.smul_mulVec, Matrix.mulVec_smul,
        Matrix.one_mulVec, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Pi.sub_apply,
        Pi.smul_apply, smul_eq_mul, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val', Matrix.cons_val_fin_one]
      field_simp [hκ]; ring
    · have hd := htr_d.mul hθ.sin
      refine hd.congr_deriv ?_
      simp only [Fin.mk_one, L, M, gradH, matJ2, b, rotBell, Matrix.smul_mulVec, Matrix.mulVec_smul,
        Matrix.one_mulVec, Matrix.mulVec, dotProduct, Fin.sum_univ_two, Pi.sub_apply,
        Pi.smul_apply, smul_eq_mul, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
        Matrix.cons_val', Matrix.cons_val_fin_one]
      field_simp [hκ]; ring
  have hEn : ∀ u : ℝ, bellEnergy κ (b u) = κ * ((BellTransport.trace r₀ r_b u) ^ 2 / 2) := by
    intro u
    unfold bellEnergy vecNormSq dotProduct b rotBell
    rw [Fin.sum_univ_two]
    simp only [Matrix.cons_val_zero, Matrix.cons_val_one]
    have hcs := Real.cos_sq_add_sin_sq (ω * u + φ₀)
    linear_combination (κ / 2 * (BellTransport.trace r₀ r_b u) ^ 2) * hcs
  have hdecay : bellEnergy κ (b s) = bellEnergy κ (b 0) * Real.exp (-(2 * r_b * s)) := by
    rw [hEn s, hEn 0, BellTransport.excess_free_decay]
    simp only [BellTransport.trace, mul_zero, neg_zero, Real.exp_zero, mul_one]
    ring
  exact ⟨hJ2, hL_neut, hode, hEn s, hdecay⟩

private lemma precessing_cap_separation_bound {D : ℕ}
    (x a G d : Fin D → ℝ) (PiMat : Matrix (Fin D) (Fin D) ℝ)
    (α κ B C Db : ℝ)
    (hx : vecNormSq x = 1) (ha : vecNormSq a = 1)
    (hP_skew : PiMatᵀ = -PiMat) (hPx : PiMat *ᵥ x = 0)
    (hC : 0 ≤ C) (hDb : 0 ≤ Db)
    (hPop : ∀ y, vecNormSq (PiMat *ᵥ y) ≤ B ^ 2 * vecNormSq y)
    (hG : vecNormSq G ≤ C ^ 2) (hdx : dotProduct d x = 0) (hd : vecNormSq d ≤ Db ^ 2) :
    let v := (α • (1 - Matrix.vecMulVec x x) - PiMat) *ᵥ (κ • a + G) + d
    let s := Real.sqrt (vecNormSq (tangentProjVec x a))
    vecNormSq (tangentProjVec x a) = 1 - (dotProduct a x) ^ 2 ∧
    s * (α * κ * s - Real.sqrt (α ^ 2 + B ^ 2) * C - Db) ≤ dotProduct a v := by
  intro v s
  set y := tangentProjVec x a
  have hP_mul : ∀ w : Fin D → ℝ, (1 - Matrix.vecMulVec x x) *ᵥ w = tangentProjVec x w := by
    intro w
    rw [Matrix.sub_mulVec, Matrix.one_mulVec]
    funext i
    unfold tangentProjVec
    simp only [Matrix.mulVec, Matrix.vecMulVec, Matrix.of_apply, dotProduct, Pi.sub_apply,
      Pi.smul_apply, smul_eq_mul]
    have h1 : ∑ j : Fin D, x i * x j * w j = (∑ j : Fin D, x j * w j) * x i := by
      rw [Finset.sum_mul]; refine Finset.sum_congr rfl fun j _ => by ring
    rw [h1]
  have hy_orth : dotProduct x y = 0 := by
    unfold y tangentProjVec
    rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]
    have hxx : dotProduct x x = 1 := hx
    rw [hxx, mul_one, sub_self]
  have ha_split : a = y + dotProduct x a • x := by
    unfold y tangentProjVec; funext i; simp
  have hy_norm : vecNormSq y = 1 - (dotProduct a x) ^ 2 := by
    have h1 : vecNormSq a = vecNormSq y + (dotProduct x a) ^ 2 * vecNormSq x := by
      unfold vecNormSq
      conv_lhs => rw [ha_split]
      rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
        smul_dotProduct, dotProduct_smul, dotProduct_comm y x, hy_orth]
      simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
      ring
    rw [ha, hx, mul_one, dotProduct_comm x a] at h1
    linarith
  have hPa : PiMat *ᵥ a = PiMat *ᵥ y := by
    conv_lhs => rw [ha_split]
    rw [Matrix.mulVec_add, Matrix.mulVec_smul, hPx, smul_zero, add_zero]
  have hP_quad : ∀ w : Fin D → ℝ, dotProduct w (PiMat *ᵥ w) = 0 := fun w => by
    have h1 : dotProduct w (PiMat *ᵥ w) = dotProduct (PiMatᵀ *ᵥ w) w := by
      rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose]
    rw [hP_skew, Matrix.neg_mulVec, neg_dotProduct, dotProduct_comm (PiMat *ᵥ w) w] at h1
    linarith
  have ha_dot_P : ∀ w : Fin D → ℝ, dotProduct a (tangentProjVec x w) = dotProduct y w := by
    intro w
    conv_lhs => rw [ha_split]
    have hxw : dotProduct x (tangentProjVec x w) = 0 := by
      unfold tangentProjVec; rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]
      have hxx : dotProduct x x = 1 := hx
      rw [hxx, mul_one, sub_self]
    rw [add_dotProduct, smul_dotProduct, hxw, smul_zero, add_zero]
    unfold tangentProjVec
    rw [dotProduct_sub, dotProduct_smul, dotProduct_comm y x, hy_orth, smul_zero, sub_zero]
  have ha_dot_Pi : ∀ w : Fin D → ℝ, dotProduct a (-(PiMat *ᵥ w)) = dotProduct (PiMat *ᵥ y) w := by
    intro w
    rw [dotProduct_neg, Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, hP_skew,
      Matrix.neg_mulVec, neg_dotProduct, neg_neg, hPa]
  have hcs : ∀ u w : Fin D → ℝ, |dotProduct u w| ≤ Real.sqrt (vecNormSq u) * Real.sqrt (vecNormSq w) := by
    intro u w
    have hu : 0 ≤ vecNormSq u := by unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
    have hsq : (dotProduct u w) ^ 2 ≤ vecNormSq u * vecNormSq w := by
      unfold vecNormSq dotProduct
      simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ u w
    have h1 := Real.sqrt_le_sqrt hsq
    rw [Real.sqrt_sq_eq_abs, Real.sqrt_mul hu] at h1
    exact h1
  have hy_nn : 0 ≤ vecNormSq y := by
    unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
  have hs_sq : s * s = vecNormSq y := Real.mul_self_sqrt hy_nn
  have hs_nn : 0 ≤ s := Real.sqrt_nonneg _
  have h_expand : dotProduct a v = α * κ * vecNormSq y + dotProduct (α • y + PiMat *ᵥ y) G + dotProduct y d := by
    dsimp only [v]
    rw [dotProduct_add, Matrix.sub_mulVec, Matrix.smul_mulVec, hP_mul, Matrix.mulVec_add,
      Matrix.mulVec_smul, dotProduct_sub]
    have hP_lin : tangentProjVec x (κ • a + G) = κ • y + tangentProjVec x G := by
      rw [← hP_mul, Matrix.mulVec_add, Matrix.mulVec_smul, hP_mul, hP_mul]
    have h_part1 : dotProduct a (α • tangentProjVec x (κ • a + G)) =
        α * κ * vecNormSq y + dotProduct (α • y) G := by
      rw [hP_lin, smul_add, dotProduct_add, dotProduct_smul, dotProduct_smul, dotProduct_smul,
        smul_dotProduct, ha_dot_P G]
      have hay : dotProduct a y = vecNormSq y := by
        conv_lhs => rw [ha_split]
        rw [add_dotProduct, smul_dotProduct, hy_orth, smul_zero, add_zero]; rfl
      rw [hay]; simp only [smul_eq_mul]; ring
    have h_part2 : dotProduct a (-(κ • (PiMat *ᵥ a) + PiMat *ᵥ G)) = dotProduct (PiMat *ᵥ y) G := by
      rw [neg_add, dotProduct_add, ← smul_neg, dotProduct_smul, dotProduct_neg, hP_quad a,
        neg_zero, smul_zero, zero_add, ha_dot_Pi G]
    have h_part3 : dotProduct a d = dotProduct y d := by
      conv_lhs => rw [ha_split]
      rw [add_dotProduct, smul_dotProduct, dotProduct_comm x d, hdx, smul_zero, add_zero]
    have hneg_rew : dotProduct a (α • tangentProjVec x (κ • a + G)) -
          dotProduct a (κ • (PiMat *ᵥ a) + PiMat *ᵥ G) =
        dotProduct a (α • tangentProjVec x (κ • a + G)) +
          dotProduct a (-(κ • (PiMat *ᵥ a) + PiMat *ᵥ G)) := by
      rw [dotProduct_neg]; ring
    rw [hneg_rew, h_part1, h_part2, h_part3, add_dotProduct]
    ring
  have hnorm_combo : vecNormSq (α • y + PiMat *ᵥ y) ≤ (α ^ 2 + B ^ 2) * vecNormSq y := by
    unfold vecNormSq
    rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, dotProduct_comm (PiMat *ᵥ y) y, hP_quad y]
    simp only [smul_eq_mul, mul_zero, add_zero, zero_add]
    have hop := hPop y
    unfold vecNormSq at hop
    nlinarith [hop]
  have hG_bound : |dotProduct (α • y + PiMat *ᵥ y) G| ≤ Real.sqrt (α ^ 2 + B ^ 2) * s * C := by
    have h1 := hcs (α • y + PiMat *ᵥ y) G
    have h2 : Real.sqrt (vecNormSq (α • y + PiMat *ᵥ y)) ≤ Real.sqrt (α ^ 2 + B ^ 2) * s := by
      calc Real.sqrt (vecNormSq (α • y + PiMat *ᵥ y))
          ≤ Real.sqrt ((α ^ 2 + B ^ 2) * vecNormSq y) := Real.sqrt_le_sqrt hnorm_combo
        _ = Real.sqrt (α ^ 2 + B ^ 2) * s := Real.sqrt_mul (by positivity) _
    have h3 : Real.sqrt (vecNormSq G) ≤ C := by
      calc Real.sqrt (vecNormSq G) ≤ Real.sqrt (C ^ 2) := Real.sqrt_le_sqrt hG
        _ = C := Real.sqrt_sq hC
    have h4 : Real.sqrt (vecNormSq (α • y + PiMat *ᵥ y)) * Real.sqrt (vecNormSq G) ≤
        (Real.sqrt (α ^ 2 + B ^ 2) * s) * C :=
      mul_le_mul h2 h3 (Real.sqrt_nonneg _) (by positivity)
    exact le_trans h1 h4
  have hd_bound : |dotProduct y d| ≤ s * Db := by
    have h1 := hcs y d
    have h2 : Real.sqrt (vecNormSq d) ≤ Db := by
      calc Real.sqrt (vecNormSq d) ≤ Real.sqrt (Db ^ 2) := Real.sqrt_le_sqrt hd
        _ = Db := Real.sqrt_sq hDb
    have h3 : s * Real.sqrt (vecNormSq d) ≤ s * Db := mul_le_mul_of_nonneg_left h2 hs_nn
    exact le_trans h1 h3
  have hG_lb := (abs_le.mp hG_bound).1
  have hd_lb := (abs_le.mp hd_bound).1
  refine ⟨hy_norm, ?_⟩
  rw [h_expand, ← hs_sq]
  have hrhs : s * (α * κ * s - Real.sqrt (α ^ 2 + B ^ 2) * C - Db) =
      α * κ * (s * s) - Real.sqrt (α ^ 2 + B ^ 2) * s * C - s * Db := by ring
  linarith [hG_lb, hd_lb, hrhs]

/-- Forward invariance of a spherical cap `{x | c₀ ≤ a · x}` along any differentiable curve whose
dot product with `a` has strictly positive inward derivative whenever it touches the boundary `c₀`. -/
private lemma precessing_cap_forward_invariance {D : ℕ}
    (a : Fin D → ℝ) (x v : ℝ → Fin D → ℝ) (c₀ T : ℝ)
    (h0 : c₀ ≤ dotProduct a (x 0))
    (hx : ∀ t ∈ Set.Icc 0 T, HasDerivAt x (v t) t)
    (hinward : ∀ t ∈ Set.Ico 0 T, dotProduct a (x t) = c₀ → 0 < dotProduct a (v t)) :
    ∀ t ∈ Set.Icc 0 T, c₀ ≤ dotProduct a (x t) := by
  let g : ℝ → ℝ := fun t => c₀ - dotProduct a (x t)
  have hg_d : ∀ t ∈ Set.Icc 0 T, HasDerivAt g (-dotProduct a (v t)) t := by
    intro t ht
    have hdot : HasDerivAt (fun u => dotProduct a (x u)) (dotProduct a (v t)) t := by
      have hcoord : ∀ i : Fin D, HasDerivAt (fun u => a i * x u i) (a i * v t i) t := fun i =>
        (hasDerivAt_pi.mp (hx t ht) i).const_mul (a i)
      exact HasDerivAt.fun_sum fun i _ => hcoord i
    simpa [g] using (hasDerivAt_const t c₀).fun_sub hdot
  have hg_cont : ContinuousOn g (Set.Icc 0 T) := fun t ht => (hg_d t ht).continuousAt.continuousWithinAt
  have hbound := image_le_of_deriv_right_lt_deriv_boundary
    (f := g) (f' := fun t => -dotProduct a (v t)) (a := 0) (b := T)
    hg_cont
    (fun t ht => (hg_d t ⟨ht.1, ht.2.le⟩).hasDerivWithinAt)
    (B := fun _ => (0 : ℝ)) (B' := fun _ => (0 : ℝ))
    (by dsimp only [g]; linarith)
    (fun t => hasDerivAt_const t (0 : ℝ))
    (fun t ht hgt => by
      have hax : dotProduct a (x t) = c₀ := by dsimp only [g] at hgt; linarith
      linarith [hinward t ht hax])
  intro t ht
  have hle : g t ≤ 0 := hbound ht
  dsimp only [g] at hle
  linarith

/-- Arbitrary-dimensional spherical cap disjointness: if two unit anchors satisfy
`a₁ · a₂ < cos (ρ₁ + ρ₂)` (equivalently `∠(a₁, a₂) > ρ₁ + ρ₂`), no unit state `x` can lie in both
closed caps `{x | cos ρ₁ ≤ a₁ · x}` and `{x | cos ρ₂ ≤ a₂ · x}`. -/
private lemma spherical_cap_disjointness {D : ℕ}
    (a₁ a₂ x : Fin D → ℝ) (ρ₁ ρ₂ : ℝ)
    (ha₁ : vecNormSq a₁ = 1) (ha₂ : vecNormSq a₂ = 1) (hx : vecNormSq x = 1)
    (hρ₁ : 0 ≤ ρ₁) (hρ₂ : 0 ≤ ρ₂) (hpi : ρ₁ + ρ₂ ≤ Real.pi)
    (hcap₁ : Real.cos ρ₁ ≤ dotProduct a₁ x) (hcap₂ : Real.cos ρ₂ ≤ dotProduct a₂ x) :
    Real.cos (ρ₁ + ρ₂) ≤ dotProduct a₁ a₂ := by
  set y₁ := tangentProjVec x a₁
  set y₂ := tangentProjVec x a₂
  have hy₁_orth : dotProduct x y₁ = 0 := by
    unfold y₁ tangentProjVec; rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]
    have hxx : dotProduct x x = 1 := hx; rw [hxx, mul_one, sub_self]
  have hy₂_orth : dotProduct x y₂ = 0 := by
    unfold y₂ tangentProjVec; rw [dotProduct_sub, dotProduct_smul, smul_eq_mul]
    have hxx : dotProduct x x = 1 := hx; rw [hxx, mul_one, sub_self]
  have ha₁_split : a₁ = y₁ + dotProduct x a₁ • x := by unfold y₁ tangentProjVec; funext i; simp
  have ha₂_split : a₂ = y₂ + dotProduct x a₂ • x := by unfold y₂ tangentProjVec; funext i; simp
  have hnorm₁ : vecNormSq y₁ = 1 - (dotProduct a₁ x) ^ 2 := by
    have h1 : vecNormSq a₁ = vecNormSq y₁ + (dotProduct x a₁) ^ 2 * vecNormSq x := by
      unfold vecNormSq; conv_lhs => rw [ha₁_split]
      rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
        smul_dotProduct, dotProduct_smul, dotProduct_comm y₁ x, hy₁_orth]
      simp only [smul_eq_mul, mul_zero, add_zero, zero_add]; ring
    rw [ha₁, hx, mul_one, dotProduct_comm x a₁] at h1; linarith
  have hnorm₂ : vecNormSq y₂ = 1 - (dotProduct a₂ x) ^ 2 := by
    have h1 : vecNormSq a₂ = vecNormSq y₂ + (dotProduct x a₂) ^ 2 * vecNormSq x := by
      unfold vecNormSq; conv_lhs => rw [ha₂_split]
      rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
        smul_dotProduct, dotProduct_smul, dotProduct_comm y₂ x, hy₂_orth]
      simp only [smul_eq_mul, mul_zero, add_zero, zero_add]; ring
    rw [ha₂, hx, mul_one, dotProduct_comm x a₂] at h1; linarith
  have hdot : dotProduct a₁ a₂ = dotProduct a₁ x * dotProduct a₂ x + dotProduct y₁ y₂ := by
    conv_lhs => rw [ha₁_split, ha₂_split]
    rw [add_dotProduct, dotProduct_add, dotProduct_add, smul_dotProduct, dotProduct_smul,
      smul_dotProduct, dotProduct_smul, dotProduct_comm y₁ x, hy₁_orth, hy₂_orth]
    have hxx : dotProduct x x = 1 := hx
    rw [hxx, dotProduct_comm x a₁, dotProduct_comm x a₂]
    simp only [smul_eq_mul]; ring
  have hy₁_nn : 0 ≤ vecNormSq y₁ := by unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
  have hy₂_nn : 0 ≤ vecNormSq y₂ := by unfold vecNormSq dotProduct; exact Finset.sum_nonneg fun _ _ => mul_self_nonneg _
  have hcs : |dotProduct y₁ y₂| ≤ Real.sqrt (vecNormSq y₁) * Real.sqrt (vecNormSq y₂) := by
    have hsq : (dotProduct y₁ y₂) ^ 2 ≤ vecNormSq y₁ * vecNormSq y₂ := by
      unfold vecNormSq dotProduct
      simpa only [sq] using Finset.sum_mul_sq_le_sq_mul_sq Finset.univ y₁ y₂
    have h1 := Real.sqrt_le_sqrt hsq
    rwa [Real.sqrt_sq_eq_abs, Real.sqrt_mul hy₁_nn] at h1
  set c₁ := dotProduct a₁ x
  set c₂ := dotProduct a₂ x
  have hc₁_le : c₁ ≤ 1 := by
    have : 1 - c₁ ^ 2 ≥ 0 := by linarith [hnorm₁, hy₁_nn]
    nlinarith
  have hc₁_ge : -1 ≤ c₁ := by
    have : 1 - c₁ ^ 2 ≥ 0 := by linarith [hnorm₁, hy₁_nn]
    nlinarith
  have hc₂_le : c₂ ≤ 1 := by
    have : 1 - c₂ ^ 2 ≥ 0 := by linarith [hnorm₂, hy₂_nn]
    nlinarith
  have hc₂_ge : -1 ≤ c₂ := by
    have : 1 - c₂ ^ 2 ≥ 0 := by linarith [hnorm₂, hy₂_nn]
    nlinarith
  set θ₁ := Real.arccos c₁
  set θ₂ := Real.arccos c₂
  have hθ₁_cos : Real.cos θ₁ = c₁ := Real.cos_arccos hc₁_ge hc₁_le
  have hθ₂_cos : Real.cos θ₂ = c₂ := Real.cos_arccos hc₂_ge hc₂_le
  have hθ₁_sin : Real.sin θ₁ = Real.sqrt (1 - c₁ ^ 2) := Real.sin_arccos c₁
  have hθ₂_sin : Real.sin θ₂ = Real.sqrt (1 - c₂ ^ 2) := Real.sin_arccos c₂
  have hθ₁_le : θ₁ ≤ ρ₁ := by
    rw [← Real.arccos_cos hρ₁ (by linarith)]
    exact Real.arccos_le_arccos hcap₁
  have hθ₂_le : θ₂ ≤ ρ₂ := by
    rw [← Real.arccos_cos hρ₂ (by linarith)]
    exact Real.arccos_le_arccos hcap₂
  have hsum_le : θ₁ + θ₂ ≤ ρ₁ + ρ₂ := by linarith
  have hθ₁_nn : 0 ≤ θ₁ := Real.arccos_nonneg c₁
  have hθ₂_nn : 0 ≤ θ₂ := Real.arccos_nonneg c₂
  have hlb : Real.cos (θ₁ + θ₂) ≤ dotProduct a₁ a₂ := by
    rw [Real.cos_add, hθ₁_cos, hθ₂_cos, hθ₁_sin, hθ₂_sin, ← hnorm₁, ← hnorm₂, hdot]
    linarith [(abs_le.mp hcs).1]
  have hmono : Real.cos (ρ₁ + ρ₂) ≤ Real.cos (θ₁ + θ₂) :=
    Real.strictAntiOn_cos.antitoneOn
      ⟨by linarith, by linarith⟩ ⟨by linarith, hpi⟩ hsum_le
  linarith

/-- **Node 9 (`activity_fatigue_bells_and_live_context_cap_mathematics`, `.mathematics`):**
Pure-mathematics laws backing Theorem 3.2 (genuine `C²` activity–fatigue obstructions + sharp
counterexamples), `C2` rotating complex bells, §4.2 multi-thread live-coupling precessing cap
forward invariance & two-anchor separation, universal arbitrary-`CLRProfile` opponent complementarity,
and the `Phase 12C` vocabulary-coupled lockup contrast:
1. **Theorem 3.2 (Genuine `C²` Activity–Fatigue Pure-$M$ Obstructions & Sharp Witnesses):**
   (a) Genuine `C²` diagonal-mobility obstruction via Schwarz symmetry (`second_derivative_symmetric`):
       for nonnegative `(mp, mξ)` with `(∂_ξ mp = 0 ∧ ∂_p mξ = 0) ∨ ∇F = 0`, `(∂_ξ ṗ)(∂_p ξ̇) ≥ 0`;
   (b) Sharp cross-dependent mobility counterexample (`F(p,ξ) = p + ξ`, `mp = exp(-ξ) > 0`, `mξ = 1 + p > 0`)
       showing `∂_ξ ṗ = -1 < 0` and `∂_p ξ̇ = 1 > 0` when cross-dependence is allowed;
   (c) For ANY symmetric PD `2 × 2` mobility `M` and ANY symmetric Hessian `H`, `(tr(MH))² - 4 det(MH) ≥ 0`
       (purely real rest-point eigenvalues), whereas opposite-sign coupled Jacobian `[[-d_p, -b], [a, -d_ξ]]`
       has strictly negative discriminant whenever `4 a b > (d_p - d_ξ)²`;
   (d) Explicit constant off-diagonal symmetric PD witness `M = [[1, 1/2], [1/2, 1]]` (with explicit
       positive-definiteness proof `∀ v ≠ 0, 0 < vᵀ M v`), `H = [[-1, 1], [1, -3]]` giving
       `M H = [[-1/2, -1/2], [1/2, -5/2]]` (opposite-sign off-diagonal entries with real spectrum!).
2. **Rotating Complex Bells (`C2` & `BellTransport`):**
   With `J₂ = [[0, -1], [1, 0]]` and `H_b = (κ/2) ‖b‖²`, `rotBell` satisfies skew neutrality
   `⟨∇H_b, L ∇H_b⟩ = 0` and exact metriplectic ODE `ḃ = (ω/κ) J₂ ∇H_b - (r_b/κ) I₂ ∇H_b` with exact
   `2 r_b` excess free-energy decay matching `BellTransport.excess_free_decay`.
3. **Multi-Thread Working Context (`§4.2` & Theorem 4.1) & Pure-Analysis Companions:**
   (a) Flat-sum non-invertibility `(b₁ + d) + (b₂ - d) = b₁ + b₂` and orthogonal fiber isometry zero
       crosstalk (`E_iᵀ (∑_j E_j b_j) = b_i`);
   (b) **Theorem 4.1 (Full Dynamical Cap Invariance & Two-Anchor Separation):**
       instantaneous drift bound `a · v ≥ s (α κ s - √(α² + B²) C - D_b)` with `s² = 1 - (a · x)²`,
       strict inward drift on boundary `a · x = cos ρ` whenever `α κ sin ρ > √(α² + B²) C + D_b`,
       trajectory forward invariance `∀ t ∈ [0, T], c₀ ≤ a · x(t)`, and arbitrary-dimensional two-anchor
       spherical cap disjointness (`ρ₁ + ρ₂ ≤ π ∧ a₁ · a₂ < cos(ρ₁ + ρ₂) →` caps are disjoint);
   (c) **Sharpened Continuous Detuned-Locking Ceiling:** `Δω = 2 k sin θ ∧ 2 k / r = R0 k cos θ → |Δω| < r / 2`;
   (d) **Universal Arbitrary-`CLRProfile` Pair Complementarity & `Phase 12C` Lockup Contrast:**
       rest-point invariance of `(0, 0)` on BOTH channels + `k⁺ * k⁻ = 0` for every pair `(P⁺, P⁻)`,
       AND `lim_{N → ∞} (N / (N + 1))^T = 1` with 42-tick witness `(60/61)^42 < 1/2 < (50257/50258)^42`. -/
theorem activity_fatigue_bells_and_live_context_cap_mathematics :
    ((∀ (F : ℝ × ℝ → ℝ) (F' : ℝ × ℝ → (ℝ × ℝ →L[ℝ] ℝ))
        (F2 : ℝ × ℝ →L[ℝ] ℝ × ℝ →L[ℝ] ℝ)
        (mp mξ : ℝ × ℝ → ℝ) (mp' mξ' p ξ : ℝ),
        (∀ w, HasFDerivAt F (F' w) w) →
        HasFDerivAt F' F2 (p, ξ) →
        0 ≤ mp (p, ξ) → 0 ≤ mξ (p, ξ) →
        HasDerivAt (fun s => mp (p, ξ + s)) mp' 0 →
        HasDerivAt (fun s => mξ (p + s, ξ)) mξ' 0 →
        ((mp' = 0 ∧ mξ' = 0) ∨ (F' (p, ξ) (1, 0) = 0 ∧ F' (p, ξ) (0, 1) = 0)) →
        let vp : ℝ × ℝ → ℝ := fun w => mp w * F' w (1, 0)
        let vξ : ℝ × ℝ → ℝ := fun w => mξ w * F' w (0, 1)
        HasDerivAt (fun s => vp (p, ξ + s)) (mp (p, ξ) * F2 (0, 1) (1, 0)) 0 ∧
        HasDerivAt (fun s => vξ (p + s, ξ)) (mξ (p, ξ) * F2 (0, 1) (1, 0)) 0 ∧
        0 ≤ deriv (fun s => vp (p, ξ + s)) 0 * deriv (fun s => vξ (p + s, ξ)) 0 ∧
        ¬ (deriv (fun s => vp (p, ξ + s)) 0 < 0 ∧ 0 < deriv (fun s => vξ (p + s, ξ)) 0)) ∧
     (0 < Real.exp (-(0 : ℝ)) ∧ (0 : ℝ) < 1 + 0 ∧
      deriv (fun s : ℝ => Real.exp (-s)) 0 = -1 ∧
      deriv (fun s : ℝ => (1 : ℝ) + s) 0 = 1) ∧
     (∀ (a b c x y z : ℝ), 0 < a → 0 < a * c - b ^ 2 →
      let M : Matrix (Fin 2) (Fin 2) ℝ := !![a, b; b, c]
      let H : Matrix (Fin 2) (Fin 2) ℝ := !![x, y; y, z]
      0 ≤ (Matrix.trace (M * H)) ^ 2 - 4 * (M * H).det) ∧
     (∀ (d_p d_ξ a b : ℝ), (d_p - d_ξ) ^ 2 < 4 * a * b →
      let J : Matrix (Fin 2) (Fin 2) ℝ := !![-d_p, -b; a, -d_ξ]
      (Matrix.trace J) ^ 2 - 4 * J.det < 0) ∧
     (let M : Matrix (Fin 2) (Fin 2) ℝ := !![1, 1 / 2; 1 / 2, 1]
      let H : Matrix (Fin 2) (Fin 2) ℝ := !![-1, 1; 1, -3]
      Mᵀ = M ∧ (∀ v : Fin 2 → ℝ, v ≠ 0 → 0 < dotProduct v (M *ᵥ v)) ∧
      Hᵀ = H ∧ (M * H) 0 1 < 0 ∧ 0 < (M * H) 1 0 ∧
      (Matrix.trace (M * H)) ^ 2 - 4 * (M * H).det = 3)) ∧
    (∀ (κ r₀ ω r_b φ₀ s : ℝ), κ ≠ 0 →
      let b := rotBell r₀ ω r_b φ₀
      let L : Matrix (Fin 2) (Fin 2) ℝ := (ω / κ) • matJ2
      let M : Matrix (Fin 2) (Fin 2) ℝ := (r_b / κ) • (1 : Matrix (Fin 2) (Fin 2) ℝ)
      let gradH : Fin 2 → ℝ := κ • b s
      matJ2ᵀ = -matJ2 ∧
      dotProduct gradH (L *ᵥ gradH) = 0 ∧
      (∀ i : Fin 2, HasDerivAt (fun u => b u i) ((L *ᵥ gradH - M *ᵥ gradH) i) s) ∧
      bellEnergy κ (b s) = κ * ((BellTransport.trace r₀ r_b s) ^ 2 / 2) ∧
      bellEnergy κ (b s) = bellEnergy κ (b 0) * Real.exp (-(2 * r_b * s))) ∧
    ((∀ {D : ℕ} (b₁ b₂ d : Fin D → ℝ), (b₁ + d) + (b₂ - d) = b₁ + b₂) ∧
     (∀ {L d D : ℕ} (E : Fin L → Matrix (Fin D) (Fin d) ℝ) (b : Fin L → Fin d → ℝ),
      (∀ i j, (E i)ᵀ * E j = if i = j then 1 else 0) →
      ∀ i, (E i)ᵀ *ᵥ (∑ j : Fin L, E j *ᵥ b j) = b i) ∧
     ((∀ {D : ℕ} (x a G d : Fin D → ℝ) (PiMat : Matrix (Fin D) (Fin D) ℝ) (α κ B C Db : ℝ),
       vecNormSq x = 1 → vecNormSq a = 1 → PiMatᵀ = -PiMat → PiMat *ᵥ x = 0 →
       0 ≤ C → 0 ≤ Db →
       (∀ y, vecNormSq (PiMat *ᵥ y) ≤ B ^ 2 * vecNormSq y) →
       vecNormSq G ≤ C ^ 2 → dotProduct d x = 0 → vecNormSq d ≤ Db ^ 2 →
       let v := (α • (1 - Matrix.vecMulVec x x) - PiMat) *ᵥ (κ • a + G) + d
       let s := Real.sqrt (vecNormSq (tangentProjVec x a))
       vecNormSq (tangentProjVec x a) = 1 - (dotProduct a x) ^ 2 ∧
       s * (α * κ * s - Real.sqrt (α ^ 2 + B ^ 2) * C - Db) ≤ dotProduct a v) ∧
      (∀ {D : ℕ} (a : Fin D → ℝ) (x v : ℝ → Fin D → ℝ) (c₀ T : ℝ),
       c₀ ≤ dotProduct a (x 0) →
       (∀ t ∈ Set.Icc 0 T, HasDerivAt x (v t) t) →
       (∀ t ∈ Set.Ico 0 T, dotProduct a (x t) = c₀ → 0 < dotProduct a (v t)) →
       ∀ t ∈ Set.Icc 0 T, c₀ ≤ dotProduct a (x t)) ∧
      (∀ {D : ℕ} (a₁ a₂ x : Fin D → ℝ) (ρ₁ ρ₂ : ℝ),
       vecNormSq a₁ = 1 → vecNormSq a₂ = 1 → vecNormSq x = 1 →
       0 ≤ ρ₁ → 0 ≤ ρ₂ → ρ₁ + ρ₂ ≤ Real.pi →
       dotProduct a₁ a₂ < Real.cos (ρ₁ + ρ₂) →
       ¬ (Real.cos ρ₁ ≤ dotProduct a₁ x ∧ Real.cos ρ₂ ≤ dotProduct a₂ x))) ∧
     (∀ (k r Δω θ : ℝ), 0 < k → 0 < r →
      Δω = 2 * k * Real.sin θ → 2 * k / r = R0 k * Real.cos θ →
      |Δω| < r / 2) ∧
     ((∀ (Ppos Pneg : CLRProfile) (ηpos ηneg rpos rneg c kpos kneg : ℝ),
       0 < ηpos → 0 < ηneg → 0 < rpos → 0 < rneg → -1 ≤ c → c ≤ 1 →
       0 ≤ kpos → 0 ≤ kneg →
       profileClr Ppos ηpos rpos⁻¹ (Real.arccos c) kpos = 0 →
       profileClr Pneg ηneg rneg⁻¹ (Real.arccos (-c)) kneg = 0 →
       profileClr Ppos ηpos rpos⁻¹ (Real.arccos c) 0 = 0 ∧
       profileClr Pneg ηneg rneg⁻¹ (Real.arccos (-c)) 0 = 0 ∧
       kpos * kneg = 0) ∧
      (∀ T : ℕ, Tendsto (fun N : ℕ => ((N : ℝ) / ((N : ℝ) + 1)) ^ T) atTop (nhds (1 : ℝ))) ∧
      (60 / 61 : ℝ) ^ 42 < 1 / 2 ∧ (1 / 2 : ℝ) < (50257 / 50258 : ℝ) ^ 42)) := by
  refine ⟨⟨c2_activity_fatigue_diagonal_obstruction, ?_,
      fun a b c x y z ha hdet => sym_pd_2x2_discriminant_nonneg a b c x y z ha hdet, ?_, ?_⟩,
    fun κ r₀ ω r_b φ₀ s hκ => rotBell_ode_and_energy κ r₀ ω r_b φ₀ s hκ,
    ⟨fun b₁ b₂ d => by abel, ?_, ⟨?_, fun a x v c₀ T h0 hx hin => precessing_cap_forward_invariance a x v c₀ T h0 hx hin, ?_⟩,
      ?_, ⟨?_, vocab_coupled_retention_tendsto_one, ?_⟩⟩⟩
  · refine ⟨by norm_num, by norm_num, ?_, ?_⟩
    · have h1 : HasDerivAt (fun s : ℝ => Real.exp (-s)) (-1) 0 := by
        simpa using (hasDerivAt_neg (0 : ℝ)).exp
      exact h1.deriv
    · have h1 : HasDerivAt (fun s : ℝ => (1 : ℝ) + s) 1 0 := by
        simpa using (hasDerivAt_id (0 : ℝ)).const_add (1 : ℝ)
      exact h1.deriv
  · intro d_p d_ξ a b hlt J
    have htr : Matrix.trace J = -d_p - d_ξ := by
      simp [J, Matrix.trace, Matrix.diag, Fin.sum_univ_two]; ring
    have hdet : J.det = d_p * d_ξ + a * b := by
      rw [Matrix.det_fin_two]; simp [J]; ring
    rw [htr, hdet]; linarith
  · intro M H
    refine ⟨by ext i j; fin_cases i <;> fin_cases j <;> simp [M], ?_,
      by ext i j; fin_cases i <;> fin_cases j <;> simp [H], ?_, ?_, ?_⟩
    · intro v hv
      have hquad : dotProduct v (M *ᵥ v) = (v 0 + v 1 / 2) ^ 2 + (3 / 4) * (v 1) ^ 2 := by
        simp [M, Matrix.mulVec, dotProduct, Fin.sum_univ_two]; ring
      rw [hquad]
      by_contra hle
      push Not at hle
      have h1 : v 1 = 0 := by nlinarith [sq_nonneg (v 0 + v 1 / 2), sq_nonneg (v 1)]
      have h0 : v 0 = 0 := by
        rw [h1] at hle; nlinarith [sq_nonneg (v 0 + 0 / 2)]
      apply hv
      funext i; fin_cases i <;> assumption
    · simp [M, H, Matrix.mul_apply, Fin.sum_univ_two]; norm_num
    · simp [M, H, Matrix.mul_apply, Fin.sum_univ_two]; norm_num
    · rw [Matrix.det_mul, Matrix.det_fin_two, Matrix.det_fin_two]
      simp [M, H, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_two]
      norm_num
  · intro L d D E b horth i
    rw [Matrix.mulVec_sum]
    have hterm : ∀ j : Fin L, (E i)ᵀ *ᵥ (E j *ᵥ b j) = if i = j then b j else 0 := by
      intro j
      rw [Matrix.mulVec_mulVec, horth i j]
      split_ifs <;> simp
    simp_rw [hterm]
    simp [Finset.sum_ite_eq]
  · intro D x a G d PiMat α κ B C Db hx ha hPs hPx hC hDb hPop hG hdx hd
    exact precessing_cap_separation_bound x a G d PiMat α κ B C Db hx ha hPs hPx hC hDb
      hPop hG hdx hd
  · intro D a₁ a₂ x ρ₁ ρ₂ ha₁ ha₂ hx hρ₁ hρ₂ hsum hlt ⟨hc₁, hc₂⟩
    have hge := spherical_cap_disjointness a₁ a₂ x ρ₁ ρ₂ ha₁ ha₂ hx hρ₁ hρ₂ hsum hc₁ hc₂
    linarith
  · intro k r Δω θ hk hr hdw hbal
    have h2k : 2 * k = r * R0 k * Real.cos θ := by
      field_simp [hr.ne'] at hbal; linarith
    have hdw_eq : 2 * Δω = r * R0 k * Real.sin (2 * θ) := by
      rw [hdw, h2k, Real.sin_two_mul]; ring
    have hR0_pos : 0 < R0 k := div_pos (I1_pos k hk) (I0_pos k)
    have hR0_lt1 : R0 k < 1 := R0_lt_one k
    have hsin : |Real.sin (2 * θ)| ≤ 1 := Real.abs_sin_le_one _
    have habs : 2 * |Δω| = r * R0 k * |Real.sin (2 * θ)| := by
      have h1 := congrArg abs hdw_eq
      rw [abs_mul, abs_mul, abs_mul, abs_of_pos (by norm_num : (0 : ℝ) < 2),
        abs_of_pos hr, abs_of_pos hR0_pos] at h1
      exact h1
    have hlt : r * R0 k * |Real.sin (2 * θ)| < r := by
      calc r * R0 k * |Real.sin (2 * θ)|
          ≤ r * R0 k * 1 := mul_le_mul_of_nonneg_left hsin (by positivity)
        _ = r * R0 k := mul_one _
        _ < r * 1 := mul_lt_mul_of_pos_left hR0_lt1 hr
        _ = r := mul_one _
    linarith
  · intro Ppos Pneg ηpos ηneg rpos rneg c kpos kneg hηp hηn hrp hrn hc1 hc2 hkp hkn heqp heqn
    refine ⟨by unfold profileClr; rw [Ppos.zero_eq]; ring,
      by unfold profileClr; rw [Pneg.zero_eq]; ring, ?_⟩
    by_contra hne
    have hkp_pos : 0 < kpos := lt_of_le_of_ne hkp (fun h => hne (by rw [← h, zero_mul]))
    have hkn_pos : 0 < kneg := lt_of_le_of_ne hkn (fun h => hne (by rw [← h, mul_zero]))
    unfold profileClr at heqp heqn
    rw [Real.cos_arccos hc1 hc2] at heqp
    rw [Real.cos_arccos (by linarith) (by linarith)] at heqn
    have h1 : Ppos.R kpos * c - 2 * rpos⁻¹ * kpos = 0 := (mul_eq_zero.mp heqp).resolve_left hηp.ne'
    have h2 : Pneg.R kneg * (-c) - 2 * rneg⁻¹ * kneg = 0 := (mul_eq_zero.mp heqn).resolve_left hηn.ne'
    have hc_pos : 0 < c := by
      have hR := Ppos.pos_on_pos hkp_pos
      have hrhs : 0 < 2 * rpos⁻¹ * kpos := by positivity
      nlinarith
    have hc_neg : c < 0 := by
      have hR := Pneg.pos_on_pos hkn_pos
      have hrhs : 0 < 2 * rneg⁻¹ * kneg := by positivity
      nlinarith
    linarith
  · constructor
    · norm_num
    · have hbern : 1 - 42 * (1 / 50258 : ℝ) ≤ (1 - 1 / 50258 : ℝ) ^ 42 := by
        simpa [sub_eq_add_neg] using one_add_mul_le_pow (a := -(1 / 50258 : ℝ)) (by norm_num) 42
      have hrew : (50257 / 50258 : ℝ) = 1 - 1 / 50258 := by norm_num
      rw [hrew]; linarith [hbern]

end FatigueBellsAndContextCaps

/-! ## Section 4 — Registered Rung-0 `NodeMeta` Entries (Part 2: Nodes 7–9) -/

def node_su2_clr_profile_opponent_channels_and_signed_spine_obstruction : NodeMeta :=
  { decl := ``su2_clr_profile_opponent_channels_and_signed_spine_obstruction,
    rung := 0, kind := .proven, root := .rooted,
    title := "SU(2) CLR PROFILE DIRECT S² ASCENT, SIGNED-CLR NEUTRALITY OBSTRUCTION & OPPONENT CHANNELS: constructs su2Profile : CLRProfile and proves direct s2NetworkFreeCap ascent; proves Spine.clr odd-R₀ PSD failure, exact ±4/r origin cost cusp on s2NetworkFreeCap, and Grönwall finite-time non-crossing; and proves Spine.clr equilibrium complementarity (k⁺·k⁻ = 0 and supercritical bounds), closed Bessel Stationary Ignorance [-4/r⁻, 4/r⁺], and bistable R_gww sub-threshold equilibrium at r = 88/27 < 4",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§3.1–3.3, Theorem 3.1); CliffordMotherPrimitive.lean; LivingLLGGyrotropicCoherence.lean" }

def node_physical_time_depletion_archive_sleep_and_spine_cooling_clock : NodeMeta :=
  { decl := ``physical_time_depletion_archive_sleep_and_spine_cooling_clock,
    rung := 0, kind := .proven, root := .rooted,
    title := "PHYSICAL-TIME FAST DEPLETION & 3-TIER LIVING CLIFFORD-CLR ARCHIVE SLEEP CLOCK: proves autonomous ξ̇ = -ξ/τ_ref with τ_ref = Δt/log(1+1/s) decays by exact factor s/(s+1) per tick, strictly ascends depNetworkFreeCap (s2NetworkFreeCap) whenever ξ₀ ≠ 0, and is invariant under zero-padded vocabulary expansion; and proves HOT unique supercritical positive equilibrium (r > 4), universal profile-independent Spine.clr c = 0 cooling (nonnegative, strictly contracting, tending to 0 for η ≤ r/2, with 12-step clock 4(3/4)^12 < 7/20 < 4(5/6)^12), and permanent RETIRED guard directly on Spine.clr",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§3.4, §4.1); MaxwellMetriplecticDissipation.lean" }

def node_activity_fatigue_bells_and_live_context_cap_mathematics : NodeMeta :=
  { decl := ``activity_fatigue_bells_and_live_context_cap_mathematics,
    rung := 0, kind := .proven, root := .mathematics,
    title := "ACTIVITY–FATIGUE C² OBSTRUCTIONS, ROTATING COMPLEX BELLS & LIVE CONTEXT CAP SEPARATION: proves C² diagonal-mobility obstruction via Schwarz symmetry (with sharp cross-dependent mobility counterexample) and symmetric-PD rest-point real-spectrum obstruction (with constant off-diagonal PD real-spectrum witness), skew-neutral rotating complex bell ODE matching BellTransport.excess_free_decay, flat-sum non-invertibility vs orthogonal fiber zero crosstalk, Theorem 4.1 live-coupling precessing cap drift bound + forward invariance + two-anchor spherical cap disjointness, |Δω| < r/2 locking ceiling, universal CLRProfile complementarity, and Phase 12C (N/(N+1))^T → 1 lockup witness",
    paper := "docs/MAXWELL_UNIFIED_DERIVATION.md (§3.4 Theorem 3.2, §4.1–4.2 Theorem 4.1); BellTransport.lean" }

end
end Foundation.Rung0.MaxwellMetriplecticDissipation
