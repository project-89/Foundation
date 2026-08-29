import Foundation.Rung0_Substrate.FiniteFourierTaylorEnvelope
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding

/-!
# Finite Fourier core closure for the Kuramoto Langevin generator

This module closes the exact algebraic part of the generator-core obligation left by
`FiniteFourierTaylorEnvelope`.  The real finite multivariate Fourier class is equipped with
explicit scalar, sum, product, coordinate-derivative, and finite-coordinate-sum constructors.
Their evaluations are proved exactly.  Consequently, whenever both the energy and observable
are finite Fourier polynomials, the limiting overdamped Langevin generator is itself represented
by a finite Fourier polynomial.

For the physical Kuramoto energy, which is already a finite trigonometric polynomial but is
stored in Foundation through its independently certified double-sum definition, we expose the
remaining bridge as an explicit equality premise.  Under that premise the same closure theorem
applies to the exact limiting generator appearing in the dyadic sparse-chain/Dynkin binding.

This is algebraic generator stability.  It does not prove graph-norm density, tightness,
martingale-problem identification, uniqueness, semigroup convergence, or process convergence.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators Topology

namespace FiniteFourierGeneratorCore

open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder
open FinitePeriodicGeneratorConvergence
open FiniteFourierTaylorEnvelope
open DyadicKuramotoGeneratorDynkinBinding

noncomputable section

variable {Coordinate EnergyMode ObservableMode OtherMode : Type*}
  [Fintype Coordinate] [DecidableEq Coordinate]
  [Fintype EnergyMode] [Fintype ObservableMode] [Fintype OtherMode]

abbrev FourierPolynomial (Coordinate Mode : Type*) :=
  FiniteFourierPolynomial Coordinate Mode

/-! ## Exact finite-Fourier algebra -/

/-- Scalar multiplication stays in the same finite Fourier presentation. -/
def FourierPolynomial.smul (scalar : ℝ)
    (polynomial : FourierPolynomial Coordinate ObservableMode) :
    FourierPolynomial Coordinate ObservableMode where
  coefficient mode := scalar * polynomial.coefficient mode
  frequency := polynomial.frequency
  phaseShift := polynomial.phaseShift

