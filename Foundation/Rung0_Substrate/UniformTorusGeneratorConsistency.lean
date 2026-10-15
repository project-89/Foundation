import Foundation.Rung0_Substrate.FinitePeriodicGeneratorConvergence

/-!
# Uniform consistency of finite torus generators

The preceding generator donor proves convergence at every fixed configuration.  This module adds
the quantitative ingredient needed before a process-limit theorem can even be attempted: one
mesh-dependent majorant that controls *every* configuration of a fixed finite torus at once.

The input is a global Taylor envelope.  It records uniform one-coordinate energy increments,
symmetric energy increments, centered energy-slope errors, centered observable errors, and the
first two observable derivative bounds.  These are strictly weaker data than a process-limit
certificate and are directly checkable for finite trigonometric polynomials.

The thermal coefficient estimates are derived here, including the nonlinear exponential
remainder.  In particular, they are not assumed as fields of the envelope.  The resulting finite
majorant is explicit and tends to zero.  Consequently one punctured neighborhood of zero controls
the complete generator error simultaneously at every configuration.

This module proves no tightness, martingale-problem identification, semigroup convergence,
uniqueness, weak path-law convergence, or thermodynamic limit.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped BigOperators Topology

namespace UniformTorusGeneratorConsistency

open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder
open FinitePeriodicGeneratorConvergence

noncomputable section

variable {Coordinate : Type*} [Fintype Coordinate] [DecidableEq Coordinate]

/-! ## A uniform Taylor envelope -/

/-- Global one-coordinate Taylor constants for an energy/observable pair.

The constants multiply the powers of the mesh displayed in the field statements.  Thus the
factorials from Taylor's theorem may either be absorbed into these constants or retained by a
concrete Fourier-core constructor.  The three centered-difference fields are restricted to
nonzero mesh: because Lean totalizes division, imposing their quadratic error bounds at zero
would incorrectly force the represented first and second derivatives to vanish.  Crucially,
none of the fields assumes a thermal coefficient or generator error bound: those nonlinear
estimates are proved below. -/
structure UniformTaylorEnvelope
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4) where
  energyIncrementConstant : ℝ
  energySymmetricConstant : ℝ
  energyFirstErrorConstant : ℝ
  observableFirstErrorConstant : ℝ
  observableSecondErrorConstant : ℝ
  energyDerivativeConstant : ℝ
  observableDerivativeConstant : ℝ
  observableSecondDerivativeConstant : ℝ
  energyIncrementConstant_nonnegative : 0 ≤ energyIncrementConstant
  energySymmetricConstant_nonnegative : 0 ≤ energySymmetricConstant
  energyFirstErrorConstant_nonnegative : 0 ≤ energyFirstErrorConstant
  observableFirstErrorConstant_nonnegative : 0 ≤ observableFirstErrorConstant
  observableSecondErrorConstant_nonnegative : 0 ≤ observableSecondErrorConstant
  energyDerivativeConstant_nonnegative : 0 ≤ energyDerivativeConstant
  observableDerivativeConstant_nonnegative : 0 ≤ observableDerivativeConstant
  observableSecondDerivativeConstant_nonnegative :
    0 ≤ observableSecondDerivativeConstant
  energy_forward_increment_bound : ∀ configuration i mesh,
    |energy (forwardConfiguration configuration mesh i) - energy configuration| ≤
      energyIncrementConstant * |mesh|
  energy_backward_increment_bound : ∀ configuration i mesh,
    |energy (backwardConfiguration configuration mesh i) - energy configuration| ≤
      energyIncrementConstant * |mesh|
  energy_symmetric_increment_bound : ∀ configuration i mesh,
    |energy (forwardConfiguration configuration mesh i) - 2 * energy configuration +
        energy (backwardConfiguration configuration mesh i)| ≤
      energySymmetricConstant * mesh ^ 2
  energy_first_difference_bound : ∀ configuration i mesh, mesh ≠ 0 →
    firstDifferenceError (coordinateSlice energy configuration i) (configuration i) mesh ≤
      energyFirstErrorConstant * mesh ^ 2
  observable_first_difference_bound : ∀ configuration i mesh, mesh ≠ 0 →
    firstDifferenceError (coordinateSlice observable configuration i) (configuration i) mesh ≤
      observableFirstErrorConstant * mesh ^ 2
  observable_second_difference_bound : ∀ configuration i mesh, mesh ≠ 0 →
    secondDifferenceError (coordinateSlice observable configuration i) (configuration i) mesh ≤
      observableSecondErrorConstant * mesh ^ 2
  energy_derivative_bound : ∀ configuration i,
    |coordinateDerivative energy configuration i| ≤ energyDerivativeConstant
  observable_derivative_bound : ∀ configuration i,
    |coordinateDerivative observable configuration i| ≤ observableDerivativeConstant
  observable_second_derivative_bound : ∀ configuration i,
    |coordinateSecondDerivative observable configuration i| ≤
      observableSecondDerivativeConstant

/-- The exponential exponent is small enough for the uniform quadratic remainder estimate. -/
def SmallThermalMesh
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable) (beta mesh : ℝ) : Prop :=
  |beta| / 2 * envelope.energyIncrementConstant * |mesh| ≤ 1

/-- The configuration-independent quadratic scale in the thermal exponential remainder. -/
def thermalQuadraticScale
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable) (beta : ℝ) : ℝ :=
  (|beta| / 2 * envelope.energyIncrementConstant) ^ 2

/-- Uniform diffusion-coefficient error majorant. -/
def uniformDiffusionErrorMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) : ℝ :=
  |mobility / (2 * beta)| *
    (|beta| / 2 * envelope.energySymmetricConstant +
      2 * thermalQuadraticScale envelope beta) * mesh ^ 2

