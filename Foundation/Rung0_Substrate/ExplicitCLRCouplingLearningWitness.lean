/-
Rung 0 -- an explicit connected four-oscillator learning step whose coupling
write is derived from the CLR field.

The physical leg is one positive-rate phase jump of a fixed pre-update
Kuramoto system.  Its aligned observation supplies the actual `c = 1`
channel to CLR.  The second, slower leg replaces one reciprocal coupling by
the value produced definitionally by `selectedReciprocalCLREuler`.  The exact
addressed update, its learning-rate bounds, protected readouts, and task-loss
contraction are theorems about that definition; there is no supplied
after-field equality premise.

The fixed task is to move the nominated reciprocal bond from coupling `2`
toward the calibrated rational target `7/4`.  That target is independent of
`R0`, but is deliberately chosen at the source-alignment error-flip boundary.
Bare CLR remains target-blind.  Thus the result is one target-compatible,
positively preconditioned task witness, not an arbitrary supervised-learning
theorem.  Since `Parameters.coupling` is immutable, the result is an
operator-split one-step receipt, not a joint all-time phase/coupling process.
-/
import Foundation.Rung0_Substrate.CLRCouplingFieldDynamics

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace MeasureTheory
open Foundation.Bessel
open OscillatorContinuumRestingPoint
open SparseNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open FiniteFourierGeneratorAlgebra
open FiniteNoisyOscillatorThermodynamics
open DyadicKuramotoGeneratorDynkinBinding
open CertifiedCoherenceGrowth
open InfiniteClockedMarkovProcess
open OscillatorProcessLearningBinding
open CLRCouplingFieldDynamics
open scoped ENNReal

namespace ExplicitCLRCouplingLearningWitness

noncomputable section

/-! ## The fixed four-site carrier and calibrated task -/

def zeroObservable : FourierPolynomial (Fin 4) (Fin 0) where
  coefficient := Fin.elim0
  frequency := Fin.elim0
  phaseShift := Fin.elim0

/-- Connected reciprocal path `0 --(2)-- 1 --(1)-- 2 --(1)-- 3`. -/
def beforeCoupling : Fin 4 → Fin 4 → ℝ :=
  ![![0, 2, 0, 0],
    ![2, 0, 1, 0],
    ![0, 1, 0, 1],
    ![0, 0, 1, 0]]

@[simp] theorem beforeCoupling_active : beforeCoupling 0 1 = 2 := rfl
@[simp] theorem beforeCoupling_active_reverse : beforeCoupling 1 0 = 2 := rfl
@[simp] theorem beforeCoupling_12 : beforeCoupling 1 2 = 1 := rfl
@[simp] theorem beforeCoupling_21 : beforeCoupling 2 1 = 1 := rfl
@[simp] theorem beforeCoupling_23 : beforeCoupling 2 3 = 1 := rfl
@[simp] theorem beforeCoupling_32 : beforeCoupling 3 2 = 1 := rfl

def beforeSystem : Parameters (Fin 0) where
  sites := 4
  sites_positive := by norm_num
  mobility := 1
  beta := 1
  coupling := beforeCoupling
  observable := zeroObservable
  mobility_positive := by norm_num
  beta_positive := by norm_num

abbrev State := beforeSystem.State 0
abbrev Phase := Fin (dyadicResolution 0)
abbrev CouplingRepresentation := EuclideanSpace ℝ (Fin 4 × Fin 4)

def phase0 : Phase := ⟨0, by norm_num [dyadicResolution]⟩
def phase1 : Phase := ⟨1, by norm_num [dyadicResolution]⟩

@[simp] theorem cyclicPhaseValue_phase0 : cyclicPhaseValue 4 phase0 = 0 := by
  simp [cyclicPhaseValue, phase0, dyadicResolution]

@[simp] theorem cyclicPhaseValue_phase1 :
    cyclicPhaseValue 4 phase1 = Real.pi / 2 := by
  simp [cyclicPhaseValue, phase1, dyadicResolution]
  ring

def activeLeft : Fin 4 := 0
def activeRight : Fin 4 := 1

/-- Before the physical observation, the active oscillator is at quadrature. -/
def source : State := ![phase0, phase1, phase0, phase0]

/-- The actual backward nearest-neighbor move aligns every oscillator. -/
def observed : State := ![phase0, phase0, phase0, phase0]

def observedPhase : EuclideanSpace ℝ (Fin 4) :=
  finitePhaseVector (cyclicPhaseValue 4) observed

def sourcePhase : EuclideanSpace ℝ (Fin 4) :=
  finitePhaseVector (cyclicPhaseValue 4) source

/-- Fixed rational target calibrated at the `c = 0` error-flip boundary.  It
contains neither a Bessel value nor the post-update field value. -/
def targetCoupling : ℝ := 7 / 4

/-- Euler duration for the slower coupling write. -/
def couplingStep : ℝ := 1 / 8

/-- The post-field is definitionally CLR.  No desired value appears here. -/
def afterCoupling : Fin 4 → Fin 4 → ℝ :=
  selectedReciprocalCLREuler 1 1 couplingStep observedPhase
    beforeCoupling activeLeft activeRight

