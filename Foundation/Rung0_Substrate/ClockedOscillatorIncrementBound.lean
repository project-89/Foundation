/-
Rung 0 — clock-aware quadratic-variation estimates for uniformized oscillator chains.

The existing finite Dynkin algebra has an exact uniformization frequency but no
continuous-time clock.  This file adds the strongest process estimate that can
be closed without inventing a stopping-time theory: an exact q-step expected
squared-jump variation bound, its rate-generator scaling, and a genuine Poisson
count marginal for clocked finite words.  The q factor is load-bearing.

This is not yet path-law tightness.  Turning the proved Poisson-clock first
moment estimate into an Aldous or Kolmogorov modulus still requires an
independent-increment construction on a common path space, a uniform
diffusion-scale clock bound, and control of the predictable drift.
Deterministic total variation is explicitly not used as a tightness estimate.
-/
import Foundation.Rung0_Substrate.OscillatorPathTightness
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding
import Foundation.Rung0_Substrate.ModeMap
import Mathlib.Probability.Distributions.Poisson.Basic

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory
open ProbabilityTheory
open scoped BigOperators ENNReal NNReal Nat

namespace ClockedOscillatorIncrementBound

open FiniteMarkovThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseUniformization
open FiniteGridDynkinMartingale
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open PeriodicPhaseGridRemainder

noncomputable section

/-! ## Seam-safe chord geometry -/

/-- Unit-phasor embedding and its seam-safe chord distance. -/
def phasePhasor (theta : ℝ) : ℂ := Complex.exp (Complex.I * theta)

def phaseChord (theta phi : ℝ) : ℝ := ‖phasePhasor theta - phasePhasor phi‖

theorem phaseChord_nonnegative (theta phi : ℝ) : 0 ≤ phaseChord theta phi :=
  norm_nonneg _

theorem phaseChord_symm (theta phi : ℝ) : phaseChord theta phi = phaseChord phi theta := by
  simp [phaseChord, norm_sub_rev]

/-- Arc length controls chord length. -/
theorem phaseChord_le_abs_sub (theta phi : ℝ) :
    phaseChord theta phi ≤ |theta - phi| := by
  simpa [phaseChord, phasePhasor] using expI_dist_le 1 theta phi

/-- One raw mesh step has chord at most its positive arc length. -/
theorem phaseChord_step_le {mesh : ℝ} (hmesh : 0 ≤ mesh) (theta : ℝ) :
    phaseChord theta (theta + mesh) ≤ mesh := by
  have h := phaseChord_le_abs_sub theta (theta + mesh)
  simpa [abs_of_nonneg hmesh] using h

/-- Adding any integer winding of `2π` to the second phase changes no chord. -/
theorem phaseChord_add_int_period_right (theta phi : ℝ) (winding : ℤ) :
    phaseChord theta (phi + (winding : ℝ) * phasePeriod) = phaseChord theta phi := by
  have hexp : phasePhasor (phi + (winding : ℝ) * phasePeriod) = phasePhasor phi := by
    unfold phasePhasor
    simp only [phasePeriod]
    push_cast
    rw [show Complex.I * ((phi : ℂ) + (winding : ℂ) * (2 * (Real.pi : ℂ))) =
        Complex.I * phi + (winding : ℂ) * (2 * Real.pi * Complex.I) by
      ring]
    rw [Complex.exp_add, Complex.exp_int_mul_two_pi_mul_I, mul_one]
  simp [phaseChord, hexp]

/-- Every stored cyclic successor, including the wrap from the last grid point
to zero, has chord at most one mesh. -/
theorem cyclicSucc_phaseChord_le {resolution : ℕ} (hresolution : 0 < resolution)
    (phase : Fin resolution) :
    phaseChord (cyclicPhaseValue resolution phase)
        (cyclicPhaseValue resolution (cyclicSucc hresolution phase)) ≤
      cyclicPhaseMesh resolution := by
  let witness := cyclicForwardWoundRepresentative hresolution phase
  rw [witness.stored_eq]
  rw [phaseChord_add_int_period_right]
  exact phaseChord_step_le (cyclicPhaseMesh_positive hresolution).le _

/-! ## Exact finite-word quadratic variation -/

variable {State E : Type*} [Fintype State] [Nonempty State] [DecidableEq State]
variable [NormedAddCommGroup E] [NormedSpace ℝ E]

/-- Conditional second moment of one embedded Markov step. -/
def oneStepSquaredIncrement
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E) (x : State) : ℝ :=
  ∑ y, kernel.transition x y * ‖embed y - embed x‖ ^ 2

