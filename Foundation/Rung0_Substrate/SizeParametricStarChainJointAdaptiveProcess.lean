/-
Rung 0 -- the size-parametric star-chain CLR witness as one finite-budget
adaptive phase process.

The Phase 42 cascade supplied the coupling-side executor but deliberately left
its phase clamp exogenous.  This sibling adds the smallest finite physical
phase realization needed by the generic finite-record-budget process.  The
phase alphabet is the four-point cyclic grid.  A canonical destination after
task `k` is all zero for even `k`, and has one `pi/2` pulse at `center k` for
odd `k`.  Its finite phase vector is exactly the Phase 42 clamp.

Consecutive canonical phases differ by one supported bath move.  The moving
coordinate is not always the currently selected star center: for example, an
even task removes the preceding odd task's pulse.  Thus phase support is a
co-calibrated proposal mechanism; mask routing remains controller structure
and is not relabelled as a bath-selected write.

The primitive law contains no stage, record budget, schedule, `actualField`,
or post-field receipt.  Its policy sees only the decoded coupling and current
phase (and ignores the latter), its rates use the decoded pre-field, and its
admissibility gate compares a sampled neighbor only with the prospective
phase table.  A raw canonical history is defined independently of the law.
Only afterward do theorems prove that replay decodes to `actualField` and that
each raw record is the accepted branch of the stochastic row.

This is a discrete sampled skeleton at fixed physical size `m`.  It does not
identify the changing controller address with the moving bath coordinate,
construct one continuous-time adaptive clock, compare different `m`, or
assert runtime conformance.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainCLRWitness
import Foundation.Rung0_Substrate.FiniteRecordBudgetAdaptiveProcess
import Foundation.Rung0_Substrate.DyadicKuramotoGeneratorDynkinBinding

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcess

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open FiniteOscillatorFluctuationTheorem
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open MeasureTheory
open CLRCouplingFieldDynamics
open ThreeBondStarCLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess

noncomputable section

/-! ## A four-point finite phase realization -/

abbrev Phase := Fin (dyadicResolution 0)

abbrev PhaseState (m : ℕ) :=
  CyclicPhaseConfiguration (2 * m + 2) (dyadicResolution 0)

abbrev Action (m : ℕ) := Option (Task m)

instance phaseResolutionNeZero : NeZero (dyadicResolution 0) :=
  ⟨by norm_num [dyadicResolution]⟩

def phaseZero : Phase := ⟨0, by norm_num [dyadicResolution]⟩

def phaseQuarter : Phase := ⟨1, by norm_num [dyadicResolution]⟩

@[simp]
theorem phaseZero_ne_phaseQuarter : phaseZero ≠ phaseQuarter := by
  intro h
  have := congrArg Fin.val h
  norm_num [phaseZero, phaseQuarter] at this

@[simp]
theorem cyclicPhaseValue_phaseZero :
    cyclicPhaseValue (dyadicResolution 0) phaseZero = 0 := by
  simp [cyclicPhaseValue, phaseZero]

@[simp]
theorem cyclicPhaseValue_phaseQuarter :
    cyclicPhaseValue (dyadicResolution 0) phaseQuarter = Real.pi / 2 := by
  norm_num [cyclicPhaseValue, phaseQuarter, dyadicResolution]
  ring

@[simp]
theorem cyclicSucc_phaseZero :
    cyclicSucc (dyadicResolution_positive 0) phaseZero = phaseQuarter := by
  apply Fin.ext
  norm_num [cyclicSucc, phaseZero, phaseQuarter, dyadicResolution]

def zeroPhase (m : ℕ) : PhaseState m := fun _ ↦ phaseZero

def pulsePhase {m : ℕ} (site : Site m) : PhaseState m :=
  fun other ↦ if other = site then phaseQuarter else phaseZero

/-- A nonself source for the first accepted event.  Its pulse is removed by
task zero; the destination, rather than the source, realizes the CLR clamp. -/
def initialPhase (m : ℕ) : PhaseState m :=
  pulsePhase (leftBoundary m)

/-- Prospective co-calibrated phase destination for one task.  This is phase
proposal data, not a post-field or a schedule lookup. -/
def destinationPhase {m : ℕ} (task : Task m) : PhaseState m :=
  if taskEven task.val then zeroPhase m else pulsePhase (center task)

/-- The canonical source immediately before a task.  For positive indices it
is only the preceding prospective phase destination. -/
def sourcePhase {m : ℕ} (task : Task m) : PhaseState m :=
  if hzero : task.val = 0 then initialPhase m
  else
    destinationPhase
      (⟨task.val - 1, by omega⟩ : Task m)

/-- The one oscillator coordinate changed by the co-calibrated bath proposal.
For a positive even task this is the preceding task center, not the center of
the controller-selected mask. -/
def movingCoordinate {m : ℕ} (task : Task m) : Site m :=
  if taskEven task.val then
    if hzero : task.val = 0 then leftBoundary m
    else center (⟨task.val - 1, by omega⟩ : Task m)
  else center task

