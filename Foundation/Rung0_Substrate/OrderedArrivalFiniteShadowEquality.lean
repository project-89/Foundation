/-
Rung 0 — exact equality of the two finite-horizon timed shadows.

The all-time exponential-clock construction and the finite Poisson-word
construction live on different source spaces.  The former carries genuine
ordered renewal arrivals; the latter first carries exchangeable iid interval
labels and then sorts them.  `OrderedArrivalOrderStatisticsAll` proves the
clock-only equality of those fibers at every count.  This module performs the
remaining, non-vacuous splice with the Markov skeleton.

The proof compares the two laws on every exact count/path fiber and then
reassembles the full measure through a disjoint countable union.  Thus the
Poisson weight and the finite-path probability are each used exactly once.
No cross-horizon, restart, cadlag, tightness, or process-convergence statement
is made.
-/
import Foundation.Rung0_Substrate.OrderedArrivalFiniteShadow
import Foundation.Rung0_Substrate.OrderedArrivalOrderStatisticsAll

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped ENNReal NNReal

namespace OrderedArrivalFiniteShadowEquality

open ClockedFiniteWordLaw
open FiniteMarkovThermodynamics
open InfiniteClockedFiniteShadow
open InfiniteClockedMarkovProcess
open OrderedArrivalFiniteShadow
open OrderedArrivalOrderStatistics
open OscillatorContinuumRestingPoint
open SparseOscillatorFluctuationTheorem
open TimedFiniteWordLaw

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [MeasurableSpace State] [MeasurableSingletonClass State]

/-! ## Countable fiber reconstruction -/

