/-
Rung 0 -- direct-jump absorption for the size-parametric star-chain process.

The proposal-epoch row used by the earlier absorption theorem contains
uniformization self atoms.  This sibling works instead with the genuine
off-diagonal phase rates pushed to joint states and normalized by their true
exit intensity.  Before terminality every sampled row application is an
actual joint-state change.  The completion route therefore has variable
length and contains only graph edges; exact-block padding begins only after a
terminal state has been reached.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessContinuousTime
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessAsymptotics

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open FiniteOscillatorFluctuationTheorem
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open DegreeThreeStarChain
open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock
open SizeParametricStarChainJointAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics

noncomputable section

/-! ## Direct-row envelope and invariant closure -/

/-- The direct row normalizes only by the genuine phase exit mass. -/
noncomputable def directAdaptedExitUpper (m : ℕ) : ℝ :=
  (phaseNeighborCount m : ℝ) * adaptedRateUpper m

/-- Explicit atom minorant for every adapted genuine direct successor. -/
noncomputable def directAdaptedAtomMinorant (m : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal (adaptedRateLower m / directAdaptedExitUpper m)

theorem directAdaptedExitUpper_positive (m : ℕ) :
    0 < directAdaptedExitUpper m := by
  unfold directAdaptedExitUpper phaseNeighborCount
  exact mul_pos (by positivity) (adaptedRateUpper_positive m)

theorem directAdaptedAtomMinorant_positive (m : ℕ) :
    0 < directAdaptedAtomMinorant m := by
  unfold directAdaptedAtomMinorant
  exact ENNReal.ofReal_pos.mpr
    (div_pos (adaptedRateLower_positive m)
      (directAdaptedExitUpper_positive m))

theorem directExitIntensity_le_of_adapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    directExitIntensity m state ≤ directAdaptedExitUpper m := by
  rw [directExitIntensity_phase_sum]
  unfold directAdaptedExitUpper
  simpa [directPhaseProposalRate, hactive,
    SparseUniformization.outgoingRate] using
    adapted_outgoingRate_le hadapted state.phase

/-- One named phase proposal is one summand of its pushed joint successor
rate, even when other phase outcomes collide with the same joint state. -/
theorem directPhaseProposalRate_le_pushed_advance {m : ℕ}
    (state : CanonicalJointState m) (nextPhase : PhaseState m) :
    directPhaseProposalRate m state nextPhase ≤
      directPushedJointRate m state
        (advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase) := by
  unfold directPushedJointRate
  have hsingle := Finset.single_le_sum (s := Finset.univ)
    (f := fun candidate : PhaseState m ↦
      if advance (jointLaw m) (policyAt (jointLaw m) state) state candidate =
          advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase
      then directPhaseProposalRate m state candidate else 0)
    (fun candidate _ ↦ by
      split_ifs
      · exact directPhaseProposalRate_nonnegative m state candidate
      · exact le_rfl)
    (Finset.mem_univ nextPhase)
  simpa using hsingle

theorem directPhaseProposalRate_lower_of_move {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    adaptedRateLower m ≤ directPhaseProposalRate m state nextPhase := by
  rw [directPhaseProposalRate, if_neg hactive]
  exact physicalRate_lower_of_move hadapted hmove

/-- Every adapted active state has at least one genuine outgoing phase rate
at the common lower envelope. -/
theorem adaptedRateLower_le_directExitIntensity {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    adaptedRateLower m ≤ directExitIntensity m state := by
  rw [directExitIntensity_phase_sum]
  exact (directPhaseProposalRate_lower_of_move hadapted hactive
      (directWitnessNeighbor_isMove m state)).trans
    (Finset.single_le_sum
      (fun nextPhase _ ↦ directPhaseProposalRate_nonnegative m state nextPhase)
      (Finset.mem_univ (directWitnessNeighbor m state)))

/-- Every adapted genuine phase edge has an explicit atom after pushing and
normalizing by the true direct exit intensity. -/
theorem directAdaptedAtomMinorant_le_jumpRow_advance {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    directAdaptedAtomMinorant m ≤
      directJumpRow m state
        (advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase) := by
  rw [RateSystem.jumpRow_apply_of_active (directJointRateSystem m) hactive]
  unfold directAdaptedAtomMinorant
  apply ENNReal.ofReal_le_ofReal
  apply (div_le_div_iff₀ (directAdaptedExitUpper_positive m)
    ((directJointRateSystem m).exitIntensity_positive hactive)).2
  have hproposal : adaptedRateLower m ≤
      directPushedJointRate m state
        (advance (jointLaw m) (policyAt (jointLaw m) state) state nextPhase) :=
    (directPhaseProposalRate_lower_of_move hadapted hactive hmove).trans
      (directPhaseProposalRate_le_pushed_advance state nextPhase)
  exact mul_le_mul hproposal
    (directExitIntensity_le_of_adapted hadapted hactive)
    ((directJointRateSystem m).exitIntensity_nonnegative state)
    (directPushedJointRate_nonnegative m state _)

/-- Positive direct-row support cannot leave the actual-field replay
invariant. -/
theorem actualFieldAdapted_directJumpRow_closed {m : ℕ}
    {state next : CanonicalJointState m}
    (hadapted : ActualFieldAdapted m state)
    (hpositive : 0 < directJumpRow m state next) :
    ActualFieldAdapted m next := by
  classical
  by_cases hterminal : state.history.Terminal
  · change 0 < (directJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_stopped (directJointRateSystem m) hterminal] at hpositive
    have heq : next = state := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    simpa [heq] using hadapted
  · change 0 < (directJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_apply_of_active
      (directJointRateSystem m) hterminal] at hpositive
    have hratio : 0 < directPushedJointRate m state next /
        directExitIntensity m state := ENNReal.ofReal_pos.mp hpositive
    have hpushed : 0 < directPushedJointRate m state next := by
      have hexit := (directJointRateSystem m).exitIntensity_positive hterminal
      by_contra hnot
      have hnonpositive : directPushedJointRate m state next /
          directExitIntensity m state ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg (le_of_not_gt hnot) hexit.le
      exact (not_lt_of_ge hnonpositive) hratio
    unfold directPushedJointRate at hpushed
    have htermNonnegative : ∀ nextPhase ∈ (Finset.univ : Finset (PhaseState m)),
        0 ≤ if advance (jointLaw m) (policyAt (jointLaw m) state)
            state nextPhase = next
          then directPhaseProposalRate m state nextPhase else 0 := by
      intro nextPhase _
      split_ifs
      · exact directPhaseProposalRate_nonnegative m state nextPhase
      · exact le_rfl
    obtain ⟨nextPhase, _hmember, hnextPhasePositive⟩ :=
      (Finset.sum_pos_iff_of_nonneg htermNonnegative).mp hpushed
    have heq : advance (jointLaw m) (policyAt (jointLaw m) state)
        state nextPhase = next := by
      split at hnextPhasePositive <;> rename_i h
      · exact h
      · exact False.elim (lt_irrefl 0 hnextPhasePositive)
    rw [← heq]
    exact actualFieldAdapted_advance hadapted nextPhase

/-! ## The direct atom dominates the earlier uniformized adapted atom -/

theorem directAdaptedExitUpper_le_clockUpper (m : ℕ) :
    directAdaptedExitUpper m ≤ adaptedClockUpper m := by
  unfold directAdaptedExitUpper adaptedClockUpper
  have hconfiguration : (1 : ℝ) ≤ phaseConfigurationCount m := by
    unfold phaseConfigurationCount
    exact_mod_cast Nat.one_le_pow (2 * m + 2) 4 (by omega)
  have hnonnegative : 0 ≤
      (phaseNeighborCount m : ℝ) * adaptedRateUpper m :=
    mul_nonneg (Nat.cast_nonneg _) (adaptedRateUpper_positive m).le
  calc
    (phaseNeighborCount m : ℝ) * adaptedRateUpper m ≤
        (phaseConfigurationCount m : ℝ) *
          ((phaseNeighborCount m : ℝ) * adaptedRateUpper m) := by
      nlinarith
    _ ≤ 1 + (phaseConfigurationCount m : ℝ) *
        (phaseNeighborCount m : ℝ) * adaptedRateUpper m := by
      ring_nf
      linarith

theorem adaptedPhaseAtomMinorant_le_direct (m : ℕ) :
    adaptedPhaseAtomMinorant m ≤ directAdaptedAtomMinorant m := by
  unfold adaptedPhaseAtomMinorant directAdaptedAtomMinorant
  apply ENNReal.ofReal_le_ofReal
  exact div_le_div_of_nonneg_left (adaptedRateLower_positive m).le
    (directAdaptedExitUpper_positive m)
    (directAdaptedExitUpper_le_clockUpper m)

theorem directAdaptedAtomMinorant_le_one (m : ℕ) :
    directAdaptedAtomMinorant m ≤ 1 := by
  have hcap : -adaptedCouplingL1Cap m ≤ adaptedCouplingL1Cap m := by
    linarith [adaptedCouplingL1Cap_nonnegative m]
  have hrate : adaptedRateLower m ≤ adaptedRateUpper m := by
    unfold adaptedRateLower adaptedRateUpper
    exact mul_le_mul_of_nonneg_left (Real.exp_le_exp.mpr hcap)
      phaseRatePrefactor_positive.le
  have hdenominator : adaptedRateLower m ≤ directAdaptedExitUpper m := by
    unfold directAdaptedExitUpper phaseNeighborCount
    have hcount : (1 : ℝ) ≤ (4 * m + 4 : ℕ) := by
      exact_mod_cast (by omega : 1 ≤ 4 * m + 4)
    exact hrate.trans (le_mul_of_one_le_left
      (adaptedRateUpper_positive m).le (by exact_mod_cast hcount))
  unfold directAdaptedAtomMinorant
  rw [← ENNReal.ofReal_one]
  apply ENNReal.ofReal_le_ofReal
  exact (div_le_one (directAdaptedExitUpper_positive m)).2 hdenominator

/-! ## Variable-length genuine target-safe routes -/

/-- Read a graph walk as a finite path with exactly one coordinate per walk
vertex. -/
def walkFinitePath {m : ℕ} {start target : PhaseState m}
    (walk : (phaseConfigurationGraph m).Walk start target) :
    FinitePath (PhaseState m) walk.length :=
  fun index ↦ walk.getVert index.val

@[simp]
theorem walkFinitePath_zero {m : ℕ} {start target : PhaseState m}
    (walk : (phaseConfigurationGraph m).Walk start target) :
    walkFinitePath walk 0 = start := by
  simp [walkFinitePath]

@[simp]
theorem walkFinitePath_last {m : ℕ} {start target : PhaseState m}
    (walk : (phaseConfigurationGraph m).Walk start target) :
    walkFinitePath walk (Fin.last walk.length) = target := by
  simp [walkFinitePath]

theorem walkFinitePath_step {m : ℕ} {start target : PhaseState m}
    (walk : (phaseConfigurationGraph m).Walk start target)
    (index : Fin walk.length) :
    (phaseConfigurationGraph m).Adj
      (walkFinitePath walk index.castSucc)
      (walkFinitePath walk index.succ) := by
  exact walk.adj_getVert_succ index.isLt

/-- A target-safe direct route has no padding and no self edge.  `lastEdge`
names the final genuine edge so the accepted write is located without any
fixed-length arithmetic. -/
structure GenuineCompletionRoute (m : ℕ) (start target : PhaseState m) where
  steps : ℕ
  steps_pos : 0 < steps
  steps_le : steps ≤ phaseRouteLength m
  path : FinitePath (PhaseState m) steps
  initial : path 0 = start
  step : ∀ index : Fin steps,
    (phaseConfigurationGraph m).Adj
      (path index.castSucc) (path index.succ)
  lastEdge : Fin steps
  lastEdge_is_last : lastEdge.val + 1 = steps
  prefinal_avoids : ∀ index : Fin steps,
    index.val + 1 < steps → path index.succ ≠ target
  final_before_ne : path lastEdge.castSucc ≠ target
  final_after : path lastEdge.succ = target

/-- Every start phase reaches the selected destination by a positive number
of genuine nearest-neighbor edges.  A start already at the destination uses
the genuine two-edge leave-return walk; otherwise loop erasure supplies a
simple path that cannot touch the destination early. -/
noncomputable def genuineCompletionRoute (m : ℕ)
    (start target : PhaseState m) : GenuineCompletionRoute m start target := by
  classical
  by_cases heq : start = target
  · subst start
    let walk := leaveReturnPhaseWalk target (leftBoundary m)
    let lastEdge : Fin walk.length := ⟨1, by simp [walk]⟩
    refine
      { steps := walk.length
        steps_pos := by simp [walk]
        steps_le := by simp [walk, phaseRouteLength]
        path := walkFinitePath walk
        initial := walkFinitePath_zero walk
        step := walkFinitePath_step walk
        lastEdge := lastEdge
        lastEdge_is_last := by simp [lastEdge, walk]
        prefinal_avoids := ?_
        final_before_ne := ?_
        final_after := ?_ }
    · intro index hpre
      have hindex : index.val = 0 := by
        simp [walk] at hpre
        omega
      have hvertex : walk.getVert 1 =
          forwardPhaseNeighbor target (leftBoundary m) := by
        simpa [walk] using
          leaveReturnPhaseWalk_penultimate target (leftBoundary m)
      change walk.getVert (index.val + 1) ≠ target
      rw [hindex, hvertex]
      exact forwardPhaseNeighbor_ne target (leftBoundary m)
    · change walk.getVert lastEdge.val ≠ target
      have hvertex : walk.getVert 1 =
          forwardPhaseNeighbor target (leftBoundary m) := by
        simpa [walk] using
          leaveReturnPhaseWalk_penultimate target (leftBoundary m)
      rw [show lastEdge.val = 1 by rfl, hvertex]
      exact forwardPhaseNeighbor_ne target (leftBoundary m)
    · change walk.getVert (lastEdge.val + 1) = target
      have hlast : lastEdge.val + 1 = walk.length := by simp [lastEdge, walk]
      rw [hlast]
      simp
  · let walk : (phaseConfigurationGraph m).Walk start target :=
      Classical.choose (phase_path_linear start target)
    have hwalk := Classical.choose_spec (phase_path_linear start target)
    have hpath : walk.IsPath := hwalk.1
    have hbounded : walk.length ≤ phaseRouteLength m := by
      simpa [phaseRouteLength] using hwalk.2
    have hpositive : 0 < walk.length := by
      by_contra hzero
      apply heq
      exact walk.eq_of_length_eq_zero (by omega)
    let lastEdge : Fin walk.length := ⟨walk.length - 1, by omega⟩
    refine
      { steps := walk.length
        steps_pos := hpositive
        steps_le := hbounded
        path := walkFinitePath walk
        initial := walkFinitePath_zero walk
        step := walkFinitePath_step walk
        lastEdge := lastEdge
        lastEdge_is_last := by dsimp [lastEdge]; omega
        prefinal_avoids := ?_
        final_before_ne := ?_
        final_after := ?_ }
    · intro index hpre
      change walk.getVert (index.val + 1) ≠ target
      exact phasePath_avoids_end_before_last hpath _ hpre
    · change walk.getVert lastEdge.val ≠ target
      exact phasePath_avoids_end_before_last hpath _ lastEdge.isLt
    · change walk.getVert (lastEdge.val + 1) = target
      rw [show lastEdge.val + 1 = walk.length by
        dsimp [lastEdge]; omega]
      simp

/-- The current adapted write target equipped with its genuine direct route. -/
noncomputable def adaptedGenuineCompletionRoute {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    GenuineCompletionRoute m state.phase
      (destinationPhase (currentTask state hactive)) :=
  genuineCompletionRoute m state.phase
    (destinationPhase (currentTask state hactive))

/-- Number of genuine direct jumps used by the first arbitrary-phase route. -/
noncomputable def directFirstRouteLength {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) : ℕ :=
  (adaptedGenuineCompletionRoute state hactive).steps

theorem directFirstRouteLength_pos {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    0 < directFirstRouteLength state hactive :=
  (adaptedGenuineCompletionRoute state hactive).steps_pos

theorem directFirstRouteLength_le {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    directFirstRouteLength state hactive ≤ phaseRouteLength m :=
  (adaptedGenuineCompletionRoute state hactive).steps_le

/-! ## Lift the genuine route to direct joint-state jumps -/

noncomputable def directOneStageSuccessor {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) : CanonicalJointState m :=
  let task := currentTask state hactive
  let route := adaptedGenuineCompletionRoute state hactive
  let source := phaseOnlyState state (route.path route.lastEdge.castSucc)
  advance (jointLaw m) (some task) source (destinationPhase task)

noncomputable def directOneStagePath {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    FinitePath (CanonicalJointState m) (directFirstRouteLength state hactive) :=
  let route := adaptedGenuineCompletionRoute state hactive
  fun index ↦
    if index = Fin.last route.steps then
      directOneStageSuccessor state hactive
    else phaseOnlyState state (route.path index)

theorem directRoute_lastEdge_succ {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    (adaptedGenuineCompletionRoute state hactive).lastEdge.succ =
      Fin.last (directFirstRouteLength state hactive) := by
  apply Fin.ext
  exact (adaptedGenuineCompletionRoute state hactive).lastEdge_is_last

theorem directOneStagePath_before {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive)) :
    directOneStagePath state hactive index.castSucc =
      phaseOnlyState state
        ((adaptedGenuineCompletionRoute state hactive).path index.castSucc) := by
  unfold directOneStagePath
  rw [if_neg]
  intro heq
  have hval := congrArg Fin.val heq
  simp only [Fin.val_castSucc, Fin.val_last] at hval
  have hi : index.val <
      (adaptedGenuineCompletionRoute state hactive).steps := by
    simp [directFirstRouteLength]
  omega

theorem directOneStagePath_after_of_not_final {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive))
    (hindex : index ≠
      (adaptedGenuineCompletionRoute state hactive).lastEdge) :
    directOneStagePath state hactive index.succ =
      phaseOnlyState state
        ((adaptedGenuineCompletionRoute state hactive).path index.succ) := by
  unfold directOneStagePath
  rw [if_neg]
  intro heq
  apply hindex
  apply Fin.ext
  have hval := congrArg Fin.val heq
  simp only [Fin.val_succ, Fin.val_last] at hval
  have hlast :=
    (adaptedGenuineCompletionRoute state hactive).lastEdge_is_last
  omega

theorem directOneStagePath_after_final {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    directOneStagePath state hactive
        (adaptedGenuineCompletionRoute state hactive).lastEdge.succ =
      directOneStageSuccessor state hactive := by
  unfold directOneStagePath
  rw [if_pos]
  exact directRoute_lastEdge_succ state hactive

@[simp]
theorem directOneStagePath_initial {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    directOneStagePath state hactive 0 = state := by
  let first : Fin (directFirstRouteLength state hactive) :=
    ⟨0, directFirstRouteLength_pos state hactive⟩
  have hzero :
      (0 : Fin (directFirstRouteLength state hactive + 1)) = first.castSucc := by
    apply Fin.ext
    rfl
  rw [hzero, directOneStagePath_before]
  have hfirst :
      (adaptedGenuineCompletionRoute state hactive).path first.castSucc =
        state.phase := by
    rw [← hzero]
    exact (adaptedGenuineCompletionRoute state hactive).initial
  rw [hfirst]
  exact phaseOnlyState_self state

@[simp]
theorem directOneStagePath_terminalState {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    terminalState (directOneStagePath state hactive) =
      directOneStageSuccessor state hactive := by
  simp [terminalState, directOneStagePath, directFirstRouteLength]

theorem directOneStageSuccessor_phase {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    (directOneStageSuccessor state hactive).phase =
      destinationPhase (currentTask state hactive) := by
  let task := currentTask state hactive
  let route := adaptedGenuineCompletionRoute state hactive
  let source := phaseOnlyState state (route.path route.lastEdge.castSucc)
  unfold directOneStageSuccessor
  change (advance (jointLaw m) (some task) source
      (destinationPhase task)).phase = destinationPhase task
  apply advance_phase_of_not_terminal
  simpa [source] using hactive

theorem directOneStageSuccessor_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    ActualFieldAdapted m (directOneStageSuccessor state hactive) := by
  let task := currentTask state hactive
  let route := adaptedGenuineCompletionRoute state hactive
  let source := phaseOnlyState state (route.path route.lastEdge.castSucc)
  have hsource : ActualFieldAdapted m source :=
    phaseOnlyState_actualFieldAdapted hadapted _
  have hpolicy : policyAt (jointLaw m) source = some task :=
    phaseOnlyState_policy hadapted hactive _
  unfold directOneStageSuccessor
  change ActualFieldAdapted m
    (advance (jointLaw m) (some task) source (destinationPhase task))
  rw [← hpolicy]
  exact actualFieldAdapted_advance hsource (destinationPhase task)

theorem directOneStageSuccessor_count {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    (directOneStageSuccessor state hactive).history.count =
      state.history.count + 1 := by
  let task := currentTask state hactive
  let route := adaptedGenuineCompletionRoute state hactive
  let source := phaseOnlyState state (route.path route.lastEdge.castSucc)
  have hsourceActive : ¬ source.history.Terminal := by
    simpa [source] using hactive
  have hpolicy : some task = policyAt (jointLaw m) source :=
    (phaseOnlyState_policy hadapted hactive _).symm
  have hself : destinationPhase task ≠ source.phase := by
    change destinationPhase task ≠ route.path route.lastEdge.castSucc
    exact route.final_before_ne.symm
  have hadmissible : (jointLaw m).admissible
      (preCoupling (jointLaw m) source) (some task) source.phase
        (destinationPhase task) := by
    change writeAdmissible (preCoupling (jointLaw m) source) (some task)
      source.phase (destinationPhase task)
    refine ⟨?_, rfl, ?_⟩
    · exact phaseOnlyState_policy hadapted hactive _
    · have hmove := route.step route.lastEdge
      rw [route.final_after] at hmove
      exact hmove
  unfold directOneStageSuccessor
  change (advance (jointLaw m) (some task) source
      (destinationPhase task)).history.count = state.history.count + 1
  simpa [source] using
    count_advance_of_actual (jointLaw m) (some task) source
      (destinationPhase task) hsourceActive hself hpolicy hadmissible

theorem directOneStageSuccessor_sourceAligned {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    SourceAligned m (directOneStageSuccessor state hactive) := by
  intro hsuccessorActive
  rw [directOneStageSuccessor_phase state hactive]
  apply destinationPhase_eq_sourcePhase_of_succ
  simp only [currentTask_val,
    directOneStageSuccessor_count hadapted hactive]

theorem directOneStagePath_before_history {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive)) :
    (directOneStagePath state hactive index.castSucc).history =
      state.history := by
  rw [directOneStagePath_before]
  rfl

theorem directOneStagePath_before_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive)) :
    ActualFieldAdapted m
      (directOneStagePath state hactive index.castSucc) := by
  rw [directOneStagePath_before]
  exact phaseOnlyState_actualFieldAdapted hadapted _

/-- Every edge of the lifted first route is exactly the policy-selected
advance of one genuine phase neighbor. -/
theorem directOneStagePath_transition {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive)) :
    directOneStagePath state hactive index.succ =
      advance (jointLaw m)
        (policyAt (jointLaw m)
          (directOneStagePath state hactive index.castSucc))
        (directOneStagePath state hactive index.castSucc)
        ((adaptedGenuineCompletionRoute state hactive).path index.succ) := by
  by_cases hfinal : index =
      (adaptedGenuineCompletionRoute state hactive).lastEdge
  · subst index
    calc
      directOneStagePath state hactive
          (adaptedGenuineCompletionRoute state hactive).lastEdge.succ =
          directOneStageSuccessor state hactive :=
        directOneStagePath_after_final state hactive
      _ = advance (jointLaw m)
          (policyAt (jointLaw m)
            (directOneStagePath state hactive
              (adaptedGenuineCompletionRoute state hactive).lastEdge.castSucc))
          (directOneStagePath state hactive
            (adaptedGenuineCompletionRoute state hactive).lastEdge.castSucc)
          ((adaptedGenuineCompletionRoute state hactive).path
            (adaptedGenuineCompletionRoute state hactive).lastEdge.succ) := by
        have hbefore : directOneStagePath state hactive
            (adaptedGenuineCompletionRoute state hactive).lastEdge.castSucc =
            phaseOnlyState state
              ((adaptedGenuineCompletionRoute state hactive).path
                (adaptedGenuineCompletionRoute state hactive).lastEdge.castSucc) :=
          directOneStagePath_before state hactive
            (adaptedGenuineCompletionRoute state hactive).lastEdge
        rw [hbefore]
        unfold directOneStageSuccessor
        dsimp only
        rw [phaseOnlyState_policy hadapted hactive]
        rw [(adaptedGenuineCompletionRoute state hactive).final_after]
  · rw [directOneStagePath_after_of_not_final state hactive index hfinal,
      directOneStagePath_before]
    have hpolicy : policyAt (jointLaw m)
        (phaseOnlyState state
          ((adaptedGenuineCompletionRoute state hactive).path index.castSucc)) =
        some (currentTask state hactive) :=
      phaseOnlyState_policy hadapted hactive _
    rw [hpolicy]
    have hpre : index.val + 1 <
        (adaptedGenuineCompletionRoute state hactive).steps := by
      have hlast :=
        (adaptedGenuineCompletionRoute state hactive).lastEdge_is_last
      have hi : index.val <
          (adaptedGenuineCompletionRoute state hactive).steps := by
        simp [directFirstRouteLength]
      by_contra hnot
      apply hfinal
      apply Fin.ext
      omega
    have htarget :
        (adaptedGenuineCompletionRoute state hactive).path index.succ ≠
        destinationPhase (currentTask state hactive) :=
      (adaptedGenuineCompletionRoute state hactive).prefinal_avoids index hpre
    have hsourceActive : ¬
        (phaseOnlyState state
          ((adaptedGenuineCompletionRoute state hactive).path
            index.castSucc)).history.Terminal := by
      simpa using hactive
    have hmove := (adaptedGenuineCompletionRoute state hactive).step index
    have hinadmissible : ¬ (jointLaw m).admissible
        (preCoupling (jointLaw m)
          (phaseOnlyState state
            ((adaptedGenuineCompletionRoute state hactive).path
              index.castSucc)))
        (some (currentTask state hactive))
        (phaseOnlyState state
          ((adaptedGenuineCompletionRoute state hactive).path
            index.castSucc)).phase
        ((adaptedGenuineCompletionRoute state hactive).path index.succ) := by
      change ¬ writeAdmissible _ (some (currentTask state hactive)) _ _
      intro hadmissible
      exact htarget hadmissible.2.1
    exact (advance_of_inadmissible (jointLaw m)
      (some (currentTask state hactive))
      (phaseOnlyState state
        ((adaptedGenuineCompletionRoute state hactive).path index.castSucc))
      ((adaptedGenuineCompletionRoute state hactive).path index.succ)
      hsourceActive hmove.ne.symm
      hinadmissible).symm

theorem directOneStagePath_edge_minorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (directFirstRouteLength state hactive)) :
    directAdaptedAtomMinorant m ≤
      directJumpRow m (directOneStagePath state hactive index.castSucc)
        (directOneStagePath state hactive index.succ) := by
  rw [directOneStagePath_transition hadapted hactive index]
  apply directAdaptedAtomMinorant_le_jumpRow_advance
  · exact directOneStagePath_before_actualFieldAdapted
      hadapted hactive index
  · rw [directOneStagePath_before_history]
    exact hactive
  · rw [directOneStagePath_before]
    exact (adaptedGenuineCompletionRoute state hactive).step index

theorem directOneStagePath_mass_lower {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    directAdaptedAtomMinorant m ^ directFirstRouteLength state hactive ≤
      finitePathPMF (directJumpRow m) state
        (directFirstRouteLength state hactive)
        (directOneStagePath state hactive) := by
  apply finitePathPMF_pow_le
  · exact directOneStagePath_initial state hactive
  · exact directOneStagePath_edge_minorant hadapted hactive

theorem directOneStagePath_mass_le_successor {m : ℕ}
    (state : CanonicalJointState m)
    (hactive : ¬ state.history.Terminal) :
    finitePathPMF (directJumpRow m) state
        (directFirstRouteLength state hactive)
        (directOneStagePath state hactive) ≤
      iteratePMF (directJumpRow m) state
        (directFirstRouteLength state hactive)
        (directOneStageSuccessor state hactive) := by
  let pathDistribution := finitePathPMF (directJumpRow m) state
    (directFirstRouteLength state hactive)
  calc
    pathDistribution (directOneStagePath state hactive) =
        (if directOneStageSuccessor state hactive =
            terminalState (directOneStagePath state hactive) then
          pathDistribution (directOneStagePath state hactive) else 0) := by
      rw [directOneStagePath_terminalState]
      simp
    _ ≤ ∑' candidate,
        if directOneStageSuccessor state hactive = terminalState candidate then
          pathDistribution candidate else 0 :=
      ENNReal.le_tsum (directOneStagePath state hactive)
    _ = (pathDistribution.map terminalState)
        (directOneStageSuccessor state hactive) := by
      rw [PMF.map_apply]
      apply tsum_congr
      intro candidate
      by_cases h : directOneStageSuccessor state hactive =
          terminalState candidate <;> simp [h]
    _ = iteratePMF (directJumpRow m) state
        (directFirstRouteLength state hactive)
        (directOneStageSuccessor state hactive) := by
      rw [FinitePushedRateJumpProcessClock.finitePathPMF_map_terminalState]

theorem directOneStageSuccessor_atom_lower {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    directAdaptedAtomMinorant m ^ directFirstRouteLength state hactive ≤
      iteratePMF (directJumpRow m) state
        (directFirstRouteLength state hactive)
        (directOneStageSuccessor state hactive) :=
  (directOneStagePath_mass_lower hadapted hactive).trans
    (directOneStagePath_mass_le_successor state hactive)

/-! ## Aligned genuine one-edge tail -/

/-- Compose two selected endpoint atoms for the direct jump row. -/
theorem directIteratePMF_atom_mul_le {m : ℕ}
    {initial middle final : CanonicalJointState m}
    {first second : ℕ} {firstMass secondMass : ℝ≥0∞}
    (hfirst : firstMass ≤
      iteratePMF (directJumpRow m) initial first middle)
    (hsecond : secondMass ≤
      iteratePMF (directJumpRow m) middle second final) :
    firstMass * secondMass ≤
      iteratePMF (directJumpRow m) initial (first + second) final := by
  rw [iteratePMF_add, PMF.bind_apply]
  exact (mul_le_mul hfirst hsecond bot_le bot_le).trans
    (ENNReal.le_tsum middle)

/-- A terminal state is pure under every number of direct jump rows. -/
theorem iterateDirectJumpRow_terminal {m : ℕ}
    (state : CanonicalJointState m) (hterminal : state.history.Terminal) :
    ∀ steps, iteratePMF (directJumpRow m) state steps = PMF.pure state := by
  have hrow : directJumpRow m state = PMF.pure state :=
    RateSystem.jumpRow_stopped (directJointRateSystem m) hterminal
  intro steps
  induction steps with
  | zero => rfl
  | succ steps ih =>
      rw [iteratePMF_succ, ih, PMF.pure_bind, hrow]

/-- A source-aligned adapted state accepts its current canonical destination
in one genuine direct jump, with the direct atom minorant. -/
theorem alignedSuccessor_directAtomMinorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state)
    (hactive : ¬ state.history.Terminal) :
    directAdaptedAtomMinorant m ≤
      directJumpRow m state (alignedSuccessor state hactive) := by
  unfold alignedSuccessor
  rw [← adapted_policy_currentTask hadapted hactive]
  apply directAdaptedAtomMinorant_le_jumpRow_advance hadapted hactive
  simpa [phaseConfigurationGraph, haligned hactive] using
    source_to_destination_supported (currentTask state hactive)

/-- From an aligned adapted state, each nonterminal direct row performs one
accepted write.  Pure terminal rows are the only padding rows. -/
theorem directAlignedTicks_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state) :
    ∀ ticks : ℕ, ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ SourceAligned m final ∧
      (final.history.Terminal ∨
        state.history.count + ticks ≤ final.history.count) ∧
      directAdaptedAtomMinorant m ^ ticks ≤
        iteratePMF (directJumpRow m) state ticks final := by
  intro ticks
  induction ticks with
  | zero =>
      refine ⟨state, hadapted, haligned, Or.inr (by simp), ?_⟩
      simp
  | succ ticks ih =>
      obtain ⟨middle, hmiddleAdapted, hmiddleAligned, hmiddleProgress,
          hmiddleMass⟩ := ih
      by_cases hmiddleTerminal : middle.history.Terminal
      · refine ⟨middle, hmiddleAdapted, hmiddleAligned,
          Or.inl hmiddleTerminal, ?_⟩
        have hstay : directAdaptedAtomMinorant m ≤
            iteratePMF (directJumpRow m) middle 1 middle := by
          rw [iterateDirectJumpRow_terminal middle hmiddleTerminal]
          simpa using directAdaptedAtomMinorant_le_one m
        simpa [pow_succ] using
          (directIteratePMF_atom_mul_le hmiddleMass hstay)
      · let final := alignedSuccessor middle hmiddleTerminal
        have hfinalAdapted : ActualFieldAdapted m final :=
          alignedSuccessor_actualFieldAdapted hmiddleAdapted hmiddleTerminal
        have hfinalAligned : SourceAligned m final :=
          alignedSuccessor_sourceAligned hmiddleAdapted hmiddleAligned
            hmiddleTerminal
        have hfinalCount : final.history.count = middle.history.count + 1 :=
          alignedSuccessor_count hmiddleAdapted hmiddleAligned hmiddleTerminal
        have hstep : directAdaptedAtomMinorant m ≤
            iteratePMF (directJumpRow m) middle 1 final := by
          simpa [iteratePMF, final] using
            alignedSuccessor_directAtomMinorant hmiddleAdapted
              hmiddleAligned hmiddleTerminal
        refine ⟨final, hfinalAdapted, hfinalAligned, ?_, ?_⟩
        · right
          rcases hmiddleProgress with hbad | hcount
          · exact False.elim (hmiddleTerminal hbad)
          · omega
        · simpa [pow_succ] using
            (directIteratePMF_atom_mul_le hmiddleMass hstep)

/-- At most `m` aligned genuine jump opportunities fill every remaining
record slot.  If capacity fills earlier, only pure terminal rows remain. -/
theorem directAlignedCompletionTail_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state) :
    ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ final.history.Terminal ∧
      directAdaptedAtomMinorant m ^ m ≤
        iteratePMF (directJumpRow m) state m final := by
  obtain ⟨final, hfinalAdapted, _hfinalAligned, hprogress, hmass⟩ :=
    directAlignedTicks_witness state hadapted haligned m
  have hterminal : final.history.Terminal := by
    rcases hprogress with hterminal | hcount
    · exact hterminal
    · rw [ExactHistory.Terminal]
      have hbudget := ExactHistory.count_le_budget final.history
      omega
  exact ⟨final, hfinalAdapted, hterminal, hmass⟩

/-! ## Exact direct completion block -/

/-- The direct proof uses the same linear worst-case horizon, but reaches
terminality at a state-dependent earlier time and only then pads. -/
def directCompletionBlockLength (m : ℕ) : ℕ :=
  linearCompletionBlockLength m

theorem directCompletionBlockLength_eq (m : ℕ) :
    directCompletionBlockLength m = 5 * m + 4 := by
  exact linearCompletionBlockLength_eq m

theorem directCompletionBlockLength_pos (m : ℕ) :
    0 < directCompletionBlockLength m := by
  exact linearCompletionBlockLength_pos m

/-- Uniform direct-jump block success probability. -/
noncomputable def directCompletionEpsilon (m : ℕ) : ℝ≥0∞ :=
  directAdaptedAtomMinorant m ^ directCompletionBlockLength m

theorem directCompletionEpsilon_positive (m : ℕ) :
    0 < directCompletionEpsilon m := by
  unfold directCompletionEpsilon
  exact ENNReal.pow_pos (directAdaptedAtomMinorant_positive m) _

theorem directCompletionEpsilon_le_one (m : ℕ) :
    directCompletionEpsilon m ≤ 1 := by
  unfold directCompletionEpsilon
  exact pow_le_one₀ bot_le (directAdaptedAtomMinorant_le_one m)

/-- Every adapted state has a terminal endpoint atom at the exact linear
horizon.  A nonterminal state first follows a variable-length genuine route,
then aligned one-edge writes, then pure terminal padding. -/
theorem directFullCompletionBlock_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state) :
    ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ final.history.Terminal ∧
      directCompletionEpsilon m ≤
        iteratePMF (directJumpRow m) state
          (directCompletionBlockLength m) final := by
  by_cases hterminal : state.history.Terminal
  · refine ⟨state, hadapted, hterminal, ?_⟩
    rw [iterateDirectJumpRow_terminal state hterminal]
    simpa using directCompletionEpsilon_le_one m
  · let middle := directOneStageSuccessor state hterminal
    have hmiddleAdapted : ActualFieldAdapted m middle :=
      directOneStageSuccessor_actualFieldAdapted hadapted hterminal
    have hmiddleAligned : SourceAligned m middle :=
      directOneStageSuccessor_sourceAligned hadapted hterminal
    obtain ⟨final, hfinalAdapted, hfinalTerminal, htailMass⟩ :=
      directAlignedCompletionTail_witness middle hmiddleAdapted hmiddleAligned
    refine ⟨final, hfinalAdapted, hfinalTerminal, ?_⟩
    have hfirstMass :
        directAdaptedAtomMinorant m ^ directFirstRouteLength state hterminal ≤
          iteratePMF (directJumpRow m) state
            (directFirstRouteLength state hterminal) middle := by
      simpa [middle] using
        directOneStageSuccessor_atom_lower hadapted hterminal
    have hrouteTail : directAdaptedAtomMinorant m ^
          (directFirstRouteLength state hterminal + m) ≤
        iteratePMF (directJumpRow m) state
          (directFirstRouteLength state hterminal + m) final := by
      simpa [pow_add] using
        (directIteratePMF_atom_mul_le hfirstMass htailMass)
    have helapsed : directFirstRouteLength state hterminal + m ≤
        directCompletionBlockLength m := by
      unfold directCompletionBlockLength linearCompletionBlockLength
      exact Nat.add_le_add_right
        (directFirstRouteLength_le state hterminal) m
    let extra := directCompletionBlockLength m -
      (directFirstRouteLength state hterminal + m)
    have hstay : directAdaptedAtomMinorant m ^ extra ≤
        iteratePMF (directJumpRow m) final extra final := by
      rw [iterateDirectJumpRow_terminal final hfinalTerminal]
      simpa using pow_le_one₀ bot_le (directAdaptedAtomMinorant_le_one m)
    have hfull := directIteratePMF_atom_mul_le hrouteTail hstay
    have hsum : directFirstRouteLength state hterminal + m + extra =
        directCompletionBlockLength m := by
      dsimp [extra]
      exact Nat.add_sub_of_le helapsed
    rw [← pow_add, hsum] at hfull
    simpa [directCompletionEpsilon] using hfull

/-- Finite-block certificate for the genuine no-active-self direct row. -/
noncomputable def directActualFieldAbsorptionCertificate (m : ℕ) :
    Certificate (directJumpRow m) (ActualFieldAdapted m)
      (fun state : CanonicalJointState m ↦ state.history.Terminal) where
  blockLength := directCompletionBlockLength m
  blockLength_pos := directCompletionBlockLength_pos m
  epsilon := directCompletionEpsilon m
  epsilon_pos := directCompletionEpsilon_positive m
  epsilon_le_one := directCompletionEpsilon_le_one m
  terminal_absorbing := fun state hterminal ↦
    RateSystem.jumpRow_stopped (directJointRateSystem m) hterminal
  good_closed := fun {_ _} hadapted hpositive ↦
    actualFieldAdapted_directJumpRow_closed hadapted hpositive
  block_success := by
    intro state hadapted _hactive
    obtain ⟨final, _hfinalAdapted, hterminal, hmass⟩ :=
      directFullCompletionBlock_witness state hadapted
    exact hmass.trans
      (terminalAtom_le_predicateMass
        (iteratePMF (directJumpRow m) state
          (directCompletionBlockLength m)) final hterminal)

/-- Geometric failure tail at direct-jump block boundaries. -/
theorem directTerminalFailure_blocks_le (m blocks : ℕ) :
    predicateMass
        (fun state : CanonicalJointState m ↦ ¬ state.history.Terminal)
        (iteratePMF (directJumpRow m) (canonicalState m 0)
          (blocks * directCompletionBlockLength m)) ≤
      (1 - directCompletionEpsilon m) ^ blocks := by
  simpa [directActualFieldAbsorptionCertificate,
    Certificate.failureRatio] using
    Certificate.survival_blocks_le_pow
      (directActualFieldAbsorptionCertificate m)
      (canonical_initial_actualFieldAdapted m) blocks

/-! ## All-time direct skeleton and true jump-count clock -/

/-- The true completion-clock lintegral under the direct skeleton is bounded
by the independently iterated nonterminal occupation tail. -/
theorem directCompletionClock_lintegral_le_expectedClockTail {m : ℕ}
    (initial : CanonicalJointState m) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial ≤
      Certificate.expectedClockTail (row := directJumpRow m)
        (Terminal := fun state : CanonicalJointState m ↦
          state.history.Terminal) initial := by
  classical
  have hmeasurable (steps : ℕ) :
      Measurable (nonterminalClockIndicator
        (Phase := PhaseState m) (Action := Action m)
        (budget := m) steps) := by
    change Measurable (fun skeleton : ℕ → CanonicalJointState m ↦
      if ¬ (skeleton steps).history.Terminal then (1 : ℝ≥0∞) else 0)
    exact (Measurable.of_discrete : Measurable
      (fun state : CanonicalJointState m ↦
        if ¬ state.history.Terminal then (1 : ℝ≥0∞) else 0)).comp
          (measurable_pi_apply steps)
  have hset (steps : ℕ) : MeasurableSet
      {skeleton : ℕ → CanonicalJointState m |
        ¬ (skeleton steps).history.Terminal} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {state : CanonicalJointState m |
        ¬ state.history.Terminal}).preimage (measurable_pi_apply steps)
  calc
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) initial ≤
        ∫⁻ skeleton, ∑' steps : ℕ,
          nonterminalClockIndicator steps skeleton
            ∂skeletonMeasure (directJointRateSystem m) initial :=
      lintegral_mono completionClock_toENNReal_le_nonterminal_tsum
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, nonterminalClockIndicator steps skeleton
          ∂skeletonMeasure (directJointRateSystem m) initial :=
      lintegral_tsum fun steps ↦ (hmeasurable steps).aemeasurable
    _ = ∑' steps : ℕ,
        skeletonMeasure (directJointRateSystem m) initial
          {skeleton | ¬ (skeleton steps).history.Terminal} := by
      congr 1
      funext steps
      have hindicator : nonterminalClockIndicator
          (Phase := PhaseState m) (Action := Action m) (budget := m) steps =
          {skeleton : ℕ → CanonicalJointState m |
            ¬ (skeleton steps).history.Terminal}.indicator 1 := by
        funext skeleton
        by_cases hterminal : (skeleton steps).history.Terminal <;>
          simp [nonterminalClockIndicator, hterminal]
      rw [hindicator, lintegral_indicator_one (hset steps)]
    _ = Certificate.expectedClockTail (row := directJumpRow m)
        (Terminal := fun state : CanonicalJointState m ↦
          state.history.Terminal) initial := by
      unfold Certificate.expectedClockTail
      congr 1
      funext steps
      change skeletonMeasure (directJointRateSystem m) initial
          {skeleton |
            ¬ (directJointRateSystem m).stopped (skeleton steps)} =
        predicateMass
          (fun state ↦ ¬ (directJointRateSystem m).stopped state)
          (iteratePMF (directJointRateSystem m).jumpRow initial steps)
      exact skeleton_nonstopped_coordinate_exact
        (directJointRateSystem m) initial steps

/-- Closed expected genuine-jump-count bound. -/
theorem directCompletionClock_expectation_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0) ≤
      (directCompletionBlockLength m : ℝ≥0∞) *
        (directCompletionEpsilon m)⁻¹ := by
  have hbound :=
    (directCompletionClock_lintegral_le_expectedClockTail
      (canonicalState m 0)).trans
      (Certificate.expectedClockTail_le
        (directActualFieldAbsorptionCertificate m)
        (canonical_initial_actualFieldAdapted m))
  calc
    _ ≤ (directCompletionBlockLength m : ℝ≥0∞) *
        (1 - (directActualFieldAbsorptionCertificate m).failureRatio)⁻¹ :=
      hbound
    _ = (directCompletionBlockLength m : ℝ≥0∞) *
        (directCompletionEpsilon m)⁻¹ := by
      congr 1
      unfold Certificate.failureRatio
      change (1 - (1 - directCompletionEpsilon m))⁻¹ =
        (directCompletionEpsilon m)⁻¹
      rw [ENNReal.sub_sub_cancel ENNReal.one_ne_top
        (directCompletionEpsilon_le_one m)]

theorem directCompletionClock_expectation_lt_top (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0) < ∞ :=
  lt_of_le_of_lt
    (directCompletionClock_lintegral_le_expectedClockTail
      (canonicalState m 0))
    (Certificate.expectedClockTail_lt_top
      (directActualFieldAbsorptionCertificate m)
      (canonical_initial_actualFieldAdapted m))

/-- The stopped direct skeleton reaches full record capacity almost surely. -/
theorem directSkeleton_eventually_terminal (m : ℕ) :
    skeletonMeasure (directJointRateSystem m) (canonicalState m 0)
      {skeleton | completionClock skeleton = ⊤} = 0 := by
  let certificate := directActualFieldAbsorptionCertificate m
  let initial := canonicalState m 0
  let never := {skeleton : ℕ → CanonicalJointState m |
    completionClock skeleton = ⊤}
  have hle (blocks : ℕ) :
      skeletonMeasure (directJointRateSystem m) initial never ≤
        certificate.failureRatio ^ blocks := by
    calc
      skeletonMeasure (directJointRateSystem m) initial never ≤
          skeletonMeasure (directJointRateSystem m) initial
            {skeleton |
              ¬ (skeleton (blocks * certificate.blockLength)).history.Terminal} := by
                apply measure_mono
                intro skeleton hnever
                apply completionClock_gt_subset_nonterminal
                change completionClock skeleton = ⊤ at hnever
                change (blocks * certificate.blockLength : ℕ∞) <
                  completionClock skeleton
                rw [hnever]
                exact WithTop.mul_lt_top (ENat.coe_lt_top _)
                  (ENat.coe_lt_top _)
      _ = predicateMass
          (fun state : CanonicalJointState m ↦
            ¬ state.history.Terminal)
          (iteratePMF (directJumpRow m) initial
            (blocks * certificate.blockLength)) := by
              change skeletonMeasure (directJointRateSystem m) initial
                  {skeleton | ¬ (directJointRateSystem m).stopped
                    (skeleton (blocks * certificate.blockLength))} =
                predicateMass
                  (fun state ↦ ¬ (directJointRateSystem m).stopped state)
                  (iteratePMF (directJointRateSystem m).jumpRow initial
                    (blocks * certificate.blockLength))
              exact skeleton_nonstopped_coordinate_exact
                (directJointRateSystem m) initial
                (blocks * certificate.blockLength)
      _ ≤ certificate.failureRatio ^ blocks :=
        Certificate.survival_blocks_le_pow certificate
          (canonical_initial_actualFieldAdapted m) blocks
  change skeletonMeasure (directJointRateSystem m) initial never = 0
  apply le_antisymm ?_ bot_le
  have htend := ENNReal.tendsto_pow_atTop_nhds_zero_of_lt_one
    (Certificate.failureRatio_lt_one certificate)
  have hzero : skeletonMeasure (directJointRateSystem m) initial never ≤ 0 :=
    le_of_tendsto_of_tendsto' tendsto_const_nhds htend hle
  exact hzero

/-! ## Exact zero-budget boundary -/

theorem directCompletionBlockLength_zero :
    directCompletionBlockLength 0 = 4 := by
  exact linearCompletionBlockLength_zero

/-- With zero record capacity, the true direct jump-count clock is exactly
zero; the four-row certificate block is only a uniform proof device. -/
theorem directCompletionClock_expectation_zero :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem 0) (canonicalState 0 0) = 0 := by
  simp_rw [completionClock_budget_zero]
  simp

/-! ## Closed exponential-quadratic jump-count envelope -/

/-- The direct-row exponent uses the already named model constant and is
therefore independent of `m`. -/
noncomputable def directCompletionQuadraticExponentConstant : ℝ :=
  completionQuadraticExponentConstant

theorem directCompletionQuadraticExponentConstant_positive :
    0 < directCompletionQuadraticExponentConstant := by
  exact completionQuadraticExponentConstant_positive

theorem linearCompletionEpsilon_le_directCompletionEpsilon (m : ℕ) :
    linearCompletionEpsilon m ≤ directCompletionEpsilon m := by
  unfold linearCompletionEpsilon directCompletionEpsilon
    directCompletionBlockLength
  exact ENNReal.pow_le_pow_left (adaptedPhaseAtomMinorant_le_direct m)

theorem directCompletionEpsilon_inv_le_linear (m : ℕ) :
    (directCompletionEpsilon m)⁻¹ ≤ (linearCompletionEpsilon m)⁻¹ :=
  ENNReal.inv_le_inv.mpr
    (linearCompletionEpsilon_le_directCompletionEpsilon m)

/-- The explicit direct certificate cost is exponentially quadratic with a
single budget-independent exponent constant. -/
theorem directCompletionCost_exp_quadratic_le (m : ℕ) :
    (directCompletionBlockLength m : ℝ≥0∞) *
        (directCompletionEpsilon m)⁻¹ ≤
      ENNReal.ofReal
        (Real.exp
          (directCompletionQuadraticExponentConstant *
            (m + 1 : ℝ) ^ 2)) := by
  have hdirect :
      (directCompletionBlockLength m : ℝ≥0∞) *
          (directCompletionEpsilon m)⁻¹ ≤
        (linearCompletionBlockLength m : ℝ≥0∞) *
          (linearCompletionEpsilon m)⁻¹ := by
    simp only [directCompletionBlockLength]
    exact mul_le_mul le_rfl (directCompletionEpsilon_inv_le_linear m)
      bot_le bot_le
  refine hdirect.trans ?_
  have hproduct :
      (linearCompletionBlockLength m : ℝ≥0∞) *
          (linearCompletionEpsilon m)⁻¹ ≤
        ENNReal.ofReal (Real.exp (5 * (m + 1 : ℝ))) *
          ENNReal.ofReal
            (Real.exp
              (adaptedAtomExponentConstant * (m + 1 : ℝ) *
                linearCompletionBlockLength m)) :=
    mul_le_mul (linearCompletionBlockLength_ennreal_le_exp m)
      (linearCompletionEpsilon_inv_le_exp m) bot_le bot_le
  refine hproduct.trans ?_
  rw [← ENNReal.ofReal_mul (Real.exp_pos _).le, ← Real.exp_add]
  apply ENNReal.ofReal_le_ofReal
  apply Real.exp_le_exp.mpr
  have hu : (1 : ℝ) ≤ (m + 1 : ℝ) := by norm_num
  have hA := adaptedAtomExponentConstant_nonnegative
  have hlength := linearCompletionBlockLength_real_le m
  have hscaled :
      adaptedAtomExponentConstant * (m + 1 : ℝ) *
          (linearCompletionBlockLength m : ℝ) ≤
        adaptedAtomExponentConstant * (m + 1 : ℝ) *
          (5 * (m + 1 : ℝ)) :=
    mul_le_mul_of_nonneg_left hlength
      (mul_nonneg hA (by positivity))
  unfold directCompletionQuadraticExponentConstant
  unfold completionQuadraticExponentConstant
  nlinarith

/-- Formal `exp(O(m^2))` bound for the expected number of genuine jumps to
full record capacity. -/
theorem directCompletionClock_expectation_exp_quadratic_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (directJointRateSystem m) (canonicalState m 0) ≤
      ENNReal.ofReal
        (Real.exp
          (directCompletionQuadraticExponentConstant *
            (m + 1 : ℝ) ^ 2)) :=
  (directCompletionClock_expectation_le m).trans
    (directCompletionCost_exp_quadratic_le m)

end

end SizeParametricStarChainJointAdaptiveProcessDirectJumpAbsorption
end Foundation.Rung0