theorem destinationPhase_vector_exact {m : ℕ} (task : Task m) :
    finitePhaseVector (cyclicPhaseValue (dyadicResolution 0))
        (destinationPhase task) =
      phaseClamp task := by
  ext site
  by_cases heven : taskEven task.val
  · simp [finitePhaseVector, destinationPhase, zeroPhase, phaseClamp,
      heven]
  · by_cases hsite : site = center task
    · subst site
      simp [finitePhaseVector, destinationPhase, pulsePhase, phaseClamp,
        heven]
    · simp [finitePhaseVector, destinationPhase, pulsePhase, phaseClamp,
        heven, hsite]

/-! ## Every canonical destination is a sampled support edge -/

theorem source_to_destination_supported {m : ℕ} (task : Task m) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      (sourcePhase task) (destinationPhase task) := by
  by_cases heven : taskEven task.val
  · by_cases hzero : task.val = 0
    · refine ⟨leftBoundary m, ?_, ?_, ?_⟩
      · intro heq
        have hpoint := congrFun heq (leftBoundary m)
        have hbad : phaseQuarter = phaseZero := by
          simpa [sourcePhase, hzero, initialPhase, pulsePhase,
            destinationPhase, heven, zeroPhase] using hpoint
        exact phaseZero_ne_phaseQuarter hbad.symm
      · right
        simp [sourcePhase, hzero, initialPhase, pulsePhase,
          destinationPhase, zeroPhase]
      · intro other hother
        simp [sourcePhase, hzero, initialPhase, pulsePhase,
          destinationPhase, zeroPhase, hother]
    · let previous : Task m := ⟨task.val - 1, by omega⟩
      have hsucc : previous.val + 1 = task.val := by
        dsimp [previous]
        omega
      have hpreviousOdd : ¬ taskEven previous.val := by
        apply (taskEven_succ_iff previous.val).mp
        simpa [hsucc] using heven
      refine ⟨center previous, ?_, ?_, ?_⟩
      · intro heq
        have hpoint := congrFun heq (center previous)
        have hbad : phaseQuarter = phaseZero := by
          simpa [sourcePhase, hzero, previous, destinationPhase, heven,
            hpreviousOdd, pulsePhase, zeroPhase] using hpoint
        exact phaseZero_ne_phaseQuarter hbad.symm
      · right
        simp [sourcePhase, hzero, previous, destinationPhase, heven,
          hpreviousOdd, pulsePhase, zeroPhase]
      · intro other hother
        simp [sourcePhase, hzero, previous, destinationPhase, heven,
          hpreviousOdd, pulsePhase, zeroPhase, hother]
  · have hzero : task.val ≠ 0 := by
      intro h
      apply heven
      simp [h]
    let previous : Task m := ⟨task.val - 1, by omega⟩
    have hsucc : previous.val + 1 = task.val := by
      dsimp [previous]
      omega
    have hpreviousEven : taskEven previous.val := by
      by_contra hpreviousOdd
      apply heven
      rw [← hsucc]
      exact (taskEven_succ_iff previous.val).mpr hpreviousOdd
    refine ⟨center task, ?_, ?_, ?_⟩
    · intro heq
      have hpoint := congrFun heq (center task)
      simp [sourcePhase, hzero, previous, destinationPhase, heven,
        hpreviousEven, pulsePhase, zeroPhase] at hpoint
    · left
      simp [sourcePhase, hzero, previous, destinationPhase, heven,
        hpreviousEven, pulsePhase, zeroPhase]
    · intro other hother
      simp [sourcePhase, hzero, previous, destinationPhase, heven,
        hpreviousEven, pulsePhase, zeroPhase, hother]

theorem sourcePhase_ne_destinationPhase {m : ℕ} (task : Task m) :
    sourcePhase task ≠ destinationPhase task := by
  intro heq
  have hmove := source_to_destination_supported task
  rw [heq] at hmove
  exact cyclicNearestNeighborMove_irrefl (dyadicResolution_positive 0)
    (destinationPhase task) hmove

