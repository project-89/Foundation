/-
Rung 0 -- one normalized joint phase/CLR process for the Phase 38 witness.

This file replaces the old product of two separately frozen rates by one
finite, homogeneous Markov row function on a history lift.  The current phase
may move without a write; only a nonself outcome authorized by the prospective
pre-state policy and the existing fail-closed Phase 38 executor enters history
and replays the total CLR actuator.  The desired two-event history decodes,
theoremically, to the existing initial/first/second adaptive states.

The phase law retains reverse support.  A reverse outcome under an off-policy
control is proved to have positive normalized mass while leaving the coupling
history unchanged.  Thus thermal support is not being renamed as learning
orientation.  Operational trajectories from the root stop after two accepted
events; raw two-record inhabitants are also stopped without a reachability
claim.  This makes no joint detailed-balance, reversible-CLR, all-time field,
or runtime claim.
-/
import Foundation.Rung0_Substrate.TargetCausalTwoStepCLRPhysics
import Foundation.Rung0_Substrate.TwoActualJumpAdaptiveProcess

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators ENNReal

namespace TargetCausalTwoStepCLRJointProcess

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open CLRCouplingFieldDynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open TargetCausalTwoStepCLRWitness
open TargetCausalTwoStepCLRPhysics
open TwoActualJumpAdaptiveProcess

noncomputable section

instance endpointBondFintype : Fintype EndpointBond where
  elems := {.left, .right}
  complete bond := by cases bond <;> simp

abbrev JointHistory := History PhaseState EndpointBond
abbrev AdaptiveJointState := JointState PhaseState EndpointBond

/-! ## Prospective controlled action law -/

/-- The actual CLR actuator is total on every field, action, source, and
destination.  Its phase alignment is read from the sampled destination; the
source is retained in history for causal replay. -/
noncomputable def actualCLRActuator (field : CouplingField 4)
    (bond : EndpointBond) (_before after : PhaseState) : CouplingField 4 :=
  selectedReciprocalCLREuler 1 matchedRadius 1 (phaseVector after) field
    (bondMoving bond) (bondAnchor bond)

def adaptiveStateAt (field : CouplingField 4) (phase : PhaseState) : AdaptiveState where
  phase := phase
  coupling := field

theorem adaptiveState_ext {first second : AdaptiveState}
    (hphase : first.phase = second.phase)
    (hcoupling : first.coupling = second.coupling) : first = second := by
  cases first
  cases second
  simp_all

def actionOutcome (field : CouplingField 4) (bond : EndpointBond)
    (before after : PhaseState) : AdaptiveState :=
  adaptiveStateAt (actualCLRActuator field bond before after) after

/-- An action is admissible exactly when the existing fail-closed executor,
run on the decoded pre-state, returns the state constructed by the same total
actuator.  This binds target nudge, support guard, selector, and CLR write; it
does not infer orientation from positive thermal support. -/
def controlledActionAdmissible (field : CouplingField 4) (bond : EndpointBond)
    (before after : PhaseState) : Prop :=
  lawfulTargetCausalStep mixedTarget (adaptiveStateAt field before) =
    some (actionOutcome field bond before after)

/-- The address policy is a function only of decoded pre-history.  It cannot
inspect the destination phase subsequently drawn by the PMF row. -/
noncomputable def prospectivePolicy (state : AdaptiveJointState) : EndpointBond :=
  selectBond mixedTarget
    (state.history.decodeCoupling initialCoupling actualCLRActuator)

/-- Phase 38 as one total controlled law. -/
noncomputable def phase38Law :
    Law (Phase := PhaseState) (Action := EndpointBond)
      (Coupling := CouplingField 4) where
  initialCoupling := initialCoupling
  actuator := actualCLRActuator
  phaseRates := targetNudgedRates mixedTarget
  policy := prospectivePolicy
  admissible := controlledActionAdmissible

/-! ## The desired history and exact adaptive decode -/

def jointInitialState : AdaptiveJointState where
  history := .root
  phase := initialPhase

def jointFirstState : AdaptiveJointState where
  history := .one .left initialPhase firstState.phase
  phase := firstState.phase

def jointSecondState : AdaptiveJointState where
  history := .two .left initialPhase firstState.phase
    .right firstState.phase secondState.phase
  phase := secondState.phase

