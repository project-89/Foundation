/-
Rung 0 -- a target-causal two-step CLR coupling witness.

This module strengthens the one-step CLR-derived witness in two ways.  First,
the task target enters before CLR: it determines a phase nudge, hence the
observed bond alignment and the sign of the CLR drift.  Second, one prospective
residual selector is reapplied after the first derived field write.  The first
contraction changes the residual ranking, so the same selector chooses a
different bond for the second write.

The carrier is the connected reciprocal path

  0 --(2)-- 1 --(1)-- 2 --(2)-- 3.

The endpoint bonds are selected; the middle bond is a nonzero protected
connector.  Targets are a closed two-constructor type, not a structure with a
fillable after-state.  At dyadic level one, both target phases are genuine
nearest neighbours of the common eighth-turn source phase.

Nothing below claims that bare CLR knows a task target.  The proved mechanism
is target-controlled phase nudging followed by the existing target-blind CLR
law, in an operator-split adaptive carrier.  It is not yet a joint all-time
phase/coupling Markov process.
-/
import Foundation.Rung0_Substrate.CLRCouplingFieldDynamics
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding
import Foundation.Rung0_Substrate.SequentialAddressedLearning

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open Foundation.Bessel
open OscillatorContinuumRestingPoint
open SparseNoisyOscillatorThermodynamics
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open FiniteFourierGeneratorAlgebra
open CLRCouplingFieldDynamics
open OscillatorLearningRealizationBridge
open DyadicKuramotoGeneratorDynkinBinding

namespace TargetCausalTwoStepCLRWitness

noncomputable section

/-! ## Closed targets, prospective addresses, and the initial carrier -/

/-- The only task targets admitted by this witness.  `strengthen` asks for
coupling `5/2` and coherent phase alignment; `weaken` asks for coupling `3/2`
and a quarter-turn alignment. -/
inductive BinaryTarget where
  | weaken
  | strengthen
deriving DecidableEq, Repr

abbrev CouplingRepresentation := EuclideanSpace ℝ (Fin 4 × Fin 4)

def targetCoupling : BinaryTarget → ℝ
  | .weaken => 3 / 2
  | .strengthen => 5 / 2

def targetReadout (target : BinaryTarget) : ℝ := 2 * targetCoupling target

/-- The two candidate reciprocal endpoint bonds. -/
inductive EndpointBond where
  | left
  | right
deriving DecidableEq, Repr

def bondMoving : EndpointBond → Fin 4
  | .left => 0
  | .right => 3

def bondAnchor : EndpointBond → Fin 4
  | .left => 1
  | .right => 2

def bondCue (bond : EndpointBond) : CouplingRepresentation :=
  reciprocalBondCue (bondMoving bond) (bondAnchor bond)

abbrev TargetTable := EndpointBond → BinaryTarget

/-- One fixed exogenous task: strengthen the left endpoint bond and weaken the
right endpoint bond. -/
def mixedTarget : TargetTable
  | .left => .strengthen
  | .right => .weaken

/-- Target-only counterfactual with the two task labels exchanged. -/
def swappedTarget : TargetTable
  | .left => .weaken
  | .right => .strengthen

/-- Connected reciprocal path `0 --(2)-- 1 --(1)-- 2 --(2)-- 3`. -/
def initialCoupling : CouplingField 4 :=
  ![![0, 2, 0, 0],
    ![2, 0, 1, 0],
    ![0, 1, 0, 2],
    ![0, 0, 2, 0]]

@[simp] theorem initialCoupling_left : initialCoupling 0 1 = 2 := rfl
@[simp] theorem initialCoupling_left_reverse : initialCoupling 1 0 = 2 := rfl
@[simp] theorem initialCoupling_bridge : initialCoupling 1 2 = 1 := rfl
@[simp] theorem initialCoupling_bridge_reverse : initialCoupling 2 1 = 1 := rfl
@[simp] theorem initialCoupling_right : initialCoupling 3 2 = 2 := rfl
@[simp] theorem initialCoupling_right_reverse : initialCoupling 2 3 = 2 := rfl

theorem initialCoupling_symmetric (i j : Fin 4) :
    initialCoupling i j = initialCoupling j i := by
  fin_cases i <;> fin_cases j <;> rfl

abbrev Phase := Fin (dyadicResolution 1)
abbrev PhaseState := CyclicPhaseConfiguration 4 (dyadicResolution 1)

def phase0 : Phase := ⟨0, by norm_num [dyadicResolution]⟩
def phase1 : Phase := ⟨1, by norm_num [dyadicResolution]⟩
def phase2 : Phase := ⟨2, by norm_num [dyadicResolution]⟩

@[simp] theorem cyclicPhaseValue_phase0 : cyclicPhaseValue 8 phase0 = 0 := by
  simp [cyclicPhaseValue, phase0, dyadicResolution]

@[simp] theorem cyclicPhaseValue_phase1 :
    cyclicPhaseValue 8 phase1 = Real.pi / 4 := by
  simp [cyclicPhaseValue, phase1, dyadicResolution]
  ring

@[simp] theorem cyclicPhaseValue_phase2 :
    cyclicPhaseValue 8 phase2 = Real.pi / 2 := by
  simp [cyclicPhaseValue, phase2, dyadicResolution]
  ring

def targetPhase : BinaryTarget → Phase
  | .weaken => phase2
  | .strengthen => phase0

/-- The CLR alignment is decoded from the target-produced phase.  It is not a
second lookup table that could silently drift away from `targetPhase`. -/
noncomputable def targetAlignment (target : BinaryTarget) : ℝ :=
  Real.cos (cyclicPhaseValue 8 (targetPhase target) -
    cyclicPhaseValue 8 phase0)

/-- Both endpoint oscillators start at the common quarter-turn phase. -/
def initialPhase : PhaseState := ![phase1, phase0, phase0, phase1]

/-- Target-controlled hard nudge of exactly the selected endpoint.  It uses
only the target table, the prospective address, and the current phase state. -/
def targetPhaseNudge (targets : TargetTable) (bond : EndpointBond)
    (phase : PhaseState) : PhaseState :=
  Function.update phase (bondMoving bond) (targetPhase (targets bond))

/-- Current absolute scalar coupling residual at a candidate bond. -/
noncomputable def bondResidual (targets : TargetTable) (field : CouplingField 4)
    (bond : EndpointBond) : ℝ :=
  |addressedTargetError (targetReadout (targets bond)) (couplingVec field)
      (bondCue bond)|

theorem bondResidual_eq_of_symmetric (targets : TargetTable)
    (field : CouplingField 4) (bond : EndpointBond)
    (hsym : ∀ i j, field i j = field j i) :
    bondResidual targets field bond =
      |targetReadout (targets bond) -
        2 * field (bondMoving bond) (bondAnchor bond)| := by
  cases bond
  · unfold bondResidual addressedTargetError bondCue bondMoving bondAnchor
    rw [priorReadout_couplingVec_reciprocalBondCue field (by decide)
      (hsym 1 0)]
  · unfold bondResidual addressedTargetError bondCue bondMoving bondAnchor
    rw [priorReadout_couplingVec_reciprocalBondCue field (by decide)
      (hsym 2 3)]

