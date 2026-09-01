/-
Rung 0 -- polynomial ranked absorption for the phase-local direct jump law.

The global destination cylinder is absent from this argument.  At each
nonterminal adapted state, the selected four-site star follows the genuine
variable-length `localAlignmentRoute`.  Its last edge supplies the accepted
write.  If fewer than four rows were used, terminal states alone use stopped
self rows; active states use a separately certified genuine local edge whose
after-profile is not aligned, hence cannot write and preserves the rank.

The resulting four-row probability lowers the natural deficit rank by one.
`FiniteRankedProgressAbsorption` telescopes these local opportunities instead
of multiplying the probabilities of all remaining writes.
-/
import Foundation.Rung0_Substrate.FiniteRankedProgressAbsorption
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalDirectJump

namespace Foundation.Rung0

open Foundation.Meta MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open FiniteOscillatorFluctuationTheorem
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open DyadicKuramotoLocalCharacteristics
open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock
open FiniteRankedProgressAbsorption
open SizeParametricStarChainJointAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics

noncomputable section

/-! ## Deficit rank and the four-row probability -/

/-- Remaining raw-record capacity.  This is a progress rank, not sampled
clock time. -/
def localDirectRank (m : ℕ) (state : LocalJointState m) : ℕ :=
  m - state.history.count

/-- The direct atom minorant is itself a probability. -/
theorem localDirectRateLower_le_upper :
    localDirectRateLower ≤ localDirectRateUpper := by
  unfold localDirectRateLower localDirectRateUpper
  apply mul_le_mul_of_nonneg_left
  · exact Real.exp_le_exp.mpr (by linarith [b_positive])
  · exact
      SizeParametricStarChainJointAdaptiveProcessAsymptotics.phaseRatePrefactor_positive.le

theorem localDirectAtomMinorant_le_one (m : ℕ) :
    localDirectAtomMinorant m ≤ 1 := by
  unfold localDirectAtomMinorant
  rw [← ENNReal.ofReal_one]
  apply ENNReal.ofReal_le_ofReal
  have hkappa : localDirectKappa ≤ 1 := by
    unfold localDirectKappa
    apply (div_le_one (mul_pos (by norm_num)
      SizeParametricStarChainJointAdaptiveProcess.localDirectRateUpper_positive)).mpr
    calc
      localDirectRateLower ≤ localDirectRateUpper :=
        localDirectRateLower_le_upper
      _ ≤ 4 * localDirectRateUpper := by
        nlinarith [
          SizeParametricStarChainJointAdaptiveProcess.localDirectRateUpper_positive]
  exact (div_le_one (by positivity : (0 : ℝ) < m + 1)).mpr
    (hkappa.trans (by norm_num))

/-- Four consecutive certified atoms. -/
noncomputable def localDirectRankProgressProbability (m : ℕ) : ℝ≥0∞ :=
  localDirectAtomMinorant m ^ 4

theorem localDirectRankProgressProbability_positive (m : ℕ) :
    0 < localDirectRankProgressProbability m := by
  unfold localDirectRankProgressProbability
  exact ENNReal.pow_pos (localDirectAtomMinorant_positive m) _

theorem localDirectRankProgressProbability_le_one (m : ℕ) :
    localDirectRankProgressProbability m ≤ 1 := by
  unfold localDirectRankProgressProbability
  exact pow_le_one₀ bot_le (localDirectAtomMinorant_le_one m)

/-! ## Local policy on phase-only representatives -/

@[simp]
theorem localPhaseOnlyState_preCoupling {m : ℕ}
    (state : LocalJointState m) (phase : PhaseState m) :
    preCoupling (localJointLaw m) (phaseOnlyState state phase) =
      preCoupling (localJointLaw m) state := rfl