/-- Exact named support witness: the canonical proposal differs at
`movingCoordinate task`, is one cyclic tick there, and is identical at every
other oscillator coordinate. -/
theorem source_to_destination_changes_exactly_movingCoordinate {m : ℕ}
    (task : Task m) :
    sourcePhase task ≠ destinationPhase task ∧
    (destinationPhase task (movingCoordinate task) =
        cyclicSucc (dyadicResolution_positive 0)
          (sourcePhase task (movingCoordinate task)) ∨
      sourcePhase task (movingCoordinate task) =
        cyclicSucc (dyadicResolution_positive 0)
          (destinationPhase task (movingCoordinate task))) ∧
    ∀ other, other ≠ movingCoordinate task →
      sourcePhase task other = destinationPhase task other := by
  refine ⟨sourcePhase_ne_destinationPhase task, ?_⟩
  by_cases heven : taskEven task.val
  · by_cases hzero : task.val = 0
    · constructor
      · right
        simp [movingCoordinate, hzero, sourcePhase, initialPhase,
          pulsePhase, destinationPhase, zeroPhase]
      · intro other hother
        have hother' : other ≠ leftBoundary m := by
          simpa [movingCoordinate, heven, hzero] using hother
        simp [sourcePhase, hzero, initialPhase, pulsePhase,
          destinationPhase, zeroPhase, hother']
    · let previous : Task m := ⟨task.val - 1, by omega⟩
      have hsucc : previous.val + 1 = task.val := by
        dsimp [previous]
        omega
      have hpreviousOdd : ¬ taskEven previous.val := by
        apply (taskEven_succ_iff previous.val).mp
        simpa [hsucc] using heven
      constructor
      · right
        simp [movingCoordinate, heven, hzero, sourcePhase, previous,
          destinationPhase, hpreviousOdd, pulsePhase, zeroPhase]
      · intro other hother
        have hother' : other ≠ center previous := by
          simpa [movingCoordinate, heven, hzero, previous] using hother
        simp [sourcePhase, hzero, previous, destinationPhase, heven, hpreviousOdd,
          pulsePhase, zeroPhase, hother']
  · have hzero : task.val ≠ 0 := by
      intro h
      apply heven
      simp [h]
    let previous : Task m := ⟨task.val - 1, by omega⟩
    have hpreviousEven : taskEven previous.val := by
      by_contra hpreviousOdd
      apply heven
      have hsucc : previous.val + 1 = task.val := by
        dsimp [previous]
        omega
      rw [← hsucc]
      exact (taskEven_succ_iff previous.val).mpr hpreviousOdd
    constructor
    · left
      simp [movingCoordinate, heven, sourcePhase, hzero, previous,
        destinationPhase, hpreviousEven, pulsePhase, zeroPhase]
    · intro other hother
      have hother' : other ≠ center task := by
        simpa [movingCoordinate, heven] using hother
      simp [sourcePhase, hzero, previous, destinationPhase, heven, hpreviousEven,
        pulsePhase, zeroPhase, hother']

theorem movingCoordinate_ne_selectedCenter_of_even_positive {m : ℕ}
    (task : Task m) (heven : taskEven task.val) (hpositive : 0 < task.val) :
    movingCoordinate task ≠ center task := by
  have hzero : task.val ≠ 0 := by omega
  unfold movingCoordinate
  rw [if_pos heven, dif_neg hzero]
  intro heq
  have hval := congrArg Fin.val heq
  simp only [center] at hval
  omega

/-- Concrete audit witness requested by the controller/bath separation fence:
in every family with at least three tasks, controller task two removes the
pulse at center one instead of moving its own selected center two. -/
theorem taskTwo_moves_prior_center_not_selected {m : ℕ} (hm : 3 ≤ m) :
    let taskOne : Task m := ⟨1, by omega⟩
    let taskTwo : Task m := ⟨2, by omega⟩
    movingCoordinate taskTwo = center taskOne ∧
      movingCoordinate taskTwo ≠ center taskTwo := by
  dsimp
  constructor
  · simp [movingCoordinate, taskEven]
  · exact movingCoordinate_ne_selectedCenter_of_even_positive
      (⟨2, by omega⟩ : Task m) (by norm_num [taskEven]) (by norm_num)

/-! ## One horizon-independent primitive law -/

/-- Total actuator.  Only the sampled destination supplies the phase vector;
neither the old actual trajectory nor its closed schedule appears here. -/
def actualActuator {m : ℕ} (field : CouplingField (2 * m + 2))
    (action : Action m) (_before after : PhaseState m) :
    CouplingField (2 * m + 2) :=
  match action with
  | none => field
  | some task =>
      selectedThreeBondStarCLREuler 1 cycleRadius 1
        (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) after)
        field (center task) (leftArm task) (spoke task) (rightArm task)

theorem actualActuator_destination_exact {m : ℕ}
    (field : CouplingField (2 * m + 2)) (task : Task m)
    (before : PhaseState m) :
    actualActuator field (some task) before (destinationPhase task) =
      selectedTaskCLREuler task field := by
  rw [actualActuator, destinationPhase_vector_exact]
  rfl

/-- Actual sparse Kuramoto rates, frozen from the decoded pre-field. -/
def physicalRates {m : ℕ} (field : CouplingField (2 * m + 2)) :
    ReversibleSparseMarkovRates (PhaseState m) :=
  cyclicGridSparseKuramotoRates 1 1 field (by norm_num) (by norm_num)

theorem physicalRate_positive_of_move {m : ℕ}
    (field : CouplingField (2 * m + 2))
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    0 < (physicalRates field).rate before after := by
  have hmove' : CyclicNearestNeighborMove (NeZero.pos (dyadicResolution 0))
      before after := by simpa using hmove
  rw [physicalRates,
    cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1 field
      (by norm_num) (by norm_num) hmove']
  exact thermalEdgeRate_positive 1 1 (cyclicPhaseMesh (dyadicResolution 0))
    (finiteKuramotoEnergy field
      (cyclicPhaseValue (dyadicResolution 0))) before after
    (by norm_num) (by norm_num)
    (cyclicPhaseMesh_positive (dyadicResolution_positive 0))

theorem canonicalPhysicalRate_positive {m : ℕ} (task : Task m)
    (field : CouplingField (2 * m + 2)) :
    0 < (physicalRates field).rate
      (sourcePhase task) (destinationPhase task) :=
  physicalRate_positive_of_move field (source_to_destination_supported task)

/-- Coupling-and-phase local write gate.  The destination table is
co-calibrated exogenous selection support.  It is not inferred from a positive
thermal edge and contains no actual/scheduled/post-field receipt. -/
def writeAdmissible {m : ℕ} (field : CouplingField (2 * m + 2))
    (action : Action m) (before after : PhaseState m) : Prop :=
  match action with
  | none => False
  | some task =>
      selectUniqueHot field = some task ∧
      after = destinationPhase task ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 0) before after

@[simp]
theorem writeAdmissible_none {m : ℕ}
    (field : CouplingField (2 * m + 2)) (before after : PhaseState m) :
    ¬ writeAdmissible field none before after := by
  simp [writeAdmissible]

/-- The controller is horizon-independent and destination-blind.  Its input
contains no history representation, stage, or raw-record budget. -/
def prospectivePolicy {m : ℕ} (field : CouplingField (2 * m + 2))
    (_phase : PhaseState m) : Action m :=
  selectUniqueHot field

def jointLaw (m : ℕ) :
    Law (Phase := PhaseState m) (Action := Action m)
      (Coupling := CouplingField (2 * m + 2)) where
  initialCoupling := initialCoupling m
  actuator := actualActuator
  phaseRates := physicalRates
  policy := prospectivePolicy
  admissible := writeAdmissible

/-! ## Raw canonical records, defined before any acceptance theorem -/

abbrev CanonicalHistory (m : ℕ) :=
  ExactHistory (PhaseState m) (Action m) m

abbrev CanonicalJointState (m : ℕ) :=
  JointState (PhaseState m) (Action m) m

def canonicalEvent {m : ℕ} (task : Task m) :
    RawRecord (PhaseState m) (Action m) where
  action := some task
  before := sourcePhase task
  after := destinationPhase task

/-- Pure raw-record recursion.  It does not call `advance`, the policy, the
phase row, or any theorem about the actual field. -/
def canonicalHistory (m : ℕ) : ℕ → CanonicalHistory m
  | 0 => ExactHistory.root
  | step + 1 =>
      if hstep : step < m then
        (canonicalHistory m step).record
          (canonicalEvent (⟨step, hstep⟩ : Task m))
      else canonicalHistory m step

/-- Phase carried alongside the independently defined raw history. -/
def canonicalPhase (m : ℕ) : ℕ → PhaseState m
  | 0 => initialPhase m
  | step + 1 =>
      if hstep : step < m then destinationPhase (⟨step, hstep⟩ : Task m)
      else canonicalPhase m step

def canonicalState (m step : ℕ) : CanonicalJointState m where
  history := canonicalHistory m step
  phase := canonicalPhase m step

theorem canonicalHistory_count {m step : ℕ} (hstep : step ≤ m) :
    (canonicalHistory m step).count = step := by
  induction step with
  | zero => rfl
  | succ step ih =>
      have hlt : step < m := by omega
      have hcount := ih (by omega)
      have hnonterminal : ¬ (canonicalHistory m step).Terminal := by
        intro hterminal
        rw [ExactHistory.Terminal, hcount] at hterminal
        omega
      rw [canonicalHistory, dif_pos hlt,
        ExactHistory.count_record_of_not_terminal _ _ hnonterminal, hcount]

theorem canonicalHistory_not_terminal {m : ℕ} (task : Task m) :
    ¬ (canonicalHistory m task.val).Terminal := by
  intro hterminal
  rw [ExactHistory.Terminal,
    canonicalHistory_count (Nat.le_of_lt task.isLt)] at hterminal
  omega

theorem canonicalPhase_source {m : ℕ} (task : Task m) :
    canonicalPhase m task.val = sourcePhase task := by
  by_cases hzero : task.val = 0
  · simp [canonicalPhase, sourcePhase, hzero]
  · obtain ⟨previous, hprevious⟩ : ∃ previous, task.val = previous + 1 := by
      exact Nat.exists_eq_succ_of_ne_zero hzero
    rw [hprevious]
    have hlt : previous < m := by omega
    rw [canonicalPhase, dif_pos hlt]
    unfold sourcePhase
    rw [dif_neg hzero]
    congr 2
    omega

theorem canonicalPhase_destination {m : ℕ} (task : Task m) :
    canonicalPhase m (task.val + 1) = destinationPhase task := by
  rw [canonicalPhase, dif_pos task.isLt]

/-! ## Replay theorem: raw records decode to the Phase 42 actual field -/

theorem canonicalHistory_decodes_actualField {m step : ℕ}
    (hstep : step ≤ m) :
    ExactHistory.decodeCoupling (initialCoupling m) actualActuator
        (canonicalHistory m step) =
      actualField m step := by
  induction step with
  | zero => rfl
  | succ step ih =>
      have hlt : step < m := by omega
      let task : Task m := ⟨step, hlt⟩
      have hdecode := ih (by omega)
      have hnonterminal : ¬ (canonicalHistory m step).Terminal := by
        exact canonicalHistory_not_terminal task
      rw [canonicalHistory, dif_pos hlt,
        ExactHistory.decodeCoupling_record_of_not_terminal
          (initialCoupling m) actualActuator _ _ hnonterminal,
        hdecode]
      change actualActuator (actualField m step) (some task)
        (sourcePhase task) (destinationPhase task) = actualField m (step + 1)
      rw [actualActuator_destination_exact]
      exact (actual_step_is_selected_CLR task).symm

theorem canonicalState_decodes_actualField {m step : ℕ}
    (hstep : step ≤ m) :
    preCoupling (jointLaw m) (canonicalState m step) = actualField m step := by
  exact canonicalHistory_decodes_actualField hstep

theorem canonicalState_policy {m : ℕ} (task : Task m) :
    policyAt (jointLaw m) (canonicalState m task.val) = some task := by
  change selectUniqueHot
    (preCoupling (jointLaw m) (canonicalState m task.val)) = some task
  rw [canonicalState_decodes_actualField (Nat.le_of_lt task.isLt)]
  exact actual_selection task

theorem canonicalState_admissible {m : ℕ} (task : Task m) :
    (jointLaw m).admissible
      (preCoupling (jointLaw m) (canonicalState m task.val))
      (some task) (canonicalState m task.val).phase
      (destinationPhase task) := by
  rw [canonicalState_decodes_actualField (Nat.le_of_lt task.isLt)]
  exact ⟨actual_selection task, rfl, by
    simpa [canonicalState, canonicalPhase_source task] using
      source_to_destination_supported task⟩

/-! ## The raw trajectory is exactly the accepted stochastic trajectory -/

theorem canonical_advance {m : ℕ} (task : Task m) :
    advance (jointLaw m) (some task) (canonicalState m task.val)
        (destinationPhase task) =
      canonicalState m (task.val + 1) := by
  have hadvance := advance_of_actual (jointLaw m) (some task)
    (canonicalState m task.val) (destinationPhase task)
    (canonicalHistory_not_terminal task)
    (by
      rw [canonicalState, canonicalPhase_source task]
      exact sourcePhase_ne_destinationPhase task |>.symm)
    (canonicalState_policy task).symm
    (canonicalState_admissible task)
  rw [hadvance]
  simp only [canonicalState]
  rw [canonicalHistory, dif_pos task.isLt, canonicalPhase_destination]
  simp [canonicalEvent, canonicalPhase_source task]

theorem canonical_phaseRow_destination_positive {m : ℕ} (task : Task m) :
    0 < phaseRow (jointLaw m) (canonicalState m task.val)
      (destinationPhase task) := by
  rw [phaseRow_apply_of_ne]
  · apply ENNReal.ofReal_pos.mpr
    apply div_pos
    · change 0 < (physicalRates
          (preCoupling (jointLaw m) (canonicalState m task.val))).rate
        (canonicalState m task.val).phase (destinationPhase task)
      rw [canonicalState_decodes_actualField (Nat.le_of_lt task.isLt)]
      simpa [canonicalState, canonicalPhase_source task] using
        canonicalPhysicalRate_positive task (actualField m task.val)
    · exact TwoActualJumpAdaptiveProcess.finiteExitSumClock_frequency_positive _
  · simp only [canonicalState]
    rw [canonicalPhase_source task]
    exact sourcePhase_ne_destinationPhase task

theorem canonical_policyRow_next_positive {m : ℕ} (task : Task m) :
    0 < policyRow (jointLaw m) (canonicalState m task.val)
      (canonicalState m (task.val + 1)) := by
  unfold policyRow
  rw [canonicalState_policy task]
  rw [← canonical_advance task]
  rw [controlledRow_apply_advance_of_not_terminal
    (jointLaw m) (some task) (canonicalState m task.val)
      (destinationPhase task) (canonicalHistory_not_terminal task)]
  exact canonical_phaseRow_destination_positive task

/-! ## Concrete self and phase-only controls -/

/-- At every nonterminal canonical task state the uniformized self-loop has
positive mass and consumes no raw-record capacity. -/
theorem canonical_self_loop_positive_no_write {m : ℕ} (task : Task m) :
    0 < controlledRow (jointLaw m) (some task)
        (canonicalState m task.val) (canonicalState m task.val) ∧
      (advance (jointLaw m) (some task) (canonicalState m task.val)
        (canonicalState m task.val).phase).history =
          (canonicalState m task.val).history := by
  exact ⟨controlledRow_self_positive (jointLaw m) (some task)
      (canonicalState m task.val) (canonicalHistory_not_terminal task),
    history_advance_self (jointLaw m) (some task)
      (canonicalState m task.val)⟩

/-- The `none` control is both off-policy and inadmissible at a canonical task
state.  The same positive physical phase proposal therefore occurs without a
write: phase advances, raw history and its count are unchanged. -/
theorem canonical_none_phaseOnly_positive_no_write {m : ℕ} (task : Task m) :
    let state := canonicalState m task.val
    let phaseOnly : CanonicalJointState m :=
      { history := state.history, phase := destinationPhase task }
    advance (jointLaw m) none state (destinationPhase task) = phaseOnly ∧
      0 < controlledRow (jointLaw m) none state phaseOnly ∧
      phaseOnly.history.count = state.history.count := by
  dsimp
  have hself : destinationPhase task ≠ (canonicalState m task.val).phase := by
    simp only [canonicalState]
    rw [canonicalPhase_source task]
    exact (sourcePhase_ne_destinationPhase task).symm
  have hoffPolicy :
      (none : Action m) ≠ policyAt (jointLaw m) (canonicalState m task.val) := by
    rw [canonicalState_policy task]
    simp
  have hrate :
      0 < ((jointLaw m).phaseRates
        (preCoupling (jointLaw m) (canonicalState m task.val))).rate
          (canonicalState m task.val).phase (destinationPhase task) := by
    change 0 < (physicalRates
      (preCoupling (jointLaw m) (canonicalState m task.val))).rate
        (canonicalState m task.val).phase (destinationPhase task)
    rw [canonicalState_decodes_actualField (Nat.le_of_lt task.isLt)]
    simpa [canonicalState, canonicalPhase_source task] using
      canonicalPhysicalRate_positive task (actualField m task.val)
  refine ⟨advance_of_offPolicy (jointLaw m) none
      (canonicalState m task.val) (destinationPhase task)
      (canonicalHistory_not_terminal task) hself hoffPolicy, ?_, rfl⟩
  exact controlledRow_phaseOnly_positive_of_offPolicy (jointLaw m) none
    (canonicalState m task.val) (destinationPhase task)
    (canonicalHistory_not_terminal task) hself hoffPolicy hrate

/-! ## Exact canonical atoms and the independent finite path law -/

/-- The exact frozen-pre-field rate/clock denominator for one canonical
record.  The clock is reconstructed from the actual sparse rates at that
decoded pre-field; it is not a free path weight. -/
def canonicalRateAtom {m : ℕ} (task : Task m) : ℝ≥0∞ :=
  ENNReal.ofReal
    ((physicalRates
        (preCoupling (jointLaw m) (canonicalState m task.val))).rate
        (canonicalState m task.val).phase (destinationPhase task) /
      (TwoActualJumpAdaptiveProcess.finiteExitSumClock
        (physicalRates
          (preCoupling (jointLaw m) (canonicalState m task.val)))).frequency)

theorem canonical_policyRow_atom_exact {m : ℕ} (task : Task m) :
    policyRow (jointLaw m) (canonicalState m task.val)
        (canonicalState m (task.val + 1)) =
      canonicalRateAtom task := by
  calc
    policyRow (jointLaw m) (canonicalState m task.val)
        (canonicalState m (task.val + 1)) =
        policyRow (jointLaw m) (canonicalState m task.val)
          (advance (jointLaw m)
            (policyAt (jointLaw m) (canonicalState m task.val))
            (canonicalState m task.val) (destinationPhase task)) := by
              rw [canonicalState_policy task, canonical_advance task]
    _ = ENNReal.ofReal
        (((jointLaw m).phaseRates
            (preCoupling (jointLaw m) (canonicalState m task.val))).rate
            (canonicalState m task.val).phase (destinationPhase task) /
          (TwoActualJumpAdaptiveProcess.finiteExitSumClock
            ((jointLaw m).phaseRates
              (preCoupling (jointLaw m)
                (canonicalState m task.val)))).frequency) :=
      policyRow_advance_mass_exact (jointLaw m)
        (canonicalState m task.val) (destinationPhase task)
        (canonicalHistory_not_terminal task)
        (by
          simp only [canonicalState]
          rw [canonicalPhase_source task]
          exact (sourcePhase_ne_destinationPhase task).symm)
    _ = canonicalRateAtom task := rfl

/-- The decoded-state atom specializes theoremically to the Phase 42 actual
field formula.  `actualField` is a replay conclusion, not input data to any
path/product definition. -/
theorem canonicalRateAtom_eq_actualField_formula {m : ℕ} (task : Task m) :
    canonicalRateAtom task =
      ENNReal.ofReal
        ((physicalRates (actualField m task.val)).rate
            (sourcePhase task) (destinationPhase task) /
          (TwoActualJumpAdaptiveProcess.finiteExitSumClock
            (physicalRates (actualField m task.val))).frequency) := by
  unfold canonicalRateAtom
  rw [canonicalState_decodes_actualField (Nat.le_of_lt task.isLt)]
  simp only [canonicalState]
  rw [canonicalPhase_source task]

theorem canonicalRateAtom_positive {m : ℕ} (task : Task m) :
    0 < canonicalRateAtom task := by
  rw [canonicalRateAtom_eq_actualField_formula]
  apply ENNReal.ofReal_pos.mpr
  apply div_pos
  · exact canonicalPhysicalRate_positive task (actualField m task.val)
  · exact TwoActualJumpAdaptiveProcess.finiteExitSumClock_frequency_positive _

/-- Prefix of the raw canonical trajectory, viewed as a finite clock-step
path.  No stochastic weight is inserted into this definition. -/
def canonicalFinitePath (m steps : ℕ) :
    FinitePath (CanonicalJointState m) steps :=
  fun index ↦ canonicalState m index.val

@[simp]
theorem canonicalFinitePath_zero (m : ℕ) :
    canonicalFinitePath m 0 = fun _ ↦ canonicalState m 0 := by
  funext index
  exact Fin.eq_zero index ▸ rfl

@[simp]
theorem terminalState_canonicalFinitePath (m steps : ℕ) :
    terminalState (canonicalFinitePath m steps) = canonicalState m steps := by
  rfl

theorem canonicalFinitePath_succ (m steps : ℕ) :
    canonicalFinitePath m (steps + 1) =
      snocPath (canonicalFinitePath m steps) (canonicalState m (steps + 1)) := by
  funext index
  refine Fin.lastCases ?_ (fun earlier ↦ ?_) index
  · simp [canonicalFinitePath, snocPath]
  · simp [canonicalFinitePath, snocPath]

/-- Embed a prefix index as one of the `m` physical tasks. -/
def prefixTask {m steps : ℕ} (hsteps : steps ≤ m)
    (index : Fin steps) : Task m :=
  ⟨index.val, lt_of_lt_of_le index.isLt hsteps⟩

/-- Product of the exact frozen rate/clock atoms along a canonical prefix. -/
def canonicalPrefixRateProduct (m steps : ℕ) (hsteps : steps ≤ m) : ℝ≥0∞ :=
  ∏ index : Fin steps, canonicalRateAtom (prefixTask hsteps index)

theorem canonicalPrefixRateProduct_succ {m steps : ℕ}
    (hsteps : steps + 1 ≤ m) :
    canonicalPrefixRateProduct m (steps + 1) hsteps =
      canonicalPrefixRateProduct m steps (by omega) *
        canonicalRateAtom (⟨steps, by omega⟩ : Task m) := by
  rw [canonicalPrefixRateProduct, Fin.prod_univ_castSucc]
  rfl

/-- Independent bind/map path mass equals the product of the exact physical
rate/clock atoms.  The statement is uniform over every prefix `steps ≤ m`. -/
theorem canonicalFinitePath_mass_exact {m steps : ℕ}
    (hsteps : steps ≤ m) :
    adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) steps
        (canonicalFinitePath m steps) =
      canonicalPrefixRateProduct m steps hsteps := by
  induction steps with
  | zero =>
      simp [adaptiveFinitePathPMF, finitePathPMF,
        canonicalPrefixRateProduct]
  | succ steps ih =>
      have hlt : steps < m := by omega
      let task : Task m := ⟨steps, hlt⟩
      rw [canonicalFinitePath_succ]
      rw [adaptiveFinitePathPMF_snoc_apply]
      rw [terminalState_canonicalFinitePath]
      rw [ih (by omega)]
      change canonicalPrefixRateProduct m steps (by omega) *
          policyRow (jointLaw m) (canonicalState m steps)
            (canonicalState m (steps + 1)) = _
      have hatom := canonical_policyRow_atom_exact task
      change policyRow (jointLaw m) (canonicalState m steps)
          (canonicalState m (steps + 1)) = canonicalRateAtom task at hatom
      rw [hatom, canonicalPrefixRateProduct_succ hsteps]

theorem canonicalPrefixRateProduct_positive {m steps : ℕ}
    (hsteps : steps ≤ m) :
    0 < canonicalPrefixRateProduct m steps hsteps := by
  unfold canonicalPrefixRateProduct
  rw [pos_iff_ne_zero]
  exact Finset.prod_ne_zero_iff.mpr fun index _ ↦
    (canonicalRateAtom_positive (prefixTask hsteps index)).ne'

theorem canonicalFinitePath_mass_positive {m steps : ℕ}
    (hsteps : steps ≤ m) :
    0 < adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) steps
      (canonicalFinitePath m steps) := by
  rw [canonicalFinitePath_mass_exact hsteps]
  exact canonicalPrefixRateProduct_positive hsteps

