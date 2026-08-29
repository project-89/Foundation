/-
Rung 0 — finite-horizon event times on the Poisson-clocked Markov word law.

`ClockedFiniteWordLaw` supplies one normalized law for a Poisson count and a
Markov skeleton having exactly that many transitions.  This module attaches,
conditionally on that word, `q` auxiliary-labeled independent
Lebesgue-uniform time points in `(0,T]`.  The labels are exchangeable and are
not transition identities: the chronological skeleton prefix is selected only
by the number of time points that have elapsed.  At `T = 0` the time fiber is
totalized by a Dirac mass at zero; all positive-count fibers then have zero mass
under the Poisson marginal.

The resulting probability measure forgets exactly to the clocked finite-word
law, hence its count marginal is exactly the genuine Poisson law.  Event times
are deliberately labeled rather than sorted: chronological evaluation needs
only the number of labels whose time has elapsed.

There is no projective family or infinite-horizon path law here.  In
particular, this module does not assert independent increments, a Markov
restart theorem, stopping-time control, tightness, or process convergence.
-/
import Foundation.Rung0_Substrate.ClockedFiniteWordLaw
import Mathlib.Probability.ConditionalProbability
import Mathlib.Probability.Kernel.Composition.MeasureComp
import Mathlib.Probability.ProductMeasure

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal NNReal Nat ProbabilityTheory

namespace TimedFiniteWordLaw

open ClockedFiniteWordLaw
open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization

noncomputable section

