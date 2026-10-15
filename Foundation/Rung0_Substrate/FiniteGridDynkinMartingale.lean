import Foundation.Rung0_Substrate.FinitePeriodicGeneratorConvergence

/-!
# Finite-grid Dynkin martingales

This module proves the exact finite-state martingale identity needed before a martingale-problem
identification argument can honestly begin.  For every normalized sparse Markov kernel and every
real observable, the observable minus its accumulated discrete generator has zero conditional
increment.  The conditional statement is proved on each complete path prefix: these prefixes are
the atoms of the finite path process's natural filtration.  Multiplying by the exact prefix
probability gives a division-free conditional-integral identity, including zero-probability
prefixes, and summing the atoms gives zero expectation at every finite horizon.

For a uniformly sampled continuous-time rate matrix, the discrete generator is then proved to be
exactly the rate generator divided by the uniformization frequency.  The martingale theorem is
instantiated all the way down to Foundation's diffusion-scaled, nearest-neighbor cyclic Kuramoto
rates on the dyadic phase grids.

This closes the finite-chain Dynkin algebra.  It does not construct the independent Poisson clock,
a cadlag continuous-time interpolation, tightness of interpolated paths, identification of a torus
diffusion, uniqueness of an SDE or martingale problem, or process-law convergence.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace FiniteGridDynkinMartingale

open FiniteMarkovThermodynamics
open FiniteNoisyOscillatorThermodynamics
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open FinitePhaseGridGeneratorConsistency

noncomputable section

variable {State : Type*} [Fintype State] [Nonempty State] [DecidableEq State]

/-! ## Discrete generator and centered one-step increment -/

/-- The one-step Markov operator of a normalized sparse kernel. -/
def markovOperator
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x : State) : ℝ :=
  ∑ y, kernel.transition x y * observable y

/-- The discrete-time generator `P - I`. -/
def discreteGenerator
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x : State) : ℝ :=
  markovOperator kernel observable x - observable x

/-- The one-step Dynkin increment. -/
def dynkinIncrement
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x y : State) : ℝ :=
  observable y - observable x - discreteGenerator kernel observable x

omit [Nonempty State] [DecidableEq State] in
/-- The discrete generator is the transition-weighted jump increment. -/
theorem discreteGenerator_eq_jumpSum
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x : State) :
    discreteGenerator kernel observable x =
      ∑ y, kernel.transition x y * (observable y - observable x) := by
  rw [discreteGenerator, markovOperator]
  calc
    (∑ y, kernel.transition x y * observable y) - observable x =
        (∑ y, kernel.transition x y * observable y) -
          (∑ y, kernel.transition x y) * observable x := by
      rw [kernel.row_total, one_mul]
    _ = ∑ y, (kernel.transition x y * observable y -
        kernel.transition x y * observable x) := by
      rw [Finset.sum_sub_distrib, Finset.sum_mul]
    _ = ∑ y, kernel.transition x y * (observable y - observable x) := by
      apply Finset.sum_congr rfl
      intro y _hy
      ring

omit [Nonempty State] [DecidableEq State] in
/-- The Dynkin increment is the next observable centered by its one-step conditional mean. -/
theorem dynkinIncrement_eq_centered
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x y : State) :
    dynkinIncrement kernel observable x y =
      observable y - markovOperator kernel observable x := by
  unfold dynkinIncrement discreteGenerator
  ring

omit [Nonempty State] [DecidableEq State] in
/-- Exact one-step conditional mean-zero identity.  No stationarity, reversibility, or positivity
of individual transitions is needed beyond normalization of the row. -/
theorem dynkinIncrement_conditionalMean_zero
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (x : State) :
    (∑ y, kernel.transition x y * dynkinIncrement kernel observable x y) = 0 := by
  simp_rw [dynkinIncrement_eq_centered, mul_sub]
  rw [Finset.sum_sub_distrib, ← Finset.sum_mul, kernel.row_total, one_mul]
  simp [markovOperator]

/-! ## Prefix atoms and the finite-horizon compensated observable -/