/-! ## Fixed-`m` all-time shadow and absorption -/

/-- The generic Ionescu--Tulcea skeleton has exactly the independently built
finite path PMF as its `m`-step prefix marginal. -/
theorem canonical_allTime_prefix_marginal (m : ℕ) :
    Measure.map (finiteSkeletonPrefix m)
        (trajectoryMeasure (jointLaw m) (canonicalState m 0)) =
      (adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) m).toMeasure :=
  trajectoryMeasure_map_finiteSkeletonPrefix
    (jointLaw m) (canonicalState m 0) m

/-- Exact canonical all-time cylinder: the all-time prefix has the finite
product of the same frozen rate/clock atoms, and therefore positive mass. -/
theorem canonical_allTime_cylinder_exact (m : ℕ) :
    trajectoryMeasure (jointLaw m) (canonicalState m 0)
        {skeleton | finiteSkeletonPrefix m skeleton = canonicalFinitePath m m} =
      canonicalPrefixRateProduct m m (le_refl m) := by
  rw [trajectoryMeasure_finiteSkeletonPrefix_singleton]
  exact canonicalFinitePath_mass_exact (le_refl m)

theorem canonical_allTime_cylinder_positive (m : ℕ) :
    0 < trajectoryMeasure (jointLaw m) (canonicalState m 0)
      {skeleton | finiteSkeletonPrefix m skeleton = canonicalFinitePath m m} := by
  rw [canonical_allTime_cylinder_exact]
  exact canonicalPrefixRateProduct_positive (le_refl m)

