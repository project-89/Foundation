/-
IV04: sharp goodness along finite supported addressed paths at a fixed budget.
The old law, policy, decoder, clock, and write gate are unchanged. Reachability
below is deterministic finite-list reachability, not a probability-support or
infinite-volume statement.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCoreUpdateCompatibility

namespace Foundation.Rung0
namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics DegreeThreeStarChain SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding FiniteRecordBudgetAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics
open Classical

noncomputable section

/-- Separate-budget sharp goodness, with both load-bearing source conditions. -/
def LocalVolumeSharpGood {volume budget : ℕ} (hbudget : budget ≤ volume)
    (state : LocalVolumeBudgetState volume budget) : Prop :=
  LocalVolumeActualFieldAdapted volume budget state ∧
    LocalVolumeActiveNonaligned hbudget state

/-- Replay closure needs no support assumption; the sharper phase invariant does. -/
theorem localVolumeActualFieldAdapted_advance {volume budget : ℕ}
    (hbudget : budget ≤ volume) {state : LocalVolumeBudgetState volume budget}
    (hadapted : LocalVolumeActualFieldAdapted volume budget state)
    (nextPhase : PhaseState volume) :
    LocalVolumeActualFieldAdapted volume budget
      (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
        state nextPhase) := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (localJointLaw volume)
      (policyAt (localJointLaw volume) state) state nextPhase hterminal]
    exact hadapted
  · have hcount : state.history.count < volume :=
      (ExactHistory.count_lt_budget_of_not_terminal state.history hterminal).trans_le hbudget
    let task : Task volume := ⟨state.history.count, hcount⟩
    have hpolicy : policyAt (localJointLaw volume) state = some task := by
      change selectUniqueHot (preCoupling (localJointLaw volume) state) = some task
      rw [hadapted]
      exact actual_selection task
    rw [hpolicy]
    by_cases hself : nextPhase = state.phase
    · subst nextPhase
      rw [advance_self]
      exact hadapted
    · by_cases hadmissible : (localJointLaw volume).admissible
          (preCoupling (localJointLaw volume) state) (some task)
          state.phase nextPhase
      · have haligned : LocalAligned task nextPhase := hadmissible.2.1
        unfold LocalVolumeActualFieldAdapted
        calc
          preCoupling (localJointLaw volume)
              (advance (localJointLaw volume) (some task) state nextPhase) =
              actualActuator (preCoupling (localJointLaw volume) state)
                (some task) state.phase nextPhase :=
            preCoupling_advance_of_actual (localJointLaw volume) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible
          _ = actualActuator (actualField volume state.history.count)
                (some task) state.phase nextPhase := by rw [hadapted]
          _ = actualField volume (state.history.count + 1) := by
            rw [actualActuator_localAligned_exact _ task _ _ haligned]
            exact (actual_step_is_selected_CLR task).symm
          _ = actualField volume
              (advance (localJointLaw volume) (some task) state nextPhase).history.count := by
            rw [count_advance_of_actual (localJointLaw volume) (some task) state
              nextPhase hterminal hself hpolicy.symm hadmissible]
      · unfold LocalVolumeActualFieldAdapted
        rw [preCoupling_advance_of_inadmissible (localJointLaw volume) (some task)
          state nextPhase hterminal hself hadmissible,
          count_advance_of_inadmissible (localJointLaw volume) (some task)
            state nextPhase hterminal hself hadmissible]
        exact hadapted

/-- The canonical phase is essential: arbitrary phase roots need not be good. -/
theorem localVolumeSharpGood_initial {volume budget : ℕ}
    (hbudget : budget ≤ volume) :
    LocalVolumeSharpGood hbudget
      (localVolumeRootState volume budget (initialPhase volume)) := by
  refine ⟨localVolumeRootState_actualFieldAdapted _ _ _, ?_⟩
  by_cases hvolume : 0 < volume
  · exact localVolumeInitialRoot_nonaligned hbudget hvolume
  · have hv : volume = 0 := by omega
    have hb : budget = 0 := by omega
    subst budget
    intro hactive
    exact False.elim (hactive (ExactHistory.terminal_budget_zero _))

