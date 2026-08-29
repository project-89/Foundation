/-
Rung 0 — ordered finite-horizon shadows of the exponential clock.

`TimedFiniteWordLaw` attaches iid Lebesgue-uniform labels to a finite Markov
word.  Those labels are exchangeable, not transition identities.  This file
constructs their canonical chronological representative by a stable finite
sort, proves that the sort is measurable, and proves that count, path, and
physical-time state evaluation are unchanged.

Independently, the all-time exponential-clock law has a genuine ordered
finite-horizon shadow: its first `q` arrival times accompany the skeleton
prefix selected by the renewal count.  The two constructions have exactly the
same untimed marginal.  A measure-valued renewal recurrence below isolates
the remaining analytic statement needed for equality of their time fibers:
the classical conditional order-statistics identity.  We do not identify raw
iid labels with ordered arrivals, and make no restart, cadlag, tightness, or
process-convergence claim.
-/
import Foundation.Rung0_Substrate.InfiniteClockedFiniteShadow
import Foundation.Rung0_Substrate.TimedFiniteWordLaw
import Mathlib.Data.Fin.Tuple.Sort

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal NNReal Topology

namespace OrderedArrivalFiniteShadow

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open InfiniteClockedFiniteShadow
open InfiniteClockedMarkovProcess
open SparseOscillatorFluctuationTheorem
open TimedFiniteWordLaw

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## A measurable stable sort of finite real tuples -/

/-- The exact predicate used by Mathlib's stable tuple sort.  Equal real
coordinates are ordered by their original finite labels. -/
def StableSorts {steps : ℕ} (permutation : Equiv.Perm (Fin steps))
    (times : Fin steps → ℝ) : Prop :=
  Monotone (times ∘ permutation) ∧
    ∀ i j, i < j → times (permutation i) = times (permutation j) →
      permutation i < permutation j

theorem stableSorts_iff_eq_tupleSort {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) (times : Fin steps → ℝ) :
    StableSorts permutation times ↔ permutation = Tuple.sort times := by
  unfold StableSorts
  exact (Tuple.eq_sort_iff (f := times) (σ := permutation)).symm

theorem measurable_stableSorts {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) :
    Measurable (fun times : Fin steps → ℝ ↦ StableSorts permutation times) := by
  apply Measurable.and
  · change Measurable (fun times : Fin steps → ℝ ↦
      ∀ i j, i ≤ j → times (permutation i) ≤ times (permutation j))
    apply Measurable.forall
    intro i
    apply Measurable.forall
    intro j
    exact measurable_const.imp
      ((measurable_pi_apply (permutation i)).le'
        (measurable_pi_apply (permutation j)))
  · apply Measurable.forall
    intro i
    apply Measurable.forall
    intro j
    exact measurable_const.imp <|
      ((measurable_pi_apply (permutation i)).eq
        (measurable_pi_apply (permutation j))).imp measurable_const

theorem measurableSet_stableSorts {steps : ℕ}
    (permutation : Equiv.Perm (Fin steps)) :
    MeasurableSet {times : Fin steps → ℝ | StableSorts permutation times} :=
  (measurable_stableSorts permutation).setOf

/-- The canonical chronological tuple.  The underlying permutation is
tie-stable, so this is deterministic even on the null tie locus. -/
def sortedTimes {steps : ℕ} (times : Fin steps → ℝ) : Fin steps → ℝ :=
  times ∘ Tuple.sort times

theorem sortedTimes_apply {steps : ℕ} (times : Fin steps → ℝ)
    (i : Fin steps) :
    sortedTimes times i = times (Tuple.sort times i) := rfl

theorem measurable_sortedTimes {steps : ℕ} :
    Measurable (sortedTimes : (Fin steps → ℝ) → (Fin steps → ℝ)) := by
  classical
  apply measurable_pi_lambda
  intro i
  have hpiece : (fun times : Fin steps → ℝ ↦ sortedTimes times i) =
      fun times ↦ ∑ permutation : Equiv.Perm (Fin steps),
        if StableSorts permutation times then times (permutation i) else 0 := by
    funext times
    simp only [stableSorts_iff_eq_tupleSort]
    rw [Finset.sum_eq_single (Tuple.sort times)]
    · simp [sortedTimes_apply]
    · intro permutation _hpermutation hne
      simp [hne]
    · simp
  rw [hpiece]
  apply Finset.measurable_fun_sum
  intro permutation _hpermutation
  exact Measurable.ite (measurableSet_stableSorts permutation)
    (measurable_pi_apply (permutation i)) measurable_const

