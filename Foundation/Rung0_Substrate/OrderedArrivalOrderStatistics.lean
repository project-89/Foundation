/-
Rung 0 — analytic order-statistics fibers for the ordered clock shadow.

This file continues `OrderedArrivalFiniteShadow` at its one honest remaining
seam: exponential arrivals conditional on their renewal count must be
identified with the stable sort of iid uniform labels.  The first section
closes the complete one-arrival law by cancelling the exponential density
against the survival factor in the measure-valued renewal recurrence.

No conditional-order-statistics statement is installed as record data, and
no process-level conclusion is drawn.
-/
import Foundation.Rung0_Substrate.OrderedArrivalFiniteShadow
import Mathlib.MeasureTheory.Measure.WithDensity

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped ENNReal NNReal ProbabilityTheory

namespace OrderedArrivalOrderStatistics

open ClockedOscillatorIncrementBound
open InfiniteClockedFiniteShadow
open InfiniteClockedMarkovProcess
open OrderedArrivalFiniteShadow
open TimedFiniteWordLaw

noncomputable section

/-! ## The one-coordinate Lebesgue carrier -/

/-- The measurable identification of a real time with a one-coordinate time
tuple. -/
def oneTime (time : ℝ) : Fin 1 → ℝ := fun _ ↦ time

theorem measurable_oneTime : Measurable oneTime := by
  exact measurable_pi_lambda _ fun _ ↦ measurable_id

@[simp]
theorem oneTime_apply (time : ℝ) (i : Fin 1) : oneTime time i = time := rfl

theorem monotone_fin_one (times : Fin 1 → ℝ) : Monotone times := by
  intro i j _hij
  have hi : i = 0 := Fin.eq_zero i
  have hj : j = 0 := Fin.eq_zero j
  simpa [hi, hj]

@[simp]
theorem sortedTimes_fin_one (times : Fin 1 → ℝ) :
    sortedTimes times = times := by
  unfold sortedTimes
  rw [(Tuple.sort_eq_refl_iff_monotone).2 (monotone_fin_one times)]
  rfl

@[simp]
theorem prependShift_zero (first : ℝ) (tail : Fin 0 → ℝ) :
    prependShift first tail = oneTime first := by
  funext i
  exact Fin.cases rfl (fun j ↦ j.elim0) i

/-- The one-fold product law is the pushforward of its single coordinate
law under `oneTime`. -/
theorem fixedCountTimeLaw_one_eq_map_oneTime (duration : ℝ≥0) :
    fixedCountTimeLaw duration 1 =
      Measure.map oneTime (intervalTimeLaw duration) := by
  let e : (Fin 1 → ℝ) ≃ᵐ ℝ := MeasurableEquiv.piUnique (fun _ : Fin 1 ↦ ℝ)
  have hmap : Measure.map e (fixedCountTimeLaw duration 1) =
      intervalTimeLaw duration := by
    simpa [fixedCountTimeLaw, e] using
      (measurePreserving_piUnique
        (fun _ : Fin 1 ↦ intervalTimeLaw duration)).map_eq
  have hinverse := (e.map_apply_eq_iff_map_symm_apply_eq).mp hmap
  convert hinverse using 1

theorem map_sortedTimes_fixedCountTimeLaw_one (duration : ℝ≥0) :
    Measure.map sortedTimes (fixedCountTimeLaw duration 1) =
      Measure.map oneTime (intervalTimeLaw duration) := by
  rw [show (sortedTimes : (Fin 1 → ℝ) → Fin 1 → ℝ) = id by
    funext times
    exact sortedTimes_fin_one times]
  rw [Measure.map_id, fixedCountTimeLaw_one_eq_map_oneTime]

/-! ## Exponential density cancellation -/

theorem exponentialPDF_mul_survival
    (frequency time first : ℝ) (hfrequency : 0 < frequency)
    (hfirst : 0 ≤ first) :
    exponentialPDF frequency first *
        ENNReal.ofReal (Real.exp (-(frequency * (time - first)))) =
      ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) := by
  rw [exponentialPDF_of_nonneg hfirst]
  rw [← ENNReal.ofReal_mul (mul_nonneg hfrequency.le (Real.exp_pos _).le)]
  congr 1
  calc
    frequency * Real.exp (-(frequency * first)) *
        Real.exp (-(frequency * (time - first))) =
      frequency * (Real.exp (-(frequency * first)) *
        Real.exp (-(frequency * (time - first)))) := by ring
    _ = frequency * Real.exp
        (-(frequency * first) + -(frequency * (time - first))) := by
      rw [Real.exp_add]
    _ = frequency * Real.exp (-(frequency * time)) := by ring

