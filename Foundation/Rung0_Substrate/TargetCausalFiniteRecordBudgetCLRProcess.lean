/-
Rung 0 -- the Phase 38 process inside the finite-record-budget family.

This module is a compatibility theorem, not a second construction of the
Phase 38 post-fields.  It instantiates the horizon-independent primitive law
at raw-record budget two, proves that its exact dependent history carrier is
equivalent to the earlier root/one/two carrier on every raw inhabitant, and
conjugates the controlled and policy rows.  The desired decoded states,
two-step mass, stopped boundary, self-loop, reverse/off-policy, and frozen
controls therefore survive the carrier change without becoming primitives.

The final trajectory statement concerns the discrete sampled skeleton.  It
does not turn the decoded-state-dependent uniformization clocks into one
continuous-time process, and it does not assert cross-budget projectivity or
an unbounded accepted-write history.
-/
import Foundation.Rung0_Substrate.FiniteRecordBudgetAdaptiveProcess
import Foundation.Rung0_Substrate.TargetCausalTwoStepCLRJointProcess

namespace Foundation.Rung0

open scoped BigOperators ENNReal

namespace TargetCausalFiniteRecordBudgetCLRProcess

open MeasureTheory ProbabilityTheory Set
open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open CLRCouplingFieldDynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open TargetCausalTwoStepCLRWitness
open TargetCausalTwoStepCLRPhysics
open TargetCausalTwoStepCLRJointProcess
open FiniteRecordBudgetAdaptiveProcess

noncomputable section

abbrev BudgetHistory := ExactHistory PhaseState EndpointBond 2
abbrev BudgetJointState := JointState PhaseState EndpointBond 2
abbrev LegacyHistory :=
  TwoActualJumpAdaptiveProcess.History PhaseState EndpointBond
abbrev LegacyJointState :=
  TwoActualJumpAdaptiveProcess.JointState PhaseState EndpointBond

/-! ## Exact equivalence with the root/one/two raw carrier -/

@[simp]
theorem lastCases_fin_one {Value : Type*} (last : Value) :
    Fin.lastCases last Fin.elim0 (0 : Fin 1) = last := by
  change Fin.lastCases last Fin.elim0 (Fin.last 0) = last
  exact Fin.lastCases_last

@[simp]
theorem lastCases_fin_two_zero {Value : Type*} (first second : Value) :
    Fin.lastCases second (Fin.lastCases first Fin.elim0) (0 : Fin 2) =
      first := by
  change Fin.lastCases second (Fin.lastCases first Fin.elim0)
    (0 : Fin 1).castSucc = first
  rw [Fin.lastCases_castSucc, lastCases_fin_one]

@[simp]
theorem lastCases_fin_two_one {Value : Type*} (first second : Value) :
    Fin.lastCases second (Fin.lastCases first Fin.elim0) (1 : Fin 2) =
      second := by
  change Fin.lastCases second (Fin.lastCases first Fin.elim0)
    (Fin.last 1) = second
  exact Fin.lastCases_last

/-- Embed every raw root/one/two record into the exact dependent history.
No reachability or accepted-write meaning is added by this map. -/
def historyFromLegacy : LegacyHistory → BudgetHistory
  | .root => ⟨⟨0, by omega⟩, Fin.elim0⟩
  | .one action before after =>
      let event : RawRecord PhaseState EndpointBond :=
        { action := action, before := before, after := after }
      ⟨⟨1, by omega⟩, Fin.lastCases event Fin.elim0⟩
  | .two firstAction firstBefore firstAfter
      secondAction secondBefore secondAfter =>
      let first : RawRecord PhaseState EndpointBond :=
        { action := firstAction, before := firstBefore, after := firstAfter }
      let second : RawRecord PhaseState EndpointBond :=
        { action := secondAction, before := secondBefore, after := secondAfter }
      ⟨⟨2, by omega⟩,
        Fin.lastCases second (Fin.lastCases first Fin.elim0)⟩

/-- Forget the dependent exact-count presentation at budget two.  The final
branch is forced to have count two by the `Fin 3` bound. -/
def historyToLegacy (history : BudgetHistory) : LegacyHistory := by
  by_cases hzero : history.count = 0
  · exact .root
  by_cases hone : history.count = 1
  · let event := history.2 ⟨0, by
      change 0 < history.count
      omega⟩
    exact .one event.action event.before event.after
  · have htwo : history.count = 2 := by
      have hle := ExactHistory.count_le_budget history
      omega
    let first := history.2 ⟨0, by
      change 0 < history.count
      omega⟩
    let second := history.2 ⟨1, by
      change 1 < history.count
      omega⟩
    exact .two first.action first.before first.after
      second.action second.before second.after

@[simp]
theorem historyToLegacy_fromLegacy (history : LegacyHistory) :
    historyToLegacy (historyFromLegacy history) = history := by
  cases history with
  | root => rfl
  | one action before after =>
      simp [historyFromLegacy, historyToLegacy, ExactHistory.count]
  | two firstAction firstBefore firstAfter
      secondAction secondBefore secondAfter =>
      simp [historyFromLegacy, historyToLegacy, ExactHistory.count]

theorem historyFromLegacy_toLegacy (history : BudgetHistory) :
    historyFromLegacy (historyToLegacy history) = history := by
  rcases history with ⟨⟨count, hcount⟩, entries⟩
  have hcases : count = 0 ∨ count = 1 ∨ count = 2 := by omega
  rcases hcases with hzero | hone | htwo
  · subst count
    have hentries : entries = Fin.elim0 := by
      funext i
      exact Fin.elim0 i
    subst entries
    rfl
  · subst count
    let event := entries ⟨0, by change 0 < 1; omega⟩
    have hentries : entries = Fin.lastCases event Fin.elim0 := by
      funext i
      fin_cases i
      rfl
    rw [hentries]
    rfl
  · subst count
    let first := entries ⟨0, by change 0 < 2; omega⟩
    let second := entries ⟨1, by change 1 < 2; omega⟩
    have hentries : entries =
        Fin.lastCases second (Fin.lastCases first Fin.elim0) := by
      funext i
      fin_cases i <;> rfl
    rw [hentries]
    rfl

