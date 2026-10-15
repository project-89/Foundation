/-
Rung 0 — conditional continuous-depth limit spine for normalized residual / Lohe steps
(LMHYP-0024).

This module separates the exact discrete geometry proved in `NormalizedResidualRetraction` from
the numerical-analysis assumptions needed for a continuum limit.  It proves a nonautonomous
one-step error recurrence, a discrete Grönwall estimate, the resulting `O(1/N)` terminal bound
under residual-depth scaling, and convergence of the terminal error to zero.

Hard boundary: stability and local quadratic defect are explicit premises.  The geometric
retraction defect below is not promoted into an ODE local-truncation estimate.  Nothing here
constructs an exact solution, proves regularity of a transformer-derived field, or shows that
trained finite transformers occupy the controlled depth-scaled regime.
-/
import Mathlib.Analysis.ODE.DiscreteGronwall
import Mathlib.Analysis.SpecificLimits.Basic
import Foundation.Meta
import Foundation.Rung0_Substrate.NormalizedResidualRetraction

namespace Foundation.Rung0

open Filter Finset Real NormedSpace
open Foundation.Meta
open scoped RealInnerProductSpace Topology

/-! ## Exact geometric input, kept distinct from ODE consistency -/

section RetractionInput

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- The only local defect supplied automatically by the predecessor module: normalization of a
unit-tangent Euler step changes the ambient Euler state by a quadratic amount.  This is a
geometric retraction defect, not a comparison with an exact ODE solution. -/
theorem normalizedResidualUpdate_geometricDefect_le
    (h : ℝ) (F : E → E) (x : E)
    (hx : inner ℝ x x = 1) (hF : inner ℝ (F x) x = 0) :
    ‖normalizedResidualUpdate h F x - (x + h • F x)‖ ≤
      (1 / 2 : ℝ) * h ^ 2 * ‖F x‖ ^ 2 := by
  exact normalizedResidualUpdate_euler_defect_le h F x hx hF

end RetractionInput

/-! ## Concrete one-step stability of normalized residual updates -/

section RetractionStability

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Radial normalization is nonexpansive on the exterior of the Hilbert unit ball. -/
theorem norm_normalize_sub_normalize_le_of_one_le
    (y z : E) (hy : 1 ≤ ‖y‖) (hz : 1 ≤ ‖z‖) :
    ‖normalize y - normalize z‖ ≤ ‖y - z‖ := by
  have hy0 : 0 < ‖y‖ := lt_of_lt_of_le zero_lt_one hy
  have hz0 : 0 < ‖z‖ := lt_of_lt_of_le zero_lt_one hz
  have hyne : y ≠ 0 := norm_pos_iff.mp hy0
  have hzne : z ≠ 0 := norm_pos_iff.mp hz0
  have hc : inner ℝ y z ≤ ‖y‖ * ‖z‖ := real_inner_le_norm y z
  have hab : 1 ≤ ‖y‖ * ‖z‖ := by
    nlinarith [mul_nonneg (sub_nonneg.mpr hy) (sub_nonneg.mpr hz)]
  have hsquares :
      ‖normalize y - normalize z‖ ^ 2 ≤ ‖y - z‖ ^ 2 := by
    rw [norm_sub_sq_real, norm_sub_sq_real]
    rw [norm_normalize hyne, norm_normalize hzne]
    simp only [one_pow]
    simp only [NormedSpace.normalize, real_inner_smul_left, real_inner_smul_right]
    field_simp
    nlinarith [sq_nonneg (‖y‖ - ‖z‖)]
  nlinarith [sq_nonneg (‖normalize y - normalize z‖),
    sq_nonneg (‖y - z‖), norm_nonneg (normalize y - normalize z),
    norm_nonneg (y - z)]

/-- A unit base state plus a tangent Euler increment remains outside the unit ball. -/
theorem one_le_norm_add_smul_of_unit_tangent
    (x u : E) (h : ℝ)
    (hx : inner ℝ x x = 1) (hu : inner ℝ u x = 0) :
    1 ≤ ‖x + h • u‖ := by
  have hsquare := norm_sq_add_smul_of_unit_tangent x u h hx hu
  have hq : 0 ≤ h ^ 2 * ‖u‖ ^ 2 := mul_nonneg (sq_nonneg h) (sq_nonneg ‖u‖)
  nlinarith [norm_nonneg (x + h • u)]