def decodeAdaptiveState (state : AdaptiveJointState) : AdaptiveState :=
  adaptiveStateAt (preCoupling phase38Law state) state.phase

theorem actualCLRActuator_first_exact :
    actualCLRActuator initialCoupling .left initialPhase firstState.phase =
      firstState.coupling := by
  calc
    actualCLRActuator initialCoupling .left initialPhase firstState.phase =
        selectedReciprocalCLREuler 1 matchedRadius 1
          (phaseVector (targetPhaseNudge mixedTarget .left initialPhase))
          initialCoupling 0 1 := by
            rw [actualCLRActuator, first_phase_def]
            rfl
    _ = firstState.coupling := first_coupling_def.symm

theorem actualCLRActuator_second_exact :
    actualCLRActuator firstState.coupling .right
        firstState.phase secondState.phase = secondState.coupling := by
  calc
    actualCLRActuator firstState.coupling .right
        firstState.phase secondState.phase =
        selectedReciprocalCLREuler 1 matchedRadius 1
          (phaseVector (targetPhaseNudge mixedTarget .right firstState.phase))
          firstState.coupling 3 2 := by
            rw [actualCLRActuator, second_phase_def]
            rfl
    _ = secondState.coupling := second_coupling_def.symm

@[simp] theorem jointInitial_preCoupling :
    preCoupling phase38Law jointInitialState = initialCoupling := rfl

@[simp] theorem jointFirst_preCoupling :
    preCoupling phase38Law jointFirstState = firstState.coupling := by
  change actualCLRActuator initialCoupling .left initialPhase firstState.phase =
    firstState.coupling
  exact actualCLRActuator_first_exact

@[simp] theorem jointSecond_preCoupling :
    preCoupling phase38Law jointSecondState = secondState.coupling := by
  change actualCLRActuator
      (actualCLRActuator initialCoupling .left initialPhase firstState.phase)
      .right firstState.phase secondState.phase = secondState.coupling
  rw [actualCLRActuator_first_exact]
  exact actualCLRActuator_second_exact

theorem jointInitial_decodes : decodeAdaptiveState jointInitialState = initialState := by
  rfl

theorem jointFirst_decodes : decodeAdaptiveState jointFirstState = firstState := by
  apply adaptiveState_ext
  · rfl
  · exact jointFirst_preCoupling

theorem jointSecond_decodes : decodeAdaptiveState jointSecondState = secondState := by
  apply adaptiveState_ext
  · rfl
  · exact jointSecond_preCoupling

theorem first_phase_ne : initialPhase ≠ firstState.phase := by
  intro heq
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 1)
      initialPhase firstState.phase := by
    simpa [initialState] using first_phase_move_supported
  rw [← heq] at hmove
  exact cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 1)
    initialPhase hmove

theorem second_phase_ne : firstState.phase ≠ secondState.phase := by
  intro heq
  have hmove := second_phase_move_supported
  rw [← heq] at hmove
  exact cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 1)
    firstState.phase hmove

theorem jointInitial_policy : prospectivePolicy jointInitialState = .left := by
  exact first_selection

theorem jointFirst_policy : prospectivePolicy jointFirstState = .right := by
  simpa [prospectivePolicy, jointFirstState, History.decodeCoupling,
    actualCLRActuator_first_exact] using selector_switches_right

theorem first_actionOutcome_exact :
    actionOutcome initialCoupling .left initialPhase firstState.phase = firstState := by
  apply adaptiveState_ext
  · rfl
  · exact actualCLRActuator_first_exact

theorem second_actionOutcome_exact :
    actionOutcome firstState.coupling .right firstState.phase secondState.phase =
      secondState := by
  apply adaptiveState_ext
  · rfl
  · exact actualCLRActuator_second_exact

theorem first_action_admissible :
    controlledActionAdmissible initialCoupling .left
      initialPhase firstState.phase := by
  rw [controlledActionAdmissible, show adaptiveStateAt initialCoupling initialPhase =
    initialState from rfl, first_actionOutcome_exact, lawful_first_step]

theorem second_action_admissible :
    controlledActionAdmissible firstState.coupling .right
      firstState.phase secondState.phase := by
  rw [controlledActionAdmissible, show adaptiveStateAt firstState.coupling
    firstState.phase = firstState from rfl, second_actionOutcome_exact,
    lawful_second_step]

