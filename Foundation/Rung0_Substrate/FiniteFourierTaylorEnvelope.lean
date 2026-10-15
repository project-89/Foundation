import Foundation.Rung0_Substrate.UniformTorusGeneratorConsistency
import Mathlib.Analysis.Fourier.AddCircleMulti
import Mathlib.Analysis.Calculus.IteratedDeriv.Lemmas
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Deriv

/-!
# Explicit Taylor envelopes for finite multivariate Fourier polynomials

`UniformTorusGeneratorConsistency` deliberately left one analytic receipt open: its global
Taylor envelope had to be constructed for an actual separating class of torus observables.  This
module closes the constructor part for finite real trigonometric polynomials with integer
multivariate frequencies.

A polynomial is a finite sum

`sum_m c_m cos (delta_m + sum_i k_{m,i} theta_i)`.

The phase shifts make this real cosine presentation equivalent to the usual finite sine/cosine
presentation.  Its integer frequency vectors are the same spectrum used by
`UnitAddTorus.mFourier` in Mathlib's multivariate AddCircle Fourier theory.  We retain the real
`2*pi` lift because it is exactly the lift consumed by the thermal phase-grid generator.

Every coordinate derivative is bounded by an explicit coefficient/frequency moment.  Global
Taylor remainder estimates then produce all increment and centered-difference fields of
`UniformTaylorEnvelope`; none of those fields is assumed as a receipt.  The final theorem gives
the configuration-uniform dyadic generator limit for any finite Fourier energy/observable pair.

This module does not prove a process limit.  Mathlib's AddCircle Fourier algebra supplies
point-separation and uniform density, but a later theorem must still prove graph-norm
approximation for the selected martingale-problem domain.
-/

namespace Foundation.Rung0

open Foundation.Meta
open Set Filter
open scoped BigOperators Topology

namespace FiniteFourierTaylorEnvelope

open FinitePhaseGridGeneratorConsistency
open PeriodicPhaseGridRemainder
open FinitePeriodicGeneratorConvergence
open UniformTorusGeneratorConsistency

noncomputable section

variable {Coordinate Mode : Type*}
  [Fintype Coordinate] [DecidableEq Coordinate] [Fintype Mode]

/-! ## A concrete finite real Fourier class -/

/-- A finite real multivariate Fourier polynomial.  A sine atom is represented by a cosine atom
with phase shift `-pi/2`, so this presentation loses no finite real trigonometric polynomials. -/
structure FiniteFourierPolynomial (Coordinate Mode : Type*) where
  coefficient : Mode → ℝ
  frequency : Mode → Coordinate → ℤ
  phaseShift : Mode → ℝ

/-- The affine phase of one Fourier mode on a real `2*pi` torus lift. -/
def FiniteFourierPolynomial.modePhase
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (mode : Mode) (configuration : Coordinate → ℝ) : ℝ :=
  polynomial.phaseShift mode +
    ∑ i : Coordinate, (polynomial.frequency mode i : ℝ) * configuration i

/-- Evaluation of the finite real Fourier polynomial. -/
def FiniteFourierPolynomial.eval
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (configuration : Coordinate → ℝ) : ℝ :=
  ∑ mode : Mode,
    polynomial.coefficient mode * Real.cos (polynomial.modePhase mode configuration)

instance : CoeFun (FiniteFourierPolynomial Coordinate Mode)
    (fun _ ↦ (Coordinate → ℝ) → ℝ) :=
  ⟨FiniteFourierPolynomial.eval⟩

/-- The phase contribution independent of one selected coordinate. -/
def FiniteFourierPolynomial.coordinateBase
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (mode : Mode) (configuration : Coordinate → ℝ) (i : Coordinate) : ℝ :=
  polynomial.phaseShift mode +
    ∑ j ∈ (Finset.univ.erase i),
      (polynomial.frequency mode j : ℝ) * configuration j

theorem FiniteFourierPolynomial.modePhase_update
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (mode : Mode) (configuration : Coordinate → ℝ) (i : Coordinate) (theta : ℝ) :
    polynomial.modePhase mode (Function.update configuration i theta) =
      polynomial.coordinateBase mode configuration i +
        (polynomial.frequency mode i : ℝ) * theta := by
  classical
  unfold modePhase coordinateBase
  have hsplit := Finset.sum_erase_add Finset.univ
    (fun j : Coordinate ↦ (polynomial.frequency mode j : ℝ) *
      Function.update configuration i theta j) (Finset.mem_univ i)
  rw [← hsplit]
  rw [Function.update_self]
  have herase : ∑ j ∈ Finset.univ.erase i,
        (polynomial.frequency mode j : ℝ) * Function.update configuration i theta j =
      ∑ j ∈ Finset.univ.erase i,
        (polynomial.frequency mode j : ℝ) * configuration j := by
    apply Finset.sum_congr rfl
    intro j hj
    rw [Function.update_of_ne]
    exact Finset.ne_of_mem_erase hj
  rw [herase]
  ring

/-- Exact coordinate-line representation as a finite sum of affine cosine modes. -/
theorem FiniteFourierPolynomial.eval_update
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (configuration : Coordinate → ℝ) (i : Coordinate) (theta : ℝ) :
    polynomial (Function.update configuration i theta) =
      ∑ mode : Mode, polynomial.coefficient mode *
        Real.cos (polynomial.coordinateBase mode configuration i +
          (polynomial.frequency mode i : ℝ) * theta) := by
  simp only [FiniteFourierPolynomial.eval, polynomial.modePhase_update]