/-- Uniform drift-coefficient error majorant.  The linear `|mesh|` term is the honest cost of the
quadratic exponential remainder after division by the mesh. -/
def uniformDriftErrorMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) : ℝ :=
  |mobility| * envelope.energyFirstErrorConstant * mesh ^ 2 +
    |mobility / beta| * (2 * thermalQuadraticScale envelope beta) * |mesh|

/-- One-coordinate full-generator majorant, independent of the configuration and coordinate. -/
def uniformLocalGeneratorMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) : ℝ :=
  (|mobility / beta| + uniformDiffusionErrorMajorant envelope mobility beta mesh) *
      (envelope.observableSecondErrorConstant * mesh ^ 2) +
    uniformDiffusionErrorMajorant envelope mobility beta mesh *
      envelope.observableSecondDerivativeConstant +
    (|mobility| * envelope.energyDerivativeConstant +
        uniformDriftErrorMajorant envelope mobility beta mesh) *
      (envelope.observableFirstErrorConstant * mesh ^ 2) +
    uniformDriftErrorMajorant envelope mobility beta mesh *
      envelope.observableDerivativeConstant

/-- Full finite-coordinate majorant. -/
def uniformFiniteGeneratorMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) : ℝ :=
  Fintype.card Coordinate * uniformLocalGeneratorMajorant envelope mobility beta mesh

/-! ## Nonlinear thermal coefficient estimates -/

/-- The quadratic exponential remainder bound, written in a form convenient for thermal weights. -/
theorem thermalWeight_linearization_bound
    (beta increment : ℝ)
    (hsmall : |beta| / 2 * |increment| ≤ 1) :
    |Real.exp (-(beta / 2) * increment) - 1 - (-(beta / 2) * increment)| ≤
      (|beta| / 2 * |increment|) ^ 2 := by
  have hexponent : |-(beta / 2) * increment| ≤ 1 := by
    simpa [abs_mul, abs_div, abs_neg] using hsmall
  calc
    |Real.exp (-(beta / 2) * increment) - 1 - (-(beta / 2) * increment)| ≤
        (-(beta / 2) * increment) ^ 2 :=
      Real.abs_exp_sub_one_sub_id_le hexponent
    _ = (|beta| / 2 * |increment|) ^ 2 := by
      rw [← sq_abs (-(beta / 2) * increment)]
      congr 1
      simp [abs_mul, abs_div]

/-- A one-sided energy increment controlled linearly in the mesh yields a uniform quadratic
thermal-weight remainder. -/
theorem thermalWeight_remainder_bound_of_increment
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (beta mesh increment : ℝ)
    (hincrement : |increment| ≤ envelope.energyIncrementConstant * |mesh|)
    (hsmall : SmallThermalMesh envelope beta mesh) :
    |Real.exp (-(beta / 2) * increment) - 1 - (-(beta / 2) * increment)| ≤
      thermalQuadraticScale envelope beta * mesh ^ 2 := by
  have hfactor : 0 ≤ |beta| / 2 := by positivity
  have hscaled : |beta| / 2 * |increment| ≤
      |beta| / 2 * (envelope.energyIncrementConstant * |mesh|) :=
    mul_le_mul_of_nonneg_left hincrement hfactor
  have hsmall' : |beta| / 2 * |increment| ≤ 1 :=
    hscaled.trans (by simpa [SmallThermalMesh, mul_assoc] using hsmall)
  calc
    |Real.exp (-(beta / 2) * increment) - 1 - (-(beta / 2) * increment)| ≤
        (|beta| / 2 * |increment|) ^ 2 :=
      thermalWeight_linearization_bound beta increment hsmall'
    _ ≤ (|beta| / 2 * (envelope.energyIncrementConstant * |mesh|)) ^ 2 := by
      exact (sq_le_sq₀ (by positivity)
        (mul_nonneg hfactor (mul_nonneg envelope.energyIncrementConstant_nonnegative
          (abs_nonneg mesh)))).2 hscaled
    _ = thermalQuadraticScale envelope beta * mesh ^ 2 := by
      unfold thermalQuadraticScale
      rw [← sq_abs mesh]
      ring