/-- Sum of squared embedded jumps along a finite word. -/
def pathSquaredJumpVariation {steps : ℕ} (embed : State → E)
    (path : FinitePath State steps) : ℝ :=
  ∑ k : Fin steps, ‖embed (path k.succ) - embed (path k.castSucc)‖ ^ 2

omit [Fintype State] [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
theorem pathSquaredJumpVariation_nonnegative {steps : ℕ} (embed : State → E)
    (path : FinitePath State steps) : 0 ≤ pathSquaredJumpVariation embed path := by
  exact Finset.sum_nonneg fun _ _ ↦ sq_nonneg _

omit [Fintype State] [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
theorem pathSquaredJumpVariation_snoc {steps : ℕ} (embed : State → E)
    (path : FinitePath State steps) (next : State) :
    pathSquaredJumpVariation embed (snocPath path next) =
      pathSquaredJumpVariation embed path +
        ‖embed next - embed (terminalState path)‖ ^ 2 := by
  unfold pathSquaredJumpVariation
  rw [Fin.sum_univ_castSucc]
  congr 1
  · apply Finset.sum_congr rfl
    intro k _hk
    have hi : k.castSucc.succ = (k.succ).castSucc := by ext; rfl
    rw [hi, snocPath_castSucc]
    rw [snocPath_castSucc]
  · simp [terminalState]

/-- Expected squared-jump variation under the normalized q-step path law. -/
def expectedSquaredJumpVariation {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E) : ℝ :=
  ∑ path : FinitePath State steps,
    pathProbability initial kernel path * pathSquaredJumpVariation embed path

omit [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
theorem prefix_expectedSquaredJumpVariation_snoc {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E)
    (path : FinitePath State steps) :
    (∑ next, pathProbability initial kernel (snocPath path next) *
        pathSquaredJumpVariation embed (snocPath path next)) =
      pathProbability initial kernel path * pathSquaredJumpVariation embed path +
        pathProbability initial kernel path *
          oneStepSquaredIncrement kernel embed (terminalState path) := by
  simp_rw [sparsePathProbability_snocPath, pathSquaredJumpVariation_snoc]
  unfold oneStepSquaredIncrement
  rw [Finset.mul_sum]
  calc
    (∑ next, (pathProbability initial kernel path *
        kernel.transition (terminalState path) next) *
        (pathSquaredJumpVariation embed path +
          ‖embed next - embed (terminalState path)‖ ^ 2)) =
      (∑ next, pathProbability initial kernel path *
          kernel.transition (terminalState path) next *
          pathSquaredJumpVariation embed path) +
        ∑ next, pathProbability initial kernel path *
          (kernel.transition (terminalState path) next *
            ‖embed next - embed (terminalState path)‖ ^ 2) := by
      rw [← Finset.sum_add_distrib]
      apply Finset.sum_congr rfl
      intro next _hnext
      ring
    _ = _ := by
      rw [← Finset.sum_mul, ← Finset.mul_sum, kernel.row_total]
      ring

omit [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
/-- Exact q-to-q+1 recursion.  This is the stochastic replacement for the
deterministic total-variation estimate. -/
theorem expectedSquaredJumpVariation_succ {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E) :
    expectedSquaredJumpVariation initial kernel embed (steps := steps + 1) =
      expectedSquaredJumpVariation initial kernel embed (steps := steps) +
        ∑ path : FinitePath State steps,
          pathProbability initial kernel path *
            oneStepSquaredIncrement kernel embed (terminalState path) := by
  unfold expectedSquaredJumpVariation
  rw [Fintype.sum_equiv (pathSnocEquiv steps)
    (fun path : FinitePath State (steps + 1) ↦
      pathProbability initial kernel path * pathSquaredJumpVariation embed path)
    (fun pair : FinitePath State steps × State ↦
      pathProbability initial kernel (snocPath pair.1 pair.2) *
        pathSquaredJumpVariation embed (snocPath pair.1 pair.2))]
  · rw [Fintype.sum_prod_type]
    simp_rw [prefix_expectedSquaredJumpVariation_snoc]
    rw [Finset.sum_add_distrib]
  · intro path
    have hpath :
        snocPath ((pathSnocEquiv steps) path).1 ((pathSnocEquiv steps) path).2 = path := by
      exact (pathSnocEquiv steps).left_inv path
    rw [hpath]

omit [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
/-- A uniform one-step second-moment bound yields the exact q-dependent bound
`q*c`, rather than a q-free claim or a deterministic `q²` total-variation bound. -/
theorem expectedSquaredJumpVariation_le_steps_mul
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (embed : State → E)
    (c : ℝ)
    (hone : ∀ x, oneStepSquaredIncrement kernel embed x ≤ c) :
    ∀ steps,
      expectedSquaredJumpVariation initial kernel embed (steps := steps) ≤ steps * c := by
  intro steps
  induction steps with
  | zero => simp [expectedSquaredJumpVariation, pathSquaredJumpVariation]
  | succ steps ih =>
      rw [expectedSquaredJumpVariation_succ]
      have hterm :
          (∑ path : FinitePath State steps,
            pathProbability initial kernel path *
              oneStepSquaredIncrement kernel embed (terminalState path)) ≤ c := by
        calc
          _ ≤ ∑ path : FinitePath State steps,
              pathProbability initial kernel path * c := by
            apply Finset.sum_le_sum
            intro path _hpath
            exact mul_le_mul_of_nonneg_left (hone _) (pathProbability_nonnegative _ _ _)
          _ = c := by
            rw [← Finset.sum_mul,
              SparseOscillatorFluctuationTheorem.pathProbability_total, one_mul]
      push_cast
      nlinarith

/-! ## Uniformization and diffusion-scale clock accounting -/

/-- Rate-weighted embedded quadratic variation. -/
def rateSquaredIncrement
    (rates : ReversibleSparseMarkovRates State) (embed : State → E) (x : State) : ℝ :=
  ∑ y, rates.rate x y * ‖embed y - embed x‖ ^ 2

omit [NormedSpace ℝ E] in
theorem uniformized_oneStepSquaredIncrement_mul_frequency
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (embed : State → E) (x : State) :
    clock.frequency * oneStepSquaredIncrement (clock.kernel rates) embed x =
      rateSquaredIncrement rates embed x := by
  unfold oneStepSquaredIncrement rateSquaredIncrement
  rw [Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro y _hy
  by_cases hxy : x = y
  · subst y
    simp [rates.diagonal_zero]
  · rw [clock.transition_of_ne rates hxy]
    field_simp [ne_of_gt (clock.frequency_positive rates)]

omit [Nonempty State] [DecidableEq State] [NormedSpace ℝ E] in
/-- If every supported rate jump has norm at most `mesh`, the rate quadratic
variation is bounded by outgoing rate times `mesh²`. -/
theorem rateSquaredIncrement_le_outgoingRate_mul_sq
    (rates : ReversibleSparseMarkovRates State) (embed : State → E)
    (mesh : ℝ) (hmesh : 0 ≤ mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh)
    (x : State) :
    rateSquaredIncrement rates embed x ≤ outgoingRate rates x * mesh ^ 2 := by
  unfold rateSquaredIncrement outgoingRate
  rw [Finset.sum_mul]
  apply Finset.sum_le_sum
  intro y _hy
  by_cases hrate : rates.rate x y = 0
  · simp [hrate]
  · have hratepos : 0 < rates.rate x y :=
      lt_of_le_of_ne (rates.nonnegative x y) (Ne.symm hrate)
    have hnorm := hjump x y hratepos
    have hsq : ‖embed y - embed x‖ ^ 2 ≤ mesh ^ 2 := by nlinarith [norm_nonneg (embed y - embed x)]
    exact mul_le_mul_of_nonneg_left hsq (rates.nonnegative x y)

omit [NormedSpace ℝ E] in
/-- Under any valid uniformization clock, a single skeleton step has second
moment strictly below `mesh²`; self-loops contribute zero. -/
theorem uniformized_oneStepSquaredIncrement_lt_sq
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (embed : State → E) (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh)
    (x : State) :
    oneStepSquaredIncrement (clock.kernel rates) embed x < mesh ^ 2 := by
  have hrate := rateSquaredIncrement_le_outgoingRate_mul_sq rates embed mesh hmesh.le hjump x
  have hout : outgoingRate rates x * mesh ^ 2 < clock.frequency * mesh ^ 2 :=
    mul_lt_mul_of_pos_right (clock.dominates x) (sq_pos_of_pos hmesh)
  have hscaled := uniformized_oneStepSquaredIncrement_mul_frequency rates clock embed x
  have hstrict := hrate.trans_lt hout
  nlinarith [clock.frequency_positive rates]

omit [NormedSpace ℝ E] in
/-- q-step skeleton estimate at the actual clock frequency.  The clock rate
does not disappear: q itself is the Poisson-distributed event count. -/
theorem uniformized_expectedSquaredJumpVariation_lt_steps_mul_sq
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (initial : StrictProbabilityDistribution State) (embed : State → E)
    (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh) :
    ∀ steps,
      expectedSquaredJumpVariation initial (clock.kernel rates) embed (steps := steps) ≤
        steps * mesh ^ 2 := by
  apply expectedSquaredJumpVariation_le_steps_mul initial (clock.kernel rates) embed
    (mesh ^ 2)
  intro x
  exact (uniformized_oneStepSquaredIncrement_lt_sq rates clock embed mesh hmesh hjump x).le

/-! ## Genuine Poisson count marginal and the remaining tightness seam -/

/-- The first moment of the genuine Poisson count law.  The proof shifts the
exponential series and therefore does not assume a black-box moment oracle. -/
theorem poisson_mean_hasSum (r : ℝ≥0) :
    HasSum (fun n : ℕ => (n : ℝ) *
      (Real.exp (-(r : ℝ)) * (r : ℝ) ^ n / (n)!)) (r : ℝ) := by
  have hbase := (hasSum_one_poissonMeasure r).mul_left (r : ℝ)
  have hshift :
      HasSum
        (fun n : ℕ => ((n + 1 : ℕ) : ℝ) *
          (Real.exp (-(r : ℝ)) * (r : ℝ) ^ (n + 1) / (n + 1)!))
        (r : ℝ) := by
    convert hbase using 1
    · funext n
      rw [Nat.factorial_succ, Nat.cast_mul, Nat.cast_add, Nat.cast_one, pow_succ]
      have hfac : (0 : ℝ) < (n.factorial : ℝ) := by positivity
      field_simp
    · ring
  apply (hasSum_nat_add_iff' 1).mp
  simpa using hshift

theorem integral_nat_poissonMeasure (r : ℝ≥0) :
    ∫ n : ℕ, (n : ℝ) ∂poissonMeasure r = (r : ℝ) := by
  rw [integral_poissonMeasure]
  simpa [smul_eq_mul, mul_comm] using (poisson_mean_hasSum r).tsum_eq

/-- Poisson parameter for a uniformization clock over a nonnegative duration. -/
def poissonClockParameter (frequency duration : ℝ≥0) : ℝ≥0 := frequency * duration

/-- Genuine Poisson marginal for the number of uniformization events. -/
def poissonClockCountLaw (frequency duration : ℝ≥0) : Measure ℕ :=
  poissonMeasure (poissonClockParameter frequency duration)

instance poissonClockCountLaw_isProbabilityMeasure (frequency duration : ℝ≥0) :
    IsProbabilityMeasure (poissonClockCountLaw frequency duration) := by
  unfold poissonClockCountLaw
  infer_instance

/-- Joint weight of a q-step skeleton word under the Poisson count marginal
and the normalized conditional Markov path law. -/
def poissonClockedWordWeight {steps : ℕ}
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) : ℝ :=
  (poissonClockCountLaw frequency duration).real {steps} *
    pathProbability initial kernel path

omit [Nonempty State] [DecidableEq State] in
/-- For each fixed q, summing all q-step words gives exactly the Poisson mass
of q.  Thus no q-independent jump count is hidden. -/
theorem poissonClockedWordWeight_fixed_steps_total
    (frequency duration : ℝ≥0)
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State) (steps : ℕ) :
    (∑ path : FinitePath State steps,
      poissonClockedWordWeight frequency duration initial kernel path) =
      (poissonClockCountLaw frequency duration).real {steps} := by
  unfold poissonClockedWordWeight
  rw [← Finset.mul_sum,
    SparseOscillatorFluctuationTheorem.pathProbability_total, mul_one]

omit [NormedSpace ℝ E] in
/-- Fixed-q clocked quadratic-variation bound.  The theorem below sums this
inequality using the proved Poisson first moment; converting it to a path
modulus additionally needs drift and stopping-time control. -/
theorem poissonClockedWord_squaredVariation_fixed_steps_le
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh)
    (steps : ℕ) :
    (∑ path : FinitePath State steps,
      poissonClockedWordWeight
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
        initial (clock.kernel rates) path *
        pathSquaredJumpVariation embed path) ≤
      (poissonClockCountLaw
        ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration).real {steps} *
        (steps * mesh ^ 2) := by
  unfold poissonClockedWordWeight
  simp only [mul_assoc]
  rw [← Finset.mul_sum]
  exact mul_le_mul_of_nonneg_left
    (uniformized_expectedSquaredJumpVariation_lt_steps_mul_sq rates clock initial embed mesh
      hmesh hjump steps)
    (measureReal_nonneg)

/-- Expected quadratic jump variation after mixing every finite skeleton length
against the genuine Poisson clock. -/
def poissonClockedExpectedSquaredJumpVariation
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) : ℝ :=
  ∑' steps : ℕ, ∑ path : FinitePath State steps,
    poissonClockedWordWeight
      ⟨clock.frequency, (clock.frequency_positive rates).le⟩ duration
      initial (clock.kernel rates) path * pathSquaredJumpVariation embed path

omit [NormedSpace ℝ E] in
/-- The Poisson-clocked quadratic jump variation is bounded by
`frequency * duration * mesh²`.  This is the load-bearing diffusion-scale
estimate: the random number of skeleton steps has not been discarded. -/
theorem poissonClockedExpectedSquaredJumpVariation_le
    (rates : ReversibleSparseMarkovRates State) (clock : Clock rates)
    (duration : ℝ≥0) (initial : StrictProbabilityDistribution State)
    (embed : State → E) (mesh : ℝ) (hmesh : 0 < mesh)
    (hjump : ∀ x y, 0 < rates.rate x y → ‖embed y - embed x‖ ≤ mesh) :
    poissonClockedExpectedSquaredJumpVariation rates clock duration initial embed ≤
      clock.frequency * duration * mesh ^ 2 := by
  let frequencyNN : ℝ≥0 :=
    ⟨clock.frequency, (clock.frequency_positive rates).le⟩
  let parameter : ℝ≥0 := poissonClockParameter frequencyNN duration
  let qv : ℕ → ℝ := fun steps =>
    ∑ path : FinitePath State steps,
      poissonClockedWordWeight frequencyNN duration initial (clock.kernel rates) path *
        pathSquaredJumpVariation embed path
  let bound : ℕ → ℝ := fun steps =>
    (poissonClockCountLaw frequencyNN duration).real {steps} *
      (steps * mesh ^ 2)
  have hbound : HasSum bound ((parameter : ℝ) * mesh ^ 2) := by
    have hmoment := (poisson_mean_hasSum parameter).mul_right (mesh ^ 2)
    convert hmoment using 1
    · funext steps
      dsimp [bound]
      rw [show (poissonClockCountLaw frequencyNN duration).real {steps} =
          Real.exp (-(parameter : ℝ)) * (parameter : ℝ) ^ steps / (steps)! by
        exact poissonMeasure_real_singleton parameter steps]
      ring
  have hqv_nonnegative : ∀ steps, 0 ≤ qv steps := by
    intro steps
    apply Finset.sum_nonneg
    intro path _hpath
    exact mul_nonneg
      (mul_nonneg measureReal_nonneg (pathProbability_nonnegative _ _ _))
      (pathSquaredJumpVariation_nonnegative embed path)
  have hqv_le : ∀ steps, qv steps ≤ bound steps := by
    intro steps
    exact poissonClockedWord_squaredVariation_fixed_steps_le
      rates clock duration initial embed mesh hmesh hjump steps
  have hqv_summable : Summable qv :=
    hbound.summable.of_nonneg_of_le hqv_nonnegative hqv_le
  unfold poissonClockedExpectedSquaredJumpVariation
  change ∑' steps, qv steps ≤ _
  calc
    ∑' steps, qv steps ≤ ∑' steps, bound steps :=
      hqv_summable.tsum_le_tsum hqv_le hbound.summable
    _ = (parameter : ℝ) * mesh ^ 2 := hbound.tsum_eq
    _ = clock.frequency * duration * mesh ^ 2 := by
      rfl

/-- Explicit premises still required to turn the q-step result into uniform
path tightness.  They are separated so no deterministic-TV or q-free argument
can masquerade as a stochastic modulus proof. -/
structure ClockedTightnessSeam
    (frequency mesh bound : ℝ)
    (PredictableDriftModulus StoppingTimeIncrementControl : Prop) : Prop where
  frequency_positive : 0 < frequency
  mesh_positive : 0 < mesh
  diffusion_clock_scaling : frequency * mesh ^ 2 ≤ bound
  predictable_drift_modulus : PredictableDriftModulus
  stopping_time_increment_control : StoppingTimeIncrementControl

def clockedOscillatorIncrementBoundScope : String :=
  "seam-safe phasor chord for every cyclic successor; exact expected q-step squared-jump variation recursion and q*mesh^2 bound; exact uniformization frequency scaling; genuine Poisson count marginal, proved first moment, and unconditional frequency*duration*mesh^2 jump-variation bound; full tightness still requires uniform diffusion scaling, predictable-drift modulus, and stopping-time/Aldous control"

end

end ClockedOscillatorIncrementBound

end Foundation.Rung0