/-- Every coordinate slice is exactly `2*pi`-periodic because every frequency is integral. -/
theorem FiniteFourierPolynomial.coordinate_periodic
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (configuration : Coordinate → ℝ) (i : Coordinate) :
    Function.Periodic (fun theta ↦ polynomial (Function.update configuration i theta))
      phasePeriod := by
  intro theta
  change polynomial (Function.update configuration i (theta + phasePeriod)) =
    polynomial (Function.update configuration i theta)
  rw [polynomial.eval_update, polynomial.eval_update]
  apply Finset.sum_congr rfl
  intro mode _hmode
  congr 1
  rw [phasePeriod]
  convert Real.cos_add_int_mul_two_pi
      (polynomial.coordinateBase mode configuration i +
        (polynomial.frequency mode i : ℝ) * theta)
      (polynomial.frequency mode i) using 1 <;> ring

/-- Every coordinate slice is smooth to arbitrary finite order. -/
theorem FiniteFourierPolynomial.coordinate_smooth
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (order : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) :
    ContDiff ℝ order (fun theta ↦
      polynomial (Function.update configuration i theta)) := by
  rw [show (fun theta ↦ polynomial (Function.update configuration i theta)) =
      fun theta ↦ ∑ mode : Mode, polynomial.coefficient mode *
        Real.cos (polynomial.coordinateBase mode configuration i +
          (polynomial.frequency mode i : ℝ) * theta) by
    funext theta
    exact polynomial.eval_update configuration i theta]
  fun_prop

/-- A finite Fourier polynomial as the periodic coordinate function used by the generator. -/
def FiniteFourierPolynomial.toPeriodicCoordinateFunction
    (polynomial : FiniteFourierPolynomial Coordinate Mode) (order : ℕ) :
    PeriodicCoordinateFunction (Coordinate := Coordinate) order where
  toFun := polynomial
  coordinate_periodic := polynomial.coordinate_periodic
  coordinate_smooth := polynomial.coordinate_smooth order

@[simp]
theorem FiniteFourierPolynomial.coe_toPeriodicCoordinateFunction
    (polynomial : FiniteFourierPolynomial Coordinate Mode) (order : ℕ) :
    (polynomial.toPeriodicCoordinateFunction order : (Coordinate → ℝ) → ℝ) =
      polynomial := rfl

/-! ## Exact coordinate derivative formula and frequency moments -/

/-- The explicit coordinate derivative of order `n` for the finite Fourier polynomial. -/
def FiniteFourierPolynomial.coordinateIteratedDerivative
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) : ℝ :=
  ∑ mode : Mode, polynomial.coefficient mode *
    (polynomial.frequency mode i : ℝ) ^ n *
      iteratedDeriv n Real.cos (polynomial.modePhase mode configuration)

/-- Exact formula for every iterated derivative at every point of a coordinate slice. -/
theorem FiniteFourierPolynomial.iteratedDeriv_coordinateSlice_at
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) (theta : ℝ) :
    iteratedDeriv n
        (coordinateSlice (polynomial.toPeriodicCoordinateFunction n) configuration i)
        theta =
      polynomial.coordinateIteratedDerivative n
        (Function.update configuration i theta) i := by
  classical
  change iteratedDeriv n
      (fun theta ↦ polynomial (Function.update configuration i theta))
      theta = polynomial.coordinateIteratedDerivative n
        (Function.update configuration i theta) i
  rw [show (fun theta ↦ polynomial
      (Function.update configuration i theta)) =
      fun theta ↦ ∑ mode : Mode, polynomial.coefficient mode *
        Real.cos (polynomial.coordinateBase mode configuration i +
          (polynomial.frequency mode i : ℝ) * theta) by
    funext theta
    exact polynomial.eval_update configuration i theta]
  rw [iteratedDeriv_fun_sum]
  · unfold coordinateIteratedDerivative
    apply Finset.sum_congr rfl
    intro mode _hmode
    rw [iteratedDeriv_const_mul_field]
    rw [show (fun theta : ℝ ↦
        Real.cos (polynomial.coordinateBase mode configuration i +
          (polynomial.frequency mode i : ℝ) * theta)) =
        fun theta ↦ (fun z ↦ Real.cos
          (polynomial.coordinateBase mode configuration i + z))
            ((polynomial.frequency mode i : ℝ) * theta) by rfl]
    have hscale := congrFun
      (iteratedDeriv_comp_const_mul (n := n)
        (f := fun z : ℝ ↦ Real.cos
          (polynomial.coordinateBase mode configuration i + z))
        (by fun_prop) (polynomial.frequency mode i : ℝ))
      theta
    rw [hscale]
    have hshift := congrFun
      (iteratedDeriv_comp_const_add n Real.cos
        (polynomial.coordinateBase mode configuration i))
      ((polynomial.frequency mode i : ℝ) * theta)
    rw [hshift]
    have hphase := polynomial.modePhase_update mode configuration i theta
    rw [hphase]
    ring
  · intro mode _hmode
    fun_prop