/-- Uniform control of the diffusion coefficient derived from the Taylor envelope and the
quadratic exponential remainder. -/
theorem diffusionCoefficientError_le_uniformMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (configuration : Coordinate → ℝ) (i : Coordinate) {mesh : ℝ}
    (hmesh : mesh ≠ 0) (hsmall : SmallThermalMesh envelope beta mesh) :
    diffusionCoefficientError mobility beta (coordinateSlice energy configuration i)
        (configuration i) mesh ≤
      uniformDiffusionErrorMajorant envelope mobility beta mesh := by
  let lift := coordinateSlice energy configuration i
  let forwardIncrement := energy (forwardConfiguration configuration mesh i) -
    energy configuration
  let backwardIncrement := energy (backwardConfiguration configuration mesh i) -
    energy configuration
  let forwardRemainder := Real.exp (-(beta / 2) * forwardIncrement) - 1 -
    (-(beta / 2) * forwardIncrement)
  let backwardRemainder := Real.exp (-(beta / 2) * backwardIncrement) - 1 -
    (-(beta / 2) * backwardIncrement)
  have hforwardIncrement : |forwardIncrement| ≤
      envelope.energyIncrementConstant * |mesh| := by
    exact envelope.energy_forward_increment_bound configuration i mesh
  have hbackwardIncrement : |backwardIncrement| ≤
      envelope.energyIncrementConstant * |mesh| := by
    exact envelope.energy_backward_increment_bound configuration i mesh
  have hforwardRemainder : |forwardRemainder| ≤
      thermalQuadraticScale envelope beta * mesh ^ 2 := by
    exact thermalWeight_remainder_bound_of_increment envelope beta mesh forwardIncrement
      hforwardIncrement hsmall
  have hbackwardRemainder : |backwardRemainder| ≤
      thermalQuadraticScale envelope beta * mesh ^ 2 := by
    exact thermalWeight_remainder_bound_of_increment envelope beta mesh backwardIncrement
      hbackwardIncrement hsmall
  have hsymmetric : |forwardIncrement + backwardIncrement| ≤
      envelope.energySymmetricConstant * mesh ^ 2 := by
    have heq : forwardIncrement + backwardIncrement =
        energy (forwardConfiguration configuration mesh i) - 2 * energy configuration +
          energy (backwardConfiguration configuration mesh i) := by
      simp [forwardIncrement, backwardIncrement]
      ring
    rw [heq]
    exact envelope.energy_symmetric_increment_bound configuration i mesh
  have hweightForward : thermalWeight beta lift (configuration i) mesh =
      1 + (-(beta / 2) * forwardIncrement) + forwardRemainder := by
    simp [thermalWeight, lift, coordinateSlice, forwardIncrement, forwardConfiguration,
      forwardRemainder]
    ring
  have hweightBackward : thermalWeight beta lift (configuration i) (-mesh) =
      1 + (-(beta / 2) * backwardIncrement) + backwardRemainder := by
    simp [thermalWeight, lift, coordinateSlice, backwardIncrement, backwardConfiguration,
      backwardRemainder]
    ring
  rw [diffusionCoefficientError,
    diffusionCoefficient_eq_thermalWeights mobility beta lift (configuration i) hbeta hmesh,
    hweightForward, hweightBackward]
  have hcore :
      |-(beta / 2) * (forwardIncrement + backwardIncrement) +
          forwardRemainder + backwardRemainder| ≤
        |beta| / 2 * (envelope.energySymmetricConstant * mesh ^ 2) +
          2 * (thermalQuadraticScale envelope beta * mesh ^ 2) := by
    calc
      |-(beta / 2) * (forwardIncrement + backwardIncrement) +
          forwardRemainder + backwardRemainder| ≤
          |-(beta / 2) * (forwardIncrement + backwardIncrement)| +
            |forwardRemainder| + |backwardRemainder| := by
        calc
          _ ≤ |-(beta / 2) * (forwardIncrement + backwardIncrement) +
              forwardRemainder| + |backwardRemainder| := abs_add_le _ _
          _ ≤ (|-(beta / 2) * (forwardIncrement + backwardIncrement)| +
              |forwardRemainder|) + |backwardRemainder| :=
            add_le_add (abs_add_le _ _) (le_refl _)
      _ ≤ |beta| / 2 * (envelope.energySymmetricConstant * mesh ^ 2) +
          (thermalQuadraticScale envelope beta * mesh ^ 2) +
          (thermalQuadraticScale envelope beta * mesh ^ 2) := by
        gcongr
        simpa [abs_mul, abs_div] using
          (mul_le_mul_of_nonneg_left hsymmetric (show 0 ≤ |beta| / 2 by positivity))
      _ = |beta| / 2 * (envelope.energySymmetricConstant * mesh ^ 2) +
          2 * (thermalQuadraticScale envelope beta * mesh ^ 2) := by ring
  have halgebra :
      mobility / (2 * beta) *
          ((1 + -(beta / 2) * forwardIncrement + forwardRemainder) +
            (1 + -(beta / 2) * backwardIncrement + backwardRemainder)) -
        mobility / beta =
      mobility / (2 * beta) *
        (-(beta / 2) * (forwardIncrement + backwardIncrement) +
          forwardRemainder + backwardRemainder) := by
    field_simp
    ring
  calc
    |mobility / (2 * beta) *
          ((1 + -(beta / 2) * forwardIncrement + forwardRemainder) +
            (1 + -(beta / 2) * backwardIncrement + backwardRemainder)) -
        mobility / beta| =
        |mobility / (2 * beta)| *
          |-(beta / 2) * (forwardIncrement + backwardIncrement) +
            forwardRemainder + backwardRemainder| := by
      rw [halgebra, abs_mul]
    _ ≤ |mobility / (2 * beta)| *
        (|beta| / 2 * (envelope.energySymmetricConstant * mesh ^ 2) +
          2 * (thermalQuadraticScale envelope beta * mesh ^ 2)) :=
      mul_le_mul_of_nonneg_left hcore (abs_nonneg _)
    _ = uniformDiffusionErrorMajorant envelope mobility beta mesh := by
      unfold uniformDiffusionErrorMajorant
      ring