/-- Append one state to a finite path. -/
def snocPath {steps : ℕ}
    (path : FinitePath State steps) (next : State) : FinitePath State (steps + 1) :=
  Fin.lastCases next path

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem snocPath_castSucc {steps : ℕ}
    (path : FinitePath State steps) (next : State) (i : Fin (steps + 1)) :
    snocPath path next i.castSucc = path i := by
  simp [snocPath]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem snocPath_last {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    snocPath path next (Fin.last (steps + 1)) = next := by
  simp [snocPath]

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem snocPath_zero {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    snocPath path next 0 = path 0 := by
  simpa using snocPath_castSucc path next (0 : Fin (steps + 1))

/-- The terminal state of a finite path. -/
def terminalState {steps : ℕ} (path : FinitePath State steps) : State :=
  path (Fin.last steps)

omit [Fintype State] [Nonempty State] [DecidableEq State] in
@[simp]
theorem terminalState_snocPath {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    terminalState (snocPath path next) = next := by
  simp [terminalState]

/-- Observable displacement minus accumulated discrete generator along a finite path. -/
def dynkinCompensated {steps : ℕ}
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (path : FinitePath State steps) : ℝ :=
  observable (terminalState path) - observable (path 0) -
    ∑ k : Fin steps, discreteGenerator kernel observable (path k.castSucc)

omit [Nonempty State] [DecidableEq State] in
@[simp]
theorem dynkinCompensated_zero
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) (path : FinitePath State 0) :
    dynkinCompensated kernel observable path = 0 := by
  simp [dynkinCompensated, terminalState]

omit [Nonempty State] [DecidableEq State] in
/-- Appending one state adds exactly one Dynkin increment. -/
theorem dynkinCompensated_snocPath {steps : ℕ}
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ)
    (path : FinitePath State steps) (next : State) :
    dynkinCompensated kernel observable (snocPath path next) =
      dynkinCompensated kernel observable path +
        dynkinIncrement kernel observable (terminalState path) next := by
  unfold dynkinCompensated dynkinIncrement
  rw [Fin.sum_univ_castSucc]
  simp [terminalState]
  ring

omit [Nonempty State] [DecidableEq State] in
/-- The compensated observable satisfies the martingale one-step identity conditioned on every
complete prefix.  Complete prefixes are precisely the atoms of the finite coordinate process's
natural filtration. -/
theorem dynkinCompensated_conditionalMean {steps : ℕ}
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ)
    (path : FinitePath State steps) :
    (∑ next, kernel.transition (terminalState path) next *
      dynkinCompensated kernel observable (snocPath path next)) =
      dynkinCompensated kernel observable path := by
  simp_rw [dynkinCompensated_snocPath, mul_add]
  rw [Finset.sum_add_distrib, ← Finset.sum_mul, kernel.row_total, one_mul,
    dynkinIncrement_conditionalMean_zero, add_zero]

/-! ## Conditional integral under the actual finite path law -/

omit [Nonempty State] [DecidableEq State] in
/-- The sparse path weight of an appended path factors into its prefix weight and its final
transition. -/
theorem sparsePathProbability_snocPath {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (path : FinitePath State steps) (next : State) :
    SparseOscillatorFluctuationTheorem.pathProbability initial kernel (snocPath path next) =
      SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
        kernel.transition (terminalState path) next := by
  simpa [terminalState] using
    (SparseOscillatorFluctuationTheorem.pathProbability_snoc initial kernel
      (snocPath path next))

omit [Nonempty State] [DecidableEq State] in
/-- Division-free conditional-integral form of the Dynkin martingale identity.  It remains true
on an impossible prefix, where both sides vanish. -/
theorem dynkinCompensated_prefixIntegral {steps : ℕ}
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ)
    (path : FinitePath State steps) :
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability initial kernel (snocPath path next) *
        dynkinCompensated kernel observable (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
        dynkinCompensated kernel observable path := by
  simp_rw [sparsePathProbability_snocPath]
  calc
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
          kernel.transition (terminalState path) next *
        dynkinCompensated kernel observable (snocPath path next)) =
        SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
          (∑ next, kernel.transition (terminalState path) next *
            dynkinCompensated kernel observable (snocPath path next)) := by
      rw [Finset.mul_sum]
      apply Finset.sum_congr rfl
      intro next _hnext
      ring
    _ = _ := by rw [dynkinCompensated_conditionalMean]

