/-
Rung 0 — one probability law for a Poisson-clocked finite Markov word.

The clocked increment module proves normalization separately in the count and
fixed-length path coordinates, then uses their product only as a scalar weight.
Here those two coordinates are assembled into an actual PMF on the dependent
sum of all finite word lengths.  Its count projection is definitionally tied
back to the genuine Poisson measure, and the previous quadratic-variation
bound is transported to an expectation computed from this single law.

There are deliberately no event times in this carrier.  Consequently this file
does not assert independent increments, a cadlag path law, stopping-time
control, tightness, or process convergence.
-/
import Foundation.Rung0_Substrate.ClockedOscillatorIncrementBound
import Mathlib.Probability.ProbabilityMassFunction.Constructions

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory
open scoped BigOperators ENNReal NNReal Nat

namespace ClockedFiniteWordLaw

open ClockedOscillatorIncrementBound
open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization

noncomputable section

variable {State E : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- A count together with a skeleton word having exactly that many transitions. -/
abbrev ClockedFiniteWord (State : Type*) := Σ q : ℕ, FinitePath State q

/-- The normalized conditional law of a Markov word at a fixed transition count. -/
noncomputable def fixedStepPathPMF
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    PMF (FinitePath State steps) :=
  PMF.ofFintype
    (fun path ↦ ENNReal.ofReal (pathProbability initial kernel path)) (by
      rw [← ENNReal.ofReal_sum_of_nonneg
        (fun path _ ↦ pathProbability_nonnegative initial kernel path),
        SparseOscillatorFluctuationTheorem.pathProbability_total]
      norm_num)

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem fixedStepPathPMF_apply
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ)
    (path : FinitePath State steps) :
    fixedStepPathPMF initial kernel steps path =
      ENNReal.ofReal (pathProbability initial kernel path) := by
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- Fixed-count word normalization, exposed in real weights as used by the
finite-word fluctuation theorems. -/
theorem fixedStepPathPMF_real_total
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    (∑ path : FinitePath State steps,
      (fixedStepPathPMF initial kernel steps path).toReal) = 1 := by
  simp_rw [fixedStepPathPMF_apply,
    ENNReal.toReal_ofReal (pathProbability_nonnegative initial kernel _)]
  exact SparseOscillatorFluctuationTheorem.pathProbability_total initial kernel steps

/-- The genuine Poisson count measure, viewed as a PMF without changing its
singleton masses. -/
noncomputable def poissonClockCountPMF (frequency duration : ℝ≥0) : PMF ℕ :=
  (poissonClockCountLaw frequency duration).toPMF

@[simp]
theorem poissonClockCountPMF_apply (frequency duration : ℝ≥0) (steps : ℕ) :
    poissonClockCountPMF frequency duration steps =
      poissonClockCountLaw frequency duration {steps} := by
  rfl

