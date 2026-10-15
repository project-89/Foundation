import Foundation.Rung0_Substrate.FinitePhaseGridGeneratorConsistency
import Mathlib.Analysis.Calculus.Taylor

/-!
# Periodic phase-grid remainder convergence

This module closes the four analytic remainder obligations exposed by
`FinitePhaseGridGeneratorConsistency`.

The observable is treated as a globally defined periodic real lift.  This is load-bearing at the
phase seam: a stored cyclic neighbor may be represented near `0` even when the raw Taylor point is
near `2 * pi`, but the two representatives differ by an integer winding and therefore have exactly
the same lifted value.  No one-sided derivative is substituted at the seam.

For a `C^3` lift, the centered first-difference error tends to zero.  For a `C^4` lift, the centered
second-difference error tends to zero.  A `C^3` energy lift is more regular than is needed for the
thermal coefficients: differentiability and continuity of the exponential already imply that the
diffusion coefficient tends to `mobility / beta` and the drift coefficient tends to
`-mobility * E'`.  The four absolute errors consequently vanish together as the nonzero mesh tends
to zero, and hence along the positive dyadic meshes.

This is a deterministic generator-consistency theorem.  It does not construct convergence of
Markov processes, tightness, a martingale problem, or runtime conformance.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped Topology

namespace PeriodicPhaseGridRemainder

open FinitePhaseGridGeneratorConsistency

noncomputable section

/-! ## Periodic real lifts and exact seam transport -/

/-- The physical phase period. -/
def phasePeriod : ℝ := 2 * Real.pi

theorem phasePeriod_pos : 0 < phasePeriod := by
  unfold phasePeriod
  positivity

/-- A smooth real lift of a function on the phase circle.  The derivative order is explicit, so
the `C^3` and `C^4` boundaries remain visible in theorem signatures. -/
structure PeriodicSmoothLift (order : ℕ) where
  toFun : ℝ → ℝ
  periodic : Function.Periodic toFun phasePeriod
  smooth : ContDiff ℝ order toFun

instance (order : ℕ) : CoeFun (PeriodicSmoothLift order) (fun _ => ℝ → ℝ) :=
  ⟨PeriodicSmoothLift.toFun⟩

/-- A real representative of a phase point, together with its integer winding from an unwrapped
point.  The equality is geometric data; equality of function values is derived from periodicity. -/
structure WoundRepresentative (raw stored : ℝ) where
  winding : ℤ
  stored_eq : stored = raw + (winding : ℝ) * phasePeriod

theorem PeriodicSmoothLift.eq_on_woundRepresentative {order : ℕ}
    (lift : PeriodicSmoothLift order) {raw stored : ℝ}
    (representative : WoundRepresentative raw stored) :
    lift stored = lift raw := by
  rw [representative.stored_eq]
  simpa [add_comm] using (lift.periodic.int_mul representative.winding raw)

/-- A seam-safe three-point stencil.  Forward and backward stored representatives may cross the
`0 = 2*pi` seam; the integer windings make the relation to the raw Taylor stencil exact. -/
structure PeriodicStencil {order : ℕ} (lift : PeriodicSmoothLift order)
    (center mesh storedForward storedBackward : ℝ) where
  forward : WoundRepresentative (center + mesh) storedForward
  backward : WoundRepresentative (center - mesh) storedBackward

theorem PeriodicStencil.forward_value {order : ℕ} {lift : PeriodicSmoothLift order}
    {center mesh storedForward storedBackward : ℝ}
    (stencil : PeriodicStencil lift center mesh storedForward storedBackward) :
    lift storedForward = lift (center + mesh) :=
  lift.eq_on_woundRepresentative stencil.forward

theorem PeriodicStencil.backward_value {order : ℕ} {lift : PeriodicSmoothLift order}
    {center mesh storedForward storedBackward : ℝ}
    (stencil : PeriodicStencil lift center mesh storedForward storedBackward) :
    lift storedBackward = lift (center - mesh) :=
  lift.eq_on_woundRepresentative stencil.backward

/-! ## Taylor remainders on the unwrapped real line -/

def taylorRemainder (order : ℕ) (f : ℝ → ℝ) (center mesh : ℝ) : ℝ :=
  f (center + mesh) - taylorWithinEval f order univ center (center + mesh)