/-- The new exact budget-two history and the sealed root/one/two history are
the same finite raw information, including malformed/unreachable payloads. -/
def historyEquiv : BudgetHistory ≃ LegacyHistory where
  toFun := historyToLegacy
  invFun := historyFromLegacy
  left_inv := historyFromLegacy_toLegacy
  right_inv := historyToLegacy_fromLegacy

def stateFromLegacy (state : LegacyJointState) : BudgetJointState where
  history := historyFromLegacy state.history
  phase := state.phase

def stateToLegacy (state : BudgetJointState) : LegacyJointState where
  history := historyToLegacy state.history
  phase := state.phase

@[simp]
theorem stateToLegacy_fromLegacy (state : LegacyJointState) :
    stateToLegacy (stateFromLegacy state) = state := by
  cases state
  simp [stateToLegacy, stateFromLegacy]

@[simp]
theorem stateFromLegacy_toLegacy (state : BudgetJointState) :
    stateFromLegacy (stateToLegacy state) = state := by
  cases state
  simp [stateToLegacy, stateFromLegacy, historyFromLegacy_toLegacy]

/-- Full raw-state equivalence, not merely a desired-path embedding. -/
def stateEquiv : BudgetJointState ≃ LegacyJointState where
  toFun := stateToLegacy
  invFun := stateFromLegacy
  left_inv := stateFromLegacy_toLegacy
  right_inv := stateToLegacy_fromLegacy

@[simp]
theorem historyFromLegacy_terminal (history : LegacyHistory) :
    (historyFromLegacy history).Terminal ↔ history.Terminal := by
  cases history <;>
    simp [historyFromLegacy, ExactHistory.Terminal,
      ExactHistory.count, TwoActualJumpAdaptiveProcess.History.Terminal]

theorem historyFromLegacy_record (history : LegacyHistory)
    (event : RawRecord PhaseState EndpointBond) :
    (historyFromLegacy history).record event =
      historyFromLegacy
        (history.record event.action event.before event.after) := by
  cases history <;>
    simp [historyFromLegacy, ExactHistory.record,
      TwoActualJumpAdaptiveProcess.History.record, Fin.lastCases]

@[simp]
theorem decodeCoupling_historyFromLegacy (initial : CouplingField 4)
    (actuator : CouplingField 4 → EndpointBond → PhaseState → PhaseState →
      CouplingField 4)
    (history : LegacyHistory) :
    ExactHistory.decodeCoupling initial actuator (historyFromLegacy history) =
      TwoActualJumpAdaptiveProcess.History.decodeCoupling
        initial actuator history := by
  cases history with
  | root =>
      have hroot : historyFromLegacy (.root : LegacyHistory) =
          (ExactHistory.root : BudgetHistory) := by rfl
      rw [hroot]
      exact ExactHistory.decodeCoupling_root initial actuator
  | one action before after =>
      let event : RawRecord PhaseState EndpointBond :=
        { action := action, before := before, after := after }
      have hroot : ¬ (historyFromLegacy (.root : LegacyHistory)).Terminal := by
        simpa using
          (show ¬ TwoActualJumpAdaptiveProcess.History.Terminal
            (.root : LegacyHistory) by simp
              [TwoActualJumpAdaptiveProcess.History.Terminal])
      have hone : historyFromLegacy
          (.one action before after : LegacyHistory) =
          (historyFromLegacy (.root : LegacyHistory)).record event := by
        simpa [event, TwoActualJumpAdaptiveProcess.History.record] using
          (historyFromLegacy_record (.root : LegacyHistory) event).symm
      rw [hone]
      rw [ExactHistory.decodeCoupling_record_of_not_terminal
        initial actuator (historyFromLegacy (.root : LegacyHistory)) event hroot]
      rfl
  | two firstAction firstBefore firstAfter
      secondAction secondBefore secondAfter =>
      let first : RawRecord PhaseState EndpointBond :=
        { action := firstAction, before := firstBefore, after := firstAfter }
      let second : RawRecord PhaseState EndpointBond :=
        { action := secondAction, before := secondBefore, after := secondAfter }
      let firstHistory : LegacyHistory :=
        .one firstAction firstBefore firstAfter
      have hfirst : ¬ (historyFromLegacy firstHistory).Terminal := by
        simpa [firstHistory] using
          (show ¬ TwoActualJumpAdaptiveProcess.History.Terminal firstHistory by
            simp [firstHistory,
              TwoActualJumpAdaptiveProcess.History.Terminal])
      have hroot : ¬ (historyFromLegacy (.root : LegacyHistory)).Terminal := by
        simpa using
          (show ¬ TwoActualJumpAdaptiveProcess.History.Terminal
            (.root : LegacyHistory) by simp
              [TwoActualJumpAdaptiveProcess.History.Terminal])
      have htwo : historyFromLegacy
          (.two firstAction firstBefore firstAfter
            secondAction secondBefore secondAfter : LegacyHistory) =
          (historyFromLegacy firstHistory).record second := by
        simpa [firstHistory, second,
          TwoActualJumpAdaptiveProcess.History.record] using
          (historyFromLegacy_record firstHistory second).symm
      rw [htwo]
      rw [ExactHistory.decodeCoupling_record_of_not_terminal
        initial actuator (historyFromLegacy firstHistory) second hfirst]
      have hone : historyFromLegacy firstHistory =
          (historyFromLegacy (.root : LegacyHistory)).record first := by
        simpa [firstHistory, first,
          TwoActualJumpAdaptiveProcess.History.record] using
          (historyFromLegacy_record (.root : LegacyHistory) first).symm
      have hdecodeFirst :
          ExactHistory.decodeCoupling initial actuator
              (historyFromLegacy firstHistory) =
            TwoActualJumpAdaptiveProcess.History.decodeCoupling
              initial actuator firstHistory := by
        rw [hone]
        rw [ExactHistory.decodeCoupling_record_of_not_terminal
          initial actuator (historyFromLegacy (.root : LegacyHistory)) first hroot]
        rfl
      rw [hdecodeFirst]
      rfl