@[simp]
theorem FourierPolynomial.eval_smul (scalar : ℝ)
    (polynomial : FourierPolynomial Coordinate ObservableMode)
    (configuration : Coordinate → ℝ) :
    polynomial.smul scalar configuration = scalar * polynomial configuration := by
  classical
  simp only [FiniteFourierPolynomial.eval, smul, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro mode _
  change (scalar * polynomial.coefficient mode) *
      Real.cos (polynomial.modePhase mode configuration) =
    scalar * (polynomial.coefficient mode *
      Real.cos (polynomial.modePhase mode configuration))
  ring

/-- Addition is represented by the disjoint union of the two finite mode sets. -/
def FourierPolynomial.add
    (left : FourierPolynomial Coordinate ObservableMode)
    (right : FourierPolynomial Coordinate OtherMode) :
    FourierPolynomial Coordinate (ObservableMode ⊕ OtherMode) where
  coefficient
    | .inl mode => left.coefficient mode
    | .inr mode => right.coefficient mode
  frequency
    | .inl mode => left.frequency mode
    | .inr mode => right.frequency mode
  phaseShift
    | .inl mode => left.phaseShift mode
    | .inr mode => right.phaseShift mode

@[simp]
theorem FourierPolynomial.eval_add
    (left : FourierPolynomial Coordinate ObservableMode)
    (right : FourierPolynomial Coordinate OtherMode)
    (configuration : Coordinate → ℝ) :
    left.add right configuration = left configuration + right configuration := by
  classical
  unfold FiniteFourierPolynomial.eval
  rw [Fintype.sum_sum_type]
  rfl

/-- The exact first derivative in one coordinate.  The phase shift by `pi/2` records
`d cos(x) / dx = cos(x + pi/2)`. -/
def FourierPolynomial.firstCoordinateDerivative
    (polynomial : FourierPolynomial Coordinate ObservableMode) (coordinate : Coordinate) :
    FourierPolynomial Coordinate ObservableMode where
  coefficient mode := polynomial.coefficient mode * (polynomial.frequency mode coordinate : ℝ)
  frequency := polynomial.frequency
  phaseShift mode := polynomial.phaseShift mode + Real.pi / 2

/-- The exact second derivative in one coordinate. -/
def FourierPolynomial.secondCoordinateDerivative
    (polynomial : FourierPolynomial Coordinate ObservableMode) (coordinate : Coordinate) :
    FourierPolynomial Coordinate ObservableMode where
  coefficient mode :=
    -polynomial.coefficient mode * (polynomial.frequency mode coordinate : ℝ) ^ 2
  frequency := polynomial.frequency
  phaseShift := polynomial.phaseShift

theorem FourierPolynomial.eval_firstCoordinateDerivative
    (polynomial : FourierPolynomial Coordinate ObservableMode) (coordinate : Coordinate)
    (configuration : Coordinate → ℝ) :
    polynomial.firstCoordinateDerivative coordinate configuration =
      polynomial.coordinateIteratedDerivative 1 configuration coordinate := by
  classical
  unfold FiniteFourierPolynomial.eval FiniteFourierPolynomial.coordinateIteratedDerivative
  apply Finset.sum_congr rfl
  intro mode _
  have hphase :
      (polynomial.firstCoordinateDerivative coordinate).modePhase mode configuration =
        polynomial.modePhase mode configuration + Real.pi / 2 := by
    unfold firstCoordinateDerivative FiniteFourierPolynomial.modePhase
    ring
  rw [hphase, Real.cos_add_pi_div_two]
  simp only [iteratedDeriv_one, Real.deriv_cos]
  change (polynomial.coefficient mode * (polynomial.frequency mode coordinate : ℝ)) *
      -Real.sin (polynomial.modePhase mode configuration) = _
  ring

theorem FourierPolynomial.eval_secondCoordinateDerivative
    (polynomial : FourierPolynomial Coordinate ObservableMode) (coordinate : Coordinate)
    (configuration : Coordinate → ℝ) :
    polynomial.secondCoordinateDerivative coordinate configuration =
      polynomial.coordinateIteratedDerivative 2 configuration coordinate := by
  classical
  unfold FiniteFourierPolynomial.eval FiniteFourierPolynomial.coordinateIteratedDerivative
  apply Finset.sum_congr rfl
  intro mode _
  have hphase :
      (polynomial.secondCoordinateDerivative coordinate).modePhase mode configuration =
        polynomial.modePhase mode configuration := by
    rfl
  rw [hphase]
  norm_num [show (2 : ℕ) = 1 + 1 by omega, iteratedDeriv_succ, Real.deriv_cos,
    Real.deriv_sin]
  change (-polynomial.coefficient mode *
      (polynomial.frequency mode coordinate : ℝ) ^ 2) *
      Real.cos (polynomial.modePhase mode configuration) = _
  ring

/-- Product-to-sum closure.  `false` stores the sum frequency and `true` the difference
frequency; the two modes implement `cos x * cos y = (cos(x+y)+cos(x-y))/2`. -/
def FourierPolynomial.mul
    (left : FourierPolynomial Coordinate ObservableMode)
    (right : FourierPolynomial Coordinate OtherMode) :
    FourierPolynomial Coordinate (ObservableMode × OtherMode × Bool) where
  coefficient mode :=
    left.coefficient mode.1 * right.coefficient mode.2.1 / 2
  frequency mode coordinate :=
    if mode.2.2 then
      left.frequency mode.1 coordinate - right.frequency mode.2.1 coordinate
    else
      left.frequency mode.1 coordinate + right.frequency mode.2.1 coordinate
  phaseShift mode :=
    if mode.2.2 then
      left.phaseShift mode.1 - right.phaseShift mode.2.1
    else
      left.phaseShift mode.1 + right.phaseShift mode.2.1

theorem FourierPolynomial.mul_modePhase
    (left : FourierPolynomial Coordinate ObservableMode)
    (right : FourierPolynomial Coordinate OtherMode)
    (leftMode : ObservableMode) (rightMode : OtherMode) (sign : Bool)
    (configuration : Coordinate → ℝ) :
    (left.mul right).modePhase (leftMode, rightMode, sign) configuration =
      if sign then
        left.modePhase leftMode configuration - right.modePhase rightMode configuration
      else
        left.modePhase leftMode configuration + right.modePhase rightMode configuration := by
  classical
  cases sign with
  | false =>
      unfold FiniteFourierPolynomial.modePhase
      change left.phaseShift leftMode + right.phaseShift rightMode +
          ∑ coordinate : Coordinate,
            ((left.frequency leftMode coordinate + right.frequency rightMode coordinate : ℤ) : ℝ) *
              configuration coordinate = _
      simp only [Int.cast_add]
      simp_rw [add_mul]
      rw [Finset.sum_add_distrib]
      norm_num
      ring
  | true =>
      unfold FiniteFourierPolynomial.modePhase
      change left.phaseShift leftMode - right.phaseShift rightMode +
          ∑ coordinate : Coordinate,
            ((left.frequency leftMode coordinate - right.frequency rightMode coordinate : ℤ) : ℝ) *
              configuration coordinate = _
      simp only [Int.cast_sub]
      simp_rw [sub_mul]
      rw [Finset.sum_sub_distrib]
      norm_num
      ring

@[simp]
theorem FourierPolynomial.eval_mul
    (left : FourierPolynomial Coordinate ObservableMode)
    (right : FourierPolynomial Coordinate OtherMode)
    (configuration : Coordinate → ℝ) :
    left.mul right configuration = left configuration * right configuration := by
  classical
  unfold FiniteFourierPolynomial.eval
  rw [Fintype.sum_prod_type]
  apply Eq.trans _ (Finset.sum_mul_sum Finset.univ Finset.univ
    (fun leftMode => left.coefficient leftMode *
      Real.cos (left.modePhase leftMode configuration))
    (fun rightMode => right.coefficient rightMode *
      Real.cos (right.modePhase rightMode configuration))).symm
  apply Finset.sum_congr rfl
  intro leftMode _
  rw [Fintype.sum_prod_type]
  apply Finset.sum_congr rfl
  intro rightMode _
  rw [Fintype.sum_bool]
  rw [left.mul_modePhase right leftMode rightMode true configuration,
    left.mul_modePhase right leftMode rightMode false configuration]
  change
    (left.coefficient leftMode * right.coefficient rightMode / 2) *
          Real.cos (left.modePhase leftMode configuration -
            right.modePhase rightMode configuration) +
      (left.coefficient leftMode * right.coefficient rightMode / 2) *
          Real.cos (left.modePhase leftMode configuration +
            right.modePhase rightMode configuration) =
      (left.coefficient leftMode *
          Real.cos (left.modePhase leftMode configuration)) *
        (right.coefficient rightMode *
          Real.cos (right.modePhase rightMode configuration))
  have htrig := Real.two_mul_cos_mul_cos
    (left.modePhase leftMode configuration) (right.modePhase rightMode configuration)
  calc
    _ = (left.coefficient leftMode * right.coefficient rightMode / 2) *
          (Real.cos (left.modePhase leftMode configuration -
              right.modePhase rightMode configuration) +
            Real.cos (left.modePhase leftMode configuration +
              right.modePhase rightMode configuration)) := by ring
    _ = (left.coefficient leftMode * right.coefficient rightMode / 2) *
          (2 * Real.cos (left.modePhase leftMode configuration) *
            Real.cos (right.modePhase rightMode configuration)) := by rw [htrig]
    _ = _ := by ring

/-- A finite sum of polynomials indexed by the coordinate set remains a finite polynomial. -/
def FourierPolynomial.coordinateSum
    (family : Coordinate → FourierPolynomial Coordinate ObservableMode) :
    FourierPolynomial Coordinate (Coordinate × ObservableMode) where
  coefficient mode := (family mode.1).coefficient mode.2
  frequency mode := (family mode.1).frequency mode.2
  phaseShift mode := (family mode.1).phaseShift mode.2

@[simp]
theorem FourierPolynomial.eval_coordinateSum
    (family : Coordinate → FourierPolynomial Coordinate ObservableMode)
    (configuration : Coordinate → ℝ) :
    FourierPolynomial.coordinateSum family configuration =
      ∑ coordinate, family coordinate configuration := by
  classical
  unfold FiniteFourierPolynomial.eval coordinateSum
  rw [Fintype.sum_prod_type]
  apply Finset.sum_congr rfl
  intro coordinate _
  apply Finset.sum_congr rfl
  intro mode _
  rfl

/-! ## Separation of the real periodic lift -/

/-- One coordinate cosine observable as a one-mode real Fourier polynomial. -/
def coordinateCosineAtom (coordinate : Coordinate) :
    FourierPolynomial Coordinate Unit where
  coefficient _ := 1
  frequency _ other := if other = coordinate then 1 else 0
  phaseShift _ := 0

/-- One coordinate sine observable, represented as `cos(theta - pi/2)`. -/
def coordinateSineAtom (coordinate : Coordinate) :
    FourierPolynomial Coordinate Unit where
  coefficient _ := 1
  frequency _ other := if other = coordinate then 1 else 0
  phaseShift _ := -Real.pi / 2

theorem coordinateCosineAtom_eval (coordinate : Coordinate)
    (configuration : Coordinate → ℝ) :
    coordinateCosineAtom coordinate configuration = Real.cos (configuration coordinate) := by
  classical
  unfold coordinateCosineAtom FiniteFourierPolynomial.eval
    FiniteFourierPolynomial.modePhase
  simp

theorem coordinateSineAtom_eval (coordinate : Coordinate)
    (configuration : Coordinate → ℝ) :
    coordinateSineAtom coordinate configuration = Real.sin (configuration coordinate) := by
  classical
  unfold coordinateSineAtom FiniteFourierPolynomial.eval
    FiniteFourierPolynomial.modePhase
  simp only [Finset.univ_unique, Finset.sum_singleton, one_mul, Int.cast_ite,
    Int.cast_one, Int.cast_zero, ite_mul, one_mul, zero_mul]
  have hcoordinateSum :
      (∑ other : Coordinate, if other = coordinate then configuration other else 0) =
        configuration coordinate := by
    simpa using Finset.sum_ite_eq' Finset.univ coordinate configuration
  rw [hcoordinateSum]
  rw [show -Real.pi / 2 + configuration coordinate =
      configuration coordinate - Real.pi / 2 by ring]
  exact Real.cos_sub_pi_div_two _

/-- The real lifted finite Fourier class separates any two configurations whose coordinatewise
trigonometric pairs differ.  Configurations differing by integer `2*pi` windings are correctly
not claimed to be separated. -/
theorem finiteFourierClass_separates_trigonometricPairs
    {left right : Coordinate → ℝ}
    (different : ∃ coordinate,
      Real.cos (left coordinate) ≠ Real.cos (right coordinate) ∨
        Real.sin (left coordinate) ≠ Real.sin (right coordinate)) :
    ∃ polynomial : FourierPolynomial Coordinate Unit,
      polynomial left ≠ polynomial right := by
  obtain ⟨coordinate, hcos | hsin⟩ := different
  · exact ⟨coordinateCosineAtom coordinate, by
      simpa only [coordinateCosineAtom_eval] using hcos⟩
  · exact ⟨coordinateSineAtom coordinate, by
      simpa only [coordinateSineAtom_eval] using hsin⟩

/-! ## Exact limiting-generator closure -/

theorem FourierPolynomial.coordinateDerivative_eq
    (polynomial : FourierPolynomial Coordinate ObservableMode) (order : ℕ)
    (configuration : Coordinate → ℝ) (coordinate : Coordinate) :
    coordinateDerivative (polynomial.toPeriodicCoordinateFunction order) configuration coordinate =
      polynomial.coordinateIteratedDerivative 1 configuration coordinate := by
  simpa only [coordinateDerivative, coordinateSlice,
    FiniteFourierPolynomial.toPeriodicCoordinateFunction, PeriodicSmoothLift.toFun,
    iteratedDeriv_one] using
    polynomial.iteratedDeriv_coordinateSlice (n := 1) configuration coordinate

theorem FourierPolynomial.coordinateSecondDerivative_eq
    (polynomial : FourierPolynomial Coordinate ObservableMode) (order : ℕ)
    (configuration : Coordinate → ℝ) (coordinate : Coordinate) :
    coordinateSecondDerivative (polynomial.toPeriodicCoordinateFunction order) configuration coordinate =
      polynomial.coordinateIteratedDerivative 2 configuration coordinate := by
  simpa only [coordinateSecondDerivative, coordinateSlice,
    FiniteFourierPolynomial.toPeriodicCoordinateFunction, PeriodicSmoothLift.toFun] using
    polynomial.iteratedDeriv_coordinateSlice (n := 2) configuration coordinate

/-- The finite Fourier polynomial representing the complete limiting Langevin generator. -/
def finiteFourierLangevinPolynomial
    (mobility beta : ℝ)
    (energy : FourierPolynomial Coordinate EnergyMode)
    (observable : FourierPolynomial Coordinate ObservableMode) :=
  let diffusion := FourierPolynomial.coordinateSum
    (fun coordinate => observable.secondCoordinateDerivative coordinate)
  let drift := FourierPolynomial.coordinateSum
    (fun coordinate =>
      (energy.firstCoordinateDerivative coordinate).mul
        (observable.firstCoordinateDerivative coordinate))
  (diffusion.smul (mobility / beta)).add (drift.smul (-mobility))

theorem finiteFourierLangevinPolynomial_eval
    (mobility beta : ℝ)
    (energy : FourierPolynomial Coordinate EnergyMode)
    (observable : FourierPolynomial Coordinate ObservableMode)
    (configuration : Coordinate → ℝ) :
    finiteFourierLangevinPolynomial mobility beta energy observable configuration =
      multivariatePeriodicLangevinGenerator mobility beta
        (energy.toPeriodicCoordinateFunction 3)
        (observable.toPeriodicCoordinateFunction 4) configuration := by
  classical
  unfold finiteFourierLangevinPolynomial
  rw [FourierPolynomial.eval_add, FourierPolynomial.eval_smul,
    FourierPolynomial.eval_smul, FourierPolynomial.eval_coordinateSum,
    FourierPolynomial.eval_coordinateSum]
  simp_rw [FourierPolynomial.eval_secondCoordinateDerivative,
    FourierPolynomial.eval_mul, FourierPolynomial.eval_firstCoordinateDerivative]
  unfold multivariatePeriodicLangevinGenerator finiteLangevinGenerator localLangevinGenerator
  rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_add_distrib]
  apply Finset.sum_congr rfl
  intro coordinate _
  rw [energy.coordinateDerivative_eq 3, observable.coordinateDerivative_eq 4,
    observable.coordinateSecondDerivative_eq 4]
  ring

