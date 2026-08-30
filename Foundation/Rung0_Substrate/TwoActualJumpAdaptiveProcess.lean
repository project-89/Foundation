/-
Rung 0 -- a finite history lift for two actual adaptive jumps.

The coupling field need not be finite-valued.  Instead, the finite Markov
carrier stores at most two raw phase/action event records and decodes the real
coupling recursively by replaying one total actuator.  The transition law
populates those records only with accepted nonself events.  Uniformized phase
self-loops do not enter the history.  A nonself phase outcome enters the
history only when it is both admissible and selected by the pre-state policy;
all other outcomes remain honest phase-only moves.

The joint law is intentionally directed: an accepted CLR write advances the
history and need not have a reciprocal transition.  Therefore this module
uses normalized `PMF` rows rather than falsely packaging the joint law as a
`ReversibleSparseMarkovKernel`.  The two-event history is absorbing.  Nothing
here asserts detailed balance, reversibility, an all-time adaptive field, or a
runtime realization.
-/
import Foundation.Rung0_Substrate.SparseOscillatorFluctuationTheorem
import Mathlib.Probability.ProbabilityMassFunction.Constructions

namespace Foundation.Rung0

open scoped BigOperators ENNReal

namespace TwoActualJumpAdaptiveProcess

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization

noncomputable section

/-! ## Finite event history and real coupling decode -/

/-- At most two raw event records.  Constructors deliberately remain total;
their payloads acquire the accepted-nonself meaning only when produced by
`advance`.  Sources and destinations are retained so actuator replay remains
meaningful across intervening phase-only moves. -/
inductive History (Phase Action : Type*) where
  | root
  | one (action : Action) (before after : Phase)
  | two (firstAction : Action) (firstBefore firstAfter : Phase)
      (secondAction : Action) (secondBefore secondAfter : Phase)
deriving DecidableEq, Fintype

namespace History

variable {Phase Action Coupling : Type*}

/-- The two-event history is the stopped boundary. -/
def Terminal : History Phase Action → Prop
  | .two _ _ _ _ _ _ => True
  | _ => False

/-- Append one raw event record.  `advance` calls this function only after its
acceptance gate.  The terminal case is total but inert. -/
def record (history : History Phase Action) (action : Action)
    (before after : Phase) : History Phase Action :=
  match history with
  | .root => .one action before after
  | .one firstAction firstBefore firstAfter =>
      .two firstAction firstBefore firstAfter action before after
  | terminal@(.two _ _ _ _ _ _) => terminal

/-- Replay the same total actuator through the raw history record. -/
def decodeCoupling (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling) :
    History Phase Action → Coupling
  | .root => initial
  | .one action before after => actuator initial action before after
  | .two firstAction firstBefore firstAfter secondAction secondBefore secondAfter =>
      actuator (actuator initial firstAction firstBefore firstAfter)
        secondAction secondBefore secondAfter

@[simp] theorem decodeCoupling_root (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling) :
    decodeCoupling initial actuator (.root : History Phase Action) = initial := rfl

theorem decodeCoupling_record_of_not_terminal
    (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling)
    (history : History Phase Action) (action : Action) (before after : Phase)
    (hterminal : ¬ history.Terminal) :
    decodeCoupling initial actuator (history.record action before after) =
      actuator (decodeCoupling initial actuator history) action before after := by
  cases history <;> simp_all [Terminal, record, decodeCoupling]

end History

/-- The current phase is separate from event history.  This is what
makes an inadmissible or off-policy phase move representable without silently
claiming a coupling write. -/
structure JointState (Phase Action : Type*) where
  history : History Phase Action
  phase : Phase
deriving DecidableEq, Fintype

/-! ## Total controlled law -/

