/-
Rung 0 — physical-time occupation for the Poisson-clocked finite word law.

This module replaces the random-count skeleton compensator by the actual
Lebesgue occupation of the rate generator along `TimedFiniteWordLaw.stateAt`.
The load-bearing clock calculation is the integral of every Bernstein basis
polynomial.  It is recorded first, independently of the Markov chain, because
it is exactly the all-count order-statistic coefficient needed by the physical
occupation law.

No conditional martingale, stopping-time theorem, cadlag realization, or
process-convergence statement is made here.
-/
import Foundation.Rung0_Substrate.TimedFiniteWordLawFinalProjectivity
import Foundation.Rung0_Substrate.PoissonClockedDynkinLaw
import Mathlib.Probability.Distributions.Beta
import Mathlib.Probability.Kernel.Composition.IntegralCompProd

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace PhysicalTimeDynkinLaw

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open DyadicKuramotoGeneratorDynkinBinding
open FiniteGridDynkinMartingale
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open PoissonClockedDynkinLaw
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open TimedFiniteWordLaw
open TimedFiniteWordLawFullProjectivity
open TimedFiniteWordLawFinalProjectivity
open TimedFiniteWordLawProjectivity
open TimedFiniteWordRestriction

noncomputable section

/-! ## The clock-only Bernstein coefficient -/

/-- The beta integral at positive natural parameters, in elementary real
factorial form. -/
theorem integral_pow_mul_one_sub_pow (left right : ℕ) :
    (∫ x : ℝ in (0 : ℝ)..1, x ^ left * (1 - x) ^ right) =
      (left.factorial : ℝ) * right.factorial /
        (left + right + 1).factorial := by
  have hbeta := beta_eq_betaIntegralReal
    (left + 1 : ℝ) (right + 1 : ℝ) (by positivity) (by positivity)
  rw [beta] at hbeta
  push_cast at hbeta
  rw [Real.Gamma_nat_eq_factorial left,
    Real.Gamma_nat_eq_factorial right] at hbeta
  have hsum : (left : ℝ) + 1 + ((right : ℝ) + 1) =
      ((left + right + 1 : ℕ) : ℝ) + 1 := by
    push_cast
    ring
  rw [hsum, Real.Gamma_nat_eq_factorial (left + right + 1)] at hbeta
  rw [Complex.betaIntegral] at hbeta
  have hintegrand :
      (fun x : ℝ =>
        ((x : ℂ) ^ ((left : ℂ) + 1 - 1)) *
          (1 - (x : ℂ)) ^ ((right : ℂ) + 1 - 1)) =
      fun x : ℝ => ((x ^ left * (1 - x) ^ right : ℝ) : ℂ) := by
    funext x
    push_cast
    rw [add_sub_cancel_right, add_sub_cancel_right,
      Complex.cpow_natCast, Complex.cpow_natCast]
  rw [hintegrand, intervalIntegral.integral_ofReal] at hbeta
  simp only [Complex.ofReal_re] at hbeta
  simpa using hbeta.symm

/-- Every Bernstein basis polynomial of degree `steps` has the same integral,
namely `1 / (steps + 1)`.  This is the exact mean-spacing coefficient for the
order statistics of any number of iid uniform clock labels. -/
theorem integral_bernsteinBasis (steps survivors : ℕ)
    (hsurvivors : survivors ≤ steps) :
    (∫ x : ℝ in (0 : ℝ)..1,
      (steps.choose survivors : ℝ) * x ^ survivors *
        (1 - x) ^ (steps - survivors)) =
      1 / (steps + 1 : ℝ) := by
  have hintegrand :
      (fun x : ℝ => (steps.choose survivors : ℝ) * x ^ survivors *
        (1 - x) ^ (steps - survivors)) =
      fun x : ℝ => (steps.choose survivors : ℝ) *
        (x ^ survivors * (1 - x) ^ (steps - survivors)) := by
    funext x
    ring
  rw [hintegrand, intervalIntegral.integral_const_mul,
    integral_pow_mul_one_sub_pow]
  rw [Nat.cast_choose ℝ hsurvivors]
  have hleft : (survivors.factorial : ℝ) ≠ 0 := by positivity
  have hright : ((steps - survivors).factorial : ℝ) ≠ 0 := by positivity
  have hsteps : ((steps + 1).factorial : ℝ) ≠ 0 := by positivity
  have hsum : survivors + (steps - survivors) + 1 = steps + 1 := by omega
  rw [hsum, Nat.factorial_succ]
  push_cast
  field_simp

/-- Scaling the unit-interval clock calculation to a positive physical
horizon. -/
theorem integral_scaledBernsteinBasis (duration : ℝ) (hduration : 0 < duration)
    (steps survivors : ℕ) (hsurvivors : survivors ≤ steps) :
    (∫ time : ℝ in (0 : ℝ)..duration,
      (steps.choose survivors : ℝ) * (time / duration) ^ survivors *
        (1 - time / duration) ^ (steps - survivors)) =
      duration / (steps + 1 : ℝ) := by
  let basis : ℝ → ℝ := fun x =>
    (steps.choose survivors : ℝ) * x ^ survivors *
      (1 - x) ^ (steps - survivors)
  have hscale := intervalIntegral.integral_comp_div
    (a := (0 : ℝ)) (b := duration) (c := duration) basis hduration.ne'
  have hunit := integral_bernsteinBasis steps survivors hsurvivors
  change (∫ time : ℝ in (0 : ℝ)..duration, basis (time / duration)) = _
  rw [hscale]
  simp only [zero_div, div_self hduration.ne']
  rw [hunit]
  simp only [smul_eq_mul]
  ring

/-! ## Joint chronological measurability on one count fiber -/

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-- The elapsed chronological prefix, retained as its naturally bounded
finite index. -/
def fixedElapsedIndex (word : ClockedFiniteWord State)
    (times : Fin word.1 → ℝ) (time : ℝ) : Fin (word.1 + 1) :=
  ⟨elapsedCount (insertTimes word times) time,
    Nat.lt_succ_of_le (elapsedCount_le (insertTimes word times) time)⟩

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
/-- Chronological evaluation is jointly measurable in all labeled times and
the queried physical time. -/
theorem measurable_fixedElapsedIndex (word : ClockedFiniteWord State) :
    Measurable (fun pair : (Fin word.1 → ℝ) × ℝ =>
      fixedElapsedIndex word pair.1 pair.2) := by
  let toIndex : ℕ → Fin (word.1 + 1) := fun n =>
    if h : n < word.1 + 1 then ⟨n, h⟩ else 0
  have htoIndex : Measurable toIndex := measurable_of_countable toIndex
  have helapsed : Measurable (fun pair : (Fin word.1 → ℝ) × ℝ =>
    ∑ i : Fin word.1, if pair.1 i ≤ pair.2 then 1 else 0)
      := by
    apply Finset.measurable_fun_sum
    intro i _hi
    exact Measurable.ite
      (measurableSet_le
        ((measurable_pi_apply i).comp measurable_fst) measurable_snd)
      measurable_const measurable_const
  have heq : (fun pair : (Fin word.1 → ℝ) × ℝ =>
      fixedElapsedIndex word pair.1 pair.2) =
      toIndex ∘ (fun pair : (Fin word.1 → ℝ) × ℝ =>
        ∑ i : Fin word.1, if pair.1 i ≤ pair.2 then 1 else 0) := by
    funext pair
    unfold fixedElapsedIndex elapsedCount insertTimes eventTimes
    simp only [Function.comp_apply, toIndex]
    split_ifs with hlt
    · rfl
    · exact (hlt (Nat.lt_succ_of_le
        (elapsedCount_le (insertTimes word pair.1) pair.2))).elim
  rw [heq]
  exact htoIndex.comp helapsed

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem fixedElapsedIndex_eq_card_filter (word : ClockedFiniteWord State)
    (times : Fin word.1 → ℝ) (time : ℝ) :
    (fixedElapsedIndex word times time : ℕ) =
      (Finset.univ.filter fun i : Fin word.1 => times i ≤ time).card := by
  change (∑ i : Fin word.1, if times i ≤ time then 1 else 0) = _
  rw [← Finset.sum_filter]
  simp

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_stateAt_insertTimes_joint (word : ClockedFiniteWord State) :
    Measurable (fun pair : (Fin word.1 → ℝ) × ℝ =>
      stateAt (insertTimes word pair.1) pair.2) := by
  have hindex := measurable_fixedElapsedIndex (State := State) word
  have hselect : Measurable (fun index : Fin (word.1 + 1) => word.2 index) :=
    measurable_of_finite _
  exact hselect.comp hindex

/-! ## The genuine fixed-word occupation observable -/

/-- Actual Lebesgue occupation of a state observable along the chronological
path encoded by one fixed skeleton and its iid physical-time labels. -/
def fixedWordOccupation (duration : ℝ) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) (times : Fin word.1 → ℝ) : ℝ :=
  ∫ time in Set.Ioc 0 duration,
    stateObservable (stateAt (insertTimes word times) time)

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem abs_stateObservable_le_mass (stateObservable : State → ℝ) (x : State) :
    |stateObservable x| ≤ observableAbsoluteMass stateObservable := by
  exact Finset.single_le_sum (fun y _hy => abs_nonneg (stateObservable y))
    (Finset.mem_univ x)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem stateAt_insertTimes_eq_fixedElapsedIndex (word : ClockedFiniteWord State)
    (times : Fin word.1 → ℝ) (time : ℝ) :
    stateAt (insertTimes word times) time =
      word.2 (fixedElapsedIndex word times time) := by
  rfl