/-- Uniform control of the drift coefficient.  The proof keeps the centered energy-slope error
separate from the exponential remainder, which is why the final majorant has both quadratic and
linear mesh terms. -/
theorem driftCoefficientError_le_uniformMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (configuration : Coordinate → ℝ) (i : Coordinate) {mesh : ℝ}
    (hmesh : mesh ≠ 0) (hsmall : SmallThermalMesh envelope beta mesh) :
    driftCoefficientError mobility beta (coordinateSlice energy configuration i)
        (configuration i) mesh ≤
      uniformDriftErrorMajorant envelope mobility beta mesh := by
  let lift := coordinateSlice energy configuration i
  let forwardIncrement := energy (forwardConfiguration configuration mesh i) -
    energy configuration
  let backwardIncrement := energy (backwardConfiguration configuration mesh i) -
    energy configuration
  let forwardRemainder := Real.exp (-(beta / 2) * forwardIncrement) - 1 -
    (-(beta / 2) * forwardIncrement)
  let backwardRemainder := Real.exp (-(beta / 2) * backwardIncrement) - 1 -
    (-(beta / 2) * backwardIncrement)
  have hforwardIncrement : |forwardIncrement| ≤
      envelope.energyIncrementConstant * |mesh| :=
    envelope.energy_forward_increment_bound configuration i mesh
  have hbackwardIncrement : |backwardIncrement| ≤
      envelope.energyIncrementConstant * |mesh| :=
    envelope.energy_backward_increment_bound configuration i mesh
  have hforwardRemainder : |forwardRemainder| ≤
      thermalQuadraticScale envelope beta * mesh ^ 2 :=
    thermalWeight_remainder_bound_of_increment envelope beta mesh forwardIncrement
      hforwardIncrement hsmall
  have hbackwardRemainder : |backwardRemainder| ≤
      thermalQuadraticScale envelope beta * mesh ^ 2 :=
    thermalWeight_remainder_bound_of_increment envelope beta mesh backwardIncrement
      hbackwardIncrement hsmall
  have hfirst :
      |(forwardIncrement - backwardIncrement) / (2 * mesh) - deriv lift (configuration i)| ≤
        envelope.energyFirstErrorConstant * mesh ^ 2 := by
    simpa [firstDifferenceError, centralFirstDifference, lift, coordinateSlice,
      forwardIncrement, backwardIncrement, forwardConfiguration, backwardConfiguration] using
      envelope.energy_first_difference_bound configuration i mesh hmesh
  have hweightForward : thermalWeight beta lift (configuration i) mesh =
      1 + (-(beta / 2) * forwardIncrement) + forwardRemainder := by
    simp [thermalWeight, lift, coordinateSlice, forwardIncrement, forwardConfiguration,
      forwardRemainder]
    ring
  have hweightBackward : thermalWeight beta lift (configuration i) (-mesh) =
      1 + (-(beta / 2) * backwardIncrement) + backwardRemainder := by
    simp [thermalWeight, lift, coordinateSlice, backwardIncrement, backwardConfiguration,
      backwardRemainder]
    ring
  have habsMesh : |mesh| ≠ 0 := abs_ne_zero.mpr hmesh
  have hremainderSlope :
      |(forwardRemainder - backwardRemainder) / mesh| ≤
        2 * thermalQuadraticScale envelope beta * |mesh| := by
    calc
      |(forwardRemainder - backwardRemainder) / mesh| =
          |forwardRemainder - backwardRemainder| / |mesh| := abs_div _ _
      _ ≤ (|forwardRemainder| + |backwardRemainder|) / |mesh| := by
        apply div_le_div_of_nonneg_right _ (abs_nonneg _)
        simpa [sub_eq_add_neg] using abs_add_le forwardRemainder (-backwardRemainder)
      _ ≤ ((thermalQuadraticScale envelope beta * mesh ^ 2) +
            (thermalQuadraticScale envelope beta * mesh ^ 2)) / |mesh| := by
        exact div_le_div_of_nonneg_right
          (add_le_add hforwardRemainder hbackwardRemainder) (abs_nonneg _)
      _ = 2 * thermalQuadraticScale envelope beta * |mesh| := by
        rw [← sq_abs mesh]
        field_simp
        ring
  rw [driftCoefficientError,
    driftCoefficient_eq_thermalWeights mobility beta lift (configuration i) hbeta hmesh,
    hweightForward, hweightBackward]
  have halgebra :
      mobility / beta *
          ((1 + -(beta / 2) * forwardIncrement + forwardRemainder -
            (1 + -(beta / 2) * backwardIncrement + backwardRemainder)) / mesh) +
        mobility * deriv lift (configuration i) =
      mobility *
          (deriv lift (configuration i) -
            (forwardIncrement - backwardIncrement) / (2 * mesh)) +
        mobility / beta * ((forwardRemainder - backwardRemainder) / mesh) := by
    field_simp
    ring
  rw [halgebra]
  calc
    |mobility *
          (deriv lift (configuration i) -
            (forwardIncrement - backwardIncrement) / (2 * mesh)) +
        mobility / beta * ((forwardRemainder - backwardRemainder) / mesh)| ≤
      |mobility| *
          |deriv lift (configuration i) -
            (forwardIncrement - backwardIncrement) / (2 * mesh)| +
        |mobility / beta| * |(forwardRemainder - backwardRemainder) / mesh| := by
      simpa only [abs_mul] using abs_add_le
        (mobility * (deriv lift (configuration i) -
          (forwardIncrement - backwardIncrement) / (2 * mesh)))
        (mobility / beta * ((forwardRemainder - backwardRemainder) / mesh))
    _ ≤ |mobility| * (envelope.energyFirstErrorConstant * mesh ^ 2) +
        |mobility / beta| *
          (2 * thermalQuadraticScale envelope beta * |mesh|) := by
      gcongr
      simpa [abs_sub_comm] using hfirst
    _ = uniformDriftErrorMajorant envelope mobility beta mesh := by
      unfold uniformDriftErrorMajorant
      ring

/-! ## The configuration-uniform full-generator bound -/

theorem uniformDiffusionErrorMajorant_nonnegative
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) :
    0 ≤ uniformDiffusionErrorMajorant envelope mobility beta mesh := by
  unfold uniformDiffusionErrorMajorant
  have hscale : 0 ≤ thermalQuadraticScale envelope beta := by
    unfold thermalQuadraticScale
    exact sq_nonneg _
  have hbracket : 0 ≤ |beta| / 2 * envelope.energySymmetricConstant +
      2 * thermalQuadraticScale envelope beta :=
    add_nonneg
      (mul_nonneg (div_nonneg (abs_nonneg beta) (by norm_num))
        envelope.energySymmetricConstant_nonnegative)
      (mul_nonneg (by norm_num) hscale)
  exact mul_nonneg (mul_nonneg (abs_nonneg _) hbracket) (sq_nonneg mesh)