/-- Exact same coupling operator evaluated before the physical phase edge.
This is the causal ablation, not an artificial deletion of a formula term. -/
def sourceStepCoupling : Fin 4 → Fin 4 → ℝ :=
  selectedReciprocalCLREuler 1 1 couplingStep sourcePhase
    beforeCoupling activeLeft activeRight

/-- The next oscillator system is rebuilt from the derived field. -/
def afterSystem : Parameters (Fin 0) :=
  { beforeSystem with coupling := afterCoupling }

/-- Actual coupling-space representation and the selected reciprocal address. -/
def beforeRepresentation : CouplingRepresentation := couplingVec beforeCoupling
def afterRepresentation : CouplingRepresentation := couplingVec afterCoupling
def sourceStepRepresentation : CouplingRepresentation := couplingVec sourceStepCoupling
def activeCue : CouplingRepresentation := reciprocalBondCue activeLeft activeRight
def protectedCue12 : CouplingRepresentation := reciprocalBondCue 1 2
def protectedCue23 : CouplingRepresentation := reciprocalBondCue 2 3

/-- Because the reciprocal cue reads both directed entries, target `K=7/4`
has addressed scalar readout `7/2`. -/
def addressedTarget : ℝ := 2 * targetCoupling

/-- This rate is computed from CLR; it is not primitive witness data. -/
def derivedLearningRate : ℝ := (4 - R0 2) / 4

/-! ## Exact physical observation and CLR arithmetic -/

theorem observed_is_backward :
    observed = cyclicBackwardConfiguration (by norm_num : 0 < 4)
      source activeRight := by
  decide

theorem observed_active_alignment :
    Real.cos (observedPhase activeLeft - observedPhase activeRight) = 1 := by
  simp [observedPhase, finitePhaseVector, observed, activeLeft, activeRight]

theorem source_active_alignment :
    Real.cos (sourcePhase activeLeft - sourcePhase activeRight) = 0 := by
  simp [sourcePhase, finitePhaseVector, source, activeLeft, activeRight,
    Real.cos_pi_div_two]

theorem active_clrDrift_exact :
    clrDrift 1 1
      (Real.cos (observedPhase activeLeft - observedPhase activeRight))
      (beforeCoupling activeLeft activeRight) = R0 2 - 4 := by
  rw [observed_active_alignment]
  norm_num [clrDrift, beforeCoupling, activeLeft, activeRight]

theorem source_clrDrift_exact :
    clrDrift 1 1
      (Real.cos (sourcePhase activeLeft - sourcePhase activeRight))
      (beforeCoupling activeLeft activeRight) = -4 := by
  rw [source_active_alignment]
  norm_num [clrDrift, beforeCoupling, activeLeft, activeRight]

theorem R0_two_positive : 0 < R0 2 := by
  exact div_pos (I1_pos 2 (by norm_num)) (I0_pos 2)

theorem R0_two_lt_one : R0 2 < 1 := R0_lt_one 2

theorem active_clrDrift_bounds :
    -4 < R0 2 - 4 ∧ R0 2 - 4 < -3 := by
  constructor <;> linarith [R0_two_positive, R0_two_lt_one]

theorem afterCoupling_active_exact :
    afterCoupling activeLeft activeRight = 3 / 2 + R0 2 / 8 := by
  rw [afterCoupling, selectedReciprocalCLREuler, setReciprocalBond_forward
    (hij := by decide)]
  rw [active_clrDrift_exact]
  norm_num [couplingStep, beforeCoupling, activeLeft, activeRight]
  ring

theorem afterCoupling_active_reverse_exact :
    afterCoupling activeRight activeLeft = 3 / 2 + R0 2 / 8 := by
  rw [afterCoupling, selectedReciprocalCLREuler, setReciprocalBond_reverse
    (hij := by decide)]
  rw [active_clrDrift_exact]
  norm_num [couplingStep, beforeCoupling, activeLeft, activeRight]
  ring

theorem sourceStepCoupling_active_exact :
    sourceStepCoupling activeLeft activeRight = 3 / 2 := by
  rw [sourceStepCoupling, selectedReciprocalCLREuler,
    setReciprocalBond_forward (hij := by decide), source_clrDrift_exact]
  norm_num [couplingStep, beforeCoupling, activeLeft, activeRight]

theorem sourceStepCoupling_active_reverse_exact :
    sourceStepCoupling activeRight activeLeft = 3 / 2 := by
  rw [sourceStepCoupling, selectedReciprocalCLREuler,
    setReciprocalBond_reverse (hij := by decide), source_clrDrift_exact]
  norm_num [couplingStep, beforeCoupling, activeLeft, activeRight]

theorem beforeCoupling_symmetric (i j : Fin 4) :
    beforeCoupling i j = beforeCoupling j i := by
  fin_cases i <;> fin_cases j <;> rfl

theorem afterCoupling_symmetric (i j : Fin 4) :
    afterCoupling i j = afterCoupling j i :=
  selectedReciprocalCLREuler_symmetric 1 1 couplingStep observedPhase
    beforeCoupling activeLeft activeRight beforeCoupling_symmetric i j