/-! ## The horizon-independent Phase 38 primitive law -/

/-- Same Phase 38 primitives, with the prospective selector factored through
decoded coupling.  The phase argument is intentionally unused; no destination
or budget information enters the policy. -/
noncomputable def phase38BudgetLaw :
    FiniteRecordBudgetAdaptiveProcess.Law
      (Phase := PhaseState) (Action := EndpointBond)
      (Coupling := CouplingField 4) where
  initialCoupling := initialCoupling
  actuator := actualCLRActuator
  phaseRates := targetNudgedRates mixedTarget
  policy := fun field _phase ↦ selectBond mixedTarget field
  admissible := controlledActionAdmissible

@[simp]
theorem preCoupling_fromLegacy (state : LegacyJointState) :
    FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (stateFromLegacy state) =
      TwoActualJumpAdaptiveProcess.preCoupling phase38Law state := by
  exact decodeCoupling_historyFromLegacy
    initialCoupling actualCLRActuator state.history

@[simp]
theorem policyAt_fromLegacy (state : LegacyJointState) :
    FiniteRecordBudgetAdaptiveProcess.policyAt phase38BudgetLaw
        (stateFromLegacy state) =
      phase38Law.policy state := by
  change selectBond mixedTarget
      (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (stateFromLegacy state)) =
    selectBond mixedTarget
      (TwoActualJumpAdaptiveProcess.preCoupling phase38Law state)
  rw [preCoupling_fromLegacy]

@[simp]
theorem phaseRow_fromLegacy (state : LegacyJointState) (next : PhaseState) :
    FiniteRecordBudgetAdaptiveProcess.phaseRow phase38BudgetLaw
        (stateFromLegacy state) next =
      TwoActualJumpAdaptiveProcess.phaseRow phase38Law state next := by
  rw [FiniteRecordBudgetAdaptiveProcess.phaseRow_apply,
    TwoActualJumpAdaptiveProcess.phaseRow_apply]
  unfold FiniteRecordBudgetAdaptiveProcess.phaseKernel
  unfold TwoActualJumpAdaptiveProcess.phaseKernel
  rw [preCoupling_fromLegacy]
  rfl

@[simp]
theorem admissible_fromLegacy (action : EndpointBond)
    (state : LegacyJointState) (next : PhaseState) :
    phase38BudgetLaw.admissible
        (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
          (stateFromLegacy state)) action state.phase next ↔
      phase38Law.admissible
        (TwoActualJumpAdaptiveProcess.preCoupling phase38Law state)
        action state.phase next := by
  rw [preCoupling_fromLegacy]
  rfl

/-- The deterministic branch order, record append, phase-only fallbacks, and
terminal stop commute with the carrier equivalence for every raw legacy state,
action, and sampled phase. -/
theorem advance_fromLegacy (action : EndpointBond) (state : LegacyJointState)
    (next : PhaseState) :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
        (stateFromLegacy state) next =
      stateFromLegacy
        (TwoActualJumpAdaptiveProcess.advance phase38Law action state next) := by
  classical
  by_cases hterminal : state.history.Terminal
  · have hbudgetTerminal :
        (stateFromLegacy state).history.Terminal := by
      change (historyFromLegacy state.history).Terminal
      exact (historyFromLegacy_terminal state.history).2 hterminal
    rw [FiniteRecordBudgetAdaptiveProcess.advance_of_terminal
      phase38BudgetLaw action (stateFromLegacy state) next hbudgetTerminal]
    simp [TwoActualJumpAdaptiveProcess.advance, hterminal]
  · have hbudgetTerminal :
        ¬ (stateFromLegacy state).history.Terminal := by
      change ¬ (historyFromLegacy state.history).Terminal
      intro h
      exact hterminal ((historyFromLegacy_terminal state.history).1 h)
    by_cases hself : next = state.phase
    · subst next
      change FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
          (stateFromLegacy state) (stateFromLegacy state).phase =
        stateFromLegacy
          (TwoActualJumpAdaptiveProcess.advance phase38Law action
            state state.phase)
      rw [FiniteRecordBudgetAdaptiveProcess.advance_self,
        TwoActualJumpAdaptiveProcess.advance_self]
    · by_cases hpolicy : action = phase38Law.policy state
      · have hbudgetPolicy :
            action = FiniteRecordBudgetAdaptiveProcess.policyAt
              phase38BudgetLaw (stateFromLegacy state) :=
          hpolicy.trans (policyAt_fromLegacy state).symm
        by_cases hadmissible : phase38Law.admissible
            (TwoActualJumpAdaptiveProcess.preCoupling phase38Law state)
            action state.phase next
        · have hbudgetAdmissible : phase38BudgetLaw.admissible
              (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
                (stateFromLegacy state)) action state.phase next :=
            (admissible_fromLegacy action state next).2 hadmissible
          rw [FiniteRecordBudgetAdaptiveProcess.advance_of_actual
              phase38BudgetLaw action (stateFromLegacy state) next
              hbudgetTerminal hself hbudgetPolicy hbudgetAdmissible,
            TwoActualJumpAdaptiveProcess.advance_of_actual
              phase38Law action state next hterminal hself hpolicy hadmissible]
          simp [stateFromLegacy, historyFromLegacy_record]
        · have hbudgetInadmissible : ¬ phase38BudgetLaw.admissible
              (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
                (stateFromLegacy state)) action state.phase next :=
            fun h ↦ hadmissible
              ((admissible_fromLegacy action state next).1 h)
          rw [FiniteRecordBudgetAdaptiveProcess.advance_of_inadmissible
              phase38BudgetLaw action (stateFromLegacy state) next
              hbudgetTerminal hself hbudgetInadmissible,
            TwoActualJumpAdaptiveProcess.advance_of_inadmissible
              phase38Law action state next hterminal hself hadmissible]
          rfl
      · have hbudgetPolicy : action ≠
            FiniteRecordBudgetAdaptiveProcess.policyAt
              phase38BudgetLaw (stateFromLegacy state) := by
          intro heq
          exact hpolicy (heq.trans (policyAt_fromLegacy state))
        rw [FiniteRecordBudgetAdaptiveProcess.advance_of_offPolicy
            phase38BudgetLaw action (stateFromLegacy state) next
            hbudgetTerminal hself hbudgetPolicy,
          TwoActualJumpAdaptiveProcess.advance_of_offPolicy
            phase38Law action state next hterminal hself hpolicy]
        rfl