variable {Phase Action Coupling : Type*}
variable [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
variable [Fintype Action] [DecidableEq Action]

/-- Primitive data for one two-actual-jump law.  The actuator is total.  The
phase rates are read from the decoded pre-field.  The policy can inspect only
the pre-state supplied to it, never the sampled destination. -/
structure Law (Phase Action Coupling : Type*)
    [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] where
  initialCoupling : Coupling
  actuator : Coupling → Action → Phase → Phase → Coupling
  phaseRates : Coupling → ReversibleSparseMarkovRates Phase
  policy : JointState Phase Action → Action
  admissible : Coupling → Action → Phase → Phase → Prop

/-- A deterministic strict clock for any finite sparse rate matrix.  Summing
all escape rates and adding one avoids a hidden existence choice and works for
every decoded real field. -/
noncomputable def finiteExitSumClock
    (rates : ReversibleSparseMarkovRates Phase) :
    SparseUniformization.Clock rates where
  frequency := (∑ state : Phase, SparseUniformization.outgoingRate rates state) + 1
  dominates state := by
    have hle : SparseUniformization.outgoingRate rates state ≤
        ∑ other : Phase, SparseUniformization.outgoingRate rates other :=
      Finset.single_le_sum
        (fun other _ ↦ SparseUniformization.outgoingRate_nonnegative rates other)
        (Finset.mem_univ state)
    linarith

omit [DecidableEq Phase] in
theorem finiteExitSumClock_frequency_positive
    (rates : ReversibleSparseMarkovRates Phase) :
    0 < (finiteExitSumClock rates).frequency :=
  (finiteExitSumClock rates).frequency_positive rates

/-- One normalized row of a finite real-valued transition kernel, promoted to
a genuine PMF. -/
noncomputable def kernelRowPMF
    (kernel : ReversibleSparseMarkovKernel Phase) (state : Phase) : PMF Phase :=
  PMF.ofFintype
    (fun next ↦ ENNReal.ofReal (kernel.transition state next)) (by
      rw [← ENNReal.ofReal_sum_of_nonneg
        (fun next _ ↦ kernel.nonnegative state next), kernel.row_total]
      norm_num)

omit [Nonempty Phase] [DecidableEq Phase] in
@[simp] theorem kernelRowPMF_apply
    (kernel : ReversibleSparseMarkovKernel Phase) (state next : Phase) :
    kernelRowPMF kernel state next =
      ENNReal.ofReal (kernel.transition state next) := rfl

/-- Coupling decoded solely from the stored event records. -/
def preCoupling (law : Law (Phase := Phase) (Action := Action)
    (Coupling := Coupling)) (state : JointState Phase Action) : Coupling :=
  state.history.decodeCoupling law.initialCoupling law.actuator

/-- The frozen-pre-field phase kernel at one joint pre-state. -/
noncomputable def phaseKernel
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) : ReversibleSparseMarkovKernel Phase :=
  let rates := law.phaseRates (preCoupling law state)
  (finiteExitSumClock rates).kernel rates

/-- The normalized frozen-pre-field phase row. -/
noncomputable def phaseRow
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) : PMF Phase :=
  kernelRowPMF (phaseKernel law state) state.phase

@[simp] theorem phaseRow_apply
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) (next : Phase) :
    phaseRow law state next =
      ENNReal.ofReal ((phaseKernel law state).transition state.phase next) := rfl

theorem phaseRow_apply_of_ne
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) (next : Phase)
    (hne : state.phase ≠ next) :
    phaseRow law state next =
      ENNReal.ofReal
        ((law.phaseRates (preCoupling law state)).rate state.phase next /
          (finiteExitSumClock
            (law.phaseRates (preCoupling law state))).frequency) := by
  rw [phaseRow_apply]
  unfold phaseKernel
  rw [(finiteExitSumClock
    (law.phaseRates (preCoupling law state))).transition_of_ne _ hne]

/-- Deterministic lift of a sampled phase outcome.  Branch order is
load-bearing: terminal histories stop first, and uniformization self-loops are
discarded before the actuator gate is considered. -/
noncomputable def advance
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase) :
    JointState Phase Action := by
  classical
  exact if state.history.Terminal then state
    else if next = state.phase then state
    else if action = law.policy state ∧
        law.admissible (preCoupling law state) action state.phase next then
      { history := state.history.record action state.phase next, phase := next }
    else
      { history := state.history, phase := next }

/-- A normalized row exists for every action and every history.  At the
two-event boundary it is the absorbing point mass; otherwise it is the map of
the normalized phase row through `advance`. -/
noncomputable def controlledRow
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) :
    PMF (JointState Phase Action) := by
  classical
  exact if state.history.Terminal then PMF.pure state
    else (phaseRow law state).map (advance law action state)

/-- Closing the controlled rows with a separate pre-state policy produces one
homogeneous finite Markov row function. -/
noncomputable def policyRow
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) : PMF (JointState Phase Action) :=
  controlledRow law (law.policy state) state

theorem controlledRow_normalized
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) :
    (∑' next, controlledRow law action state next) = 1 :=
  PMF.tsum_coe (controlledRow law action state)

theorem policyRow_normalized
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) :
    (∑' next, policyRow law state next) = 1 :=
  PMF.tsum_coe (policyRow law state)

/-! ## Fail-closed branch theorems -/

@[simp] theorem advance_self
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) :
    advance law action state state.phase = state := by
  classical
  simp [advance]

theorem advance_phase_of_not_terminal
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) :
    (advance law action state next).phase = next := by
  classical
  by_cases hself : next = state.phase
  · simp [advance, hterminal, hself]
  · by_cases hpolicy : action = law.policy state
    · subst action
      by_cases hadmissible : law.admissible
          (preCoupling law state) (law.policy state) state.phase next
      · simp [advance, hterminal, hself, hadmissible]
      · simp [advance, hterminal, hself, hadmissible]
    · simp [advance, hterminal, hself, hpolicy]

theorem advance_injective_of_not_terminal
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action)
    (hterminal : ¬ state.history.Terminal) :
    Function.Injective (advance law action state) := by
  intro first second heq
  have hphase := congrArg JointState.phase heq
  simpa [advance_phase_of_not_terminal law action state first hterminal,
    advance_phase_of_not_terminal law action state second hterminal] using hphase