/-- Genuine supported moves preserve sharp goodness. Accepted old-task alignment
excludes next-task alignment by the shared connector and alternating target. -/
theorem localVolumeSharpGood_advance_of_move {volume budget : ℕ}
    (hbudget : budget ≤ volume) {state : LocalVolumeBudgetState volume budget}
    (hgood : LocalVolumeSharpGood hbudget state) {nextPhase : PhaseState volume}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    LocalVolumeSharpGood hbudget
      (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
        state nextPhase) := by
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (localJointLaw volume)
      (policyAt (localJointLaw volume) state) state nextPhase hterminal]
    exact hgood
  · let task := localVolumeCurrentTask hbudget state hterminal
    have hpolicy : policyAt (localJointLaw volume) state = some task :=
      localVolumeActualFieldAdapted_policy hbudget state hgood.1 hterminal
    have hselect : selectUniqueHot (preCoupling (localJointLaw volume) state) =
        some task := hpolicy
    have hself : nextPhase ≠ state.phase :=
      (Classical.choose_spec hmove).1.symm
    refine ⟨localVolumeActualFieldAdapted_advance hbudget hgood.1 nextPhase, ?_⟩
    intro hnextActive
    by_cases hadmissible : (localJointLaw volume).admissible
        (preCoupling (localJointLaw volume) state)
        (policyAt (localJointLaw volume) state) state.phase nextPhase
    · have hcount :
          (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
            state nextPhase).history.count = state.history.count + 1 :=
        count_advance_of_actual (localJointLaw volume)
          (policyAt (localJointLaw volume) state) state nextPhase hterminal hself rfl hadmissible
      have hnext : task.val + 1 < volume := by
        have hbound := (ExactHistory.count_lt_budget_of_not_terminal
          (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
            state nextPhase).history hnextActive).trans_le hbudget
        simpa [task, localVolumeCurrentTask, hcount] using hbound
      have hcurrent :
          localVolumeCurrentTask hbudget
            (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
              state nextPhase) hnextActive = nextTask task hnext := by
        apply Fin.ext
        simp only [localVolumeCurrentTask_val, nextTask_val]
        exact hcount
      have haligned : LocalAligned task nextPhase := by
        rw [hpolicy] at hadmissible
        exact hadmissible.2.1
      rw [hcurrent, advance_phase_of_not_terminal (localJointLaw volume)
        (policyAt (localJointLaw volume) state) state nextPhase hterminal]
      exact localAligned_not_nextTask task hnext haligned
    · have hhistory :
          (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
            state nextPhase).history = state.history :=
        history_advance_of_inadmissible (localJointLaw volume)
          (policyAt (localJointLaw volume) state) state nextPhase hterminal hself hadmissible
      have hcurrent :
          localVolumeCurrentTask hbudget
            (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
              state nextPhase) hnextActive = task := by
        apply Fin.ext
        simp only [localVolumeCurrentTask_val]
        rw [hhistory]
        rfl
      rw [hcurrent, advance_phase_of_not_terminal (localJointLaw volume)
        (policyAt (localJointLaw volume) state) state nextPhase hterminal]
      intro haligned
      apply hadmissible
      rw [hpolicy]
      exact ⟨hselect, haligned, hmove⟩

theorem localVolumeSharpGood_advance_self {volume budget : ℕ}
    (hbudget : budget ≤ volume) {state : LocalVolumeBudgetState volume budget}
    (hgood : LocalVolumeSharpGood hbudget state) :
    LocalVolumeSharpGood hbudget
      (advance (localJointLaw volume) (policyAt (localJointLaw volume) state)
        state state.phase) := by
  simpa only [advance_self] using hgood

theorem localVolumeSharpGood_addressedUpdate {volume budget : ℕ}
    (hbudget : budget ≤ volume) {state : LocalVolumeBudgetState volume budget}
    (hgood : LocalVolumeSharpGood hbudget state) (index : Site volume × Bool) :
    LocalVolumeSharpGood hbudget (localVolumeAddressedUpdate state index) :=
  localVolumeSharpGood_advance_of_move hbudget hgood
    (localVolumeAddressedMove state.phase index)

/-- Finite deterministic proposal path. No path probability is defined here. -/
def localVolumeAddressedPath {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) :
    List (Site volume × Bool) → LocalVolumeBudgetState volume budget
  | [] => state
  | index :: tail => localVolumeAddressedPath (localVolumeAddressedUpdate state index) tail

theorem localVolumeSharpGood_addressedPath_of_good {volume budget : ℕ}
    (hbudget : budget ≤ volume) (indices : List (Site volume × Bool))
    (state : LocalVolumeBudgetState volume budget) (hgood : LocalVolumeSharpGood hbudget state) :
    LocalVolumeSharpGood hbudget (localVolumeAddressedPath state indices) := by
  induction indices generalizing state with
  | nil => exact hgood
  | cons index tail ih =>
      exact ih _ (localVolumeSharpGood_addressedUpdate hbudget hgood index)