theorem taylorRemainder_tendsto_zero {order : ℕ} {f : ℝ → ℝ} {center : ℝ}
    (hf : ContDiff ℝ order f) :
    Tendsto (fun mesh => mesh⁻¹ ^ order * taylorRemainder order f center mesh)
      (𝓝 0) (𝓝 0) := by
  have hshift : Tendsto (fun mesh : ℝ => center + mesh) (𝓝 0) (𝓝 center) := by
    simpa [id] using
      ((tendsto_const_nhds : Tendsto (fun _ : ℝ => center) (𝓝 0) (𝓝 center)).add
        (tendsto_id : Tendsto (fun x : ℝ => x) (𝓝 0) (𝓝 0)))
  have hTaylor :
      Tendsto (fun x => ((x - center) ^ order)⁻¹ *
        (f x - taylorWithinEval f order univ center x)) (𝓝 center) (𝓝 0) := by
    simpa [smul_eq_mul] using
      (taylor_tendsto convex_univ (mem_univ center) hf.contDiffOn)
  have h := hTaylor.comp hshift
  simpa [taylorRemainder, Function.comp_def, add_sub_cancel_left, smul_eq_mul,
    mul_comm, mul_left_comm, mul_assoc] using h

theorem taylorWithinEval_three (f : ℝ → ℝ) (center mesh : ℝ) :
    taylorWithinEval f 3 univ center (center + mesh) =
      f center + deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2 +
        iteratedDeriv 3 f center * mesh ^ 3 / 6 := by
  rw [taylor_within_apply]
  norm_num [iteratedDerivWithin_univ, Finset.sum_range_succ, iteratedDeriv_zero,
    iteratedDeriv_one]
  ring

theorem taylorWithinEval_four (f : ℝ → ℝ) (center mesh : ℝ) :
    taylorWithinEval f 4 univ center (center + mesh) =
      f center + deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2 +
        iteratedDeriv 3 f center * mesh ^ 3 / 6 +
          iteratedDeriv 4 f center * mesh ^ 4 / 24 := by
  rw [taylor_within_apply]
  norm_num [iteratedDerivWithin_univ, Finset.sum_range_succ, iteratedDeriv_zero,
    iteratedDeriv_one]
  ring

def firstDifferenceError (f : ℝ → ℝ) (center mesh : ℝ) : ℝ :=
  |centralFirstDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
    deriv f center|

def secondDifferenceError (f : ℝ → ℝ) (center mesh : ℝ) : ℝ :=
  |centralSecondDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
    iteratedDeriv 2 f center|

theorem centralFirstDifference_error_identity (f : ℝ → ℝ) (center : ℝ) {mesh : ℝ}
    (hmesh : mesh ≠ 0) :
    centralFirstDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
        deriv f center =
      mesh ^ 2 * (iteratedDeriv 3 f center / 6 +
        (mesh⁻¹ ^ 3 * taylorRemainder 3 f center mesh +
          ((-mesh) ^ 3)⁻¹ * taylorRemainder 3 f center (-mesh)) / 2) := by
  rw [show center - mesh = center + (-mesh) by ring]
  unfold centralFirstDifference taylorRemainder
  rw [taylorWithinEval_three, taylorWithinEval_three]
  field_simp
  ring

theorem centralSecondDifference_error_identity (f : ℝ → ℝ) (center : ℝ) {mesh : ℝ}
    (hmesh : mesh ≠ 0) :
    centralSecondDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
        iteratedDeriv 2 f center =
      mesh ^ 2 * (iteratedDeriv 4 f center / 12 +
        mesh⁻¹ ^ 4 * taylorRemainder 4 f center mesh +
          ((-mesh) ^ 4)⁻¹ * taylorRemainder 4 f center (-mesh)) := by
  rw [show center - mesh = center + (-mesh) by ring]
  unfold centralSecondDifference taylorRemainder
  rw [taylorWithinEval_four, taylorWithinEval_four]
  field_simp
  ring