/-- Exact derivative formula at the original configuration. -/
theorem FiniteFourierPolynomial.iteratedDeriv_coordinateSlice
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) :
    iteratedDeriv n
        (coordinateSlice (polynomial.toPeriodicCoordinateFunction n) configuration i)
        (configuration i) =
      polynomial.coordinateIteratedDerivative n configuration i := by
  simpa only [Function.update_eq_self] using
    polynomial.iteratedDeriv_coordinateSlice_at n configuration i (configuration i)

/-- The coefficient/frequency moment controlling every coordinate derivative of order `n`. -/
def FiniteFourierPolynomial.derivativeMoment
    (polynomial : FiniteFourierPolynomial Coordinate Mode) (n : ℕ) : ℝ :=
  ∑ mode : Mode, |polynomial.coefficient mode| *
    ∑ i : Coordinate, |(polynomial.frequency mode i : ℝ)| ^ n

theorem FiniteFourierPolynomial.derivativeMoment_nonnegative
    (polynomial : FiniteFourierPolynomial Coordinate Mode) (n : ℕ) :
    0 ≤ polynomial.derivativeMoment n := by
  unfold derivativeMoment
  positivity

/-- The exact derivative formula is bounded by the explicit global frequency moment. -/
theorem FiniteFourierPolynomial.abs_coordinateIteratedDerivative_le
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) :
    |polynomial.coordinateIteratedDerivative n configuration i| ≤
      polynomial.derivativeMoment n := by
  unfold coordinateIteratedDerivative derivativeMoment
  calc
    |∑ mode : Mode, polynomial.coefficient mode *
        (polynomial.frequency mode i : ℝ) ^ n *
          iteratedDeriv n Real.cos (polynomial.modePhase mode configuration)| ≤
        ∑ mode : Mode, |polynomial.coefficient mode *
          (polynomial.frequency mode i : ℝ) ^ n *
            iteratedDeriv n Real.cos (polynomial.modePhase mode configuration)| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ mode : Mode, |polynomial.coefficient mode| *
        |(polynomial.frequency mode i : ℝ)| ^ n := by
      apply Finset.sum_le_sum
      intro mode _hmode
      rw [abs_mul, abs_mul, abs_pow]
      have hmode := mul_le_mul_of_nonneg_left
        (mul_le_of_le_one_right
          (pow_nonneg (abs_nonneg (polynomial.frequency mode i : ℝ)) n)
          (Real.abs_iteratedDeriv_cos_le_one n
            (polynomial.modePhase mode configuration)))
        (abs_nonneg (polynomial.coefficient mode))
      simpa only [mul_assoc] using hmode
    _ ≤ ∑ mode : Mode, |polynomial.coefficient mode| *
        ∑ j : Coordinate, |(polynomial.frequency mode j : ℝ)| ^ n := by
      apply Finset.sum_le_sum
      intro mode _hmode
      have hfrequency : |(polynomial.frequency mode i : ℝ)| ^ n ≤
          ∑ j : Coordinate, |(polynomial.frequency mode j : ℝ)| ^ n :=
        Finset.single_le_sum
          (s := Finset.univ)
          (f := fun j : Coordinate ↦ |(polynomial.frequency mode j : ℝ)| ^ n)
          (fun j _ ↦ pow_nonneg (abs_nonneg _) n)
          (Finset.mem_univ i)
      exact mul_le_mul_of_nonneg_left
        hfrequency
        (abs_nonneg _)

/-- Every point of every coordinate slice inherits the same explicit moment bound. -/
theorem FiniteFourierPolynomial.abs_iteratedDeriv_coordinateSlice_at_le
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) (theta : ℝ) :
    |iteratedDeriv n
        (coordinateSlice (polynomial.toPeriodicCoordinateFunction n) configuration i)
        theta| ≤ polynomial.derivativeMoment n := by
  rw [polynomial.iteratedDeriv_coordinateSlice_at]
  exact polynomial.abs_coordinateIteratedDerivative_le n
    (Function.update configuration i theta) i

/-- In particular, the derivative at the represented configuration obeys the moment bound. -/
theorem FiniteFourierPolynomial.abs_iteratedDeriv_coordinateSlice_le
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) :
    |iteratedDeriv n
        (coordinateSlice (polynomial.toPeriodicCoordinateFunction n) configuration i)
        (configuration i)| ≤ polynomial.derivativeMoment n := by
  rw [polynomial.iteratedDeriv_coordinateSlice]
  exact polynomial.abs_coordinateIteratedDerivative_le n configuration i

/-! ## Global Taylor bounds from derivative moments -/

theorem taylorWithinEval_one (f : ℝ → ℝ) (center mesh : ℝ) :
    taylorWithinEval f 1 univ center (center + mesh) =
      f center + deriv f center * mesh := by
  rw [taylor_within_apply]
  norm_num [iteratedDerivWithin_univ, Finset.sum_range_succ, iteratedDeriv_zero,
    iteratedDeriv_one]
  ring

theorem taylorWithinEval_two (f : ℝ → ℝ) (center mesh : ℝ) :
    taylorWithinEval f 2 univ center (center + mesh) =
      f center + deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2 := by
  rw [taylor_within_apply]
  norm_num [iteratedDerivWithin_univ, Finset.sum_range_succ, iteratedDeriv_zero,
    iteratedDeriv_one]
  ring