theorem localVolumeSharpGood_addressedPath {volume budget : ℕ}
    (hbudget : budget ≤ volume) (indices : List (Site volume × Bool)) :
    LocalVolumeSharpGood hbudget
      (localVolumeAddressedPath
        (localVolumeRootState volume budget (initialPhase volume)) indices) :=
  localVolumeSharpGood_addressedPath_of_good hbudget indices _
    (localVolumeSharpGood_initial hbudget)

/-- Reachable-state use of IV03, without transporting histories across volumes. -/
theorem localVolumeSharpGood_reachable_outsideCore {radius volume budget : ℕ}
    (hbudget : budget < radius) (hvolume : radius < volume)
    (indices : List (Site volume × Bool)) (index : Site volume × Bool)
    (houtside : 2 * radius + 1 ≤ index.1.val) :
    let state := localVolumeAddressedPath
      (localVolumeRootState volume budget (initialPhase volume)) indices
    (localVolumeAddressedUpdate state index).history = state.history ∧
      localVolumeCorePhaseRestrict hvolume (localVolumeAddressedUpdate state index).phase =
        localVolumeCorePhaseRestrict hvolume state.phase := by
  dsimp only
  have hgood := localVolumeSharpGood_addressedPath (hbudget.le.trans hvolume.le) indices
  exact localVolumeAddressedUpdate_outsideCore hbudget hvolume _ hgood.1 hgood.2 index houtside

/-! ## Preregistered nonvacuous and negative controls -/

theorem localVolumeInitialRoot_reverse_count_positiveBudget {volume budget : ℕ}
    (hbudget : budget ≤ volume) (hpositive : 0 < budget) :
    (localVolumeAddressedUpdate (localVolumeRootState volume budget (initialPhase volume))
      (leftBoundary volume, false)).history.count = 1 := by
  have hvolume : 0 < volume := by omega
  have hactive := localVolumeRootState_active (volume := volume) hpositive (initialPhase volume)
  rw [localVolumeAddressedUpdate_count_of_active hbudget
    _ (localVolumeRootState_actualFieldAdapted _ _ _) hactive]
  rw [localVolumeRootState_currentTask hbudget hvolume,
    show (localVolumeRootState volume budget (initialPhase volume)).phase = initialPhase volume
      from rfl, localVolumeInitialPhase_reverse_left,
    if_pos (localVolumeZeroPhase_aligned hvolume)]
  rfl

theorem localVolumeInitialRoot_reverse_phase_positiveBudget {volume budget : ℕ}
    (hpositive : 0 < budget) :
    (localVolumeAddressedUpdate (localVolumeRootState volume budget (initialPhase volume))
      (leftBoundary volume, false)).phase = zeroPhase volume := by
  rw [localVolumeAddressedUpdate_phase_of_active _ _
    (localVolumeRootState_active hpositive _)]
  exact localVolumeInitialPhase_reverse_left volume