theorem uniformDriftErrorMajorant_nonnegative
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) :
    0 ≤ uniformDriftErrorMajorant envelope mobility beta mesh := by
  unfold uniformDriftErrorMajorant
  have hscale : 0 ≤ thermalQuadraticScale envelope beta := by
    unfold thermalQuadraticScale
    exact sq_nonneg _
  exact add_nonneg
    (mul_nonneg
      (mul_nonneg (abs_nonneg mobility) envelope.energyFirstErrorConstant_nonnegative)
      (sq_nonneg mesh))
    (mul_nonneg
      (mul_nonneg (abs_nonneg (mobility / beta))
        (mul_nonneg (by norm_num) hscale))
      (abs_nonneg mesh))

theorem uniformLocalGeneratorMajorant_nonnegative
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) :
    0 ≤ uniformLocalGeneratorMajorant envelope mobility beta mesh := by
  unfold uniformLocalGeneratorMajorant
  have hd := uniformDiffusionErrorMajorant_nonnegative envelope mobility beta mesh
  have hb := uniformDriftErrorMajorant_nonnegative envelope mobility beta mesh
  have htermOne : 0 ≤
      (|mobility / beta| + uniformDiffusionErrorMajorant envelope mobility beta mesh) *
        (envelope.observableSecondErrorConstant * mesh ^ 2) :=
    mul_nonneg (add_nonneg (abs_nonneg _) hd)
      (mul_nonneg envelope.observableSecondErrorConstant_nonnegative (sq_nonneg mesh))
  have htermTwo : 0 ≤ uniformDiffusionErrorMajorant envelope mobility beta mesh *
      envelope.observableSecondDerivativeConstant :=
    mul_nonneg hd envelope.observableSecondDerivativeConstant_nonnegative
  have htermThree : 0 ≤
      (|mobility| * envelope.energyDerivativeConstant +
        uniformDriftErrorMajorant envelope mobility beta mesh) *
        (envelope.observableFirstErrorConstant * mesh ^ 2) :=
    mul_nonneg
      (add_nonneg
        (mul_nonneg (abs_nonneg mobility) envelope.energyDerivativeConstant_nonnegative) hb)
      (mul_nonneg envelope.observableFirstErrorConstant_nonnegative (sq_nonneg mesh))
  have htermFour : 0 ≤ uniformDriftErrorMajorant envelope mobility beta mesh *
      envelope.observableDerivativeConstant :=
    mul_nonneg hb envelope.observableDerivativeConstant_nonnegative
  exact add_nonneg (add_nonneg (add_nonneg htermOne htermTwo) htermThree) htermFour

theorem uniformFiniteGeneratorMajorant_nonnegative
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta mesh : ℝ) :
    0 ≤ uniformFiniteGeneratorMajorant envelope mobility beta mesh := by
  unfold uniformFiniteGeneratorMajorant
  exact mul_nonneg (Nat.cast_nonneg _) <|
    uniformLocalGeneratorMajorant_nonnegative envelope mobility beta mesh