/-- Prospective residual selector with a fixed left tie-break.  It cannot see a
destination phase, a post-field, or a proof that a candidate contracts. -/
noncomputable def selectBond (targets : TargetTable) (field : CouplingField 4) :
    EndpointBond :=
  if bondResidual targets field .right ≤ bondResidual targets field .left then
    .left else .right

/-! ## One target-driven operator-split step and its two-step iteration -/

structure AdaptiveState where
  phase : PhaseState
  coupling : CouplingField 4

/-- Domain invariant for the absolute target-phase coding: both endpoint
anchors remain at phase zero.  The fail-closed executor checks this invariant
before and after every proposal. -/
def AnchorsFixed (state : AdaptiveState) : Prop :=
  state.phase 1 = phase0 ∧ state.phase 2 = phase0

def initialState : AdaptiveState where
  phase := initialPhase
  coupling := initialCoupling

/-- Fixed Bessel response used by every task and every selected step. -/
def rho : ℝ := R0 2

/-- One target-independent CLR radius. -/
def matchedRadius : ℝ := 8 / rho

/-- One common represented learning rate for both target classes. -/
def commonLearningRate : ℝ := rho / 2

def phaseVector (phase : PhaseState) : EuclideanSpace ℝ (Fin 4) :=
  finitePhaseVector (cyclicPhaseValue 8) phase

/-- One proposed step: select from current residuals, apply the target phase
nudge, then definitionally form the reciprocal CLR Euler write.  Execution is
validated separately so a diagonal or unsupported phase proposal cannot write
the coupling field. -/
noncomputable def proposedTargetCausalStep (targets : TargetTable)
    (state : AdaptiveState) : AdaptiveState :=
  let selected := selectBond targets state.coupling
  let observed := targetPhaseNudge targets selected state.phase
  { phase := observed
    coupling := selectedReciprocalCLREuler 1 matchedRadius 1
      (phaseVector observed) state.coupling
      (bondMoving selected) (bondAnchor selected) }

/-- Fail-closed executor: an unsupported phase proposal produces no adaptive
state and therefore no coupling write. -/
noncomputable def lawfulTargetCausalStep (targets : TargetTable)
    (state : AdaptiveState) : Option AdaptiveState := by
  classical
  let proposed := proposedTargetCausalStep targets state
  exact if AnchorsFixed state ∧ AnchorsFixed proposed ∧
    CyclicNearestNeighborMove (dyadicResolution_positive 1)
      state.phase proposed.phase then some proposed else none

def firstState : AdaptiveState := proposedTargetCausalStep mixedTarget initialState
def secondState : AdaptiveState := proposedTargetCausalStep mixedTarget firstState

/-- Counterfactual: keep the first observed phase but freeze the first coupling
write.  Reapplying the same selector must then expose why the first write was
load-bearing. -/
def frozenFirstState : AdaptiveState where
  phase := firstState.phase
  coupling := initialCoupling

def swappedFirstState : AdaptiveState := proposedTargetCausalStep swappedTarget initialState
def swappedSecondState : AdaptiveState := proposedTargetCausalStep swappedTarget swappedFirstState

/-! ## Target-to-alignment and CLR arithmetic -/

theorem rho_positive : 0 < rho := by
  unfold rho R0
  exact div_pos (I1_pos 2 (by norm_num)) (I0_pos 2)

theorem rho_ne_zero : rho ≠ 0 := rho_positive.ne'

theorem rho_lt_one : rho < 1 := R0_lt_one 2

theorem matchedRadius_positive : 0 < matchedRadius := by
  exact div_pos (by norm_num) rho_positive

theorem commonLearningRate_positive : 0 < commonLearningRate := by
  exact div_pos rho_positive (by norm_num)

theorem targetPhase_alignment (target : BinaryTarget) :
    Real.cos (cyclicPhaseValue 8 (targetPhase target) -
      cyclicPhaseValue 8 phase0) = targetAlignment target := by
  rfl

@[simp] theorem targetAlignment_weaken : targetAlignment .weaken = 0 := by
  simp [targetAlignment, targetPhase, Real.cos_pi_div_two]

@[simp] theorem targetAlignment_strengthen : targetAlignment .strengthen = 1 := by
  simp [targetAlignment, targetPhase]

/-- With one common radius, the target-produced alignments turn the same bare
CLR law into equal-and-opposite task directions. -/
theorem targetAligned_clrDrift_exact (target : BinaryTarget) :
    clrDrift 1 matchedRadius (targetAlignment target) 2 =
      match target with
      | .weaken => -(rho / 2)
      | .strengthen => rho / 2 := by
  cases target <;>
    simp [clrDrift, matchedRadius, targetAlignment, targetPhase,
      Real.cos_pi_div_two]
  · field_simp [rho_ne_zero]
    ring
  · rw [show R0 2 = rho from rfl]
    field_simp [rho_ne_zero]
    ring

/-- The same drift is a common positive-preconditioned negative gradient of
the target-selected scalar coupling loss, for both closed targets. -/
theorem targetAligned_clrDrift_eq_negativeGradient (target : BinaryTarget) :
    clrDrift 1 matchedRadius (targetAlignment target) 2 =
      -rho * (2 - targetCoupling target) := by
  cases target <;>
    rw [targetAligned_clrDrift_exact] <;>
    simp [targetCoupling] <;> ring

theorem targetAligned_clrDrift_is_typed_negativeGradient
    (target : BinaryTarget) :
    HasDerivAt (addressedCouplingLoss (targetCoupling target))
        (2 - targetCoupling target) 2 ∧
      clrDrift 1 matchedRadius (targetAlignment target) 2 =
        -rho * (2 - targetCoupling target) := by
  exact ⟨addressedCouplingLoss_hasDerivAt (targetCoupling target) 2,
    targetAligned_clrDrift_eq_negativeGradient target⟩

theorem targetAlignment_distinct :
    targetAlignment .weaken ≠ targetAlignment .strengthen := by
  norm_num [targetAlignment, targetPhase, Real.cos_pi_div_two]

theorem targetAligned_drifts_distinct :
    clrDrift 1 matchedRadius (targetAlignment .weaken) 2 ≠
      clrDrift 1 matchedRadius (targetAlignment .strengthen) 2 := by
  rw [targetAligned_clrDrift_exact, targetAligned_clrDrift_exact]
  linarith [rho_positive]

/-- A deliberately miscalibrated common radius. -/
def unmatchedRadius : ℝ := 4 / rho

theorem unmatchedRadius_strengthen_drift_zero :
    clrDrift 1 unmatchedRadius (targetAlignment .strengthen) 2 = 0 := by
  simp [clrDrift, unmatchedRadius, targetAlignment, targetPhase]
  rw [show R0 2 = rho from rfl]
  field_simp [rho_ne_zero]
  norm_num

theorem unmatchedRadius_weaken_drift_exact :
    clrDrift 1 unmatchedRadius (targetAlignment .weaken) 2 = -rho := by
  simp [clrDrift, unmatchedRadius, targetAlignment, targetPhase,
    Real.cos_pi_div_two]
  field_simp [rho_ne_zero]
  ring