theorem sourceStepCoupling_symmetric (i j : Fin 4) :
    sourceStepCoupling i j = sourceStepCoupling j i :=
  selectedReciprocalCLREuler_symmetric 1 1 couplingStep sourcePhase
    beforeCoupling activeLeft activeRight beforeCoupling_symmetric i j

theorem afterCoupling_protected12 : afterCoupling 1 2 = 1 := by
  unfold afterCoupling selectedReciprocalCLREuler
  apply setReciprocalBond_of_other
  decide

theorem afterCoupling_protected21 : afterCoupling 2 1 = 1 := by
  unfold afterCoupling selectedReciprocalCLREuler
  apply setReciprocalBond_of_other
  decide

theorem afterCoupling_protected23 : afterCoupling 2 3 = 1 := by
  unfold afterCoupling selectedReciprocalCLREuler
  apply setReciprocalBond_of_other
  decide

theorem afterCoupling_protected32 : afterCoupling 3 2 = 1 := by
  unfold afterCoupling selectedReciprocalCLREuler
  apply setReciprocalBond_of_other
  decide

theorem afterCoupling_active_positive :
    0 < afterCoupling activeLeft activeRight := by
  rw [afterCoupling_active_exact]
  linarith [R0_two_positive]

theorem afterCoupling_nonnegative (i j : Fin 4) :
    0 ≤ afterCoupling i j := by
  fin_cases i <;> fin_cases j <;>
    simp [afterCoupling, selectedReciprocalCLREuler, setReciprocalBond,
      beforeCoupling, activeLeft, activeRight, couplingStep, observedPhase,
      finitePhaseVector, observed, clrDrift] <;>
    linarith [R0_two_positive]

/-! ## Connected post-update graph -/

/-- Undirected positive support, requiring both directed entries to be
positive so symmetry is built into the graph carrier. -/
def positiveSupportGraph (field : Fin 4 → Fin 4 → ℝ) : SimpleGraph (Fin 4) where
  Adj i j := i ≠ j ∧ 0 < field i j ∧ 0 < field j i
  symm := by
    rintro i j ⟨hne, hij, hji⟩
    exact ⟨hne.symm, hji, hij⟩
  loopless := ⟨fun _ h ↦ h.1 rfl⟩

theorem after_positiveSupportGraph_eq_path :
    positiveSupportGraph afterCoupling = SimpleGraph.pathGraph 4 := by
  ext i j
  rw [SimpleGraph.pathGraph_adj]
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, afterCoupling, selectedReciprocalCLREuler,
      setReciprocalBond, beforeCoupling, activeLeft, activeRight, couplingStep,
      observedPhase, finitePhaseVector, observed, clrDrift] <;>
    linarith [R0_two_positive]

theorem after_positiveSupportGraph_connected :
    (positiveSupportGraph afterCoupling).Connected := by
  rw [after_positiveSupportGraph_eq_path]
  simpa using SimpleGraph.pathGraph_connected 3

/-! ## The exact CLR-derived addressed write -/

theorem activeCue_normSq : inner ℝ activeCue activeCue = 2 := by
  unfold activeCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right]
  simp [activeLeft, activeRight, EuclideanSpace.inner_single_left]
  norm_num

theorem activeCue_ne_zero : activeCue ≠ 0 := by
  intro h
  have := congrArg (fun w : CouplingRepresentation ↦ w (activeLeft, activeRight)) h
  simpa [activeCue, reciprocalBondCue, activeLeft, activeRight] using this

theorem before_active_readout :
    priorReadout beforeRepresentation activeCue = 4 := by
  change priorReadout (couplingVec beforeCoupling)
    (reciprocalBondCue activeLeft activeRight) = 4
  rw [priorReadout_couplingVec_reciprocalBondCue beforeCoupling (by decide)]
  · norm_num [beforeCoupling, activeLeft, activeRight]
  · norm_num [beforeCoupling, activeLeft, activeRight]

theorem derivedLearningRate_bounds :
    3 / 4 < derivedLearningRate ∧ derivedLearningRate < 1 := by
  unfold derivedLearningRate
  constructor <;> linarith [R0_two_positive, R0_two_lt_one]

theorem derivedLearningRate_positive : 0 < derivedLearningRate := by
  linarith [derivedLearningRate_bounds.1]

theorem derivedLearningRate_lt_two : derivedLearningRate < 2 := by
  linarith [derivedLearningRate_bounds.2]

/-- The cue has norm-squared two, so the actual stability quantity is
`rate * 2`, not the unit-cue shorthand `rate`. -/
theorem derivedLearningRate_normalized_lt_two :
    derivedLearningRate * 2 < 2 := by
  unfold derivedLearningRate
  linarith [R0_two_positive]