/-- A global derivative bound yields a global Lagrange Taylor bound, with either orientation of
the increment.  This is the analytic engine used to construct the finite Fourier envelope. -/
theorem abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    (f : ℝ → ℝ) (n : ℕ) (bound : ℝ)
    (hf : ContDiff ℝ (n + 1) f) (hbound_nonnegative : 0 ≤ bound)
    (hbound : ∀ x, |iteratedDeriv (n + 1) f x| ≤ bound)
    (center mesh : ℝ) :
    |f (center + mesh) - taylorWithinEval f n univ center (center + mesh)| ≤
      bound * |mesh| ^ (n + 1) / ((n + 1).factorial : ℝ) := by
  by_cases hmesh : mesh = 0
  · subst mesh
    simp
  · have hpoints : center ≠ center + mesh := by
      intro h
      apply hmesh
      linarith
    obtain ⟨point, hpoint, hremainder⟩ :=
      taylor_mean_remainder_lagrange_iteratedDeriv hpoints hf.contDiffOn
    have hunique : UniqueDiffOn ℝ (uIcc center (center + mesh)) :=
      uniqueDiffOn_Icc (by grind)
    have hpolynomial :
        taylorWithinEval f n (uIcc center (center + mesh)) center (center + mesh) =
          taylorWithinEval f n univ center (center + mesh) := by
      rw [taylor_within_apply, taylor_within_apply]
      apply Finset.sum_congr rfl
      intro k hk
      simp only [Finset.mem_range] at hk
      rw [iteratedDerivWithin_univ]
      rw [iteratedDerivWithin_eq_iteratedDeriv hunique]
      · exact hf.contDiffAt.of_le (by norm_cast; omega)
      · simp [uIcc]
    rw [← hpolynomial, hremainder]
    rw [abs_div, abs_mul, abs_pow, Nat.abs_cast]
    apply div_le_div_of_nonneg_right _ (Nat.cast_nonneg _)
    simpa only [add_sub_cancel_left] using
      (mul_le_mul_of_nonneg_right (hbound point)
        (pow_nonneg (abs_nonneg mesh) (n + 1)))

/-- First increments are controlled by the global first derivative bound. -/
theorem abs_increment_le_of_deriv_bound
    (f : ℝ → ℝ) (bound : ℝ)
    (hf : ContDiff ℝ 1 f) (hbound_nonnegative : 0 ≤ bound)
    (hbound : ∀ x, |deriv f x| ≤ bound)
    (center mesh : ℝ) :
    |f (center + mesh) - f center| ≤ bound * |mesh| := by
  simpa [iteratedDeriv_one] using
    abs_taylorRemainder_le_of_global_iteratedDeriv_bound f 0 bound hf
      hbound_nonnegative (by simpa [iteratedDeriv_one] using hbound) center mesh

/-! The centered-error estimates below are stated only for nonzero mesh.  This premise is
mathematically necessary: Lean's totalized division makes both central differences equal zero at
mesh zero, so a quadratic error bound there would falsely force the represented derivative to
vanish. -/

/-- At zero mesh, the totalized centered first difference is zero, so its error is exactly the
absolute first derivative rather than an `O(mesh^2)` remainder. -/
@[simp]
theorem firstDifferenceError_zero (f : ℝ → ℝ) (center : ℝ) :
    firstDifferenceError f center 0 = |deriv f center| := by
  simp [firstDifferenceError, centralFirstDifference]

/-- At zero mesh, the totalized centered second difference is zero, so its error is exactly the
absolute second derivative rather than an `O(mesh^2)` remainder. -/
@[simp]
theorem secondDifferenceError_zero (f : ℝ → ℝ) (center : ℝ) :
    secondDifferenceError f center 0 = |iteratedDeriv 2 f center| := by
  simp [secondDifferenceError, centralSecondDifference]

/-- A global second-derivative bound controls the symmetric energy increment. -/
theorem abs_symmetric_increment_le_of_secondDeriv_bound
    (f : ℝ → ℝ) (bound : ℝ)
    (hf : ContDiff ℝ 2 f) (hbound_nonnegative : 0 ≤ bound)
    (hbound : ∀ x, |iteratedDeriv 2 f x| ≤ bound)
    (center mesh : ℝ) :
    |f (center + mesh) - 2 * f center + f (center - mesh)| ≤
      bound * mesh ^ 2 := by
  have hforward := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 1 bound hf hbound_nonnegative hbound center mesh
  have hbackward := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 1 bound hf hbound_nonnegative hbound center (-mesh)
  rw [taylorWithinEval_one] at hforward hbackward
  norm_num at hforward hbackward
  have hforward' :
      |f (center + mesh) - (f center + deriv f center * mesh)| ≤
        bound * mesh ^ 2 / 2 := by
    simpa only [sq_abs] using hforward
  have hbackward' :
      |f (center - mesh) - (f center - deriv f center * mesh)| ≤
        bound * mesh ^ 2 / 2 := by
    simpa [sub_eq_add_neg] using hbackward
  have hsum := abs_add_le
    (f (center + mesh) - (f center + deriv f center * mesh))
    (f (center - mesh) - (f center - deriv f center * mesh))
  calc
    |f (center + mesh) - 2 * f center + f (center - mesh)| =
        |(f (center + mesh) - (f center + deriv f center * mesh)) +
          (f (center - mesh) - (f center - deriv f center * mesh))| := by
      congr 1
      ring
    _ ≤ |f (center + mesh) - (f center + deriv f center * mesh)| +
        |f (center - mesh) - (f center - deriv f center * mesh)| := hsum
    _ ≤ bound * mesh ^ 2 / 2 + bound * mesh ^ 2 / 2 :=
      add_le_add hforward' hbackward'
    _ = bound * mesh ^ 2 := by
      ring