/-- A nonnegative normalized residual step inherits the ambient Euler stability factor from a
pointwise Lipschitz bound on its tangent field. This supplies the `hstable` premise used below;
it does not infer a Lipschitz constant for any trained transformer field. -/
theorem normalizedResidualUpdate_dist_le_of_lipschitz
    (h L : ℝ) (F : E → E) (x z : E)
    (hx : inner ℝ x x = 1) (hz : inner ℝ z z = 1)
    (hFx : inner ℝ (F x) x = 0) (hFz : inner ℝ (F z) z = 0)
    (hh : 0 ≤ h)
    (hLip : ‖F x - F z‖ ≤ L * ‖x - z‖) :
    dist (normalizedResidualUpdate h F x) (normalizedResidualUpdate h F z) ≤
      (1 + h * L) * dist x z := by
  rw [dist_eq_norm, dist_eq_norm]
  unfold normalizedResidualUpdate
  apply (norm_normalize_sub_normalize_le_of_one_le _ _
    (one_le_norm_add_smul_of_unit_tangent x (F x) h hx hFx)
    (one_le_norm_add_smul_of_unit_tangent z (F z) h hz hFz)).trans
  calc
    ‖(x + h • F x) - (z + h • F z)‖ = ‖(x - z) + h • (F x - F z)‖ := by
      congr 1
      module
    _ ≤ ‖x - z‖ + ‖h • (F x - F z)‖ := norm_add_le _ _
    _ = ‖x - z‖ + h * ‖F x - F z‖ := by
      rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg hh]
    _ ≤ ‖x - z‖ + h * (L * ‖x - z‖) := by gcongr
    _ = (1 + h * L) * ‖x - z‖ := by ring

end RetractionStability

/-! ## ODE local truncation comparison under explicit solution premises -/

section ODELocalError

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E] [CompleteSpace E]

/-- The Euler error of a supplied exact integral solution is the integral of its field
variation. This does not construct the solution or prove its regularity. -/
theorem ode_integral_euler_error_eq
    (field : ℝ → E → E) (curve : ℝ → E) (t h : ℝ)
    (hfield : IntervalIntegrable (fun s ↦ field s (curve s)) MeasureTheory.volume t (t + h))
    (hexact : curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s)) :
    curve (t + h) - (curve t + h • field t (curve t)) =
      ∫ s in t..t + h, (field s (curve s) - field t (curve t)) := by
  rw [hexact]
  rw [intervalIntegral.integral_sub hfield intervalIntegrable_const,
    intervalIntegral.integral_const]
  simp only [add_sub_add_left_eq_sub]
  module

/-- Linear along-trajectory variation of a supplied exact integral solution gives the standard
quadratic ambient Euler local error. -/
theorem ode_ambientEuler_localError_le
    (field : ℝ → E → E) (curve : ℝ → E) (t h K : ℝ)
    (hh : 0 ≤ h)
    (hfield : IntervalIntegrable (fun s ↦ field s (curve s)) MeasureTheory.volume t (t + h))
    (hexact : curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s))
    (hvariation : ∀ s ∈ Set.Ioc t (t + h),
      ‖field s (curve s) - field t (curve t)‖ ≤ K * (s - t)) :
    ‖curve (t + h) - (curve t + h • field t (curve t))‖ ≤
      (K / 2) * h ^ 2 := by
  rw [ode_integral_euler_error_eq field curve t h hfield hexact]
  have hb : IntervalIntegrable (fun s : ℝ ↦ K * (s - t)) MeasureTheory.volume t (t + h) :=
    (continuous_const.mul (continuous_id.sub continuous_const)).intervalIntegrable _ _
  calc
    ‖∫ s in t..t + h, (field s (curve s) - field t (curve t))‖ ≤
        ∫ s in t..t + h, K * (s - t) :=
      intervalIntegral.norm_integral_le_of_norm_le (by linarith)
        (Filter.Eventually.of_forall hvariation) hb
    _ = (K / 2) * h ^ 2 := by
      simp [intervalIntegral.integral_const_mul]
      ring

/-- True local comparison with a supplied exact ODE trajectory: the normalized step's error is
the sum of its geometric retraction defect and the ambient Euler truncation error. Existence,
regularity constants, and trained-model applicability remain bridge obligations. -/
theorem normalizedResidualUpdate_ode_localError_le
    (field : ℝ → E → E) (curve : ℝ → E) (t h K : ℝ)
    (hh : 0 ≤ h)
    (hunit : inner ℝ (curve t) (curve t) = 1)
    (htangent : inner ℝ (field t (curve t)) (curve t) = 0)
    (hfield : IntervalIntegrable (fun s ↦ field s (curve s)) MeasureTheory.volume t (t + h))
    (hexact : curve (t + h) = curve t + ∫ s in t..t + h, field s (curve s))
    (hvariation : ∀ s ∈ Set.Ioc t (t + h),
      ‖field s (curve s) - field t (curve t)‖ ≤ K * (s - t)) :
    ‖normalizedResidualUpdate h (field t) (curve t) - curve (t + h)‖ ≤
      (1 / 2 : ℝ) * h ^ 2 * ‖field t (curve t)‖ ^ 2 + (K / 2) * h ^ 2 := by
  calc
    ‖normalizedResidualUpdate h (field t) (curve t) - curve (t + h)‖ ≤
        ‖normalizedResidualUpdate h (field t) (curve t) -
            (curve t + h • field t (curve t))‖ +
          ‖(curve t + h • field t (curve t)) - curve (t + h)‖ :=
      norm_sub_le_norm_sub_add_norm_sub _ _ _
    _ ≤ (1 / 2 : ℝ) * h ^ 2 * ‖field t (curve t)‖ ^ 2 + (K / 2) * h ^ 2 := by
      gcongr
      · exact normalizedResidualUpdate_euler_defect_le h (field t) (curve t) hunit htangent
      · rw [norm_sub_rev]
        exact ode_ambientEuler_localError_le field curve t h K hh hfield hexact hvariation