/-- Headline causal equality: `afterCoupling` was already defined by CLR;
this theorem only decodes that field write into the existing addressed-rule
vocabulary. -/
theorem couplingVec_after_eq_addressedDeltaUpdate :
    afterRepresentation =
      addressedDeltaUpdate derivedLearningRate addressedTarget
        beforeRepresentation activeCue := by
  unfold afterRepresentation beforeRepresentation afterCoupling
  rw [selectedReciprocalCLREuler, active_clrDrift_exact]
  apply couplingVec_setReciprocalBond_eq_addressedDeltaUpdate
    (hij := by decide)
    (hreciprocal := by norm_num [beforeCoupling, activeLeft, activeRight])
  unfold derivedLearningRate addressedTarget targetCoupling couplingStep
  norm_num [beforeCoupling, activeLeft, activeRight]
  ring

theorem after_active_readout :
    priorReadout afterRepresentation activeCue = 3 + R0 2 / 4 := by
  change priorReadout (couplingVec afterCoupling)
    (reciprocalBondCue activeLeft activeRight) = _
  rw [priorReadout_couplingVec_reciprocalBondCue afterCoupling (by decide)]
  · rw [afterCoupling_active_exact]
    ring
  · exact afterCoupling_symmetric _ _

theorem sourceStep_active_readout :
    priorReadout sourceStepRepresentation activeCue = 3 := by
  change priorReadout (couplingVec sourceStepCoupling)
    (reciprocalBondCue activeLeft activeRight) = 3
  rw [priorReadout_couplingVec_reciprocalBondCue sourceStepCoupling (by decide)]
  · rw [sourceStepCoupling_active_exact]
    norm_num
  · exact sourceStepCoupling_symmetric _ _

theorem addressed_error_before :
    addressedTargetError addressedTarget beforeRepresentation activeCue = -1 / 2 := by
  rw [addressedTargetError, before_active_readout]
  norm_num [addressedTarget, targetCoupling]

theorem addressed_error_after :
    addressedTargetError addressedTarget afterRepresentation activeCue =
      1 / 2 - R0 2 / 4 := by
  rw [addressedTargetError, after_active_readout]
  norm_num [addressedTarget, targetCoupling]
  ring

theorem addressed_error_sourceStep :
    addressedTargetError addressedTarget sourceStepRepresentation activeCue = 1 / 2 := by
  rw [addressedTargetError, sourceStep_active_readout]
  norm_num [addressedTarget, targetCoupling]

/-- The exact same CLR operator at the actual source alignment merely flips
the error sign.  Strict learning appears only after the physical phase edge
turns on the nonzero coherence feedback. -/
theorem sourceStep_error_magnitude_eq_before :
    |addressedTargetError addressedTarget sourceStepRepresentation activeCue| =
      |addressedTargetError addressedTarget beforeRepresentation activeCue| := by
  rw [addressed_error_sourceStep, addressed_error_before]
  norm_num

theorem sourceStep_not_strictly_contracting :
    ¬ (|addressedTargetError addressedTarget sourceStepRepresentation activeCue| <
      |addressedTargetError addressedTarget beforeRepresentation activeCue|) := by
  rw [sourceStep_error_magnitude_eq_before]
  exact lt_irrefl _

theorem addressed_error_strictly_contracts :
    |addressedTargetError addressedTarget afterRepresentation activeCue| <
      |addressedTargetError addressedTarget beforeRepresentation activeCue| := by
  rw [addressed_error_before, addressed_error_after]
  have hafter : 0 < 1 / 2 - R0 2 / 4 := by
    linarith [R0_two_lt_one]
  rw [abs_of_pos hafter, abs_of_neg (by norm_num : (-1 / 2 : ℝ) < 0)]
  linarith [R0_two_positive]

theorem representation_changes : afterRepresentation ≠ beforeRepresentation := by
  intro h
  have := congrArg (fun w : CouplingRepresentation ↦
    priorReadout w activeCue) h
  rw [after_active_readout, before_active_readout] at this
  linarith [R0_two_lt_one]

/-! ## Nonempty protected field channels -/

theorem active_protected12_orthogonal :
    inner ℝ activeCue protectedCue12 = 0 := by
  simp [activeCue, protectedCue12, reciprocalBondCue, activeLeft, activeRight,
    inner_add_left, inner_add_right, EuclideanSpace.inner_single_left]

theorem active_protected23_orthogonal :
    inner ℝ activeCue protectedCue23 = 0 := by
  simp [activeCue, protectedCue23, reciprocalBondCue, activeLeft, activeRight,
    inner_add_left, inner_add_right, EuclideanSpace.inner_single_left]

theorem protected12_readout_preserved_nonzero :
    priorReadout beforeRepresentation protectedCue12 = 2 ∧
      priorReadout afterRepresentation protectedCue12 = 2 := by
  constructor
  · change priorReadout (couplingVec beforeCoupling)
      (reciprocalBondCue (1 : Fin 4) 2) = 2
    rw [priorReadout_couplingVec_reciprocalBondCue beforeCoupling (by decide)]
    · rw [beforeCoupling_12]
      norm_num
    · rw [beforeCoupling_21, beforeCoupling_12]
  · change priorReadout (couplingVec afterCoupling)
      (reciprocalBondCue (1 : Fin 4) 2) = 2
    rw [priorReadout_couplingVec_reciprocalBondCue afterCoupling (by decide)]
    · rw [afterCoupling_protected12]
      norm_num
    · rw [afterCoupling_protected21, afterCoupling_protected12]