/-- Controlled rows are exactly conjugate, for every action and every raw
root/one/two source state. -/
theorem controlledRow_fromLegacy (action : EndpointBond)
    (state : LegacyJointState) :
    (FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
        (stateFromLegacy state)).map stateToLegacy =
      TwoActualJumpAdaptiveProcess.controlledRow phase38Law action state := by
  classical
  by_cases hterminal : state.history.Terminal
  · have hbudgetTerminal :
        (stateFromLegacy state).history.Terminal := by
      change (historyFromLegacy state.history).Terminal
      exact (historyFromLegacy_terminal state.history).2 hterminal
    rw [FiniteRecordBudgetAdaptiveProcess.controlledRow_terminal
      phase38BudgetLaw action (stateFromLegacy state) hbudgetTerminal]
    rw [TwoActualJumpAdaptiveProcess.controlledRow_terminal
      phase38Law action state hterminal]
    rw [PMF.pure_map]
    simp
  · have hbudgetTerminal :
        ¬ (stateFromLegacy state).history.Terminal := by
      change ¬ (historyFromLegacy state.history).Terminal
      intro h
      exact hterminal ((historyFromLegacy_terminal state.history).1 h)
    rw [FiniteRecordBudgetAdaptiveProcess.controlledRow_eq_phaseRow_map_of_not_terminal
      phase38BudgetLaw action (stateFromLegacy state) hbudgetTerminal]
    rw [TwoActualJumpAdaptiveProcess.controlledRow, if_neg hterminal]
    rw [PMF.map_comp]
    have hadvance :
        stateToLegacy ∘
            FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
              (stateFromLegacy state) =
          TwoActualJumpAdaptiveProcess.advance phase38Law action state := by
      funext next
      change stateToLegacy
          (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
            (stateFromLegacy state) next) =
        TwoActualJumpAdaptiveProcess.advance phase38Law action state next
      rw [advance_fromLegacy]
      simp
    rw [hadvance]
    apply congrArg (PMF.map
      (TwoActualJumpAdaptiveProcess.advance phase38Law action state))
    apply PMF.ext
    intro next
    exact phaseRow_fromLegacy state next

/-- Policy rows are the same homogeneous Markov row after the raw-state
equivalence. -/
theorem policyRow_fromLegacy (state : LegacyJointState) :
    (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
        (stateFromLegacy state)).map stateToLegacy =
      TwoActualJumpAdaptiveProcess.policyRow phase38Law state := by
  unfold FiniteRecordBudgetAdaptiveProcess.policyRow
  unfold TwoActualJumpAdaptiveProcess.policyRow
  rw [policyAt_fromLegacy]
  exact controlledRow_fromLegacy _ state

/-- Equivalent formulation quantified directly over every inhabitant of the
new dependent carrier. -/
theorem controlledRow_conjugacy (action : EndpointBond)
    (state : BudgetJointState) :
    (FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
        state).map stateToLegacy =
      TwoActualJumpAdaptiveProcess.controlledRow phase38Law action
        (stateToLegacy state) := by
  simpa only [stateFromLegacy_toLegacy] using
    controlledRow_fromLegacy action (stateToLegacy state)

theorem policyRow_conjugacy (state : BudgetJointState) :
    (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw state).map
        stateToLegacy =
      TwoActualJumpAdaptiveProcess.policyRow phase38Law
        (stateToLegacy state) := by
  simpa only [stateFromLegacy_toLegacy] using
    policyRow_fromLegacy (stateToLegacy state)

theorem pmf_map_equiv_apply {First Second : Type*}
    (equiv : First ≃ Second) (pmf : PMF First) (value : First) :
    pmf.map equiv (equiv value) = pmf value := by
  classical
  rw [PMF.map_apply, tsum_eq_single value]
  · simp
  · intro other hother
    have hne : equiv value ≠ equiv other := by
      intro heq
      exact hother (equiv.injective heq).symm
    simp [hne]