/-- Every coordinate summand in the pointwise majorant is controlled by the same quantity,
independently of the full configuration. -/
theorem coordinateGeneratorMajorant_le_uniformLocal
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    (configuration : Coordinate → ℝ) (i : Coordinate) {mesh : ℝ}
    (hmesh : mesh ≠ 0) (hsmall : SmallThermalMesh envelope beta mesh) :
    coordinateGeneratorMajorant mobility beta
        (fun j => coordinateSlice energy configuration j)
        (fun j => coordinateSlice observable configuration j)
        configuration mesh i ≤
      uniformLocalGeneratorMajorant envelope mobility beta mesh := by
  let energyLift := coordinateSlice energy configuration i
  let observableLift := coordinateSlice observable configuration i
  let diffusion := discreteDiffusionCoefficient mesh
    (thermalForwardRate mobility beta energyLift (configuration i) mesh)
    (thermalBackwardRate mobility beta energyLift (configuration i) mesh)
  let drift := discreteDriftCoefficient mesh
    (thermalForwardRate mobility beta energyLift (configuration i) mesh)
    (thermalBackwardRate mobility beta energyLift (configuration i) mesh)
  have hdiffusionError : diffusionCoefficientError mobility beta energyLift
      (configuration i) mesh ≤ uniformDiffusionErrorMajorant envelope mobility beta mesh :=
    diffusionCoefficientError_le_uniformMajorant envelope mobility beta hbeta configuration i
      hmesh hsmall
  have hdriftError : driftCoefficientError mobility beta energyLift
      (configuration i) mesh ≤ uniformDriftErrorMajorant envelope mobility beta mesh :=
    driftCoefficientError_le_uniformMajorant envelope mobility beta hbeta configuration i
      hmesh hsmall
  have hdiffusionAbs : |diffusion| ≤
      |mobility / beta| + uniformDiffusionErrorMajorant envelope mobility beta mesh := by
    calc
      |diffusion| = |(diffusion - mobility / beta) + mobility / beta| := by ring_nf
      _ ≤ |diffusion - mobility / beta| + |mobility / beta| := abs_add_le _ _
      _ ≤ uniformDiffusionErrorMajorant envelope mobility beta mesh +
          |mobility / beta| := by
        exact add_le_add hdiffusionError (le_refl _)
      _ = |mobility / beta| +
          uniformDiffusionErrorMajorant envelope mobility beta mesh := add_comm _ _
  have hdriftAbs : |drift| ≤
      |mobility| * envelope.energyDerivativeConstant +
        uniformDriftErrorMajorant envelope mobility beta mesh := by
    calc
      |drift| = |(drift + mobility * deriv energyLift (configuration i)) -
          mobility * deriv energyLift (configuration i)| := by ring_nf
      _ ≤ |drift + mobility * deriv energyLift (configuration i)| +
          |mobility * deriv energyLift (configuration i)| := by
        simpa [sub_eq_add_neg] using abs_add_le
          (drift + mobility * deriv energyLift (configuration i))
          (-mobility * deriv energyLift (configuration i))
      _ ≤ uniformDriftErrorMajorant envelope mobility beta mesh +
          (|mobility| * envelope.energyDerivativeConstant) := by
        rw [abs_mul]
        exact add_le_add hdriftError
          (mul_le_mul_of_nonneg_left
            (by simpa [coordinateDerivative, energyLift] using
              envelope.energy_derivative_bound configuration i)
            (abs_nonneg mobility))
      _ = |mobility| * envelope.energyDerivativeConstant +
          uniformDriftErrorMajorant envelope mobility beta mesh := add_comm _ _
  have hfirst : firstDifferenceError observableLift (configuration i) mesh ≤
      envelope.observableFirstErrorConstant * mesh ^ 2 := by
    simpa [observableLift] using
      envelope.observable_first_difference_bound configuration i mesh hmesh
  have hsecond : secondDifferenceError observableLift (configuration i) mesh ≤
      envelope.observableSecondErrorConstant * mesh ^ 2 := by
    simpa [observableLift] using
      envelope.observable_second_difference_bound configuration i mesh hmesh
  have hobservableDerivative : |deriv observableLift (configuration i)| ≤
      envelope.observableDerivativeConstant := by
    simpa [coordinateDerivative, observableLift] using
      envelope.observable_derivative_bound configuration i
  have hobservableSecondDerivative : |iteratedDeriv 2 observableLift (configuration i)| ≤
      envelope.observableSecondDerivativeConstant := by
    simpa [coordinateSecondDerivative, observableLift] using
      envelope.observable_second_derivative_bound configuration i
  unfold coordinateGeneratorMajorant uniformLocalGeneratorMajorant coordinateForwardRate
    coordinateBackwardRate
  change |diffusion| * secondDifferenceError observableLift (configuration i) mesh +
      diffusionCoefficientError mobility beta energyLift (configuration i) mesh *
        |iteratedDeriv 2 observableLift (configuration i)| +
      |drift| * firstDifferenceError observableLift (configuration i) mesh +
      driftCoefficientError mobility beta energyLift (configuration i) mesh *
        |deriv observableLift (configuration i)| ≤ _
  have hfirstNonnegative : 0 ≤ firstDifferenceError observableLift (configuration i) mesh := by
    unfold firstDifferenceError
    positivity
  have hsecondNonnegative : 0 ≤ secondDifferenceError observableLift (configuration i) mesh := by
    unfold secondDifferenceError
    positivity
  have hdiffusionErrorNonnegative :
      0 ≤ diffusionCoefficientError mobility beta energyLift (configuration i) mesh := by
    unfold diffusionCoefficientError
    positivity
  have hdriftErrorNonnegative :
      0 ≤ driftCoefficientError mobility beta energyLift (configuration i) mesh := by
    unfold driftCoefficientError
    positivity
  have hdiffusionUpperNonnegative :
      0 ≤ |mobility / beta| + uniformDiffusionErrorMajorant envelope mobility beta mesh :=
    add_nonneg (abs_nonneg _) <|
      uniformDiffusionErrorMajorant_nonnegative envelope mobility beta mesh
  have hdiffusionMajorantNonnegative :
      0 ≤ uniformDiffusionErrorMajorant envelope mobility beta mesh :=
    uniformDiffusionErrorMajorant_nonnegative envelope mobility beta mesh
  have hdriftUpperNonnegative :
      0 ≤ |mobility| * envelope.energyDerivativeConstant +
        uniformDriftErrorMajorant envelope mobility beta mesh :=
    add_nonneg
      (mul_nonneg (abs_nonneg _) envelope.energyDerivativeConstant_nonnegative) <|
      uniformDriftErrorMajorant_nonnegative envelope mobility beta mesh
  have hdriftMajorantNonnegative :
      0 ≤ uniformDriftErrorMajorant envelope mobility beta mesh :=
    uniformDriftErrorMajorant_nonnegative envelope mobility beta mesh
  gcongr

/-- Explicit finite inequality: for a sufficiently small nonzero mesh, the complete generator
error at every configuration is bounded by one configuration-independent majorant. -/
theorem multivariateThermalGridGenerator_error_le_uniformMajorant
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0) {mesh : ℝ}
    (hmesh : mesh ≠ 0) (hsmall : SmallThermalMesh envelope beta mesh) :
    ∀ configuration : Coordinate → ℝ,
      |multivariateThermalGridGenerator mobility beta energy observable configuration mesh -
          multivariatePeriodicLangevinGenerator mobility beta energy observable configuration| ≤
        uniformFiniteGeneratorMajorant envelope mobility beta mesh := by
  intro configuration
  rw [multivariateThermalGridGenerator_eq_sliceFamily,
    multivariatePeriodicLangevinGenerator_eq_sliceFamily]
  calc
    |finiteThermalGridGenerator mobility beta
          (fun i => coordinateSlice energy configuration i)
          (fun i => coordinateSlice observable configuration i) configuration mesh -
        finitePeriodicLangevinGenerator mobility beta
          (fun i => coordinateSlice energy configuration i)
          (fun i => coordinateSlice observable configuration i) configuration| ≤
      finiteGeneratorMajorant mobility beta
        (fun i => coordinateSlice energy configuration i)
        (fun i => coordinateSlice observable configuration i) configuration mesh :=
      finiteThermalGridGenerator_error_bound mobility beta
        (fun i => coordinateSlice energy configuration i)
        (fun i => coordinateSlice observable configuration i) configuration hmesh
    _ ≤ ∑ _i : Coordinate, uniformLocalGeneratorMajorant envelope mobility beta mesh := by
      unfold finiteGeneratorMajorant
      exact Finset.sum_le_sum fun i _ =>
        coordinateGeneratorMajorant_le_uniformLocal envelope mobility beta hbeta
          configuration i hmesh hsmall
    _ = uniformFiniteGeneratorMajorant envelope mobility beta mesh := by
      simp [uniformFiniteGeneratorMajorant]