end ODELocalError

/-! ## Nonautonomous one-step error -/

section OneStep

variable {X : Type*} [PseudoMetricSpace X]

/-- Stability of a possibly layer-dependent step together with its local quadratic defect gives
the standard one-step global-error recurrence.  Both substantive bounds remain hypotheses. -/
theorem nonautonomous_oneStepError_le
    (step : ℕ → X → X) (approx reference : ℕ → X)
    (h L τ : ℝ) (n : ℕ)
    (happrox : approx (n + 1) = step n (approx n))
    (hstable : dist (step n (approx n)) (step n (reference n)) ≤
      (1 + h * L) * dist (approx n) (reference n))
    (hlocal : dist (step n (reference n)) (reference (n + 1)) ≤ τ * h ^ 2) :
    dist (approx (n + 1)) (reference (n + 1)) ≤
      (1 + h * L) * dist (approx n) (reference n) + τ * h ^ 2 := by
  rw [happrox]
  exact (dist_triangle _ (step n (reference n)) _).trans
    (add_le_add hstable hlocal)

end OneStep

/-! ## Discrete Grönwall and inverse-depth bound -/

section DiscreteGronwall

/-- A globally quantified stability/consistency recurrence yields the discrete Grönwall bound
used by the depth-limit argument.  The recurrence is not inferred from model structure. -/
theorem endpointError_le_discreteGronwall
    (err : ℕ → ℝ) (h L τ : ℝ) (N : ℕ)
    (herr0 : err 0 = 0)
    (herr : ∀ n, err (n + 1) ≤ (1 + h * L) * err n + τ * h ^ 2)
    (hh : 0 ≤ h) (hL : 0 ≤ L) (hτ : 0 ≤ τ) :
    err N ≤ ((N : ℝ) * τ * h ^ 2) * Real.exp ((N : ℝ) * (h * L)) := by
  have hbound := discrete_gronwall
    (u := err) (c := fun _ ↦ h * L) (b := fun _ ↦ τ * h ^ 2)
    (n₀ := 0) (n := N) (by simp [herr0])
    (by intro n _; simpa [add_assoc] using herr n)
    (by intro _ _; positivity)
    (by intro _ _; positivity)
    (Nat.zero_le N)
  simpa [herr0, mul_assoc] using hbound

/-- With `h = 1/N`, zero initial error and an explicitly assumed `O(h²)` local defect imply a
conditional `O(1/N)` terminal estimate. -/
theorem endpointError_le_inv_depth
    (err : ℕ → ℝ) (L τ : ℝ) (N : ℕ)
    (herr0 : err 0 = 0)
    (herr : ∀ n, err (n + 1) ≤
      (1 + (1 / (N : ℝ)) * L) * err n + τ * (1 / (N : ℝ)) ^ 2)
    (hN : 1 ≤ N) (hL : 0 ≤ L) (hτ : 0 ≤ τ) :
    err N ≤ (τ * Real.exp L) / (N : ℝ) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := by
    exact_mod_cast (Nat.zero_lt_of_lt hN)
  have hbound := endpointError_le_discreteGronwall err (1 / (N : ℝ)) L τ N
    herr0 herr (by positivity) hL hτ
  convert hbound using 1
  all_goals field_simp

/-- The analytic endgame once a family-specific inverse-depth estimate has been established. -/
theorem terminalError_tendsto_zero
    (err : ℕ → ℝ) (C : ℝ)
    (herr_nonneg : ∀ N, 0 ≤ err N)
    (herr_bound : ∀ N, err N ≤ C / (N : ℝ)) :
    Tendsto err atTop (nhds 0) := by
  exact squeeze_zero herr_nonneg herr_bound
    (tendsto_const_div_atTop_nhds_zero_nat C)