/-- On a measurable subset of `(0,T]`, the exponential density of the first
wait cancels exactly against survival for the remaining horizon. -/
theorem expMeasure_setLIntegral_survival
    (frequency time : ℝ) (hfrequency : 0 < frequency)
    {event : Set ℝ} (hevent : MeasurableSet event)
    (hsubset : event ⊆ Set.Ioc 0 time) :
    (∫⁻ first in event,
        ENNReal.ofReal (Real.exp (-(frequency * (time - first))))
        ∂(expMeasure frequency)) =
      ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) *
        volume event := by
  have hpdf : Measurable (exponentialPDF frequency) :=
    (measurable_exponentialPDFReal frequency).ennreal_ofReal
  have hsurvival : Measurable (fun first : ℝ ↦
      ENNReal.ofReal (Real.exp (-(frequency * (time - first))))) := by
    fun_prop
  change (∫⁻ first in event,
      ENNReal.ofReal (Real.exp (-(frequency * (time - first))))
      ∂(volume.withDensity (exponentialPDF frequency))) = _
  rw [setLIntegral_withDensity_eq_setLIntegral_mul volume hpdf hsurvival hevent]
  calc
    (∫⁻ first in event,
        (exponentialPDF frequency * fun first ↦
          ENNReal.ofReal (Real.exp (-(frequency * (time - first))))) first
        ∂volume) =
        ∫⁻ _first in event,
          ENNReal.ofReal (frequency * Real.exp (-(frequency * time)))
          ∂volume := by
      apply setLIntegral_congr_fun hevent
      intro first hfirst
      exact exponentialPDF_mul_survival frequency time first hfrequency
        (hsubset hfirst).1.le
    _ = ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) *
        volume event := setLIntegral_const event _

/-! ## Exact one-arrival renewal fiber -/

/-- Common subprobability measure for one ordered event: constant Lebesgue
density on `(0,T]`, transported to the one-coordinate tuple. -/
noncomputable def oneArrivalLebesgueMeasure (frequency time : ℝ) :
    Measure (Fin 1 → ℝ) :=
  ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) •
    Measure.map oneTime (volume.restrict (Set.Ioc 0 time))