/-- The explicit configuration-independent majorant vanishes at zero. -/
theorem uniformFiniteGeneratorMajorant_tendsto_zero
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) :
    Tendsto (uniformFiniteGeneratorMajorant envelope mobility beta)
      (𝓝 0) (𝓝 0) := by
  have hcontinuous : ContinuousAt
      (uniformFiniteGeneratorMajorant envelope mobility beta) 0 := by
    unfold uniformFiniteGeneratorMajorant uniformLocalGeneratorMajorant
      uniformDiffusionErrorMajorant uniformDriftErrorMajorant thermalQuadraticScale
    fun_prop
  convert hcontinuous.tendsto using 1
  simp [uniformFiniteGeneratorMajorant, uniformLocalGeneratorMajorant,
    uniformDiffusionErrorMajorant, uniformDriftErrorMajorant, thermalQuadraticScale]

/-- Small thermal meshes form a neighborhood of zero. -/
theorem eventually_smallThermalMesh
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable) (beta : ℝ) :
    ∀ᶠ mesh in 𝓝 (0 : ℝ), SmallThermalMesh envelope beta mesh := by
  have htendsto : Tendsto
      (fun mesh : ℝ => |beta| / 2 * envelope.energyIncrementConstant * |mesh|)
      (𝓝 0) (𝓝 0) := by
    have hcontinuous : ContinuousAt
        (fun mesh : ℝ => |beta| / 2 * envelope.energyIncrementConstant * |mesh|) 0 := by
      fun_prop
    simpa using hcontinuous.tendsto
  have hlt : ∀ᶠ mesh in 𝓝 (0 : ℝ),
      |beta| / 2 * envelope.energyIncrementConstant * |mesh| < 1 :=
    htendsto.eventually (eventually_lt_nhds (by norm_num))
  filter_upwards [hlt] with mesh hmesh
  exact le_of_lt hmesh

/-- Genuine uniform-in-configuration generator consistency: for every tolerance, one punctured
mesh neighborhood works for all torus configurations simultaneously. -/
theorem eventually_all_configurationGenerator_errors_lt
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ mesh in 𝓝[≠] (0 : ℝ), ∀ configuration : Coordinate → ℝ,
      |multivariateThermalGridGenerator mobility beta energy observable configuration mesh -
          multivariatePeriodicLangevinGenerator mobility beta energy observable configuration| <
        epsilon := by
  have hmajorant : ∀ᶠ mesh in 𝓝[≠] (0 : ℝ),
      uniformFiniteGeneratorMajorant envelope mobility beta mesh < epsilon :=
    ((uniformFiniteGeneratorMajorant_tendsto_zero envelope mobility beta).mono_left inf_le_left).eventually
      (eventually_lt_nhds hepsilon)
  have hsmall : ∀ᶠ mesh in 𝓝[≠] (0 : ℝ), SmallThermalMesh envelope beta mesh :=
    (eventually_smallThermalMesh envelope beta).filter_mono inf_le_left
  filter_upwards [self_mem_nhdsWithin, hsmall, hmajorant] with mesh hmesh hthermal hbound
  have hmesh' : mesh ≠ 0 := by simpa using hmesh
  intro configuration
  exact lt_of_le_of_lt
    (multivariateThermalGridGenerator_error_le_uniformMajorant envelope mobility beta hbeta
      hmesh' hthermal configuration) hbound

/-- Uniformity persists along the concrete positive dyadic meshes.  This quantifier order is the
important distinction from pointwise convergence: the eventual level cutoff precedes the
configuration quantifier. -/
theorem dyadic_eventually_all_configurationGenerator_errors_lt
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ level in atTop, ∀ configuration : Coordinate → ℝ,
      |multivariateThermalGridGenerator mobility beta energy observable configuration
            (dyadicPhaseMesh level) -
          multivariatePeriodicLangevinGenerator mobility beta energy observable configuration| <
        epsilon := by
  exact dyadicPhaseMesh_tendsto_punctured_zero.eventually
    (eventually_all_configurationGenerator_errors_lt envelope mobility beta hbeta hepsilon)

/-! ## Exact all-coordinate seam transport -/

/-- Integer-winding registration at every coordinate transports the complete stored generator
exactly to the unwrapped multivariate generator.  No error is spent at the `0 = 2*pi` seam. -/
theorem storedMultivariateGenerator_eq_unwrapped
    (mobility beta mesh : ℝ)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4)
    (configuration : Coordinate → ℝ)
    (storedForward storedBackward : Coordinate → ℝ)
    (energyStencil : ∀ i, PeriodicStencil (coordinateSlice energy configuration i)
      (configuration i) mesh (storedForward i) (storedBackward i))
    (observableStencil : ∀ i, PeriodicStencil (coordinateSlice observable configuration i)
      (configuration i) mesh (storedForward i) (storedBackward i)) :
    finiteGridJumpGenerator
        (fun i => thermalEdgeRate mobility beta mesh
          (coordinateSlice energy configuration i) (configuration i) (storedForward i))
        (fun i => thermalEdgeRate mobility beta mesh
          (coordinateSlice energy configuration i) (configuration i) (storedBackward i))
        (fun _ => observable configuration)
        (fun i => coordinateSlice observable configuration i (storedForward i))
        (fun i => coordinateSlice observable configuration i (storedBackward i)) =
      multivariateThermalGridGenerator mobility beta energy observable configuration mesh := by
  rw [multivariateThermalGridGenerator_eq_sliceFamily]
  unfold finiteGridJumpGenerator finiteThermalGridGenerator
  apply Finset.sum_congr rfl
  intro i _hi
  simpa [coordinateForwardRate, coordinateBackwardRate, coordinateObservableCenter,
    coordinateObservableForward, coordinateObservableBackward, coordinateSlice] using
    storedCoordinateGenerator_eq_unwrapped mobility beta mesh
      (coordinateSlice energy configuration i) (coordinateSlice observable configuration i)
      (configuration i) (storedForward i) (storedBackward i)
      (energyStencil i) (observableStencil i)