theorem canonical_terminal {m : ℕ} :
    (canonicalState m m).history.Terminal := by
  rw [canonicalState, ExactHistory.Terminal,
    canonicalHistory_count (le_refl m)]

theorem canonical_terminal_decodes_actualField (m : ℕ) :
    preCoupling (jointLaw m) (canonicalState m m) = actualField m m :=
  canonicalState_decodes_actualField (le_refl m)

/-- Full capacity absorbs for every external action, not merely under policy
closure. -/
theorem canonical_terminal_every_action (m : ℕ) (action : Action m) :
    controlledRow (jointLaw m) action (canonicalState m m) =
      PMF.pure (canonicalState m m) :=
  controlledRow_terminal (jointLaw m) action (canonicalState m m)
    canonical_terminal

theorem canonical_terminal_policy_absorbing (m : ℕ) :
    policyRow (jointLaw m) (canonicalState m m) =
      PMF.pure (canonicalState m m) :=
  policyRow_terminal (jointLaw m) (canonicalState m m) canonical_terminal

/-! ## Arbitrary-size capstone and harmless empty trajectory -/

theorem m0_empty_path_harmless :
    adaptiveFinitePathPMF (jointLaw 0) (canonicalState 0 0) 0
        (canonicalFinitePath 0 0) = 1 ∧
      (canonicalState 0 0).history.Terminal := by
  constructor
  · simpa [canonicalPrefixRateProduct] using
      (canonicalFinitePath_mass_exact (m := 0) (steps := 0) (le_refl 0))
  · exact canonical_terminal