/-- A global third-derivative bound gives a quadratic centered first-difference error. -/
theorem firstDifferenceError_le_of_thirdDeriv_bound
    (f : ℝ → ℝ) (bound : ℝ)
    (hf : ContDiff ℝ 3 f) (hbound_nonnegative : 0 ≤ bound)
    (hbound : ∀ x, |iteratedDeriv 3 f x| ≤ bound)
    (center mesh : ℝ) (hmesh : mesh ≠ 0) :
    firstDifferenceError f center mesh ≤ bound * mesh ^ 2 := by
  let forwardRemainder := f (center + mesh) -
    (f center + deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2)
  let backwardRemainder := f (center - mesh) -
    (f center - deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2)
  have hforwardRaw := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 2 bound hf hbound_nonnegative hbound center mesh
  have hbackwardRaw := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 2 bound hf hbound_nonnegative hbound center (-mesh)
  rw [taylorWithinEval_two] at hforwardRaw hbackwardRaw
  norm_num at hforwardRaw hbackwardRaw
  have hforward : |forwardRemainder| ≤ bound * |mesh| ^ 3 / 6 := by
    simpa only [forwardRemainder] using hforwardRaw
  have hbackward : |backwardRemainder| ≤ bound * |mesh| ^ 3 / 6 := by
    simpa only [backwardRemainder, sub_eq_add_neg, neg_mul, abs_neg, neg_sq] using
      hbackwardRaw
  have hidentity :
      centralFirstDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
          deriv f center = (forwardRemainder - backwardRemainder) / (2 * mesh) := by
    unfold centralFirstDifference forwardRemainder backwardRemainder
    field_simp
    ring
  have habsMesh : 0 < |mesh| := abs_pos.mpr hmesh
  rw [firstDifferenceError, hidentity, abs_div, abs_mul]
  norm_num
  calc
    |forwardRemainder - backwardRemainder| / (2 * |mesh|) ≤
        (|forwardRemainder| + |backwardRemainder|) / (2 * |mesh|) := by
      exact div_le_div_of_nonneg_right
        (by simpa [sub_eq_add_neg] using abs_add_le forwardRemainder (-backwardRemainder))
        (by positivity)
    _ ≤ (bound * |mesh| ^ 3 / 6 + bound * |mesh| ^ 3 / 6) /
        (2 * |mesh|) := by
      exact div_le_div_of_nonneg_right (add_le_add hforward hbackward) (by positivity)
    _ = bound * mesh ^ 2 / 6 := by
      rw [← sq_abs mesh]
      field_simp
      ring
    _ ≤ bound * mesh ^ 2 := by
      have hproduct : 0 ≤ bound * mesh ^ 2 :=
        mul_nonneg hbound_nonnegative (sq_nonneg mesh)
      nlinarith

/-- A global fourth-derivative bound gives a quadratic centered second-difference error. -/
theorem secondDifferenceError_le_of_fourthDeriv_bound
    (f : ℝ → ℝ) (bound : ℝ)
    (hf : ContDiff ℝ 4 f) (hbound_nonnegative : 0 ≤ bound)
    (hbound : ∀ x, |iteratedDeriv 4 f x| ≤ bound)
    (center mesh : ℝ) (hmesh : mesh ≠ 0) :
    secondDifferenceError f center mesh ≤ bound * mesh ^ 2 := by
  let forwardRemainder := f (center + mesh) -
    (f center + deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2 +
      iteratedDeriv 3 f center * mesh ^ 3 / 6)
  let backwardRemainder := f (center - mesh) -
    (f center - deriv f center * mesh + iteratedDeriv 2 f center * mesh ^ 2 / 2 -
      iteratedDeriv 3 f center * mesh ^ 3 / 6)
  have hforwardRaw := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 3 bound hf hbound_nonnegative hbound center mesh
  have hbackwardRaw := abs_taylorRemainder_le_of_global_iteratedDeriv_bound
    f 3 bound hf hbound_nonnegative hbound center (-mesh)
  rw [taylorWithinEval_three] at hforwardRaw hbackwardRaw
  norm_num at hforwardRaw hbackwardRaw
  have hnegCube : (-mesh) ^ 3 = -(mesh ^ 3) := by ring
  rw [hnegCube] at hbackwardRaw
  have hforward : |forwardRemainder| ≤ bound * |mesh| ^ 4 / 24 := by
    simpa only [forwardRemainder] using hforwardRaw
  have hbackward : |backwardRemainder| ≤ bound * |mesh| ^ 4 / 24 := by
    unfold backwardRemainder
    convert hbackwardRaw using 1 <;> ring
  have hidentity :
      centralSecondDifference mesh (f center) (f (center + mesh)) (f (center - mesh)) -
          iteratedDeriv 2 f center =
        (forwardRemainder + backwardRemainder) / mesh ^ 2 := by
    unfold centralSecondDifference forwardRemainder backwardRemainder
    field_simp
    ring
  have habsMesh : 0 < |mesh| := abs_pos.mpr hmesh
  rw [secondDifferenceError, hidentity, abs_div, abs_pow]
  calc
    |forwardRemainder + backwardRemainder| / |mesh| ^ 2 ≤
        (|forwardRemainder| + |backwardRemainder|) / |mesh| ^ 2 := by
      exact div_le_div_of_nonneg_right (abs_add_le _ _) (by positivity)
    _ ≤ (bound * |mesh| ^ 4 / 24 + bound * |mesh| ^ 4 / 24) /
        |mesh| ^ 2 := by
      exact div_le_div_of_nonneg_right (add_le_add hforward hbackward) (by positivity)
    _ = bound * mesh ^ 2 / 12 := by
      rw [← sq_abs mesh]
      field_simp
      ring
    _ ≤ bound * mesh ^ 2 := by
      have hproduct : 0 ≤ bound * mesh ^ 2 :=
        mul_nonneg hbound_nonnegative (sq_nonneg mesh)
      nlinarith

