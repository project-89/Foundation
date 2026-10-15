import Foundation.Rung0_Substrate.PeriodicPhaseGridRemainder

/-!
# Finite-coordinate periodic generator convergence

This module lifts the seam-safe one-coordinate consistency theorem to a finite family of phase
coordinates.  Each coordinate carries a periodic `C^3` energy slice, a periodic `C^4` observable
slice, and a fixed center.  The diffusion-scaled thermal jump generator is the sum of the local
jump generators already defined in `FinitePhaseGridGeneratorConsistency`.

The proof is quantitative before it is asymptotic: the existing
`finiteGridGenerator_error_bound` is instantiated with the derived
`analyticConsistencyCertificate` at every coordinate.  Every summand in that bound tends to zero,
so the finite majorant tends to zero and the complete generator converges to the finite sum of the
local Langevin generators.  A separate theorem packages the same fact uniformly over the finite
coordinate set.  Dyadic specialization then follows by composition with the positive phase mesh.

Stored cyclic representatives are allowed to cross the `0 = 2*pi` seam.  Exact equality with the
unwrapped generator is derived from integer-winding periodicity, not assumed as an approximation.

This is generator convergence for a fixed finite coordinate family.  It does not prove semigroup,
martingale-problem, path-law, invariant-measure, or thermodynamic-limit convergence.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped BigOperators Topology

namespace FinitePeriodicGeneratorConvergence

open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder

noncomputable section

variable {Coordinate : Type*} [Fintype Coordinate]

/-! ## A fixed finite family of periodic coordinate slices -/

/-- The thermal forward rate at a coordinate of a fixed periodic family. -/
def coordinateForwardRate
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  thermalForwardRate mobility beta (energy i) (center i) mesh

/-- The thermal backward rate at a coordinate of a fixed periodic family. -/
def coordinateBackwardRate
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  thermalBackwardRate mobility beta (energy i) (center i) mesh

/-- The observable value at the fixed coordinate center. -/
def coordinateObservableCenter
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (i : Coordinate) : ℝ :=
  observable i (center i)

/-- The observable value at the unwrapped forward Taylor representative. -/
def coordinateObservableForward
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  observable i (center i + mesh)

/-- The observable value at the unwrapped backward Taylor representative. -/
def coordinateObservableBackward
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  observable i (center i - mesh)

/-- The finite thermal jump generator for the fixed coordinate family. -/
def finiteThermalGridGenerator
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) : ℝ :=
  finiteGridJumpGenerator
    (coordinateForwardRate mobility beta energy center mesh)
    (coordinateBackwardRate mobility beta energy center mesh)
    (coordinateObservableCenter observable center)
    (coordinateObservableForward observable center mesh)
    (coordinateObservableBackward observable center mesh)

/-- The limiting finite sum of local overdamped Langevin generators. -/
def finitePeriodicLangevinGenerator
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) : ℝ :=
  finiteLangevinGenerator mobility beta
    (fun i => deriv (energy i) (center i))
    (fun i => deriv (observable i) (center i))
    (fun i => iteratedDeriv 2 (observable i) (center i))

/-- The derived analytic certificate at one coordinate. -/
def coordinateAnalyticCertificate
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) :=
  analyticConsistencyCertificate mobility beta (energy i) (observable i) (center i) mesh

/-! ## Coefficient limits used by the finite error majorant -/

omit [Fintype Coordinate] in
theorem coordinateDiffusionCoefficient_tendsto
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3) (center : Coordinate → ℝ)
    (i : Coordinate) :
    Tendsto (fun mesh => discreteDiffusionCoefficient mesh
      (coordinateForwardRate mobility beta energy center mesh i)
      (coordinateBackwardRate mobility beta energy center mesh i))
      (𝓝[≠] 0) (𝓝 (mobility / beta)) := by
  rw [tendsto_iff_dist_tendsto_zero]
  simpa [Real.dist_eq, coordinateForwardRate, coordinateBackwardRate,
    diffusionCoefficientError] using
    (diffusionCoefficientError_tendsto_zero mobility beta hbeta (energy i) (center i))

omit [Fintype Coordinate] in
theorem coordinateDriftCoefficient_tendsto
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3) (center : Coordinate → ℝ)
    (i : Coordinate) :
    Tendsto (fun mesh => discreteDriftCoefficient mesh
      (coordinateForwardRate mobility beta energy center mesh i)
      (coordinateBackwardRate mobility beta energy center mesh i))
      (𝓝[≠] 0) (𝓝 (-mobility * deriv (energy i) (center i))) := by
  rw [tendsto_iff_dist_tendsto_zero]
  simpa [Real.dist_eq, coordinateForwardRate, coordinateBackwardRate,
    driftCoefficientError, sub_eq_add_neg] using
    (driftCoefficientError_tendsto_zero mobility beta hbeta (energy i) (center i))

