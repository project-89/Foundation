/-
Rung 0 — the Dynkin cancellation on the genuine Poisson-counted word law.

`FiniteGridDynkinMartingale` proves the rate-generator compensated observable
has zero expectation at each fixed skeleton length.  This module performs the
missing count mixture on `ClockedFiniteWordLaw`'s normalized joint PMF.  The
mixture is not justified by totalization: a finite-state, linear-in-count
bound and the proved first moment of the genuine Poisson law establish
integrability before the count fibers are rearranged.

The same skeleton observable is then transported through
`TimedFiniteWordLaw`'s forgetful map.  This preserves its entire distribution
and hence its zero expectation.  It is deliberately not called a
physical-time Dynkin formula: the attached exchangeable time labels are not
transition identities, and no occupation-integral identity is available in
the present timed-word construction.
-/
import Foundation.Rung0_Substrate.ActualTimedOscillatorBinding
import Mathlib.Probability.ProbabilityMassFunction.Integrals

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal NNReal Nat

namespace PoissonClockedDynkinLaw

open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open FiniteGridDynkinMartingale
open ClockedOscillatorIncrementBound
open ClockedFiniteWordLaw
open TimedFiniteWordLaw

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-! ## The random-count skeleton observable and its linear bound -/

/-- The exact rate-generator compensated skeleton observable, now evaluated
on a word whose transition count is itself random. -/
def clockedRateCompensated
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (word : ClockedFiniteWord State) : ℝ :=
  uniformizedRateCompensated rates clock observable word.2

/-- A finite absolute envelope for the endpoint observable. -/
def observableAbsoluteMass (observable : State → ℝ) : ℝ :=
  ∑ x, |observable x|

/-- A finite absolute envelope for one frequency-scaled generator term. -/
def scaledGeneratorAbsoluteMass
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ) : ℝ :=
  ∑ x, |rateGenerator rates observable x / clock.frequency|

/-- An explicit affine bound for a compensated word with `steps` transitions. -/
def compensatedLinearBound
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ) (steps : ℕ) : ℝ :=
  2 * observableAbsoluteMass observable +
    (steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable

omit [Nonempty State] [DecidableEq State] in
theorem observableAbsoluteMass_nonnegative (observable : State → ℝ) :
    0 ≤ observableAbsoluteMass observable := by
  exact Finset.sum_nonneg fun _ _ ↦ abs_nonneg _

omit [Nonempty State] [DecidableEq State] in
theorem scaledGeneratorAbsoluteMass_nonnegative
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ) :
    0 ≤ scaledGeneratorAbsoluteMass rates clock observable := by
  exact Finset.sum_nonneg fun _ _ ↦ abs_nonneg _

omit [Nonempty State] [DecidableEq State] in
theorem compensatedLinearBound_nonnegative
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ) (steps : ℕ) :
    0 ≤ compensatedLinearBound rates clock observable steps := by
  unfold compensatedLinearBound
  exact add_nonneg
    (mul_nonneg (by norm_num) (observableAbsoluteMass_nonnegative observable))
    (mul_nonneg (Nat.cast_nonneg steps)
      (scaledGeneratorAbsoluteMass_nonnegative rates clock observable))