/-! ## The concrete envelope constructor -/

/-- Version of the frequency-moment bound stated directly on the raw coordinate line. -/
theorem FiniteFourierPolynomial.abs_iteratedDeriv_coordinateLine_le
    (polynomial : FiniteFourierPolynomial Coordinate Mode)
    (n : ℕ) (configuration : Coordinate → ℝ) (i : Coordinate) (theta : ℝ) :
    |iteratedDeriv n
        (fun value ↦ polynomial (Function.update configuration i value)) theta| ≤
      polynomial.derivativeMoment n := by
  simpa only [coordinateSlice, FiniteFourierPolynomial.toPeriodicCoordinateFunction,
    PeriodicSmoothLift.toFun] using
    polynomial.abs_iteratedDeriv_coordinateSlice_at_le n configuration i theta

variable {EnergyMode ObservableMode : Type*}
  [Fintype EnergyMode] [Fintype ObservableMode]

/-- The explicit global Taylor envelope for a finite Fourier energy/observable pair.  Every
constant is a coefficient/frequency moment; every analytic field is proved from Taylor's theorem. -/
def finiteFourierUniformTaylorEnvelope
    (energyPolynomial : FiniteFourierPolynomial Coordinate EnergyMode)
    (observablePolynomial : FiniteFourierPolynomial Coordinate ObservableMode) :
    UniformTaylorEnvelope
      (energyPolynomial.toPeriodicCoordinateFunction 3)
      (observablePolynomial.toPeriodicCoordinateFunction 4) where
  energyIncrementConstant := energyPolynomial.derivativeMoment 1
  energySymmetricConstant := energyPolynomial.derivativeMoment 2
  energyFirstErrorConstant := energyPolynomial.derivativeMoment 3
  observableFirstErrorConstant := observablePolynomial.derivativeMoment 3
  observableSecondErrorConstant := observablePolynomial.derivativeMoment 4
  energyDerivativeConstant := energyPolynomial.derivativeMoment 1
  observableDerivativeConstant := observablePolynomial.derivativeMoment 1
  observableSecondDerivativeConstant := observablePolynomial.derivativeMoment 2
  energyIncrementConstant_nonnegative := energyPolynomial.derivativeMoment_nonnegative 1
  energySymmetricConstant_nonnegative := energyPolynomial.derivativeMoment_nonnegative 2
  energyFirstErrorConstant_nonnegative := energyPolynomial.derivativeMoment_nonnegative 3
  observableFirstErrorConstant_nonnegative := observablePolynomial.derivativeMoment_nonnegative 3
  observableSecondErrorConstant_nonnegative :=
    observablePolynomial.derivativeMoment_nonnegative 4
  energyDerivativeConstant_nonnegative := energyPolynomial.derivativeMoment_nonnegative 1
  observableDerivativeConstant_nonnegative := observablePolynomial.derivativeMoment_nonnegative 1
  observableSecondDerivativeConstant_nonnegative :=
    observablePolynomial.derivativeMoment_nonnegative 2
  energy_forward_increment_bound := by
    intro configuration i mesh
    let line := fun value ↦
      energyPolynomial (Function.update configuration i value)
    have hsmooth : ContDiff ℝ 1 line :=
      (energyPolynomial.coordinate_smooth 3 configuration i).of_le (by norm_num)
    have hderiv : ∀ value, |deriv line value| ≤ energyPolynomial.derivativeMoment 1 := by
      intro value
      simpa only [iteratedDeriv_one] using
        energyPolynomial.abs_iteratedDeriv_coordinateLine_le 1 configuration i value
    simpa only [forwardConfiguration, FiniteFourierPolynomial.coe_toPeriodicCoordinateFunction,
      line, Function.update_eq_self] using
      abs_increment_le_of_deriv_bound line (energyPolynomial.derivativeMoment 1)
        hsmooth (energyPolynomial.derivativeMoment_nonnegative 1) hderiv
        (configuration i) mesh
  energy_backward_increment_bound := by
    intro configuration i mesh
    let line := fun value ↦
      energyPolynomial (Function.update configuration i value)
    have hsmooth : ContDiff ℝ 1 line :=
      (energyPolynomial.coordinate_smooth 3 configuration i).of_le (by norm_num)
    have hderiv : ∀ value, |deriv line value| ≤ energyPolynomial.derivativeMoment 1 := by
      intro value
      simpa only [iteratedDeriv_one] using
        energyPolynomial.abs_iteratedDeriv_coordinateLine_le 1 configuration i value
    have h := abs_increment_le_of_deriv_bound line (energyPolynomial.derivativeMoment 1)
      hsmooth (energyPolynomial.derivativeMoment_nonnegative 1) hderiv
      (configuration i) (-mesh)
    simpa only [backwardConfiguration, FiniteFourierPolynomial.coe_toPeriodicCoordinateFunction,
      line, Function.update_eq_self, sub_eq_add_neg, abs_neg] using h
  energy_symmetric_increment_bound := by
    intro configuration i mesh
    let line := fun value ↦
      energyPolynomial (Function.update configuration i value)
    have hsmooth : ContDiff ℝ 2 line :=
      (energyPolynomial.coordinate_smooth 3 configuration i).of_le (by norm_num)
    have hsecond : ∀ value, |iteratedDeriv 2 line value| ≤
        energyPolynomial.derivativeMoment 2 := by
      intro value
      exact energyPolynomial.abs_iteratedDeriv_coordinateLine_le 2 configuration i value
    simpa only [forwardConfiguration, backwardConfiguration,
      FiniteFourierPolynomial.coe_toPeriodicCoordinateFunction, line, Function.update_eq_self]
      using abs_symmetric_increment_le_of_secondDeriv_bound line
        (energyPolynomial.derivativeMoment 2) hsmooth
        (energyPolynomial.derivativeMoment_nonnegative 2) hsecond (configuration i) mesh
  energy_first_difference_bound := by
    intro configuration i mesh hmesh
    let line := fun value ↦
      energyPolynomial (Function.update configuration i value)
    have hthird : ∀ value, |iteratedDeriv 3 line value| ≤
        energyPolynomial.derivativeMoment 3 := by
      intro value
      exact energyPolynomial.abs_iteratedDeriv_coordinateLine_le 3 configuration i value
    simpa only [coordinateSlice, FiniteFourierPolynomial.toPeriodicCoordinateFunction,
      PeriodicSmoothLift.toFun, line] using
      firstDifferenceError_le_of_thirdDeriv_bound line
        (energyPolynomial.derivativeMoment 3)
        (energyPolynomial.coordinate_smooth 3 configuration i)
        (energyPolynomial.derivativeMoment_nonnegative 3) hthird
        (configuration i) mesh hmesh
  observable_first_difference_bound := by
    intro configuration i mesh hmesh
    let line := fun value ↦
      observablePolynomial (Function.update configuration i value)
    have hthird : ∀ value, |iteratedDeriv 3 line value| ≤
        observablePolynomial.derivativeMoment 3 := by
      intro value
      exact observablePolynomial.abs_iteratedDeriv_coordinateLine_le 3 configuration i value
    simpa only [coordinateSlice, FiniteFourierPolynomial.toPeriodicCoordinateFunction,
      PeriodicSmoothLift.toFun, line] using
      firstDifferenceError_le_of_thirdDeriv_bound line
        (observablePolynomial.derivativeMoment 3)
        ((observablePolynomial.coordinate_smooth 4 configuration i).of_le (by norm_num))
        (observablePolynomial.derivativeMoment_nonnegative 3) hthird
        (configuration i) mesh hmesh
  observable_second_difference_bound := by
    intro configuration i mesh hmesh
    let line := fun value ↦
      observablePolynomial (Function.update configuration i value)
    have hfourth : ∀ value, |iteratedDeriv 4 line value| ≤
        observablePolynomial.derivativeMoment 4 := by
      intro value
      exact observablePolynomial.abs_iteratedDeriv_coordinateLine_le 4 configuration i value
    simpa only [coordinateSlice, FiniteFourierPolynomial.toPeriodicCoordinateFunction,
      PeriodicSmoothLift.toFun, line] using
      secondDifferenceError_le_of_fourthDeriv_bound line
        (observablePolynomial.derivativeMoment 4)
        (observablePolynomial.coordinate_smooth 4 configuration i)
        (observablePolynomial.derivativeMoment_nonnegative 4) hfourth
        (configuration i) mesh hmesh
  energy_derivative_bound := by
    intro configuration i
    simpa only [coordinateDerivative, coordinateSlice,
      FiniteFourierPolynomial.toPeriodicCoordinateFunction, PeriodicSmoothLift.toFun,
      iteratedDeriv_one] using
      energyPolynomial.abs_iteratedDeriv_coordinateLine_le 1 configuration i
        (configuration i)
  observable_derivative_bound := by
    intro configuration i
    simpa only [coordinateDerivative, coordinateSlice,
      FiniteFourierPolynomial.toPeriodicCoordinateFunction, PeriodicSmoothLift.toFun,
      iteratedDeriv_one] using
      observablePolynomial.abs_iteratedDeriv_coordinateLine_le 1 configuration i
        (configuration i)
  observable_second_derivative_bound := by
    intro configuration i
    simpa only [coordinateSecondDerivative, coordinateSlice,
      FiniteFourierPolynomial.toPeriodicCoordinateFunction, PeriodicSmoothLift.toFun] using
      observablePolynomial.abs_iteratedDeriv_coordinateLine_le 2 configuration i
        (configuration i)