theorem first_joint_advance :
    advance phase38Law .left jointInitialState firstState.phase = jointFirstState := by
  have hadvance := advance_of_actual phase38Law .left jointInitialState
    firstState.phase
    (by simp [History.Terminal, jointInitialState])
    first_phase_ne.symm jointInitial_policy.symm first_action_admissible
  simpa [jointInitialState, jointFirstState, History.record] using hadvance

theorem second_joint_advance :
    advance phase38Law .right jointFirstState secondState.phase = jointSecondState := by
  have hadvance := advance_of_actual phase38Law .right jointFirstState
    secondState.phase
    (by simp [History.Terminal, jointFirstState])
    second_phase_ne.symm jointFirst_policy.symm (by
      rw [jointFirst_preCoupling]
      simpa [phase38Law, jointFirstState] using second_action_admissible)
  simpa [jointFirstState, jointSecondState, History.record] using hadvance

/-! ## Exact normalized masses and genuine two-step path PMF -/

noncomputable def initialPhysicalClock :
    SparseUniformization.Clock (targetNudgedRates mixedTarget initialCoupling) :=
  finiteExitSumClock (targetNudgedRates mixedTarget initialCoupling)

noncomputable def firstPhysicalClock :
    SparseUniformization.Clock (targetNudgedRates mixedTarget firstState.coupling) :=
  finiteExitSumClock (targetNudgedRates mixedTarget firstState.coupling)

theorem first_joint_mass_exact :
    policyRow phase38Law jointInitialState jointFirstState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget initialCoupling).rate
          initialPhase firstState.phase / initialPhysicalClock.frequency) := by
  unfold policyRow
  rw [show phase38Law.policy jointInitialState = .left from jointInitial_policy]
  rw [← first_joint_advance]
  rw [controlledRow_apply_advance_of_not_terminal]
  · rw [phaseRow_apply_of_ne]
    · rw [jointInitial_preCoupling]
      rfl
    · exact first_phase_ne
  · simp [History.Terminal, jointInitialState]

theorem second_joint_mass_exact :
    policyRow phase38Law jointFirstState jointSecondState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          firstState.phase secondState.phase / firstPhysicalClock.frequency) := by
  unfold policyRow
  rw [show phase38Law.policy jointFirstState = .right from jointFirst_policy]
  rw [← second_joint_advance]
  rw [controlledRow_apply_advance_of_not_terminal]
  · rw [phaseRow_apply_of_ne]
    · rw [jointFirst_preCoupling]
      rfl
    · exact second_phase_ne
  · simp [History.Terminal, jointFirstState]

theorem first_joint_mass_closedForm :
    policyRow phase38Law jointInitialState jointFirstState =
      ENNReal.ofReal
        ((16 * Real.exp (8 - 5 * Real.sqrt 2) / Real.pi ^ 2) /
          initialPhysicalClock.frequency) := by
  rw [first_joint_mass_exact, first_physical_rate_exact]

theorem second_joint_mass_closedForm :
    policyRow phase38Law jointFirstState jointSecondState =
      ENNReal.ofReal
        ((16 * Real.exp (2 - Real.sqrt 2) / Real.pi ^ 2) /
          firstPhysicalClock.frequency) := by
  rw [second_joint_mass_exact, second_physical_rate_exact]

theorem first_joint_mass_positive :
    0 < policyRow phase38Law jointInitialState jointFirstState := by
  rw [first_joint_mass_exact]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos first_physical_rate_positive
    (initialPhysicalClock.frequency_positive _)

theorem second_joint_mass_positive :
    0 < policyRow phase38Law jointFirstState jointSecondState := by
  rw [second_joint_mass_exact]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos second_physical_rate_positive
    (firstPhysicalClock.frequency_positive _)

/-- This is an actual PMF, not the old raw product of continuous-time rates. -/
noncomputable def desiredTwoStepPathPMF :
    PMF (AdaptiveJointState × AdaptiveJointState) :=
  twoStepPathPMF phase38Law jointInitialState

theorem desiredTwoStepPathPMF_exact :
    desiredTwoStepPathPMF (jointFirstState, jointSecondState) =
      ENNReal.ofReal
          ((targetNudgedRates mixedTarget initialCoupling).rate
            initialPhase firstState.phase / initialPhysicalClock.frequency) *
        ENNReal.ofReal
          ((targetNudgedRates mixedTarget firstState.coupling).rate
            firstState.phase secondState.phase / firstPhysicalClock.frequency) := by
  rw [desiredTwoStepPathPMF, twoStepPathPMF_apply,
    first_joint_mass_exact, second_joint_mass_exact]