/-- Boundedness of the finite state space makes the clock-time/state product
integrable before Fubini is invoked. -/
theorem integrable_fixedWordState_product (duration : ℝ)
    (stateObservable : State → ℝ) (word : ClockedFiniteWord State) :
    Integrable
      (fun pair : (Fin word.1 → ℝ) × ℝ =>
        stateObservable (stateAt (insertTimes word pair.1) pair.2))
      ((fixedCountTimeLaw ⟨max duration 0, le_max_right _ _⟩ word.1).prod
        (volume.restrict (Set.Ioc 0 duration))) := by
  letI : IsProbabilityMeasure
      (fixedCountTimeLaw ⟨max duration 0, le_max_right _ _⟩ word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure _ _
  have hmeas : Measurable
      (fun pair : (Fin word.1 → ℝ) × ℝ =>
        stateObservable (stateAt (insertTimes word pair.1) pair.2)) :=
    (measurable_of_finite stateObservable).comp
      (measurable_stateAt_insertTimes_joint word)
  apply Integrable.of_bound hmeas.aestronglyMeasurable
    (observableAbsoluteMass stateObservable)
  filter_upwards with pair
  simpa [Real.norm_eq_abs] using
    abs_stateObservable_le_mass stateObservable
      (stateAt (insertTimes word pair.1) pair.2)

/-- Fubini for the actual occupation, stated on a nonnegative horizon so the
time-fiber law is exactly the requested duration rather than its totalization. -/
theorem fixedWordOccupation_expectation_swap (duration : ℝ)
    (hduration : 0 ≤ duration) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) :
    (∫ times, fixedWordOccupation duration stateObservable word times
      ∂(fixedCountTimeLaw ⟨duration, hduration⟩ word.1)) =
      ∫ time in Set.Ioc 0 duration,
        (∫ times, stateObservable (stateAt (insertTimes word times) time)
          ∂(fixedCountTimeLaw ⟨duration, hduration⟩ word.1)) := by
  letI : IsProbabilityMeasure
      (fixedCountTimeLaw ⟨duration, hduration⟩ word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure _ _
  have hint := integrable_fixedWordState_product
    duration stateObservable word
  have hdurationEq : ⟨max duration 0, le_max_right duration 0⟩ =
      (⟨duration, hduration⟩ : ℝ≥0) := by
    apply NNReal.eq
    simp [max_eq_left hduration]
  rw [hdurationEq] at hint
  simpa [fixedWordOccupation] using
    (integral_integral_swap hint)

/-! ## Fixed-time survivor-count expectation -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSingletonClass State] in
theorem measurable_fixedElapsedIndex_at (word : ClockedFiniteWord State)
    (time : ℝ) :
    Measurable (fun times : Fin word.1 → ℝ =>
      fixedElapsedIndex word times time) :=
  (measurable_fixedElapsedIndex word).comp
    (measurable_id.prodMk measurable_const)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem fixedElapsedIndex_preimage_singleton
    (word : ClockedFiniteWord State) (time : ℝ≥0)
    (index : Fin (word.1 + 1)) :
    (fun times : Fin word.1 → ℝ => fixedElapsedIndex word times (time : ℝ)) ⁻¹'
        {index} =
      fixedCountSurvivorEvent time word.1 index := by
  ext times
  simp only [Set.mem_preimage, Set.mem_singleton_iff]
  rw [Fin.ext_iff, fixedElapsedIndex_eq_card_filter]
  rfl

omit [Fintype State] [Nonempty State] [DecidableEq State] in
/-- The bounded elapsed prefix under iid labels has the exact binomial atom
already proved by marked-clock thinning. -/
theorem fixedCountTimeLaw_map_fixedElapsedIndex_singleton
    (larger smaller : ℝ≥0) (word : ClockedFiniteWord State)
    (index : Fin (word.1 + 1)) :
    Measure.map
        (fun times : Fin word.1 → ℝ =>
          fixedElapsedIndex word times (smaller : ℝ))
        (fixedCountTimeLaw larger word.1) {index} =
      (word.1.choose index : ℝ≥0∞) *
        survivorMass larger smaller ^ (index : ℕ) *
        lateMass larger smaller ^ (word.1 - (index : ℕ)) := by
  rw [Measure.map_apply (measurable_fixedElapsedIndex_at word (smaller : ℝ))
    (MeasurableSet.singleton index)]
  have hpreimage := fixedElapsedIndex_preimage_singleton word smaller index
  rw [hpreimage]
  exact fixedCountTimeLaw_survivorEvent
    larger smaller word.1 index

omit [Nonempty State] [DecidableEq State] in
/-- At a fixed physical time, averaging the chronological state over all iid
labels is the finite binomial survivor-count mixture along the registered
skeleton prefix. -/
theorem fixedWord_stateAt_expectation
    (larger smaller : ℝ≥0) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) :
    (∫ times, stateObservable (stateAt (insertTimes word times) (smaller : ℝ))
      ∂(fixedCountTimeLaw larger word.1)) =
      ∑ index : Fin (word.1 + 1),
        ((word.1.choose index : ℝ≥0∞) *
          survivorMass larger smaller ^ (index : ℕ) *
          lateMass larger smaller ^ (word.1 - (index : ℕ))).toReal *
            stateObservable (word.2 index) := by
  let indexAt : (Fin word.1 → ℝ) → Fin (word.1 + 1) :=
    fun times => fixedElapsedIndex word times (smaller : ℝ)
  let onIndex : Fin (word.1 + 1) → ℝ :=
    fun index => stateObservable (word.2 index)
  have hindex : Measurable indexAt :=
    measurable_fixedElapsedIndex_at word (smaller : ℝ)
  have honIndex : Measurable onIndex := measurable_of_finite _
  letI : IsProbabilityMeasure (fixedCountTimeLaw larger word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure _ _
  letI : IsProbabilityMeasure
      (Measure.map indexAt (fixedCountTimeLaw larger word.1)) :=
    Measure.isProbabilityMeasure_map hindex.aemeasurable
  have hmap := MeasureTheory.integral_map
    (f := onIndex)
    hindex.aemeasurable honIndex.aestronglyMeasurable
    (μ := fixedCountTimeLaw larger word.1)
  have hintegrable : Integrable onIndex
      (Measure.map indexAt (fixedCountTimeLaw larger word.1)) :=
    Integrable.of_finite
  rw [integral_fintype hintegrable] at hmap
  simp only [measureReal_def] at hmap
  dsimp only [indexAt] at hmap
  simp_rw [fixedCountTimeLaw_map_fixedElapsedIndex_singleton
    larger smaller word] at hmap
  simpa [indexAt, onIndex, stateAt_insertTimes_eq_fixedElapsedIndex,
    smul_eq_mul] using hmap.symm

/-! ## Integrating the fixed-count clock fibers -/

/-- Real form of the early-label mass at a positive nested horizon. -/
theorem survivorMass_toReal_eq_div (larger smaller : ℝ≥0)
    (hsmaller : 0 < smaller) (hsmall : smaller ≤ larger) :
    (survivorMass larger smaller).toReal =
      (smaller : ℝ) / (larger : ℝ) := by
  rw [survivorMass_eq_ratio larger smaller hsmaller hsmall]
  simp only [ENNReal.toReal_mul, ENNReal.toReal_inv,
    ENNReal.coe_toReal]
  ring

/-- Real form of the late-label mass at nested horizons. -/
theorem lateMass_toReal_eq_one_sub_div (larger smaller : ℝ≥0)
    (hsmall : smaller ≤ larger) (hlarger : 0 < larger) :
    (lateMass larger smaller).toReal =
      1 - (smaller : ℝ) / (larger : ℝ) := by
  rw [lateMass_eq_ratio larger smaller hsmall hlarger]
  simp only [ENNReal.toReal_mul, ENNReal.toReal_inv,
    ENNReal.coe_toReal]
  rw [NNReal.coe_sub hsmall]
  have hlargerReal : (larger : ℝ) ≠ 0 := by exact_mod_cast hlarger.ne'
  field_simp

/-- The real fixed-count atom is exactly a Bernstein clock weight. -/
theorem fixedCount_clockAtom_toReal
    (larger smaller : ℝ≥0) (hsmaller : 0 < smaller)
    (hsmall : smaller ≤ larger) (steps : ℕ)
    (index : Fin (steps + 1)) :
    (((steps.choose index : ℝ≥0∞) *
        survivorMass larger smaller ^ (index : ℕ) *
        lateMass larger smaller ^ (steps - (index : ℕ))).toReal) =
      (steps.choose index : ℝ) *
        ((smaller : ℝ) / (larger : ℝ)) ^ (index : ℕ) *
        (1 - (smaller : ℝ) / (larger : ℝ)) ^
          (steps - (index : ℕ)) := by
  have hlarger : 0 < larger := hsmaller.trans_le hsmall
  rw [ENNReal.toReal_mul, ENNReal.toReal_mul,
    ENNReal.toReal_natCast, ENNReal.toReal_pow, ENNReal.toReal_pow,
    survivorMass_toReal_eq_div larger smaller hsmaller hsmall,
    lateMass_toReal_eq_one_sub_div larger smaller hsmall hlarger]

/-- Expected physical occupation for one registered skeleton at an arbitrary
positive horizon.  Every one of its `steps + 1` chronological states receives
the exact mean-spacing weight `T / (steps + 1)`. -/
theorem fixedWordOccupation_expectation (duration : ℝ≥0)
    (hduration : 0 < duration) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) :
    (∫ times, fixedWordOccupation (duration : ℝ) stateObservable word times
      ∂(fixedCountTimeLaw duration word.1)) =
      ((duration : ℝ) / (word.1 + 1 : ℝ)) *
        ∑ index : Fin (word.1 + 1), stateObservable (word.2 index) := by
  have hswap :
      (∫ times, fixedWordOccupation (duration : ℝ) stateObservable word times
        ∂(fixedCountTimeLaw duration word.1)) =
        ∫ time in Set.Ioc 0 (duration : ℝ),
          (∫ times, stateObservable (stateAt (insertTimes word times) time)
            ∂(fixedCountTimeLaw duration word.1)) := by
    have hdurationEq :
        (⟨(duration : ℝ), NNReal.coe_nonneg duration⟩ : ℝ≥0) = duration := by
      apply NNReal.eq
      rfl
    have hraw := fixedWordOccupation_expectation_swap
      (duration : ℝ) (NNReal.coe_nonneg duration) stateObservable word
    rw [hdurationEq] at hraw
    exact hraw
  rw [hswap]
  have hpoint : ∀ time ∈ Set.Ioc (0 : ℝ) (duration : ℝ),
      (∫ times, stateObservable (stateAt (insertTimes word times) time)
        ∂(fixedCountTimeLaw duration word.1)) =
        ∑ index : Fin (word.1 + 1),
          (word.1.choose index : ℝ) *
            (time / (duration : ℝ)) ^ (index : ℕ) *
            (1 - time / (duration : ℝ)) ^
              (word.1 - (index : ℕ)) *
            stateObservable (word.2 index) := by
    intro time htime
    let smaller : ℝ≥0 := ⟨time, htime.1.le⟩
    have hsmall : smaller ≤ duration := by
      exact_mod_cast htime.2
    rw [show time = (smaller : ℝ) by rfl]
    rw [fixedWord_stateAt_expectation duration smaller stateObservable word]
    apply Finset.sum_congr rfl
    intro index _hindex
    rw [fixedCount_clockAtom_toReal duration smaller
      (by exact_mod_cast htime.1) hsmall word.1 index]
  rw [setIntegral_congr_fun measurableSet_Ioc hpoint]
  rw [integral_finsetSum]
  · rw [Finset.mul_sum]
    apply Finset.sum_congr rfl
    intro index _hindex
    rw [MeasureTheory.integral_mul_const]
    rw [← intervalIntegral.integral_of_le (NNReal.coe_nonneg duration)]
    rw [integral_scaledBernsteinBasis (duration : ℝ)
      (by exact_mod_cast hduration) word.1 index (by omega)]
  · intro index _hindex
    exact (show Continuous (fun time : ℝ =>
      (word.1.choose index : ℝ) *
        (time / (duration : ℝ)) ^ (index : ℕ) *
        (1 - time / (duration : ℝ)) ^
          (word.1 - (index : ℕ))) by fun_prop).integrableOn_Ioc.mul_const _

