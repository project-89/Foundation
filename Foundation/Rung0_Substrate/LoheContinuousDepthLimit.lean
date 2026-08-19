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

open Filter Finset Real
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
  { decl := ``normalizedResidualUpdate_geometricDefect_le, rung := 0, kind := .proven,
    title := "Normalized residual retraction has a quadratic geometric defect; no ODE LTE claim",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024 prerequisite" }

def node_endpointError_le_inv_depth : NodeMeta :=
  { decl := ``endpointError_le_inv_depth, rung := 0, kind := .proven,
    title := "Uniform stability and quadratic local defect imply an inverse-depth endpoint bound",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024" }

def node_nonautonomous_residualDepth_terminalDist_tendsto_zero : NodeMeta :=
  { decl := ``nonautonomous_residualDepth_terminalDist_tendsto_zero, rung := 0, kind := .proven,
    title := "A nonautonomous residual-depth family conditionally converges to its supplied reference",
    paper := "docs/intake/TRANSFORMER_LOHE_2026-08-18/README.md; LMHYP-0024" }

end Foundation.Rung0