theorem controlledRow_apply_fromLegacy (action : EndpointBond)
    (state next : LegacyJointState) :
    FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
        (stateFromLegacy state) (stateFromLegacy next) =
      TwoActualJumpAdaptiveProcess.controlledRow phase38Law action state next := by
  have hconjugacy := congrArg (fun pmf : PMF LegacyJointState ↦ pmf next)
    (controlledRow_fromLegacy action state)
  have hmap := pmf_map_equiv_apply stateEquiv
    (FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
      (stateFromLegacy state)) (stateFromLegacy next)
  rw [show stateEquiv (stateFromLegacy next) = next by
    exact stateToLegacy_fromLegacy next] at hmap
  change (FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw
      action (stateFromLegacy state)).map stateToLegacy next =
    FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
      (stateFromLegacy state) (stateFromLegacy next) at hmap
  exact hmap.symm.trans hconjugacy

theorem policyRow_apply_fromLegacy (state next : LegacyJointState) :
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
        (stateFromLegacy state) (stateFromLegacy next) =
      TwoActualJumpAdaptiveProcess.policyRow phase38Law state next := by
  have hconjugacy := congrArg (fun pmf : PMF LegacyJointState ↦ pmf next)
    (policyRow_fromLegacy state)
  have hmap := pmf_map_equiv_apply stateEquiv
    (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      (stateFromLegacy state)) (stateFromLegacy next)
  rw [show stateEquiv (stateFromLegacy next) = next by
    exact stateToLegacy_fromLegacy next] at hmap
  change (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      (stateFromLegacy state)).map stateToLegacy next =
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      (stateFromLegacy state) (stateFromLegacy next) at hmap
  exact hmap.symm.trans hconjugacy

/-! ## Desired states, exact masses, and controls -/

def budgetInitialState : BudgetJointState := stateFromLegacy jointInitialState
def budgetFirstState : BudgetJointState := stateFromLegacy jointFirstState
def budgetSecondState : BudgetJointState := stateFromLegacy jointSecondState
def budgetReverseProbeState : BudgetJointState := stateFromLegacy reverseProbeState
def budgetReversePhaseOnlyState : BudgetJointState :=
  stateFromLegacy reversePhaseOnlyState
def budgetFrozenJointState : BudgetJointState := stateFromLegacy frozenJointState

def decodeBudgetAdaptiveState (state : BudgetJointState) : AdaptiveState :=
  adaptiveStateAt
    (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw state)
    state.phase

@[simp]
theorem decodeBudgetAdaptiveState_fromLegacy (state : LegacyJointState) :
    decodeBudgetAdaptiveState (stateFromLegacy state) =
      decodeAdaptiveState state := by
  change adaptiveStateAt
      (FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (stateFromLegacy state)) state.phase =
    adaptiveStateAt
      (TwoActualJumpAdaptiveProcess.preCoupling phase38Law state) state.phase
  rw [preCoupling_fromLegacy]

theorem budgetInitial_decodes :
    decodeBudgetAdaptiveState budgetInitialState = initialState := by
  simpa [budgetInitialState] using jointInitial_decodes

theorem budgetFirst_decodes :
    decodeBudgetAdaptiveState budgetFirstState = firstState := by
  simpa [budgetFirstState] using jointFirst_decodes

theorem budgetSecond_decodes :
    decodeBudgetAdaptiveState budgetSecondState = secondState := by
  simpa [budgetSecondState] using jointSecond_decodes

theorem budget_first_advance :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .left
        budgetInitialState firstState.phase = budgetFirstState := by
  rw [budgetInitialState, budgetFirstState, advance_fromLegacy,
    first_joint_advance]

theorem budget_second_advance :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .right
        budgetFirstState secondState.phase = budgetSecondState := by
  rw [budgetFirstState, budgetSecondState, advance_fromLegacy,
    second_joint_advance]

theorem budget_first_mass_exact :
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
        budgetInitialState budgetFirstState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget initialCoupling).rate
          initialPhase firstState.phase / initialPhysicalClock.frequency) := by
  rw [budgetInitialState, budgetFirstState, policyRow_apply_fromLegacy]
  exact first_joint_mass_exact

theorem budget_second_mass_exact :
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
        budgetFirstState budgetSecondState =
      ENNReal.ofReal
        ((targetNudgedRates mixedTarget firstState.coupling).rate
          firstState.phase secondState.phase / firstPhysicalClock.frequency) := by
  rw [budgetFirstState, budgetSecondState, policyRow_apply_fromLegacy]
  exact second_joint_mass_exact

theorem budget_first_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      budgetInitialState budgetFirstState := by
  rw [budgetInitialState, budgetFirstState, policyRow_apply_fromLegacy]
  exact first_joint_mass_positive

theorem budget_second_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      budgetFirstState budgetSecondState := by
  rw [budgetFirstState, budgetSecondState, policyRow_apply_fromLegacy]
  exact second_joint_mass_positive

/-- Forget the fixed initial coordinate of a two-transition finite path. -/
def twoStepPairOfFinitePath {State : Type*}
    (path : FinitePath State 2) : State × State :=
  (terminalState (dropLastPath path), terminalState path)

@[simp]
theorem twoStepPairOfFinitePath_snoc {State : Type*}
    (path : FinitePath State 1) (next : State) :
    twoStepPairOfFinitePath (snocPath path next) =
      (terminalState path, next) := by
  simp [twoStepPairOfFinitePath]