/-! ## The random-word physical occupation -/

/-- Actual Lebesgue occupation on the full timed-word carrier.  Unlike the
transported skeleton compensator, this observable evaluates the chronological
state at every physical time in `(0,T]`. -/
def physicalOccupation (duration : ℝ) (stateObservable : State → ℝ)
    (timed : TimedFiniteWord State) : ℝ :=
  fixedWordOccupation duration stateObservable timed.1 timed.2

omit [Nonempty State] [DecidableEq State] in
/-- The occupation of one registered word is measurable in all of its iid
time labels. -/
theorem measurable_fixedWordOccupation (duration : ℝ)
    (stateObservable : State → ℝ) (word : ClockedFiniteWord State) :
    Measurable (fixedWordOccupation duration stateObservable word) := by
  change Measurable (fun times : Fin word.1 → ℝ =>
    ∫ time in Set.Ioc 0 duration,
      stateObservable (stateAt (insertTimes word times) time))
  have hintegrand : StronglyMeasurable
      (fun pair : (Fin word.1 → ℝ) × ℝ =>
        stateObservable (stateAt (insertTimes word pair.1) pair.2)) :=
    ((measurable_of_finite stateObservable).comp
      (measurable_stateAt_insertTimes_joint word)).stronglyMeasurable
  exact (hintegrand.integral_prod_right'
    (ν := volume.restrict (Set.Ioc 0 duration))).measurable