/- The compensation is at most affine in the random transition count.  This
is the load-bearing estimate that licenses the Poisson mixture. -/
omit [Nonempty State] [DecidableEq State] in
theorem abs_uniformizedRateCompensated_le_linear {steps : ℕ}
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (path : FinitePath State steps) :
    |uniformizedRateCompensated rates clock observable path| ≤
      compensatedLinearBound rates clock observable steps := by
  have hobservable (x : State) :
      |observable x| ≤ observableAbsoluteMass observable := by
    exact Finset.single_le_sum (fun y _hy ↦ abs_nonneg (observable y))
      (Finset.mem_univ x)
  have hgenerator (x : State) :
      |rateGenerator rates observable x / clock.frequency| ≤
        scaledGeneratorAbsoluteMass rates clock observable := by
    exact Finset.single_le_sum
      (fun y _hy ↦ abs_nonneg (rateGenerator rates observable y / clock.frequency))
      (Finset.mem_univ x)
  have hsum :
      |∑ k : Fin steps,
          rateGenerator rates observable (path k.castSucc) / clock.frequency| ≤
        (steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable := by
    calc
      |∑ k : Fin steps,
          rateGenerator rates observable (path k.castSucc) / clock.frequency| ≤
          ∑ k : Fin steps,
            |rateGenerator rates observable (path k.castSucc) / clock.frequency| :=
        by
          simpa using
            (Finset.abs_sum_le_sum_abs
              (fun k : Fin steps ↦
                rateGenerator rates observable (path k.castSucc) / clock.frequency)
              Finset.univ)
      _ ≤ ∑ _k : Fin steps,
          scaledGeneratorAbsoluteMass rates clock observable := by
        exact Finset.sum_le_sum fun k _hk ↦ hgenerator (path k.castSucc)
      _ = (steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable := by
        simp
  unfold uniformizedRateCompensated compensatedLinearBound
  calc
    |observable (terminalState path) - observable (path 0) -
        ∑ k : Fin steps,
          rateGenerator rates observable (path k.castSucc) / clock.frequency| ≤
      |observable (terminalState path) - observable (path 0)| +
        |∑ k : Fin steps,
          rateGenerator rates observable (path k.castSucc) / clock.frequency| :=
      abs_sub _ _
    _ ≤ (|observable (terminalState path)| + |observable (path 0)|) +
        ((steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable) := by
      exact add_le_add (abs_sub _ _) hsum
    _ ≤ (observableAbsoluteMass observable + observableAbsoluteMass observable) +
        ((steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable) := by
      gcongr
      · exact hobservable (terminalState path)
      · exact hobservable (path 0)
    _ = 2 * observableAbsoluteMass observable +
        (steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable := by ring

omit [Nonempty State] [DecidableEq State] in
theorem abs_clockedRateCompensated_le_linear
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (word : ClockedFiniteWord State) :
    |clockedRateCompensated rates clock observable word| ≤
      compensatedLinearBound rates clock observable word.1 := by
  exact abs_uniformizedRateCompensated_le_linear rates clock observable word.2

/-! ## Integrability under the genuine Poisson-counted word law -/

/-- The natural-number coordinate is integrable under Mathlib's genuine
Poisson measure.  The proof uses Foundation's explicit first-moment series. -/
theorem integrable_natCast_poissonMeasure (parameter : ℝ≥0) :
    Integrable (fun steps : ℕ ↦ (steps : ℝ)) (poissonMeasure parameter) := by
  rw [integrable_poissonMeasure_iff]
  simpa [Real.norm_eq_abs, abs_of_nonneg, mul_comm, mul_left_comm, mul_assoc] using
    (poisson_mean_hasSum parameter).summable

omit [DecidableEq State] in
theorem integrable_compensatedLinearBound_poissonClock
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0) (observable : State → ℝ) :
    Integrable
      (compensatedLinearBound rates clock observable)
      (poissonClockCountLaw
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration) := by
  have hcount : Integrable (fun steps : ℕ ↦ (steps : ℝ))
      (poissonClockCountLaw
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration) := by
    simpa [poissonClockCountLaw, poissonClockParameter] using
      (integrable_natCast_poissonMeasure
        (⟨clock.frequency, (clock.frequency_positive rates).le⟩ * duration))
  have hconstant : Integrable
      (fun _steps : ℕ ↦ 2 * observableAbsoluteMass observable)
      (poissonClockCountLaw
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration) :=
    integrable_const _
  have hlinear := hcount.mul_const
    (scaledGeneratorAbsoluteMass rates clock observable)
  change Integrable
    (fun steps : ℕ ↦ 2 * observableAbsoluteMass observable +
      (steps : ℝ) * scaledGeneratorAbsoluteMass rates clock observable)
    (poissonClockCountLaw
      ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration)
  convert hconstant.add hlinear using 1

/-- The random-count compensator is genuinely integrable under the single
joint PMF on Poisson counts and conditional Markov words. -/
theorem integrable_clockedRateCompensated
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    Integrable (clockedRateCompensated rates clock observable)
      (clockedFiniteWordPMF
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates)).toMeasure := by
  let frequency : ℝ≥0 :=
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩
  let wordPMF := clockedFiniteWordPMF frequency duration initial (clock.kernel rates)
  have hboundOnCount :=
    integrable_compensatedLinearBound_poissonClock rates clock duration observable
  have hboundOnMap : Integrable
      (compensatedLinearBound rates clock observable)
      (Measure.map ClockedFiniteWordLaw.count wordPMF.toMeasure) := by
    rw [clockedFiniteWordPMF_toMeasure_map_count]
    exact hboundOnCount
  have hboundOnWords : Integrable
      (compensatedLinearBound rates clock observable ∘ ClockedFiniteWordLaw.count)
      wordPMF.toMeasure :=
    hboundOnMap.comp_measurable Measurable.of_discrete
  refine hboundOnWords.mono' Measurable.of_discrete.aestronglyMeasurable ?_
  filter_upwards with word
  simpa [Real.norm_eq_abs, Function.comp_apply, ClockedFiniteWordLaw.count] using
    (abs_clockedRateCompensated_le_linear rates clock observable word)

/-! ## Exact Poisson-mixture Dynkin cancellation -/

/-- Mixing the fixed-count Dynkin identity over the genuine Poisson word PMF
gives zero expectation of the exact random-count skeleton compensator. -/
theorem clockedRateCompensated_expectation_zero
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    (∫ word, clockedRateCompensated rates clock observable word
      ∂(clockedFiniteWordPMF
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates)).toMeasure) = 0 := by
  let frequency : ℝ≥0 :=
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩
  let wordPMF := clockedFiniteWordPMF frequency duration initial (clock.kernel rates)
  have hintegrable : Integrable (clockedRateCompensated rates clock observable)
      wordPMF.toMeasure := by
    exact integrable_clockedRateCompensated rates clock duration initial observable
  have hsummableNorm : Summable (fun word : ClockedFiniteWord State ↦
      (wordPMF word).toReal * ‖clockedRateCompensated rates clock observable word‖) := by
    rw [← Measure.sum_smul_dirac wordPMF.toMeasure] at hintegrable
    have h := hintegrable.summable_of_dirac
    simpa [PMF.toMeasure_apply_singleton] using h
  have hsummable : Summable (fun word : ClockedFiniteWord State ↦
      (wordPMF word).toReal • clockedRateCompensated rates clock observable word) := by
    apply Summable.of_norm
    simpa [norm_smul, Real.norm_eq_abs, abs_of_nonneg] using hsummableNorm
  rw [PMF.integral_eq_tsum wordPMF _
    (integrable_clockedRateCompensated rates clock duration initial observable)]
  rw [hsummable.tsum_sigma]
  rw [show (fun steps : ℕ ↦ ∑' path : FinitePath State steps,
      (wordPMF ⟨steps, path⟩).toReal •
        clockedRateCompensated rates clock observable ⟨steps, path⟩) = 0 by
    funext steps
    rw [tsum_fintype]
    dsimp only [wordPMF]
    simp_rw [clockedFiniteWordPMF_toReal, poissonClockedWordWeight]
    simp only [clockedRateCompensated, smul_eq_mul, mul_assoc]
    rw [← Finset.mul_sum,
      uniformizedRateCompensated_expectation_zero rates clock initial observable steps,
      mul_zero]
    rfl]
  exact tsum_zero

/-! ## Exact transport through the timed attachment -/

/-- The timed observable is still exactly the skeleton compensator; attachment
of exchangeable physical-time labels does not change its value. -/
def timedRateCompensated
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (observable : State → ℝ)
    (timed : TimedFiniteWord State) : ℝ :=
  clockedRateCompensated rates clock observable (forgetTimes timed)

/-- Attaching time labels preserves the entire distribution of the random-count
skeleton compensator. -/
theorem timedRateCompensated_map
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    Measure.map (timedRateCompensated rates clock observable)
        (timedFiniteWordMeasure
          ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
          initial (clock.kernel rates)) =
      Measure.map (clockedRateCompensated rates clock observable)
        (clockedFiniteWordPMF
          ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
          initial (clock.kernel rates)).toMeasure := by
  change Measure.map
      (clockedRateCompensated rates clock observable ∘ forgetTimes)
      (timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates)) = _
  rw [← Measure.map_map Measurable.of_discrete measurable_forgetTimes,
    timedFiniteWordMeasure_map_forgetTimes]

theorem integrable_timedRateCompensated
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    Integrable (timedRateCompensated rates clock observable)
      (timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates)) := by
  have hclocked :=
    integrable_clockedRateCompensated rates clock duration initial observable
  rw [← timedFiniteWordMeasure_map_forgetTimes
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
    initial (clock.kernel rates)] at hclocked
  exact hclocked.comp_measurable measurable_forgetTimes