variable {State E : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- A clocked finite word together with `q` auxiliary-labeled physical time
points.  The exchangeable labels are not transition identities; chronological
order is recovered only by counting how many times have elapsed. -/
abbrev TimedFiniteWord (State : Type*) :=
  Σ word : ClockedFiniteWord State, Fin word.1 → ℝ

/-- Forget all physical times and retain the count and skeleton word. -/
def forgetTimes (timed : TimedFiniteWord State) : ClockedFiniteWord State :=
  timed.1

/-- The count coordinate of a timed word. -/
def count (timed : TimedFiniteWord State) : ℕ := timed.1.1

/-- The skeleton path carried by a timed word. -/
def path (timed : TimedFiniteWord State) : FinitePath State (count timed) :=
  timed.1.2

/-- The labeled event-time coordinates carried by a timed word. -/
def eventTimes (timed : TimedFiniteWord State) : Fin (count timed) → ℝ :=
  timed.2

/-- Insertion of a time tuple into the fiber over one clocked word. -/
def insertTimes (word : ClockedFiniteWord State) (times : Fin word.1 → ℝ) :
    TimedFiniteWord State :=
  ⟨word, times⟩

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_insertTimes (word : ClockedFiniteWord State) :
    Measurable (insertTimes word) := by
  exact Measurable.of_le_map (iInf_le _ word)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_forgetTimes :
    Measurable (forgetTimes : TimedFiniteWord State → ClockedFiniteWord State) := by
  intro s _hs
  rw [MeasurableSpace.measurableSet_iInf]
  intro word
  change MeasurableSet ((fun times : Fin word.1 → ℝ => word) ⁻¹' s)
  by_cases hword : word ∈ s <;> simp [hword]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_count :
    Measurable (count : TimedFiniteWord State → ℕ) :=
  Measurable.of_discrete.comp measurable_forgetTimes

/-- Lebesgue measure conditioned to `(0,T]`.  At the degenerate horizon
`T = 0`, use `δ₀` so every conditional time fiber remains a probability
measure. -/
noncomputable def intervalTimeLaw (duration : ℝ≥0) : Measure ℝ :=
  if 0 < duration then volume[| Set.Ioc 0 (duration : ℝ)] else Measure.dirac 0

instance intervalTimeLaw_isProbabilityMeasure (duration : ℝ≥0) :
    IsProbabilityMeasure (intervalTimeLaw duration) := by
  unfold intervalTimeLaw
  split_ifs with hduration
  · apply cond_isProbabilityMeasure_of_finite
    · simp [Real.volume_Ioc, hduration.ne']
    · simp [Real.volume_Ioc]
  · infer_instance

@[simp]
theorem intervalTimeLaw_zero : intervalTimeLaw 0 = Measure.dirac 0 := by
  simp [intervalTimeLaw]

/-- At a positive horizon the conditioned law assigns full mass to `(0,T]`.
This is a measure statement, not a restriction on the raw carrier. -/
theorem intervalTimeLaw_apply_Ioc (duration : ℝ≥0) (hduration : 0 < duration) :
    intervalTimeLaw duration (Set.Ioc 0 (duration : ℝ)) = 1 := by
  rw [intervalTimeLaw, if_pos hduration]
  apply cond_apply_self
  · simp [Real.volume_Ioc, hduration.ne']
  · simp [Real.volume_Ioc]

/-- Conditional on a count `q`, the labeled event times are independent copies
of the interval time law. -/
noncomputable def fixedCountTimeLaw (duration : ℝ≥0) (steps : ℕ) :
    Measure (Fin steps → ℝ) :=
  Measure.pi (fun _ : Fin steps => intervalTimeLaw duration)

theorem fixedCountTimeLaw_isProbabilityMeasure (duration : ℝ≥0) (steps : ℕ) :
    IsProbabilityMeasure (fixedCountTimeLaw duration steps) := by
  unfold fixedCountTimeLaw
  infer_instance

/-- Every coordinate of the fixed-count law has exactly the interval time law
as its marginal. -/
theorem fixedCountTimeLaw_map_eval (duration : ℝ≥0) (steps : ℕ) (i : Fin steps) :
    Measure.map (fun times : Fin steps → ℝ => times i)
        (fixedCountTimeLaw duration steps) =
      intervalTimeLaw duration := by
  exact (measurePreserving_eval
    (μ := fun _ : Fin steps => intervalTimeLaw duration) i).map_eq

/-- At a positive horizon, every labeled coordinate lies in `(0,T]` with
joint probability one. -/
theorem fixedCountTimeLaw_apply_times_mem_Ioc
    (duration : ℝ≥0) (steps : ℕ) (hduration : 0 < duration) :
    fixedCountTimeLaw duration steps
        {times | ∀ i, times i ∈ Set.Ioc 0 (duration : ℝ)} = 1 := by
  rw [fixedCountTimeLaw]
  have hset : {times : Fin steps → ℝ |
      ∀ i, times i ∈ Set.Ioc 0 (duration : ℝ)} =
      Set.univ.pi (fun _ : Fin steps => Set.Ioc 0 (duration : ℝ)) := by
    ext times
    simp
  rw [hset]
  rw [Measure.pi_pi]
  simp [intervalTimeLaw_apply_Ioc duration hduration]

/-- Given a clocked word, independently attach its fixed-count time tuple. -/
noncomputable def attachTimesKernel (duration : ℝ≥0) :
    Kernel (ClockedFiniteWord State) (TimedFiniteWord State) :=
  Kernel.ofFunOfCountable fun word =>
    (fixedCountTimeLaw duration word.1).map (insertTimes word)

instance attachTimesKernel_isMarkov (duration : ℝ≥0) :
    IsMarkovKernel (attachTimesKernel (State := State) duration) := by
  refine ⟨fun word => ?_⟩
  change IsProbabilityMeasure
    ((fixedCountTimeLaw duration word.1).map (insertTimes word))
  letI : IsProbabilityMeasure (fixedCountTimeLaw duration word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure duration word.1
  exact Measure.isProbabilityMeasure_map
    (measurable_insertTimes word).aemeasurable

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem attachTimesKernel_apply (duration : ℝ≥0)
    (word : ClockedFiniteWord State) :
    attachTimesKernel duration word =
      (fixedCountTimeLaw duration word.1).map (insertTimes word) := by
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- Mapping the attachment kernel through the forgetful projection is the
identity kernel on clocked words. -/
theorem attachTimesKernel_map_forgetTimes (duration : ℝ≥0) :
    (attachTimesKernel (State := State) duration).map forgetTimes = Kernel.id := by
  apply Kernel.ext
  intro word
  rw [Kernel.map_apply _ measurable_forgetTimes]
  rw [attachTimesKernel_apply, Measure.map_map measurable_forgetTimes
    (measurable_insertTimes word)]
  change (fixedCountTimeLaw duration word.1).map (fun _ => word) = Measure.dirac word
  letI : IsProbabilityMeasure (fixedCountTimeLaw duration word.1) :=
    fixedCountTimeLaw_isProbabilityMeasure duration word.1
  rw [Measure.map_const, measure_univ, one_smul]

/-- The finite-horizon timed-word measure obtained by attaching times to the
existing clocked finite-word PMF. -/
noncomputable def timedFiniteWordMeasure
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure (TimedFiniteWord State) :=
  attachTimesKernel duration ∘ₘ
    (clockedFiniteWordPMF frequency duration initial kernel).toMeasure

instance timedFiniteWordMeasure_isProbabilityMeasure
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    IsProbabilityMeasure
      (timedFiniteWordMeasure frequency duration initial kernel) := by
  unfold timedFiniteWordMeasure
  infer_instance

/-- The timed law packaged as a probability measure. -/
noncomputable def timedFiniteWordProbabilityMeasure
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ProbabilityMeasure (TimedFiniteWord State) :=
  ⟨timedFiniteWordMeasure frequency duration initial kernel, inferInstance⟩

omit [Nonempty State] [DecidableEq State] in
/-- Forgetting event times recovers exactly the existing common law on Poisson
counts and their corresponding Markov words. -/
theorem timedFiniteWordMeasure_map_forgetTimes
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map forgetTimes
        (timedFiniteWordMeasure frequency duration initial kernel) =
      (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  rw [timedFiniteWordMeasure, Measure.map_comp _ _ measurable_forgetTimes,
    attachTimesKernel_map_forgetTimes, Measure.id_comp]

omit [Nonempty State] [DecidableEq State] in
/-- Consequently, the count projection of the timed law is still exactly
Mathlib's genuine Poisson measure with parameter `frequency * duration`. -/
theorem timedFiniteWordMeasure_map_count
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map count
        (timedFiniteWordMeasure frequency duration initial kernel) =
      poissonClockCountLaw frequency duration := by
  change Measure.map (ClockedFiniteWordLaw.count ∘ forgetTimes)
      (timedFiniteWordMeasure frequency duration initial kernel) = _
  rw [← Measure.map_map Measurable.of_discrete measurable_forgetTimes,
    timedFiniteWordMeasure_map_forgetTimes,
    clockedFiniteWordPMF_toMeasure_map_count]

/-! ## Chronological evaluation without measurable sorting -/

/-- Number of labeled event times at or before `time`. -/
def elapsedCount (timed : TimedFiniteWord State) (time : ℝ) : ℕ :=
  ∑ i : Fin (count timed), if eventTimes timed i ≤ time then 1 else 0

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem elapsedCount_le (timed : TimedFiniteWord State) (time : ℝ) :
    elapsedCount timed time ≤ count timed := by
  unfold elapsedCount
  calc
    (∑ i : Fin (count timed), if eventTimes timed i ≤ time then 1 else 0) ≤
        ∑ _i : Fin (count timed), 1 := by
      apply Finset.sum_le_sum
      intro i _hi
      split_ifs <;> omega
    _ = count timed := by simp

/-- The skeleton state after all events whose labels have elapsed. -/
def stateAt (timed : TimedFiniteWord State) (time : ℝ) : State :=
  path timed ⟨elapsedCount timed time,
    Nat.lt_succ_of_le (elapsedCount_le timed time)⟩

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem elapsedCount_mono (timed : TimedFiniteWord State) :
    Monotone (elapsedCount timed) := by
  intro first second htime
  unfold elapsedCount
  apply Finset.sum_le_sum
  intro i _hi
  by_cases hi : eventTimes timed i ≤ first
  · simp [hi, hi.trans htime]
  · simp [hi]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_elapsedCount (time : ℝ) :
    Measurable (fun timed : TimedFiniteWord State => elapsedCount timed time) := by
  intro s hs
  rw [MeasurableSpace.measurableSet_iInf]
  intro word
  change MeasurableSet
    ((fun times : Fin word.1 → ℝ =>
      ∑ i : Fin word.1, if times i ≤ time then 1 else 0) ⁻¹' s)
  apply (Finset.measurable_fun_sum Finset.univ fun i _hi => ?_) hs
  exact Measurable.ite (measurableSet_le (measurable_pi_apply i) measurable_const)
    measurable_const measurable_const

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_stateAt_insertTimes [MeasurableSpace State]
    (word : ClockedFiniteWord State) (time : ℝ) :
    Measurable (fun times : Fin word.1 → ℝ =>
      stateAt (insertTimes word times) time) := by
  let select : ℕ → State := fun n =>
    if h : n < word.1 + 1 then word.2 ⟨n, h⟩ else word.2 0
  have hselect : Measurable select := measurable_of_countable select
  have helapsed : Measurable (fun times : Fin word.1 → ℝ =>
      elapsedCount (insertTimes word times) time) := by
    change Measurable (fun times : Fin word.1 → ℝ =>
      ∑ i : Fin word.1, if times i ≤ time then 1 else 0)
    apply Finset.measurable_fun_sum
    intro i _hi
    exact Measurable.ite (measurableSet_le (measurable_pi_apply i) measurable_const)
      measurable_const measurable_const
  have heq : (fun times : Fin word.1 → ℝ =>
      stateAt (insertTimes word times) time) =
      select ∘ (fun times : Fin word.1 → ℝ =>
        elapsedCount (insertTimes word times) time) := by
    funext times
    simp only [stateAt, path, insertTimes, count, Function.comp_apply, select]
    split_ifs with hlt
    · congr
    · exact (hlt (Nat.lt_succ_of_le
        (elapsedCount_le ⟨word, times⟩ time))).elim
  rw [heq]
  exact hselect.comp helapsed

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem measurable_stateAt [MeasurableSpace State] (time : ℝ) :
    Measurable (fun timed : TimedFiniteWord State => stateAt timed time) := by
  intro s hs
  rw [MeasurableSpace.measurableSet_iInf]
  intro word
  exact measurable_stateAt_insertTimes word time hs

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem elapsedCount_zero_of_positive_times (timed : TimedFiniteWord State)
    (hpositive : ∀ i, 0 < eventTimes timed i) :
    elapsedCount timed 0 = 0 := by
  unfold elapsedCount
  apply Finset.sum_eq_zero
  intro i _hi
  simp [not_le.mpr (hpositive i)]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem elapsedCount_duration_of_times_le (timed : TimedFiniteWord State)
    (duration : ℝ≥0) (hle : ∀ i, eventTimes timed i ≤ (duration : ℝ)) :
    elapsedCount timed duration = count timed := by
  unfold elapsedCount
  simp [hle]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem stateAt_zero_of_positive_times (timed : TimedFiniteWord State)
    (hpositive : ∀ i, 0 < eventTimes timed i) :
    stateAt timed 0 = path timed 0 := by
  simp [stateAt, elapsedCount_zero_of_positive_times timed hpositive]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
theorem stateAt_duration_of_times_le (timed : TimedFiniteWord State)
    (duration : ℝ≥0) (hle : ∀ i, eventTimes timed i ≤ (duration : ℝ)) :
    stateAt timed duration = path timed (Fin.last (count timed)) := by
  simp only [stateAt, elapsedCount_duration_of_times_le timed duration hle]
  congr

/-! ## Exact transport of the skeleton quadratic variation -/

/-- Squared jump variation is a skeleton observable; attaching physical times
does not alter its value. -/
def timedSquaredJumpVariation (embed : State → E)
    (timed : TimedFiniteWord State) : ℝ :=
  pathSquaredJumpVariation embed (path timed)

omit [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
/-- The entire distribution of squared skeleton jump variation is preserved by
the time attachment.  This is stronger than transporting only its expectation
and introduces no tie-sensitive chronological-jump claim. -/
theorem timedSquaredJumpVariation_map
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E) :
    Measure.map (timedSquaredJumpVariation embed)
        (timedFiniteWordMeasure frequency duration initial kernel) =
      Measure.map
        (fun word : ClockedFiniteWord State =>
          pathSquaredJumpVariation embed word.2)
        (clockedFiniteWordPMF frequency duration initial kernel).toMeasure := by
  change Measure.map
      ((fun word : ClockedFiniteWord State =>
        pathSquaredJumpVariation embed word.2) ∘ forgetTimes)
      (timedFiniteWordMeasure frequency duration initial kernel) = _
  rw [← Measure.map_map Measurable.of_discrete measurable_forgetTimes,
    timedFiniteWordMeasure_map_forgetTimes]

omit [NormedSpace ℝ E] in
/-- Exact distribution transport together with the already-proved expectation
bound for that skeleton distribution.  The expectation is not redefined from
the event times: it is justified here by the first conjunct's pushforward
identity. -/
theorem timedSquaredJumpVariation_transport
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh) :
    Measure.map (timedSquaredJumpVariation embed)
          (timedFiniteWordMeasure
            ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
            initial (clock.kernel rates)) =
        Measure.map
          (fun word : ClockedFiniteWord State =>
            pathSquaredJumpVariation embed word.2)
          (clockedFiniteWordPMF
            ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
            initial (clock.kernel rates)).toMeasure ∧
      ClockedFiniteWordLaw.expectedSquaredJumpVariation
          ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
          initial (clock.kernel rates) embed ≤
        clock.frequency * duration * mesh ^ 2 := by
  exact ⟨timedSquaredJumpVariation_map _ _ _ _ _,
    ClockedFiniteWordLaw.expectedSquaredJumpVariation_le
      rates clock duration initial embed mesh hmesh hjump⟩

def timedFiniteWordLawScope : String :=
  "finite-horizon probability law obtained by attaching iid Lebesgue-conditioned times to the genuine Poisson-count Markov word; exact forgetful and Poisson count marginals; measurable monotone elapsed-count evaluations; exact skeleton-QV distribution transport; no independent increments, projective family, Markov restart, cadlag path carrier, stopping-time theorem, tightness, or process convergence"

end

end TimedFiniteWordLaw

end Foundation.Rung0