omit [Nonempty State] [DecidableEq State] in
/-- Physical occupation is measurable on the dependent timed-word sum. -/
theorem measurable_physicalOccupation (duration : ℝ)
    (stateObservable : State → ℝ) :
    Measurable (physicalOccupation duration stateObservable) := by
  intro target htarget
  rw [MeasurableSpace.measurableSet_iInf]
  intro word
  change MeasurableSet
    ((fixedWordOccupation duration stateObservable word) ⁻¹' target)
  exact measurable_fixedWordOccupation duration stateObservable word htarget

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- A finite state space gives a deterministic horizon-linear envelope for
every physical occupation, independently of the count and time labels. -/
theorem abs_fixedWordOccupation_le (duration : ℝ) (hduration : 0 ≤ duration)
    (stateObservable : State → ℝ) (word : ClockedFiniteWord State)
    (times : Fin word.1 → ℝ) :
    |fixedWordOccupation duration stateObservable word times| ≤
      duration * observableAbsoluteMass stateObservable := by
  have hmeasure : volume (Set.Ioc (0 : ℝ) duration) < ∞ := by
    rw [Real.volume_Ioc]
    exact ENNReal.ofReal_lt_top
  have hbound := norm_setIntegral_le_of_norm_le_const
    (μ := volume) (f := fun time : ℝ =>
      stateObservable (stateAt (insertTimes word times) time))
    hmeasure (fun time _htime => by
      simpa [Real.norm_eq_abs] using
        abs_stateObservable_le_mass stateObservable
          (stateAt (insertTimes word times) time))
  simpa [fixedWordOccupation, Real.norm_eq_abs, Real.volume_Ioc,
    ENNReal.toReal_ofReal, hduration, mul_comm] using hbound

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem abs_physicalOccupation_le (duration : ℝ) (hduration : 0 ≤ duration)
    (stateObservable : State → ℝ) (timed : TimedFiniteWord State) :
    |physicalOccupation duration stateObservable timed| ≤
      duration * observableAbsoluteMass stateObservable := by
  exact abs_fixedWordOccupation_le duration hduration stateObservable
    timed.1 timed.2

/-- The genuine random-word physical occupation is integrable before any
Poisson-count or Markov-path rearrangement is performed. -/
theorem integrable_physicalOccupation (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    Integrable (physicalOccupation (duration : ℝ) stateObservable)
      (timedFiniteWordMeasure frequency duration initial kernel) := by
  apply Integrable.of_bound
    (measurable_physicalOccupation (duration : ℝ) stateObservable).aestronglyMeasurable
    ((duration : ℝ) * observableAbsoluteMass stateObservable)
  filter_upwards with timed
  simpa [Real.norm_eq_abs] using
    (abs_physicalOccupation_le (duration : ℝ)
      (NNReal.coe_nonneg duration) stateObservable timed)

/-! ## Disintegration over the registered skeleton -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Bochner disintegration for a measure composed with a kernel.  Keeping this
generic identity separate prevents the dependent timed-word carrier from
forcing repeated reduction of the kernel composition implementation. -/
theorem integral_measure_kernel_comp
    {Source Target : Type*} [MeasurableSpace Source] [MeasurableSpace Target]
    (kernel : Kernel Source Target) (source : Measure Source)
    (observable : Target → ℝ)
    (hintegrable : Integrable observable (kernel ∘ₘ source)) :
    (∫ target, observable target ∂(kernel ∘ₘ source)) =
      ∫ sourcePoint, ∫ target, observable target ∂kernel sourcePoint
        ∂source := by
  rw [Measure.comp_eq_comp_const_apply]
  simpa only [Kernel.const_apply] using
    (Kernel.integral_comp
      (κ := Kernel.const Unit source) (η := kernel) (a := ())
      (f := observable) hintegrable)

/- The mean physical occupation after attaching the genuine iid time labels
is the mean-spacing average of all chronological states of the registered
skeleton.  This is an identity under the single timed law, not an informal
conditioning argument. -/
theorem physicalOccupation_expectation_eq_clockedAverage
    (frequency duration : ℝ≥0) (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    (∫ timed, physicalOccupation (duration : ℝ) stateObservable timed
      ∂(timedFiniteWordMeasure frequency duration initial kernel)) =
      ∫ word : ClockedFiniteWord State,
        ((duration : ℝ) / (word.1 + 1 : ℝ)) *
          ∑ index : Fin (word.1 + 1), stateObservable (word.2 index)
        ∂(clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  let wordMeasure : Measure (ClockedFiniteWord State) :=
    (clockedFiniteWordPMF frequency duration initial kernel).toMeasure
  let attachment : Kernel (ClockedFiniteWord State) (TimedFiniteWord State) :=
    attachTimesKernel duration
  have hintegrable : Integrable
      (physicalOccupation (duration : ℝ) stateObservable)
      (attachment ∘ₘ wordMeasure) := by
    simpa [attachment, wordMeasure, timedFiniteWordMeasure] using
      (integrable_physicalOccupation frequency duration initial kernel
        stateObservable)
  change (∫ timed, physicalOccupation (duration : ℝ) stateObservable timed
      ∂(attachment ∘ₘ wordMeasure)) = _
  rw [integral_measure_kernel_comp attachment wordMeasure
    (physicalOccupation (duration : ℝ) stateObservable) hintegrable]
  apply integral_congr_ae
  filter_upwards with word
  rw [show attachment word =
      (fixedCountTimeLaw duration word.1).map (insertTimes word) by
    simp [attachment]]
  rw [MeasureTheory.integral_map
    (measurable_insertTimes word).aemeasurable
    (measurable_physicalOccupation (duration : ℝ)
      stateObservable).aestronglyMeasurable]
  simpa [physicalOccupation, insertTimes] using
    (fixedWordOccupation_expectation duration hduration stateObservable word)

/-! ## The Poisson/Markov count shift -/

/-- Mean-spacing occupation of one random skeleton, before the physical-time
labels are attached. -/
def clockedMeanOccupation (duration : ℝ) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) : ℝ :=
  (duration / (word.1 + 1 : ℝ)) *
    ∑ index : Fin (word.1 + 1), stateObservable (word.2 index)

/-- The discrete pre-jump prefix sum in physical-rate units. -/
def clockedPrefixIntegral (frequency : ℝ) (stateObservable : State → ℝ)
    (word : ClockedFiniteWord State) : ℝ :=
  ∑ index : Fin word.1,
    stateObservable (word.2 index.castSucc) / frequency

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem abs_clockedMeanOccupation_le (duration : ℝ) (hduration : 0 ≤ duration)
    (stateObservable : State → ℝ) (word : ClockedFiniteWord State) :
    |clockedMeanOccupation duration stateObservable word| ≤
      duration * observableAbsoluteMass stateObservable := by
  have hsum :
      |∑ index : Fin (word.1 + 1), stateObservable (word.2 index)| ≤
        (word.1 + 1 : ℝ) * observableAbsoluteMass stateObservable := by
    calc
      |∑ index : Fin (word.1 + 1), stateObservable (word.2 index)| ≤
          ∑ index : Fin (word.1 + 1), |stateObservable (word.2 index)| :=
        Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ _index : Fin (word.1 + 1),
          observableAbsoluteMass stateObservable := by
        exact Finset.sum_le_sum fun index _hindex =>
          abs_stateObservable_le_mass stateObservable (word.2 index)
      _ = (word.1 + 1 : ℝ) * observableAbsoluteMass stateObservable := by
        simp
  have hden : (0 : ℝ) < (word.1 + 1 : ℝ) := by positivity
  have hfactor : 0 ≤ duration / (word.1 + 1 : ℝ) :=
    div_nonneg hduration hden.le
  unfold clockedMeanOccupation
  calc
    |duration / (word.1 + 1 : ℝ) *
        ∑ index : Fin (word.1 + 1), stateObservable (word.2 index)| =
        (duration / (word.1 + 1 : ℝ)) *
          |∑ index : Fin (word.1 + 1), stateObservable (word.2 index)| := by
      rw [abs_mul, abs_of_nonneg hfactor]
    _ ≤ (duration / (word.1 + 1 : ℝ)) *
        ((word.1 + 1 : ℝ) * observableAbsoluteMass stateObservable) :=
      mul_le_mul_of_nonneg_left hsum hfactor
    _ = duration * observableAbsoluteMass stateObservable := by
      field_simp

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem abs_clockedPrefixIntegral_le (frequency : ℝ) (hfrequency : 0 < frequency)
    (stateObservable : State → ℝ) (word : ClockedFiniteWord State) :
    |clockedPrefixIntegral frequency stateObservable word| ≤
      (word.1 : ℝ) *
        (observableAbsoluteMass stateObservable / frequency) := by
  have hterm (index : Fin word.1) :
      |stateObservable (word.2 index.castSucc) / frequency| ≤
        observableAbsoluteMass stateObservable / frequency := by
    rw [abs_div, abs_of_pos hfrequency]
    exact div_le_div_of_nonneg_right
      (abs_stateObservable_le_mass stateObservable (word.2 index.castSucc))
      hfrequency.le
  unfold clockedPrefixIntegral
  calc
    |∑ index : Fin word.1,
        stateObservable (word.2 index.castSucc) / frequency| ≤
        ∑ index : Fin word.1,
          |stateObservable (word.2 index.castSucc) / frequency| :=
      Finset.abs_sum_le_sum_abs _ _
    _ ≤ ∑ _index : Fin word.1,
        observableAbsoluteMass stateObservable / frequency := by
      exact Finset.sum_le_sum fun index _hindex => hterm index
    _ = (word.1 : ℝ) *
        (observableAbsoluteMass stateObservable / frequency) := by simp

/-- The genuine Poisson singleton masses obey the exact size-bias shift that
turns one mean spacing into one inverse-frequency pre-jump term. -/
theorem poissonClockCountLaw_real_succ_shift
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration) (steps : ℕ) :
    (poissonClockCountLaw frequency duration).real {steps} *
        ((duration : ℝ) / (steps + 1 : ℝ)) =
      (poissonClockCountLaw frequency duration).real {steps + 1} /
        (frequency : ℝ) := by
  unfold poissonClockCountLaw poissonClockParameter
  rw [poissonMeasure_real_singleton, poissonMeasure_real_singleton,
    pow_succ, Nat.factorial_succ]
  have hfrequencyReal : (frequency : ℝ) ≠ 0 := by
    exact_mod_cast hfrequency.ne'
  have hdurationReal : (duration : ℝ) ≠ 0 := by
    exact_mod_cast hduration.ne'
  push_cast
  field_simp [hfrequencyReal, hdurationReal]

omit [Nonempty State] [DecidableEq State] in
/-- Prefix projectivity of the normalized Markov path law, applied to the
whole chronological state sum. -/
theorem fixedStepPath_prefixSum_expectation_succ
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) (steps : ℕ) :
    (∑ path : FinitePath State (steps + 1),
        (fixedStepPathPMF initial kernel (steps + 1) path).toReal *
          ∑ index : Fin (steps + 1),
            stateObservable (path index.castSucc)) =
      ∑ path : FinitePath State steps,
        (fixedStepPathPMF initial kernel steps path).toReal *
          ∑ index : Fin (steps + 1), stateObservable (path index) := by
  let stateSum : FinitePath State steps → ℝ := fun path =>
    ∑ index : Fin (steps + 1), stateObservable (path index)
  have hmap := MeasureTheory.integral_map
    (f := stateSum)
    (measurable_finitePathPrefix (State := State) (Nat.le_succ steps)).aemeasurable
    Measurable.of_discrete.aestronglyMeasurable
    (μ := (fixedStepPathPMF initial kernel (steps + 1)).toMeasure)
  rw [fixedStepPathPMF_map_prefix initial kernel (Nat.le_succ steps)] at hmap
  rw [PMF.integral_eq_sum, PMF.integral_eq_sum] at hmap
  dsimp only [stateSum, finitePathPrefix] at hmap
  simp only [smul_eq_mul] at hmap
  convert hmap.symm using 1

/-- The mean-spacing skeleton observable is bounded and hence integrable under
the genuine random-count word law. -/
theorem integrable_clockedMeanOccupation
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    Integrable (clockedMeanOccupation (duration : ℝ) stateObservable)
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  apply Integrable.of_bound Measurable.of_discrete.aestronglyMeasurable
    ((duration : ℝ) * observableAbsoluteMass stateObservable)
  filter_upwards with word
  simpa [Real.norm_eq_abs] using
    (abs_clockedMeanOccupation_le (duration : ℝ)
      (NNReal.coe_nonneg duration) stateObservable word)

/-- The inverse-frequency pre-jump sum is integrable because it is bounded by
a constant times the genuine Poisson count, whose first moment was proved in
`ClockedOscillatorIncrementBound`. -/
theorem integrable_clockedPrefixIntegral
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    Integrable (clockedPrefixIntegral (frequency : ℝ) stateObservable)
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  let scale : ℝ := observableAbsoluteMass stateObservable / (frequency : ℝ)
  have hcount : Integrable (fun steps : ℕ => (steps : ℝ) * scale)
      (poissonClockCountLaw frequency duration) := by
    have hraw := (integrable_natCast_poissonMeasure
      (poissonClockParameter frequency duration)).mul_const scale
    simpa [poissonClockCountLaw] using hraw
  have hmap : Integrable (fun steps : ℕ => (steps : ℝ) * scale)
      (Measure.map ClockedFiniteWordLaw.count
        (clockedFiniteWordPMF frequency duration initial kernel).toMeasure) := by
    rw [clockedFiniteWordPMF_toMeasure_map_count]
    exact hcount
  have hwords : Integrable
      ((fun steps : ℕ => (steps : ℝ) * scale) ∘
        ClockedFiniteWordLaw.count)
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure :=
    hmap.comp_measurable Measurable.of_discrete
  refine hwords.mono' Measurable.of_discrete.aestronglyMeasurable ?_
  filter_upwards with word
  simpa [Real.norm_eq_abs, Function.comp_apply, ClockedFiniteWordLaw.count,
    scale] using
      (abs_clockedPrefixIntegral_le (frequency : ℝ)
        (by exact_mod_cast hfrequency) stateObservable word)

/-- One count-`q` mean-spacing fiber is exactly the count-`q+1` pre-jump
fiber.  The proof uses both the Poisson size-bias coefficient and honest
Markov-prefix projectivity. -/
theorem clocked_countFiber_mean_eq_prefix_succ
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) (steps : ℕ) :
    (∑ path : FinitePath State steps,
      (clockedFiniteWordPMF frequency duration initial kernel
        ⟨steps, path⟩).toReal *
          clockedMeanOccupation (duration : ℝ) stateObservable
            ⟨steps, path⟩) =
      ∑ path : FinitePath State (steps + 1),
        (clockedFiniteWordPMF frequency duration initial kernel
          ⟨steps + 1, path⟩).toReal *
            clockedPrefixIntegral (frequency : ℝ) stateObservable
              ⟨steps + 1, path⟩ := by
  let countWeight : ℕ → ℝ := fun count =>
    (poissonClockCountLaw frequency duration).real {count}
  let pathWeight : (count : ℕ) → FinitePath State count → ℝ :=
    fun count path => (fixedStepPathPMF initial kernel count path).toReal
  have hcount : countWeight steps *
      ((duration : ℝ) / (steps + 1 : ℝ)) =
      countWeight (steps + 1) / (frequency : ℝ) := by
    exact poissonClockCountLaw_real_succ_shift frequency duration
      hfrequency hduration steps
  have hpath :
      (∑ path : FinitePath State (steps + 1),
        pathWeight (steps + 1) path *
          ∑ index : Fin (steps + 1),
            stateObservable (path index.castSucc)) =
        ∑ path : FinitePath State steps,
          pathWeight steps path *
            ∑ index : Fin (steps + 1), stateObservable (path index) := by
    exact fixedStepPath_prefixSum_expectation_succ
      initial kernel stateObservable steps
  simp only [clockedFiniteWordPMF_apply, ENNReal.toReal_mul,
    poissonClockCountPMF_apply, clockedMeanOccupation,
    clockedPrefixIntegral]
  change (∑ path : FinitePath State steps,
      countWeight steps * pathWeight steps path *
        (((duration : ℝ) / (steps + 1 : ℝ)) *
          ∑ index : Fin (steps + 1), stateObservable (path index))) =
    ∑ path : FinitePath State (steps + 1),
      countWeight (steps + 1) * pathWeight (steps + 1) path *
        (∑ index : Fin (steps + 1),
          stateObservable (path index.castSucc) / (frequency : ℝ))
  calc
    (∑ path : FinitePath State steps,
        countWeight steps * pathWeight steps path *
          (((duration : ℝ) / (steps + 1 : ℝ)) *
            ∑ index : Fin (steps + 1), stateObservable (path index))) =
        (countWeight steps *
          ((duration : ℝ) / (steps + 1 : ℝ))) *
            ∑ path : FinitePath State steps,
              pathWeight steps path *
                ∑ index : Fin (steps + 1), stateObservable (path index) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro path _hpath
      ring
    _ = (countWeight (steps + 1) / (frequency : ℝ)) *
          ∑ path : FinitePath State steps,
            pathWeight steps path *
              ∑ index : Fin (steps + 1), stateObservable (path index) := by
      rw [hcount]
    _ = (countWeight (steps + 1) / (frequency : ℝ)) *
          ∑ path : FinitePath State (steps + 1),
            pathWeight (steps + 1) path *
              ∑ index : Fin (steps + 1),
                stateObservable (path index.castSucc) := by
      rw [hpath]
    _ = ∑ path : FinitePath State (steps + 1),
        countWeight (steps + 1) * pathWeight (steps + 1) path *
          (∑ index : Fin (steps + 1),
            stateObservable (path index.castSucc) / (frequency : ℝ)) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro path _hpath
      rw [← Finset.sum_div]
      ring