/-! ## The finite quantitative majorant -/

/-- One summand in the instantiated finite-generator error bound. -/
def coordinateGeneratorMajorant
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  |discreteDiffusionCoefficient mesh
      (coordinateForwardRate mobility beta energy center mesh i)
      (coordinateBackwardRate mobility beta energy center mesh i)| *
      secondDifferenceError (observable i) (center i) mesh +
    diffusionCoefficientError mobility beta (energy i) (center i) mesh *
      |iteratedDeriv 2 (observable i) (center i)| +
    |discreteDriftCoefficient mesh
      (coordinateForwardRate mobility beta energy center mesh i)
      (coordinateBackwardRate mobility beta energy center mesh i)| *
      firstDifferenceError (observable i) (center i) mesh +
    driftCoefficientError mobility beta (energy i) (center i) mesh *
      |deriv (observable i) (center i)|

/-- Sum of all coordinatewise quantitative majorants. -/
def finiteGeneratorMajorant
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) : ℝ :=
  ∑ i, coordinateGeneratorMajorant mobility beta energy observable center mesh i

/-- The existing finite-grid bound instantiated only with derived analytic certificates. -/
theorem finiteThermalGridGenerator_error_bound
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) {mesh : ℝ} (hmesh : mesh ≠ 0) :
    |finiteThermalGridGenerator mobility beta energy observable center mesh -
        finitePeriodicLangevinGenerator mobility beta energy observable center| ≤
      finiteGeneratorMajorant mobility beta energy observable center mesh := by
  simpa [finiteThermalGridGenerator, finitePeriodicLangevinGenerator,
    finiteGeneratorMajorant, coordinateGeneratorMajorant, coordinateForwardRate,
    coordinateBackwardRate, coordinateObservableCenter, coordinateObservableForward,
    coordinateObservableBackward, coordinateAnalyticCertificate,
    analyticConsistencyCertificate] using
    (finiteGridGenerator_error_bound (Coordinate := Coordinate) mesh mobility beta
      (coordinateForwardRate mobility beta energy center mesh)
      (coordinateBackwardRate mobility beta energy center mesh)
      (coordinateObservableCenter observable center)
      (coordinateObservableForward observable center mesh)
      (coordinateObservableBackward observable center mesh)
      (fun i => deriv (energy i) (center i))
      (fun i => deriv (observable i) (center i))
      (fun i => iteratedDeriv 2 (observable i) (center i))
      (coordinateAnalyticCertificate mobility beta energy observable center mesh) hmesh)

omit [Fintype Coordinate] in
theorem coordinateGeneratorMajorant_nonnegative
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) :
    0 ≤ coordinateGeneratorMajorant mobility beta energy observable center mesh i := by
  unfold coordinateGeneratorMajorant firstDifferenceError secondDifferenceError
    diffusionCoefficientError driftCoefficientError
  positivity