theorem sortedTimes_monotone {steps : ℕ} (times : Fin steps → ℝ) :
    Monotone (sortedTimes times) := by
  exact Tuple.monotone_sort times

theorem sortedTimes_sum_comp {steps : ℕ} (times : Fin steps → ℝ)
    {M : Type*} [AddCommMonoid M] (observable : ℝ → M) :
    (∑ i, observable (sortedTimes times i)) = ∑ i, observable (times i) := by
  exact Fintype.sum_bijective (Tuple.sort times) (Tuple.sort times).bijective
    _ _ (fun _ ↦ rfl)

/-! ## Canonicalization of auxiliary iid labels -/

/-- Sort only the auxiliary time labels, leaving the dependent count and
skeleton word definitionally unchanged. -/
def canonicalizeTimes (timed : TimedFiniteWord State) : TimedFiniteWord State :=
  insertTimes timed.1 (sortedTimes timed.2)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurable_canonicalizeTimes :
    Measurable (canonicalizeTimes : TimedFiniteWord State → TimedFiniteWord State) := by
  intro target htarget
  rw [MeasurableSpace.measurableSet_iInf] at htarget ⊢
  intro word
  change MeasurableSet
    ((fun times : Fin word.1 → ℝ ↦ insertTimes word (sortedTimes times)) ⁻¹' target)
  have hfiber : MeasurableSet (insertTimes word ⁻¹' target) := by
    exact htarget word
  exact hfiber.preimage measurable_sortedTimes

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem forgetTimes_canonicalizeTimes (timed : TimedFiniteWord State) :
    forgetTimes (canonicalizeTimes timed) = forgetTimes timed := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem count_canonicalizeTimes (timed : TimedFiniteWord State) :
    count (canonicalizeTimes timed) = count timed := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem path_canonicalizeTimes (timed : TimedFiniteWord State) :
    path (canonicalizeTimes timed) = path timed := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem eventTimes_canonicalizeTimes (timed : TimedFiniteWord State) :
    eventTimes (canonicalizeTimes timed) = sortedTimes (eventTimes timed) := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem eventTimes_canonicalizeTimes_monotone (timed : TimedFiniteWord State) :
    Monotone (eventTimes (canonicalizeTimes timed)) := by
  exact sortedTimes_monotone (eventTimes timed)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem elapsedCount_canonicalizeTimes (timed : TimedFiniteWord State)
    (time : ℝ) :
    TimedFiniteWordLaw.elapsedCount (canonicalizeTimes timed) time =
      TimedFiniteWordLaw.elapsedCount timed time := by
  change (∑ i, if sortedTimes (eventTimes timed) i ≤ time then (1 : ℕ) else 0) =
    ∑ i, if eventTimes timed i ≤ time then (1 : ℕ) else 0
  exact sortedTimes_sum_comp (eventTimes timed)
    (fun eventTime ↦ if eventTime ≤ time then (1 : ℕ) else 0)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem stateAt_canonicalizeTimes (timed : TimedFiniteWord State) (time : ℝ) :
    TimedFiniteWordLaw.stateAt (canonicalizeTimes timed) time =
      TimedFiniteWordLaw.stateAt timed time := by
  unfold TimedFiniteWordLaw.stateAt
  apply congrArg (path timed)
  apply Fin.ext
  exact elapsedCount_canonicalizeTimes timed time

/-! ## The ordered finite-horizon shadow of the all-time clock -/

/-- The first `steps` genuine arrival times, indexed chronologically. -/
def arrivalPrefix (steps : ℕ) (waits : ℕ → ℝ) : Fin steps → ℝ :=
  fun i ↦ arrivalTime waits (i + 1)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurable_arrivalPrefix (steps : ℕ) :
    Measurable (arrivalPrefix steps) := by
  apply measurable_pi_lambda
  intro i
  exact measurable_arrivalTime (i + 1)

/-- Retain the elapsed renewal count, its matching Markov prefix, and the
genuine ordered arrival times before the horizon. -/
def orderedArrivalShadow (duration : ℝ) (sample : InfiniteClockedSample State) :
    TimedFiniteWord State :=
  let word := finiteWordShadow (State := State) duration sample
  insertTimes word (arrivalPrefix word.1 sample.2)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
@[simp]
theorem forgetTimes_orderedArrivalShadow (duration : ℝ)
    (sample : InfiniteClockedSample State) :
    forgetTimes (orderedArrivalShadow duration sample) =
      finiteWordShadow duration sample := rfl

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem eventTimes_orderedArrivalShadow (duration : ℝ)
    (sample : InfiniteClockedSample State) :
    eventTimes (orderedArrivalShadow duration sample) =
      arrivalPrefix (InfiniteClockedMarkovProcess.elapsedCount sample.2 duration)
        sample.2 := rfl

theorem measurable_orderedArrivalShadow (duration : ℝ) :
    Measurable (orderedArrivalShadow (State := State) duration) := by
  intro target htarget
  rw [MeasurableSpace.measurableSet_iInf] at htarget
  have hpreimage :
      orderedArrivalShadow (State := State) duration ⁻¹' target =
        ⋃ word : ClockedFiniteWord State,
          (finiteWordShadow (State := State) duration ⁻¹' {word}) ∩
            (fun sample : InfiniteClockedSample State ↦
              arrivalPrefix word.1 sample.2) ⁻¹'
                (insertTimes word ⁻¹' target) := by
    ext sample
    constructor
    · intro hsample
      refine Set.mem_iUnion.2
        ⟨finiteWordShadow (State := State) duration sample, ?_⟩
      exact ⟨rfl, hsample⟩
    · intro hsample
      rcases Set.mem_iUnion.1 hsample with ⟨word, hword, htarget'⟩
      have hword' : finiteWordShadow (State := State) duration sample = word := by
        simpa using hword
      subst word
      exact htarget'
  rw [hpreimage]
  apply MeasurableSet.iUnion
  intro word
  have hfiber : MeasurableSet (insertTimes word ⁻¹' target) := by
    exact htarget word
  exact (measurableSet_finiteWordShadow_fiber duration word).inter <|
    hfiber.preimage <|
      (measurable_arrivalPrefix word.1).comp measurable_snd

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem eventTimes_orderedArrivalShadow_monotone (duration : ℝ)
    (sample : InfiniteClockedSample State) :
    Monotone (eventTimes (orderedArrivalShadow duration sample)) := by
  intro i j hij
  exact arrivalTime_mono sample.2 (Nat.add_le_add_right hij 1)

/-! ## Exact law-level statements already closed without order statistics -/

/-- Law of the genuine ordered finite-horizon shadow. -/
noncomputable def orderedArrivalShadowMeasure
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure (TimedFiniteWord State) :=
  Measure.map (orderedArrivalShadow (State := State) (duration : ℝ))
    (infiniteClockedMeasure (frequency : ℝ)
      (NNReal.coe_pos.mpr hfrequency) initial kernel)

/-- Law of the finite timed word after canonical stable sorting of its iid
labels. -/
noncomputable def sortedTimedFiniteWordMeasure
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure (TimedFiniteWord State) :=
  Measure.map canonicalizeTimes
    (timedFiniteWordMeasure frequency duration initial kernel)

theorem orderedArrivalShadowMeasure_map_forgetTimes
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map forgetTimes
        (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  rw [orderedArrivalShadowMeasure,
    Measure.map_map measurable_forgetTimes
      (measurable_orderedArrivalShadow (duration : ℝ))]
  simpa only [Function.comp_def, forgetTimes_orderedArrivalShadow] using
    infiniteClockedMeasure_map_finiteWordShadow frequency duration hfrequency initial kernel

omit [Nonempty State] [DecidableEq State] in
theorem sortedTimedFiniteWordMeasure_map_forgetTimes
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map forgetTimes
        (sortedTimedFiniteWordMeasure frequency duration initial kernel) =
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  rw [sortedTimedFiniteWordMeasure,
    Measure.map_map measurable_forgetTimes measurable_canonicalizeTimes]
  simpa only [Function.comp_def, forgetTimes_canonicalizeTimes] using
    timedFiniteWordMeasure_map_forgetTimes frequency duration initial kernel

/-- The two time-bearing laws are already definitionally spliced at their full
count/path marginal.  The theorem intentionally does not discard the missing
conditional time-fiber identity. -/
theorem ordered_and_sorted_map_forgetTimes_eq
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map forgetTimes
        (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
      Measure.map forgetTimes
        (sortedTimedFiniteWordMeasure frequency duration initial kernel) := by
  rw [orderedArrivalShadowMeasure_map_forgetTimes,
    sortedTimedFiniteWordMeasure_map_forgetTimes]

/-! ### Exact specialization to the shared oscillator parameter spine -/

open OscillatorContinuumRestingPoint

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- The ordered finite-horizon shadow formed directly from the exact
`actualInfiniteClockedMeasure`; no reconstructed rate, kernel, or initial law
appears in this definition. -/
noncomputable def actualOrderedArrivalShadowMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure (TimedFiniteWord (system.State level)) :=
  Measure.map
    (orderedArrivalShadow (State := system.State level) (duration : ℝ))
    (actualInfiniteClockedMeasure system level)

/-- The actual finite timed-word law after the same stable canonicalization. -/
noncomputable def actualSortedTimedFiniteWordMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure (TimedFiniteWord (system.State level)) :=
  Measure.map canonicalizeTimes
    (timedFiniteWordMeasure (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level))

theorem actualOrderedArrivalShadowMeasure_map_forgetTimes
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map forgetTimes
        (actualOrderedArrivalShadowMeasure system level duration) =
      (system.wordPMF level duration).toMeasure := by
  rw [actualOrderedArrivalShadowMeasure,
    Measure.map_map measurable_forgetTimes
      (measurable_orderedArrivalShadow (duration : ℝ))]
  simpa only [Function.comp_def, forgetTimes_orderedArrivalShadow,
    Parameters.wordPMF] using
      actualInfiniteClockedMeasure_map_finiteWordShadow system level duration

theorem actualSortedTimedFiniteWordMeasure_map_forgetTimes
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map forgetTimes
        (actualSortedTimedFiniteWordMeasure system level duration) =
      (system.wordPMF level duration).toMeasure := by
  simpa only [actualSortedTimedFiniteWordMeasure, sortedTimedFiniteWordMeasure,
    Parameters.wordPMF] using
    sortedTimedFiniteWordMeasure_map_forgetTimes
      (system.clockFrequencyNN level) duration
      (system.initial level) (system.kernel level)

/-- At the actual dyadic oscillator specialization, the two constructions
have exactly the same count and skeleton-path marginal. -/
theorem actualOrdered_and_sorted_map_forgetTimes_eq
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map forgetTimes
        (actualOrderedArrivalShadowMeasure system level duration) =
      Measure.map forgetTimes
        (actualSortedTimedFiniteWordMeasure system level duration) := by
  rw [actualOrderedArrivalShadowMeasure_map_forgetTimes,
    actualSortedTimedFiniteWordMeasure_map_forgetTimes]

/-! ## Measure-valued renewal fibers and the exact analytic boundary -/

/-- Subprobability law of the first `steps` ordered arrivals together with the
event that exactly `steps` renewals occur before `time`. -/
noncomputable def renewalOrderedTimeMeasure
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ) : Measure (Fin steps → ℝ) :=
  Measure.map (arrivalPrefix steps)
    ((waitSequenceMeasure frequency hfrequency).restrict
      (arrivalIntervalEvent time steps))

/-- Poisson singleton mass times the stable-sort pushforward of `steps` iid
uniform labels.  This is the exact candidate conditional ordered-arrival
fiber; no equality with the renewal fiber is built into the definition. -/
noncomputable def poissonWeightedSortedTimeMeasure
    (frequency duration : ℝ≥0) (steps : ℕ) : Measure (Fin steps → ℝ) :=
  (poissonClockCountLaw frequency duration {steps}) •
    Measure.map sortedTimes (fixedCountTimeLaw duration steps)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem renewalOrderedTimeMeasure_apply
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ) {target : Set (Fin steps → ℝ)}
    (htarget : MeasurableSet target) :
    renewalOrderedTimeMeasure frequency hfrequency time steps target =
      waitSequenceMeasure frequency hfrequency
        (arrivalIntervalEvent time steps ∩ arrivalPrefix steps ⁻¹' target) := by
  rw [renewalOrderedTimeMeasure,
    Measure.map_apply (measurable_arrivalPrefix steps) htarget,
    Measure.restrict_apply
      (htarget.preimage (measurable_arrivalPrefix steps)), inter_comm]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem renewalOrderedTimeMeasure_univ
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ) :
    renewalOrderedTimeMeasure frequency hfrequency time steps Set.univ =
      arrivalIntervalMass frequency hfrequency time steps := by
  simp [renewalOrderedTimeMeasure_apply, arrivalIntervalMass]

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem renewalOrderedTimeMeasure_zero
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (htime : 0 ≤ time) :
    renewalOrderedTimeMeasure frequency hfrequency time 0 =
      ENNReal.ofReal (Real.exp (-(frequency * time))) • Measure.dirac (fun i ↦ i.elim0) := by
  have hconstant : arrivalPrefix 0 =
      (fun _ : ℕ → ℝ ↦ fun i : Fin 0 ↦ i.elim0) := by
    funext waits i
    exact i.elim0
  rw [renewalOrderedTimeMeasure, hconstant, Measure.map_const,
    Measure.restrict_apply_univ]
  change arrivalIntervalMass frequency hfrequency time 0 • _ = _
  rw [arrivalIntervalMass_zero frequency hfrequency time htime]

/-! ### A measure-valued renewal recurrence -/

/-- Insert the first arrival before a tail tuple and shift every tail arrival
by that first holding time. -/
def prependShift {steps : ℕ} (first : ℝ) (tail : Fin steps → ℝ) :
    Fin (steps + 1) → ℝ :=
  Fin.cases first (fun i ↦ first + tail i)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurable_prependShiftPair (steps : ℕ) :
    Measurable (fun pair : ℝ × (Fin steps → ℝ) ↦
      prependShift pair.1 pair.2) := by
  apply measurable_pi_lambda
  intro i
  refine Fin.cases ?_ (fun j ↦ ?_) i
  · exact measurable_fst
  · exact measurable_fst.add ((measurable_pi_apply j).comp measurable_snd)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurable_prependShift {steps : ℕ} (first : ℝ) :
    Measurable (prependShift first : (Fin steps → ℝ) → Fin (steps + 1) → ℝ) := by
  exact (measurable_prependShiftPair steps).comp
    (measurable_const.prodMk measurable_id)

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem arrivalPrefix_succ_eq_prependShift
    {waits : ℕ → ℝ} (hpositive : ∀ n, 0 < waits n) (steps : ℕ) :
    arrivalPrefix (steps + 1) waits =
      prependShift (waits 0) (arrivalPrefix steps (waitTail waits)) := by
  funext i
  refine Fin.cases ?_ (fun j ↦ ?_) i
  · simp [arrivalPrefix, prependShift, arrivalTime, holdingTime,
      max_eq_left (hpositive 0).le]
  · change arrivalTime waits ((j : ℕ) + 2) =
      waits 0 + arrivalTime (waitTail waits) ((j : ℕ) + 1)
    rw [show (j : ℕ) + 2 = ((j : ℕ) + 1) + 1 by omega,
      arrivalTime_succ_eq_head_add_tail]
    rw [show holdingTime waits 0 = waits 0 by
      simp [holdingTime, max_eq_left (hpositive 0).le]]
    rfl

/-- Product-space event carrying both the successor renewal interval and an
arbitrary measurable constraint on the complete ordered arrival tuple. -/
def headTailOrderedEvent {steps : ℕ} (time : ℝ)
    (target : Set (Fin (steps + 1) → ℝ)) : Set (ℝ × (ℕ → ℝ)) :=
  {pair | pair.1 ∈ Set.Ioc 0 time ∧
    pair.2 ∈ arrivalIntervalEvent (time - pair.1) steps ∧
    prependShift pair.1 (arrivalPrefix steps pair.2) ∈ target}

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem measurableSet_headTailOrderedEvent {steps : ℕ} (time : ℝ)
    {target : Set (Fin (steps + 1) → ℝ)} (htarget : MeasurableSet target) :
    MeasurableSet (headTailOrderedEvent time target) := by
  have hhead : MeasurableSet
      {pair : ℝ × (ℕ → ℝ) | pair.1 ∈ Set.Ioc 0 time} :=
    measurableSet_Ioc.preimage measurable_fst
  have hlower : MeasurableSet {pair : ℝ × (ℕ → ℝ) |
      arrivalTime pair.2 steps ≤ time - pair.1} :=
    measurableSet_le ((measurable_arrivalTime steps).comp measurable_snd)
      (measurable_const.sub measurable_fst)
  have hupper : MeasurableSet {pair : ℝ × (ℕ → ℝ) |
      time - pair.1 < arrivalTime pair.2 (steps + 1)} :=
    measurableSet_lt (measurable_const.sub measurable_fst)
      ((measurable_arrivalTime (steps + 1)).comp measurable_snd)
  have htuple : Measurable (fun pair : ℝ × (ℕ → ℝ) ↦
      prependShift pair.1 (arrivalPrefix steps pair.2)) :=
    (measurable_prependShiftPair steps).comp <|
      measurable_fst.prodMk ((measurable_arrivalPrefix steps).comp measurable_snd)
  exact hhead.inter ((hlower.inter hupper).inter (htarget.preimage htuple))

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
theorem mem_orderedEvent_succ_iff_headTail
    {waits : ℕ → ℝ} (hpositive : ∀ n, 0 < waits n)
    (time : ℝ) (steps : ℕ) (target : Set (Fin (steps + 1) → ℝ)) :
    waits ∈ arrivalIntervalEvent time (steps + 1) ∩
        arrivalPrefix (steps + 1) ⁻¹' target ↔
      (waits 0, waitTail waits) ∈ headTailOrderedEvent time target := by
  rw [Set.mem_inter_iff,
    mem_arrivalIntervalEvent_succ_iff_headTail hpositive time steps]
  change ((waits 0, waitTail waits) ∈ headTailArrivalEvent time steps ∧
      arrivalPrefix (steps + 1) waits ∈ target) ↔ _
  rw [arrivalPrefix_succ_eq_prependShift hpositive steps]
  simp only [headTailArrivalEvent, headTailOrderedEvent, Set.mem_setOf_eq]
  tauto

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Exact measure-valued renewal recurrence.  Unlike the scalar Poisson-count
recurrence, this retains an arbitrary measurable test set of the whole
ordered arrival tuple.  Thus the only missing step to the uniform
order-statistics law is a finite-dimensional simplex integral. -/
theorem renewalOrderedTimeMeasure_succ_apply
    (frequency : ℝ) (hfrequency : 0 < frequency)
    (time : ℝ) (steps : ℕ)
    {target : Set (Fin (steps + 1) → ℝ)} (htarget : MeasurableSet target) :
    renewalOrderedTimeMeasure frequency hfrequency time (steps + 1) target =
      ∫⁻ first, if first ∈ Set.Ioc 0 time then
          renewalOrderedTimeMeasure frequency hfrequency (time - first) steps
            (prependShift first ⁻¹' target)
        else 0 ∂(expMeasure frequency) := by
  let μ := waitSequenceMeasure frequency hfrequency
  let split : (ℕ → ℝ) → ℝ × (ℕ → ℝ) :=
    fun waits ↦ (waits 0, waitTail waits)
  have hevent : MeasurableSet (headTailOrderedEvent time target) :=
    measurableSet_headTailOrderedEvent time htarget
  have haeeq : ∀ᵐ waits ∂μ,
      waits ∈ arrivalIntervalEvent time (steps + 1) ∩
          arrivalPrefix (steps + 1) ⁻¹' target ↔
        split waits ∈ headTailOrderedEvent time target := by
    exact (waitCoordinates_positive_ae frequency hfrequency).mono
      fun waits hpositive ↦
        mem_orderedEvent_succ_iff_headTail hpositive time steps target
  calc
    renewalOrderedTimeMeasure frequency hfrequency time (steps + 1) target =
        μ (split ⁻¹' headTailOrderedEvent time target) := by
      rw [renewalOrderedTimeMeasure_apply frequency hfrequency time
        (steps + 1) htarget]
      apply measure_congr
      exact haeeq.mono fun waits hw ↦ propext hw
    _ = Measure.map split μ (headTailOrderedEvent time target) := by
      exact (Measure.map_apply
        ((measurable_pi_apply 0).prodMk measurable_waitTail) hevent).symm
    _ = ((expMeasure frequency).prod μ)
        (headTailOrderedEvent time target) := by
      rw [show Measure.map split μ = (expMeasure frequency).prod μ by
        simpa [μ, split] using
          waitSequenceMeasure_map_head_tail frequency hfrequency]
    _ = ∫⁻ first, μ (Prod.mk first ⁻¹'
          headTailOrderedEvent time target) ∂(expMeasure frequency) := by
      rw [Measure.prod_apply hevent]
    _ = ∫⁻ first, if first ∈ Set.Ioc 0 time then
          renewalOrderedTimeMeasure frequency hfrequency (time - first) steps
            (prependShift first ⁻¹' target)
        else 0 ∂(expMeasure frequency) := by
      apply lintegral_congr
      intro first
      by_cases hfirst : first ∈ Set.Ioc 0 time
      · rw [if_pos hfirst,
          renewalOrderedTimeMeasure_apply frequency hfrequency
            (time - first) steps (htarget.preimage (measurable_prependShift first))]
        congr 1
        ext waits
        have hfirst' : 0 < first ∧ first ≤ time := by
          simpa only [Set.mem_Ioc] using hfirst
        simp [headTailOrderedEvent, hfirst'.1, hfirst'.2]
      · rw [if_neg hfirst]
        have hempty : Prod.mk first ⁻¹'
            headTailOrderedEvent time target = ∅ := by
          ext waits
          have hfirst' : ¬ (0 < first ∧ first ≤ time) := by
            simpa only [Set.mem_Ioc] using hfirst
          simp [headTailOrderedEvent, hfirst']
        simp [hempty]

/-- The missing general theorem is now one clock-only analytic identity,
separated from every Markov-state assertion.  It says that exponential
arrivals conditional on their renewal count have the order-statistics law of
iid uniform labels. -/
def ConditionalOrderStatisticsIdentity
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) : Prop :=
  ∀ steps,
    renewalOrderedTimeMeasure (frequency : ℝ)
        (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) steps =
      poissonWeightedSortedTimeMeasure frequency duration steps

/-- The zero-count fiber of the conditional order-statistics identity is
fully closed, including the degenerate horizon. -/
theorem conditionalOrderStatisticsIdentity_zero
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency) :
    renewalOrderedTimeMeasure (frequency : ℝ)
        (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) 0 =
      poissonWeightedSortedTimeMeasure frequency duration 0 := by
  letI : IsProbabilityMeasure (fixedCountTimeLaw duration 0) :=
    fixedCountTimeLaw_isProbabilityMeasure duration 0
  rw [renewalOrderedTimeMeasure_zero _ _ _ (NNReal.coe_nonneg duration)]
  have hconstant : (sortedTimes : (Fin 0 → ℝ) → Fin 0 → ℝ) =
      (fun _ ↦ fun i : Fin 0 ↦ i.elim0) := by
    funext times i
    exact i.elim0
  unfold poissonWeightedSortedTimeMeasure poissonClockCountLaw poissonClockParameter
  rw [hconstant, Measure.map_const, measure_univ, one_smul,
    poissonMeasure_singleton]
  simp

/-- Scope fence.  The stable canonicalization, ordered exponential shadow,
their exact common count/path marginal, and the zero-count ordered-time fiber
are proved.  General equality of time fibers is exactly
`ConditionalOrderStatisticsIdentity`; it still requires the multivariate
simplex/order-statistics calculation and is not assumed as runtime data. -/
def orderedArrivalFiniteShadowScope : String :=
  "measurable tie-stable sorting of finite iid time labels; exact preservation of count, path, elapsed count, and stateAt; measurable genuine ordered-arrival shadow of the all-time exponential clock; exact common untimed finite-word marginal; exact zero-count ordered-time fiber; general sorted-uniform versus exponential-arrival equality remains the named clock-only ConditionalOrderStatisticsIdentity, with no restart, cadlag, tightness, or process-convergence theorem"

end

end OrderedArrivalFiniteShadow

end Foundation.Rung0