/-- Contribution of one Poisson count fiber to mean physical occupation. -/
def clockedMeanCountFiber (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) (steps : ℕ) : ℝ :=
  ∑ path : FinitePath State steps,
    (clockedFiniteWordPMF frequency duration initial kernel
      ⟨steps, path⟩).toReal *
        clockedMeanOccupation (duration : ℝ) stateObservable ⟨steps, path⟩

/-- Contribution of one Poisson count fiber to the inverse-frequency
pre-jump sum. -/
def clockedPrefixCountFiber (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) (steps : ℕ) : ℝ :=
  ∑ path : FinitePath State steps,
    (clockedFiniteWordPMF frequency duration initial kernel
      ⟨steps, path⟩).toReal *
        clockedPrefixIntegral (frequency : ℝ) stateObservable ⟨steps, path⟩

theorem clockedMeanCountFiber_eq_prefix_succ
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) (steps : ℕ) :
    clockedMeanCountFiber frequency duration initial kernel stateObservable steps =
      clockedPrefixCountFiber frequency duration initial kernel stateObservable
        (steps + 1) := by
  exact clocked_countFiber_mean_eq_prefix_succ frequency duration
    hfrequency hduration initial kernel stateObservable steps

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem clockedPrefixCountFiber_zero
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    clockedPrefixCountFiber frequency duration initial kernel stateObservable 0 = 0 := by
  simp [clockedPrefixCountFiber, clockedPrefixIntegral]