theorem finiteGeneratorMajorant_nonnegative
    (mobility beta : ℝ) (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (mesh : ℝ) :
    0 ≤ finiteGeneratorMajorant mobility beta energy observable center mesh := by
  unfold finiteGeneratorMajorant
  exact Finset.sum_nonneg fun i _ =>
    coordinateGeneratorMajorant_nonnegative mobility beta energy observable center mesh i

/-! ## Every coordinate majorant vanishes, hence so does the finite sum -/

omit [Fintype Coordinate] in
theorem coordinateGeneratorMajorant_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (i : Coordinate) :
    Tendsto (fun mesh =>
      coordinateGeneratorMajorant mobility beta energy observable center mesh i)
      (𝓝[≠] 0) (𝓝 0) := by
  let observable3 : PeriodicSmoothLift 3 :=
    { toFun := observable i
      periodic := (observable i).periodic
      smooth := (observable i).smooth.of_le (by norm_num) }
  have hdiffusionCoefficient :=
    (coordinateDiffusionCoefficient_tendsto mobility beta hbeta energy center i).abs
  have hdriftCoefficient :=
    (coordinateDriftCoefficient_tendsto mobility beta hbeta energy center i).abs
  have hfirst : Tendsto
      (fun mesh => firstDifferenceError (observable i) (center i) mesh)
      (𝓝[≠] 0) (𝓝 0) := by
    simpa [observable3] using firstDifferenceError_tendsto_zero observable3 (center i)
  have hsecond := secondDifferenceError_tendsto_zero (observable i) (center i)
  have hdiffusionError :=
    diffusionCoefficientError_tendsto_zero mobility beta hbeta (energy i) (center i)
  have hdriftError :=
    driftCoefficientError_tendsto_zero mobility beta hbeta (energy i) (center i)
  have htermOne := hdiffusionCoefficient.mul hsecond
  have htermTwo := hdiffusionError.mul_const |iteratedDeriv 2 (observable i) (center i)|
  have htermThree := hdriftCoefficient.mul hfirst
  have htermFour := hdriftError.mul_const |deriv (observable i) (center i)|
  simpa [coordinateGeneratorMajorant] using
    ((htermOne.add htermTwo).add htermThree).add htermFour

theorem finiteGeneratorMajorant_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) :
    Tendsto (fun mesh => finiteGeneratorMajorant mobility beta energy observable center mesh)
      (𝓝[≠] 0) (𝓝 0) := by
  simpa [finiteGeneratorMajorant] using
    (tendsto_finsetSum Finset.univ fun i _ =>
      coordinateGeneratorMajorant_tendsto_zero mobility beta hbeta energy observable center i)

/-! ## Full finite-generator convergence -/

/-- The absolute full-generator error vanishes as the nonzero mesh tends to zero. -/
theorem finiteThermalGridGenerator_error_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) :
    Tendsto (fun mesh =>
      |finiteThermalGridGenerator mobility beta energy observable center mesh -
        finitePeriodicLangevinGenerator mobility beta energy observable center|)
      (𝓝[≠] 0) (𝓝 0) := by
  apply squeeze_zero'
  · exact Eventually.of_forall fun mesh => abs_nonneg _
  · filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    exact finiteThermalGridGenerator_error_bound mobility beta energy observable center
      (by simpa using hmesh)
  · exact finiteGeneratorMajorant_tendsto_zero mobility beta hbeta energy observable center

/-- A genuine convergence theorem for the complete fixed finite-coordinate generator. -/
theorem finiteThermalGridGenerator_tendsto
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) :
    Tendsto (finiteThermalGridGenerator mobility beta energy observable center)
      (𝓝[≠] 0)
      (𝓝 (finitePeriodicLangevinGenerator mobility beta energy observable center)) := by
  rw [tendsto_iff_dist_tendsto_zero]
  simpa [Real.dist_eq] using
    finiteThermalGridGenerator_error_tendsto_zero mobility beta hbeta energy observable center

/-- Along the concrete positive dyadic phase meshes, the complete finite generator converges. -/
theorem finiteThermalGridGenerator_dyadic_tendsto
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) :
    Tendsto (fun level => finiteThermalGridGenerator mobility beta energy observable center
      (dyadicPhaseMesh level)) atTop
      (𝓝 (finitePeriodicLangevinGenerator mobility beta energy observable center)) := by
  exact (finiteThermalGridGenerator_tendsto mobility beta hbeta energy observable center).comp
    dyadicPhaseMesh_tendsto_punctured_zero

/-! ## Uniformity over the fixed finite coordinate set -/

omit [Fintype Coordinate] in
/-- Each local generator error tends to zero. -/
theorem coordinateThermalGenerator_error_tendsto_zero
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) (i : Coordinate) :
    Tendsto (fun mesh =>
      |localJumpGenerator
          (coordinateForwardRate mobility beta energy center mesh i)
          (coordinateBackwardRate mobility beta energy center mesh i)
          (coordinateObservableCenter observable center i)
          (coordinateObservableForward observable center mesh i)
          (coordinateObservableBackward observable center mesh i) -
        localLangevinGenerator mobility beta (deriv (energy i) (center i))
          (deriv (observable i) (center i))
          (iteratedDeriv 2 (observable i) (center i))|)
      (𝓝[≠] 0) (𝓝 0) := by
  apply squeeze_zero'
  · exact Eventually.of_forall fun mesh => abs_nonneg _
  · filter_upwards [self_mem_nhdsWithin] with mesh hmesh
    simpa [coordinateGeneratorMajorant, coordinateForwardRate, coordinateBackwardRate,
      coordinateObservableCenter, coordinateObservableForward, coordinateObservableBackward,
      analyticConsistencyCertificate] using
      LocalGeneratorConsistencyCertificate.local_error_bound
        (analyticConsistencyCertificate mobility beta (energy i) (observable i) (center i) mesh)
        (by simpa using hmesh)
  · exact coordinateGeneratorMajorant_tendsto_zero mobility beta hbeta energy observable center i