/-- The two accepted moves are literal addresses zero/backward and three/forward.
The intermediate state is active, so its nonalignment is not terminal vacuity. -/
theorem localVolumeBudgetTwo_twoStep_regression (volume : ℕ)
    (hvolume : volume = 4 ∨ volume = 5) :
    let initial := localVolumeRootState volume 2 (initialPhase volume)
    let first := localVolumeAddressedUpdate initial (leftBoundary volume, false)
    let second := localVolumeAddressedUpdate first ((⟨3, by omega⟩ : Site volume), true)
    let outside : Site volume × Bool := (⟨7, by omega⟩, true)
    LocalVolumeSharpGood (by omega : 2 ≤ volume) initial ∧
    0 < localVolumeBudgetAddressedRawRate initial (leftBoundary volume, false) ∧
    first.history.count = 1 ∧ first.phase = zeroPhase volume ∧
    ¬ first.history.Terminal ∧ LocalVolumeSharpGood (by omega : 2 ≤ volume) first ∧
    0 < localVolumeBudgetAddressedRawRate first ((⟨3, by omega⟩ : Site volume), true) ∧
    second.history.count = 2 ∧ second.history.Terminal ∧
    0 < localVolumeBudgetAddressedRawRate first outside ∧
    (localVolumeAddressedUpdate first outside).history = first.history ∧
    localVolumeCorePhaseRestrict (by omega : 3 < volume)
        (localVolumeAddressedUpdate first outside).phase =
      localVolumeCorePhaseRestrict (by omega : 3 < volume) first.phase := by
  dsimp only
  let initial := localVolumeRootState volume 2 (initialPhase volume)
  let first := localVolumeAddressedUpdate initial (leftBoundary volume, false)
  have hb : 2 ≤ volume := by omega
  have hv : 0 < volume := by omega
  have hg0 : LocalVolumeSharpGood hb initial := localVolumeSharpGood_initial hb
  have hg1 : LocalVolumeSharpGood hb first :=
    localVolumeSharpGood_addressedUpdate hb hg0 _
  have hc1 : first.history.count = 1 :=
    localVolumeInitialRoot_reverse_count_positiveBudget hb (by decide)
  have hp1 : first.phase = zeroPhase volume :=
    localVolumeInitialRoot_reverse_phase_positiveBudget (by decide : 0 < 2)
  have ha1 : ¬ first.history.Terminal := by
    change ¬ first.history.count = 2
    omega
  let task : Task volume := ⟨1, by omega⟩
  have ht : localVolumeCurrentTask hb first ha1 = task := by
    apply Fin.ext
    exact hc1
  have hn : indexedCyclicNeighbor (dyadicResolution_positive 0)
      (zeroPhase volume) ((⟨3, by omega⟩ : Site volume), true) =
        destinationPhase task := by
    funext site
    simp [indexedCyclicNeighbor, cyclicForwardConfiguration, zeroPhase,
      destinationPhase, task, taskEven, pulsePhase, center, cyclicSucc_phaseZero,
      Function.update_apply]
  have hc2 : (localVolumeAddressedUpdate first
      ((⟨3, by omega⟩ : Site volume), true)).history.count = 2 := by
    rw [localVolumeAddressedUpdate_count_of_active hb first hg1.1 ha1,
      ht, hp1, hn, if_pos (destinationPhase_localAligned task), hc1]
  have ht2 : (localVolumeAddressedUpdate first
      ((⟨3, by omega⟩ : Site volume), true)).history.Terminal := hc2
  have hout := localVolumeAddressedUpdate_outsideCore (by decide : 2 < 3)
    (by omega : 3 < volume) first hg1.1 hg1.2 (⟨7, by omega⟩, true) (by norm_num)
  exact ⟨hg0, localVolumeBudgetAddressedRawRate_positive _ _, hc1, hp1, ha1, hg1,
    localVolumeBudgetAddressedRawRate_positive _ _, hc2, ht2,
    localVolumeBudgetAddressedRawRate_positive _ _, hout.1, hout.2⟩

/-- A multi-site replacement is not a physical proposal; both sites one and two
would have to be the unique moving site. -/
theorem localVolumeInitial_uniformQuarter_unsupported :
    ¬ CyclicNearestNeighborMove (dyadicResolution_positive 0)
      (initialPhase 4) (uniformQuarterPhase 4) := by
  rintro ⟨site, _hne, _hcyclic, hoff⟩
  have h1 : (⟨1, by decide⟩ : Site 4) = site := by
    by_contra hn
    have h := hoff (⟨1, by decide⟩ : Site 4) hn
    exact phaseZero_ne_phaseQuarter
      (by simpa [initialPhase, pulsePhase, leftBoundary, uniformQuarterPhase] using h)
  have h2 : (⟨2, by decide⟩ : Site 4) = site := by
    by_contra hn
    have h := hoff (⟨2, by decide⟩ : Site 4) hn
    exact phaseZero_ne_phaseQuarter
      (by simpa [initialPhase, pulsePhase, leftBoundary, uniformQuarterPhase] using h)
  have h := congrArg Fin.val (h1.trans h2.symm)
  norm_num at h