theorem firstDifferenceError_tendsto_zero (lift : PeriodicSmoothLift 3) (center : ℝ) :
    Tendsto (fun mesh => firstDifferenceError lift center mesh) (𝓝[≠] 0) (𝓝 0) := by
  have hq : Tendsto
      (fun mesh => mesh⁻¹ ^ 3 * taylorRemainder 3 lift center mesh) (𝓝 0) (𝓝 0) :=
    taylorRemainder_tendsto_zero lift.smooth
  have hneg : Tendsto (fun mesh : ℝ => -mesh) (𝓝 0) (𝓝 0) := by
    simpa [id] using
      (continuousAt_id.neg : ContinuousAt (fun mesh : ℝ => -mesh) 0).tendsto
  have hqneg : Tendsto
      (fun mesh => ((-mesh) ^ 3)⁻¹ * taylorRemainder 3 lift center (-mesh))
      (𝓝 0) (𝓝 0) := by
    simpa [Function.comp_def] using hq.comp hneg
  have hbracket : Tendsto
      (fun mesh => iteratedDeriv 3 lift center / 6 +
        (mesh⁻¹ ^ 3 * taylorRemainder 3 lift center mesh +
          ((-mesh) ^ 3)⁻¹ * taylorRemainder 3 lift center (-mesh)) / 2)
      (𝓝 0) (𝓝 (iteratedDeriv 3 lift center / 6)) := by
    convert tendsto_const_nhds.add ((hq.add hqneg).div_const 2) using 1
    ring_nf
  have hsquare : Tendsto (fun mesh : ℝ => mesh ^ 2) (𝓝 0) (𝓝 0) := by
    simpa using (tendsto_id.pow 2 : Tendsto (fun mesh : ℝ => mesh ^ 2) (𝓝 0) (𝓝 (0 ^ 2)))
  have hproduct : Tendsto
      (fun mesh => mesh ^ 2 * (iteratedDeriv 3 lift center / 6 +
        (mesh⁻¹ ^ 3 * taylorRemainder 3 lift center mesh +
          ((-mesh) ^ 3)⁻¹ * taylorRemainder 3 lift center (-mesh)) / 2))
      (𝓝 0) (𝓝 0) := by
    simpa using hsquare.mul hbracket
  have hraw : Tendsto
      (fun mesh => centralFirstDifference mesh (lift center) (lift (center + mesh))
          (lift (center - mesh)) - deriv lift center) (𝓝[≠] 0) (𝓝 0) := by
    have hrestricted := hproduct.mono_left
      (show 𝓝[≠] (0 : ℝ) ≤ 𝓝 0 from inf_le_left)
    apply hrestricted.congr'
    filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    have hmesh' : mesh ≠ 0 := by simpa using hmesh
    exact (centralFirstDifference_error_identity lift center hmesh').symm
  simpa [firstDifferenceError] using hraw.abs

theorem secondDifferenceError_tendsto_zero (lift : PeriodicSmoothLift 4) (center : ℝ) :
    Tendsto (fun mesh => secondDifferenceError lift center mesh) (𝓝[≠] 0) (𝓝 0) := by
  have hq : Tendsto
      (fun mesh => mesh⁻¹ ^ 4 * taylorRemainder 4 lift center mesh) (𝓝 0) (𝓝 0) :=
    taylorRemainder_tendsto_zero lift.smooth
  have hneg : Tendsto (fun mesh : ℝ => -mesh) (𝓝 0) (𝓝 0) := by
    simpa [id] using
      (continuousAt_id.neg : ContinuousAt (fun mesh : ℝ => -mesh) 0).tendsto
  have hqneg : Tendsto
      (fun mesh => ((-mesh) ^ 4)⁻¹ * taylorRemainder 4 lift center (-mesh))
      (𝓝 0) (𝓝 0) := by
    simpa [Function.comp_def] using hq.comp hneg
  have hbracket : Tendsto
      (fun mesh => iteratedDeriv 4 lift center / 12 +
        mesh⁻¹ ^ 4 * taylorRemainder 4 lift center mesh +
          ((-mesh) ^ 4)⁻¹ * taylorRemainder 4 lift center (-mesh))
      (𝓝 0) (𝓝 (iteratedDeriv 4 lift center / 12)) := by
    convert (tendsto_const_nhds.add hq).add hqneg using 1
    ring_nf
  have hsquare : Tendsto (fun mesh : ℝ => mesh ^ 2) (𝓝 0) (𝓝 0) := by
    simpa using (tendsto_id.pow 2 : Tendsto (fun mesh : ℝ => mesh ^ 2) (𝓝 0) (𝓝 (0 ^ 2)))
  have hproduct : Tendsto
      (fun mesh => mesh ^ 2 * (iteratedDeriv 4 lift center / 12 +
        mesh⁻¹ ^ 4 * taylorRemainder 4 lift center mesh +
          ((-mesh) ^ 4)⁻¹ * taylorRemainder 4 lift center (-mesh)))
      (𝓝 0) (𝓝 0) := by
    simpa using hsquare.mul hbracket
  have hraw : Tendsto
      (fun mesh => centralSecondDifference mesh (lift center) (lift (center + mesh))
          (lift (center - mesh)) - iteratedDeriv 2 lift center) (𝓝[≠] 0) (𝓝 0) := by
    have hrestricted := hproduct.mono_left
      (show 𝓝[≠] (0 : ℝ) ≤ 𝓝 0 from inf_le_left)
    apply hrestricted.congr'
    filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    have hmesh' : mesh ≠ 0 := by simpa using hmesh
    exact (centralSecondDifference_error_identity lift center hmesh').symm
  simpa [secondDifferenceError] using hraw.abs

theorem PeriodicStencil.firstDifferenceError_eq {lift : PeriodicSmoothLift 3}
    {center mesh storedForward storedBackward : ℝ}
    (stencil : PeriodicStencil lift center mesh storedForward storedBackward) :
    |centralFirstDifference mesh (lift center) (lift storedForward) (lift storedBackward) -
        deriv lift center| = firstDifferenceError lift center mesh := by
  rw [stencil.forward_value, stencil.backward_value]
  rfl

theorem PeriodicStencil.secondDifferenceError_eq {lift : PeriodicSmoothLift 4}
    {center mesh storedForward storedBackward : ℝ}
    (stencil : PeriodicStencil lift center mesh storedForward storedBackward) :
    |centralSecondDifference mesh (lift center) (lift storedForward) (lift storedBackward) -
        iteratedDeriv 2 lift center| = secondDifferenceError lift center mesh := by
  rw [stencil.forward_value, stencil.backward_value]
  rfl

/-! ## Thermal coefficient remainders -/

def thermalWeight (beta : ℝ) (energy : ℝ → ℝ) (center mesh : ℝ) : ℝ :=
  Real.exp (-(beta / 2) * (energy (center + mesh) - energy center))

def thermalForwardRate (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center mesh : ℝ) : ℝ :=
  thermalEdgeRate mobility beta mesh energy center (center + mesh)

def thermalBackwardRate (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center mesh : ℝ) : ℝ :=
  thermalEdgeRate mobility beta mesh energy center (center - mesh)

def diffusionCoefficientError (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center mesh : ℝ) : ℝ :=
  |discreteDiffusionCoefficient mesh
      (thermalForwardRate mobility beta energy center mesh)
      (thermalBackwardRate mobility beta energy center mesh) - mobility / beta|

def driftCoefficientError (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center mesh : ℝ) : ℝ :=
  |discreteDriftCoefficient mesh
      (thermalForwardRate mobility beta energy center mesh)
      (thermalBackwardRate mobility beta energy center mesh) +
        mobility * deriv energy center|

theorem thermalForwardRate_eq (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center : ℝ) {mesh : ℝ} (_hbeta : beta ≠ 0) (_hmesh : mesh ≠ 0) :
    thermalForwardRate mobility beta energy center mesh =
      mobility / (beta * mesh ^ 2) * thermalWeight beta energy center mesh := by
  rfl

theorem thermalBackwardRate_eq (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center : ℝ) {mesh : ℝ} (_hbeta : beta ≠ 0) (_hmesh : mesh ≠ 0) :
    thermalBackwardRate mobility beta energy center mesh =
      mobility / (beta * mesh ^ 2) * thermalWeight beta energy center (-mesh) := by
  unfold thermalBackwardRate thermalEdgeRate thermalWeight
  congr 2

theorem diffusionCoefficient_eq_thermalWeights (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center : ℝ) {mesh : ℝ} (hbeta : beta ≠ 0) (hmesh : mesh ≠ 0) :
    discreteDiffusionCoefficient mesh
        (thermalForwardRate mobility beta energy center mesh)
        (thermalBackwardRate mobility beta energy center mesh) =
      mobility / (2 * beta) *
        (thermalWeight beta energy center mesh + thermalWeight beta energy center (-mesh)) := by
  rw [thermalForwardRate_eq mobility beta energy center hbeta hmesh,
    thermalBackwardRate_eq mobility beta energy center hbeta hmesh]
  unfold discreteDiffusionCoefficient
  field_simp

theorem driftCoefficient_eq_thermalWeights (mobility beta : ℝ) (energy : ℝ → ℝ)
    (center : ℝ) {mesh : ℝ} (hbeta : beta ≠ 0) (hmesh : mesh ≠ 0) :
    discreteDriftCoefficient mesh
        (thermalForwardRate mobility beta energy center mesh)
        (thermalBackwardRate mobility beta energy center mesh) =
      mobility / beta *
        ((thermalWeight beta energy center mesh - thermalWeight beta energy center (-mesh)) /
          mesh) := by
  rw [thermalForwardRate_eq mobility beta energy center hbeta hmesh,
    thermalBackwardRate_eq mobility beta energy center hbeta hmesh]
  unfold discreteDriftCoefficient
  field_simp

theorem thermalWeight_hasDerivAt_zero (beta : ℝ) {energy : ℝ → ℝ} (center : ℝ)
    (henergy : HasDerivAt energy (deriv energy center) center) :
    HasDerivAt (thermalWeight beta energy center) (-(beta / 2) * deriv energy center) 0 := by
  have hshift : HasDerivAt (fun mesh : ℝ => center + mesh) 1 0 := by
    simpa [id] using (hasDerivAt_id (𝕜 := ℝ) 0).const_add center
  have hcomp : HasDerivAt (fun mesh : ℝ => energy (center + mesh))
      (deriv energy center) 0 := by
    have henergy' : HasDerivAt energy (deriv energy center) (center + 0) := by
      simpa using henergy
    simpa [Function.comp_def] using henergy'.comp 0 hshift
  have hincrement : HasDerivAt
      (fun mesh : ℝ => energy (center + mesh) - energy center)
      (deriv energy center) 0 := by
    exact hcomp.sub_const (energy center)
  have hexponent : HasDerivAt
      (fun mesh : ℝ => -(beta / 2) * (energy (center + mesh) - energy center))
      (-(beta / 2) * deriv energy center) 0 :=
    hincrement.const_mul (-(beta / 2))
  change HasDerivAt
    (fun mesh : ℝ => Real.exp (-(beta / 2) * (energy (center + mesh) - energy center)))
    (-(beta / 2) * deriv energy center) 0
  convert hexponent.exp using 1
  simp

theorem diffusionCoefficientError_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicSmoothLift 3) (center : ℝ) :
    Tendsto (fun mesh => diffusionCoefficientError mobility beta energy center mesh)
      (𝓝[≠] 0) (𝓝 0) := by
  have henergy : HasDerivAt energy (deriv energy center) center :=
    (energy.smooth.differentiable (by norm_num)).differentiableAt.hasDerivAt
  have hweight : Tendsto (thermalWeight beta energy center) (𝓝 0) (𝓝 1) := by
    simpa [thermalWeight] using
      (thermalWeight_hasDerivAt_zero beta center henergy).continuousAt.tendsto
  have hneg : Tendsto (fun mesh : ℝ => -mesh) (𝓝 0) (𝓝 0) := by
    simpa [id] using
      (continuousAt_id.neg : ContinuousAt (fun mesh : ℝ => -mesh) 0).tendsto
  have hweightNeg : Tendsto
      (fun mesh => thermalWeight beta energy center (-mesh)) (𝓝 0) (𝓝 1) := by
    simpa [Function.comp_def] using hweight.comp hneg
  have hmodel : Tendsto
      (fun mesh => mobility / (2 * beta) *
        (thermalWeight beta energy center mesh + thermalWeight beta energy center (-mesh)))
      (𝓝 0) (𝓝 (mobility / beta)) := by
    convert (hweight.add hweightNeg).const_mul (mobility / (2 * beta)) using 1
    congr 1
    field_simp
    ring
  have hcoefficient : Tendsto
      (fun mesh => discreteDiffusionCoefficient mesh
        (thermalForwardRate mobility beta energy center mesh)
        (thermalBackwardRate mobility beta energy center mesh))
      (𝓝[≠] 0) (𝓝 (mobility / beta)) := by
    have hrestricted := hmodel.mono_left
      (show 𝓝[≠] (0 : ℝ) ≤ 𝓝 0 from inf_le_left)
    apply hrestricted.congr'
    filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    have hmesh' : mesh ≠ 0 := by simpa using hmesh
    exact (diffusionCoefficient_eq_thermalWeights mobility beta energy center hbeta hmesh').symm
  have htarget : Tendsto (fun _mesh : ℝ => mobility / beta)
      (𝓝[≠] 0) (𝓝 (mobility / beta)) := tendsto_const_nhds
  simpa [diffusionCoefficientError] using (hcoefficient.sub htarget).abs

theorem thermalCentralSlope_tendsto
    (beta : ℝ) (energy : PeriodicSmoothLift 3) (center : ℝ) :
    Tendsto (fun mesh =>
      (thermalWeight beta energy center mesh - thermalWeight beta energy center (-mesh)) /
        mesh) (𝓝[≠] 0) (𝓝 (-beta * deriv energy center)) := by
  have henergy : HasDerivAt energy (deriv energy center) center :=
    (energy.smooth.differentiable (by norm_num)).differentiableAt.hasDerivAt
  let derivative := -(beta / 2) * deriv energy center
  have hslope : Tendsto
      (fun mesh => mesh⁻¹ *
        (thermalWeight beta energy center mesh - thermalWeight beta energy center 0))
      (𝓝[≠] 0) (𝓝 derivative) := by
    simpa [smul_eq_mul, derivative] using
      (thermalWeight_hasDerivAt_zero beta center henergy).tendsto_slope_zero
  have hnegFull : Tendsto (fun mesh : ℝ => -mesh) (𝓝 0) (𝓝 0) := by
    simpa [id] using
      (continuousAt_id.neg : ContinuousAt (fun mesh : ℝ => -mesh) 0).tendsto
  have hneg : Tendsto (fun mesh : ℝ => -mesh) (𝓝[≠] 0) (𝓝[≠] 0) := by
    rw [tendsto_nhdsWithin_iff]
    constructor
    · exact hnegFull.mono_left inf_le_left
    · filter_upwards [self_mem_nhdsWithin] with mesh hmesh
      simpa using hmesh
  have hslopeNeg : Tendsto
      (fun mesh => (-mesh)⁻¹ *
        (thermalWeight beta energy center (-mesh) - thermalWeight beta energy center 0))
      (𝓝[≠] 0) (𝓝 derivative) := by
    simpa [Function.comp_def] using hslope.comp hneg
  have hsum : Tendsto
      (fun mesh => mesh⁻¹ *
          (thermalWeight beta energy center mesh - thermalWeight beta energy center 0) +
        (-mesh)⁻¹ *
          (thermalWeight beta energy center (-mesh) - thermalWeight beta energy center 0))
      (𝓝[≠] 0) (𝓝 (-beta * deriv energy center)) := by
    convert hslope.add hslopeNeg using 1
    simp [derivative]
    ring
  apply hsum.congr'
  filter_upwards [self_mem_nhdsWithin] with mesh hmesh
  have hmesh' : mesh ≠ 0 := by simpa using hmesh
  field_simp
  ring

theorem driftCoefficientError_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicSmoothLift 3) (center : ℝ) :
    Tendsto (fun mesh => driftCoefficientError mobility beta energy center mesh)
      (𝓝[≠] 0) (𝓝 0) := by
  have hslope := thermalCentralSlope_tendsto beta energy center
  have hmodel : Tendsto
      (fun mesh => mobility / beta *
        ((thermalWeight beta energy center mesh - thermalWeight beta energy center (-mesh)) /
          mesh)) (𝓝[≠] 0) (𝓝 (-mobility * deriv energy center)) := by
    convert hslope.const_mul (mobility / beta) using 1
    field_simp
  have hcoefficient : Tendsto
      (fun mesh => discreteDriftCoefficient mesh
        (thermalForwardRate mobility beta energy center mesh)
        (thermalBackwardRate mobility beta energy center mesh))
      (𝓝[≠] 0) (𝓝 (-mobility * deriv energy center)) := by
    apply hmodel.congr'
    filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    have hmesh' : mesh ≠ 0 := by simpa using hmesh
    exact (driftCoefficient_eq_thermalWeights mobility beta energy center hbeta hmesh').symm
  have htarget : Tendsto (fun _mesh : ℝ => mobility * deriv energy center)
      (𝓝[≠] 0) (𝓝 (mobility * deriv energy center)) := tendsto_const_nhds
  simpa [driftCoefficientError] using (hcoefficient.add htarget).abs

/-! ## One certificate whose four errors are the derived analytic errors -/

def analyticConsistencyCertificate
    (mobility beta : ℝ) (energy : PeriodicSmoothLift 3)
    (observable : PeriodicSmoothLift 4) (center mesh : ℝ) :
    LocalGeneratorConsistencyCertificate mesh
      (thermalForwardRate mobility beta energy center mesh)
      (thermalBackwardRate mobility beta energy center mesh)
      (observable center) (observable (center + mesh)) (observable (center - mesh))
      mobility beta (deriv energy center) (deriv observable center)
      (iteratedDeriv 2 observable center) where
  firstError := firstDifferenceError observable center mesh
  secondError := secondDifferenceError observable center mesh
  diffusionError := diffusionCoefficientError mobility beta energy center mesh
  driftError := driftCoefficientError mobility beta energy center mesh
  firstError_nonnegative := abs_nonneg _
  secondError_nonnegative := abs_nonneg _
  diffusionError_nonnegative := abs_nonneg _
  driftError_nonnegative := abs_nonneg _
  first_bound := le_rfl
  second_bound := le_rfl
  diffusion_bound := le_rfl
  drift_bound := le_rfl

def fourErrorTotal
    (mobility beta : ℝ) (energy : PeriodicSmoothLift 3)
    (observable : PeriodicSmoothLift 4) (center mesh : ℝ) : ℝ :=
  firstDifferenceError observable center mesh + secondDifferenceError observable center mesh +
    diffusionCoefficientError mobility beta energy center mesh +
      driftCoefficientError mobility beta energy center mesh

theorem fourErrorTotal_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicSmoothLift 3) (observable : PeriodicSmoothLift 4) (center : ℝ) :
    Tendsto (fun mesh => fourErrorTotal mobility beta energy observable center mesh)
      (𝓝[≠] 0) (𝓝 0) := by
  let observable3 : PeriodicSmoothLift 3 :=
    { toFun := observable
      periodic := observable.periodic
      smooth := observable.smooth.of_le (by norm_num) }
  have hfirst : Tendsto (fun mesh => firstDifferenceError observable center mesh)
      (𝓝[≠] 0) (𝓝 0) := by
    simpa [observable3] using firstDifferenceError_tendsto_zero observable3 center
  have hsecond := secondDifferenceError_tendsto_zero observable center
  have hdiffusion := diffusionCoefficientError_tendsto_zero mobility beta hbeta energy center
  have hdrift := driftCoefficientError_tendsto_zero mobility beta hbeta energy center
  simpa [fourErrorTotal] using ((hfirst.add hsecond).add hdiffusion).add hdrift

/-! ## The concrete `0 = 2*pi` seam and dyadic refinement -/

def cyclicForward_last_is_wound (n : ℕ) :
    WoundRepresentative
      (cyclicPhaseValue (n + 1) (Fin.last n) + cyclicPhaseMesh (n + 1))
      (cyclicPhaseValue (n + 1)
        (cyclicSucc (Nat.succ_pos n) (Fin.last n))) := by
  refine ⟨-1, ?_⟩
  unfold cyclicPhaseValue cyclicPhaseMesh cyclicSucc phasePeriod
  simp
  field_simp
  ring

def cyclicBackward_zero_is_wound (n : ℕ) :
    WoundRepresentative
      (cyclicPhaseValue (n + 1) (0 : Fin (n + 1)) - cyclicPhaseMesh (n + 1))
      (cyclicPhaseValue (n + 1)
        (cyclicPred (Nat.succ_pos n) (0 : Fin (n + 1)))) := by
  refine ⟨1, ?_⟩
  unfold cyclicPhaseValue cyclicPhaseMesh cyclicPred phasePeriod
  simp
  field_simp
  ring

/-- At the forward seam, the stored zero representative and the raw Taylor point beyond the last
grid point have exactly equal values for every periodic lift. -/
theorem periodic_forward_seam_value {order : ℕ} (lift : PeriodicSmoothLift order) (n : ℕ) :
    lift (cyclicPhaseValue (n + 1)
      (cyclicSucc (Nat.succ_pos n) (Fin.last n))) =
    lift (cyclicPhaseValue (n + 1) (Fin.last n) + cyclicPhaseMesh (n + 1)) :=
  lift.eq_on_woundRepresentative (cyclicForward_last_is_wound n)

/-- At the backward seam, the stored last representative and the raw negative Taylor point have
exactly equal values for every periodic lift. -/
theorem periodic_backward_seam_value {order : ℕ} (lift : PeriodicSmoothLift order) (n : ℕ) :
    lift (cyclicPhaseValue (n + 1)
      (cyclicPred (Nat.succ_pos n) (0 : Fin (n + 1)))) =
    lift (cyclicPhaseValue (n + 1) (0 : Fin (n + 1)) - cyclicPhaseMesh (n + 1)) :=
  lift.eq_on_woundRepresentative (cyclicBackward_zero_is_wound n)

theorem dyadicPhaseMesh_eq (level : ℕ) :
    dyadicPhaseMesh level = Real.pi / 2 * (1 / 2 : ℝ) ^ level := by
  unfold dyadicPhaseMesh cyclicPhaseMesh dyadicResolution
  push_cast
  have hpow : (2 : ℝ) ^ level ≠ 0 := pow_ne_zero _ (by norm_num)
  field_simp [hpow]
  rw [show (4 : ℝ) * 2 ^ level * (1 / 2) ^ level =
      4 * (2 ^ level * (1 / 2) ^ level) by ring, ← mul_pow]
  norm_num

theorem dyadicPhaseMesh_tendsto_zero :
    Tendsto dyadicPhaseMesh atTop (𝓝 0) := by
  have hpow : Tendsto (fun level : ℕ => (1 / 2 : ℝ) ^ level) atTop (𝓝 0) :=
    tendsto_pow_atTop_nhds_zero_of_lt_one (by norm_num) (by norm_num)
  convert hpow.const_mul (Real.pi / 2) using 1
  · funext level
    exact dyadicPhaseMesh_eq level
  · simp

theorem dyadicPhaseMesh_tendsto_punctured_zero :
    Tendsto dyadicPhaseMesh atTop (𝓝[≠] 0) := by
  rw [tendsto_nhdsWithin_iff]
  constructor
  · exact dyadicPhaseMesh_tendsto_zero
  · filter_upwards [] with level
    exact Set.mem_compl_singleton_iff.mpr (ne_of_gt (dyadicPhaseMesh_positive level))

/-- All four certificate errors vanish along the actual positive dyadic phase meshes. -/
theorem fourErrorTotal_dyadic_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicSmoothLift 3) (observable : PeriodicSmoothLift 4) (center : ℝ) :
    Tendsto (fun level =>
      fourErrorTotal mobility beta energy observable center (dyadicPhaseMesh level))
      atTop (𝓝 0) := by
  exact (fourErrorTotal_tendsto_zero mobility beta hbeta energy observable center).comp
    dyadicPhaseMesh_tendsto_punctured_zero

/-! ## Registered proof nodes -/

def node_periodicGrid_fourRemaindersVanish : NodeMeta :=
  { decl := ``fourErrorTotal_dyadic_tendsto_zero
    rung := 0
    kind := .proven
    root := .mathematics
    title := "PERIODIC GRID REMAINDER CLOSURE: under periodic C3 energy and C4 observables, all four finite-generator consistency errors vanish along the dyadic phase meshes"
    paper := "Taylor remainder and thermal-slope closure of the finite noisy-oscillator grid bridge" }

def node_periodicGrid_seamExact : NodeMeta :=
  { decl := ``periodic_forward_seam_value
    rung := 0
    kind := .proven
    root := .mathematics
    title := "PHASE-SEAM EXACTNESS: cyclic neighbors crossing 0 = 2*pi differ from raw Taylor points by an integer winding and periodic lifts identify them exactly"
    paper := "Seam-safe periodic real-lift semantics for cyclic finite differences" }

end

end PeriodicPhaseGridRemainder

end Foundation.Rung0