theorem unmatchedRadius_fails_both_target_directions :
    ¬ (clrDrift 1 unmatchedRadius (targetAlignment .strengthen) 2 = rho / 2 ∧
      clrDrift 1 unmatchedRadius (targetAlignment .weaken) 2 = -(rho / 2)) := by
  rw [unmatchedRadius_strengthen_drift_zero,
    unmatchedRadius_weaken_drift_exact]
  intro h
  linarith [rho_positive]

/-- Bare target-blind CLR cannot use one scalar drift as the nonzero descent
direction toward both distinct coupling targets. -/
theorem oneAlignment_cannot_realize_both_targets (alignment : ℝ) :
    ¬ (clrDrift 1 matchedRadius alignment 2 =
          rho * (targetCoupling .strengthen - 2) ∧
        clrDrift 1 matchedRadius alignment 2 =
          rho * (targetCoupling .weaken - 2)) := by
  exact one_drift_forbids_two_distinct_targets
    (clrDrift 1 matchedRadius alignment 2) rho 2
    (targetCoupling .strengthen) (targetCoupling .weaken)
    rho_ne_zero (by norm_num [targetCoupling])

/-! ## Selector staging and exact derived states -/

theorem initial_left_residual :
    bondResidual mixedTarget initialCoupling .left = 1 := by
  rw [bondResidual_eq_of_symmetric mixedTarget initialCoupling .left
    initialCoupling_symmetric]
  norm_num [mixedTarget, targetReadout, targetCoupling, bondMoving, bondAnchor]

theorem initial_right_residual :
    bondResidual mixedTarget initialCoupling .right = 1 := by
  rw [bondResidual_eq_of_symmetric mixedTarget initialCoupling .right
    initialCoupling_symmetric]
  norm_num [mixedTarget, targetReadout, targetCoupling, bondMoving, bondAnchor]

theorem first_selection : selectBond mixedTarget initialCoupling = .left := by
  simp [selectBond, initial_left_residual, initial_right_residual]

theorem first_phase_exact :
    firstState.phase = ![phase0, phase0, phase0, phase1] := by
  funext i
  fin_cases i <;>
    simp [firstState, proposedTargetCausalStep, initialState, first_selection,
      targetPhaseNudge, mixedTarget, bondMoving, targetPhase, initialPhase,
      phase0, phase1]

theorem first_phase_def :
    firstState.phase = targetPhaseNudge mixedTarget .left initialPhase := by
  simp [firstState, proposedTargetCausalStep, initialState, first_selection,
    bondMoving, bondAnchor]

theorem first_selected_alignment :
    Real.cos (phaseVector firstState.phase 0 - phaseVector firstState.phase 1) = 1 := by
  rw [first_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem first_selected_alignment_from_target :
    Real.cos (phaseVector firstState.phase 0 - phaseVector firstState.phase 1) =
      targetAlignment (mixedTarget .left) := by
  rw [first_selected_alignment]
  simp [mixedTarget]

theorem first_coupling_def :
    firstState.coupling = selectedReciprocalCLREuler 1 matchedRadius 1
      (phaseVector (targetPhaseNudge mixedTarget .left initialPhase))
      initialCoupling 0 1 := by
  simp [firstState, proposedTargetCausalStep, initialState, first_selection,
    bondMoving, bondAnchor]

theorem first_coupling_eq_setReciprocalBond :
    firstState.coupling =
      setReciprocalBond initialCoupling 0 1 (2 + rho / 2) := by
  rw [first_coupling_def]
  unfold selectedReciprocalCLREuler
  rw [← first_phase_def, first_selected_alignment_from_target,
    initialCoupling_left]
  have hdrift :
      clrDrift 1 matchedRadius (targetAlignment (mixedTarget .left)) 2 =
        rho / 2 := by
    simpa [mixedTarget] using
      targetAligned_clrDrift_exact BinaryTarget.strengthen
  rw [hdrift]
  congr 1
  ring

theorem first_coupling_left_exact :
    firstState.coupling 0 1 = 2 + rho / 2 := by
  rw [first_coupling_eq_setReciprocalBond,
    setReciprocalBond_forward (hij := by decide)]

theorem first_coupling_right_unchanged : firstState.coupling 3 2 = 2 := by
  rw [first_coupling_eq_setReciprocalBond]
  simp [setReciprocalBond, initialCoupling]

theorem first_coupling_bridge_unchanged : firstState.coupling 1 2 = 1 := by
  rw [first_coupling_eq_setReciprocalBond]
  simp [setReciprocalBond, initialCoupling]

theorem firstCoupling_symmetric (i j : Fin 4) :
    firstState.coupling i j = firstState.coupling j i := by
  rw [first_coupling_def]
  exact selectedReciprocalCLREuler_symmetric 1 matchedRadius 1
    (phaseVector (targetPhaseNudge mixedTarget .left initialPhase))
      initialCoupling 0 1
      initialCoupling_symmetric i j

theorem first_left_residual :
    bondResidual mixedTarget firstState.coupling .left = 1 - rho := by
  rw [bondResidual_eq_of_symmetric mixedTarget firstState.coupling .left
    firstCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  rw [first_coupling_left_exact]
  simp [mixedTarget, targetReadout, targetCoupling]
  rw [abs_of_nonneg]
  · ring
  · linarith [rho_lt_one]

theorem first_right_residual :
    bondResidual mixedTarget firstState.coupling .right = 1 := by
  rw [bondResidual_eq_of_symmetric mixedTarget firstState.coupling .right
    firstCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  rw [first_coupling_right_unchanged]
  norm_num [mixedTarget, targetReadout, targetCoupling, bondMoving, bondAnchor]

theorem selector_switches_right :
    selectBond mixedTarget firstState.coupling = .right := by
  have hstrict : 1 - rho < (1 : ℝ) := by
    linarith [rho_positive]
  unfold selectBond
  rw [first_left_residual, first_right_residual]
  simp only [ite_eq_right_iff]
  intro h
  linarith

theorem second_phase_exact :
    secondState.phase = ![phase0, phase0, phase0, phase2] := by
  funext i
  fin_cases i <;>
    simp [secondState, proposedTargetCausalStep, selector_switches_right,
      targetPhaseNudge, mixedTarget, bondMoving, targetPhase,
      first_phase_exact, phase0, phase1, phase2]

theorem second_phase_def :
    secondState.phase = targetPhaseNudge mixedTarget .right firstState.phase := by
  simp [secondState, proposedTargetCausalStep, selector_switches_right,
    bondMoving, bondAnchor]

theorem first_phase_is_backward :
    firstState.phase = cyclicBackwardConfiguration
      (dyadicResolution_positive 1) initialPhase 0 := by
  rw [first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicBackwardConfiguration, cyclicPred, initialPhase, phase0,
      phase1, dyadicResolution]

theorem first_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 1)
      initialState.phase firstState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 1)
    initialPhase firstState.phase
  rw [first_phase_is_backward]
  exact cyclicBackwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 1) initialPhase 0

theorem second_phase_is_forward :
    secondState.phase = cyclicForwardConfiguration
      (dyadicResolution_positive 1) firstState.phase 3 := by
  rw [second_phase_exact, first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicForwardConfiguration, cyclicSucc, phase0, phase1, phase2,
      dyadicResolution]

theorem second_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 1)
      firstState.phase secondState.phase := by
  rw [second_phase_is_forward]
  exact cyclicForwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 1) firstState.phase 3

theorem initial_anchors_fixed : AnchorsFixed initialState := by
  constructor <;> rfl