theorem localPhaseOnlyState_actualFieldAdapted {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (phase : PhaseState m) :
    LocalActualFieldAdapted m (phaseOnlyState state phase) := by
  simpa [LocalActualFieldAdapted] using hadapted

theorem localAdapted_policy_currentTask {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    policyAt (localJointLaw m) state = some (currentTask state hactive) := by
  change selectUniqueHot (preCoupling (localJointLaw m) state) =
    some (currentTask state hactive)
  rw [hadapted]
  exact actual_selection (currentTask state hactive)

theorem localPhaseOnlyState_policy {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) (phase : PhaseState m) :
    policyAt (localJointLaw m) (phaseOnlyState state phase) =
      some (currentTask state hactive) := by
  change selectUniqueHot
      (preCoupling (localJointLaw m) (phaseOnlyState state phase)) =
    some (currentTask state hactive)
  rw [localPhaseOnlyState_preCoupling, hadapted]
  exact actual_selection (currentTask state hactive)

/-! ## A genuine rank-preserving active padding edge -/

set_option maxRecDepth 100000
set_option maxHeartbeats 0

/-- Every four-letter profile has a genuine one-letter neighbor which is not
aligned.  This finite fact is checked inside the kernel over 512 cases. -/
theorem exists_safeProfileNeighbor :
    ∀ (even : Bool) (profile : StarPhaseProfile),
      ∃ next : StarPhaseProfile,
        starProfileGraph.Adj profile next ∧ ¬ ProfileAligned even next := by
  decide

set_option maxRecDepth 1000
set_option maxHeartbeats 200000

noncomputable def safeProfileNeighbor (even : Bool)
    (profile : StarPhaseProfile) : StarPhaseProfile :=
  Classical.choose (exists_safeProfileNeighbor even profile)

theorem safeProfileNeighbor_adj (even : Bool) (profile : StarPhaseProfile) :
    starProfileGraph.Adj profile (safeProfileNeighbor even profile) :=
  (Classical.choose_spec (exists_safeProfileNeighbor even profile)).1

theorem safeProfileNeighbor_not_aligned (even : Bool)
    (profile : StarPhaseProfile) :
    ¬ ProfileAligned even (safeProfileNeighbor even profile) :=
  (Classical.choose_spec (exists_safeProfileNeighbor even profile)).2

def localSafePhaseNeighbor {m : ℕ} (task : Task m)
    (phase : PhaseState m) : PhaseState m :=
  installStarProfile task phase
    (safeProfileNeighbor (taskEvenBit task) (starProfile task phase))

theorem localSafePhaseNeighbor_move {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    LocalPhaseMove task phase (localSafePhaseNeighbor task phase) := by
  simpa [localSafePhaseNeighbor] using
    (installStarProfile_move task phase
      (safeProfileNeighbor_adj (taskEvenBit task) (starProfile task phase)))

theorem localSafePhaseNeighbor_supported {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) phase
      (localSafePhaseNeighbor task phase) :=
  localPhaseMove_is_nearestNeighbor
    (localSafePhaseNeighbor_move task phase)

theorem localSafePhaseNeighbor_ne {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    localSafePhaseNeighbor task phase ≠ phase :=
  by
    intro heq
    rcases localSafePhaseNeighbor_supported task phase with
      ⟨_site, hne, _hneighbor, _hother⟩
    exact hne heq.symm

theorem localSafePhaseNeighbor_not_aligned {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    ¬ LocalAligned task (localSafePhaseNeighbor task phase) := by
  rw [← profileAligned_iff_localAligned]
  simpa [localSafePhaseNeighbor] using
    safeProfileNeighbor_not_aligned (taskEvenBit task)
      (starProfile task phase)

noncomputable def localSafeSuccessor {m : ℕ}
    (state : LocalJointState m) (_hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) : LocalJointState m :=
  advance (localJointLaw m) (policyAt (localJointLaw m) state) state
    (localSafePhaseNeighbor (currentTask state hactive) state.phase)

theorem localSafeSuccessor_actualFieldAdapted {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    LocalActualFieldAdapted m (localSafeSuccessor state hadapted hactive) := by
  unfold localSafeSuccessor
  exact localActualFieldAdapted_advance hadapted _

theorem localSafeSuccessor_inadmissible {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    ¬ (localJointLaw m).admissible
      (preCoupling (localJointLaw m) state)
      (policyAt (localJointLaw m) state) state.phase
      (localSafePhaseNeighbor (currentTask state hactive) state.phase) := by
  rw [localAdapted_policy_currentTask hadapted hactive]
  change ¬ localWriteAdmissible _ (some (currentTask state hactive)) _ _
  intro hadmissible
  exact localSafePhaseNeighbor_not_aligned
    (currentTask state hactive) state.phase hadmissible.2.1

theorem localSafeSuccessor_count {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    (localSafeSuccessor state hadapted hactive).history.count =
      state.history.count := by
  unfold localSafeSuccessor
  exact count_advance_of_inadmissible (localJointLaw m)
    (policyAt (localJointLaw m) state) state
    (localSafePhaseNeighbor (currentTask state hactive) state.phase)
    hactive (localSafePhaseNeighbor_ne _ _)
    (localSafeSuccessor_inadmissible hadapted hactive)

theorem localSafeSuccessor_active {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    ¬ (localSafeSuccessor state hadapted hactive).history.Terminal := by
  intro hterminal
  apply hactive
  rw [ExactHistory.Terminal] at hterminal ⊢
  rw [localSafeSuccessor_count hadapted hactive] at hterminal
  exact hterminal

theorem localSafeSuccessor_ne {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localSafeSuccessor state hadapted hactive ≠ state := by
  intro heq
  have hphase := congrArg JointState.phase heq
  unfold localSafeSuccessor at hphase
  rw [advance_phase_of_not_terminal (localJointLaw m)
    (policyAt (localJointLaw m) state) state _ hactive] at hphase
  exact localSafePhaseNeighbor_ne (currentTask state hactive) state.phase hphase

theorem localSafeSuccessor_atom {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectAtomMinorant m ≤
      localDirectJumpRow m state (localSafeSuccessor state hadapted hactive) := by
  unfold localSafeSuccessor
  exact localDirectAtomMinorant_le_jumpRow_advance hadapted hactive
    (localSafePhaseNeighbor_supported (currentTask state hactive) state.phase)

/-! ## PMF composition and rank-preserving padding -/

theorem localDirectIteratePMF_atom_mul_le {m : ℕ}
    {initial middle final : LocalJointState m}
    {first second : ℕ} {firstMass secondMass : ℝ≥0∞}
    (hfirst : firstMass ≤
      iteratePMF (localDirectJumpRow m) initial first middle)
    (hsecond : secondMass ≤
      iteratePMF (localDirectJumpRow m) middle second final) :
    firstMass * secondMass ≤
      iteratePMF (localDirectJumpRow m) initial (first + second) final := by
  rw [iteratePMF_add, PMF.bind_apply]
  exact (mul_le_mul hfirst hsecond bot_le bot_le).trans
    (ENNReal.le_tsum middle)

theorem iterateLocalDirectJumpRow_terminal {m : ℕ}
    (state : LocalJointState m) (hterminal : state.history.Terminal) :
    ∀ steps, iteratePMF (localDirectJumpRow m) state steps = PMF.pure state := by
  have hrow : localDirectJumpRow m state = PMF.pure state :=
    RateSystem.jumpRow_stopped (localDirectJointRateSystem m) hterminal
  intro steps
  induction steps with
  | zero => rfl
  | succ steps ih =>
      rw [iteratePMF_succ, ih, PMF.pure_bind, hrow]

/-- Every active padding row is a named genuine no-self direct jump and keeps
the raw-record count fixed. -/
theorem localSafeTicks_witness {m : ℕ}
    (state : LocalJointState m) (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    ∀ ticks : ℕ, ∃ final : LocalJointState m,
      LocalActualFieldAdapted m final ∧
      ¬ final.history.Terminal ∧
      final.history.count = state.history.count ∧
      localDirectAtomMinorant m ^ ticks ≤
        iteratePMF (localDirectJumpRow m) state ticks final := by
  intro ticks
  induction ticks with
  | zero =>
      refine ⟨state, hadapted, hactive, rfl, ?_⟩
      simp
  | succ ticks ih =>
      obtain ⟨middle, hmiddleAdapted, hmiddleActive, hmiddleCount,
        hmiddleMass⟩ := ih
      let final := localSafeSuccessor middle hmiddleAdapted hmiddleActive
      have hfinalAdapted : LocalActualFieldAdapted m final :=
        localSafeSuccessor_actualFieldAdapted hmiddleAdapted hmiddleActive
      have hfinalActive : ¬ final.history.Terminal :=
        localSafeSuccessor_active hmiddleAdapted hmiddleActive
      have hfinalCount : final.history.count = state.history.count := by
        rw [localSafeSuccessor_count hmiddleAdapted hmiddleActive,
          hmiddleCount]
      have hstep : localDirectAtomMinorant m ≤
          iteratePMF (localDirectJumpRow m) middle 1 final := by
        simpa [iteratePMF, final] using
          localSafeSuccessor_atom hmiddleAdapted hmiddleActive
      refine ⟨final, hfinalAdapted, hfinalActive, hfinalCount, ?_⟩
      simpa [pow_succ] using
        (localDirectIteratePMF_atom_mul_le hmiddleMass hstep)

/-! ## Lift the variable local alignment route to joint states -/

def localAdaptedAlignmentRoute {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    LocalAlignmentRoute (currentTask state hactive) state.phase :=
  localAlignmentRoute (currentTask state hactive) state.phase

def localFirstRouteLength {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) : ℕ :=
  (localAdaptedAlignmentRoute state hactive).steps

theorem localFirstRouteLength_pos {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    0 < localFirstRouteLength state hactive :=
  (localAdaptedAlignmentRoute state hactive).steps_pos

theorem localFirstRouteLength_le_four {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    localFirstRouteLength state hactive ≤ 4 :=
  (localAdaptedAlignmentRoute state hactive).steps_le_four

/-- The last genuine edge of the nonempty local route. -/
def localRouteLastEdge {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    Fin (localAdaptedAlignmentRoute state hactive).steps :=
  ⟨(localAdaptedAlignmentRoute state hactive).steps - 1, by
    have hpos := (localAdaptedAlignmentRoute state hactive).steps_pos
    omega⟩

noncomputable def localOneStageSuccessor {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    LocalJointState m :=
  let task := currentTask state hactive
  let route := localAdaptedAlignmentRoute state hactive
  let lastEdge : Fin route.steps := localRouteLastEdge state hactive
  let source := phaseOnlyState state (route.path lastEdge.castSucc)
  advance (localJointLaw m) (some task) source (route.path lastEdge.succ)

theorem localRouteLastEdge_val {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    (localRouteLastEdge state hactive).val + 1 =
      (localAdaptedAlignmentRoute state hactive).steps := by
  have hpos := (localAdaptedAlignmentRoute state hactive).steps_pos
  simp [localRouteLastEdge]
  omega

theorem localRouteLastEdge_succ {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    (localRouteLastEdge state hactive).succ =
      Fin.last (localAdaptedAlignmentRoute state hactive).steps := by
  apply Fin.ext
  exact localRouteLastEdge_val state hactive

noncomputable def localOneStagePath {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    FinitePath (LocalJointState m) (localFirstRouteLength state hactive) :=
  let route := localAdaptedAlignmentRoute state hactive
  fun index ↦
    if index = Fin.last route.steps then
      localOneStageSuccessor state hactive
    else phaseOnlyState state (route.path index)

theorem localOneStagePath_before {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive)) :
    localOneStagePath state hactive index.castSucc =
      phaseOnlyState state
        ((localAdaptedAlignmentRoute state hactive).path index.castSucc) := by
  unfold localOneStagePath
  rw [if_neg]
  intro heq
  have hval := congrArg Fin.val heq
  simp only [Fin.val_castSucc, Fin.val_last] at hval
  have hi : index.val < (localAdaptedAlignmentRoute state hactive).steps :=
    index.isLt
  omega

theorem localOneStagePath_after_of_not_final {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive))
    (hindex : index ≠
      localRouteLastEdge state hactive) :
    localOneStagePath state hactive index.succ =
      phaseOnlyState state
        ((localAdaptedAlignmentRoute state hactive).path index.succ) := by
  unfold localOneStagePath
  rw [if_neg]
  intro heq
  apply hindex
  apply Fin.ext
  have hval := congrArg Fin.val heq
  simp only [Fin.val_succ, Fin.val_last] at hval
  have hlast := localRouteLastEdge_val state hactive
  omega

theorem localOneStagePath_after_final {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    localOneStagePath state hactive
        (localRouteLastEdge state hactive).succ =
      localOneStageSuccessor state hactive := by
  unfold localOneStagePath
  rw [if_pos]
  exact localRouteLastEdge_succ state hactive

@[simp]
theorem localOneStagePath_initial {m : ℕ} (state : LocalJointState m)
    (hactive : ¬ state.history.Terminal) :
    localOneStagePath state hactive 0 = state := by
  let first : Fin (localFirstRouteLength state hactive) :=
    ⟨0, localFirstRouteLength_pos state hactive⟩
  have hzero :
      (0 : Fin (localFirstRouteLength state hactive + 1)) =
        first.castSucc := by
    apply Fin.ext
    rfl
  rw [hzero, localOneStagePath_before]
  have hfirst :
      (localAdaptedAlignmentRoute state hactive).path first.castSucc =
        state.phase := by
    rw [← hzero]
    exact (localAdaptedAlignmentRoute state hactive).initial
  rw [hfirst]
  exact phaseOnlyState_self state

@[simp]
theorem localOneStagePath_terminalState {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    terminalState (localOneStagePath state hactive) =
      localOneStageSuccessor state hactive := by
  simp [terminalState, localOneStagePath, localFirstRouteLength]

theorem localOneStageSuccessor_phase {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    (localOneStageSuccessor state hactive).phase =
      (localAdaptedAlignmentRoute state hactive).path
        (Fin.last (localAdaptedAlignmentRoute state hactive).steps) := by
  let task := currentTask state hactive
  let route := localAdaptedAlignmentRoute state hactive
  let lastEdge : Fin route.steps := localRouteLastEdge state hactive
  let source := phaseOnlyState state (route.path lastEdge.castSucc)
  unfold localOneStageSuccessor
  change (advance (localJointLaw m) (some task) source
    (route.path lastEdge.succ)).phase = route.path (Fin.last route.steps)
  rw [advance_phase_of_not_terminal (localJointLaw m) (some task) source
    (route.path lastEdge.succ) (by simpa [source] using hactive)]
  congr 1
  exact localRouteLastEdge_succ state hactive

theorem localOneStageSuccessor_actualFieldAdapted {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    LocalActualFieldAdapted m (localOneStageSuccessor state hactive) := by
  let task := currentTask state hactive
  let route := localAdaptedAlignmentRoute state hactive
  let lastEdge : Fin route.steps := localRouteLastEdge state hactive
  let source := phaseOnlyState state (route.path lastEdge.castSucc)
  have hsource : LocalActualFieldAdapted m source :=
    localPhaseOnlyState_actualFieldAdapted hadapted _
  have hpolicy : policyAt (localJointLaw m) source = some task :=
    localPhaseOnlyState_policy hadapted hactive _
  unfold localOneStageSuccessor
  change LocalActualFieldAdapted m
    (advance (localJointLaw m) (some task) source (route.path lastEdge.succ))
  rw [← hpolicy]
  exact localActualFieldAdapted_advance hsource _

theorem localOneStageSuccessor_count {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    (localOneStageSuccessor state hactive).history.count =
      state.history.count + 1 := by
  let task := currentTask state hactive
  let route := localAdaptedAlignmentRoute state hactive
  let lastEdge : Fin route.steps := localRouteLastEdge state hactive
  let source := phaseOnlyState state (route.path lastEdge.castSucc)
  have hsourceActive : ¬ source.history.Terminal := by
    simpa [source] using hactive
  have hpolicy : some task = policyAt (localJointLaw m) source :=
    (localPhaseOnlyState_policy hadapted hactive _).symm
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      source.phase (route.path lastEdge.succ) := by
    change CyclicNearestNeighborMove (dyadicResolution_positive 0)
      (route.path lastEdge.castSucc) (route.path lastEdge.succ)
    exact localPhaseMove_is_nearestNeighbor (route.step lastEdge)
  have hself : route.path lastEdge.succ ≠ source.phase := by
    intro heq
    rcases hmove with ⟨_site, hne, _hneighbor, _hother⟩
    exact hne heq.symm
  have hadmissible : (localJointLaw m).admissible
      (preCoupling (localJointLaw m) source) (some task) source.phase
        (route.path lastEdge.succ) := by
    change localWriteAdmissible (preCoupling (localJointLaw m) source)
      (some task) source.phase (route.path lastEdge.succ)
    refine ⟨?_, ?_, hmove⟩
    · exact localPhaseOnlyState_policy hadapted hactive _
    · rw [localRouteLastEdge_succ state hactive]
      exact route.final_aligned
  unfold localOneStageSuccessor
  change (advance (localJointLaw m) (some task) source
      (route.path lastEdge.succ)).history.count = state.history.count + 1
  simpa [source] using
    count_advance_of_actual (localJointLaw m) (some task) source
      (route.path lastEdge.succ) hsourceActive hself hpolicy hadmissible

theorem localOneStagePath_before_history {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive)) :
    (localOneStagePath state hactive index.castSucc).history =
      state.history := by
  rw [localOneStagePath_before]
  rfl

theorem localOneStagePath_before_actualFieldAdapted {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive)) :
    LocalActualFieldAdapted m
      (localOneStagePath state hactive index.castSucc) := by
  rw [localOneStagePath_before]
  exact localPhaseOnlyState_actualFieldAdapted hadapted _

theorem localOneStagePath_transition {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive)) :
    localOneStagePath state hactive index.succ =
      advance (localJointLaw m)
        (policyAt (localJointLaw m)
          (localOneStagePath state hactive index.castSucc))
        (localOneStagePath state hactive index.castSucc)
        ((localAdaptedAlignmentRoute state hactive).path index.succ) := by
  let route := localAdaptedAlignmentRoute state hactive
  let lastEdge : Fin route.steps := localRouteLastEdge state hactive
  by_cases hfinal : index = lastEdge
  · subst index
    calc
      localOneStagePath state hactive lastEdge.succ =
          localOneStageSuccessor state hactive :=
        localOneStagePath_after_final state hactive
      _ = advance (localJointLaw m)
          (policyAt (localJointLaw m)
            (localOneStagePath state hactive lastEdge.castSucc))
          (localOneStagePath state hactive lastEdge.castSucc)
          (route.path lastEdge.succ) := by
        have hbefore : localOneStagePath state hactive lastEdge.castSucc =
            phaseOnlyState state (route.path lastEdge.castSucc) :=
          localOneStagePath_before state hactive lastEdge
        rw [hbefore]
        unfold localOneStageSuccessor
        dsimp only
        rw [localPhaseOnlyState_policy hadapted hactive]
  · rw [localOneStagePath_after_of_not_final state hactive index hfinal,
      localOneStagePath_before]
    have hpolicy : policyAt (localJointLaw m)
        (phaseOnlyState state (route.path index.castSucc)) =
        some (currentTask state hactive) :=
      localPhaseOnlyState_policy hadapted hactive _
    rw [hpolicy]
    have hpre : index.val + 1 < route.steps := by
      have hi : index.val < route.steps := index.isLt
      have hlast : lastEdge.val + 1 = route.steps := by
        simpa [lastEdge, route] using localRouteLastEdge_val state hactive
      by_contra hnot
      apply hfinal
      apply Fin.ext
      omega
    have hnotAligned : ¬ LocalAligned (currentTask state hactive)
        (route.path index.succ) := route.prefinal_safe index hpre
    have hsourceActive : ¬
        (phaseOnlyState state (route.path index.castSucc)).history.Terminal := by
      simpa using hactive
    have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
        (route.path index.castSucc) (route.path index.succ) :=
      localPhaseMove_is_nearestNeighbor (route.step index)
    have hself : route.path index.succ ≠ route.path index.castSucc := by
      intro heq
      rcases hmove with ⟨_site, hne, _hneighbor, _hother⟩
      exact hne heq.symm
    have hinadmissible : ¬ (localJointLaw m).admissible
        (preCoupling (localJointLaw m)
          (phaseOnlyState state (route.path index.castSucc)))
        (some (currentTask state hactive))
        (phaseOnlyState state (route.path index.castSucc)).phase
        (route.path index.succ) := by
      change ¬ localWriteAdmissible _ (some (currentTask state hactive)) _ _
      intro hadmissible
      exact hnotAligned hadmissible.2.1
    exact (advance_of_inadmissible (localJointLaw m)
      (some (currentTask state hactive))
      (phaseOnlyState state (route.path index.castSucc))
      (route.path index.succ) hsourceActive hself
      hinadmissible).symm

theorem localOneStagePath_edge_minorant {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal)
    (index : Fin (localFirstRouteLength state hactive)) :
    localDirectAtomMinorant m ≤
      localDirectJumpRow m
        (localOneStagePath state hactive index.castSucc)
        (localOneStagePath state hactive index.succ) := by
  rw [localOneStagePath_transition hadapted hactive index]
  apply localDirectAtomMinorant_le_jumpRow_advance
  · exact localOneStagePath_before_actualFieldAdapted hadapted hactive index
  · rw [localOneStagePath_before_history]
    exact hactive
  · rw [localOneStagePath_before]
    exact localAlignmentRoute_step_supported
      (currentTask state hactive) state.phase index

theorem localOneStagePath_mass_lower {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectAtomMinorant m ^ localFirstRouteLength state hactive ≤
      finitePathPMF (localDirectJumpRow m) state
        (localFirstRouteLength state hactive)
        (localOneStagePath state hactive) := by
  apply finitePathPMF_pow_le
  · exact localOneStagePath_initial state hactive
  · exact localOneStagePath_edge_minorant hadapted hactive

theorem localOneStagePath_mass_le_successor {m : ℕ}
    (state : LocalJointState m) (hactive : ¬ state.history.Terminal) :
    finitePathPMF (localDirectJumpRow m) state
        (localFirstRouteLength state hactive)
        (localOneStagePath state hactive) ≤
      iteratePMF (localDirectJumpRow m) state
        (localFirstRouteLength state hactive)
        (localOneStageSuccessor state hactive) := by
  let pathDistribution := finitePathPMF (localDirectJumpRow m) state
    (localFirstRouteLength state hactive)
  calc
    pathDistribution (localOneStagePath state hactive) =
        (if localOneStageSuccessor state hactive =
            terminalState (localOneStagePath state hactive) then
          pathDistribution (localOneStagePath state hactive) else 0) := by
      rw [localOneStagePath_terminalState]
      simp
    _ ≤ ∑' candidate,
        if localOneStageSuccessor state hactive = terminalState candidate then
          pathDistribution candidate else 0 :=
      ENNReal.le_tsum (localOneStagePath state hactive)
    _ = (pathDistribution.map terminalState)
        (localOneStageSuccessor state hactive) := by
      rw [PMF.map_apply]
      apply tsum_congr
      intro candidate
      by_cases h : localOneStageSuccessor state hactive =
          terminalState candidate <;> simp [h]
    _ = iteratePMF (localDirectJumpRow m) state
        (localFirstRouteLength state hactive)
        (localOneStageSuccessor state hactive) := by
      rw [finitePathPMF_map_terminalState]

theorem localOneStageSuccessor_atom_lower {m : ℕ}
    {state : LocalJointState m} (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectAtomMinorant m ^ localFirstRouteLength state hactive ≤
      iteratePMF (localDirectJumpRow m) state
        (localFirstRouteLength state hactive)
        (localOneStageSuccessor state hactive) :=
  (localOneStagePath_mass_lower hadapted hactive).trans
    (localOneStagePath_mass_le_successor state hactive)

/-! ## Exactly four rows lower the rank -/

theorem stateAtom_le_predicateMass {m : ℕ}
    (distribution : PMF (LocalJointState m))
    (predicate : LocalJointState m → Prop) (state : LocalJointState m)
    (hstate : predicate state) :
    distribution state ≤ predicateMass predicate distribution := by
  calc
    distribution state = distribution.toMeasure ({state} : Set _) := by
      rw [distribution.toMeasure_apply_singleton state
        MeasurableSet.of_discrete]
    _ ≤ distribution.toMeasure {candidate | predicate candidate} := by
      apply measure_mono
      intro candidate hcandidate
      have heq : candidate = state := by simpa using hcandidate
      simpa [heq] using hstate

/-- The variable repair route, followed by terminal-only or genuine safe
padding, is an exact four-row strict-rank-decrease witness. -/
theorem localExactFourRankDecrease_witness {m : ℕ}
    (state : LocalJointState m) (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    ∃ final : LocalJointState m,
      LocalActualFieldAdapted m final ∧
      localDirectRank m final < localDirectRank m state ∧
      localDirectRankProgressProbability m ≤
        iteratePMF (localDirectJumpRow m) state 4 final := by
  let middle := localOneStageSuccessor state hactive
  let routeLength := localFirstRouteLength state hactive
  let remaining := 4 - routeLength
  have hrouteLength : routeLength ≤ 4 :=
    localFirstRouteLength_le_four state hactive
  have hsum : routeLength + remaining = 4 := by
    dsimp [remaining]
    omega
  have hmiddleAdapted : LocalActualFieldAdapted m middle :=
    localOneStageSuccessor_actualFieldAdapted hadapted hactive
  have hmiddleCount : middle.history.count = state.history.count + 1 :=
    localOneStageSuccessor_count hadapted hactive
  have hrouteMass : localDirectAtomMinorant m ^ routeLength ≤
      iteratePMF (localDirectJumpRow m) state routeLength middle := by
    simpa [routeLength, middle] using
      localOneStageSuccessor_atom_lower hadapted hactive
  by_cases hmiddleTerminal : middle.history.Terminal
  · have htail : localDirectAtomMinorant m ^ remaining ≤
        iteratePMF (localDirectJumpRow m) middle remaining middle := by
      rw [iterateLocalDirectJumpRow_terminal middle hmiddleTerminal]
      simpa using pow_le_one₀ (a := localDirectAtomMinorant m)
        bot_le (localDirectAtomMinorant_le_one m)
    have hcombined := localDirectIteratePMF_atom_mul_le hrouteMass htail
    have hmass : localDirectRankProgressProbability m ≤
        iteratePMF (localDirectJumpRow m) state 4 middle := by
      unfold localDirectRankProgressProbability
      rw [← hsum]
      simpa [pow_add] using hcombined
    refine ⟨middle, hmiddleAdapted, ?_, hmass⟩
    unfold localDirectRank
    rw [ExactHistory.Terminal] at hmiddleTerminal
    have hstateCount := ExactHistory.count_le_budget state.history
    omega
  · obtain ⟨final, hfinalAdapted, hfinalActive, hfinalCount, htail⟩ :=
      localSafeTicks_witness middle hmiddleAdapted hmiddleTerminal remaining
    have hcombined := localDirectIteratePMF_atom_mul_le hrouteMass htail
    have hmass : localDirectRankProgressProbability m ≤
        iteratePMF (localDirectJumpRow m) state 4 final := by
      unfold localDirectRankProgressProbability
      rw [← hsum]
      simpa [pow_add] using hcombined
    refine ⟨final, hfinalAdapted, ?_, hmass⟩
    unfold localDirectRank
    have hstateCount := ExactHistory.count_le_budget state.history
    have hfinalBudget := ExactHistory.count_le_budget final.history
    rw [hfinalCount, hmiddleCount]
    omega

theorem localExactFourRankDecrease_mass {m : ℕ}
    (state : LocalJointState m) (hadapted : LocalActualFieldAdapted m state)
    (hactive : ¬ state.history.Terminal) :
    localDirectRankProgressProbability m ≤
      predicateMass
        (fun next : LocalJointState m ↦
          localDirectRank m next < localDirectRank m state)
        (iteratePMF (localDirectJumpRow m) state 4) := by
  obtain ⟨final, _hfinalAdapted, hstrict, hmass⟩ :=
    localExactFourRankDecrease_witness state hadapted hactive
  exact hmass.trans
    (stateAtom_le_predicateMass _ _ final hstrict)

/-! ## Rank nonincrease for every positive direct successor -/

theorem count_le_advance_policy {m : ℕ} (state : LocalJointState m)
    (nextPhase : PhaseState m) :
    state.history.count ≤
      (advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase).history.count := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (localJointLaw m)
      (policyAt (localJointLaw m) state) state nextPhase hterminal]
  · by_cases hself : nextPhase = state.phase
    · subst nextPhase
      rw [count_advance_self]
    · by_cases hadmissible : (localJointLaw m).admissible
        (preCoupling (localJointLaw m) state)
        (policyAt (localJointLaw m) state) state.phase nextPhase
      · rw [count_advance_of_actual (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal hself
          rfl hadmissible]
        omega
      · rw [count_advance_of_inadmissible (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal hself
          hadmissible]

theorem localDirectJumpRow_count_mono {m : ℕ}
    {state next : LocalJointState m}
    (hpositive : 0 < localDirectJumpRow m state next) :
    state.history.count ≤ next.history.count := by
  classical
  by_cases hterminal : state.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hterminal] at hpositive
    have heq : next = state := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    subst next
    exact le_rfl
  · change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_apply_of_active
      (localDirectJointRateSystem m) hterminal] at hpositive
    have hratio : 0 < localDirectPushedJointRate m state next /
        localDirectExitIntensity m state := ENNReal.ofReal_pos.mp hpositive
    have hpushed : 0 < localDirectPushedJointRate m state next := by
      have hexit :=
        (localDirectJointRateSystem m).exitIntensity_positive hterminal
      by_contra hnot
      have hnonpositive : localDirectPushedJointRate m state next /
          localDirectExitIntensity m state ≤ 0 :=
        div_nonpos_of_nonpos_of_nonneg (le_of_not_gt hnot) hexit.le
      exact (not_lt_of_ge hnonpositive) hratio
    unfold localDirectPushedJointRate at hpushed
    have htermNonnegative : ∀ nextPhase ∈
        (Finset.univ : Finset (PhaseState m)),
        0 ≤ if advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase = next
          then localDirectPhaseProposalRate m state nextPhase else 0 := by
      intro nextPhase _
      split_ifs
      · exact localDirectPhaseProposalRate_nonnegative m state nextPhase
      · exact le_rfl
    obtain ⟨nextPhase, _hmember, hnextPhasePositive⟩ :=
      (Finset.sum_pos_iff_of_nonneg htermNonnegative).mp hpushed
    have heq : advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase = next := by
      split at hnextPhasePositive <;> rename_i h
      · exact h
      · simp at hnextPhasePositive
    rw [← heq]
    exact count_le_advance_policy state nextPhase

theorem localDirectRank_nonincrease {m : ℕ}
    {state next : LocalJointState m}
    (hpositive : 0 < localDirectJumpRow m state next) :
    localDirectRank m next ≤ localDirectRank m state := by
  unfold localDirectRank
  exact Nat.sub_le_sub_left (localDirectJumpRow_count_mono hpositive) m

theorem localDirectRank_zero_iff_terminal {m : ℕ}
    (state : LocalJointState m) :
    localDirectRank m state = 0 ↔ state.history.Terminal := by
  unfold localDirectRank ExactHistory.Terminal
  rw [Nat.sub_eq_zero_iff_le]
  constructor
  · intro hle
    exact le_antisymm (ExactHistory.count_le_budget state.history) hle
  · intro heq
    omega

/-! ## Ranked certificate -/

noncomputable def localDirectRankedCertificate (m : ℕ) :
    FiniteRankedProgressAbsorption.Certificate
      (localDirectJumpRow m) (LocalActualFieldAdapted m)
      (fun state : LocalJointState m ↦ state.history.Terminal)
      (localDirectRank m) where
  blockLength := 4
  blockLength_pos := by norm_num
  progressProbability := localDirectRankProgressProbability m
  progressProbability_pos := localDirectRankProgressProbability_positive m
  progressProbability_le_one := localDirectRankProgressProbability_le_one m
  terminal_absorbing := fun state hterminal ↦
    RateSystem.jumpRow_stopped (localDirectJointRateSystem m) hterminal
  good_closed := fun {_ _} hadapted hpositive ↦
    localActualFieldAdapted_directJumpRow_closed hadapted hpositive
  rank_nonincrease := fun {_ _} _hadapted hpositive ↦
    localDirectRank_nonincrease hpositive
  rank_zero_iff_terminal := fun {_} _hadapted ↦
    localDirectRank_zero_iff_terminal _
  block_progress := by
    intro state hadapted hactive
    exact localExactFourRankDecrease_mass state hadapted hactive

/-! ## Direct-skeleton coordinate bridge and true completion clock -/

/-- The direct skeleton's true ENat completion clock is controlled by the
independently iterated nonterminal occupation tail. -/
theorem localDirectCompletionClock_lintegral_le_expectedClockTail {m : ℕ}
    (initial : LocalJointState m) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial ≤
      FiniteRankedProgressAbsorption.Certificate.expectedClockTail
        (row := localDirectJumpRow m)
        (Terminal := fun state : LocalJointState m ↦
          state.history.Terminal) initial := by
  classical
  have hmeasurable (steps : ℕ) :
      Measurable (nonterminalClockIndicator
        (Phase := PhaseState m) (Action := Action m)
        (budget := m) steps) := by
    change Measurable (fun skeleton : ℕ → LocalJointState m ↦
      if ¬ (skeleton steps).history.Terminal then (1 : ℝ≥0∞) else 0)
    exact (Measurable.of_discrete : Measurable
      (fun state : LocalJointState m ↦
        if ¬ state.history.Terminal then (1 : ℝ≥0∞) else 0)).comp
          (measurable_pi_apply steps)
  have hset (steps : ℕ) : MeasurableSet
      {skeleton : ℕ → LocalJointState m |
        ¬ (skeleton steps).history.Terminal} :=
    (MeasurableSet.of_discrete : MeasurableSet
      {state : LocalJointState m |
        ¬ state.history.Terminal}).preimage (measurable_pi_apply steps)
  calc
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m) initial ≤
        ∫⁻ skeleton, ∑' steps : ℕ,
          nonterminalClockIndicator steps skeleton
            ∂skeletonMeasure (localDirectJointRateSystem m) initial :=
      lintegral_mono completionClock_toENNReal_le_nonterminal_tsum
    _ = ∑' steps : ℕ,
        ∫⁻ skeleton, nonterminalClockIndicator steps skeleton
          ∂skeletonMeasure (localDirectJointRateSystem m) initial :=
      lintegral_tsum fun steps ↦ (hmeasurable steps).aemeasurable
    _ = ∑' steps : ℕ,
        skeletonMeasure (localDirectJointRateSystem m) initial
          {skeleton | ¬ (skeleton steps).history.Terminal} := by
      congr 1
      funext steps
      have hindicator : nonterminalClockIndicator
          (Phase := PhaseState m) (Action := Action m) (budget := m) steps =
          {skeleton : ℕ → LocalJointState m |
            ¬ (skeleton steps).history.Terminal}.indicator 1 := by
        funext skeleton
        by_cases hterminal : (skeleton steps).history.Terminal <;>
          simp [nonterminalClockIndicator, hterminal]
      rw [hindicator, lintegral_indicator_one (hset steps)]
    _ = FiniteRankedProgressAbsorption.Certificate.expectedClockTail
        (row := localDirectJumpRow m)
        (Terminal := fun state : LocalJointState m ↦
          state.history.Terminal) initial := by
      unfold FiniteRankedProgressAbsorption.Certificate.expectedClockTail
      congr 1
      funext steps
      change skeletonMeasure (localDirectJointRateSystem m) initial
          {skeleton |
            ¬ (localDirectJointRateSystem m).stopped (skeleton steps)} =
        predicateMass
          (fun state ↦ ¬ (localDirectJointRateSystem m).stopped state)
          (iteratePMF (localDirectJointRateSystem m).jumpRow initial steps)
      exact skeleton_nonstopped_coordinate_exact
        (localDirectJointRateSystem m) initial steps

@[simp]
theorem localDirectRank_canonicalInitial (m : ℕ) :
    localDirectRank m (canonicalState m 0) = m := by
  unfold localDirectRank
  rw [canonicalState,
    canonicalHistory_count (m := m) (step := 0) (by omega)]
  simp

/-- Explicit ranked expectation bound for genuine direct jumps. -/
theorem localDirectCompletionClock_expectation_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) ≤
      (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
        (localDirectRankProgressProbability m)⁻¹ := by
  have htail :=
    FiniteRankedProgressAbsorption.Certificate.expectedClockTail_le
      (localDirectRankedCertificate m)
      (local_canonical_initial_actualFieldAdapted m)
  refine (localDirectCompletionClock_lintegral_le_expectedClockTail
    (canonicalState m 0)).trans ?_
  calc
    _ ≤ (localDirectRank m (canonicalState m 0) : ℝ≥0∞) *
        ((localDirectRankedCertificate m).blockLength : ℝ≥0∞) *
          (localDirectRankedCertificate m).progressProbability⁻¹ := htail
    _ = (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
        (localDirectRankProgressProbability m)⁻¹ := by
      simp [localDirectRankedCertificate, localDirectRank_canonicalInitial]
      ac_rfl

theorem localDirectCompletionClock_expectation_lt_top (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) < ∞ := by
  refine (localDirectCompletionClock_expectation_le m).trans_lt ?_
  apply ENNReal.mul_lt_top
  · apply ENNReal.mul_lt_top <;> simp
  · exact ENNReal.inv_lt_top.mpr
      (localDirectRankProgressProbability_positive m)

/-- Almost-sure completion under the genuine direct skeleton. -/
theorem localDirectCompletionClock_ne_top_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      completionClock skeleton ≠ ⊤ := by
  have hfinite := ae_lt_top
    (measurable_completionClock_toENNReal
      (Phase := PhaseState m) (Action := Action m) (budget := m))
    (localDirectCompletionClock_expectation_lt_top m).ne
  exact hfinite.mono fun skeleton hlt htop ↦ by
    rw [htop, ENat.toENNReal_top] at hlt
    exact (lt_irrefl ∞ hlt)

theorem localDirectSkeleton_eventually_terminal (m : ℕ) :
    skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
      {skeleton | completionClock skeleton = ⊤} = 0 := by
  have hae := localDirectCompletionClock_ne_top_ae m
  have hzero := mem_ae_iff.mp hae
  simpa only [Set.compl_setOf, not_ne_iff] using hzero

/-! ## Exact zero-budget boundary -/

/-- With no record slots, every direct skeleton starts terminal, independently
of its transition kernel. -/
theorem localDirectCompletionClock_budget_zero
    (skeleton : ℕ → LocalJointState 0) :
    completionClock skeleton = 0 := by
  apply le_antisymm
  · unfold completionClock
    exact hittingAfter_le_of_mem (u := fun steps path ↦ path steps)
      (s := {state : LocalJointState 0 | state.history.Terminal})
      (n := 0) (i := 0) (ω := skeleton) le_rfl
      (ExactHistory.terminal_budget_zero (skeleton 0).history)
  · exact bot_le

theorem localDirectCompletionClock_expectation_zero :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem 0)
            (canonicalState 0 0) = 0 := by
  simp_rw [localDirectCompletionClock_budget_zero]
  simp

theorem localDirectCompletionClock_zero_ae :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem 0) (canonicalState 0 0),
      completionClock skeleton = 0 := by
  filter_upwards [] with skeleton
  exact localDirectCompletionClock_budget_zero skeleton

/-! ## Closed polynomial envelope -/

/-- Budget-independent coefficient in the fifth-degree jump-count bound. -/
noncomputable def localDirectPolynomialJumpConstant : ℝ≥0∞ :=
  4 * (ENNReal.ofReal localDirectKappa)⁻¹ ^ 4

theorem localDirectPolynomialJumpConstant_positive :
    0 < localDirectPolynomialJumpConstant := by
  unfold localDirectPolynomialJumpConstant
  exact ENNReal.mul_pos_iff.mpr ⟨by norm_num, ENNReal.pow_pos
    (ENNReal.inv_pos.mpr ENNReal.ofReal_ne_top) _⟩

theorem localDirectPolynomialJumpConstant_lt_top :
    localDirectPolynomialJumpConstant < ∞ := by
  unfold localDirectPolynomialJumpConstant
  apply ENNReal.mul_lt_top
  · simp
  · apply ENNReal.pow_lt_top
    exact ENNReal.inv_lt_top.mpr
      (ENNReal.ofReal_pos.mpr localDirectKappa_positive)

theorem localDirectAtomMinorant_inv_eq (m : ℕ) :
    (localDirectAtomMinorant m)⁻¹ =
      (m + 1 : ℝ≥0∞) * (ENNReal.ofReal localDirectKappa)⁻¹ := by
  unfold localDirectAtomMinorant
  have hmcast : (m : ℝ) + 1 = ((m + 1 : ℕ) : ℝ) := by
    norm_num
  rw [← ENNReal.ofReal_inv_of_pos
      (div_pos localDirectKappa_positive (by positivity : (0 : ℝ) < m + 1)),
    inv_div, ENNReal.ofReal_div_of_pos localDirectKappa_positive,
    hmcast, ENNReal.ofReal_natCast]
  simp [div_eq_mul_inv]

theorem localDirectRankProgressProbability_inv_eq (m : ℕ) :
    (localDirectRankProgressProbability m)⁻¹ =
      (m + 1 : ℝ≥0∞) ^ 4 *
        (ENNReal.ofReal localDirectKappa)⁻¹ ^ 4 := by
  unfold localDirectRankProgressProbability
  rw [ENNReal.inv_pow, localDirectAtomMinorant_inv_eq, mul_pow]

theorem localDirectPolynomialCost_le (m : ℕ) :
    (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
        (localDirectRankProgressProbability m)⁻¹ ≤
      localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5 := by
  rw [localDirectRankProgressProbability_inv_eq]
  have hm : (m : ℝ≥0∞) ≤ (m + 1 : ℝ≥0∞) := by
    exact_mod_cast Nat.le_succ m
  calc
    (4 : ℝ≥0∞) * (m : ℝ≥0∞) *
          ((m + 1 : ℝ≥0∞) ^ 4 *
            (ENNReal.ofReal localDirectKappa)⁻¹ ^ 4) ≤
        (4 : ℝ≥0∞) * (m + 1 : ℝ≥0∞) *
          ((m + 1 : ℝ≥0∞) ^ 4 *
            (ENNReal.ofReal localDirectKappa)⁻¹ ^ 4) := by
      gcongr
    _ = localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5 := by
      unfold localDirectPolynomialJumpConstant
      ring

/-- Formal `O((m+1)^5)` bound with a single model-dependent coefficient
outside the budget quantifier. -/
theorem localDirectCompletionClock_expectation_polynomial_fifth_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) ≤
      localDirectPolynomialJumpConstant * (m + 1 : ℝ≥0∞) ^ 5 :=
  (localDirectCompletionClock_expectation_le m).trans
    (localDirectPolynomialCost_le m)

def sizeParametricStarChainLocalDirectJumpAbsorptionScope : String :=
  "fixed finite record budget; phase-local direct jump law; remaining-capacity natural rank; every active adapted positive successor preserves Good and cannot increase rank; exact four-row local progress block; variable genuine localAlignmentRoute ends in one accepted write; terminal rows alone may self-pad and all active padding is a genuine local inadmissible count-preserving move; per-rank geometric waiting inherited from FiniteRankedProgressAbsorption; almost-sure direct-skeleton completion; expected genuine jump count at most 4*m/q and at most C*(m+1)^5 for a budget-independent explicit C; exact zero-budget completion clock; no policy-row/direct-row identification, optional stopping, Wald identity, continuous physical completion time, cross-budget projectivity, continuum, optimality, or runtime conformance"

end

end SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption

end Foundation.Rung0