theorem desiredTwoStepPathPMF_closedForm :
    desiredTwoStepPathPMF (jointFirstState, jointSecondState) =
      ENNReal.ofReal
          ((16 * Real.exp (8 - 5 * Real.sqrt 2) / Real.pi ^ 2) /
            initialPhysicalClock.frequency) *
        ENNReal.ofReal
          ((16 * Real.exp (2 - Real.sqrt 2) / Real.pi ^ 2) /
            firstPhysicalClock.frequency) := by
  rw [desiredTwoStepPathPMF_exact, first_physical_rate_exact,
    second_physical_rate_exact]

theorem desiredTwoStepPathPMF_positive :
    0 < desiredTwoStepPathPMF (jointFirstState, jointSecondState) := by
  rw [desiredTwoStepPathPMF, twoStepPathPMF_apply]
  exact ENNReal.mul_pos_iff.mpr
    ⟨first_joint_mass_positive, second_joint_mass_positive⟩

/-! ## Self-loop, stopped boundary, and honest reverse/off-policy semantics -/

theorem initial_uniformization_selfLoop_no_write :
    advance phase38Law (phase38Law.policy jointInitialState)
      jointInitialState jointInitialState.phase = jointInitialState :=
  advance_self _ _ _

theorem initial_uniformization_selfLoop_mass_positive :
    0 < policyRow phase38Law jointInitialState jointInitialState := by
  unfold policyRow
  apply controlledRow_self_positive
  simp [History.Terminal, jointInitialState]

theorem jointSecond_terminal : jointSecondState.history.Terminal := by
  simp [History.Terminal, jointSecondState]

theorem jointSecond_absorbing :
    policyRow phase38Law jointSecondState = PMF.pure jointSecondState :=
  policyRow_terminal phase38Law jointSecondState jointSecond_terminal

theorem jointSecond_absorbing_every_action (action : EndpointBond) :
    controlledRow phase38Law action jointSecondState = PMF.pure jointSecondState :=
  controlledRow_terminal phase38Law action jointSecondState jointSecond_terminal

@[simp] theorem jointSecond_absorbing_mass :
    policyRow phase38Law jointSecondState jointSecondState = 1 :=
  policyRow_terminal_self phase38Law jointSecondState jointSecond_terminal

/-- A preterminal state with the first accepted write but the reverse phase
edge as its current source.  It is a legitimate input to every controlled row,
not asserted to lie on the policy-selected desired path. -/
def reverseProbeState : AdaptiveJointState where
  history := jointFirstState.history
  phase := secondState.phase

def reversePhaseOnlyState : AdaptiveJointState where
  history := jointFirstState.history
  phase := firstState.phase

def reverseSourceAdaptiveState : AdaptiveState :=
  adaptiveStateAt firstState.coupling secondState.phase

@[simp] theorem reverseProbe_preCoupling :
    preCoupling phase38Law reverseProbeState = firstState.coupling := by
  change actualCLRActuator initialCoupling .left initialPhase firstState.phase =
    firstState.coupling
  exact actualCLRActuator_first_exact

theorem reverseProbe_policy : prospectivePolicy reverseProbeState = .right := by
  simpa [prospectivePolicy, reverseProbeState, jointFirstState,
    History.decodeCoupling, actualCLRActuator_first_exact] using selector_switches_right

theorem reverseSource_proposed_phase_self :
    (proposedTargetCausalStep mixedTarget reverseSourceAdaptiveState).phase =
      reverseSourceAdaptiveState.phase := by
  change targetPhaseNudge mixedTarget
    (selectBond mixedTarget firstState.coupling) secondState.phase = secondState.phase
  rw [selector_switches_right]
  funext i
  fin_cases i <;>
    simp [targetPhaseNudge, mixedTarget, bondMoving, targetPhase,
      second_phase_exact]