/-! ## Specialized uniform generator consequences -/

/-- The explicit finite Fourier envelope gives the same configuration-uniform finite majorant as
the abstract theorem, now with no Taylor receipt left in the assumptions. -/
theorem finiteFourierGenerator_error_le_uniformMajorant
    (energyPolynomial : FiniteFourierPolynomial Coordinate EnergyMode)
    (observablePolynomial : FiniteFourierPolynomial Coordinate ObservableMode)
    (mobility beta : ℝ) (hbeta : beta ≠ 0) {mesh : ℝ} (hmesh : mesh ≠ 0)
    (hsmall : SmallThermalMesh
      (finiteFourierUniformTaylorEnvelope energyPolynomial observablePolynomial) beta mesh) :
    ∀ configuration : Coordinate → ℝ,
      |multivariateThermalGridGenerator mobility beta
          (energyPolynomial.toPeriodicCoordinateFunction 3)
          (observablePolynomial.toPeriodicCoordinateFunction 4) configuration mesh -
        multivariatePeriodicLangevinGenerator mobility beta
          (energyPolynomial.toPeriodicCoordinateFunction 3)
          (observablePolynomial.toPeriodicCoordinateFunction 4) configuration| ≤
      uniformFiniteGeneratorMajorant
        (finiteFourierUniformTaylorEnvelope energyPolynomial observablePolynomial)
        mobility beta mesh :=
  multivariateThermalGridGenerator_error_le_uniformMajorant
    (finiteFourierUniformTaylorEnvelope energyPolynomial observablePolynomial)
    mobility beta hbeta hmesh hsmall