theorem advance_of_actual
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = law.policy state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    advance law action state next =
      { history := state.history.record action state.phase next, phase := next } := by
  classical
  subst action
  simp [advance, hterminal, hself, hadmissible]

theorem preCoupling_advance_of_actual
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = law.policy state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    preCoupling law (advance law action state next) =
      law.actuator (preCoupling law state) action state.phase next := by
  rw [advance_of_actual law action state next hterminal hself hpolicy hadmissible]
  exact History.decodeCoupling_record_of_not_terminal law.initialCoupling
    law.actuator state.history action state.phase next hterminal

theorem advance_of_offPolicy
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ law.policy state) :
    advance law action state next = { history := state.history, phase := next } := by
  classical
  simp [advance, hterminal, hself, hpolicy]

theorem advance_of_inadmissible
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    advance law action state next = { history := state.history, phase := next } := by
  classical
  simp [advance, hterminal, hself, hadmissible]

theorem preCoupling_advance_self
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) :
    preCoupling law (advance law action state state.phase) = preCoupling law state := by
  rw [advance_self]

theorem preCoupling_advance_of_offPolicy
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ law.policy state) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [advance_of_offPolicy law action state next hterminal hself hpolicy]
  rfl

theorem preCoupling_advance_of_inadmissible
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [advance_of_inadmissible law action state next hterminal hself hadmissible]
  rfl

theorem controlledRow_apply_advance_of_not_terminal
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action) (next : Phase)
    (hterminal : ¬ state.history.Terminal) :
    controlledRow law action state (advance law action state next) =
      phaseRow law state next := by
  classical
  rw [controlledRow, if_neg hterminal, PMF.map_apply]
  rw [tsum_eq_single next]
  · simp
  · intro other hother
    have hne : advance law action state next ≠ advance law action state other := by
      intro heq
      exact hother ((advance_injective_of_not_terminal law action state hterminal) heq).symm
    simp [hne]

theorem controlledRow_self_exact
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action)
    (hterminal : ¬ state.history.Terminal) :
    controlledRow law action state state = phaseRow law state state.phase := by
  simpa using controlledRow_apply_advance_of_not_terminal
    law action state state.phase hterminal

theorem phaseRow_self_positive
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) :
    0 < phaseRow law state state.phase := by
  rw [phaseRow_apply]
  apply ENNReal.ofReal_pos.mpr
  unfold phaseKernel
  exact (finiteExitSumClock (law.phaseRates (preCoupling law state))).transition_self_positive
    (law.phaseRates (preCoupling law state)) state.phase

theorem controlledRow_self_positive
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action)
    (hterminal : ¬ state.history.Terminal) :
    0 < controlledRow law action state state := by
  rw [controlledRow_self_exact law action state hterminal]
  exact phaseRow_self_positive law state

theorem controlledRow_terminal
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action)
    (hterminal : state.history.Terminal) :
    controlledRow law action state = PMF.pure state := by
  classical
  simp [controlledRow, hterminal]

theorem policyRow_terminal
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) (hterminal : state.history.Terminal) :
    policyRow law state = PMF.pure state :=
  controlledRow_terminal law (law.policy state) state hterminal

@[simp] theorem policyRow_terminal_self
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action) (hterminal : state.history.Terminal) :
    policyRow law state state = 1 := by
  rw [policyRow_terminal law state hterminal]
  simp

/-! ## A genuine normalized two-step path PMF -/

/-- Two successive samples from the same state-dependent policy row. -/
noncomputable def twoStepPathPMF
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action) :
    PMF (JointState Phase Action × JointState Phase Action) :=
  (policyRow law initial).bind fun first ↦
    (policyRow law first).bind fun second ↦ PMF.pure (first, second)

@[simp] theorem twoStepPathPMF_apply
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial first second : JointState Phase Action) :
    twoStepPathPMF law initial (first, second) =
      policyRow law initial first * policyRow law first second := by
  classical
  rw [twoStepPathPMF, PMF.bind_apply]
  rw [tsum_eq_single first]
  · simp [PMF.bind_apply, PMF.pure_apply]
  · intro other hother
    simp [PMF.bind_apply, PMF.pure_apply, Ne.symm hother]

def twoActualJumpAdaptiveProcessScope : String :=
  "finite total history lift with raw root/one/two event records, whose entries are guaranteed selected/admissible/nonself only when produced by advance; arbitrary real-valued coupling decoded by replaying one total actuator; deterministic strict finite-exit-sum clock for every decoded pre-field; normalized controlled PMF row for every action/history, including malformed raw histories; uniformization self-loops never write or consume history; selected admissible nonself outcomes apply the actuator; inadmissible and off-policy nonself outcomes are phase-only; terminal two-record histories are absorbing; separate pre-state policy; genuine normalized two-step PMF; no intrinsic well-formedness/reachability of arbitrary constructors, reciprocal-support, detailed-balance, reversibility, all-time adaptive-field, continuum, or runtime claim"

end

end TwoActualJumpAdaptiveProcess
end Foundation.Rung0