theorem lawful_reverseSource_rejected :
    lawfulTargetCausalStep mixedTarget reverseSourceAdaptiveState = none := by
  classical
  unfold lawfulTargetCausalStep
  change (if AnchorsFixed reverseSourceAdaptiveState ∧
      AnchorsFixed (proposedTargetCausalStep mixedTarget reverseSourceAdaptiveState) ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 1)
        reverseSourceAdaptiveState.phase
        (proposedTargetCausalStep mixedTarget reverseSourceAdaptiveState).phase then
        some (proposedTargetCausalStep mixedTarget reverseSourceAdaptiveState)
      else none) = none
  rw [reverseSource_proposed_phase_self]
  simp [cyclicNearestNeighborMove_irrefl]

theorem selected_reverse_not_admissible :
    ¬ controlledActionAdmissible firstState.coupling .right
      secondState.phase firstState.phase := by
  intro hadmissible
  unfold controlledActionAdmissible at hadmissible
  rw [show adaptiveStateAt firstState.coupling secondState.phase =
    reverseSourceAdaptiveState from rfl, lawful_reverseSource_rejected] at hadmissible
  simp at hadmissible

theorem left_is_offPolicy_at_reverseProbe :
    (.left : EndpointBond) ≠ phase38Law.policy reverseProbeState := by
  rw [show phase38Law.policy reverseProbeState = .right from reverseProbe_policy]
  decide

theorem left_is_offPolicy_at_jointFirst :
    (.left : EndpointBond) ≠ phase38Law.policy jointFirstState := by
  rw [show phase38Law.policy jointFirstState = .right from jointFirst_policy]
  decide

theorem forward_offPolicy_advance_is_reverseProbe :
    advance phase38Law .left jointFirstState secondState.phase =
      reverseProbeState := by
  apply advance_of_offPolicy
  · simp [History.Terminal, jointFirstState]
  · exact second_phase_ne.symm
  · exact left_is_offPolicy_at_jointFirst

theorem forward_offPolicy_preserves_coupling :
    preCoupling phase38Law
        (advance phase38Law .left jointFirstState secondState.phase) =
      firstState.coupling := by
  rw [preCoupling_advance_of_offPolicy]
  · exact jointFirst_preCoupling
  · simp [History.Terminal, jointFirstState]
  · exact second_phase_ne.symm
  · exact left_is_offPolicy_at_jointFirst

theorem forward_offPolicy_mass_exact :
    controlledRow phase38Law .left jointFirstState reverseProbeState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          firstState.phase secondState.phase / firstPhysicalClock.frequency) := by
  rw [← forward_offPolicy_advance_is_reverseProbe]
  rw [controlledRow_apply_advance_of_not_terminal]
  · rw [phaseRow_apply_of_ne]
    · rw [jointFirst_preCoupling]
      rfl
    · exact second_phase_ne
  · simp [History.Terminal, jointFirstState]

theorem forward_offPolicy_mass_positive :
    0 < controlledRow phase38Law .left jointFirstState reverseProbeState := by
  rw [forward_offPolicy_mass_exact]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos second_physical_rate_positive
    (firstPhysicalClock.frequency_positive _)

theorem reverse_offPolicy_advance_is_phaseOnly :
    advance phase38Law .left reverseProbeState firstState.phase =
      reversePhaseOnlyState := by
  apply advance_of_offPolicy
  · simp [History.Terminal, reverseProbeState, jointFirstState]
  · simpa [reverseProbeState] using second_phase_ne
  · exact left_is_offPolicy_at_reverseProbe

theorem selected_reverse_advance_is_phaseOnly :
    advance phase38Law .right reverseProbeState firstState.phase =
      reversePhaseOnlyState := by
  apply advance_of_inadmissible
  · simp [History.Terminal, reverseProbeState, jointFirstState]
  · simpa [reverseProbeState] using second_phase_ne
  · rw [reverseProbe_preCoupling]
    simpa [phase38Law, reverseProbeState] using
      selected_reverse_not_admissible

theorem selected_reverse_preserves_coupling :
    preCoupling phase38Law
        (advance phase38Law .right reverseProbeState firstState.phase) =
      firstState.coupling := by
  rw [preCoupling_advance_of_inadmissible]
  · exact reverseProbe_preCoupling
  · simp [History.Terminal, reverseProbeState, jointFirstState]
  · simpa [reverseProbeState] using second_phase_ne
  · rw [reverseProbe_preCoupling]
    simpa [phase38Law, reverseProbeState] using
      selected_reverse_not_admissible