/-- Absolute summability of the pre-jump count fibers.  This is the analytic
license for removing the zero-count term and shifting the infinite Poisson
series. -/
theorem summable_clockedPrefixCountFiber
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    Summable (clockedPrefixCountFiber frequency duration initial kernel
      stateObservable) := by
  let scale : ℝ := observableAbsoluteMass stateObservable / (frequency : ℝ)
  have hscale : 0 ≤ scale := by
    exact div_nonneg (observableAbsoluteMass_nonnegative stateObservable)
      (NNReal.coe_nonneg frequency)
  have hbound (steps : ℕ) :
      |clockedPrefixCountFiber frequency duration initial kernel
          stateObservable steps| ≤
        (poissonClockCountLaw frequency duration).real {steps} *
          ((steps : ℝ) * scale) := by
    unfold clockedPrefixCountFiber
    calc
      |∑ path : FinitePath State steps,
          (clockedFiniteWordPMF frequency duration initial kernel
            ⟨steps, path⟩).toReal *
              clockedPrefixIntegral (frequency : ℝ) stateObservable
                ⟨steps, path⟩| ≤
          ∑ path : FinitePath State steps,
            |(clockedFiniteWordPMF frequency duration initial kernel
              ⟨steps, path⟩).toReal *
                clockedPrefixIntegral (frequency : ℝ) stateObservable
                  ⟨steps, path⟩| :=
        Finset.abs_sum_le_sum_abs _ _
      _ ≤ ∑ path : FinitePath State steps,
          (clockedFiniteWordPMF frequency duration initial kernel
            ⟨steps, path⟩).toReal * ((steps : ℝ) * scale) := by
        apply Finset.sum_le_sum
        intro path _hpath
        rw [abs_mul, abs_of_nonneg ENNReal.toReal_nonneg]
        exact mul_le_mul_of_nonneg_left
          (by simpa [scale] using
            (abs_clockedPrefixIntegral_le (frequency : ℝ)
              (by exact_mod_cast hfrequency) stateObservable
                (⟨steps, path⟩ : ClockedFiniteWord State)))
          ENNReal.toReal_nonneg
      _ = (poissonClockCountLaw frequency duration).real {steps} *
          ((steps : ℝ) * scale) := by
        simp only [clockedFiniteWordPMF_apply, ENNReal.toReal_mul,
          poissonClockCountPMF_apply]
        rw [← Finset.sum_mul, ← Finset.mul_sum,
          fixedStepPathPMF_real_total, mul_one]
        rfl
  have hpoisson : Summable (fun steps : ℕ =>
      (poissonClockCountLaw frequency duration).real {steps} *
        (steps : ℝ)) := by
    simpa [poissonClockCountLaw, poissonClockParameter,
      poissonMeasure_real_singleton, mul_comm, mul_left_comm, mul_assoc] using
      (poisson_mean_hasSum (poissonClockParameter frequency duration)).summable
  refine (hpoisson.mul_right scale).of_norm_bounded (fun steps => ?_)
  rw [Real.norm_eq_abs]
  simpa [mul_assoc] using hbound steps