theorem protected23_readout_preserved_nonzero :
    priorReadout beforeRepresentation protectedCue23 = 2 ∧
      priorReadout afterRepresentation protectedCue23 = 2 := by
  constructor
  · change priorReadout (couplingVec beforeCoupling)
      (reciprocalBondCue (2 : Fin 4) 3) = 2
    rw [priorReadout_couplingVec_reciprocalBondCue beforeCoupling (by decide)]
    · rw [beforeCoupling_23]
      norm_num
    · rw [beforeCoupling_32, beforeCoupling_23]
  · change priorReadout (couplingVec afterCoupling)
      (reciprocalBondCue (2 : Fin 4) 3) = 2
    rw [priorReadout_couplingVec_reciprocalBondCue afterCoupling (by decide)]
    · rw [afterCoupling_protected23]
      norm_num
    · rw [afterCoupling_protected32, afterCoupling_protected23]

/-! ## Same-pre-update-system physical support -/

theorem source_energy : beforeSystem.energy 0 source = -2 := by
  change finiteKuramotoEnergy beforeCoupling (cyclicPhaseValue 4) source = -2
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, beforeCoupling, source, Real.cos_pi_div_two]
  norm_num

theorem observed_energy : beforeSystem.energy 0 observed = -8 := by
  change finiteKuramotoEnergy beforeCoupling (cyclicPhaseValue 4) observed = -8
  unfold finiteKuramotoEnergy kuramotoEnergy
  simp_rw [Fin.sum_univ_four]
  simp [finitePhaseVector, beforeCoupling, observed]
  norm_num

theorem source_to_observed_energy_strict :
    beforeSystem.energy 0 observed < beforeSystem.energy 0 source := by
  rw [source_energy, observed_energy]
  norm_num

theorem source_to_observed_isCyclicNearestNeighborMove :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) source observed := by
  rw [observed_is_backward]
  exact cyclicBackwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 0) source activeRight

theorem source_rate_positive :
    0 < (beforeSystem.rates 0).rate source observed := by
  letI : NeZero (dyadicResolution 0) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive 0)⟩
  rw [Parameters.rates]
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    beforeSystem.mobility beforeSystem.beta beforeSystem.coupling
    beforeSystem.mobility_positive beforeSystem.beta_positive
    source_to_observed_isCyclicNearestNeighborMove]
  exact thermalEdgeRate_positive beforeSystem.mobility beforeSystem.beta
    (cyclicPhaseMesh (dyadicResolution 0))
    (finiteKuramotoEnergy beforeSystem.coupling
      (cyclicPhaseValue (dyadicResolution 0))) source observed
    beforeSystem.mobility_positive beforeSystem.beta_positive
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0))

/-- The physical edge is not merely supported.  Its rate is computed in the
same pre-update system from unit mobility, unit inverse temperature, the
quarter-turn mesh, and the certified `-2 → -8` energy drop. -/
theorem source_rate_exact :
    (beforeSystem.rates 0).rate source observed =
      4 * Real.exp 3 / Real.pi ^ 2 := by
  letI : NeZero (dyadicResolution 0) :=
    ⟨Nat.ne_of_gt (dyadicResolution_positive 0)⟩
  rw [Parameters.rates]
  rw [cyclicGridSparseKuramotoRate_eq_thermalEdgeRate
    beforeSystem.mobility beforeSystem.beta beforeSystem.coupling
    beforeSystem.mobility_positive beforeSystem.beta_positive
    source_to_observed_isCyclicNearestNeighborMove]
  change thermalEdgeRate 1 1 (cyclicPhaseMesh 4)
    (beforeSystem.energy 0) source observed = _
  rw [thermalEdgeRate, source_energy, observed_energy]
  have hmesh : cyclicPhaseMesh 4 = Real.pi / 2 := by
    unfold cyclicPhaseMesh
    ring_nf
  rw [hmesh]
  have hpi : Real.pi ≠ 0 := ne_of_gt Real.pi_pos
  field_simp [hpi]
  ring_nf

theorem source_kernel_positive :
    0 < (beforeSystem.kernel 0).transition source observed := by
  simpa [Parameters.kernel] using
    (beforeSystem.clock 0).transition_positive_of_rate_positive
      (beforeSystem.rates 0) source_rate_positive

def sourceObservationCylinder : Set (ℕ → State) :=
  firstTransitionCylinder source observed

theorem sourceObservationCylinder_probability_positive :
    0 < skeletonMeasure (beforeSystem.initial 0) (beforeSystem.kernel 0)
      sourceObservationCylinder := by
  exact skeletonMeasure_firstTransitionCylinder_positive
    (beforeSystem.initial 0) (beforeSystem.kernel 0) source observed
      source_kernel_positive