theorem selected_reverse_mass_exact :
    controlledRow phase38Law .right reverseProbeState
        reversePhaseOnlyState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          secondState.phase firstState.phase / firstPhysicalClock.frequency) := by
  rw [← selected_reverse_advance_is_phaseOnly]
  rw [controlledRow_apply_advance_of_not_terminal]
  · rw [phaseRow_apply_of_ne]
    · rw [reverseProbe_preCoupling]
      rfl
    · exact second_phase_ne.symm
  · simp [History.Terminal, reverseProbeState, jointFirstState]

theorem selected_reverse_mass_positive :
    0 < controlledRow phase38Law .right reverseProbeState
      reversePhaseOnlyState := by
  rw [selected_reverse_mass_exact]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos second_reverse_physical_rate_positive
    (firstPhysicalClock.frequency_positive _)

theorem reverse_offPolicy_preserves_coupling :
    preCoupling phase38Law
        (advance phase38Law .left reverseProbeState firstState.phase) =
      firstState.coupling := by
  rw [preCoupling_advance_of_offPolicy]
  · exact reverseProbe_preCoupling
  · simp [History.Terminal, reverseProbeState, jointFirstState]
  · simpa [reverseProbeState] using second_phase_ne
  · exact left_is_offPolicy_at_reverseProbe

theorem reverse_offPolicy_mass_exact :
    controlledRow phase38Law .left reverseProbeState
        reversePhaseOnlyState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          secondState.phase firstState.phase / firstPhysicalClock.frequency) := by
  rw [← reverse_offPolicy_advance_is_phaseOnly]
  rw [controlledRow_apply_advance_of_not_terminal]
  · rw [phaseRow_apply_of_ne]
    · rw [reverseProbe_preCoupling]
      rfl
    · exact second_phase_ne.symm
  · simp [History.Terminal, reverseProbeState, jointFirstState]

theorem reverse_offPolicy_mass_positive :
    0 < controlledRow phase38Law .left reverseProbeState
      reversePhaseOnlyState := by
  rw [reverse_offPolicy_mass_exact]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos second_reverse_physical_rate_positive
    (firstPhysicalClock.frequency_positive _)

/-! ## Frozen-write ablation -/

def frozenJointState : AdaptiveJointState where
  history := .root
  phase := frozenFirstState.phase

theorem frozenJoint_decodes : decodeAdaptiveState frozenJointState = frozenFirstState := by
  rfl

/-- The frozen counterfactual has root history, so its prospective policy sees
the initial coupling.  This is `first_selection`, not the staged theorem about
the separately named `frozenFirstState.coupling`. -/
theorem frozenJoint_policy : prospectivePolicy frozenJointState = .left := by
  simpa [prospectivePolicy, frozenJointState, History.decodeCoupling] using
    first_selection

theorem frozen_all_actions_never_admissible (bond : EndpointBond)
    (after : PhaseState) :
    ¬ controlledActionAdmissible initialCoupling bond
      frozenFirstState.phase after := by
  intro hadmissible
  unfold controlledActionAdmissible at hadmissible
  rw [show adaptiveStateAt initialCoupling frozenFirstState.phase =
    frozenFirstState from rfl, lawful_frozen_second_rejected] at hadmissible
  simp at hadmissible

theorem frozen_every_outcome_preserves_history (action : EndpointBond)
    (next : PhaseState) :
    (advance phase38Law action frozenJointState next).history = .root := by
  by_cases hself : next = frozenJointState.phase
  · subst next
    rw [advance_self]
    rfl
  · rw [advance_of_inadmissible]
    · rfl
    · simp [History.Terminal, frozenJointState]
    · exact hself
    · change ¬ controlledActionAdmissible initialCoupling action
        frozenFirstState.phase next
      exact frozen_all_actions_never_admissible action next

theorem frozen_every_outcome_preserves_coupling (action : EndpointBond)
    (next : PhaseState) :
    preCoupling phase38Law (advance phase38Law action frozenJointState next) =
      initialCoupling := by
  by_cases hself : next = frozenJointState.phase
  · subst next
    rw [preCoupling_advance_self]
    rfl
  · rw [preCoupling_advance_of_inadmissible]
    · rfl
    · simp [History.Terminal, frozenJointState]
    · exact hself
    · change ¬ controlledActionAdmissible initialCoupling action
        frozenFirstState.phase next
      exact frozen_all_actions_never_admissible action next

/-! ## Constructed guarantee -/