theorem sizeParametric_joint_process_capstone (m : ℕ) :
    preCoupling (jointLaw m) (canonicalState m m) = actualField m m ∧
    (∀ task : Task m,
      policyRow (jointLaw m) (canonicalState m task.val)
          (canonicalState m (task.val + 1)) = canonicalRateAtom task ∧
        0 < policyRow (jointLaw m) (canonicalState m task.val)
          (canonicalState m (task.val + 1))) ∧
    (adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) m
          (canonicalFinitePath m m) =
        canonicalPrefixRateProduct m m (le_refl m) ∧
      0 < adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) m
        (canonicalFinitePath m m)) ∧
    Measure.map (finiteSkeletonPrefix m)
        (trajectoryMeasure (jointLaw m) (canonicalState m 0)) =
      (adaptiveFinitePathPMF (jointLaw m) (canonicalState m 0) m).toMeasure ∧
    (∀ action : Action m,
      controlledRow (jointLaw m) action (canonicalState m m) =
        PMF.pure (canonicalState m m)) := by
  refine ⟨canonical_terminal_decodes_actualField m, ?_, ?_,
    canonical_allTime_prefix_marginal m, ?_⟩
  · intro task
    exact ⟨canonical_policyRow_atom_exact task,
      canonical_policyRow_next_positive task⟩
  · exact ⟨canonicalFinitePath_mass_exact (le_refl m),
      canonicalFinitePath_mass_positive (le_refl m)⟩
  · exact canonical_terminal_every_action m