/-- The joint law on all clock counts and their corresponding finite words. -/
noncomputable def clockedFiniteWordPMF
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) : PMF (ClockedFiniteWord State) := by
  refine ⟨fun word ↦
    poissonClockCountPMF frequency duration word.1 *
      fixedStepPathPMF initial kernel word.1 word.2, ?_⟩
  apply ENNReal.summable.hasSum_iff.2
  change (∑' word : Σ q : ℕ, FinitePath State q,
    poissonClockCountPMF frequency duration word.1 *
      fixedStepPathPMF initial kernel word.1 word.2) = 1
  rw [ENNReal.tsum_sigma']
  convert PMF.tsum_coe (poissonClockCountPMF frequency duration) using 1
  apply tsum_congr
  intro steps
  simp only
  rw [ENNReal.tsum_mul_left, PMF.tsum_coe, mul_one]

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem clockedFiniteWordPMF_apply
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (word : ClockedFiniteWord State) :
    clockedFiniteWordPMF frequency duration initial kernel word =
      poissonClockCountPMF frequency duration word.1 *
        fixedStepPathPMF initial kernel word.1 word.2 := by
  rfl

omit [Nonempty State] [DecidableEq State] in
/-- The mass in the count-`q` fiber is exactly the genuine Poisson singleton
mass.  This is the point-mass form of the count-marginal theorem below. -/
theorem clockedFiniteWordPMF_count_fiber_mass
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    (∑ path : FinitePath State steps,
      clockedFiniteWordPMF frequency duration initial kernel ⟨steps, path⟩) =
      poissonClockCountLaw frequency duration {steps} := by
  simp only [clockedFiniteWordPMF_apply]
  rw [← Finset.mul_sum]
  have htotal := PMF.tsum_coe (fixedStepPathPMF initial kernel steps)
  rw [tsum_fintype] at htotal
  rw [htotal, mul_one, poissonClockCountPMF_apply]

/-- The count-coordinate projection. -/
def count (word : ClockedFiniteWord State) : ℕ := word.1

instance clockedFiniteWordMeasurableSpace :
    MeasurableSpace (ClockedFiniteWord State) := ⊤

instance clockedFiniteWordMeasurableSingletonClass :
    MeasurableSingletonClass (ClockedFiniteWord State) :=
  by infer_instance

omit [Nonempty State] [DecidableEq State] in
/-- At the PMF level, forgetting the word leaves exactly the Poisson count PMF. -/
theorem clockedFiniteWordPMF_map_count
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    (clockedFiniteWordPMF frequency duration initial kernel).map count =
      poissonClockCountPMF frequency duration := by
  classical
  apply PMF.ext
  intro steps
  rw [PMF.map_apply]
  simp only [count]
  rw [ENNReal.tsum_sigma']
  rw [tsum_eq_single steps]
  · simp only [clockedFiniteWordPMF_apply, if_pos]
    rw [ENNReal.tsum_mul_left]
    have htotal := PMF.tsum_coe (fixedStepPathPMF initial kernel steps)
    rw [htotal, mul_one]
  · intro other hother
    have hne : steps ≠ other := Ne.symm hother
    simp only [hne, if_false, tsum_zero]

omit [Nonempty State] [DecidableEq State] in
/-- The same marginal statement as an equality of measures: the common word
law pushes forward to Mathlib's genuine Poisson measure. -/
theorem clockedFiniteWordPMF_toMeasure_map_count
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    Measure.map count
        (clockedFiniteWordPMF frequency duration initial kernel).toMeasure =
      poissonClockCountLaw frequency duration := by
  calc
    Measure.map count
        (clockedFiniteWordPMF frequency duration initial kernel).toMeasure =
        ((clockedFiniteWordPMF frequency duration initial kernel).map count).toMeasure := by
          exact PMF.toMeasure_map
            (f := count) (clockedFiniteWordPMF frequency duration initial kernel)
            Measurable.of_discrete
    _ = (poissonClockCountPMF frequency duration).toMeasure := by
      rw [clockedFiniteWordPMF_map_count]
    _ = poissonClockCountLaw frequency duration := by
      exact Measure.toPMF_toMeasure _

/-- The common law packaged as a probability measure. -/
noncomputable def clockedFiniteWordProbabilityMeasure
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) :
    ProbabilityMeasure (ClockedFiniteWord State) :=
  ⟨(clockedFiniteWordPMF frequency duration initial kernel).toMeasure, inferInstance⟩

omit [Nonempty State] [DecidableEq State] in
/-- Real mass of a joint atom, exactly recovering the older scalar word weight. -/
theorem clockedFiniteWordPMF_toReal
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ)
    (path : FinitePath State steps) :
    (clockedFiniteWordPMF frequency duration initial kernel ⟨steps, path⟩).toReal =
      poissonClockedWordWeight frequency duration initial kernel path := by
  rw [clockedFiniteWordPMF_apply, ENNReal.toReal_mul,
    poissonClockCountPMF_apply, fixedStepPathPMF_apply,
    ENNReal.toReal_ofReal (pathProbability_nonnegative initial kernel path)]
  rfl

/-- Expected squared-jump variation under the single dependent-sum PMF,
written by its disjoint count fibers. -/
noncomputable def expectedSquaredJumpVariation
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E) : ℝ :=
  ∑' steps : ℕ, ∑ path : FinitePath State steps,
    (clockedFiniteWordPMF frequency duration initial kernel ⟨steps, path⟩).toReal *
      pathSquaredJumpVariation embed path

omit [NormedSpace ℝ E] in
/-- The PMF expectation is exactly the scalar Poisson mixture previously used
to prove the clocked variation estimate. -/
theorem expectedSquaredJumpVariation_eq_poissonClocked
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) :
    expectedSquaredJumpVariation
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates) embed =
      poissonClockedExpectedSquaredJumpVariation rates clock duration initial embed := by
  unfold expectedSquaredJumpVariation poissonClockedExpectedSquaredJumpVariation
  apply tsum_congr
  intro steps
  apply Finset.sum_congr rfl
  intro path _hpath
  rw [clockedFiniteWordPMF_toReal]

omit [NormedSpace ℝ E] in
/-- The unconditional variation bound now lives on the same normalized law
whose count marginal is Poisson. -/
theorem expectedSquaredJumpVariation_le
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh) :
    expectedSquaredJumpVariation
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates) embed ≤
      clock.frequency * duration * mesh ^ 2 := by
  rw [expectedSquaredJumpVariation_eq_poissonClocked]
  exact poissonClockedExpectedSquaredJumpVariation_le
    rates clock duration initial embed mesh hmesh hjump

def clockedFiniteWordLawScope : String :=
  "normalized PMF on the dependent sum of Poisson counts and fixed-count Markov words; exact Poisson count pushforward; clocked squared-jump expectation and frequency*duration*mesh^2 bound on that one law; no event times, independent increments, stopping-time modulus, tightness, or process convergence"

end

end ClockedFiniteWordLaw

end Foundation.Rung0