/-- Uniform dyadic generator consistency for the concrete finite Fourier class.  The eventual
mesh cutoff precedes the quantifier over all torus configurations. -/
theorem finiteFourierGenerator_dyadic_eventually_uniform
    (energyPolynomial : FiniteFourierPolynomial Coordinate EnergyMode)
    (observablePolynomial : FiniteFourierPolynomial Coordinate ObservableMode)
    (mobility beta : ℝ) (hbeta : beta ≠ 0)
    {epsilon : ℝ} (hepsilon : 0 < epsilon) :
    ∀ᶠ level in atTop, ∀ configuration : Coordinate → ℝ,
      |multivariateThermalGridGenerator mobility beta
          (energyPolynomial.toPeriodicCoordinateFunction 3)
          (observablePolynomial.toPeriodicCoordinateFunction 4) configuration
          (dyadicPhaseMesh level) -
        multivariatePeriodicLangevinGenerator mobility beta
          (energyPolynomial.toPeriodicCoordinateFunction 3)
          (observablePolynomial.toPeriodicCoordinateFunction 4) configuration| < epsilon :=
  dyadic_eventually_all_configurationGenerator_errors_lt
    (finiteFourierUniformTaylorEnvelope energyPolynomial observablePolynomial)
    mobility beta hbeta hepsilon

/-! ## AddCircle Fourier algebra facts reused from Mathlib -/

/-- Mathlib's multivariate AddCircle Fourier algebra separates torus points.  Our integer
frequency vectors are the real `2*pi` lifts of this same monomial spectrum. -/
theorem addCircleFourierSubalgebra_separatesPoints :
    (UnitAddTorus.mFourierSubalgebra Coordinate).SeparatesPoints :=
  UnitAddTorus.mFourierSubalgebra_separatesPoints

/-- Mathlib's complex multivariate Fourier span is uniformly dense in continuous torus
functions.  This closes the ambient Fourier density fact, not graph-norm generator stability for the
real lifted class. -/
theorem addCircleFourierSpan_dense :
    (Submodule.span ℂ (Set.range (UnitAddTorus.mFourier (d := Coordinate)))).topologicalClosure =
      ⊤ :=
  UnitAddTorus.span_mFourier_closure_eq_top

def node_finiteFourierTaylorEnvelope : NodeMeta :=
  { decl := ``finiteFourierGenerator_dyadic_eventually_uniform
    rung := 0
    kind := .proven
    root := .mathematics
    title := "FINITE FOURIER TAYLOR ENVELOPE: explicit coefficient/frequency moments yield configuration-uniform dyadic generator consistency"
    paper := "Concrete finite trigonometric class for the seam-safe thermal torus generator" }

/-- Exact scope boundary after constructing the concrete Fourier envelope. -/
def finiteFourierTaylorEnvelopeScope : String :=
  "finite multivariate real Fourier polynomials; exact integer 2*pi periodicity; explicit derivative moments; global Taylor remainder bounds; constructed UniformTaylorEnvelope; configuration-uniform dyadic generator consistency; Mathlib AddCircle Fourier separation and density reused; no process, semigroup, invariant-measure, or thermodynamic-limit claim"

/-- The downstream algebraic closure is now supplied by `FiniteFourierGeneratorAlgebra`; the
graph-topology approximation step remains separate from ambient Fourier density. -/
def finiteFourierGeneratorAlgebraRemainingObligation : String :=
  "FiniteFourierGeneratorAlgebra proves real-lift separation and the explicit Kuramoto-energy representation; it proves all-real totalized-operator stability, a beta != 0 analytic grid limit, and a mobility > 0, beta > 0 actual sparse-chain limit; still prove graph-norm approximation of both observables and generator images before using tightness, martingale identification, and uniqueness to derive path-law convergence"

end

end FiniteFourierTaylorEnvelope

end Foundation.Rung0