/-- The timed attachment therefore has the same zero expectation.  This is an
expectation theorem for a transported skeleton observable, not an
occupation-integral Dynkin formula in physical time. -/
theorem timedRateCompensated_expectation_zero
    (rates : ReversibleSparseMarkovRates State)
    (clock : Clock rates) (duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    (∫ timed, timedRateCompensated rates clock observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) = 0 := by
  have hmap := MeasureTheory.integral_map
    (μ := timedFiniteWordMeasure
      ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
      initial (clock.kernel rates))
    (f := clockedRateCompensated rates clock observable)
    measurable_forgetTimes.aemeasurable
    Measurable.of_discrete.aestronglyMeasurable
  rw [timedFiniteWordMeasure_map_forgetTimes] at hmap
  calc
    (∫ timed, timedRateCompensated rates clock observable timed
      ∂(timedFiniteWordMeasure
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates))) =
        ∫ word, clockedRateCompensated rates clock observable word
          ∂(clockedFiniteWordPMF
            ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
            initial (clock.kernel rates)).toMeasure := by
      simpa [timedRateCompensated] using hmap.symm
    _ = 0 := clockedRateCompensated_expectation_zero
      rates clock duration initial observable

def poissonClockedDynkinLawScope : String :=
  "integrable exact rate-generator compensation on the genuine Poisson-count Markov-word PMF; zero expectation obtained by mixing the proved fixed-count cancellation; full distribution and expectation transport through timed attachment; skeleton compensation only—no occupation integral, transition-time identity, physical-time Dynkin formula, cadlag process, or process convergence"