/-- Mixing over every genuine Poisson count, physical mean occupation equals
the inverse-frequency pre-jump skeleton sum. -/
theorem clockedMeanOccupation_expectation_eq_prefixIntegral
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    (∫ word, clockedMeanOccupation (duration : ℝ) stateObservable word
      ∂(clockedFiniteWordPMF frequency duration initial kernel).toMeasure) =
      ∫ word, clockedPrefixIntegral (frequency : ℝ) stateObservable word
        ∂(clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  let wordPMF := clockedFiniteWordPMF frequency duration initial kernel
  have hmeanInt : Integrable
      (clockedMeanOccupation (duration : ℝ) stateObservable)
      wordPMF.toMeasure := by
    exact integrable_clockedMeanOccupation frequency duration initial kernel
      stateObservable
  have hprefixInt : Integrable
      (clockedPrefixIntegral (frequency : ℝ) stateObservable)
      wordPMF.toMeasure := by
    exact integrable_clockedPrefixIntegral frequency duration hfrequency
      initial kernel stateObservable
  have hmeanSummable : Summable (fun word : ClockedFiniteWord State =>
      (wordPMF word).toReal •
        clockedMeanOccupation (duration : ℝ) stateObservable word) := by
    have hcopy := hmeanInt
    rw [← Measure.sum_smul_dirac wordPMF.toMeasure] at hcopy
    apply Summable.of_norm
    simpa [PMF.toMeasure_apply_singleton, norm_smul, Real.norm_eq_abs,
      abs_of_nonneg] using hcopy.summable_of_dirac
  have hprefixSummable : Summable (fun word : ClockedFiniteWord State =>
      (wordPMF word).toReal •
        clockedPrefixIntegral (frequency : ℝ) stateObservable word) := by
    have hcopy := hprefixInt
    rw [← Measure.sum_smul_dirac wordPMF.toMeasure] at hcopy
    apply Summable.of_norm
    simpa [PMF.toMeasure_apply_singleton, norm_smul, Real.norm_eq_abs,
      abs_of_nonneg] using hcopy.summable_of_dirac
  rw [PMF.integral_eq_tsum wordPMF _ hmeanInt,
    PMF.integral_eq_tsum wordPMF _ hprefixInt]
  rw [hmeanSummable.tsum_sigma, hprefixSummable.tsum_sigma]
  simp only [smul_eq_mul, tsum_fintype]
  change (∑' steps : ℕ,
      clockedMeanCountFiber frequency duration initial kernel
        stateObservable steps) =
    ∑' steps : ℕ,
      clockedPrefixCountFiber frequency duration initial kernel
        stateObservable steps
  rw [show (fun steps : ℕ =>
      clockedMeanCountFiber frequency duration initial kernel
        stateObservable steps) =
      fun steps : ℕ =>
        clockedPrefixCountFiber frequency duration initial kernel
          stateObservable (steps + 1) by
    funext steps
    exact clockedMeanCountFiber_eq_prefix_succ frequency duration
      hfrequency hduration initial kernel stateObservable steps]
  have hsummable := summable_clockedPrefixCountFiber frequency duration
    hfrequency initial kernel stateObservable
  have hshift := hsummable.sum_add_tsum_nat_add 1
  simpa using hshift

/-! ## Physical occupation in generator units -/

/-- Disintegration and the exact Poisson/Markov size-bias shift together turn
the actual physical-time occupation into the inverse-frequency skeleton
prefix, in expectation under the same finite-horizon law. -/
theorem physicalOccupation_expectation_eq_prefixIntegral
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (stateObservable : State → ℝ) :
    (∫ timed, physicalOccupation (duration : ℝ) stateObservable timed
      ∂(timedFiniteWordMeasure frequency duration initial kernel)) =
      ∫ word, clockedPrefixIntegral (frequency : ℝ) stateObservable word
        ∂(clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  calc
    (∫ timed, physicalOccupation (duration : ℝ) stateObservable timed
      ∂(timedFiniteWordMeasure frequency duration initial kernel)) =
        ∫ word, clockedMeanOccupation (duration : ℝ) stateObservable word
          ∂(clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
      simpa [clockedMeanOccupation] using
        (physicalOccupation_expectation_eq_clockedAverage frequency duration
          hduration initial kernel stateObservable)
    _ = _ := clockedMeanOccupation_expectation_eq_prefixIntegral
      frequency duration hfrequency hduration initial kernel stateObservable

/-- For the continuous-time rate generator, the shifted prefix observable is
definitionally the compensator prefix used by the earlier random-count Dynkin
theorem. -/
theorem clockedPrefixIntegral_rateGenerator
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (word : ClockedFiniteWord State) :
    clockedPrefixIntegral clock.frequency (rateGenerator rates observable) word =
      ∑ index : Fin word.1,
        rateGenerator rates observable (word.2 index.castSucc) /
          clock.frequency := by
  rfl

/-- Endpoint increment carried by the registered Markov skeleton. -/
def clockedEndpointIncrement (observable : State → ℝ)
    (word : ClockedFiniteWord State) : ℝ :=
  observable (terminalState word.2) - observable (word.2 0)

/-- The same registered endpoint increment on a timed word. -/
def timedSkeletonEndpointIncrement (observable : State → ℝ)
    (timed : TimedFiniteWord State) : ℝ :=
  clockedEndpointIncrement observable (forgetTimes timed)

/-- The physical-occupation compensation with the registered skeleton
endpoints.  A separate support theorem below identifies these endpoints with
`stateAt 0` and `stateAt T` almost surely. -/
def physicalSkeletonRateCompensated (duration : ℝ)
    (rates : ReversibleSparseMarkovRates State) (observable : State → ℝ)
    (timed : TimedFiniteWord State) : ℝ :=
  timedSkeletonEndpointIncrement observable timed -
    physicalOccupation duration (rateGenerator rates observable) timed

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem abs_clockedEndpointIncrement_le (observable : State → ℝ)
    (word : ClockedFiniteWord State) :
    |clockedEndpointIncrement observable word| ≤
      2 * observableAbsoluteMass observable := by
  unfold clockedEndpointIncrement
  calc
    |observable (terminalState word.2) - observable (word.2 0)| ≤
        |observable (terminalState word.2)| + |observable (word.2 0)| :=
      abs_sub _ _
    _ ≤ observableAbsoluteMass observable +
        observableAbsoluteMass observable := by
      exact add_le_add
        (abs_stateObservable_le_mass observable (terminalState word.2))
        (abs_stateObservable_le_mass observable (word.2 0))
    _ = 2 * observableAbsoluteMass observable := by ring

/-- The registered endpoint increment is integrable on the genuine timed
law, independently of the random count. -/
theorem integrable_timedSkeletonEndpointIncrement
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) :
    Integrable (timedSkeletonEndpointIncrement observable)
      (timedFiniteWordMeasure frequency duration initial kernel) := by
  apply Integrable.of_bound
    (Measurable.of_discrete.comp measurable_forgetTimes).aestronglyMeasurable
    (2 * observableAbsoluteMass observable)
  filter_upwards with timed
  simpa [timedSkeletonEndpointIncrement, Real.norm_eq_abs] using
    (abs_clockedEndpointIncrement_le observable (forgetTimes timed))

theorem integrable_clockedEndpointIncrement
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) :
    Integrable (clockedEndpointIncrement observable)
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  apply Integrable.of_bound Measurable.of_discrete.aestronglyMeasurable
    (2 * observableAbsoluteMass observable)
  filter_upwards with word
  simpa [Real.norm_eq_abs] using
    (abs_clockedEndpointIncrement_le observable word)

theorem clockedRateCompensated_eq_endpoint_sub_prefix
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (word : ClockedFiniteWord State) :
    clockedRateCompensated rates clock observable word =
      clockedEndpointIncrement observable word -
        clockedPrefixIntegral clock.frequency
          (rateGenerator rates observable) word := by
  rfl

/-- The first genuine physical-time Dynkin identity: with actual Lebesgue
generator occupation and registered skeleton endpoints, the compensation has
zero expectation under the same timed Poisson/Markov law. -/
theorem physicalSkeletonRateCompensated_expectation_zero
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    (∫ timed, physicalSkeletonRateCompensated (duration : ℝ)
        rates observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) = 0 := by
  let frequency : ℝ≥0 :=
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩
  let timedMeasure := timedFiniteWordMeasure frequency duration
    initial (clock.kernel rates)
  let wordMeasure := (clockedFiniteWordPMF frequency duration
    initial (clock.kernel rates)).toMeasure
  have hfrequency : 0 < frequency := by
    exact_mod_cast clock.frequency_positive rates
  have hfrequencyCoe : (frequency : ℝ) = clock.frequency := by
    rfl
  have hendpointTimed : Integrable
      (timedSkeletonEndpointIncrement observable) timedMeasure := by
    exact integrable_timedSkeletonEndpointIncrement frequency duration
      initial (clock.kernel rates) observable
  have hoccupation : Integrable
      (physicalOccupation (duration : ℝ) (rateGenerator rates observable))
      timedMeasure := by
    exact integrable_physicalOccupation frequency duration initial
      (clock.kernel rates) (rateGenerator rates observable)
  have hendpointClocked : Integrable
      (clockedEndpointIncrement observable) wordMeasure := by
    exact integrable_clockedEndpointIncrement frequency duration initial
      (clock.kernel rates) observable
  have hprefix : Integrable
      (clockedPrefixIntegral clock.frequency (rateGenerator rates observable))
      wordMeasure := by
    rw [← hfrequencyCoe]
    simpa [wordMeasure] using
      (integrable_clockedPrefixIntegral frequency duration hfrequency
        initial (clock.kernel rates) (rateGenerator rates observable))
  have hendpointTransport :
      (∫ timed, timedSkeletonEndpointIncrement observable timed ∂timedMeasure) =
        ∫ word, clockedEndpointIncrement observable word ∂wordMeasure := by
    have hmap := MeasureTheory.integral_map
      (f := clockedEndpointIncrement observable)
      measurable_forgetTimes.aemeasurable
      Measurable.of_discrete.aestronglyMeasurable
      (μ := timedMeasure)
    rw [show Measure.map forgetTimes timedMeasure = wordMeasure by
      simp [timedMeasure, wordMeasure,
        timedFiniteWordMeasure_map_forgetTimes]] at hmap
    simpa [timedSkeletonEndpointIncrement] using hmap.symm
  have hoccupationShift :
      (∫ timed, physicalOccupation (duration : ℝ)
          (rateGenerator rates observable) timed ∂timedMeasure) =
        ∫ word, clockedPrefixIntegral clock.frequency
          (rateGenerator rates observable) word ∂wordMeasure := by
    rw [← hfrequencyCoe]
    simpa [timedMeasure, wordMeasure] using
      (physicalOccupation_expectation_eq_prefixIntegral
        frequency duration hfrequency hduration initial (clock.kernel rates)
        (rateGenerator rates observable))
  have hclockedZero := clockedRateCompensated_expectation_zero
    rates clock duration initial observable
  change (∫ timed,
      timedSkeletonEndpointIncrement observable timed -
        physicalOccupation (duration : ℝ)
          (rateGenerator rates observable) timed ∂timedMeasure) = 0
  rw [integral_sub hendpointTimed hoccupation,
    hendpointTransport, hoccupationShift]
  rw [← integral_sub hendpointClocked hprefix]
  simpa [clockedRateCompensated_eq_endpoint_sub_prefix, frequency,
    wordMeasure] using hclockedZero

/-! ## Identification with the actual `stateAt` endpoints -/

/-- At a positive horizon, the attached time labels lie in `(0,T]` almost
surely on every registered skeleton fiber.  Consequently `stateAt 0` is the
registered initial state and `stateAt T` is the registered terminal state,
under the same full timed law. -/
theorem timedFiniteWord_stateAt_endpoints_ae
    (frequency duration : ℝ≥0) (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ∀ᵐ timed ∂(timedFiniteWordMeasure frequency duration initial kernel),
      stateAt timed 0 = (forgetTimes timed).2 0 ∧
        stateAt timed (duration : ℝ) = terminalState (forgetTimes timed).2 := by
  let wordMeasure : Measure (ClockedFiniteWord State) :=
    (clockedFiniteWordPMF frequency duration initial kernel).toMeasure
  let attachment : Kernel (ClockedFiniteWord State) (TimedFiniteWord State) :=
    attachTimesKernel duration
  have hinitial : Measurable (fun timed : TimedFiniteWord State =>
      (forgetTimes timed).2 0) :=
    (measurable_of_countable
      (fun word : ClockedFiniteWord State => word.2 0)).comp
        measurable_forgetTimes
  have hterminal : Measurable (fun timed : TimedFiniteWord State =>
      terminalState (forgetTimes timed).2) :=
    (measurable_of_countable
      (fun word : ClockedFiniteWord State => terminalState word.2)).comp
        measurable_forgetTimes
  have hproperty : MeasurableSet {timed : TimedFiniteWord State |
      stateAt timed 0 = (forgetTimes timed).2 0 ∧
        stateAt timed (duration : ℝ) = terminalState (forgetTimes timed).2} :=
    (measurableSet_eq_fun (measurable_stateAt 0) hinitial).inter
      (measurableSet_eq_fun (measurable_stateAt (duration : ℝ)) hterminal)
  change ∀ᵐ timed ∂(attachment ∘ₘ wordMeasure), _
  apply Measure.ae_comp_of_ae_ae hproperty
  filter_upwards with word
  rw [show attachment word =
      (fixedCountTimeLaw duration word.1).map (insertTimes word) by
    simp [attachment]]
  rw [MeasureTheory.ae_map_iff
    (measurable_insertTimes word).aemeasurable hproperty]
  letI : IsProbabilityMeasure (fixedCountTimeLaw duration word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure duration word.1
  have hgoodMeas : MeasurableSet {times : Fin word.1 → ℝ |
      ∀ index, times index ∈ Set.Ioc 0 (duration : ℝ)} := by
    measurability
  have htimes : ∀ᵐ times ∂(fixedCountTimeLaw duration word.1),
      ∀ index, times index ∈ Set.Ioc 0 (duration : ℝ) := by
    apply (mem_ae_iff_prob_eq_one hgoodMeas).2
    exact fixedCountTimeLaw_apply_times_mem_Ioc duration word.1 hduration
  filter_upwards [htimes] with times htimes
  constructor
  · have hzero := stateAt_zero_of_positive_times
      (insertTimes word times) (fun index => (htimes index).1)
    change stateAt (insertTimes word times) 0 = word.2 0
    convert hzero using 1
  · have hend := stateAt_duration_of_times_le
      (insertTimes word times) duration (fun index => (htimes index).2)
    change stateAt (insertTimes word times) (duration : ℝ) =
      word.2 (Fin.last word.1)
    convert hend using 1

/-- The literal physical-time compensated observable requested by Dynkin's
formula: actual endpoint values minus actual Lebesgue generator occupation. -/
def physicalRateCompensated (duration : ℝ)
    (rates : ReversibleSparseMarkovRates State) (observable : State → ℝ)
    (timed : TimedFiniteWord State) : ℝ :=
  observable (stateAt timed duration) - observable (stateAt timed 0) -
    physicalOccupation duration (rateGenerator rates observable) timed

/-- On every positive-horizon support point, the literal `stateAt` formula is
the registered-endpoint formula already proved above. -/
theorem physicalRateCompensated_ae_eq_skeleton
    (frequency duration : ℝ≥0) (hduration : 0 < duration)
    (rates : ReversibleSparseMarkovRates State)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) :
    physicalRateCompensated (duration : ℝ) rates observable =ᵐ[
        timedFiniteWordMeasure frequency duration initial kernel]
      physicalSkeletonRateCompensated (duration : ℝ) rates observable := by
  filter_upwards [timedFiniteWord_stateAt_endpoints_ae
    frequency duration hduration initial kernel] with timed hendpoints
  rcases hendpoints with ⟨hzero, hend⟩
  unfold physicalRateCompensated physicalSkeletonRateCompensated
    timedSkeletonEndpointIncrement clockedEndpointIncrement
  rw [hzero, hend]

/-- Integrability of the literal physical-time Dynkin observable. -/
theorem integrable_physicalRateCompensated
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    Integrable (physicalRateCompensated (duration : ℝ) rates observable)
      (timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates)) := by
  let frequency : ℝ≥0 :=
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩
  let timedMeasure := timedFiniteWordMeasure frequency duration
    initial (clock.kernel rates)
  have hendpoint := integrable_timedSkeletonEndpointIncrement
    frequency duration initial (clock.kernel rates) observable
  have hoccupation := integrable_physicalOccupation frequency duration initial
    (clock.kernel rates) (rateGenerator rates observable)
  have hskeleton : Integrable
      (physicalSkeletonRateCompensated (duration : ℝ) rates observable)
      timedMeasure := by
    exact hendpoint.sub hoccupation
  have hae := physicalRateCompensated_ae_eq_skeleton frequency duration
    hduration rates initial (clock.kernel rates) observable
  exact hskeleton.congr hae.symm

/-- Full positive-horizon physical-time Dynkin identity.  This is an
expectation identity for the genuine timed finite-word law; it does not assert
a conditional martingale or an infinite-path process theorem. -/
theorem physicalRateCompensated_expectation_zero
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (hduration : 0 < duration)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    (∫ timed, physicalRateCompensated (duration : ℝ) rates observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) = 0 := by
  calc
    (∫ timed, physicalRateCompensated (duration : ℝ) rates observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) =
        ∫ timed, physicalSkeletonRateCompensated (duration : ℝ)
          rates observable timed
          ∂(timedFiniteWordMeasure
            ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
            initial (clock.kernel rates)) :=
      integral_congr_ae (physicalRateCompensated_ae_eq_skeleton
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        hduration rates initial (clock.kernel rates) observable)
    _ = 0 := physicalSkeletonRateCompensated_expectation_zero
      rates clock duration hduration initial observable

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem physicalOccupation_zero (stateObservable : State → ℝ)
    (timed : TimedFiniteWord State) :
    physicalOccupation 0 stateObservable timed = 0 := by
  simp [physicalOccupation, fixedWordOccupation]

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem physicalRateCompensated_zero
    (rates : ReversibleSparseMarkovRates State) (observable : State → ℝ)
    (timed : TimedFiniteWord State) :
    physicalRateCompensated 0 rates observable timed = 0 := by
  simp [physicalRateCompensated]

/-- The physical-time Dynkin identity for every nonnegative horizon encoded by
`NNReal`.  The zero horizon is pointwise zero; every positive horizon is the
theorem above. -/
theorem physicalRateCompensated_expectation_zero_nonnegative
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    (∫ timed, physicalRateCompensated (duration : ℝ) rates observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) = 0 := by
  by_cases hzero : duration = 0
  · subst duration
    simp
  · exact physicalRateCompensated_expectation_zero rates clock duration
      (pos_iff_ne_zero.mpr hzero) initial observable

/-! ## Canonical resting-point specialization -/

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- The literal physical-time Dynkin observable for the actual finite-grid
resting-point oscillator parameters, with no replacement rates, clock,
initial law, kernel, or test observable. -/
def actualPhysicalRateCompensated
    (system : OscillatorContinuumRestingPoint.Parameters ObservableMode)
    (level : ℕ) (duration : ℝ)
    (timed : TimedFiniteWord (system.State level)) : ℝ :=
  physicalRateCompensated duration (system.rates level)
    (restrictPeriodicObservable
      (system.observable.toPeriodicCoordinateFunction 4)) timed

/-- The canonical Gibbs-initialized oscillator system satisfies the same
positive-horizon physical-time Dynkin identity under its actual timed law and
its canonical uniformization frequency. -/
theorem actualPhysicalRateCompensated_expectation_zero
    (system : OscillatorContinuumRestingPoint.Parameters ObservableMode)
    (level : ℕ) (duration : ℝ≥0) (hduration : 0 < duration) :
    (∫ timed, actualPhysicalRateCompensated system level (duration : ℝ) timed
      ∂(ActualTimedOscillatorBinding.actualTimedMeasure
        system level duration)) = 0 := by
  simpa [actualPhysicalRateCompensated,
    ActualTimedOscillatorBinding.actualTimedMeasure,
    OscillatorContinuumRestingPoint.Parameters.clockFrequencyNN,
    OscillatorContinuumRestingPoint.Parameters.kernel] using
      (physicalRateCompensated_expectation_zero
        (system.rates level) (system.clock level) duration hduration
        (system.initial level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)))