omit [Fintype State] [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- Two measures with equal intersections with every fiber of a measurable
map into a countable discrete space are equal. -/
theorem measure_eq_of_inter_fibers_eq
    {X Y : Type*} [MeasurableSpace X] [MeasurableSpace Y]
    [Countable Y] [MeasurableSingletonClass Y]
    (coordinate : X → Y) (hcoordinate : Measurable coordinate)
    (first second : Measure X)
    (hfiber : ∀ (value : Y) (target : Set X), MeasurableSet target →
      first (target ∩ coordinate ⁻¹' {value}) =
        second (target ∩ coordinate ⁻¹' {value})) :
    first = second := by
  ext target htarget
  have hcover : target = ⋃ value : Y, target ∩ coordinate ⁻¹' {value} := by
    ext x
    simp
  have hdisjoint : Pairwise (fun firstValue secondValue : Y ↦
      Disjoint (target ∩ coordinate ⁻¹' {firstValue})
        (target ∩ coordinate ⁻¹' {secondValue})) := by
    intro firstValue secondValue hne
    rw [Set.disjoint_left]
    intro x hxFirst hxSecond
    have hfirst : coordinate x = firstValue := by simpa using hxFirst.2
    have hsecond : coordinate x = secondValue := by simpa using hxSecond.2
    exact hne (hfirst.symm.trans hsecond)
  have hmeasurable (value : Y) :
      MeasurableSet (target ∩ coordinate ⁻¹' {value}) :=
    htarget.inter ((MeasurableSet.singleton value).preimage hcoordinate)
  rw [hcover, measure_iUnion hdisjoint hmeasurable,
    measure_iUnion hdisjoint hmeasurable]
  exact tsum_congr fun value ↦ hfiber value target htarget

/-! ## Exact values on one count/path fiber -/

/-- The genuine ordered shadow on one exact count/path fiber factors as the
finite-path probability times the corresponding renewal-arrival measure. -/
theorem orderedArrivalShadowMeasure_apply_inter_forgetTimes_fiber
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (word : ClockedFiniteWord State) (target : Set (TimedFiniteWord State))
    (htarget : MeasurableSet target) :
    orderedArrivalShadowMeasure frequency duration hfrequency initial kernel
        (target ∩ forgetTimes ⁻¹' {word}) =
      fixedStepPathPMF initial kernel word.1 word.2 *
        renewalOrderedTimeMeasure (frequency : ℝ)
          (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) word.1
          (insertTimes word ⁻¹' target) := by
  rcases word with ⟨steps, path⟩
  let pathEvent : Set (ℕ → State) :=
    {skeleton | finiteSkeletonPrefix steps skeleton = path}
  let elapsedTimeEvent : Set (ℕ → ℝ) :=
    {waits | elapsedCount waits (duration : ℝ) = steps ∧
      insertTimes (⟨steps, path⟩ : ClockedFiniteWord State)
        (arrivalPrefix steps waits) ∈ target}
  have hset : MeasurableSet
      (target ∩ forgetTimes ⁻¹'
        {(⟨steps, path⟩ : ClockedFiniteWord State)}) :=
    htarget.inter ((MeasurableSet.singleton _).preimage measurable_forgetTimes)
  have hpreimage :
      orderedArrivalShadow (State := State) (duration : ℝ) ⁻¹'
          (target ∩ forgetTimes ⁻¹'
            {(⟨steps, path⟩ : ClockedFiniteWord State)}) =
        pathEvent ×ˢ elapsedTimeEvent := by
    ext sample
    rcases sample with ⟨skeleton, waits⟩
    constructor
    · rintro ⟨htargetSample, hword⟩
      have hshadow : finiteWordShadow (State := State) (duration : ℝ)
          (skeleton, waits) =
            (⟨steps, path⟩ : ClockedFiniteWord State) := by
        change forgetTimes
          (orderedArrivalShadow (State := State) (duration : ℝ)
            (skeleton, waits)) =
              (⟨steps, path⟩ : ClockedFiniteWord State) at hword
        simpa only [forgetTimes_orderedArrivalShadow] using hword
      have hcount : elapsedCount waits (duration : ℝ) = steps := by
        exact congrArg Sigma.fst hshadow
      have hpath : finiteSkeletonPrefix steps skeleton = path := by
        have hmem : (skeleton, waits) ∈
            finiteWordShadow (State := State) (duration : ℝ) ⁻¹'
              {(⟨steps, path⟩ : ClockedFiniteWord State)} := by
          simpa using hshadow
        rw [finiteWordShadow_fiber] at hmem
        exact hmem.2
      have hordered :
          orderedArrivalShadow (State := State) (duration : ℝ)
              (skeleton, waits) =
            insertTimes (⟨steps, path⟩ : ClockedFiniteWord State)
              (arrivalPrefix steps waits) := by
        unfold orderedArrivalShadow
        rw [hshadow]
      exact ⟨hpath, hcount, by simpa [hordered] using htargetSample⟩
    · rintro ⟨hpath, hcount, htargetSample⟩
      have hshadow : finiteWordShadow (State := State) (duration : ℝ)
          (skeleton, waits) =
            (⟨steps, path⟩ : ClockedFiniteWord State) := by
        change (skeleton, waits) ∈
          finiteWordShadow (State := State) (duration : ℝ) ⁻¹'
            {(⟨steps, path⟩ : ClockedFiniteWord State)}
        rw [finiteWordShadow_fiber]
        exact ⟨hcount, hpath⟩
      have hordered :
          orderedArrivalShadow (State := State) (duration : ℝ)
              (skeleton, waits) =
            insertTimes (⟨steps, path⟩ : ClockedFiniteWord State)
              (arrivalPrefix steps waits) := by
        unfold orderedArrivalShadow
        rw [hshadow]
      refine ⟨by simpa [hordered] using htargetSample, ?_⟩
      change forgetTimes
        (orderedArrivalShadow (State := State) (duration : ℝ)
          (skeleton, waits)) =
            (⟨steps, path⟩ : ClockedFiniteWord State)
      simpa only [forgetTimes_orderedArrivalShadow] using hshadow
  have htime :
      waitSequenceMeasure (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)
          elapsedTimeEvent =
        renewalOrderedTimeMeasure (frequency : ℝ)
          (NNReal.coe_pos.mpr hfrequency) (duration : ℝ) steps
          (insertTimes (⟨steps, path⟩ : ClockedFiniteWord State) ⁻¹'
            target) := by
    rw [renewalOrderedTimeMeasure_apply
      (frequency := (frequency : ℝ))
      (hfrequency := NNReal.coe_pos.mpr hfrequency)
      (time := (duration : ℝ)) (steps := steps)
      (target := insertTimes
        (⟨steps, path⟩ : ClockedFiniteWord State) ⁻¹' target)
      (htarget.preimage (measurable_insertTimes _))]
    apply measure_congr
    exact (waitSequence_nonexplosive_ae
      (frequency : ℝ) (NNReal.coe_pos.mpr hfrequency)).mono fun waits hnonexplosive ↦
        propext <| and_congr
          (elapsedCount_eq_iff_mem_arrivalIntervalEvent hnonexplosive
            (NNReal.coe_nonneg duration) steps) Iff.rfl
  rw [orderedArrivalShadowMeasure,
    Measure.map_apply (measurable_orderedArrivalShadow (duration : ℝ)) hset,
    hpreimage]
  unfold infiniteClockedMeasure
  rw [Measure.prod_prod, htime,
    skeletonMeasure_finiteSkeletonPrefix_singleton,
    fixedStepPathPMF_apply]

omit [Nonempty State] [DecidableEq State]
    [MeasurableSpace State] [MeasurableSingletonClass State] in
/-- The sorted auxiliary-label law on one exact count/path fiber has the same
path factor, with the Poisson-weighted sorted-uniform time measure. -/
theorem sortedTimedFiniteWordMeasure_apply_inter_forgetTimes_fiber
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (word : ClockedFiniteWord State) (target : Set (TimedFiniteWord State))
    (htarget : MeasurableSet target) :
    sortedTimedFiniteWordMeasure frequency duration initial kernel
        (target ∩ forgetTimes ⁻¹' {word}) =
      fixedStepPathPMF initial kernel word.1 word.2 *
        poissonWeightedSortedTimeMeasure frequency duration word.1
          (insertTimes word ⁻¹' target) := by
  let fiberTarget := target ∩ forgetTimes ⁻¹' {word}
  have hfiberTarget : MeasurableSet fiberTarget :=
    htarget.inter ((MeasurableSet.singleton word).preimage measurable_forgetTimes)
  unfold sortedTimedFiniteWordMeasure
  rw [Measure.map_apply measurable_canonicalizeTimes hfiberTarget]
  unfold timedFiniteWordMeasure
  rw [Measure.comp_eq_sum_of_countable,
    Measure.sum_apply _ (hfiberTarget.preimage measurable_canonicalizeTimes)]
  rw [tsum_eq_single word]
  · rw [Measure.smul_apply, smul_eq_mul,
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure_apply_singleton
        word (MeasurableSet.singleton word),
      clockedFiniteWordPMF_apply, poissonClockCountPMF_apply,
      attachTimesKernel_apply,
      Measure.map_apply (measurable_insertTimes word)
        (hfiberTarget.preimage measurable_canonicalizeTimes)]
    have hpreimage :
        insertTimes word ⁻¹' (canonicalizeTimes ⁻¹' fiberTarget) =
          sortedTimes ⁻¹' (insertTimes word ⁻¹' target) := by
      ext times
      simp [fiberTarget, canonicalizeTimes, forgetTimes, insertTimes]
    rw [hpreimage]
    rw [← Measure.map_apply measurable_sortedTimes
      (htarget.preimage (measurable_insertTimes word))]
    unfold poissonWeightedSortedTimeMeasure
    rw [Measure.smul_apply, smul_eq_mul]
    ac_rfl
  · intro other hne
    rw [Measure.smul_apply, smul_eq_mul]
    have hzero : attachTimesKernel (State := State) duration other
        (canonicalizeTimes ⁻¹' fiberTarget) = 0 := by
      rw [attachTimesKernel_apply,
        Measure.map_apply (measurable_insertTimes other)
          (hfiberTarget.preimage measurable_canonicalizeTimes)]
      have hempty :
          insertTimes other ⁻¹' (canonicalizeTimes ⁻¹' fiberTarget) = ∅ := by
        ext times
        simp [fiberTarget, canonicalizeTimes, forgetTimes, insertTimes, hne]
      simp [hempty]
    change
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure {other} *
        attachTimesKernel (State := State) duration other
          (canonicalizeTimes ⁻¹' fiberTarget) = 0
    rw [hzero, mul_zero]

/-! ## Full generic and actual-system equalities -/

/-- Once the independently proved clock-only order-statistics theorem is
inserted, the genuine ordered exponential shadow equals the sorted timed-word
law as a measure on the full dependent timed carrier. -/
theorem orderedArrivalShadowMeasure_eq_sortedTimedFiniteWordMeasure
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    orderedArrivalShadowMeasure frequency duration hfrequency initial kernel =
      sortedTimedFiniteWordMeasure frequency duration initial kernel := by
  apply measure_eq_of_inter_fibers_eq forgetTimes measurable_forgetTimes
  intro word target htarget
  rw [orderedArrivalShadowMeasure_apply_inter_forgetTimes_fiber
      frequency duration hfrequency initial kernel word target htarget,
    sortedTimedFiniteWordMeasure_apply_inter_forgetTimes_fiber
      frequency duration initial kernel word target htarget,
    conditionalOrderStatisticsIdentity_all frequency duration hfrequency word.1]

/-- Expanded form of the generic equality: the right side is literally the
stable-sort pushforward of the finite timed-word law. -/
theorem orderedArrivalShadowMeasure_eq_map_canonicalizeTimes
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    orderedArrivalShadowMeasure frequency duration hfrequency initial kernel =
      Measure.map canonicalizeTimes
        (timedFiniteWordMeasure frequency duration initial kernel) := by
  simpa only [sortedTimedFiniteWordMeasure] using
    orderedArrivalShadowMeasure_eq_sortedTimedFiniteWordMeasure
      frequency duration hfrequency initial kernel

/-- The complete count/path word shadow agrees with the unsorted finite timed
law.  Sorting is absent because `forgetTimes` retains no auxiliary labels. -/
theorem orderedArrivalShadowMeasure_map_forgetTimes_eq_timedFiniteWordMeasure
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map forgetTimes
        (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
      Measure.map forgetTimes
        (timedFiniteWordMeasure frequency duration initial kernel) := by
  rw [orderedArrivalShadowMeasure_map_forgetTimes,
    timedFiniteWordMeasure_map_forgetTimes]

/-- The ordered shadow's count marginal is the same genuine Poisson law as the
finite timed-word construction. -/
theorem orderedArrivalShadowMeasure_map_count
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map TimedFiniteWordLaw.count
        (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
      ClockedOscillatorIncrementBound.poissonClockCountLaw frequency duration := by
  rw [← timedFiniteWordMeasure_map_count frequency duration initial kernel]
  change Measure.map (ClockedFiniteWordLaw.count ∘ forgetTimes)
      (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
    Measure.map (ClockedFiniteWordLaw.count ∘ forgetTimes)
      (timedFiniteWordMeasure frequency duration initial kernel)
  calc
    _ = Measure.map ClockedFiniteWordLaw.count
        (Measure.map forgetTimes
          (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel)) :=
      (Measure.map_map Measurable.of_discrete measurable_forgetTimes).symm
    _ = Measure.map ClockedFiniteWordLaw.count
        (Measure.map forgetTimes
          (timedFiniteWordMeasure frequency duration initial kernel)) := by
      rw [orderedArrivalShadowMeasure_map_forgetTimes_eq_timedFiniteWordMeasure
        frequency duration hfrequency initial kernel]
    _ = _ := Measure.map_map Measurable.of_discrete measurable_forgetTimes

/-- At each deterministic physical time, genuine ordered arrivals and the
sorted finite timed law have exactly the same state distribution. -/
theorem orderedArrivalShadowMeasure_map_stateAt_eq_timedFiniteWordMeasure
    (frequency duration : ℝ≥0) (hfrequency : 0 < frequency)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (time : ℝ) :
    Measure.map (fun timed : TimedFiniteWord State ↦ stateAt timed time)
        (orderedArrivalShadowMeasure frequency duration hfrequency initial kernel) =
      Measure.map (fun timed : TimedFiniteWord State ↦ stateAt timed time)
        (timedFiniteWordMeasure frequency duration initial kernel) := by
  rw [orderedArrivalShadowMeasure_eq_map_canonicalizeTimes
      frequency duration hfrequency initial kernel,
    Measure.map_map (TimedFiniteWordLaw.measurable_stateAt time)
      measurable_canonicalizeTimes]
  simp only [Function.comp_def, stateAt_canonicalizeTimes]

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- Exact actual-system specialization.  The clock, Gibbs initial law, and
uniformized kernel are definitionally the fields of the same parameter spine. -/
theorem actualOrderedArrivalShadowMeasure_eq_actualSortedTimedFiniteWordMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    actualOrderedArrivalShadowMeasure system level duration =
      actualSortedTimedFiniteWordMeasure system level duration := by
  simpa [actualOrderedArrivalShadowMeasure,
    actualSortedTimedFiniteWordMeasure, orderedArrivalShadowMeasure,
    sortedTimedFiniteWordMeasure, actualInfiniteClockedMeasure] using
    orderedArrivalShadowMeasure_eq_sortedTimedFiniteWordMeasure
      (system.clockFrequencyNN level) duration
      (by exact_mod_cast actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

/-- Expanded actual-system equality with the canonicalization pushforward
visible in the conclusion. -/
theorem actualOrderedArrivalShadowMeasure_eq_map_canonicalizeTimes
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    actualOrderedArrivalShadowMeasure system level duration =
      Measure.map canonicalizeTimes
        (timedFiniteWordMeasure (system.clockFrequencyNN level) duration
          (system.initial level) (system.kernel level)) := by
  simpa only [actualSortedTimedFiniteWordMeasure] using
    actualOrderedArrivalShadowMeasure_eq_actualSortedTimedFiniteWordMeasure
      system level duration

/-- Actual count/path shadow consequence. -/
theorem actualOrderedArrivalShadowMeasure_map_forgetTimes_eq_actualTimedMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map forgetTimes
        (actualOrderedArrivalShadowMeasure system level duration) =
      Measure.map forgetTimes
        (timedFiniteWordMeasure (system.clockFrequencyNN level) duration
          (system.initial level) (system.kernel level)) := by
  rw [actualOrderedArrivalShadowMeasure_map_forgetTimes,
    timedFiniteWordMeasure_map_forgetTimes]
  rfl

/-- Actual Poisson-count marginal at the canonical oscillator clock. -/
theorem actualOrderedArrivalShadowMeasure_map_count
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map TimedFiniteWordLaw.count
        (actualOrderedArrivalShadowMeasure system level duration) =
      ClockedOscillatorIncrementBound.poissonClockCountLaw
        (system.clockFrequencyNN level) duration := by
  simpa [actualOrderedArrivalShadowMeasure, orderedArrivalShadowMeasure,
    actualInfiniteClockedMeasure] using
    orderedArrivalShadowMeasure_map_count
      (system.clockFrequencyNN level) duration
      (by exact_mod_cast actualClockFrequency_positive system level)
      (system.initial level) (system.kernel level)

/-- Actual one-time state-distribution consequence.  This is a family of
one-time marginals, not a process-law or cadlag statement. -/
theorem actualOrderedArrivalShadowMeasure_map_stateAt_eq_actualTimedMeasure
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0)
    (time : ℝ) :
    Measure.map (fun timed : TimedFiniteWord (system.State level) ↦
        stateAt timed time)
        (actualOrderedArrivalShadowMeasure system level duration) =
      Measure.map (fun timed : TimedFiniteWord (system.State level) ↦
        stateAt timed time)
        (timedFiniteWordMeasure (system.clockFrequencyNN level) duration
          (system.initial level) (system.kernel level)) := by
  exact orderedArrivalShadowMeasure_map_stateAt_eq_timedFiniteWordMeasure
    (system.clockFrequencyNN level) duration
    (by exact_mod_cast actualClockFrequency_positive system level)
    (system.initial level) (system.kernel level) time

def orderedArrivalFiniteShadowEqualityScope : String :=
  "exact full-measure equality between the genuine finite-horizon ordered exponential-arrival shadow and the stable-sort pushforward of the finite Poisson-word law, with exact generic and actual-system count/path and one-time state marginals; no cross-horizon, restart, independent-increment, cadlag, tightness, or process-convergence theorem"

end

end OrderedArrivalFiniteShadowEquality

end Foundation.Rung0