/-- At two clock steps, the independent recursive finite-path law projects to
the usual pair of successive row samples. -/
theorem finitePathPMF_twoStepPair {State : Type*}
    (row : State → PMF State) (initial : State) :
    (finitePathPMF row initial 2).map twoStepPairOfFinitePath =
      (row initial).bind fun first ↦
        (row first).bind fun second ↦ PMF.pure (first, second) := by
  rw [finitePathPMF, PMF.map_bind]
  have hinner (path : FinitePath State 1) :
      ((row (terminalState path)).map (snocPath path)).map
          twoStepPairOfFinitePath =
        (row (terminalState path)).map
          (fun next ↦ (terminalState path, next)) := by
    rw [PMF.map_comp]
    congr 1
  simp_rw [hinner]
  have hone : finitePathPMF row initial 1 =
      (row initial).map
        (fun first ↦ snocPath (fun _ : Fin 1 ↦ initial) first) := by
    rw [finitePathPMF, finitePathPMF, PMF.pure_bind]
    rfl
  rw [hone, PMF.bind_map]
  apply congrArg (PMF.bind (row initial))
  funext first
  simp only [Function.comp_apply, terminalState_snocPath]
  rfl

/-- Two successive samples generated by the new budget-two policy row. -/
noncomputable def budgetDesiredTwoStepPathPMF :
    PMF (BudgetJointState × BudgetJointState) :=
  (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      budgetInitialState).bind fun first ↦
    (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw first).bind
      fun second ↦ PMF.pure (first, second)

@[simp]
theorem budgetDesiredTwoStepPathPMF_apply
    (first second : BudgetJointState) :
    budgetDesiredTwoStepPathPMF (first, second) =
      FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
          budgetInitialState first *
        FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw first second := by
  classical
  rw [budgetDesiredTwoStepPathPMF, PMF.bind_apply]
  rw [tsum_eq_single first]
  · simp [PMF.bind_apply, PMF.pure_apply]
  · intro other hother
    simp [PMF.bind_apply, PMF.pure_apply, Ne.symm hother]

def statePairEquiv :
    (BudgetJointState × BudgetJointState) ≃
      (LegacyJointState × LegacyJointState) :=
  stateEquiv.prodCongr stateEquiv

/-- Exact PMF equality, not just equality of the desired atom. -/
theorem budgetDesiredTwoStepPathPMF_conjugacy :
    budgetDesiredTwoStepPathPMF.map statePairEquiv = desiredTwoStepPathPMF := by
  ext pair
  rcases pair with ⟨first, second⟩
  have hmap := pmf_map_equiv_apply statePairEquiv
    budgetDesiredTwoStepPathPMF
    (statePairEquiv.symm (first, second))
  rw [statePairEquiv.apply_symm_apply] at hmap
  rw [hmap]
  change budgetDesiredTwoStepPathPMF
      (stateFromLegacy first, stateFromLegacy second) =
    desiredTwoStepPathPMF (first, second)
  rw [budgetDesiredTwoStepPathPMF_apply, desiredTwoStepPathPMF,
    TwoActualJumpAdaptiveProcess.twoStepPathPMF_apply, budgetInitialState,
    policyRow_apply_fromLegacy, policyRow_apply_fromLegacy]

theorem adaptiveFinitePathPMF_twoStepPair :
    (FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
        phase38BudgetLaw budgetInitialState 2).map
        twoStepPairOfFinitePath = budgetDesiredTwoStepPathPMF := by
  exact finitePathPMF_twoStepPair
    (FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw)
    budgetInitialState

def finitePathLegacyPair
    (path : FinitePath BudgetJointState 2) :
    LegacyJointState × LegacyJointState :=
  statePairEquiv (twoStepPairOfFinitePath path)

theorem adaptiveFinitePathPMF_twoStepLegacyPair :
    (FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
        phase38BudgetLaw budgetInitialState 2).map finitePathLegacyPair =
      desiredTwoStepPathPMF := by
  unfold finitePathLegacyPair
  change (FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
      phase38BudgetLaw budgetInitialState 2).map
      (statePairEquiv ∘ twoStepPairOfFinitePath) = desiredTwoStepPathPMF
  rw [← PMF.map_comp, adaptiveFinitePathPMF_twoStepPair,
    budgetDesiredTwoStepPathPMF_conjugacy]

theorem budgetDesiredTwoStepPathPMF_exact :
    budgetDesiredTwoStepPathPMF (budgetFirstState, budgetSecondState) =
      ENNReal.ofReal
          ((targetNudgedRates mixedTarget initialCoupling).rate
            initialPhase firstState.phase / initialPhysicalClock.frequency) *
        ENNReal.ofReal
          ((targetNudgedRates mixedTarget firstState.coupling).rate
            firstState.phase secondState.phase / firstPhysicalClock.frequency) := by
  rw [budgetDesiredTwoStepPathPMF_apply,
    budget_first_mass_exact, budget_second_mass_exact]

theorem budgetDesiredTwoStepPathPMF_positive :
    0 < budgetDesiredTwoStepPathPMF
      (budgetFirstState, budgetSecondState) := by
  rw [budgetDesiredTwoStepPathPMF_apply]
  exact ENNReal.mul_pos_iff.mpr
    ⟨budget_first_mass_positive, budget_second_mass_positive⟩

theorem budget_initial_selfLoop_no_write :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw
        (FiniteRecordBudgetAdaptiveProcess.policyAt phase38BudgetLaw
          budgetInitialState)
        budgetInitialState budgetInitialState.phase = budgetInitialState :=
  FiniteRecordBudgetAdaptiveProcess.advance_self _ _ _

theorem budget_initial_selfLoop_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      budgetInitialState budgetInitialState := by
  rw [budgetInitialState, policyRow_apply_fromLegacy]
  exact initial_uniformization_selfLoop_mass_positive

theorem budgetSecond_terminal : budgetSecondState.history.Terminal := by
  change (historyFromLegacy jointSecondState.history).Terminal
  exact (historyFromLegacy_terminal jointSecondState.history).2
    jointSecond_terminal