/-- Canonical resting-point specialization for every nonnegative horizon. -/
theorem actualPhysicalRateCompensated_expectation_zero_nonnegative
    (system : OscillatorContinuumRestingPoint.Parameters ObservableMode)
    (level : ℕ) (duration : ℝ≥0) :
    (∫ timed, actualPhysicalRateCompensated system level (duration : ℝ) timed
      ∂(ActualTimedOscillatorBinding.actualTimedMeasure
        system level duration)) = 0 := by
  simpa [actualPhysicalRateCompensated,
    ActualTimedOscillatorBinding.actualTimedMeasure,
    OscillatorContinuumRestingPoint.Parameters.clockFrequencyNN,
    OscillatorContinuumRestingPoint.Parameters.kernel] using
      (physicalRateCompensated_expectation_zero_nonnegative
        (system.rates level) (system.clock level) duration
        (system.initial level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)))

def physicalTimeDynkinLawScope : String :=
  "exact nonnegative-horizon Lebesgue occupation of the actual rate generator along stateAt; fixed-word Fubini and all-q mean-spacing law; genuine Poisson size-bias plus Markov-prefix shift; integrability before every count rearrangement; literal stateAt endpoint identity and canonical resting-point specialization; expectation identity only—no conditional martingale, cadlag process, stopping-time theorem, or process convergence"

end

end PhysicalTimeDynkinLaw

end Foundation.Rung0