theorem sourceClockedObservationCylinder_probability_positive :
    0 < actualInfiniteClockedMeasure beforeSystem 0
      (clockedFirstTransitionCylinder source observed) := by
  simpa [actualInfiniteClockedMeasure] using
    infiniteClockedMeasure_firstTransitionCylinder_positive
      (beforeSystem.clockFrequencyNN 0 : ℝ)
      (actualClockFrequency_positive beforeSystem 0)
      (beforeSystem.initial 0) (beforeSystem.kernel 0) source observed
      source_kernel_positive

/-! ## The addressed loss is positively preconditioned by CLR -/

theorem addressedCouplingLoss_gradient_at_before :
    HasDerivAt (addressedCouplingLoss targetCoupling) (1 / 4) 2 := by
  convert addressedCouplingLoss_hasDerivAt (7 / 4 : ℝ) 2 using 1 <;>
    norm_num [targetCoupling]

/-- The target is fixed first; at the actual pre-update coupling, the full
nonzero-coherence CLR direction is exactly a positive multiple of its
negative addressed-loss gradient. -/
theorem clrDrift_eq_negative_preconditioned_addressedGradient :
    R0 2 - 4 = -(4 * (4 - R0 2)) * (2 - targetCoupling) := by
  norm_num [targetCoupling]
  ring

theorem clr_preconditioner_positive : 0 < 4 * (4 - R0 2) := by
  linarith [R0_two_lt_one]

theorem addressedCouplingLoss_alongCLR_hasDerivAt :
    HasDerivAt
      (fun t ↦ addressedCouplingLoss targetCoupling
        (2 + t * (R0 2 - 4)))
      ((R0 2 - 4) / 4) 0 := by
  simpa [targetCoupling] using
    (show HasDerivAt
      (fun t ↦ addressedCouplingLoss (7 / 4 : ℝ) (2 + t * (R0 2 - 4)))
      ((R0 2 - 4) / 4) 0 by
        convert addressedCouplingLoss_alongLine_hasDerivAt
          (7 / 4 : ℝ) 2 (R0 2 - 4) using 1 <;> ring)

theorem addressedCouplingLoss_alongCLR_derivative_negative :
    (R0 2 - 4) / 4 < 0 := by
  linarith [active_clrDrift_bounds.2]

theorem clrPotential_alongCLR_hasDerivAt :
    HasDerivAt
      (fun t ↦ vonMisesPotential 1 1 1 (2 + t * (R0 2 - 4)))
      (-((R0 2 - 4) ^ 2)) 0 := by
  have hline : HasDerivAt (fun t : ℝ ↦ 2 + t * (R0 2 - 4))
      (R0 2 - 4) 0 := by
    convert ((hasDerivAt_const (x := (0 : ℝ)) (c := (2 : ℝ))).add
      ((hasDerivAt_id (x := (0 : ℝ))).mul_const (R0 2 - 4))) using 1 <;> ring
  have hpotential := clrDrift_eq_neg_grad_vonMisesPotential 1 1 1 2
  have hdrift : clrDrift 1 1 1 2 = R0 2 - 4 := by
    norm_num [clrDrift]
  rw [hdrift] at hpotential
  have hpotentialAt : HasDerivAt (vonMisesPotential 1 1 1)
      (-(R0 2 - 4)) (2 + 0 * (R0 2 - 4)) := by
    simpa using hpotential
  convert hpotentialAt.comp 0 hline using 1 <;> ring

theorem clrPotential_addressedLoss_derivative_link :
    -((R0 2 - 4) ^ 2) =
      (4 * (4 - R0 2)) * ((R0 2 - 4) / 4) := by
  ring

theorem addressed_taskFit_strictly_increases :
    taskFitScore addressedTarget activeCue beforeRepresentation <
      taskFitScore addressedTarget activeCue afterRepresentation :=
  taskFitScore_strict_of_abs_error_strict addressedTarget activeCue
    beforeRepresentation afterRepresentation addressed_error_strictly_contracts

/-! ## Load-bearing ablations and no-free-update controls -/

/-- Removing the coherence feedback term changes the selected value from the
actual `3/2 + R₀(2)/8` to pure weight decay `3/2`. -/
def noCoherenceAfterCoupling : Fin 4 → Fin 4 → ℝ :=
  setReciprocalBond beforeCoupling activeLeft activeRight (3 / 2)

theorem sourceStepCoupling_eq_noCoherence :
    sourceStepCoupling = noCoherenceAfterCoupling := by
  unfold sourceStepCoupling selectedReciprocalCLREuler noCoherenceAfterCoupling
  rw [source_clrDrift_exact]
  congr 1
  norm_num [couplingStep, beforeCoupling, activeLeft, activeRight]

theorem coherence_feedback_changes_active_write :
    afterCoupling activeLeft activeRight -
      noCoherenceAfterCoupling activeLeft activeRight = R0 2 / 8 := by
  rw [afterCoupling_active_exact]
  norm_num [noCoherenceAfterCoupling, activeLeft, activeRight]

theorem coherence_feedback_is_loadBearing :
    afterCoupling ≠ noCoherenceAfterCoupling := by
  intro h
  have hactive := congrFun (congrFun h activeLeft) activeRight
  have hdiff := coherence_feedback_changes_active_write
  rw [hactive, sub_self] at hdiff
  linarith [R0_two_positive]