theorem budgetSecond_absorbing_every_action (action : EndpointBond) :
    FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw action
        budgetSecondState = PMF.pure budgetSecondState :=
  FiniteRecordBudgetAdaptiveProcess.controlledRow_terminal
    phase38BudgetLaw action budgetSecondState budgetSecond_terminal

theorem budgetSecond_absorbing :
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
        budgetSecondState = PMF.pure budgetSecondState :=
  FiniteRecordBudgetAdaptiveProcess.policyRow_terminal
    phase38BudgetLaw budgetSecondState budgetSecond_terminal

theorem budgetFirst_ne_budgetSecond :
    budgetFirstState ≠ budgetSecondState := by
  intro heq
  have hphase := congrArg JointState.phase heq
  exact second_phase_ne hphase

/-- The stopped directed wrapper has no policy edge back from its terminal
two-record state, even though the underlying thermal phase rates retain the
separately proved positive reverse support. -/
theorem budget_terminal_reverse_policy_mass_zero :
    FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
      budgetSecondState budgetFirstState = 0 := by
  rw [budgetSecond_absorbing]
  simp [PMF.pure_apply, budgetFirst_ne_budgetSecond]

theorem budget_policy_support_is_directed :
    ¬ (0 < FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
          budgetFirstState budgetSecondState ↔
        0 < FiniteRecordBudgetAdaptiveProcess.policyRow phase38BudgetLaw
          budgetSecondState budgetFirstState) := by
  intro hiff
  have hpositive := hiff.mp budget_second_mass_positive
  rw [budget_terminal_reverse_policy_mass_zero] at hpositive
  exact (lt_irrefl 0) hpositive

theorem budget_forward_offPolicy_phaseOnly :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .left
        budgetFirstState secondState.phase = budgetReverseProbeState := by
  rw [budgetFirstState, budgetReverseProbeState, advance_fromLegacy,
    forward_offPolicy_advance_is_reverseProbe]

theorem budget_forward_offPolicy_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw .left
      budgetFirstState budgetReverseProbeState := by
  rw [budgetFirstState, budgetReverseProbeState,
    controlledRow_apply_fromLegacy]
  exact forward_offPolicy_mass_positive

theorem budget_forward_offPolicy_preserves_coupling :
    FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .left
          budgetFirstState secondState.phase) = firstState.coupling := by
  rw [budgetFirstState, advance_fromLegacy, preCoupling_fromLegacy]
  exact forward_offPolicy_preserves_coupling

theorem budgetReverse_policy :
    FiniteRecordBudgetAdaptiveProcess.policyAt phase38BudgetLaw
      budgetReverseProbeState = .right := by
  rw [budgetReverseProbeState, policyAt_fromLegacy]
  exact reverseProbe_policy

theorem budget_selected_reverse_rejected :
    ¬ phase38BudgetLaw.admissible firstState.coupling .right
      secondState.phase firstState.phase := by
  exact selected_reverse_not_admissible

theorem budget_selected_reverse_phaseOnly :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .right
        budgetReverseProbeState firstState.phase =
      budgetReversePhaseOnlyState := by
  rw [budgetReverseProbeState, budgetReversePhaseOnlyState,
    advance_fromLegacy, selected_reverse_advance_is_phaseOnly]

theorem budget_selected_reverse_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw .right
      budgetReverseProbeState budgetReversePhaseOnlyState := by
  rw [budgetReverseProbeState, budgetReversePhaseOnlyState,
    controlledRow_apply_fromLegacy]
  exact selected_reverse_mass_positive

theorem budget_selected_reverse_preserves_coupling :
    FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .right
          budgetReverseProbeState firstState.phase) = firstState.coupling := by
  rw [budgetReverseProbeState, advance_fromLegacy, preCoupling_fromLegacy]
  exact selected_reverse_preserves_coupling

theorem budget_reverse_offPolicy_phaseOnly :
    FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .left
        budgetReverseProbeState firstState.phase =
      budgetReversePhaseOnlyState := by
  rw [budgetReverseProbeState, budgetReversePhaseOnlyState,
    advance_fromLegacy, reverse_offPolicy_advance_is_phaseOnly]

theorem budget_reverse_offPolicy_mass_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.controlledRow phase38BudgetLaw .left
      budgetReverseProbeState budgetReversePhaseOnlyState := by
  rw [budgetReverseProbeState, budgetReversePhaseOnlyState,
    controlledRow_apply_fromLegacy]
  exact reverse_offPolicy_mass_positive

theorem budget_reverse_offPolicy_preserves_coupling :
    FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw .left
          budgetReverseProbeState firstState.phase) = firstState.coupling := by
  rw [budgetReverseProbeState, advance_fromLegacy, preCoupling_fromLegacy]
  exact reverse_offPolicy_preserves_coupling

theorem budget_frozen_all_actions_rejected (bond : EndpointBond)
    (after : PhaseState) :
    ¬ phase38BudgetLaw.admissible initialCoupling bond
      frozenFirstState.phase after := by
  exact frozen_all_actions_never_admissible bond after

theorem budget_frozen_every_outcome_preserves_history
    (action : EndpointBond) (next : PhaseState) :
    (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
      budgetFrozenJointState next).history = budgetFrozenJointState.history := by
  rw [budgetFrozenJointState, advance_fromLegacy]
  change historyFromLegacy
      (TwoActualJumpAdaptiveProcess.advance phase38Law action
        frozenJointState next).history = historyFromLegacy frozenJointState.history
  rw [frozen_every_outcome_preserves_history]
  rfl

theorem budget_frozen_every_outcome_preserves_coupling
    (action : EndpointBond) (next : PhaseState) :
    FiniteRecordBudgetAdaptiveProcess.preCoupling phase38BudgetLaw
        (FiniteRecordBudgetAdaptiveProcess.advance phase38BudgetLaw action
          budgetFrozenJointState next) = initialCoupling := by
  rw [budgetFrozenJointState, advance_fromLegacy, preCoupling_fromLegacy]
  exact frozen_every_outcome_preserves_coupling action next