/-- Exact algebraic stability: on a finite Fourier energy, the limiting Langevin generator maps
every finite Fourier observable to another explicitly constructed finite Fourier polynomial. -/
theorem finiteFourierCore_generator_stable
    (mobility beta : ℝ)
    (energy : FourierPolynomial Coordinate EnergyMode)
    (observable : FourierPolynomial Coordinate ObservableMode)
    (configuration : Coordinate → ℝ) :
    finiteFourierLangevinPolynomial mobility beta energy observable configuration =
      multivariatePeriodicLangevinGenerator mobility beta
        (energy.toPeriodicCoordinateFunction 3)
        (observable.toPeriodicCoordinateFunction 4) configuration :=
  finiteFourierLangevinPolynomial_eval mobility beta energy observable configuration

/-! ## Binding to the actual Kuramoto generator -/

/-- The one remaining representation premise for the independently defined Kuramoto energy.
It asks only for pointwise equality with a finite Fourier polynomial; no derivative equality is
assumed because coordinate derivatives are transported from the equal functions below. -/
def RepresentsKuramotoEnergy {sites : ℕ} {Mode : Type*} [Fintype Mode]
    (K : Fin sites → Fin sites → ℝ) (energy : FourierPolynomial (Fin sites) Mode) : Prop :=
  ∀ configuration, energy configuration = realKuramotoEnergy K configuration