omit [Nonempty State] [DecidableEq State] in
/-- The compensated observable has expectation zero under the normalized finite sparse path law
at every finite horizon. -/
theorem dynkinCompensated_expectation_zero
    (initial : StrictProbabilityDistribution State)
    (kernel : ReversibleSparseMarkovKernel State)
    (observable : State → ℝ) :
    ∀ steps,
      (∑ path : FinitePath State steps,
        SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
          dynkinCompensated kernel observable path) = 0 := by
  intro steps
  induction steps with
  | zero =>
      simp [dynkinCompensated_zero]
  | succ steps ih =>
      rw [Fintype.sum_equiv (pathSnocEquiv steps)
        (fun path : FinitePath State (steps + 1) ↦
          SparseOscillatorFluctuationTheorem.pathProbability initial kernel path *
            dynkinCompensated kernel observable path)
        (fun pair : FinitePath State steps × State ↦
          SparseOscillatorFluctuationTheorem.pathProbability initial kernel
              (snocPath pair.1 pair.2) *
            dynkinCompensated kernel observable (snocPath pair.1 pair.2))]
      · rw [Fintype.sum_prod_type]
        simp_rw [dynkinCompensated_prefixIntegral]
        exact ih
      · intro path
        have hpath :
            snocPath ((pathSnocEquiv steps) path).1 ((pathSnocEquiv steps) path).2 = path := by
          exact (pathSnocEquiv steps).left_inv path
        rw [hpath]

/-! ## Exact relation to the continuous-time rate generator -/

/-- The generator of a finite continuous-time sparse rate matrix. -/
def rateGenerator
    (rates : ReversibleSparseMarkovRates State)
    (observable : State → ℝ) (x : State) : ℝ :=
  ∑ y, rates.rate x y * (observable y - observable x)

/-- Uniformization scales the discrete generator by exactly the clock frequency. -/
theorem uniformized_discreteGenerator_mul_frequency
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (observable : State → ℝ) (x : State) :
    clock.frequency *
        discreteGenerator (clock.kernel rates) observable x =
      rateGenerator rates observable x := by
  rw [discreteGenerator_eq_jumpSum, rateGenerator, Finset.mul_sum]
  apply Finset.sum_congr rfl
  intro y _hy
  by_cases hxy : x = y
  · subst y
    simp [rates.diagonal_zero]
  · rw [clock.transition_of_ne rates hxy]
    field_simp [ne_of_gt (clock.frequency_positive rates)]

/-- Equivalently, the discrete compensator is the rate generator divided by the frequency. -/
theorem uniformized_discreteGenerator_eq_rateGenerator_div
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (observable : State → ℝ) (x : State) :
    discreteGenerator (clock.kernel rates) observable x =
      rateGenerator rates observable x / clock.frequency := by
  apply (eq_div_iff (ne_of_gt (clock.frequency_positive rates))).2
  simpa [mul_comm] using
    uniformized_discreteGenerator_mul_frequency rates clock observable x

/-- Dynkin compensation written in the physical continuous-time rate-generator units associated
with one uniformized step. -/
def uniformizedRateCompensated {steps : ℕ}
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (observable : State → ℝ) (path : FinitePath State steps) : ℝ :=
  observable (terminalState path) - observable (path 0) -
    ∑ k : Fin steps,
      rateGenerator rates observable (path k.castSucc) / clock.frequency

/-- The rate-generator and discrete-generator compensators are definitionally connected by the
proved uniformization scaling law. -/
theorem uniformizedRateCompensated_eq_dynkinCompensated {steps : ℕ}
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (observable : State → ℝ) (path : FinitePath State steps) :
    uniformizedRateCompensated rates clock observable path =
      dynkinCompensated (clock.kernel rates) observable path := by
  unfold uniformizedRateCompensated dynkinCompensated
  apply congrArg (fun total : ℝ ↦
    observable (terminalState path) - observable (path 0) - total)
  apply Finset.sum_congr rfl
  intro k _hk
  exact (uniformized_discreteGenerator_eq_rateGenerator_div rates clock observable
    (path k.castSucc)).symm