/-- A depth-indexed family converges at its terminal layer when the stability and quadratic local
defect constants are uniform in depth.  Uniformity is an explicit bridge obligation. -/
theorem residualDepth_terminalError_tendsto_zero
    (err : ℕ → ℕ → ℝ) (L τ : ℝ)
    (herr_nonneg : ∀ N n, 0 ≤ err N n)
    (herr0 : ∀ N, err N 0 = 0)
    (herr : ∀ N, 1 ≤ N → ∀ n,
      err N (n + 1) ≤
        (1 + (1 / (N : ℝ)) * L) * err N n + τ * (1 / (N : ℝ)) ^ 2)
    (hL : 0 ≤ L) (hτ : 0 ≤ τ) :
    Tendsto (fun N ↦ err N N) atTop (nhds 0) := by
  apply squeeze_zero (fun N ↦ herr_nonneg N N) _
    (tendsto_const_div_atTop_nhds_zero_nat (τ * Real.exp L))
  intro N
  by_cases hN0 : N = 0
  · subst N
    simp [herr0]
  · exact endpointError_le_inv_depth (err N) L τ N (herr0 N)
      (herr N (Nat.one_le_iff_ne_zero.mpr hN0))
      (Nat.one_le_iff_ne_zero.mpr hN0) hL hτ

end DiscreteGronwall

/-! ## State-level conditional theorem -/

section StateFamily

variable {X : Type*} [PseudoMetricSpace X]

/-- Nonautonomous, depth-scaled state trajectories converge at their terminal layer, conditional
on the stated step stability and local quadratic reference defect.  The `reference` trajectory is
supplied; this theorem neither constructs it nor identifies it with an ODE solution. -/
theorem nonautonomous_residualDepth_terminalDist_tendsto_zero
    (step : ℕ → ℕ → X → X)
    (approx reference : ℕ → ℕ → X) (L τ : ℝ)
    (happrox0 : ∀ N, approx N 0 = reference N 0)
    (happrox : ∀ N n, approx N (n + 1) = step N n (approx N n))
    (hstable : ∀ N, 1 ≤ N → ∀ n,
      dist (step N n (approx N n)) (step N n (reference N n)) ≤
        (1 + (1 / (N : ℝ)) * L) * dist (approx N n) (reference N n))
    (hlocal : ∀ N, 1 ≤ N → ∀ n,
      dist (step N n (reference N n)) (reference N (n + 1)) ≤
        τ * (1 / (N : ℝ)) ^ 2)
    (hL : 0 ≤ L) (hτ : 0 ≤ τ) :
    Tendsto (fun N ↦ dist (approx N N) (reference N N)) atTop (nhds 0) := by
  apply residualDepth_terminalError_tendsto_zero
    (fun N n ↦ dist (approx N n) (reference N n)) L τ
    (fun _ _ ↦ dist_nonneg) (fun N ↦ by simp [happrox0 N]) _ hL hτ
  intro N hN n
  exact nonautonomous_oneStepError_le (step N) (approx N) (reference N)
    (1 / (N : ℝ)) L τ n (happrox N n) (hstable N hN n) (hlocal N hN n)

end StateFamily

/-! ## Node metadata -/

def node_normalizedResidualUpdate_geometricDefect_le : NodeMeta :=
  { decl := ``normalizedResidualUpdate_geometricDefect_le, rung := 0, kind := .proven, root := .unrooted,
    title := "Normalized residual retraction has a quadratic geometric defect; no ODE LTE claim",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024 prerequisite" }

def node_normalizedResidualUpdate_dist_le_of_lipschitz : NodeMeta :=
  { decl := ``normalizedResidualUpdate_dist_le_of_lipschitz, rung := 0, kind := .proven, root := .unrooted,
    title := "A tangent-field Lipschitz bound gives the normalized residual step the Euler stability factor",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024 stability frontier" }

def node_normalizedResidualUpdate_ode_localError_le : NodeMeta :=
  { decl := ``normalizedResidualUpdate_ode_localError_le, rung := 0, kind := .proven, root := .unrooted,
    title := "A supplied exact integral trajectory with linear field variation gives quadratic normalized-step local error",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024 local-error frontier" }

def node_endpointError_le_inv_depth : NodeMeta :=
  { decl := ``endpointError_le_inv_depth, rung := 0, kind := .proven, root := .mathematics,
    title := "Uniform stability and quadratic local defect imply an inverse-depth endpoint bound",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024" }

def node_nonautonomous_residualDepth_terminalDist_tendsto_zero : NodeMeta :=
  { decl := ``nonautonomous_residualDepth_terminalDist_tendsto_zero, rung := 0, kind := .proven, root := .mathematics,
    title := "A nonautonomous residual-depth family conditionally converges to its supplied reference",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024" }

end Foundation.Rung0