theorem first_anchors_fixed : AnchorsFixed firstState := by
  rw [AnchorsFixed, first_phase_exact]
  constructor <;> rfl

theorem second_anchors_fixed : AnchorsFixed secondState := by
  rw [AnchorsFixed, second_phase_exact]
  constructor <;> rfl

theorem second_selected_alignment :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 2) = 0 := by
  rw [second_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem second_selected_alignment_from_target :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 2) =
      targetAlignment (mixedTarget .right) := by
  rw [second_selected_alignment]
  simp [mixedTarget]

theorem second_coupling_def :
    secondState.coupling = selectedReciprocalCLREuler 1 matchedRadius 1
      (phaseVector (targetPhaseNudge mixedTarget .right firstState.phase))
      firstState.coupling 3 2 := by
  simp [secondState, proposedTargetCausalStep, selector_switches_right,
    bondMoving, bondAnchor]

theorem second_coupling_eq_setReciprocalBond :
    secondState.coupling =
      setReciprocalBond firstState.coupling 3 2 (2 - rho / 2) := by
  rw [second_coupling_def]
  unfold selectedReciprocalCLREuler
  rw [← second_phase_def, second_selected_alignment_from_target,
    first_coupling_right_unchanged]
  have hdrift :
      clrDrift 1 matchedRadius (targetAlignment (mixedTarget .right)) 2 =
        -(rho / 2) := by
    simpa [mixedTarget] using targetAligned_clrDrift_exact BinaryTarget.weaken
  rw [hdrift]
  congr 1
  ring

theorem second_coupling_right_exact :
    secondState.coupling 3 2 = 2 - rho / 2 := by
  rw [second_coupling_eq_setReciprocalBond,
    setReciprocalBond_forward (hij := by decide)]

theorem second_coupling_left_preserved :
    secondState.coupling 0 1 = 2 + rho / 2 := by
  rw [second_coupling_eq_setReciprocalBond]
  simp [setReciprocalBond, first_coupling_left_exact]

theorem second_coupling_bridge_preserved : secondState.coupling 1 2 = 1 := by
  rw [second_coupling_eq_setReciprocalBond]
  simp [setReciprocalBond, first_coupling_bridge_unchanged]

theorem secondCoupling_symmetric (i j : Fin 4) :
    secondState.coupling i j = secondState.coupling j i := by
  rw [second_coupling_def]
  exact selectedReciprocalCLREuler_symmetric 1 matchedRadius 1
    (phaseVector (targetPhaseNudge mixedTarget .right firstState.phase))
      firstState.coupling 3 2
      firstCoupling_symmetric i j

theorem secondCoupling_nonnegative (i j : Fin 4) :
    0 ≤ secondState.coupling i j := by
  rw [second_coupling_eq_setReciprocalBond,
    first_coupling_eq_setReciprocalBond]
  fin_cases i <;> fin_cases j <;>
    simp [setReciprocalBond, initialCoupling] <;>
    linarith [rho_positive, rho_lt_one]

/-- Undirected positive reciprocal support of a concrete coupling field. -/
def positiveSupportGraph (field : CouplingField 4) : SimpleGraph (Fin 4) where
  Adj i j := i ≠ j ∧ 0 < field i j ∧ 0 < field j i
  symm := by
    rintro i j ⟨hne, hij, hji⟩
    exact ⟨hne.symm, hji, hij⟩
  loopless := ⟨fun _ h ↦ h.1 rfl⟩

theorem second_positiveSupportGraph_eq_path :
    positiveSupportGraph secondState.coupling = SimpleGraph.pathGraph 4 := by
  ext i j
  rw [SimpleGraph.pathGraph_adj, second_coupling_eq_setReciprocalBond,
    first_coupling_eq_setReciprocalBond]
  fin_cases i <;> fin_cases j <;>
    simp [positiveSupportGraph, setReciprocalBond, initialCoupling] <;>
    linarith [rho_positive, rho_lt_one]

theorem second_positiveSupportGraph_connected :
    (positiveSupportGraph secondState.coupling).Connected := by
  rw [second_positiveSupportGraph_eq_path]
  simpa using SimpleGraph.pathGraph_connected 3

/-- Counterfactual removal of the protected connector after both writes. -/
def bridgeDeletedCoupling : CouplingField 4 :=
  setReciprocalBond secondState.coupling 1 2 0

theorem bridge_is_positive_support :
    (positiveSupportGraph secondState.coupling).Adj 1 2 := by
  simp [positiveSupportGraph, second_coupling_bridge_preserved,
    secondCoupling_symmetric]

/-- Deleting the middle bond leaves no support edge across the explicit
`{0,1} | {2,3}` cut.  Its certified role is connectivity/protected memory,
not generation of either endpoint CLR drift. -/
theorem bridgeDeletion_separates_support (i j : Fin 4)
    (hi : i.val ≤ 1) (hj : 2 ≤ j.val) :
    ¬ (positiveSupportGraph bridgeDeletedCoupling).Adj i j := by
  change ¬ (i ≠ j ∧ 0 < bridgeDeletedCoupling i j ∧
    0 < bridgeDeletedCoupling j i)
  unfold bridgeDeletedCoupling
  rw [second_coupling_eq_setReciprocalBond,
    first_coupling_eq_setReciprocalBond]
  fin_cases i <;> fin_cases j <;>
    simp_all [setReciprocalBond, initialCoupling]

theorem frozen_selector_repeats_left :
    selectBond mixedTarget frozenFirstState.coupling = .left := by
  exact first_selection

theorem frozen_second_phase_is_diagonal :
    (targetPhaseNudge mixedTarget
      (selectBond mixedTarget frozenFirstState.coupling)
      frozenFirstState.phase) = frozenFirstState.phase := by
  rw [frozen_selector_repeats_left]
  funext i
  fin_cases i <;>
    simp [frozenFirstState, targetPhaseNudge, mixedTarget, bondMoving,
      targetPhase, first_phase_exact]

theorem lawful_first_step :
    lawfulTargetCausalStep mixedTarget initialState = some firstState := by
  unfold lawfulTargetCausalStep
  rw [show proposedTargetCausalStep mixedTarget initialState = firstState from rfl]
  simp [initial_anchors_fixed, first_anchors_fixed, first_phase_move_supported]

theorem lawful_second_step :
    lawfulTargetCausalStep mixedTarget firstState = some secondState := by
  unfold lawfulTargetCausalStep
  rw [show proposedTargetCausalStep mixedTarget firstState = secondState from rfl]
  simp [first_anchors_fixed, second_anchors_fixed, second_phase_move_supported]

theorem lawful_frozen_second_rejected :
    lawfulTargetCausalStep mixedTarget frozenFirstState = none := by
  classical
  unfold lawfulTargetCausalStep
  have hphase :
      (proposedTargetCausalStep mixedTarget frozenFirstState).phase =
        frozenFirstState.phase := by
    change targetPhaseNudge mixedTarget
      (selectBond mixedTarget frozenFirstState.coupling)
      frozenFirstState.phase = frozenFirstState.phase
    exact frozen_second_phase_is_diagonal
  change (if AnchorsFixed frozenFirstState ∧
      AnchorsFixed (proposedTargetCausalStep mixedTarget frozenFirstState) ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 1)
        frozenFirstState.phase
        (proposedTargetCausalStep mixedTarget frozenFirstState).phase then
        some (proposedTargetCausalStep mixedTarget frozenFirstState)
      else none) = none
  rw [hphase]
  simp [cyclicNearestNeighborMove_irrefl]