theorem source_phase_step_differs_from_observed_step :
    sourceStepCoupling ≠ afterCoupling := by
  rw [sourceStepCoupling_eq_noCoherence]
  exact coherence_feedback_is_loadBearing.symm

theorem source_phase_step_not_actual_fixed_alpha_update :
    sourceStepRepresentation ≠
      addressedDeltaUpdate derivedLearningRate addressedTarget
        beforeRepresentation activeCue := by
  rw [← couplingVec_after_eq_addressedDeltaUpdate]
  intro h
  have hactive := congrArg
    (fun w : CouplingRepresentation ↦ w (activeLeft, activeRight)) h
  change sourceStepCoupling activeLeft activeRight =
    afterCoupling activeLeft activeRight at hactive
  rw [sourceStepCoupling_active_exact, afterCoupling_active_exact] at hactive
  linarith [R0_two_positive]

theorem frozen_field_cannot_realize_the_step :
    beforeRepresentation ≠
      addressedDeltaUpdate derivedLearningRate addressedTarget
        beforeRepresentation activeCue := by
  apply frozen_field_forbids_nontrivial_addressedUpdate
  · exact ne_of_gt derivedLearningRate_positive
  · rw [addressed_error_before]
    norm_num
  · exact activeCue_ne_zero

/-- Explicit target-blindness control: a bare CLR drift at fixed state and a
single nonzero gain cannot simultaneously be delta learning toward the fixed
calibrated target coupling `7/4` and the distinct target `0`. -/
theorem bareCLR_cannot_serve_two_targets_at_one_gain (gain : ℝ)
    (hgain : gain ≠ 0) :
    ¬ (R0 2 - 4 = gain * ((7 / 4 : ℝ) - 2) ∧
      R0 2 - 4 = gain * ((0 : ℝ) - 2)) :=
  one_drift_forbids_two_distinct_targets
    (R0 2 - 4) gain 2 (7 / 4) 0 hgain (by norm_num)

/-- If selection is removed and the same nonzero write is also applied to a
protected bond, that protected readout changes. -/
def unselectedProtectedWrite : Fin 4 → Fin 4 → ℝ :=
  setReciprocalBond afterCoupling 2 3
    (afterCoupling 2 3 + couplingStep * (R0 1 - 2))

theorem unselected_write_breaks_protected23 :
    priorReadout (couplingVec unselectedProtectedWrite) protectedCue23 ≠ 2 := by
  have hR : R0 1 - 2 ≠ 0 := by
    linarith [R0_lt_one 1]
  change priorReadout (couplingVec unselectedProtectedWrite)
    (reciprocalBondCue (2 : Fin 4) 3) ≠ 2
  rw [priorReadout_couplingVec_reciprocalBondCue unselectedProtectedWrite (by decide)]
  · simp [unselectedProtectedWrite, couplingStep, afterCoupling_protected23]
    intro h
    apply hR
    linarith
  · simp [unselectedProtectedWrite]

/-! ## One joint derived result bundle, constructed and never assumed as a witness premise -/

structure DerivedCLRCouplingStepGuarantees : Prop where
  physicalEnergyDescent : beforeSystem.energy 0 observed < beforeSystem.energy 0 source
  physicalRate : 0 < (beforeSystem.rates 0).rate source observed
  physicalRateExact : (beforeSystem.rates 0).rate source observed =
    4 * Real.exp 3 / Real.pi ^ 2
  physicalKernel : 0 < (beforeSystem.kernel 0).transition source observed
  physicalCylinder : 0 < skeletonMeasure (beforeSystem.initial 0)
    (beforeSystem.kernel 0) sourceObservationCylinder
  clockedCylinder : 0 < actualInfiniteClockedMeasure beforeSystem 0
    (clockedFirstTransitionCylinder source observed)
  derivedUpdate : afterRepresentation =
    addressedDeltaUpdate derivedLearningRate addressedTarget
      beforeRepresentation activeCue
  cueNormSq : inner ℝ activeCue activeCue = 2
  normalizedStability : derivedLearningRate * 2 < 2
  representationChanges : afterRepresentation ≠ beforeRepresentation
  errorContracts :
    |addressedTargetError addressedTarget afterRepresentation activeCue| <
      |addressedTargetError addressedTarget beforeRepresentation activeCue|
  protected12 : priorReadout beforeRepresentation protectedCue12 = 2 ∧
    priorReadout afterRepresentation protectedCue12 = 2
  protected23 : priorReadout beforeRepresentation protectedCue23 = 2 ∧
    priorReadout afterRepresentation protectedCue23 = 2
  postReciprocal : ∀ i j, afterCoupling i j = afterCoupling j i
  postNonnegative : ∀ i j, 0 ≤ afterCoupling i j
  postConnected : (positiveSupportGraph afterCoupling).Connected
  addressedLossDescent : HasDerivAt
    (fun t ↦ addressedCouplingLoss targetCoupling (2 + t * (R0 2 - 4)))
    ((R0 2 - 4) / 4) 0
  gradientPreconditioning :
    R0 2 - 4 = -(4 * (4 - R0 2)) * (2 - targetCoupling)
  addressedLossDerivativeNegative : (R0 2 - 4) / 4 < 0
  positivePreconditioner : 0 < 4 * (4 - R0 2)
  coherenceTermLoadBearing : afterCoupling ≠ noCoherenceAfterCoupling
  sourceAlignmentAblation : sourceStepCoupling = noCoherenceAfterCoupling
  sourceStepNoncontracting :
    |addressedTargetError addressedTarget sourceStepRepresentation activeCue| =
      |addressedTargetError addressedTarget beforeRepresentation activeCue|
  phaseEdgeChangesCLRWrite : sourceStepCoupling ≠ afterCoupling
  sourceStepFailsActualFixedRate : sourceStepRepresentation ≠
    addressedDeltaUpdate derivedLearningRate addressedTarget
      beforeRepresentation activeCue
  frozenFieldFails : beforeRepresentation ≠
    addressedDeltaUpdate derivedLearningRate addressedTarget
      beforeRepresentation activeCue
  targetBlindness : ∀ gain : ℝ, gain ≠ 0 →
    ¬ (R0 2 - 4 = gain * ((7 / 4 : ℝ) - 2) ∧
      R0 2 - 4 = gain * ((0 : ℝ) - 2))
  unselectedWriteBreaksProtected :
    priorReadout (couplingVec unselectedProtectedWrite) protectedCue23 ≠ 2