def node_sizeParametric_joint_process_capstone : NodeMeta :=
  { decl := ``sizeParametric_joint_process_capstone
    rung := 0
    kind := .proven
    root := .unrooted
    title := "NORMALIZED FIXED-m DISCRETE JOINT PHASE/CLR LAW FOR EVERY m: the canonical raw-capacity-m path decodes to actualField, has an exact positive product of frozen physical rate/clock atoms, and terminates in every-action absorption"
    paper := "OSCILLATORY_SYSTEM_REALIZATION Phase 43" }

/-! ## Eight-site / three-record regression only -/

theorem n8_m3_regression :
    preCoupling (jointLaw 3) (canonicalState 3 3) = actualField 3 3 ∧
      (canonicalState 3 3).history.Terminal := by
  exact ⟨canonical_terminal_decodes_actualField 3, canonical_terminal⟩

def sizeParametricStarChainJointAdaptiveProcessScope : String :=
  "for every fixed physical size m, one raw-record-capacity-m joint phase/CLR process with a four-point co-calibrated prospective destination table; the controller-selected mask address is not identified with the single bath coordinate that moves and can differ from it on positive even tasks; sparse reversible phase rates are frozen from the decoded pre-field; the canonical m-record replay decodes to the Phase42 actual field; every adjacent normalized row atom is the exact physical rate divided by its finite-exit-sum clock; the independent finite path PMF is the positive product of those atoms; the fixed-m Ionescu--Tulcea discrete skeleton has that exact finite-prefix marginal and positive canonical cylinder; full capacity absorbs every action; m=0 is harmless and n=8,m=3 is regression only; no cross-m projectivity, unbounded accepted-write history, continuous physical-time adaptive clock, nonexplosion, bath-selected controller routing, continuum or scaling convergence, reversible CLR, or runtime-conformance claim"

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
