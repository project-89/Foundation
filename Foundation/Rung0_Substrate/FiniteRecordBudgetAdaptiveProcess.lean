/-
Rung 0 -- finite raw-record capacities for adaptive phase/action processes.

This module separates two finite counters which must not be conflated.  A
`budget` bounds the number of raw records stored in a joint state; `steps`
counts samples from the controlled Markov row.  Phase-only moves consume clock
steps but do not consume raw-record capacity.

Histories contain exactly their stated number of raw records.  There are no
padding slots.  The selected/admissible/nonself interpretation belongs only to
records produced by `advance`; arbitrary inhabitants remain total raw data.
The coupling field is decoded by replaying one total actuator through those
records.  Every controlled row is a genuine PMF, and full-capacity states are
absorbing.

The final section promotes one fixed-budget policy row to Mathlib's
Ionescu--Tulcea trajectory measure.  It does not compare different budgets and
does not assert an unbounded-history, physical-time, nonexplosive, reversible,
or runtime process.
-/
import Foundation.Rung0_Substrate.TwoActualJumpAdaptiveProcess
import Mathlib.Data.Fintype.Sigma
import Mathlib.Data.List.OfFn
import Mathlib.MeasureTheory.MeasurableSpace.MeasurablyGenerated
import Mathlib.Probability.Kernel.IonescuTulcea.Traj

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace FiniteRecordBudgetAdaptiveProcess

open FiniteOscillatorFluctuationTheorem
open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization

noncomputable section

/-! ## Exact bounded raw-record histories -/

/-- One raw action/phase record.  Its accepted-write meaning is established by
theorems about `advance`, not by the constructor. -/
structure RawRecord (Phase Action : Type*) where
  action : Action
  before : Phase
  after : Phase
deriving DecidableEq, Fintype

/-- A history with an exact record count `count <= budget`.  The dependent
function has precisely `count` entries, so this carrier has no inactive
padding. -/
abbrev ExactHistory (Phase Action : Type*) (budget : ℕ) :=
  Σ count : Fin (budget + 1), Fin count.1 → RawRecord Phase Action

namespace ExactHistory

variable {Phase Action Coupling : Type*} {budget : ℕ}

/-- The unique zero-record history. -/
def root : ExactHistory Phase Action budget :=
  ⟨⟨0, Nat.zero_lt_succ budget⟩, Fin.elim0⟩

/-- Number of raw records actually present. -/
def count (history : ExactHistory Phase Action budget) : ℕ := history.1.1

/-- The stopped boundary contains exactly `budget` records. -/
def Terminal (history : ExactHistory Phase Action budget) : Prop :=
  history.count = budget

/-- Chronological list view of an exact history. -/
def records (history : ExactHistory Phase Action budget) : List (RawRecord Phase Action) :=
  List.ofFn history.2

/-- Append one raw record when capacity remains.  The full-budget case is total
but inert. -/
def record (history : ExactHistory Phase Action budget)
    (event : RawRecord Phase Action) : ExactHistory Phase Action budget :=
  if hcapacity : history.1.1 < budget then
    ⟨⟨history.1.1 + 1, Nat.succ_lt_succ hcapacity⟩,
      Fin.lastCases event history.2⟩
  else history

/-- Replay one total actuator through the exact chronological raw record list. -/
def decodeCoupling (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling)
    (history : ExactHistory Phase Action budget) : Coupling :=
  history.records.foldl
    (fun coupling event ↦
      actuator coupling event.action event.before event.after)
    initial

@[simp]
theorem count_root :
    (root : ExactHistory Phase Action budget).count = 0 := rfl

@[simp]
theorem records_root :
    (root : ExactHistory Phase Action budget).records = [] := by
  simp [root, records]

@[simp]
theorem decodeCoupling_root (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling) :
    decodeCoupling initial actuator (root : ExactHistory Phase Action budget) = initial := by
  simp [decodeCoupling]

theorem count_le_budget (history : ExactHistory Phase Action budget) :
    history.count ≤ budget := by
  exact Nat.le_of_lt_succ history.1.2

theorem count_lt_budget_of_not_terminal
    (history : ExactHistory Phase Action budget)
    (hterminal : ¬ history.Terminal) :
    history.count < budget := by
  have hle : history.count ≤ budget := count_le_budget history
  change history.count ≠ budget at hterminal
  exact lt_of_le_of_ne hle hterminal