/-- The explicit finite Fourier polynomial for Foundation's double-sum Kuramoto energy. -/
def kuramotoEnergyPolynomial {sites : ℕ} (K : Fin sites → Fin sites → ℝ) :
    FourierPolynomial (Fin sites) (Fin sites × Fin sites) where
  coefficient mode := -K mode.1 mode.2
  frequency mode coordinate :=
    (if coordinate = mode.1 then 1 else 0) -
      (if coordinate = mode.2 then 1 else 0)
  phaseShift _ := 0

theorem kuramotoEnergyPolynomial_modePhase {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) (left right : Fin sites)
    (configuration : Fin sites → ℝ) :
    (kuramotoEnergyPolynomial K).modePhase (left, right) configuration =
      configuration left - configuration right := by
  classical
  unfold kuramotoEnergyPolynomial FiniteFourierPolynomial.modePhase
  simp only [Int.cast_sub]
  simp_rw [sub_mul]
  rw [Finset.sum_sub_distrib]
  simp [eq_comm]

/-- The explicit polynomial is pointwise exactly the independently defined Kuramoto energy. -/
theorem kuramotoEnergyPolynomial_represents {sites : ℕ}
    (K : Fin sites → Fin sites → ℝ) :
    RepresentsKuramotoEnergy K (kuramotoEnergyPolynomial K) := by
  intro configuration
  unfold realKuramotoEnergy FiniteFourierPolynomial.eval
  rw [Fintype.sum_prod_type]
  simp_rw [kuramotoEnergyPolynomial_modePhase]
  change (∑ left : Fin sites, ∑ right : Fin sites,
      -K left right * Real.cos (configuration left - configuration right)) = _
  rw [← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro left _
  rw [← Finset.sum_neg_distrib]
  apply Finset.sum_congr rfl
  intro right _
  ring

private theorem periodicCoordinateFunction_ext {order : ℕ}
    {left right : PeriodicCoordinateFunction (Coordinate := Coordinate) order}
    (functions_eq : left.toFun = right.toFun) : left = right := by
  cases left with
  | mk leftFunction leftPeriodic leftSmooth =>
      cases right with
      | mk rightFunction rightPeriodic rightSmooth =>
          dsimp only at functions_eq
          subst rightFunction
          rfl

theorem representsKuramotoEnergy_toPeriodicCoordinateFunction
    {sites : ℕ} {Mode : Type*} [Fintype Mode]
    (K : Fin sites → Fin sites → ℝ) (energy : FourierPolynomial (Fin sites) Mode)
    (represents : RepresentsKuramotoEnergy K energy) :
    energy.toPeriodicCoordinateFunction 3 = periodicKuramotoEnergy K := by
  apply periodicCoordinateFunction_ext
  funext configuration
  exact represents configuration

/-- Conditional transport from any verified representation of the independently defined
Kuramoto energy.  The next theorem discharges this premise with an explicit polynomial. -/
theorem actualKuramotoGenerator_finiteFourier_of_represents
    {sites : ℕ} {Mode : Type*} [Fintype Mode]
    (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (energy : FourierPolynomial (Fin sites) Mode)
    (represents : RepresentsKuramotoEnergy K energy)
    (observable : FourierPolynomial (Fin sites) ObservableMode)
    (configuration : Fin sites → ℝ) :
    finiteFourierLangevinPolynomial mobility beta energy observable configuration =
      multivariatePeriodicLangevinGenerator mobility beta (periodicKuramotoEnergy K)
        (observable.toPeriodicCoordinateFunction 4) configuration := by
  rw [finiteFourierCore_generator_stable,
    representsKuramotoEnergy_toPeriodicCoordinateFunction K energy represents]

/-- Unconditional exact core closure for Foundation's actual finite-dimensional Kuramoto
Langevin generator. -/
theorem actualKuramotoGenerator_finiteFourier
    {sites : ℕ} (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : FourierPolynomial (Fin sites) ObservableMode)
    (configuration : Fin sites → ℝ) :
    finiteFourierLangevinPolynomial mobility beta (kuramotoEnergyPolynomial K) observable
        configuration =
      multivariatePeriodicLangevinGenerator mobility beta (periodicKuramotoEnergy K)
        (observable.toPeriodicCoordinateFunction 4) configuration :=
  actualKuramotoGenerator_finiteFourier_of_represents mobility beta K
    (kuramotoEnergyPolynomial K) (kuramotoEnergyPolynomial_represents K) observable configuration

/-- Both the observable and its exact actual-Kuramoto generator image are represented inside the
finite real Fourier class.  This is the algebraic graph-pair theorem; it is not a density theorem
for the closure of the generator graph. -/
theorem actualKuramoto_observable_and_generatorImage_in_finiteFourier
    {sites : ℕ} (mobility beta : ℝ) (K : Fin sites → Fin sites → ℝ)
    (observable : FourierPolynomial (Fin sites) ObservableMode) :
    (∀ configuration,
        observable configuration =
          observable.toPeriodicCoordinateFunction 4 configuration) ∧
      (∀ configuration,
        finiteFourierLangevinPolynomial mobility beta (kuramotoEnergyPolynomial K) observable
            configuration =
          multivariatePeriodicLangevinGenerator mobility beta (periodicKuramotoEnergy K)
            (observable.toPeriodicCoordinateFunction 4) configuration) := by
  exact ⟨fun _ => rfl,
    actualKuramotoGenerator_finiteFourier mobility beta K observable⟩

/-! ## The graph-norm premise, kept visible -/

/-- Exact approximation condition still needed to turn algebraic stability plus ambient uniform
density into a martingale-problem graph core.  It is deliberately a predicate, not a stored
conclusion. -/
def GraphNormCoreApproximation
    (generator : ((Coordinate → ℝ) → ℝ) → (Coordinate → ℝ) → ℝ)
    (target targetGenerator : (Coordinate → ℝ) → ℝ) : Prop :=
  ∀ epsilon > 0,
    ∃ (Mode : Type) (_ : Fintype Mode) (approximation : FourierPolynomial Coordinate Mode),
      (∀ configuration, |approximation configuration - target configuration| < epsilon) ∧
      (∀ configuration,
        |generator approximation configuration - targetGenerator configuration| < epsilon)

def node_finiteFourierGeneratorCore : NodeMeta :=
  { decl := ``actualKuramoto_observable_and_generatorImage_in_finiteFourier
    rung := 0
    kind := .proven
    title := "FINITE FOURIER GENERATOR CORE: the limiting finite-dimensional Langevin generator is exactly closed on finite multivariate real Fourier polynomials"
    paper := "Explicit derivative, product-to-sum, and coordinate-sum closure; graph-norm density remains separate" }

def finiteFourierGeneratorCoreScope : String :=
  "exact scalar/add/product/coordinate-derivative/finite-sum Fourier algebra; separation of the real periodic lift by coordinate trigonometric pairs; explicit finite-Fourier representation of realKuramotoEnergy; exact closure of Foundation's actual limiting Kuramoto Langevin generator on finite Fourier observables; no graph-norm density, tightness, martingale identification, uniqueness, semigroup convergence, or process convergence"

def finiteFourierGeneratorCoreRemainingObligation : String :=
  "prove graph-norm approximation of both f and Lf for the selected martingale-problem domain (ambient uniform density plus algebraic stability does not suffice); then add path tightness, martingale identification, and well-posedness before any process convergence theorem"

end

end FiniteFourierGeneratorCore

end Foundation.Rung0