/-! ## Exact represented composition -/

def leftCue : CouplingRepresentation := bondCue .left
def rightCue : CouplingRepresentation := bondCue .right
def bridgeCue : CouplingRepresentation := reciprocalBondCue 1 2

def initialRepresentation : CouplingRepresentation := couplingVec initialCoupling
def firstRepresentation : CouplingRepresentation := couplingVec firstState.coupling
def secondRepresentation : CouplingRepresentation := couplingVec secondState.coupling

theorem first_representation_eq_addressedUpdate :
    firstRepresentation = addressedDeltaUpdate commonLearningRate
      (targetReadout .strengthen) initialRepresentation leftCue := by
  unfold firstRepresentation initialRepresentation leftCue
  rw [first_coupling_eq_setReciprocalBond]
  apply couplingVec_setReciprocalBond_eq_addressedDeltaUpdate
    initialCoupling (by decide)
  · rfl
  · simp [commonLearningRate, targetReadout, targetCoupling]
    ring

theorem second_representation_eq_addressedUpdate :
    secondRepresentation = addressedDeltaUpdate commonLearningRate
      (targetReadout .weaken) firstRepresentation rightCue := by
  unfold secondRepresentation firstRepresentation rightCue
  rw [second_coupling_eq_setReciprocalBond]
  apply couplingVec_setReciprocalBond_eq_addressedDeltaUpdate
    firstState.coupling (by decide)
  · exact firstCoupling_symmetric 2 3
  · simp [commonLearningRate, targetReadout, targetCoupling,
      first_coupling_right_unchanged]
    ring

theorem two_step_representation_eq_nestedAddressedUpdates :
    secondRepresentation =
      addressedDeltaUpdate commonLearningRate (targetReadout .weaken)
        (addressedDeltaUpdate commonLearningRate (targetReadout .strengthen)
          initialRepresentation leftCue) rightCue := by
  rw [second_representation_eq_addressedUpdate,
    first_representation_eq_addressedUpdate]