/-! ## Exact two-coordinate marginal of the fixed-budget infinite skeleton -/

instance legacyJointStateMeasurableSpace :
    MeasurableSpace LegacyJointState := ⊤

instance legacyJointStateMeasurableSingletonClass :
    MeasurableSingletonClass LegacyJointState := by
  infer_instance

theorem measurable_finitePathLegacyPair : Measurable finitePathLegacyPair := by
  fun_prop

/-- Observe the first two sampled post-initial states and express them in the
sealed root/one/two carrier. -/
def trajectoryLegacyTwoStepPair
    (skeleton : ℕ → BudgetJointState) :
    LegacyJointState × LegacyJointState :=
  finitePathLegacyPair
    (FiniteRecordBudgetAdaptiveProcess.finiteSkeletonPrefix 2 skeleton)

theorem measurable_trajectoryLegacyTwoStepPair :
    Measurable trajectoryLegacyTwoStepPair := by
  exact measurable_finitePathLegacyPair.comp
    (FiniteRecordBudgetAdaptiveProcess.measurable_finiteSkeletonPrefix 2)

/-- The two-coordinate marginal of the all-time discrete skeleton is exactly
the already sealed Phase 41 two-step PMF measure. -/
theorem trajectoryMeasure_map_twoStepLegacyPair :
    Measure.map trajectoryLegacyTwoStepPair
        (FiniteRecordBudgetAdaptiveProcess.trajectoryMeasure
          phase38BudgetLaw budgetInitialState) =
      desiredTwoStepPathPMF.toMeasure := by
  change Measure.map
      (finitePathLegacyPair ∘
        FiniteRecordBudgetAdaptiveProcess.finiteSkeletonPrefix 2)
      (FiniteRecordBudgetAdaptiveProcess.trajectoryMeasure
        phase38BudgetLaw budgetInitialState) = _
  rw [← Measure.map_map measurable_finitePathLegacyPair
      (FiniteRecordBudgetAdaptiveProcess.measurable_finiteSkeletonPrefix 2),
    FiniteRecordBudgetAdaptiveProcess.trajectoryMeasure_map_finiteSkeletonPrefix]
  calc
    Measure.map finitePathLegacyPair
        (FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
          phase38BudgetLaw budgetInitialState 2).toMeasure =
        ((FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
          phase38BudgetLaw budgetInitialState 2).map
            finitePathLegacyPair).toMeasure := by
          simpa using PMF.toMeasure_map
            (f := finitePathLegacyPair)
            (FiniteRecordBudgetAdaptiveProcess.adaptiveFinitePathPMF
              phase38BudgetLaw budgetInitialState 2)
            measurable_finitePathLegacyPair
    _ = desiredTwoStepPathPMF.toMeasure := by
      rw [adaptiveFinitePathPMF_twoStepLegacyPair]

theorem trajectoryMeasure_desiredTwoStepCylinder_exact :
    FiniteRecordBudgetAdaptiveProcess.trajectoryMeasure
        phase38BudgetLaw budgetInitialState
        {skeleton |
          trajectoryLegacyTwoStepPair skeleton =
            (jointFirstState, jointSecondState)} =
      desiredTwoStepPathPMF (jointFirstState, jointSecondState) := by
  have hevent :
      {skeleton : ℕ → BudgetJointState |
          trajectoryLegacyTwoStepPair skeleton =
            (jointFirstState, jointSecondState)} =
        trajectoryLegacyTwoStepPair ⁻¹'
          {(jointFirstState, jointSecondState)} := by
    ext skeleton
    simp
  rw [hevent,
    ← Measure.map_apply measurable_trajectoryLegacyTwoStepPair
      (MeasurableSet.singleton (jointFirstState, jointSecondState)),
    trajectoryMeasure_map_twoStepLegacyPair,
    desiredTwoStepPathPMF.toMeasure_apply_singleton
      (jointFirstState, jointSecondState)
      (MeasurableSet.singleton (jointFirstState, jointSecondState))]

theorem trajectoryMeasure_desiredTwoStepCylinder_positive :
    0 < FiniteRecordBudgetAdaptiveProcess.trajectoryMeasure
      phase38BudgetLaw budgetInitialState
      {skeleton |
        trajectoryLegacyTwoStepPair skeleton =
          (jointFirstState, jointSecondState)} := by
  rw [trajectoryMeasure_desiredTwoStepCylinder_exact]
  exact desiredTwoStepPathPMF_positive

def targetCausalFiniteRecordBudgetCLRProcessScope : String :=
  "Phase 38 four-site mixed target instantiated at exact raw-record budget two; the budget-independent prospective selector factors through decoded coupling and ignores the sampled destination and budget; explicit equivalence with every raw root/one/two history and joint state; exact controlled-row and policy-row conjugacy; desired initial/first/second decode and two accepted advances; genuine new-row two-step PMF conjugate to the sealed Phase 41 PMF with exact positive desired mass; positive no-write self-loop; every-action terminal absorption and asymmetric stopped policy support; positive forward/reverse off-policy and selected-inadmissible phase-only controls; frozen-write history and coupling preservation; exact two-coordinate marginal and positive desired cylinder for the fixed-budget Ionescu--Tulcea discrete skeleton; no cross-budget projectivity, unbounded history, continuous physical-time adaptive generator, nonexplosion, joint detailed balance, continuum, or runtime claim"

end

end TargetCausalFiniteRecordBudgetCLRProcess

end Foundation.Rung0