theorem derivedCLRCouplingStepGuarantees : DerivedCLRCouplingStepGuarantees where
  physicalEnergyDescent := source_to_observed_energy_strict
  physicalRate := source_rate_positive
  physicalRateExact := source_rate_exact
  physicalKernel := source_kernel_positive
  physicalCylinder := sourceObservationCylinder_probability_positive
  clockedCylinder := sourceClockedObservationCylinder_probability_positive
  derivedUpdate := couplingVec_after_eq_addressedDeltaUpdate
  cueNormSq := activeCue_normSq
  normalizedStability := derivedLearningRate_normalized_lt_two
  representationChanges := representation_changes
  errorContracts := addressed_error_strictly_contracts
  protected12 := protected12_readout_preserved_nonzero
  protected23 := protected23_readout_preserved_nonzero
  postReciprocal := afterCoupling_symmetric
  postNonnegative := afterCoupling_nonnegative
  postConnected := after_positiveSupportGraph_connected
  addressedLossDescent := addressedCouplingLoss_alongCLR_hasDerivAt
  gradientPreconditioning := clrDrift_eq_negative_preconditioned_addressedGradient
  addressedLossDerivativeNegative := addressedCouplingLoss_alongCLR_derivative_negative
  positivePreconditioner := clr_preconditioner_positive
  coherenceTermLoadBearing := coherence_feedback_is_loadBearing
  sourceAlignmentAblation := sourceStepCoupling_eq_noCoherence
  sourceStepNoncontracting := sourceStep_error_magnitude_eq_before
  phaseEdgeChangesCLRWrite := source_phase_step_differs_from_observed_step
  sourceStepFailsActualFixedRate := source_phase_step_not_actual_fixed_alpha_update
  frozenFieldFails := frozen_field_cannot_realize_the_step
  targetBlindness := bareCLR_cannot_serve_two_targets_at_one_gain
  unselectedWriteBreaksProtected := unselected_write_breaks_protected23

def node_explicitCLRCouplingLearningWitness : NodeMeta :=
  { decl := ``derivedCLRCouplingStepGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "EXPLICIT CLR-DERIVED COUPLING LEARNING: a positive-rate four-site path edge changes c=0 to c=1 and turns on nonzero R0(2) feedback in a definitionally CLR reciprocal field write; the actual coupling vector provably realizes an exact addressed update with strict contraction, two nonzero protected bonds, and connected post-support",
    paper := "operator-split oscillator-to-coupling-learning witness; fixed target K=7/4, pre-update K=2, c=1, eta=r=1, h=1/8; source c=0 ablation is noncontracting; target-causality and immutable-Parameters boundaries explicit" }

def explicitCLRCouplingLearningWitnessScope : String :=
  "four sites on a connected reciprocal path; one same-pre-system positive physical phase edge changes the active alignment c=0 to c=1 before one slower selected coupling write; post-field definitionally selectedReciprocalCLREuler, never supplied; nonzero R0(2) term is necessary for strict contraction because the source-alignment step only flips equal-magnitude error; fixed calibrated R0-independent target K=7/4; exact local positive-preconditioned addressed-loss descent, exact couplingVec delta decoding with nonunit-cue normalization, strict contraction, two nonzero protected bonds, reciprocal nonnegative connected post graph; no arbitrary-target theorem, target-to-alignment law beyond this explicit edge, joint phase/coupling Markov process, runtime receipt, or claim that immutable Parameters changes in place"

end

end ExplicitCLRCouplingLearningWitness
end Foundation.Rung0