theorem selectedCues_orthogonal : inner ℝ leftCue rightCue = 0 := by
  simp [leftCue, rightCue, bondCue, bondMoving, bondAnchor,
    reciprocalBondCue, inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem leftCue_normSq : inner ℝ leftCue leftCue = 2 := by
  unfold leftCue bondCue reciprocalBondCue
  simp only [bondMoving, bondAnchor, inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem rightCue_normSq : inner ℝ rightCue rightCue = 2 := by
  unfold rightCue bondCue reciprocalBondCue
  simp only [bondMoving, bondAnchor, inner_add_left, inner_add_right]
  simp [EuclideanSpace.inner_single_left]
  norm_num

theorem rightCue_bridge_orthogonal : inner ℝ rightCue bridgeCue = 0 := by
  simp [rightCue, bridgeCue, bondCue, bondMoving, bondAnchor,
    reciprocalBondCue, inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem leftCue_bridge_orthogonal : inner ℝ leftCue bridgeCue = 0 := by
  simp [leftCue, bridgeCue, bondCue, bondMoving, bondAnchor,
    reciprocalBondCue, inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_right]

theorem commonLearningRate_normalized :
    commonLearningRate * inner ℝ leftCue leftCue = rho := by
  rw [leftCue_normSq]
  simp [commonLearningRate]

theorem commonLearningRate_right_normalized :
    commonLearningRate * inner ℝ rightCue rightCue = rho := by
  rw [rightCue_normSq]
  simp [commonLearningRate]

theorem addressed_updates_commute :
    addressedDeltaUpdate commonLearningRate (targetReadout .weaken)
        (addressedDeltaUpdate commonLearningRate (targetReadout .strengthen)
          initialRepresentation leftCue) rightCue =
      addressedDeltaUpdate commonLearningRate (targetReadout .strengthen)
        (addressedDeltaUpdate commonLearningRate (targetReadout .weaken)
          initialRepresentation rightCue) leftCue :=
  addressedDeltaUpdate_commute_of_orthogonal _ _ _ _ _ _ _
    selectedCues_orthogonal

/-! ## Task descent, protected channel, and causal counterfactuals -/

theorem first_error_before :
    addressedTargetError (targetReadout .strengthen)
      initialRepresentation leftCue = 1 := by
  rw [addressedTargetError]
  change targetReadout .strengthen -
    priorReadout (couplingVec initialCoupling) (reciprocalBondCue 0 1) = 1
  rw [priorReadout_couplingVec_reciprocalBondCue initialCoupling (by decide)
    (initialCoupling_symmetric 1 0)]
  norm_num [targetReadout, targetCoupling, initialCoupling]

theorem first_error_after :
    addressedTargetError (targetReadout .strengthen)
      firstRepresentation leftCue = 1 - rho := by
  rw [first_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, leftCue_normSq, first_error_before]
  simp [commonLearningRate]

theorem second_error_before :
    addressedTargetError (targetReadout .weaken)
      firstRepresentation rightCue = -1 := by
  rw [addressedTargetError]
  change targetReadout .weaken -
    priorReadout (couplingVec firstState.coupling) rightCue = _
  rw [show priorReadout (couplingVec firstState.coupling) rightCue =
      2 * firstState.coupling 3 2 by
    apply priorReadout_couplingVec_reciprocalBondCue
    · decide
    · exact firstCoupling_symmetric 2 3]
  rw [first_coupling_right_unchanged]
  norm_num [targetReadout, targetCoupling]

theorem second_error_after :
    addressedTargetError (targetReadout .weaken)
      secondRepresentation rightCue = -(1 - rho) := by
  rw [second_representation_eq_addressedUpdate,
    addressedTargetError_after_delta, rightCue_normSq, second_error_before]
  simp [commonLearningRate]

theorem first_error_strictly_contracts :
    |addressedTargetError (targetReadout .strengthen)
        firstRepresentation leftCue| <
      |addressedTargetError (targetReadout .strengthen)
        initialRepresentation leftCue| := by
  rw [first_error_after, first_error_before, abs_one, abs_of_pos]
  · linarith [rho_positive]
  · linarith [rho_lt_one]

theorem second_error_strictly_contracts :
    |addressedTargetError (targetReadout .weaken)
        secondRepresentation rightCue| <
      |addressedTargetError (targetReadout .weaken)
        firstRepresentation rightCue| := by
  rw [second_error_after, second_error_before, abs_neg, abs_neg, abs_one,
    abs_of_pos]
  · linarith [rho_positive]
  · linarith [rho_lt_one]

theorem first_couplingLoss_before :
    addressedCouplingLoss (targetCoupling .strengthen) 2 = 1 / 8 := by
  norm_num [addressedCouplingLoss, targetCoupling]

theorem first_couplingLoss_after :
    addressedCouplingLoss (targetCoupling .strengthen)
      (firstState.coupling 0 1) = (1 - rho) ^ 2 / 8 := by
  rw [first_coupling_left_exact]
  simp [addressedCouplingLoss, targetCoupling]
  ring

theorem first_couplingLoss_strictly_decreases :
    addressedCouplingLoss (targetCoupling .strengthen)
        (firstState.coupling 0 1) <
      addressedCouplingLoss (targetCoupling .strengthen) 2 := by
  rw [first_couplingLoss_after, first_couplingLoss_before]
  have hprod : 0 < rho * (2 - rho) :=
    mul_pos rho_positive (by linarith [rho_lt_one])
  nlinarith

theorem second_couplingLoss_before :
    addressedCouplingLoss (targetCoupling .weaken) 2 = 1 / 8 := by
  norm_num [addressedCouplingLoss, targetCoupling]

theorem second_couplingLoss_after :
    addressedCouplingLoss (targetCoupling .weaken)
      (secondState.coupling 3 2) = (1 - rho) ^ 2 / 8 := by
  rw [second_coupling_right_exact]
  simp [addressedCouplingLoss, targetCoupling]
  ring

theorem second_couplingLoss_strictly_decreases :
    addressedCouplingLoss (targetCoupling .weaken)
        (secondState.coupling 3 2) <
      addressedCouplingLoss (targetCoupling .weaken) 2 := by
  rw [second_couplingLoss_after, second_couplingLoss_before]
  have hprod : 0 < rho * (2 - rho) :=
    mul_pos rho_positive (by linarith [rho_lt_one])
  nlinarith

theorem bridge_readout_before : priorReadout initialRepresentation bridgeCue = 2 := by
  unfold initialRepresentation bridgeCue
  rw [priorReadout_couplingVec_reciprocalBondCue initialCoupling (by decide)
    (initialCoupling_symmetric 2 1)]
  rw [initialCoupling_bridge]
  norm_num

theorem bridge_readout_after_two : priorReadout secondRepresentation bridgeCue = 2 := by
  rw [second_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    rightCue_bridge_orthogonal]
  rw [first_representation_eq_addressedUpdate]
  rw [addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    leftCue_bridge_orthogonal]
  exact bridge_readout_before

theorem first_readout_preserved_after_second :
    priorReadout secondRepresentation leftCue =
      priorReadout firstRepresentation leftCue := by
  rw [second_representation_eq_addressedUpdate]
  exact addressedDelta_preserves_orthogonal_readout _ _ _ _ _
    (by simpa [real_inner_comm] using selectedCues_orthogonal)

theorem frozen_first_write_prevents_switch :
    selectBond mixedTarget frozenFirstState.coupling ≠
      selectBond mixedTarget firstState.coupling := by
  rw [frozen_selector_repeats_left, selector_switches_right]
  decide

theorem frozen_first_write_blocks_second_physical_move :
    ¬ CyclicNearestNeighborMove (dyadicResolution_positive 1)
      frozenFirstState.phase
      (targetPhaseNudge mixedTarget
        (selectBond mixedTarget frozenFirstState.coupling)
        frozenFirstState.phase) := by
  rw [frozen_second_phase_is_diagonal]
  exact cyclicNearestNeighborMove_irrefl _ _

theorem swapped_initial_left_residual :
    bondResidual swappedTarget initialCoupling .left = 1 := by
  rw [bondResidual_eq_of_symmetric swappedTarget initialCoupling .left
    initialCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  norm_num [swappedTarget, targetReadout, targetCoupling, initialCoupling]

theorem swapped_initial_right_residual :
    bondResidual swappedTarget initialCoupling .right = 1 := by
  rw [bondResidual_eq_of_symmetric swappedTarget initialCoupling .right
    initialCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  rw [initialCoupling_right]
  norm_num [swappedTarget, targetReadout, targetCoupling]

theorem swapped_initial_selection :
    selectBond swappedTarget initialCoupling = .left := by
  simp [selectBond, swapped_initial_left_residual,
    swapped_initial_right_residual]

theorem swapped_first_phase_exact :
    swappedFirstState.phase = ![phase2, phase0, phase0, phase1] := by
  funext i
  fin_cases i <;>
    simp [swappedFirstState, proposedTargetCausalStep, initialState,
      swapped_initial_selection, targetPhaseNudge, swappedTarget, bondMoving,
      bondAnchor, targetPhase, initialPhase, phase0, phase1, phase2]

theorem swapped_first_phase_is_forward :
    swappedFirstState.phase = cyclicForwardConfiguration
      (dyadicResolution_positive 1) initialPhase 0 := by
  rw [swapped_first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicForwardConfiguration, cyclicSucc, initialPhase, phase0,
      phase1, phase2, dyadicResolution]

theorem swapped_first_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 1)
      initialState.phase swappedFirstState.phase := by
  change CyclicNearestNeighborMove (dyadicResolution_positive 1)
    initialPhase swappedFirstState.phase
  rw [swapped_first_phase_is_forward]
  exact cyclicForwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 1) initialPhase 0

theorem swapped_first_selected_alignment :
    Real.cos (phaseVector swappedFirstState.phase 0 -
      phaseVector swappedFirstState.phase 1) = 0 := by
  rw [swapped_first_phase_exact]
  simp [phaseVector, finitePhaseVector, Real.cos_pi_div_two]

theorem swapped_first_coupling_eq_setReciprocalBond :
    swappedFirstState.coupling =
      setReciprocalBond initialCoupling 0 1 (2 - rho / 2) := by
  unfold swappedFirstState proposedTargetCausalStep
  dsimp [initialState]
  rw [swapped_initial_selection]
  simp only [bondMoving, bondAnchor]
  unfold selectedReciprocalCLREuler
  rw [show Real.cos
      (phaseVector (targetPhaseNudge swappedTarget .left initialPhase) 0 -
        phaseVector (targetPhaseNudge swappedTarget .left initialPhase) 1) = 0 by
    rw [← show swappedFirstState.phase =
        targetPhaseNudge swappedTarget .left initialPhase by
      simp [swappedFirstState, proposedTargetCausalStep, initialState,
        swapped_initial_selection, bondMoving, bondAnchor]]
    exact swapped_first_selected_alignment]
  have hdrift : clrDrift 1 matchedRadius 0 2 = -(rho / 2) := by
    simpa using targetAligned_clrDrift_exact BinaryTarget.weaken
  rw [initialCoupling_left, hdrift]
  congr 1
  ring

theorem swapped_first_coupling_left_exact :
    swappedFirstState.coupling 0 1 = 2 - rho / 2 := by
  rw [swapped_first_coupling_eq_setReciprocalBond,
    setReciprocalBond_forward (hij := by decide)]

theorem swappedFirstCoupling_symmetric (i j : Fin 4) :
    swappedFirstState.coupling i j = swappedFirstState.coupling j i := by
  rw [swapped_first_coupling_eq_setReciprocalBond]
  fin_cases i <;> fin_cases j <;> simp [setReciprocalBond, initialCoupling]

theorem swapped_first_left_residual :
    bondResidual swappedTarget swappedFirstState.coupling .left = 1 - rho := by
  rw [bondResidual_eq_of_symmetric swappedTarget swappedFirstState.coupling
    .left swappedFirstCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  rw [swapped_first_coupling_left_exact]
  simp [swappedTarget, targetReadout, targetCoupling]
  rw [abs_of_nonpos]
  · ring
  · linarith [rho_lt_one]

theorem swapped_first_right_residual :
    bondResidual swappedTarget swappedFirstState.coupling .right = 1 := by
  rw [bondResidual_eq_of_symmetric swappedTarget swappedFirstState.coupling
    .right swappedFirstCoupling_symmetric]
  simp only [bondMoving, bondAnchor]
  have hright : swappedFirstState.coupling 3 2 = 2 := by
    rw [swapped_first_coupling_eq_setReciprocalBond]
    simp [setReciprocalBond, initialCoupling]
  rw [hright]
  norm_num [swappedTarget, targetReadout, targetCoupling]

theorem swapped_selector_switches_right :
    selectBond swappedTarget swappedFirstState.coupling = .right := by
  unfold selectBond
  rw [swapped_first_left_residual, swapped_first_right_residual]
  simp only [ite_eq_right_iff]
  intro h
  linarith [rho_positive]

theorem swapped_second_phase_exact :
    swappedSecondState.phase = ![phase2, phase0, phase0, phase0] := by
  funext i
  fin_cases i <;>
    simp [swappedSecondState, proposedTargetCausalStep,
      swapped_selector_switches_right, targetPhaseNudge, swappedTarget,
      bondMoving, bondAnchor, targetPhase, swapped_first_phase_exact,
      phase0, phase1, phase2]

theorem swapped_second_phase_is_backward :
    swappedSecondState.phase = cyclicBackwardConfiguration
      (dyadicResolution_positive 1) swappedFirstState.phase 3 := by
  rw [swapped_second_phase_exact, swapped_first_phase_exact]
  funext i
  fin_cases i <;>
    simp [cyclicBackwardConfiguration, cyclicPred, phase0, phase1, phase2,
      dyadicResolution]

theorem swapped_second_phase_move_supported :
    CyclicNearestNeighborMove (dyadicResolution_positive 1)
      swappedFirstState.phase swappedSecondState.phase := by
  rw [swapped_second_phase_is_backward]
  exact cyclicBackwardConfiguration_allowed
    (by norm_num [dyadicResolution] : 2 ≤ dyadicResolution 1)
      swappedFirstState.phase 3

theorem swapped_first_anchors_fixed : AnchorsFixed swappedFirstState := by
  rw [AnchorsFixed, swapped_first_phase_exact]
  constructor <;> rfl

theorem swapped_second_anchors_fixed : AnchorsFixed swappedSecondState := by
  rw [AnchorsFixed, swapped_second_phase_exact]
  constructor <;> rfl

theorem lawful_swapped_first_step :
    lawfulTargetCausalStep swappedTarget initialState =
      some swappedFirstState := by
  unfold lawfulTargetCausalStep
  rw [show proposedTargetCausalStep swappedTarget initialState =
    swappedFirstState from rfl]
  simp [initial_anchors_fixed, swapped_first_anchors_fixed,
    swapped_first_phase_move_supported]

theorem lawful_swapped_second_step :
    lawfulTargetCausalStep swappedTarget swappedFirstState =
      some swappedSecondState := by
  unfold lawfulTargetCausalStep
  rw [show proposedTargetCausalStep swappedTarget swappedFirstState =
    swappedSecondState from rfl]
  simp [swapped_first_anchors_fixed, swapped_second_anchors_fixed,
    swapped_second_phase_move_supported]

theorem swapped_second_selected_alignment :
    Real.cos (phaseVector swappedSecondState.phase 3 -
      phaseVector swappedSecondState.phase 2) = 1 := by
  rw [swapped_second_phase_exact]
  simp [phaseVector, finitePhaseVector]

theorem swapped_second_coupling_right_exact :
    swappedSecondState.coupling 3 2 = 2 + rho / 2 := by
  unfold swappedSecondState proposedTargetCausalStep
  dsimp
  rw [swapped_selector_switches_right]
  simp only [bondMoving, bondAnchor]
  rw [selectedReciprocalCLREuler,
    setReciprocalBond_forward (hij := by decide)]
  have hphase :
      Real.cos
        (phaseVector (targetPhaseNudge swappedTarget .right
          swappedFirstState.phase) 3 -
        phaseVector (targetPhaseNudge swappedTarget .right
          swappedFirstState.phase) 2) = 1 := by
    rw [← show swappedSecondState.phase =
        targetPhaseNudge swappedTarget .right swappedFirstState.phase by
      simp [swappedSecondState, proposedTargetCausalStep,
        swapped_selector_switches_right, bondMoving, bondAnchor]]
    exact swapped_second_selected_alignment
  rw [hphase]
  have hright : swappedFirstState.coupling 3 2 = 2 := by
    rw [swapped_first_coupling_eq_setReciprocalBond]
    simp [setReciprocalBond, initialCoupling]
  rw [hright]
  have hdrift : clrDrift 1 matchedRadius 1 2 = rho / 2 := by
    simpa using targetAligned_clrDrift_exact BinaryTarget.strengthen
  rw [hdrift]
  ring

theorem swapped_first_phase_differs :
    swappedFirstState.phase ≠ firstState.phase := by
  intro h
  have h0 := congrFun h 0
  rw [swapped_first_phase_exact, first_phase_exact] at h0
  have hval := congrArg Fin.val h0
  norm_num [phase0, phase2] at hval

theorem swapped_first_field_differs :
    swappedFirstState.coupling ≠ firstState.coupling := by
  intro h
  have h01 := congrFun (congrFun h 0) 1
  rw [swapped_first_coupling_left_exact, first_coupling_left_exact] at h01
  linarith [rho_positive]

theorem swapped_second_field_differs :
    swappedSecondState.coupling ≠ secondState.coupling := by
  intro h
  have h32 := congrFun (congrFun h 3) 2
  rw [swapped_second_coupling_right_exact, second_coupling_right_exact] at h32
  linarith [rho_positive]

theorem swapped_second_phase_differs :
    swappedSecondState.phase ≠ secondState.phase := by
  intro h
  have h3 := congrFun h 3
  rw [swapped_second_phase_exact, second_phase_exact] at h3
  have hval := congrArg Fin.val h3
  simp [phase0, phase2] at hval

/-- The causal CLR core.  Physical rate and nudge-energy receipts live in the
companion physics module; this structure contains conclusions only and is
constructed by a theorem, never accepted as primitive witness data. -/
structure TargetCausalTwoStepGuarantees : Prop where
  firstSelectsLeft : selectBond mixedTarget initialCoupling = .left
  selectorSwitches : selectBond mixedTarget firstState.coupling = .right
  firstLawful : lawfulTargetCausalStep mixedTarget initialState = some firstState
  secondLawful : lawfulTargetCausalStep mixedTarget firstState = some secondState
  frozenRejected : lawfulTargetCausalStep mixedTarget frozenFirstState = none
  firstAlignmentFromTarget :
    Real.cos (phaseVector firstState.phase 0 - phaseVector firstState.phase 1) =
      targetAlignment (mixedTarget .left)
  secondAlignmentFromTarget :
    Real.cos (phaseVector secondState.phase 3 - phaseVector secondState.phase 2) =
      targetAlignment (mixedTarget .right)
  typedGradient : ∀ target,
    HasDerivAt (addressedCouplingLoss (targetCoupling target))
        (2 - targetCoupling target) 2 ∧
      clrDrift 1 matchedRadius (targetAlignment target) 2 =
        -rho * (2 - targetCoupling target)
  rhoRange : 0 < rho ∧ rho < 1
  leftNormalized : commonLearningRate * inner ℝ leftCue leftCue = rho
  rightNormalized : commonLearningRate * inner ℝ rightCue rightCue = rho
  firstDerived : firstRepresentation = addressedDeltaUpdate commonLearningRate
    (targetReadout .strengthen) initialRepresentation leftCue
  secondDerived : secondRepresentation = addressedDeltaUpdate commonLearningRate
    (targetReadout .weaken) firstRepresentation rightCue
  firstContracts :
    |addressedTargetError (targetReadout .strengthen) firstRepresentation leftCue| <
      |addressedTargetError (targetReadout .strengthen) initialRepresentation leftCue|
  secondContracts :
    |addressedTargetError (targetReadout .weaken) secondRepresentation rightCue| <
      |addressedTargetError (targetReadout .weaken) firstRepresentation rightCue|
  firstCouplingLossDescends :
    addressedCouplingLoss (targetCoupling .strengthen)
        (firstState.coupling 0 1) <
      addressedCouplingLoss (targetCoupling .strengthen) 2
  secondCouplingLossDescends :
    addressedCouplingLoss (targetCoupling .weaken)
        (secondState.coupling 3 2) <
      addressedCouplingLoss (targetCoupling .weaken) 2
  firstReadoutSurvivesSecond :
    priorReadout secondRepresentation leftCue =
      priorReadout firstRepresentation leftCue
  fixedWritesCommute :
    addressedDeltaUpdate commonLearningRate (targetReadout .weaken)
        (addressedDeltaUpdate commonLearningRate (targetReadout .strengthen)
          initialRepresentation leftCue) rightCue =
      addressedDeltaUpdate commonLearningRate (targetReadout .strengthen)
        (addressedDeltaUpdate commonLearningRate (targetReadout .weaken)
          initialRepresentation rightCue) leftCue
  protectedBridge : priorReadout secondRepresentation bridgeCue = 2
  postSupportConnected : (positiveSupportGraph secondState.coupling).Connected
  bridgeDeletionSeparates : ∀ i j, i.val ≤ 1 → 2 ≤ j.val →
    ¬ (positiveSupportGraph bridgeDeletedCoupling).Adj i j
  frozenPreventsSwitch : selectBond mixedTarget frozenFirstState.coupling ≠
    selectBond mixedTarget firstState.coupling
  frozenBlocksMove : ¬ CyclicNearestNeighborMove (dyadicResolution_positive 1)
    frozenFirstState.phase
    (targetPhaseNudge mixedTarget
      (selectBond mixedTarget frozenFirstState.coupling) frozenFirstState.phase)
  targetChangesPhase : swappedFirstState.phase ≠ firstState.phase
  targetChangesField : swappedFirstState.coupling ≠ firstState.coupling
  swappedFirstLawful : lawfulTargetCausalStep swappedTarget initialState =
    some swappedFirstState
  swappedSecondLawful : lawfulTargetCausalStep swappedTarget swappedFirstState =
    some swappedSecondState
  targetChangesSecondPhase : swappedSecondState.phase ≠ secondState.phase
  targetChangesSecondField : swappedSecondState.coupling ≠ secondState.coupling
  unmatchedRadiusFails :
    ¬ (clrDrift 1 unmatchedRadius (targetAlignment .strengthen) 2 = rho / 2 ∧
      clrDrift 1 unmatchedRadius (targetAlignment .weaken) 2 = -(rho / 2))
  targetBlindAlignmentFails : ∀ alignment,
    ¬ (clrDrift 1 matchedRadius alignment 2 =
          rho * (targetCoupling .strengthen - 2) ∧
        clrDrift 1 matchedRadius alignment 2 =
          rho * (targetCoupling .weaken - 2))

theorem targetCausalTwoStepGuarantees : TargetCausalTwoStepGuarantees where
  firstSelectsLeft := first_selection
  selectorSwitches := selector_switches_right
  firstLawful := lawful_first_step
  secondLawful := lawful_second_step
  frozenRejected := lawful_frozen_second_rejected
  firstAlignmentFromTarget := first_selected_alignment_from_target
  secondAlignmentFromTarget := second_selected_alignment_from_target
  typedGradient := targetAligned_clrDrift_is_typed_negativeGradient
  rhoRange := ⟨rho_positive, rho_lt_one⟩
  leftNormalized := commonLearningRate_normalized
  rightNormalized := commonLearningRate_right_normalized
  firstDerived := first_representation_eq_addressedUpdate
  secondDerived := second_representation_eq_addressedUpdate
  firstContracts := first_error_strictly_contracts
  secondContracts := second_error_strictly_contracts
  firstCouplingLossDescends := first_couplingLoss_strictly_decreases
  secondCouplingLossDescends := second_couplingLoss_strictly_decreases
  firstReadoutSurvivesSecond := first_readout_preserved_after_second
  fixedWritesCommute := addressed_updates_commute
  protectedBridge := bridge_readout_after_two
  postSupportConnected := second_positiveSupportGraph_connected
  bridgeDeletionSeparates := bridgeDeletion_separates_support
  frozenPreventsSwitch := frozen_first_write_prevents_switch
  frozenBlocksMove := frozen_first_write_blocks_second_physical_move
  targetChangesPhase := swapped_first_phase_differs
  targetChangesField := swapped_first_field_differs
  swappedFirstLawful := lawful_swapped_first_step
  swappedSecondLawful := lawful_swapped_second_step
  targetChangesSecondPhase := swapped_second_phase_differs
  targetChangesSecondField := swapped_second_field_differs
  unmatchedRadiusFails := unmatchedRadius_fails_both_target_directions
  targetBlindAlignmentFails := oneAlignment_cannot_realize_both_targets

def node_targetCausalTwoStepGuarantees : NodeMeta :=
  { decl := ``targetCausalTwoStepGuarantees, rung := 0, kind := .proven, root := .unrooted,
    title := "TARGET-CAUSAL TWO-STEP CLR WITNESS: one fixed target table drives actual phase alignment before target-blind CLR; one represented-error selector chooses left, the first lawful derived contraction changes the ranking, and the same selector then chooses right; both guarded coupling writes are theorem-derived addressed updates with one normalized gain, while freezing the first write makes the repeated phase clamp unsupported and fail closed",
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-28 Phase 38; RSCH-3682144572b6bcbaf7f6 partial closure" }

def targetCausalTwoStepScope : String :=
  "four-site reciprocal path; closed binary target table; absolute hard phase clamp accepted only on the proved fixed-anchor domain; target enters through the prospective phase controller, while bare CLR remains target-blind; the same represented-error selector is reapplied after the first lawful CLR field write and switches from left to right; both full coupling fields are decoded as addressed updates with one common normalized gain; fixed-address orthogonal writes commute algebraically, but the adaptive selector order does not; the protected bridge carries nonzero memory and connectivity but does not generate either endpoint drift; swapped target data changes both lawful stages; no arbitrary continuous target, learned selector, relaxation theorem, adaptive phase/coupling CTMC, runtime construction, or process convergence claim"

end

end TargetCausalTwoStepCLRWitness
end Foundation.Rung0