/-- Arbitrary-next-phase closure is false, but this witness has zero physical
rate and is not a supported addressed path or a probabilistic counterexample. -/
theorem localVolumeSharpGood_unsupportedProposal_counterexample :
    let initial := localVolumeRootState 4 2 (initialPhase 4)
    let next := advance (localJointLaw 4) (policyAt (localJointLaw 4) initial)
      initial (uniformQuarterPhase 4)
    LocalVolumeSharpGood (by decide : 2 ≤ 4) initial ∧
    ¬ CyclicNearestNeighborMove (dyadicResolution_positive 0)
      initial.phase (uniformQuarterPhase 4) ∧
    (physicalRates (preCoupling (localJointLaw 4) initial)).rate
      initial.phase (uniformQuarterPhase 4) = 0 ∧
    next = localVolumeRootState 4 2 (uniformQuarterPhase 4) ∧
    next.history.count = 0 ∧ ¬ next.history.Terminal ∧
    LocalAligned (⟨0, by decide⟩ : Task 4) next.phase ∧
    ¬ LocalVolumeSharpGood (by decide : 2 ≤ 4) next := by
  dsimp only
  let initial := localVolumeRootState 4 2 (initialPhase 4)
  have ha : ¬ initial.history.Terminal := localVolumeRootState_active (by decide) _
  have hp : policyAt (localJointLaw 4) initial = some (⟨0, by decide⟩ : Task 4) := by
    rw [localVolumeActualFieldAdapted_policy (by decide) initial
      (localVolumeRootState_actualFieldAdapted _ _ _) ha,
      localVolumeRootState_currentTask (by decide) (by decide)]
  have hself : uniformQuarterPhase 4 ≠ initial.phase := by
    intro heq
    have h := congrFun heq (⟨1, by decide⟩ : Site 4)
    exact phaseZero_ne_phaseQuarter
      (by simpa [initial, localVolumeRootState, initialPhase, pulsePhase,
        leftBoundary, uniformQuarterPhase] using h.symm)
  have hinadmissible : ¬ (localJointLaw 4).admissible
      (preCoupling (localJointLaw 4) initial)
      (policyAt (localJointLaw 4) initial) initial.phase (uniformQuarterPhase 4) := by
    change ¬ localWriteAdmissible _ _ _ _
    rw [hp]
    exact fun h ↦ localVolumeInitial_uniformQuarter_unsupported h.2.2
  have hnext : advance (localJointLaw 4) (policyAt (localJointLaw 4) initial)
      initial (uniformQuarterPhase 4) = localVolumeRootState 4 2 (uniformQuarterPhase 4) :=
    advance_of_inadmissible (localJointLaw 4) _ initial _ ha hself hinadmissible
  have hrate : (physicalRates (preCoupling (localJointLaw 4) initial)).rate
      initial.phase (uniformQuarterPhase 4) = 0 := by
    unfold physicalRates
    exact cyclicGridSparseKuramotoRate_eq_zero_of_forbidden 1 1 _ (by norm_num)
      (by norm_num) (by simpa [initial, localVolumeRootState] using
        localVolumeInitial_uniformQuarter_unsupported)
  refine ⟨localVolumeSharpGood_initial _, localVolumeInitial_uniformQuarter_unsupported,
    hrate, hnext, ?_⟩
  rw [hnext]
  have hactive := localVolumeRootState_active (volume := 4) (by decide : 0 < 2)
    (uniformQuarterPhase 4)
  refine ⟨rfl, hactive, uniformQuarterPhase_localAligned_taskZero (by decide), ?_⟩
  intro hgood
  have hn := hgood.2 hactive
  rw [localVolumeRootState_currentTask (by decide) (by decide)] at hn
  exact hn (uniformQuarterPhase_localAligned_taskZero (by decide))

/-- Zero capacity stops all addresses, even with a present task-zero selector;
one capacity stops exactly after the first accepted canonical pulse removal. -/
theorem localVolumeSharpGood_boundary_regression :
    (∀ (volume : ℕ) (state : LocalVolumeBudgetState volume 0) (index : Site volume × Bool),
      localVolumeAddressedUpdate state index = state) ∧
    (∀ (volume : ℕ) (hvolume : 0 < volume),
      policyAt (localJointLaw volume)
        (localVolumeRootState volume 0 (initialPhase volume)) =
          some (⟨0, hvolume⟩ : Task volume)) ∧
    (∀ (volume : ℕ) (hvolume : 0 < volume),
      let first := localVolumeAddressedUpdate
        (localVolumeRootState volume 1 (initialPhase volume)) (leftBoundary volume, false)
      first.history.count = 1 ∧ first.history.Terminal ∧
        ∀ index, localVolumeAddressedUpdate first index = first) := by
  refine ⟨fun _ state index ↦ localVolumeBudgetZero_addressedUpdate_eq_self state index,
    ?_, ?_⟩
  · intro volume hvolume
    exact (localVolumeBudgetZero_update_stopped_policy_present volume hvolume
      (initialPhase volume) (leftBoundary volume, false)).2.1
  · intro volume hvolume
    dsimp only
    have hc := localVolumeInitialRoot_reverse_count hvolume
    exact ⟨hc, hc, fun index ↦ localVolumeAddressedUpdate_of_terminal _ index hc⟩

end
end SizeParametricStarChainJointAdaptiveProcess
end Foundation.Rung0