/-! ## Physical-parameter corollaries -/

theorem multivariateForwardRate_positive
    (mobility beta : ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (configuration : Coordinate → ℝ) (mesh : ℝ) (hmesh : 0 < mesh) (i : Coordinate) :
    0 < multivariateForwardRate mobility beta energy configuration mesh i := by
  unfold multivariateForwardRate
  exact thermalEdgeRate_positive mobility beta mesh energy configuration
    (forwardConfiguration configuration mesh i) hmobility hbeta hmesh

theorem multivariateBackwardRate_positive
    (mobility beta : ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3)
    (configuration : Coordinate → ℝ) (mesh : ℝ) (hmesh : 0 < mesh) (i : Coordinate) :
    0 < multivariateBackwardRate mobility beta energy configuration mesh i := by
  unfold multivariateBackwardRate
  exact thermalEdgeRate_positive mobility beta mesh energy configuration
    (backwardConfiguration configuration mesh i) hmobility hbeta hmesh

/-- Under physical signs, every dyadic rate is positive and the same eventual level cutoff controls
the generator error at every configuration. -/
theorem dyadic_physical_rates_positive_and_uniform_error
    {energy : PeriodicCoordinateFunction (Coordinate := Coordinate) 3}
    {observable : PeriodicCoordinateFunction (Coordinate := Coordinate) 4}
    (envelope : UniformTaylorEnvelope energy observable)
    (mobility beta : ℝ) (hmobility : 0 < mobility) (hbeta : 0 < beta)
    {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ level in atTop,
      (∀ configuration : Coordinate → ℝ, ∀ i : Coordinate,
        0 < multivariateForwardRate mobility beta energy configuration
            (dyadicPhaseMesh level) i ∧
          0 < multivariateBackwardRate mobility beta energy configuration
            (dyadicPhaseMesh level) i) ∧
      (∀ configuration : Coordinate → ℝ,
        |multivariateThermalGridGenerator mobility beta energy observable configuration
              (dyadicPhaseMesh level) -
            multivariatePeriodicLangevinGenerator mobility beta energy observable configuration| <
          epsilon) := by
  have herror := dyadic_eventually_all_configurationGenerator_errors_lt envelope mobility beta
    (ne_of_gt hbeta) hepsilon
  filter_upwards [herror] with level hlevel
  constructor
  · intro configuration i
    exact ⟨multivariateForwardRate_positive mobility beta hmobility hbeta energy configuration
        (dyadicPhaseMesh level) (dyadicPhaseMesh_positive level) i,
      multivariateBackwardRate_positive mobility beta hmobility hbeta energy configuration
        (dyadicPhaseMesh level) (dyadicPhaseMesh_positive level) i⟩
  · exact hlevel

/-! ## Registered proof node and scope boundary -/

def node_uniformTorusGeneratorConsistency : NodeMeta :=
  { decl := ``dyadic_eventually_all_configurationGenerator_errors_lt
    rung := 0
    kind := .proven
    root := .mathematics
    title := "UNIFORM FINITE-TORUS GENERATOR CONSISTENCY: a global Taylor envelope gives one dyadic cutoff controlling the full thermal-generator error at every configuration"
    paper := "Configuration-uniform quantitative bridge from seam-safe thermal phase grids to the finite Langevin generator" }

/-- Machine-readable statement of what this donor establishes and what remains outside it. -/
def uniformTorusGeneratorConsistencyScope : String :=
  "explicit all-configuration finite-generator majorant from a uniform Taylor envelope; nonlinear thermal coefficient bounds derived; dyadic uniformity; exact all-coordinate seam transport; no Fourier-envelope constructor, dense-core theorem, tightness, martingale identification, uniqueness, weak path-law convergence, semigroup convergence, invariant-measure convergence, or thermodynamic limit"

/-- The exact next analytic obligation is intentionally visible: construct the envelope for a
finite multivariate trigonometric/Fourier core (and subsequently prove that core dense and
generator-stable).  This donor does not hide that obligation inside a convergence receipt. -/
def finiteFourierCoreRemainingObligation : String :=
  "derive UniformTaylorEnvelope constants for finite multivariate trigonometric polynomials from explicit frequency/coefficient derivative bounds, then establish density and generator invariance before invoking a martingale-problem limit theorem"

end

end UniformTorusGeneratorConsistency

end Foundation.Rung0