/-- Convergence is uniform over the fixed finite coordinate family: one punctured neighborhood of
zero works simultaneously for every coordinate. -/
theorem eventually_all_coordinateGenerator_errors_lt
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : Coordinate → PeriodicSmoothLift 3)
    (observable : Coordinate → PeriodicSmoothLift 4)
    (center : Coordinate → ℝ) {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ mesh in 𝓝[≠] (0 : ℝ), ∀ i : Coordinate,
      |localJumpGenerator
          (coordinateForwardRate mobility beta energy center mesh i)
          (coordinateBackwardRate mobility beta energy center mesh i)
          (coordinateObservableCenter observable center i)
          (coordinateObservableForward observable center mesh i)
          (coordinateObservableBackward observable center mesh i) -
        localLangevinGenerator mobility beta (deriv (energy i) (center i))
          (deriv (observable i) (center i))
          (iteratedDeriv 2 (observable i) (center i))| < epsilon := by
  have hall : ∀ᶠ mesh in 𝓝[≠] (0 : ℝ), ∀ i ∈ Finset.univ,
      |localJumpGenerator
          (coordinateForwardRate mobility beta energy center mesh i)
          (coordinateBackwardRate mobility beta energy center mesh i)
          (coordinateObservableCenter observable center i)
          (coordinateObservableForward observable center mesh i)
          (coordinateObservableBackward observable center mesh i) -
        localLangevinGenerator mobility beta (deriv (energy i) (center i))
          (deriv (observable i) (center i))
          (iteratedDeriv 2 (observable i) (center i))| < epsilon :=
    (Finset.eventually_all Finset.univ).2 fun i _hi => by
      have hi := coordinateThermalGenerator_error_tendsto_zero mobility beta hbeta
        energy observable center i
      exact hi.eventually (eventually_lt_nhds (show (0 : ℝ) < epsilon from hepsilon))
  simpa using hall

/-! ## Exact transport from stored cyclic representatives -/

/-- If stored neighbors are registered integer-winding representatives of the raw stencil for both
energy and observable lifts, the stored local jump generator is exactly the unwrapped one. -/
theorem storedCoordinateGenerator_eq_unwrapped
    (mobility beta mesh : ℝ)
    (energy : PeriodicSmoothLift 3) (observable : PeriodicSmoothLift 4)
    (center storedForward storedBackward : ℝ)
    (energyStencil : PeriodicStencil energy center mesh storedForward storedBackward)
    (observableStencil : PeriodicStencil observable center mesh storedForward storedBackward) :
    localJumpGenerator
        (thermalEdgeRate mobility beta mesh energy center storedForward)
        (thermalEdgeRate mobility beta mesh energy center storedBackward)
        (observable center) (observable storedForward) (observable storedBackward) =
      localJumpGenerator
        (thermalForwardRate mobility beta energy center mesh)
        (thermalBackwardRate mobility beta energy center mesh)
        (observable center) (observable (center + mesh)) (observable (center - mesh)) := by
  have henergyForward := energyStencil.forward_value
  have henergyBackward := energyStencil.backward_value
  have hobservableForward := observableStencil.forward_value
  have hobservableBackward := observableStencil.backward_value
  simp [thermalForwardRate, thermalBackwardRate, thermalEdgeRate,
    henergyForward, henergyBackward, hobservableForward, hobservableBackward]

/-! ## Genuine multivariate torus functions and configuration generators -/

section Multivariate

variable [DecidableEq Coordinate]

/-- A function on a finite real-coordinate configuration, periodic and smooth on every coordinate
slice.  This is the multivariate test-function interface used below. -/
structure PeriodicCoordinateFunction (order : ℕ) where
  toFun : (Coordinate → ℝ) → ℝ
  coordinate_periodic : ∀ configuration i,
    Function.Periodic (fun theta => toFun (Function.update configuration i theta)) phasePeriod
  coordinate_smooth : ∀ configuration i,
    ContDiff ℝ order (fun theta => toFun (Function.update configuration i theta))

instance (order : ℕ) : CoeFun (PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (fun _ => (Coordinate → ℝ) → ℝ) :=
  ⟨PeriodicCoordinateFunction.toFun⟩

/-- Restrict a multivariate periodic function to one coordinate line through a configuration. -/
def coordinateSlice {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) : PeriodicSmoothLift order where
  toFun := fun theta => function (Function.update configuration i theta)
  periodic := function.coordinate_periodic configuration i
  smooth := function.coordinate_smooth configuration i

omit [Fintype Coordinate] in
theorem coordinateSlice_center {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) :
    coordinateSlice function configuration i (configuration i) = function configuration := by
  simp [coordinateSlice]

omit [Fintype Coordinate] in
theorem coordinateSlice_forward {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) (mesh : ℝ) :
    coordinateSlice function configuration i (configuration i + mesh) =
      function (Function.update configuration i (configuration i + mesh)) := rfl

omit [Fintype Coordinate] in
theorem coordinateSlice_backward {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) (mesh : ℝ) :
    coordinateSlice function configuration i (configuration i - mesh) =
      function (Function.update configuration i (configuration i - mesh)) := rfl

/-- Update one coordinate by the positive mesh while retaining the complete configuration. -/
def forwardConfiguration
    (configuration : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : Coordinate → ℝ :=
  Function.update configuration i (configuration i + mesh)

/-- Update one coordinate by the negative mesh while retaining the complete configuration. -/
def backwardConfiguration
    (configuration : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : Coordinate → ℝ :=
  Function.update configuration i (configuration i - mesh)

/-- Thermal rate for a positive one-coordinate move of a full configuration. -/
def multivariateForwardRate
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (configuration : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  thermalEdgeRate mobility beta mesh energy configuration
    (forwardConfiguration configuration mesh i)

/-- Thermal rate for a negative one-coordinate move of a full configuration. -/
def multivariateBackwardRate
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (configuration : Coordinate → ℝ) (mesh : ℝ) (i : Coordinate) : ℝ :=
  thermalEdgeRate mobility beta mesh energy configuration
    (backwardConfiguration configuration mesh i)

/-- The actual finite-grid generator acting on a multivariate observable at one full
configuration. -/
def multivariateThermalGridGenerator
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) (mesh : ℝ) : ℝ :=
  finiteGridJumpGenerator
    (multivariateForwardRate mobility beta energy configuration mesh)
    (multivariateBackwardRate mobility beta energy configuration mesh)
    (fun _ => observable configuration)
    (fun i => observable (forwardConfiguration configuration mesh i))
    (fun i => observable (backwardConfiguration configuration mesh i))

/-- The coordinate derivative of a multivariate function at a full configuration. -/
def coordinateDerivative {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) : ℝ :=
  deriv (coordinateSlice function configuration i) (configuration i)

/-- The second coordinate derivative of a multivariate function at a full configuration. -/
def coordinateSecondDerivative {order : ℕ}
    (function : PeriodicCoordinateFunction (Coordinate := Coordinate) order)
    (configuration : Coordinate → ℝ) (i : Coordinate) : ℝ :=
  iteratedDeriv 2 (coordinateSlice function configuration i) (configuration i)

/-- The finite-dimensional overdamped Langevin generator acting on the same multivariate
observable at the same configuration. -/
def multivariatePeriodicLangevinGenerator
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) : ℝ :=
  finiteLangevinGenerator mobility beta
    (coordinateDerivative energy configuration)
    (coordinateDerivative observable configuration)
    (coordinateSecondDerivative observable configuration)

/-- The full-configuration jump generator is exactly the finite family of its coordinate slices. -/
theorem multivariateThermalGridGenerator_eq_sliceFamily
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) (mesh : ℝ) :
    multivariateThermalGridGenerator mobility beta energy observable configuration mesh =
      finiteThermalGridGenerator mobility beta
        (fun i => coordinateSlice energy configuration i)
        (fun i => coordinateSlice observable configuration i)
        configuration mesh := by
  unfold multivariateThermalGridGenerator finiteThermalGridGenerator
    finiteGridJumpGenerator
  apply Finset.sum_congr rfl
  intro i _hi
  simp [multivariateForwardRate, multivariateBackwardRate,
    coordinateForwardRate, coordinateBackwardRate, coordinateObservableCenter,
    coordinateObservableForward, coordinateObservableBackward, thermalForwardRate,
    thermalBackwardRate, thermalEdgeRate, forwardConfiguration, backwardConfiguration,
    coordinateSlice]

/-- The full-configuration Langevin generator is exactly the finite family of coordinate-slice
generators. -/
theorem multivariatePeriodicLangevinGenerator_eq_sliceFamily
    (mobility beta : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) :
    multivariatePeriodicLangevinGenerator mobility beta energy observable configuration =
      finitePeriodicLangevinGenerator mobility beta
        (fun i => coordinateSlice energy configuration i)
        (fun i => coordinateSlice observable configuration i)
        configuration := by
  rfl

/-- Pointwise full-configuration generator convergence as the nonzero mesh tends to zero.  The
configuration is arbitrary but fixed during the limit. -/
theorem multivariateThermalGridGenerator_tendsto_at_configuration
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) :
    Tendsto (multivariateThermalGridGenerator mobility beta energy observable configuration)
      (𝓝[≠] 0)
      (𝓝 (multivariatePeriodicLangevinGenerator mobility beta energy observable configuration)) := by
  rw [multivariatePeriodicLangevinGenerator_eq_sliceFamily]
  apply Tendsto.congr'
  · exact Eventually.of_forall fun mesh =>
      (multivariateThermalGridGenerator_eq_sliceFamily mobility beta energy observable
        configuration mesh).symm
  · exact finiteThermalGridGenerator_tendsto mobility beta hbeta
      (fun i => coordinateSlice energy configuration i)
      (fun i => coordinateSlice observable configuration i) configuration

/-- Pointwise full-configuration convergence along the actual positive dyadic meshes. -/
theorem multivariateThermalGridGenerator_dyadic_tendsto_at_configuration
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) :
    Tendsto (fun level => multivariateThermalGridGenerator mobility beta energy observable
      configuration (dyadicPhaseMesh level)) atTop
      (𝓝 (multivariatePeriodicLangevinGenerator mobility beta energy observable configuration)) := by
  exact (multivariateThermalGridGenerator_tendsto_at_configuration mobility beta hbeta
    energy observable configuration).comp dyadicPhaseMesh_tendsto_punctured_zero