/-- Conditional Dynkin identity in continuous-time rate-generator units. -/
theorem uniformizedRateCompensated_prefixIntegral {steps : ℕ}
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ)
    (path : FinitePath State steps) :
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates)
          (snocPath path next) *
        uniformizedRateCompensated rates clock observable (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates) path *
        uniformizedRateCompensated rates clock observable path := by
  simp_rw [uniformizedRateCompensated_eq_dynkinCompensated]
  exact dynkinCompensated_prefixIntegral initial (clock.kernel rates) observable path

/-- The rate-generator compensated observable has zero expectation at every finite horizon. -/
theorem uniformizedRateCompensated_expectation_zero
    (rates : ReversibleSparseMarkovRates State)
    (clock : SparseUniformization.Clock rates)
    (initial : StrictProbabilityDistribution State)
    (observable : State → ℝ) :
    ∀ steps,
      (∑ path : FinitePath State steps,
        SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates) path *
          uniformizedRateCompensated rates clock observable path) = 0 := by
  intro steps
  simp_rw [uniformizedRateCompensated_eq_dynkinCompensated]
  exact dynkinCompensated_expectation_zero initial (clock.kernel rates) observable steps

/-! ## The actual dyadic sparse Kuramoto chain -/

theorem dyadicResolution_ne_zero (level : ℕ) : dyadicResolution level ≠ 0 :=
  Nat.ne_of_gt (dyadicResolution_positive level)

/-- Exact prefix-conditional Dynkin identity for the actual diffusion-scaled, nearest-neighbor
Kuramoto chain at dyadic phase resolution `4 * 2^level`. -/
theorem dyadicSparseKuramoto_prefixDynkin
    (sites level : ℕ) (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : SparseUniformization.Clock
      (letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
       cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta))
    (initial : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (observable : CyclicPhaseConfiguration sites (dyadicResolution level) → ℝ)
    {steps : ℕ}
    (path : FinitePath
      (CyclicPhaseConfiguration sites (dyadicResolution level)) steps) :
    letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
    let rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
    (∑ next,
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates)
          (snocPath path next) *
        uniformizedRateCompensated rates clock observable (snocPath path next)) =
      SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates) path *
        uniformizedRateCompensated rates clock observable path := by
  letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
  exact uniformizedRateCompensated_prefixIntegral
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    clock initial observable path

/-- The same actual dyadic sparse Kuramoto compensator has zero expectation on every finite
horizon. -/
theorem dyadicSparseKuramoto_Dynkin_expectation_zero
    (sites level : ℕ) (mobility beta : ℝ)
    (K : Fin sites → Fin sites → ℝ)
    (hmobility : 0 < mobility) (hbeta : 0 < beta)
    (clock : SparseUniformization.Clock
      (letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
       cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta))
    (initial : StrictProbabilityDistribution
      (CyclicPhaseConfiguration sites (dyadicResolution level)))
    (observable : CyclicPhaseConfiguration sites (dyadicResolution level) → ℝ) :
    letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
    let rates := cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta
    ∀ steps,
      (∑ path : FinitePath
          (CyclicPhaseConfiguration sites (dyadicResolution level)) steps,
        SparseOscillatorFluctuationTheorem.pathProbability initial (clock.kernel rates) path *
          uniformizedRateCompensated rates clock observable path) = 0 := by
  letI : NeZero (dyadicResolution level) := ⟨dyadicResolution_ne_zero level⟩
  exact uniformizedRateCompensated_expectation_zero
    (cyclicGridSparseKuramotoRates mobility beta K hmobility hbeta)
    clock initial observable

/-! ## Registered theorem -/

def node_dyadicSparseKuramoto_DynkinMartingale : NodeMeta :=
  { decl := ``dyadicSparseKuramoto_prefixDynkin
    rung := 0
    kind := .proven
    root := .unrooted
    title := "FINITE DYADIC KURAMOTO DYNKIN PREFIX IDENTITY: on every complete prefix, the actual uniformized sparse cyclic oscillator chain's joint path-weighted compensated observable obeys the exact division-free conditional-integral equality"
    paper := "Finite-state Dynkin identity; Poisson-clock interpolation and continuum martingale problem remain open" }

end

end FiniteGridDynkinMartingale

end Foundation.Rung0