structure TargetCausalTwoStepCLRJointProcessGuarantees : Prop where
  everyControlledRowNormalized : ∀ action state,
    (∑' next, controlledRow phase38Law action state next) = 1
  initialDecode : decodeAdaptiveState jointInitialState = initialState
  firstDecode : decodeAdaptiveState jointFirstState = firstState
  secondDecode : decodeAdaptiveState jointSecondState = secondState
  firstPolicy : phase38Law.policy jointInitialState = .left
  secondPolicy : phase38Law.policy jointFirstState = .right
  firstActualAdvance :
    advance phase38Law .left jointInitialState firstState.phase = jointFirstState
  secondActualAdvance :
    advance phase38Law .right jointFirstState secondState.phase = jointSecondState
  firstMassExact :
    policyRow phase38Law jointInitialState jointFirstState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget initialCoupling).rate
          initialPhase firstState.phase / initialPhysicalClock.frequency)
  secondMassExact :
    policyRow phase38Law jointFirstState jointSecondState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          firstState.phase secondState.phase / firstPhysicalClock.frequency)
  firstMassPositive :
    0 < policyRow phase38Law jointInitialState jointFirstState
  secondMassPositive :
    0 < policyRow phase38Law jointFirstState jointSecondState
  pathMassExact :
    desiredTwoStepPathPMF (jointFirstState, jointSecondState) =
      ENNReal.ofReal
          ((targetNudgedRates mixedTarget initialCoupling).rate
            initialPhase firstState.phase / initialPhysicalClock.frequency) *
        ENNReal.ofReal
          ((targetNudgedRates mixedTarget firstState.coupling).rate
            firstState.phase secondState.phase / firstPhysicalClock.frequency)
  pathMassPositive :
    0 < desiredTwoStepPathPMF (jointFirstState, jointSecondState)
  initialSelfLoopNoWrite :
    advance phase38Law (phase38Law.policy jointInitialState)
      jointInitialState jointInitialState.phase = jointInitialState
  initialSelfLoopPositive :
    0 < policyRow phase38Law jointInitialState jointInitialState
  everyActionStoppedAfterTwo : ∀ action,
    controlledRow phase38Law action jointSecondState = PMF.pure jointSecondState
  policyStoppedAfterTwo : policyRow phase38Law jointSecondState = PMF.pure jointSecondState
  reverseOffPolicyPositive :
    0 < controlledRow phase38Law .left reverseProbeState
      reversePhaseOnlyState
  selectedReversePositive :
    0 < controlledRow phase38Law .right reverseProbeState
      reversePhaseOnlyState
  selectedReversePolicy : phase38Law.policy reverseProbeState = .right
  selectedReverseRejected :
    ¬ controlledActionAdmissible firstState.coupling .right
      secondState.phase firstState.phase
  selectedReversePhaseOnly :
    advance phase38Law .right reverseProbeState firstState.phase =
      reversePhaseOnlyState
  selectedReverseCouplingPreserved :
    preCoupling phase38Law
        (advance phase38Law .right reverseProbeState firstState.phase) =
      firstState.coupling
  reverseProbeReachableOffPolicy :
    0 < controlledRow phase38Law .left jointFirstState reverseProbeState
  forwardOffPolicyPhaseOnly :
    advance phase38Law .left jointFirstState secondState.phase =
      reverseProbeState
  forwardOffPolicyCouplingPreserved :
    preCoupling phase38Law
        (advance phase38Law .left jointFirstState secondState.phase) =
      firstState.coupling
  reverseOffPolicyPhaseOnly :
    advance phase38Law .left reverseProbeState firstState.phase =
      reversePhaseOnlyState
  reverseOffPolicyCouplingPreserved :
    preCoupling phase38Law
        (advance phase38Law .left reverseProbeState firstState.phase) =
      firstState.coupling
  frozenAllActionsRejected : ∀ bond after,
    ¬ controlledActionAdmissible initialCoupling bond
      frozenFirstState.phase after
  frozenEveryOutcomeNoHistoryConsumption : ∀ action next,
    (advance phase38Law action frozenJointState next).history = .root
  frozenEveryOutcomeCouplingPreserved : ∀ action next,
    preCoupling phase38Law (advance phase38Law action frozenJointState next) =
      initialCoupling