/-- At a fixed full configuration, one punctured neighborhood controls all of its finitely many
coordinate-update generator errors simultaneously.  No uniformity over configurations is claimed. -/
theorem multivariate_eventually_all_coordinateGenerator_errors_lt
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ) {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ mesh in 𝓝[≠] (0 : ℝ), ∀ i : Coordinate,
      |localJumpGenerator
          (multivariateForwardRate mobility beta energy configuration mesh i)
          (multivariateBackwardRate mobility beta energy configuration mesh i)
          (observable configuration)
          (observable (forwardConfiguration configuration mesh i))
          (observable (backwardConfiguration configuration mesh i)) -
        localLangevinGenerator mobility beta
          (coordinateDerivative energy configuration i)
          (coordinateDerivative observable configuration i)
          (coordinateSecondDerivative observable configuration i)| < epsilon := by
  have hall := eventually_all_coordinateGenerator_errors_lt mobility beta hbeta
    (fun i => coordinateSlice energy configuration i)
    (fun i => coordinateSlice observable configuration i)
    configuration hepsilon
  filter_upwards [hall] with mesh hmesh
  intro i
  simpa [multivariateForwardRate, multivariateBackwardRate, forwardConfiguration,
    backwardConfiguration, coordinateDerivative, coordinateSecondDerivative,
    coordinateForwardRate, coordinateBackwardRate, coordinateObservableCenter,
    coordinateObservableForward, coordinateObservableBackward, thermalForwardRate,
    thermalBackwardRate, thermalEdgeRate, coordinateSlice] using hmesh i

end Multivariate

/-! ## Registered proof node and explicit scope boundary -/

def node_finitePeriodicGeneratorConvergence : NodeMeta :=
  { decl := ``multivariateThermalGridGenerator_dyadic_tendsto_at_configuration
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE MULTIVARIATE PERIODIC GENERATOR LIMIT: at every fixed full configuration, the summed thermal coordinate-jump generator converges along dyadic meshes to the finite overdamped Langevin generator"
    paper := "Finite-dimensional pointwise closure of seam-safe periodic grid generator consistency" }

/-- Machine-readable scope boundary: this donor proves a pointwise generator limit at each fixed
configuration and finite-coordinate uniformity there; it does not encode a uniform-on-torus,
dense-core, semigroup, martingale-problem, or path-law theorem. -/
def finiteGeneratorConvergenceScope : String :=
  "pointwise at every fixed finite-dimensional configuration; uniform only over that configuration's finite coordinate set; no configuration-uniform, dense-core, semigroup, martingale-problem, or path-law claim"

end

end FinitePeriodicGeneratorConvergence

end Foundation.Rung0