end

end PoissonClockedDynkinLaw

/-! ## The canonical resting-point oscillator system -/

open ClockedFiniteWordLaw TimedFiniteWordLaw
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open PoissonClockedDynkinLaw

namespace OscillatorContinuumRestingPoint.Parameters

noncomputable section

variable {ObservableMode : Type*} [Fintype ObservableMode]

/-- The random-count observable carried by the resting-point system is its
already-defined exact periodic-grid compensator, with no replacement rates,
clock, initial law, kernel, or test observable. -/
def randomCountCompensated (system : Parameters ObservableMode) (level : ℕ)
    (word : ClockedFiniteWord (system.State level)) : ℝ :=
  system.compensated level word.2

/-- The resting-point compensator is exactly the generic random-count
rate-generator compensator for the system's actual sparse rates and canonical
clock.  In particular, the generator division is by that clock's genuine
uniformization frequency. -/
theorem randomCountCompensated_eq_clockedRateCompensated
    (system : Parameters ObservableMode) (level : ℕ)
    (word : ClockedFiniteWord (system.State level)) :
    randomCountCompensated system level word =
      clockedRateCompensated (system.rates level) (system.clock level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)) word := by
  letI : NeZero (dyadicResolution level) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive level)⟩
  simpa [randomCountCompensated, compensated, rates, clockedRateCompensated] using
    (dyadicPeriodicGridCompensated_eq_uniformizedRateCompensated
      system.sites level system.mobility system.beta system.coupling
      system.mobility_positive system.beta_positive (system.clock level)
      (system.observable.toPeriodicCoordinateFunction 4) word.2)

/-- Integrability of the exact resting-point compensator under the same joint
word PMF already used by the continuum-chain declaration. -/
theorem integrable_randomCountCompensated
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Integrable (randomCountCompensated system level)
      (system.wordPMF level duration).toMeasure := by
  rw [show randomCountCompensated system level =
      clockedRateCompensated (system.rates level) (system.clock level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)) by
    funext word
    exact randomCountCompensated_eq_clockedRateCompensated system level word]
  simpa [wordPMF, clockFrequencyNN, kernel] using
    (integrable_clockedRateCompensated
      (system.rates level) (system.clock level) duration (system.initial level)
      (restrictPeriodicObservable
        (system.observable.toPeriodicCoordinateFunction 4)))