theorem records_record_of_not_terminal
    (history : ExactHistory Phase Action budget)
    (event : RawRecord Phase Action)
    (hterminal : ¬ history.Terminal) :
    (history.record event).records = history.records ++ [event] := by
  have hcapacity := count_lt_budget_of_not_terminal history hterminal
  have hcapacityRaw : history.1.1 < budget := hcapacity
  unfold record records
  rw [dif_pos hcapacityRaw, List.ofFn_succ']
  simp

theorem count_record_of_not_terminal
    (history : ExactHistory Phase Action budget)
    (event : RawRecord Phase Action)
    (hterminal : ¬ history.Terminal) :
    (history.record event).count = history.count + 1 := by
  have hcapacity := count_lt_budget_of_not_terminal history hterminal
  have hcapacityRaw : history.1.1 < budget := hcapacity
  simp [record, count, hcapacityRaw]

theorem decodeCoupling_record_of_not_terminal
    (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling)
    (history : ExactHistory Phase Action budget)
    (event : RawRecord Phase Action)
    (hterminal : ¬ history.Terminal) :
    decodeCoupling initial actuator (history.record event) =
      actuator (decodeCoupling initial actuator history)
        event.action event.before event.after := by
  rw [decodeCoupling, records_record_of_not_terminal history event hterminal,
    List.foldl_concat]
  rfl

/-- An identity actuator leaves every decoded history at its initial coupling,
including arbitrary raw histories. -/
theorem decodeCoupling_eq_initial_of_actuator_identity
    (initial : Coupling)
    (actuator : Coupling → Action → Phase → Phase → Coupling)
    (history : ExactHistory Phase Action budget)
    (hidentity : ∀ coupling action before after,
      actuator coupling action before after = coupling) :
    decodeCoupling initial actuator history = initial := by
  unfold decodeCoupling
  induction history.records generalizing initial with
  | nil => rfl
  | cons event tail ih =>
      simp only [List.foldl_cons]
      rw [hidentity]
      exact ih initial

theorem record_of_terminal
    (history : ExactHistory Phase Action budget)
    (event : RawRecord Phase Action)
    (hterminal : history.Terminal) :
    history.record event = history := by
  have hnot : ¬ history.1.1 < budget := by
    rw [show history.1.1 = budget from hterminal]
    exact Nat.lt_irrefl budget
  simp [record, hnot]

/-- With zero raw-record capacity, the unique exact count is terminal. -/
theorem terminal_budget_zero
    (history : ExactHistory Phase Action 0) : history.Terminal := by
  unfold Terminal
  exact Nat.le_zero.mp (count_le_budget history)

end ExactHistory

/-- The current phase remains separate from raw record history, so a phase
move can occur without appending a record. -/
structure JointState (Phase Action : Type*) (budget : ℕ) where
  history : ExactHistory Phase Action budget
  phase : Phase
deriving DecidableEq, Fintype

/-! ## Horizon-independent primitive law and total controlled rows -/

variable {Phase Action Coupling : Type*}
variable [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
variable [Fintype Action] [DecidableEq Action]

/-- Primitive data independent of the finite record budget.  Restricting the
policy to decoded coupling and current phase makes the same policy meaningful
for every budget without inspecting the capacity or dependent representation. -/
structure Law (Phase Action Coupling : Type*)
    [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] where
  initialCoupling : Coupling
  actuator : Coupling → Action → Phase → Phase → Coupling
  phaseRates : Coupling → ReversibleSparseMarkovRates Phase
  policy : Coupling → Phase → Action
  admissible : Coupling → Action → Phase → Phase → Prop

/-- Coupling decoded solely from the finite raw record history. -/
def preCoupling {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) : Coupling :=
  state.history.decodeCoupling law.initialCoupling law.actuator

/-- Budget-independent prospective action evaluated on the decoded pre-state. -/
def policyAt {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) : Action :=
  law.policy (preCoupling law state) state.phase

/-- A globally identity actuator makes the decoded coupling equal to the
primitive initial coupling on every raw state, including states reached by an
accepted advancing branch. -/
theorem preCoupling_eq_initial_of_actuator_identity {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (hidentity : ∀ coupling action before after,
      law.actuator coupling action before after = coupling)
    (state : JointState Phase Action budget) :
    preCoupling law state = law.initialCoupling :=
  ExactHistory.decodeCoupling_eq_initial_of_actuator_identity
    law.initialCoupling law.actuator state.history hidentity

/-- Frozen-pre-field uniformized phase kernel. -/
noncomputable def phaseKernel {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) : ReversibleSparseMarkovKernel Phase :=
  let rates := law.phaseRates (preCoupling law state)
  (TwoActualJumpAdaptiveProcess.finiteExitSumClock rates).kernel rates

/-- Genuine normalized phase PMF at one decoded pre-state. -/
noncomputable def phaseRow {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) : PMF Phase :=
  TwoActualJumpAdaptiveProcess.kernelRowPMF (phaseKernel law state) state.phase

@[simp]
theorem phaseRow_apply {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) (next : Phase) :
    phaseRow law state next =
      ENNReal.ofReal ((phaseKernel law state).transition state.phase next) := rfl

theorem phaseRow_apply_of_ne {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) (next : Phase)
    (hne : state.phase ≠ next) :
    phaseRow law state next =
      ENNReal.ofReal
        ((law.phaseRates (preCoupling law state)).rate state.phase next /
          (TwoActualJumpAdaptiveProcess.finiteExitSumClock
            (law.phaseRates (preCoupling law state))).frequency) := by
  rw [phaseRow_apply]
  unfold phaseKernel
  rw [(TwoActualJumpAdaptiveProcess.finiteExitSumClock
    (law.phaseRates (preCoupling law state))).transition_of_ne _ hne]

/-- Deterministic lift of a sampled phase outcome.  Full budget and phase
self-loops stop before the write gate; admissible selected nonself outcomes add
exactly one record; every other nonself outcome is phase-only. -/
noncomputable def advance {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase) :
    JointState Phase Action budget := by
  classical
  exact if state.history.Terminal then state
    else if next = state.phase then state
    else if action = policyAt law state ∧
        law.admissible (preCoupling law state) action state.phase next then
      { history := state.history.record
          { action := action, before := state.phase, after := next }
        phase := next }
    else
      { history := state.history, phase := next }

/-- Every action and raw state has a normalized controlled row. -/
noncomputable def controlledRow {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    PMF (JointState Phase Action budget) := by
  classical
  exact if state.history.Terminal then PMF.pure state
    else (phaseRow law state).map (advance law action state)

/-- Closing the controlled row with the prospective policy gives a homogeneous
row on one fixed-budget joint carrier. -/
noncomputable def policyRow {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) :
    PMF (JointState Phase Action budget) :=
  controlledRow law (policyAt law state) state

theorem controlledRow_normalized {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    (∑' next, controlledRow law action state next) = 1 :=
  PMF.tsum_coe (controlledRow law action state)

theorem policyRow_normalized {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) :
    (∑' next, policyRow law state next) = 1 :=
  PMF.tsum_coe (policyRow law state)

/-! ## Fail-closed branch theorems -/

@[simp]
theorem advance_self {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    advance law action state state.phase = state := by
  classical
  simp [advance]

theorem advance_phase_of_not_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) :
    (advance law action state next).phase = next := by
  classical
  by_cases hself : next = state.phase
  · simp [advance, hterminal, hself]
  · by_cases hpolicy : action = policyAt law state
    · subst action
      by_cases hadmissible : law.admissible
          (preCoupling law state) (policyAt law state) state.phase next
      · simp [advance, hterminal, hself, hadmissible]
      · simp [advance, hterminal, hself, hadmissible]
    · simp [advance, hterminal, hself, hpolicy]

theorem advance_injective_of_not_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget)
    (hterminal : ¬ state.history.Terminal) :
    Function.Injective (advance law action state) := by
  intro first second heq
  have hphase := congrArg JointState.phase heq
  simpa [advance_phase_of_not_terminal law action state first hterminal,
    advance_phase_of_not_terminal law action state second hterminal] using hphase

theorem advance_of_actual {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = policyAt law state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    advance law action state next =
      { history := state.history.record
          { action := action, before := state.phase, after := next }
        phase := next } := by
  classical
  subst action
  simp [advance, hterminal, hself, hadmissible]

theorem preCoupling_advance_of_actual {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = policyAt law state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    preCoupling law (advance law action state next) =
      law.actuator (preCoupling law state) action state.phase next := by
  rw [advance_of_actual law action state next hterminal hself hpolicy hadmissible]
  exact ExactHistory.decodeCoupling_record_of_not_terminal law.initialCoupling
    law.actuator state.history
      { action := action, before := state.phase, after := next } hterminal

/-- Under an identity actuator, even an accepted advancing branch leaves the
decoded coupling invariant. -/
theorem preCoupling_advance_of_actual_of_actuator_identity {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (hidentity : ∀ coupling action before after,
      law.actuator coupling action before after = coupling)
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = policyAt law state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [preCoupling_advance_of_actual law action state next hterminal hself
    hpolicy hadmissible, hidentity]

/-- Total identity-actuator control: for every raw state, action, and sampled
phase, the lifted successor has exactly the same decoded coupling. -/
theorem preCoupling_advance_of_actuator_identity {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (hidentity : ∀ coupling action before after,
      law.actuator coupling action before after = coupling)
    (action : Action) (state : JointState Phase Action budget) (next : Phase) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [preCoupling_eq_initial_of_actuator_identity law hidentity,
    preCoupling_eq_initial_of_actuator_identity law hidentity]

theorem advance_of_offPolicy {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ policyAt law state) :
    advance law action state next = { history := state.history, phase := next } := by
  classical
  simp [advance, hterminal, hself, hpolicy]

theorem advance_of_inadmissible {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    advance law action state next = { history := state.history, phase := next } := by
  classical
  simp [advance, hterminal, hself, hadmissible]

theorem preCoupling_advance_self {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    preCoupling law (advance law action state state.phase) = preCoupling law state := by
  rw [advance_self]

theorem preCoupling_advance_of_offPolicy {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ policyAt law state) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [advance_of_offPolicy law action state next hterminal hself hpolicy]
  rfl

theorem preCoupling_advance_of_inadmissible {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [advance_of_inadmissible law action state next hterminal hself hadmissible]
  rfl

theorem controlledRow_apply_advance_of_not_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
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
      exact hother ((advance_injective_of_not_terminal
        law action state hterminal) heq).symm
    simp [hne]

theorem controlledRow_self_exact {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget)
    (hterminal : ¬ state.history.Terminal) :
    controlledRow law action state state = phaseRow law state state.phase := by
  simpa using controlledRow_apply_advance_of_not_terminal
    law action state state.phase hterminal

theorem phaseRow_self_positive {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) :
    0 < phaseRow law state state.phase := by
  rw [phaseRow_apply]
  apply ENNReal.ofReal_pos.mpr
  unfold phaseKernel
  exact (TwoActualJumpAdaptiveProcess.finiteExitSumClock
      (law.phaseRates (preCoupling law state))).transition_self_positive
    (law.phaseRates (preCoupling law state)) state.phase

theorem controlledRow_self_positive {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget)
    (hterminal : ¬ state.history.Terminal) :
    0 < controlledRow law action state state := by
  rw [controlledRow_self_exact law action state hterminal]
  exact phaseRow_self_positive law state

theorem controlledRow_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget)
    (hterminal : state.history.Terminal) :
    controlledRow law action state = PMF.pure state := by
  classical
  simp [controlledRow, hterminal]

theorem policyRow_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget)
    (hterminal : state.history.Terminal) :
    policyRow law state = PMF.pure state :=
  controlledRow_terminal law (policyAt law state) state hterminal

@[simp]
theorem policyRow_terminal_self {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget)
    (hterminal : state.history.Terminal) :
    policyRow law state state = 1 := by
  rw [policyRow_terminal law state hterminal]
  simp

/-- A positive-probability successor of a terminal state is that state. -/
theorem eq_of_policyRow_pos_of_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state next : JointState Phase Action budget)
    (hterminal : state.history.Terminal)
    (hpositive : 0 < policyRow law state next) :
    next = state := by
  rw [policyRow_terminal law state hterminal] at hpositive
  by_contra hne
  simp [PMF.pure_apply, hne] at hpositive

theorem advance_of_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : state.history.Terminal) :
    advance law action state next = state := by
  classical
  simp [advance, hterminal]

theorem controlledRow_eq_phaseRow_map_of_not_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget)
    (hterminal : ¬ state.history.Terminal) :
    controlledRow law action state =
      (phaseRow law state).map (advance law action state) := by
  classical
  simp [controlledRow, hterminal]

theorem policyRow_eq_phaseRow_map_of_not_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget)
    (hterminal : ¬ state.history.Terminal) :
    policyRow law state =
      (phaseRow law state).map (advance law (policyAt law state) state) := by
  exact controlledRow_eq_phaseRow_map_of_not_terminal
    law (policyAt law state) state hterminal

theorem history_advance_self {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    (advance law action state state.phase).history = state.history := by
  rw [advance_self]

theorem count_advance_self {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) :
    (advance law action state state.phase).history.count = state.history.count := by
  rw [advance_self]

theorem history_advance_of_actual {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = policyAt law state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    (advance law action state next).history =
      state.history.record
        { action := action, before := state.phase, after := next } := by
  rw [advance_of_actual law action state next hterminal hself hpolicy hadmissible]

theorem count_advance_of_actual {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action = policyAt law state)
    (hadmissible : law.admissible (preCoupling law state) action state.phase next) :
    (advance law action state next).history.count = state.history.count + 1 := by
  rw [history_advance_of_actual law action state next hterminal hself hpolicy hadmissible]
  exact ExactHistory.count_record_of_not_terminal state.history
    { action := action, before := state.phase, after := next } hterminal

theorem history_advance_of_offPolicy {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ policyAt law state) :
    (advance law action state next).history = state.history := by
  rw [advance_of_offPolicy law action state next hterminal hself hpolicy]

theorem count_advance_of_offPolicy {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ policyAt law state) :
    (advance law action state next).history.count = state.history.count := by
  rw [history_advance_of_offPolicy law action state next hterminal hself hpolicy]

theorem history_advance_of_inadmissible {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    (advance law action state next).history = state.history := by
  rw [advance_of_inadmissible law action state next hterminal hself hadmissible]

theorem count_advance_of_inadmissible {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next) :
    (advance law action state next).history.count = state.history.count := by
  rw [history_advance_of_inadmissible law action state next hterminal hself hadmissible]

theorem history_advance_of_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : state.history.Terminal) :
    (advance law action state next).history = state.history := by
  rw [advance_of_terminal law action state next hterminal]

theorem preCoupling_advance_of_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : state.history.Terminal) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  rw [advance_of_terminal law action state next hterminal]

theorem controlledRow_advance_mass_exact {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase) :
    controlledRow law action state (advance law action state next) =
      ENNReal.ofReal
        ((law.phaseRates (preCoupling law state)).rate state.phase next /
          (TwoActualJumpAdaptiveProcess.finiteExitSumClock
            (law.phaseRates (preCoupling law state))).frequency) := by
  rw [controlledRow_apply_advance_of_not_terminal law action state next hterminal,
    phaseRow_apply_of_ne law state next hself.symm]

theorem controlledRow_advance_mass_positive {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hrate : 0 < (law.phaseRates (preCoupling law state)).rate state.phase next) :
    0 < controlledRow law action state (advance law action state next) := by
  rw [controlledRow_advance_mass_exact law action state next hterminal hself]
  apply ENNReal.ofReal_pos.mpr
  exact div_pos hrate
    ((TwoActualJumpAdaptiveProcess.finiteExitSumClock
      (law.phaseRates (preCoupling law state))).frequency_positive _)

/-- A zero frozen-pre-field phase rate gives exactly zero mass to its lifted
nonself successor. -/
theorem controlledRow_advance_mass_zero {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hrate : (law.phaseRates (preCoupling law state)).rate state.phase next = 0) :
    controlledRow law action state (advance law action state next) = 0 := by
  rw [controlledRow_advance_mass_exact law action state next hterminal hself,
    hrate]
  simp

/-- A positive off-policy phase rate yields positive mass on the phase-only
successor; no raw record is silently appended. -/
theorem controlledRow_phaseOnly_positive_of_offPolicy {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hpolicy : action ≠ policyAt law state)
    (hrate : 0 < (law.phaseRates (preCoupling law state)).rate state.phase next) :
    0 < controlledRow law action state
      { history := state.history, phase := next } := by
  rw [← advance_of_offPolicy law action state next hterminal hself hpolicy]
  exact controlledRow_advance_mass_positive law action state next
    hterminal hself hrate

/-- A positive inadmissible phase rate also yields positive mass on the
phase-only successor. -/
theorem controlledRow_phaseOnly_positive_of_inadmissible {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hadmissible : ¬ law.admissible
      (preCoupling law state) action state.phase next)
    (hrate : 0 < (law.phaseRates (preCoupling law state)).rate state.phase next) :
    0 < controlledRow law action state
      { history := state.history, phase := next } := by
  rw [← advance_of_inadmissible law action state next hterminal hself hadmissible]
  exact controlledRow_advance_mass_positive law action state next
    hterminal hself hrate

theorem policyRow_advance_mass_exact {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase) :
    policyRow law state (advance law (policyAt law state) state next) =
      ENNReal.ofReal
        ((law.phaseRates (preCoupling law state)).rate state.phase next /
          (TwoActualJumpAdaptiveProcess.finiteExitSumClock
            (law.phaseRates (preCoupling law state))).frequency) :=
  controlledRow_advance_mass_exact law (policyAt law state) state next hterminal hself

theorem policyRow_advance_mass_positive {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hrate : 0 < (law.phaseRates (preCoupling law state)).rate state.phase next) :
    0 < policyRow law state (advance law (policyAt law state) state next) :=
  controlledRow_advance_mass_positive law (policyAt law state) state next
    hterminal hself hrate

theorem policyRow_advance_mass_zero {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget) (next : Phase)
    (hterminal : ¬ state.history.Terminal) (hself : next ≠ state.phase)
    (hrate : (law.phaseRates (preCoupling law state)).rate state.phase next = 0) :
    policyRow law state (advance law (policyAt law state) state next) = 0 :=
  controlledRow_advance_mass_zero law (policyAt law state) state next
    hterminal hself hrate

/-- If admissibility is globally false, every outcome preserves raw history. -/
theorem advance_history_of_admissible_false {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (hfalse : ∀ coupling action before after,
      ¬ law.admissible coupling action before after)
    (action : Action) (state : JointState Phase Action budget) (next : Phase) :
    (advance law action state next).history = state.history := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal law action state next hterminal]
  · by_cases hself : next = state.phase
    · subst next
      rw [advance_self]
    · exact history_advance_of_inadmissible law action state next hterminal hself
        (hfalse (preCoupling law state) action state.phase next)

theorem preCoupling_advance_of_admissible_false {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (hfalse : ∀ coupling action before after,
      ¬ law.admissible coupling action before after)
    (action : Action) (state : JointState Phase Action budget) (next : Phase) :
    preCoupling law (advance law action state next) = preCoupling law state := by
  unfold preCoupling
  rw [advance_history_of_admissible_false law hfalse action state next]

theorem controlledRow_budget_zero
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (action : Action) (state : JointState Phase Action 0) :
    controlledRow law action state = PMF.pure state :=
  controlledRow_terminal law action state
    (ExactHistory.terminal_budget_zero state.history)

theorem policyRow_budget_zero
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action 0) :
    policyRow law state = PMF.pure state :=
  policyRow_terminal law state (ExactHistory.terminal_budget_zero state.history)

/-! ## Arbitrary clock-step path PMF -/

/-- Append one state to a finite path. -/
def snocPath {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    FinitePath State (steps + 1) :=
  Fin.lastCases next path

/-- Last state in a finite path. -/
def terminalState {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) : State :=
  path (Fin.last steps)

/-- Delete the final state from a nonempty-transition path. -/
def dropLastPath {State : Type*} {steps : ℕ}
    (path : FinitePath State (steps + 1)) : FinitePath State steps :=
  fun i ↦ path i.castSucc

/-- Restrict a finite path to any shorter transition horizon. -/
def finitePathPrefix {State : Type*} {short long : ℕ} (h : short ≤ long)
    (path : FinitePath State long) : FinitePath State short :=
  fun i ↦ path ⟨i.1, lt_of_lt_of_le i.2 (Nat.succ_le_succ h)⟩

/-- Constant path at one state. -/
def constantPath {State : Type*} (state : State) (steps : ℕ) :
    FinitePath State steps :=
  fun _ ↦ state

@[simp]
theorem snocPath_castSucc {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) (next : State) (i : Fin (steps + 1)) :
    snocPath path next i.castSucc = path i := by
  simp [snocPath]

@[simp]
theorem snocPath_last {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    snocPath path next (Fin.last (steps + 1)) = next := by
  simp [snocPath]

@[simp]
theorem terminalState_snocPath {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    terminalState (snocPath path next) = next := by
  simp [terminalState]

@[simp]
theorem dropLastPath_snocPath {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    dropLastPath (snocPath path next) = path := by
  funext i
  simp [dropLastPath]

@[simp]
theorem finitePathPrefix_rfl {State : Type*} {steps : ℕ}
    (path : FinitePath State steps) :
    finitePathPrefix (le_refl steps) path = path := by
  funext i
  rfl

theorem finitePathPrefix_succ {State : Type*} {short long : ℕ}
    (h : short ≤ long) (path : FinitePath State (long + 1)) :
    finitePathPrefix (Nat.le.step h) path =
      finitePathPrefix h (dropLastPath path) := by
  funext i
  rfl

theorem snocPath_dropLastPath_terminalState {State : Type*} {steps : ℕ}
    (path : FinitePath State (steps + 1)) :
    snocPath (dropLastPath path) (terminalState path) = path := by
  funext i
  refine Fin.lastCases ?_ (fun j ↦ ?_) i
  · simp [snocPath, terminalState]
  · simp [snocPath, dropLastPath]

@[simp]
theorem snocPath_constantPath {State : Type*} (state : State) (steps : ℕ) :
    snocPath (constantPath state steps) state = constantPath state (steps + 1) := by
  funext i
  refine Fin.lastCases ?_ (fun j ↦ ?_) i <;> simp [constantPath, snocPath]

theorem snocPath_prefix_injective {State : Type*} {steps : ℕ}
    {first second : FinitePath State steps} {firstNext secondNext : State}
    (heq : snocPath first firstNext = snocPath second secondNext) :
    first = second := by
  funext i
  have hpoint := congrFun heq i.castSucc
  simpa using hpoint

theorem snocPath_next_injective {State : Type*} {steps : ℕ}
    {path : FinitePath State steps} {first second : State}
    (heq : snocPath path first = snocPath path second) :
    first = second := by
  have hpoint := congrFun heq (Fin.last (steps + 1))
  simpa using hpoint

/-- Normalized law of `steps` successive samples from an arbitrary normalized
state-dependent row.  Normalization is inherited from PMF bind/map at every
recursive step. -/
noncomputable def finitePathPMF {State : Type*}
    (row : State → PMF State) (initial : State) :
    (steps : ℕ) → PMF (FinitePath State steps)
  | 0 => PMF.pure (fun _ ↦ initial)
  | steps + 1 =>
      (finitePathPMF row initial steps).bind fun path ↦
        (row (terminalState path)).map (snocPath path)

theorem finitePathPMF_snoc_apply {State : Type*}
    (row : State → PMF State) (initial : State) {steps : ℕ}
    (path : FinitePath State steps) (next : State) :
    finitePathPMF row initial (steps + 1) (snocPath path next) =
      finitePathPMF row initial steps path * row (terminalState path) next := by
  classical
  rw [finitePathPMF, PMF.bind_apply]
  rw [tsum_eq_single path]
  · rw [PMF.map_apply]
    rw [tsum_eq_single next]
    · simp
    · intro other hother
      have hne : snocPath path next ≠ snocPath path other := by
        intro heq
        exact hother (snocPath_next_injective heq).symm
      simp [hne]
  · intro other hother
    have hne (candidate : State) :
        snocPath other candidate ≠ snocPath path next := by
      intro heq
      exact hother (snocPath_prefix_injective heq)
    have hmap :
        (row (terminalState other)).map (snocPath other)
            (snocPath path next) = 0 := by
      rw [PMF.map_apply]
      apply ENNReal.tsum_eq_zero.mpr
      intro candidate
      rw [if_neg (Ne.symm (hne candidate))]
    rw [hmap]
    simp

/-- The recursively constructed path law is normalized at every clock-step
horizon without an external finite-sum proof. -/
theorem finitePathPMF_normalized {State : Type*}
    (row : State → PMF State) (initial : State) (steps : ℕ) :
    (∑' path, finitePathPMF row initial steps path) = 1 :=
  PMF.tsum_coe (finitePathPMF row initial steps)

/-- Forgetting the last sampled state recovers the preceding recursive path
law exactly. -/
theorem finitePathPMF_map_dropLastPath {State : Type*}
    (row : State → PMF State) (initial : State) (steps : ℕ) :
    (finitePathPMF row initial (steps + 1)).map dropLastPath =
      finitePathPMF row initial steps := by
  rw [finitePathPMF, PMF.map_bind]
  conv_rhs => rw [← PMF.bind_pure (finitePathPMF row initial steps)]
  apply congrArg (PMF.bind (finitePathPMF row initial steps))
  funext path
  rw [PMF.map_comp]
  have hcomp : dropLastPath ∘ snocPath path =
      Function.const State path := by
    funext next
    exact dropLastPath_snocPath path next
  rw [hcomp, PMF.map_const]

/-- Projective consistency of the independently recursive path PMFs for every
pair of finite clock-step horizons. -/
theorem finitePathPMF_map_prefix {State : Type*}
    (row : State → PMF State) (initial : State) {short long : ℕ}
    (h : short ≤ long) :
    (finitePathPMF row initial long).map (finitePathPrefix h) =
      finitePathPMF row initial short := by
  induction long, h using Nat.le_induction with
  | base =>
      have hidentity : finitePathPrefix (le_refl short) =
          (id : FinitePath State short → FinitePath State short) := by
        funext path
        exact finitePathPrefix_rfl path
      rw [hidentity, PMF.map_id]
  | succ long h ih =>
      have hfactor :
          finitePathPrefix (State := State) (Nat.le.step h) =
            finitePathPrefix (State := State) h ∘
              dropLastPath (State := State) := by
        funext path
        exact finitePathPrefix_succ h path
      rw [hfactor, ← PMF.map_comp,
        finitePathPMF_map_dropLastPath row initial long, ih]

/-- An absorbing row generates only the constant finite path from that state. -/
theorem finitePathPMF_eq_pure_constantPath_of_absorbing {State : Type*}
    (row : State → PMF State) (state : State)
    (habsorbing : row state = PMF.pure state) :
    ∀ steps, finitePathPMF row state steps = PMF.pure (constantPath state steps) := by
  intro steps
  induction steps with
  | zero => rfl
  | succ steps ih =>
      rw [finitePathPMF, ih, PMF.pure_bind]
      change (row state).map (snocPath (constantPath state steps)) = _
      rw [habsorbing, PMF.pure_map]
      congr 1
      exact snocPath_constantPath state steps

/-- Fixed-budget adaptive specialization of the arbitrary row recursion. -/
noncomputable def adaptiveFinitePathPMF {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) (steps : ℕ) :
    PMF (FinitePath (JointState Phase Action budget) steps) :=
  finitePathPMF (policyRow law) initial steps

theorem adaptiveFinitePathPMF_snoc_apply {budget steps : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget)
    (path : FinitePath (JointState Phase Action budget) steps)
    (next : JointState Phase Action budget) :
    adaptiveFinitePathPMF law initial (steps + 1) (snocPath path next) =
      adaptiveFinitePathPMF law initial steps path *
        policyRow law (terminalState path) next :=
  finitePathPMF_snoc_apply (policyRow law) initial path next

theorem adaptiveFinitePathPMF_normalized {budget steps : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) :
    (∑' path, adaptiveFinitePathPMF law initial steps path) = 1 :=
  finitePathPMF_normalized (policyRow law) initial steps

theorem adaptiveFinitePathPMF_map_prefix {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) {short long : ℕ}
    (h : short ≤ long) :
    (adaptiveFinitePathPMF law initial long).map (finitePathPrefix h) =
      adaptiveFinitePathPMF law initial short :=
  finitePathPMF_map_prefix (policyRow law) initial h

/-- Once started at a full-budget state, every finite policy path is the point
mass on the constant absorbing path. -/
theorem adaptiveFinitePathPMF_terminal {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (state : JointState Phase Action budget)
    (hterminal : state.history.Terminal) :
    ∀ steps, adaptiveFinitePathPMF law state steps =
      PMF.pure (constantPath state steps) := by
  exact finitePathPMF_eq_pure_constantPath_of_absorbing
    (policyRow law) state (policyRow_terminal law state hterminal)

/-- Any positive-mass finite path is constant from its first terminal state
onward.  Thus absorption is a support theorem, not merely a statement about
paths initialized at the boundary. -/
theorem adaptiveFinitePathPMF_positive_terminal_tail {budget steps : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget)
    (path : FinitePath (JointState Phase Action budget) steps)
    (hpositive : 0 < adaptiveFinitePathPMF law initial steps path)
    (i j : Fin (steps + 1)) (hij : i ≤ j)
    (hterminal : (path i).history.Terminal) :
    path j = path i := by
  induction steps with
  | zero =>
      have hi : i = 0 := Fin.eq_zero i
      have hj : j = 0 := Fin.eq_zero j
      simp [hi, hj]
  | succ steps ih =>
      let priorPath : FinitePath (JointState Phase Action budget) steps :=
        dropLastPath path
      let next : JointState Phase Action budget := terminalState path
      have hrecompose : snocPath priorPath next = path := by
        exact snocPath_dropLastPath_terminalState path
      have hproduct :
          0 < adaptiveFinitePathPMF law initial steps priorPath *
            policyRow law (terminalState priorPath) next := by
        rw [← adaptiveFinitePathPMF_snoc_apply law initial priorPath next,
          hrecompose]
        exact hpositive
      have hprefix : 0 < adaptiveFinitePathPMF law initial steps priorPath :=
        (ENNReal.mul_pos_iff.mp hproduct).1
      have hnext : 0 < policyRow law (terminalState priorPath) next :=
        (ENNReal.mul_pos_iff.mp hproduct).2
      by_cases hjlastVal : j.1 = steps + 1
      · have hjlast : j = Fin.last (steps + 1) := by
          apply Fin.ext
          simpa [Fin.last] using hjlastVal
        by_cases hilastVal : i.1 = steps + 1
        · have hilast : i = Fin.last (steps + 1) := by
            apply Fin.ext
            simpa [Fin.last] using hilastVal
          simp [hjlast, hilast]
        · have hiLt : i.1 < steps + 1 := by omega
          let iPrefix : Fin (steps + 1) := ⟨i.1, hiLt⟩
          have hiCast : iPrefix.castSucc = i := by
            apply Fin.ext
            rfl
          have hterminalPrefix : (priorPath iPrefix).history.Terminal := by
            simpa [priorPath, dropLastPath, hiCast] using hterminal
          have htail := ih priorPath hprefix iPrefix (Fin.last steps)
            (Fin.le_last iPrefix) hterminalPrefix
          have hterminalLast : (terminalState priorPath).history.Terminal := by
            change (priorPath (Fin.last steps)).history.Terminal
            rw [htail]
            exact hterminalPrefix
          have hnextEq : next = terminalState priorPath :=
            eq_of_policyRow_pos_of_terminal law (terminalState priorPath) next
              hterminalLast hnext
          calc
            path j = next := by rw [hjlast]; rfl
            _ = terminalState priorPath := hnextEq
            _ = priorPath (Fin.last steps) := rfl
            _ = priorPath iPrefix := htail
            _ = path i := by rw [← hiCast]; rfl
      · have hjLt : j.1 < steps + 1 := by omega
        let jPrefix : Fin (steps + 1) := ⟨j.1, hjLt⟩
        have hjCast : jPrefix.castSucc = j := by
          apply Fin.ext
          rfl
        have hiLt : i.1 < steps + 1 := lt_of_le_of_lt hij hjLt
        let iPrefix : Fin (steps + 1) := ⟨i.1, hiLt⟩
        have hiCast : iPrefix.castSucc = i := by
          apply Fin.ext
          rfl
        have hterminalPrefix : (priorPath iPrefix).history.Terminal := by
          simpa [priorPath, dropLastPath, hiCast] using hterminal
        have hprefixOrder : iPrefix ≤ jPrefix := hij
        have htail := ih priorPath hprefix iPrefix jPrefix hprefixOrder
          hterminalPrefix
        calc
          path j = priorPath jPrefix := by rw [← hjCast]; rfl
          _ = priorPath iPrefix := htail
          _ = path i := by rw [← hiCast]; rfl

/-! ## One fixed-budget Ionescu--Tulcea trajectory -/

instance jointStateMeasurableSpace (budget : ℕ) :
    MeasurableSpace (JointState Phase Action budget) := ⊤

instance jointStateMeasurableSingletonClass (budget : ℕ) :
    MeasurableSingletonClass (JointState Phase Action budget) := by
  infer_instance

/-- Policy PMF row promoted to a Mathlib Markov kernel on one fixed finite
carrier. -/
noncomputable def policyMeasureKernel {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling)) :
    Kernel (JointState Phase Action budget) (JointState Phase Action budget) :=
  Kernel.ofFunOfCountable fun state ↦ (policyRow law state).toMeasure

instance policyMeasureKernel_isMarkov {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling)) :
    IsMarkovKernel (policyMeasureKernel (budget := budget) law) := by
  constructor
  intro state
  change IsProbabilityMeasure ((policyRow law state).toMeasure)
  infer_instance

/-- At time `n`, the last observed joint state selects the next policy row. -/
noncomputable def prefixPolicyKernel {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (n : ℕ) :
    Kernel ((i : Finset.Iic n) → JointState Phase Action budget)
      (JointState Phase Action budget) :=
  (policyMeasureKernel (budget := budget) law).comap
    (fun history ↦ history ⟨n, Finset.mem_Iic.mpr le_rfl⟩) (by fun_prop)

instance prefixPolicyKernel_isMarkov {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (n : ℕ) : IsMarkovKernel
      (prefixPolicyKernel (budget := budget) law n) := by
  unfold prefixPolicyKernel
  infer_instance

@[simp]
theorem prefixPolicyKernel_apply {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (n : ℕ)
    (history : (i : Finset.Iic n) → JointState Phase Action budget) :
    prefixPolicyKernel (budget := budget) law n history =
      (policyRow law (history ⟨n, Finset.mem_Iic.mpr le_rfl⟩)).toMeasure := rfl

/-- Ionescu--Tulcea law of the infinite discrete skeleton for one fixed record
budget.  Once the budget fills, the already-proved policy row is absorbing. -/
noncomputable def trajectoryMeasure {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) :
    Measure (ℕ → JointState Phase Action budget) :=
  Kernel.trajMeasure (PMF.pure initial).toMeasure
    (fun n ↦ prefixPolicyKernel (budget := budget) law n)

instance trajectoryMeasure_isProbabilityMeasure {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) :
    IsProbabilityMeasure (trajectoryMeasure law initial) := by
  unfold trajectoryMeasure
  infer_instance

/-- Exact finite-prefix/next-state factorization supplied by Ionescu--Tulcea. -/
theorem trajectory_prefix_next_factorization {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) (n : ℕ) :
    (trajectoryMeasure law initial).map (Preorder.frestrictLe n) ⊗ₘ
        prefixPolicyKernel (budget := budget) law n =
      (trajectoryMeasure law initial).map
        (fun path ↦ (Preorder.frestrictLe n path, path (n + 1))) := by
  simpa [trajectoryMeasure] using
    (Kernel.map_frestrictLe_trajMeasure_compProd_eq_map_trajMeasure
      (X := fun _ ↦ JointState Phase Action budget)
      (μ₀ := (PMF.pure initial).toMeasure)
      (κ := fun n ↦ prefixPolicyKernel (budget := budget) law n) (a := n))

/-- Restrict an infinite fixed-budget skeleton to `steps + 1` states. -/
def finiteSkeletonPrefix {budget : ℕ} (steps : ℕ)
    (skeleton : ℕ → JointState Phase Action budget) :
    FinitePath (JointState Phase Action budget) steps :=
  fun i ↦ skeleton i

omit [Fintype Phase] [Nonempty Phase] [DecidableEq Phase]
    [Fintype Action] [DecidableEq Action] in
theorem measurable_finiteSkeletonPrefix {budget : ℕ} (steps : ℕ) :
    Measurable (finiteSkeletonPrefix
      (Phase := Phase) (Action := Action) (budget := budget) steps) := by
  apply measurable_pi_lambda
  intro i
  simpa [finiteSkeletonPrefix] using
    (measurable_pi_apply (i : ℕ) :
      Measurable (fun skeleton : ℕ → JointState Phase Action budget ↦ skeleton (i : ℕ)))

/-- The zero-coordinate marginal is literally the supplied point-mass initial
law. -/
theorem trajectoryMeasure_map_zero {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) :
    Measure.map
        (fun skeleton : ℕ → JointState Phase Action budget ↦ skeleton 0)
        (trajectoryMeasure law initial) =
      (PMF.pure initial).toMeasure := by
  let transition := fun n ↦ prefixPolicyKernel (budget := budget) law n
  let initialMeasure : Measure (JointState Phase Action budget) :=
    (PMF.pure initial).toMeasure
  let zeroEquiv :
      ((i : Finset.Iic 0) → JointState Phase Action budget) ≃ᵐ
        JointState Phase Action budget :=
    MeasurableEquiv.piUnique _
  have hzero_meas : Measurable (zeroEquiv :
      ((i : Finset.Iic 0) → JointState Phase Action budget) →
        JointState Phase Action budget) :=
    zeroEquiv.measurable
  let zeroKernel : Kernel
      ((i : Finset.Iic 0) → JointState Phase Action budget)
      (JointState Phase Action budget) :=
    Kernel.deterministic (zeroEquiv :
      ((i : Finset.Iic 0) → JointState Phase Action budget) →
        JointState Phase Action budget) hzero_meas
  have hkernel :
      (Kernel.traj transition 0).map
          (fun skeleton : ℕ → JointState Phase Action budget ↦ skeleton 0) =
        zeroKernel := by
    have heval :
        (fun skeleton : ℕ → JointState Phase Action budget ↦ skeleton 0) =
          zeroEquiv ∘ Preorder.frestrictLe 0 := by
      funext skeleton
      rfl
    rw [heval, Kernel.map_comp_right _ (by fun_prop) hzero_meas,
      Kernel.traj_map_frestrictLe_of_le
        (X := fun _ : ℕ ↦ JointState Phase Action budget)
        (κ := transition) le_rfl,
      Kernel.deterministic_map]
    all_goals first | rfl | exact hzero_meas
  unfold trajectoryMeasure Kernel.trajMeasure
  rw [Measure.map_comp _ _ (measurable_pi_apply 0), hkernel]
  unfold zeroKernel
  rw [Measure.deterministic_comp_eq_map]
  exact zeroEquiv.map_map_symm

/-- Measurable reindexing from Mathlib's `Iic` prefix convention to the finite
path convention used by the recursive PMF. -/
def iicFinitePathEquiv {budget : ℕ} (steps : ℕ) :
    ((i : Finset.Iic steps) → JointState Phase Action budget) ≃ᵐ
      FinitePath (JointState Phase Action budget) steps where
  toFun history i := history
    ⟨i, Finset.mem_Iic.mpr (Nat.le_of_lt_succ i.isLt)⟩
  invFun path i := path
    ⟨i, Nat.lt_succ_of_le (Finset.mem_Iic.mp i.property)⟩
  left_inv history := by
    funext i
    rfl
  right_inv path := by
    funext i
    rfl
  measurable_toFun := by
    fun_prop
  measurable_invFun := by
    fun_prop

omit [Nonempty Phase] [DecidableEq Phase] [DecidableEq Action] in
@[simp]
theorem iicFinitePathEquiv_restrict {budget : ℕ} (steps : ℕ)
    (skeleton : ℕ → JointState Phase Action budget) :
    iicFinitePathEquiv (Phase := Phase) (Action := Action)
        (budget := budget) steps (Preorder.frestrictLe steps skeleton) =
      finiteSkeletonPrefix steps skeleton := by
  rfl

/-- Singleton form of the exact finite-shadow theorem.  The proof is an
induction over the independent bind/map recursion, with no closed-form path
weight smuggled in. -/
theorem trajectoryMeasure_finiteSkeletonPrefix_singleton {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) :
    ∀ (steps : ℕ)
      (path : FinitePath (JointState Phase Action budget) steps),
      trajectoryMeasure law initial
          {skeleton | finiteSkeletonPrefix steps skeleton = path} =
        adaptiveFinitePathPMF law initial steps path := by
  intro steps
  induction steps with
  | zero =>
      intro path
      have hevent :
          {skeleton : ℕ → JointState Phase Action budget |
              finiteSkeletonPrefix 0 skeleton = path} =
            (fun skeleton : ℕ → JointState Phase Action budget ↦ skeleton 0) ⁻¹'
              {path 0} := by
        ext skeleton
        constructor
        · intro hpath
          change skeleton 0 = path 0
          exact congrFun hpath 0
        · intro hzero
          funext i
          have hi : i = (0 : Fin 1) := Fin.eq_zero i
          subst i
          exact hzero
      rw [hevent,
        ← Measure.map_apply (measurable_pi_apply 0)
          (MeasurableSet.singleton (path 0)),
        trajectoryMeasure_map_zero]
      rw [(PMF.pure initial).toMeasure_apply_singleton
        (path 0) (MeasurableSet.singleton _)]
      by_cases hzero : path 0 = initial
      · have hpath : path = fun _ ↦ initial := by
          funext i
          simpa [Fin.eq_zero i] using hzero
        subst path
        simp [adaptiveFinitePathPMF, finitePathPMF]
      · have hpath : path ≠ fun _ ↦ initial := by
          intro hconstant
          exact hzero (congrFun hconstant 0)
        simp [adaptiveFinitePathPMF, finitePathPMF, PMF.pure_apply,
          hzero, hpath]
  | succ steps ih =>
      intro path
      let prefixPath : FinitePath (JointState Phase Action budget) steps :=
        fun i ↦ path i.castSucc
      let next : JointState Phase Action budget :=
        path (Fin.last steps).succ
      let prefixEquiv := iicFinitePathEquiv
        (Phase := Phase) (Action := Action) (budget := budget) steps
      let history :
          (i : Finset.Iic steps) → JointState Phase Action budget :=
        prefixEquiv.symm prefixPath
      let joint : (ℕ → JointState Phase Action budget) →
          ((i : Finset.Iic steps) → JointState Phase Action budget) ×
            JointState Phase Action budget :=
        fun skeleton ↦
          (Preorder.frestrictLe steps skeleton, skeleton (steps + 1))
      have hevent :
          {skeleton : ℕ → JointState Phase Action budget |
              finiteSkeletonPrefix (steps + 1) skeleton = path} =
            joint ⁻¹' ({history} ×ˢ {next}) := by
        ext skeleton
        constructor
        · intro hpath
          have hprefix : finiteSkeletonPrefix steps skeleton = prefixPath := by
            funext i
            exact congrFun hpath i.castSucc
          have hhistory :
              Preorder.frestrictLe steps skeleton = history := by
            apply prefixEquiv.injective
            simpa [prefixEquiv, history] using hprefix
          have hnext : skeleton (steps + 1) = next := by
            simpa [finiteSkeletonPrefix, next] using
              congrFun hpath (Fin.last steps).succ
          exact ⟨hhistory, hnext⟩
        · rintro ⟨hhistory, hnext⟩
          apply (pathSnocEquiv steps).injective
          apply Prod.ext
          · change finiteSkeletonPrefix steps skeleton = prefixPath
            rw [← iicFinitePathEquiv_restrict]
            simpa [joint, prefixEquiv, history] using
              congrArg prefixEquiv hhistory
          · simpa [joint, pathSnocEquiv, finiteSkeletonPrefix, next] using hnext
      have hjoint_meas : Measurable joint :=
        (Preorder.measurable_frestrictLe steps).prodMk
          (measurable_pi_apply (steps + 1))
      have hsnoc : snocPath prefixPath next = path := by
        change snocPath (dropLastPath path) (terminalState path) = path
        exact snocPath_dropLastPath_terminalState path
      calc
        trajectoryMeasure law initial
            {skeleton | finiteSkeletonPrefix (steps + 1) skeleton = path} =
            Measure.map joint (trajectoryMeasure law initial)
              ({history} ×ˢ {next}) := by
          rw [hevent, Measure.map_apply hjoint_meas
            ((MeasurableSet.singleton history).prod
              (MeasurableSet.singleton next))]
        _ = ((trajectoryMeasure law initial).map
              (Preorder.frestrictLe steps) ⊗ₘ
                prefixPolicyKernel (budget := budget) law steps)
              ({history} ×ˢ {next}) := by
          rw [trajectory_prefix_next_factorization]
        _ = ∫⁻ observed in {history},
              prefixPolicyKernel (budget := budget) law steps observed {next}
              ∂((trajectoryMeasure law initial).map
                (Preorder.frestrictLe steps)) := by
          rw [Measure.compProd_apply_prod
            (MeasurableSet.singleton history) (MeasurableSet.singleton next)]
        _ = prefixPolicyKernel (budget := budget) law steps history {next} *
              (trajectoryMeasure law initial).map
                (Preorder.frestrictLe steps) {history} := by
          rw [lintegral_singleton]
        _ = policyRow law (terminalState prefixPath) next *
              adaptiveFinitePathPMF law initial steps prefixPath := by
          congr 1
          · rw [prefixPolicyKernel_apply, PMF.toMeasure_apply_singleton]
            congr 2
            simp
          · rw [Measure.map_apply (Preorder.measurable_frestrictLe steps)
                (MeasurableSet.singleton history)]
            have hpreevent :
                (Preorder.frestrictLe steps) ⁻¹'
                    ({history} : Set
                      ((i : Finset.Iic steps) →
                        JointState Phase Action budget)) =
                  {skeleton : ℕ → JointState Phase Action budget |
                    finiteSkeletonPrefix steps skeleton = prefixPath} := by
              ext skeleton
              constructor
              · intro hrestricted
                change Preorder.frestrictLe steps skeleton = history at hrestricted
                change finiteSkeletonPrefix steps skeleton = prefixPath
                rw [← iicFinitePathEquiv_restrict]
                simpa [history, prefixEquiv] using
                  congrArg prefixEquiv hrestricted
              · intro hprefix
                change Preorder.frestrictLe steps skeleton = history
                apply prefixEquiv.injective
                simpa [history, prefixEquiv] using hprefix
            rw [hpreevent, ih prefixPath]
        _ = adaptiveFinitePathPMF law initial (steps + 1) path := by
          rw [mul_comm,
            ← adaptiveFinitePathPMF_snoc_apply law initial prefixPath next,
            hsnoc]

/-- Exact measure-valued finite shadow of the fixed-budget all-time skeleton,
for every finite clock-step horizon. -/
theorem trajectoryMeasure_map_finiteSkeletonPrefix {budget : ℕ}
    (law : Law (Phase := Phase) (Action := Action) (Coupling := Coupling))
    (initial : JointState Phase Action budget) (steps : ℕ) :
    Measure.map (finiteSkeletonPrefix steps) (trajectoryMeasure law initial) =
      (adaptiveFinitePathPMF law initial steps).toMeasure := by
  apply Measure.ext_of_singleton
  intro path
  rw [Measure.map_apply (measurable_finiteSkeletonPrefix steps)
      (MeasurableSet.singleton path)]
  change trajectoryMeasure law initial
      {skeleton | finiteSkeletonPrefix steps skeleton = path} = _
  rw [trajectoryMeasure_finiteSkeletonPrefix_singleton,
    (adaptiveFinitePathPMF law initial steps).toMeasure_apply_singleton
      path (MeasurableSet.singleton path)]

def finiteRecordBudgetAdaptiveProcessScope : String :=
  "arbitrary finite exact raw-record capacity with no padding; budget-independent coupling/phase policy; real coupling decoded by finite chronological actuator replay; deterministic strict finite-exit-sum clock at each decoded pre-field; normalized total controlled PMF for every action and raw state; self-loops do not append records; selected admissible nonself moves append exactly one record and apply the actuator; off-policy and inadmissible nonself moves are phase-only; full-capacity histories are absorbing; arbitrary clock-step finite-path PMF by normalized bind/map recursion with an exact snoc atom recurrence and all-horizon prefix consistency; one fixed-capacity Ionescu--Tulcea discrete trajectory measure whose every finite prefix marginal equals that independent path PMF; no cross-budget projectivity, unbounded history, continuous physical-time clock, nonexplosion, detailed balance, reversible CLR, continuum, or runtime claim"

end


end FiniteRecordBudgetAdaptiveProcess

end Foundation.Rung0