theorem renewalOrderedTimeMeasure_one
    (frequency time : ℝ) (hfrequency : 0 < frequency) (htime : 0 ≤ time) :
    renewalOrderedTimeMeasure frequency hfrequency time 1 =
      oneArrivalLebesgueMeasure frequency time := by
  apply Measure.ext
  intro target htarget
  change renewalOrderedTimeMeasure frequency hfrequency time (0 + 1) target = _
  rw [renewalOrderedTimeMeasure_succ_apply frequency hfrequency time 0 htarget]
  let event : Set ℝ :=
    Set.Ioc 0 time ∩ oneTime ⁻¹' target
  have hevent : MeasurableSet event :=
    measurableSet_Ioc.inter (htarget.preimage measurable_oneTime)
  have hsubset : event ⊆ Set.Ioc 0 time := inter_subset_left
  calc
    (∫⁻ first, if first ∈ Set.Ioc 0 time then
        renewalOrderedTimeMeasure frequency hfrequency (time - first) 0
          (prependShift first ⁻¹' target) else 0 ∂(expMeasure frequency)) =
        ∫⁻ first in event,
          ENNReal.ofReal (Real.exp (-(frequency * (time - first))))
          ∂(expMeasure frequency) := by
      rw [← lintegral_indicator hevent]
      apply lintegral_congr
      intro first
      by_cases hfirst : first ∈ Set.Ioc 0 time
      · have hremaining : 0 ≤ time - first := sub_nonneg.mpr hfirst.2
        rw [if_pos hfirst,
          renewalOrderedTimeMeasure_zero frequency hfrequency
            (time - first) hremaining]
        by_cases htarget_first : oneTime first ∈ target
        · have hpreimage : (fun i : Fin 0 ↦ i.elim0) ∈
              prependShift first ⁻¹' target := by
            simpa using htarget_first
          simp [event, hfirst, htarget_first, hpreimage]
        · have hpreimage : (fun i : Fin 0 ↦ i.elim0) ∉
              prependShift first ⁻¹' target := by
            simpa using htarget_first
          simp [event, hfirst, htarget_first, hpreimage]
      · have hnot_event : first ∉ event := fun h ↦ hfirst h.1
        simp [hfirst, hnot_event]
    _ = ENNReal.ofReal (frequency * Real.exp (-(frequency * time))) *
        volume event :=
      expMeasure_setLIntegral_survival frequency time hfrequency hevent hsubset
    _ = oneArrivalLebesgueMeasure frequency time target := by
      rw [oneArrivalLebesgueMeasure, Measure.smul_apply, smul_eq_mul,
        Measure.map_apply measurable_oneTime htarget,
        Measure.restrict_apply (htarget.preimage measurable_oneTime)]
      congr 1
      exact congrArg volume (inter_comm _ _)

/-! ## The sorted-uniform one-arrival fiber -/

theorem poissonWeightedSortedTimeMeasure_one
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration) :
    poissonWeightedSortedTimeMeasure frequency duration 1 =
      oneArrivalLebesgueMeasure (frequency : ℝ) (duration : ℝ) := by
  rw [poissonWeightedSortedTimeMeasure,
    map_sortedTimes_fixedCountTimeLaw_one]
  apply Measure.ext
  intro target htarget
  rw [Measure.smul_apply, smul_eq_mul,
    Measure.map_apply measurable_oneTime htarget]
  rw [intervalTimeLaw, if_pos hduration,
    ProbabilityTheory.cond_apply' (htarget.preimage measurable_oneTime)]
  rw [oneArrivalLebesgueMeasure, Measure.smul_apply, smul_eq_mul,
    Measure.map_apply measurable_oneTime htarget,
    Measure.restrict_apply (htarget.preimage measurable_oneTime)]
  rw [poissonClockCountLaw, poissonClockParameter,
    poissonMeasure_singleton, Real.volume_Ioc]
  simp only [Nat.factorial_one, Nat.cast_one, div_one, pow_one, NNReal.coe_mul]
  have hduration_real : 0 < (duration : ℝ) := NNReal.coe_pos.mpr hduration
  have hweight_nonneg :
      0 ≤ Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
        ((frequency : ℝ) * (duration : ℝ)) :=
    mul_nonneg (Real.exp_pos _).le
      (mul_nonneg (NNReal.coe_nonneg frequency) hduration_real.le)
  have hcoefficient :
      ENNReal.ofReal
          (Real.exp (-((frequency : ℝ) * (duration : ℝ))) *
            ((frequency : ℝ) * (duration : ℝ))) *
          (ENNReal.ofReal (duration : ℝ))⁻¹ =
        ENNReal.ofReal
          ((frequency : ℝ) *
            Real.exp (-((frequency : ℝ) * (duration : ℝ)))) := by
    rw [← ENNReal.ofReal_inv_of_pos hduration_real,
      ← ENNReal.ofReal_mul hweight_nonneg]
    congr 1
    field_simp
  simp only [sub_zero]
  rw [← mul_assoc, hcoefficient]
  congr 1
  exact congrArg volume (inter_comm _ _)

/-- The conditional order-statistics identity is completely closed at count
one, for both positive and zero horizons. -/
theorem conditionalOrderStatisticsIdentity_one
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) :
    renewalOrderedTimeMeasure (frequency : ℝ)
        (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) 1 =
      poissonWeightedSortedTimeMeasure frequency duration 1 := by
  by_cases hduration : 0 < duration
  · rw [renewalOrderedTimeMeasure_one _ _ _ (NNReal.coe_nonneg duration),
      poissonWeightedSortedTimeMeasure_one frequency duration hfrequency hduration]
  · have hduration_zero : duration = 0 := nonpos_iff_eq_zero.mp (not_lt.mp hduration)
    subst duration
    rw [renewalOrderedTimeMeasure_one _ _ _ (by norm_num)]
    simp [oneArrivalLebesgueMeasure, poissonWeightedSortedTimeMeasure,
      poissonClockCountLaw, poissonClockParameter, poissonMeasure_singleton]

/-! ## Exact higher-count reduction -/

/-- The nonnegative remainder of a horizon after exposing a candidate first
arrival.  On the integration chamber `(0,T]`, this is definitionally the
ordinary difference `T - first`. -/
def remainingDuration (duration : ℝ≥0) (first : ℝ) : ℝ≥0 :=
  ⟨max ((duration : ℝ) - first) 0, le_max_right _ _⟩

@[simp]
theorem coe_remainingDuration_of_le (duration : ℝ≥0) (first : ℝ)
    (hfirst : first ≤ duration) :
    (remainingDuration duration first : ℝ) = (duration : ℝ) - first := by
  change max ((duration : ℝ) - first) 0 = (duration : ℝ) - first
  exact max_eq_left (sub_nonneg.mpr hfirst)

/-- The exact analytic equation still required beyond one arrival.  It is a
concrete equality of sorted-iid measures with the exponential renewal
kernel, quantified only for a genuinely nonempty tail.  Thus it neither
stores the desired order-statistics conclusion nor mentions Markov states.

Proving this equation is precisely the finite-dimensional
simplex/order-statistics calculation: choose the first ordered point and
translate the remaining sorted tuple. -/
def HigherOrderSortedUniformRenewalEquation
    (frequency : ℝ≥0) (hfrequency : 0 < frequency) : Prop :=
  ∀ (duration : ℝ≥0) (steps : ℕ), 0 < steps →
    ∀ (target : Set (Fin (steps + 1) → ℝ)), MeasurableSet target →
      poissonWeightedSortedTimeMeasure frequency duration (steps + 1) target =
        ∫⁻ first, if first ∈ Set.Ioc 0 (duration : ℝ) then
            poissonWeightedSortedTimeMeasure frequency
              (remainingDuration duration first) steps
              (prependShift first ⁻¹' target)
          else 0 ∂(expMeasure (frequency : ℝ))

/-- Zero and one arrivals plus the explicit higher-order sorted-uniform
renewal equation imply the complete conditional order-statistics identity.
This induction is the exact correction boundary: after this theorem, no
probabilistic or process-theoretic seam remains—only the stated finite-volume
simplex equation. -/
theorem conditionalOrderStatisticsIdentity_of_higherOrderRenewal
    (frequency : ℝ≥0) (hfrequency : 0 < frequency)
    (hrecurrence :
      HigherOrderSortedUniformRenewalEquation frequency hfrequency) :
    ∀ duration : ℝ≥0,
      ConditionalOrderStatisticsIdentity frequency duration hfrequency := by
  intro duration
  unfold ConditionalOrderStatisticsIdentity
  intro steps
  induction steps generalizing duration with
  | zero =>
      exact conditionalOrderStatisticsIdentity_zero frequency duration hfrequency
  | succ steps ih =>
      by_cases hsteps : steps = 0
      · subst steps
        exact conditionalOrderStatisticsIdentity_one frequency duration hfrequency
      · apply Measure.ext
        intro target htarget
        rw [renewalOrderedTimeMeasure_succ_apply
          (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)
          (duration : ℝ) steps htarget,
          hrecurrence duration steps (Nat.pos_of_ne_zero hsteps) target htarget]
        apply lintegral_congr
        intro first
        by_cases hfirst : first ∈ Set.Ioc 0 (duration : ℝ)
        · simp only [if_pos hfirst]
          rw [← coe_remainingDuration_of_le duration first hfirst.2,
            ih (remainingDuration duration first)]
        · simp [hfirst]

def orderedArrivalOrderStatisticsScope : String :=
  "exact one-arrival conditional order-statistics identity, derived from the measure-valued renewal recurrence by exponential-density/survival cancellation and matched to the sorted iid interval law; the all-count theorem is reduced by induction to the explicit higher-order sorted-uniform renewal equation, i.e. the remaining finite-dimensional simplex/order-statistics calculation; no process-level conclusion"

end

end OrderedArrivalOrderStatistics

end Foundation.Rung0