/-- The canonical Gibbs-initialized, Poisson-counted oscillator compensator
has expectation exactly zero under the resting-point system's own word PMF. -/
theorem randomCountCompensated_expectation_zero
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    (∫ word, randomCountCompensated system level word
      ∂(system.wordPMF level duration).toMeasure) = 0 := by
  rw [show randomCountCompensated system level =
      clockedRateCompensated (system.rates level) (system.clock level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)) by
    funext word
    exact randomCountCompensated_eq_clockedRateCompensated system level word]
  simpa [wordPMF, clockFrequencyNN, kernel] using
    (PoissonClockedDynkinLaw.clockedRateCompensated_expectation_zero
      (system.rates level) (system.clock level) duration (system.initial level)
      (restrictPeriodicObservable
        (system.observable.toPeriodicCoordinateFunction 4)))

/-- The same actual-system observable pulled back to an auxiliary timed word. -/
def timedRandomCountCompensated
    (system : Parameters ObservableMode) (level : ℕ)
    (timed : TimedFiniteWord (system.State level)) : ℝ :=
  randomCountCompensated system level (forgetTimes timed)

theorem timedRandomCountCompensated_eq_timedRateCompensated
    (system : Parameters ObservableMode) (level : ℕ)
    (timed : TimedFiniteWord (system.State level)) :
    timedRandomCountCompensated system level timed =
      timedRateCompensated (system.rates level) (system.clock level)
        (restrictPeriodicObservable
          (system.observable.toPeriodicCoordinateFunction 4)) timed := by
  exact randomCountCompensated_eq_clockedRateCompensated
    system level (forgetTimes timed)

/-- The actual timed attachment preserves the complete distribution of the
canonical random-count compensator. -/
theorem timedRandomCountCompensated_map
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Measure.map (timedRandomCountCompensated system level)
        (ActualTimedOscillatorBinding.actualTimedMeasure system level duration) =
      Measure.map (randomCountCompensated system level)
        (system.wordPMF level duration).toMeasure := by
  change Measure.map
      (randomCountCompensated system level ∘ forgetTimes)
      (ActualTimedOscillatorBinding.actualTimedMeasure system level duration) = _
  rw [← Measure.map_map Measurable.of_discrete measurable_forgetTimes,
    ActualTimedOscillatorBinding.actualTimedMeasure_map_forgetTimes]

theorem integrable_timedRandomCountCompensated
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    Integrable (timedRandomCountCompensated system level)
      (ActualTimedOscillatorBinding.actualTimedMeasure system level duration) := by
  have hclocked := integrable_randomCountCompensated system level duration
  rw [← ActualTimedOscillatorBinding.actualTimedMeasure_map_forgetTimes] at hclocked
  exact hclocked.comp_measurable measurable_forgetTimes

/-- The actual timed law has the same exact zero expectation.  This remains a
transported skeleton-compensation theorem, not a physical-time occupation
integral identity. -/
theorem timedRandomCountCompensated_expectation_zero
    (system : Parameters ObservableMode) (level : ℕ) (duration : ℝ≥0) :
    (∫ timed, timedRandomCountCompensated system level timed
      ∂(ActualTimedOscillatorBinding.actualTimedMeasure system level duration)) = 0 := by
  have hmap := MeasureTheory.integral_map
    (μ := ActualTimedOscillatorBinding.actualTimedMeasure system level duration)
    (f := randomCountCompensated system level)
    measurable_forgetTimes.aemeasurable
    Measurable.of_discrete.aestronglyMeasurable
  rw [ActualTimedOscillatorBinding.actualTimedMeasure_map_forgetTimes] at hmap
  calc
    (∫ timed, timedRandomCountCompensated system level timed
      ∂(ActualTimedOscillatorBinding.actualTimedMeasure system level duration)) =
        ∫ word, randomCountCompensated system level word
          ∂(system.wordPMF level duration).toMeasure := by
      simpa [timedRandomCountCompensated] using hmap.symm
    _ = 0 := randomCountCompensated_expectation_zero system level duration

def randomCountDynkinSpecializationScope : String :=
  "same OscillatorContinuumRestingPoint.Parameters state, actual sparse dyadic Kuramoto rates, canonical uniformization clock and frequency, Gibbs initial law, kernel, Fourier observable, joint Poisson-count word PMF, and actual timed attachment; exact integrability and zero skeleton-compensator expectation; no physical-time occupation integral or process-level Dynkin claim"

end

end OscillatorContinuumRestingPoint.Parameters

end Foundation.Rung0