theorem targetCausalTwoStepCLRJointProcessGuarantees :
    TargetCausalTwoStepCLRJointProcessGuarantees where
  everyControlledRowNormalized := controlledRow_normalized phase38Law
  initialDecode := jointInitial_decodes
  firstDecode := jointFirst_decodes
  secondDecode := jointSecond_decodes
  firstPolicy := jointInitial_policy
  secondPolicy := jointFirst_policy
  firstActualAdvance := first_joint_advance
  secondActualAdvance := second_joint_advance
  firstMassExact := first_joint_mass_exact
  secondMassExact := second_joint_mass_exact
  firstMassPositive := first_joint_mass_positive
  secondMassPositive := second_joint_mass_positive
  pathMassExact := desiredTwoStepPathPMF_exact
  pathMassPositive := desiredTwoStepPathPMF_positive
  initialSelfLoopNoWrite := initial_uniformization_selfLoop_no_write
  initialSelfLoopPositive := initial_uniformization_selfLoop_mass_positive
  everyActionStoppedAfterTwo := jointSecond_absorbing_every_action
  policyStoppedAfterTwo := jointSecond_absorbing
  reverseOffPolicyPositive := reverse_offPolicy_mass_positive
  selectedReversePositive := selected_reverse_mass_positive
  selectedReversePolicy := reverseProbe_policy
  selectedReverseRejected := selected_reverse_not_admissible
  selectedReversePhaseOnly := selected_reverse_advance_is_phaseOnly
  selectedReverseCouplingPreserved := selected_reverse_preserves_coupling
  reverseProbeReachableOffPolicy := forward_offPolicy_mass_positive
  forwardOffPolicyPhaseOnly := forward_offPolicy_advance_is_reverseProbe
  forwardOffPolicyCouplingPreserved := forward_offPolicy_preserves_coupling
  reverseOffPolicyPhaseOnly := reverse_offPolicy_advance_is_phaseOnly
  reverseOffPolicyCouplingPreserved := reverse_offPolicy_preserves_coupling
  frozenAllActionsRejected := frozen_all_actions_never_admissible
  frozenEveryOutcomeNoHistoryConsumption := frozen_every_outcome_preserves_history
  frozenEveryOutcomeCouplingPreserved := frozen_every_outcome_preserves_coupling

def node_targetCausalTwoStepCLRJointProcessGuarantees : NodeMeta :=
  { decl := ``targetCausalTwoStepCLRJointProcessGuarantees
    rung := 0
    kind := .proven
    root := .unrooted
    title := "FINITE JOINT PHASE/CLR PROCESS: one prospective pre-state selector, fail-closed controlled action, total CLR actuator, and frozen-pre-field uniformized phase PMF form a stopped directed Markov history lift whose desired two-step path has exact positive normalized mass"
    paper := "OSCILLATORY_SYSTEM_REALIZATION_2026-08-30 Phase 41 joint adaptive-process milestone" }

def targetCausalTwoStepCLRJointProcessScope : String :=
  "Phase 38 four-site mixed target only; finite total root/one/two raw event-record history, with selected/admissible/nonself meaning proved for the desired law-produced advances rather than intrinsic to arbitrary constructors; current phase separate from history; real coupling theoremically decoded by replaying the existing total reciprocal CLR Euler actuator; prospective selector uses only decoded pre-history; admissibility is equality to the existing fail-closed target-causal executor; every action/state, including malformed raw inhabitants, has a normalized PMF row; every preterminal row is the map of the target-nudged phase row at its decoded frozen pre-field using a deterministic strict exit-sum clock, while every terminal row is an absorbing point mass; self-loops, inadmissible outcomes, and off-policy outcomes do not write; desired history decodes exactly to initialState/firstState/secondState; genuine two-step PMF mass contains both uniformization denominators and is strictly positive; a reachable off-policy phase-only excursion has positive forward and reverse physical mass at the unchanged first coupling, and the selected reverse edge also has positive thermal mass but is rejected by the oriented executor without a write; the frozen-first-write ablation rejects every action/destination and every resulting outcome retains root history and initial coupling; every two-record inhabitant is absorbing, while only root-reachable ones carry the two-accepted-event interpretation; directed controlled operator-split process, not intrinsic history well-formedness, joint detailed balance, reversible CLR, a continuous-time adaptive generator, an all-time non-stopped field, continuum dynamics, or runtime conformance"

end

end TargetCausalTwoStepCLRJointProcess
end Foundation.Rung0
