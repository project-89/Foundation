/-
IV-03: one-step count-plus-core update compatibility at a fixed record budget.

The update is the unchanged local law, policy, gate, and advance.  The count
is global bookkeeping, not a spatial phase cylinder.  No reachable invariant,
full-history restriction across volumes, generator, normalized kernel, process,
or infinite-volume result is asserted here.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetCylinderCompatibility

namespace Foundation.Rung0
namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics DegreeThreeStarChain SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding FiniteRecordBudgetAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics
open Classical

noncomputable section

/-- The next task from an active count, with volume and budget kept separate. -/
def localVolumeCurrentTask {volume budget : ℕ} (hbudget : budget ≤ volume)
    (state : LocalVolumeBudgetState volume budget)
    (hactive : ¬ state.history.Terminal) : Task volume :=
  ⟨state.history.count,
    (ExactHistory.count_lt_budget_of_not_terminal state.history hactive).trans_le hbudget⟩

@[simp] theorem localVolumeCurrentTask_val {volume budget : ℕ}
    (hbudget : budget ≤ volume) (state : LocalVolumeBudgetState volume budget)
    (hactive : ¬ state.history.Terminal) :
    (localVolumeCurrentTask hbudget state hactive).val = state.history.count := rfl

/-- A pointwise source premise only; no reachability or preservation is built in. -/
def LocalVolumeActiveNonaligned {volume budget : ℕ} (hbudget : budget ≤ volume)
    (state : LocalVolumeBudgetState volume budget) : Prop :=
  ∀ hactive : ¬ state.history.Terminal,
    ¬ LocalAligned (localVolumeCurrentTask hbudget state hactive) state.phase

/-- Count plus strict-core phase; histories are not transported across volumes. -/
def localVolumeCountCoreObservation {radius volume budget : ℕ}
    (h : radius < volume) (state : LocalVolumeBudgetState volume budget) :
    ℕ × LocalVolumeCorePhase radius :=
  (state.history.count, localVolumeCorePhaseRestrict h state.phase)

/-- An addressed proposal fed to precisely the original policy and update. -/
def localVolumeAddressedUpdate {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) (index : Site volume × Bool) :
    LocalVolumeBudgetState volume budget :=
  advance (localJointLaw volume) (policyAt (localJointLaw volume) state) state
    (indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index)

theorem localVolumeAddressedMove {volume : ℕ} (phase : PhaseState volume)
    (index : Site volume × Bool) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0) phase
      (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) :=
  indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) phase index

theorem localVolumeAddressedNeighbor_ne {volume : ℕ} (phase : PhaseState volume)
    (index : Site volume × Bool) :
    indexedCyclicNeighbor (dyadicResolution_positive 0) phase index ≠ phase :=
  (Classical.choose_spec (localVolumeAddressedMove phase index)).1.symm

theorem localVolumeActualFieldAdapted_policy {volume budget : ℕ}
    (hbudget : budget ≤ volume) (state : LocalVolumeBudgetState volume budget)
    (hadapted : LocalVolumeActualFieldAdapted volume budget state)
    (hactive : ¬ state.history.Terminal) :
    policyAt (localJointLaw volume) state =
      some (localVolumeCurrentTask hbudget state hactive) := by
  change selectUniqueHot (preCoupling (localJointLaw volume) state) = _
  rw [hadapted]
  exact actual_selection (localVolumeCurrentTask hbudget state hactive)

theorem localVolumeAddressedUpdate_of_terminal {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) (index : Site volume × Bool)
    (hterminal : state.history.Terminal) :
    localVolumeAddressedUpdate state index = state :=
  advance_of_terminal (localJointLaw volume) _ state _ hterminal

theorem localVolumeAddressedUpdate_phase_of_active {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) (index : Site volume × Bool)
    (hactive : ¬ state.history.Terminal) :
    (localVolumeAddressedUpdate state index).phase =
      indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index :=
  advance_phase_of_not_terminal (localJointLaw volume) _ state _ hactive

/-- For an active addressed proposal, the unchanged gate reduces to alignment
of the actual selected task at the proposed endpoint. -/
theorem localVolumeAddressedUpdate_count_of_active {volume budget : ℕ}
    (hbudget : budget ≤ volume) (state : LocalVolumeBudgetState volume budget)
    (hadapted : LocalVolumeActualFieldAdapted volume budget state)
    (hactive : ¬ state.history.Terminal) (index : Site volume × Bool) :
    (localVolumeAddressedUpdate state index).history.count =
      if LocalAligned (localVolumeCurrentTask hbudget state hactive)
          (indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index)
      then state.history.count + 1 else state.history.count := by
  classical
  have hpolicy := localVolumeActualFieldAdapted_policy hbudget state hadapted hactive
  have hmove := localVolumeAddressedMove state.phase index
  have hne := localVolumeAddressedNeighbor_ne state.phase index
  by_cases haligned : LocalAligned (localVolumeCurrentTask hbudget state hactive)
      (indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index)
  · rw [if_pos haligned]
    apply count_advance_of_actual (localJointLaw volume) _ state _ hactive hne rfl
    change localWriteAdmissible _ (policyAt (localJointLaw volume) state) _ _
    rw [hpolicy]
    refine ⟨?_, haligned, hmove⟩
    exact hpolicy
  · rw [if_neg haligned]
    apply count_advance_of_inadmissible (localJointLaw volume) _ state _ hactive hne
    change ¬ localWriteAdmissible _ (policyAt (localJointLaw volume) state) _ _
    rw [hpolicy]
    exact fun h ↦ haligned h.2.1

/-- Strict slack in the record budget puts the entire current star in the core. -/
theorem localVolumeCurrentTask_starSite_lt_core {radius volume budget : ℕ}
    (hbudget : budget < radius) (hvolume : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (hactive : ¬ state.history.Terminal) (role : Fin 4) :
    (starSite (localVolumeCurrentTask (hbudget.le.trans hvolume.le) state hactive)
      role).val < 2 * radius + 1 := by
  have hc := ExactHistory.count_lt_budget_of_not_terminal state.history hactive
  fin_cases role <;>
    simp [starSite, center, leftArm, spoke, rightArm, connectorLeft,
      connectorRight, localVolumeCurrentTask] <;> omega

theorem localVolumeCurrentProfile_outsideCore {radius volume budget : ℕ}
    (hbudget : budget < radius) (hvolume : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (hactive : ¬ state.history.Terminal) (index : Site volume × Bool)
    (houtside : 2 * radius + 1 ≤ index.1.val) :
    starProfile (localVolumeCurrentTask (hbudget.le.trans hvolume.le) state hactive)
        (indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index) =
      starProfile (localVolumeCurrentTask (hbudget.le.trans hvolume.le) state hactive)
        state.phase := by
  funext role
  have hlt := localVolumeCurrentTask_starSite_lt_core hbudget hvolume state hactive role
  have hne : starSite
      (localVolumeCurrentTask (hbudget.le.trans hvolume.le) state hactive) role ≠
        index.1 := by
    intro h
    have := congrArg Fin.val h
    omega
  rcases index with ⟨site, direction⟩
  cases direction <;>
    simp [starProfile, indexedCyclicNeighbor, cyclicForwardConfiguration,
      cyclicBackwardConfiguration, hne]

/-- An outside-core proposal, including the halo endpoint, preserves the exact
history and core phase under the named nonalignment premise. -/
theorem localVolumeAddressedUpdate_outsideCore
    {radius volume budget : ℕ}
    (hbudget : budget < radius) (hvolume : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (hadapted : LocalVolumeActualFieldAdapted volume budget state)
    (hnonaligned : LocalVolumeActiveNonaligned
      (hbudget.le.trans hvolume.le) state)
    (index : Site volume × Bool)
    (houtside : 2 * radius + 1 ≤ index.1.val) :
    (localVolumeAddressedUpdate state index).history = state.history ∧
      localVolumeCorePhaseRestrict hvolume
          (localVolumeAddressedUpdate state index).phase =
        localVolumeCorePhaseRestrict hvolume state.phase := by
  classical
  by_cases hterminal : state.history.Terminal
  · rw [localVolumeAddressedUpdate_of_terminal state index hterminal]
    exact ⟨rfl, rfl⟩
  · have hpolicy := localVolumeActualFieldAdapted_policy
      (hbudget.le.trans hvolume.le) state hadapted hterminal
    have hprofile := localVolumeCurrentProfile_outsideCore
      hbudget hvolume state hterminal index houtside
    have hnot : ¬ LocalAligned
        (localVolumeCurrentTask (hbudget.le.trans hvolume.le) state hterminal)
        (indexedCyclicNeighbor (dyadicResolution_positive 0) state.phase index) := by
      intro haligned
      exact hnonaligned hterminal
        ((localAligned_iff_of_starProfile_eq _ hprofile).mp haligned)
    constructor
    · apply history_advance_of_inadmissible (localJointLaw volume) _ state _
        hterminal (localVolumeAddressedNeighbor_ne state.phase index)
      change ¬ localWriteAdmissible _ (policyAt (localJointLaw volume) state) _ _
      rw [hpolicy]
      exact fun h ↦ hnot h.2.1
    · rw [localVolumeAddressedUpdate_phase_of_active state index hterminal]
      exact localVolumeCorePhaseRestrict_indexedNeighbor_of_outside
        hvolume state.phase index houtside

/-- Halo agreement transports an embedded task's exact four-letter profile. -/
theorem localVolumeTask_profile_restrict {radius volume : ℕ}
    (h : radius ≤ volume) (task : Task radius) (phase : PhaseState volume) :
    starProfile (localVolumeTaskEmbed h task) phase =
      starProfile task (localVolumePhaseRestrict h phase) := by
  funext role
  change phase (starSite (localVolumeTaskEmbed h task) role) =
    phase (localVolumeSiteEmbed h (starSite task role))
  congr 1
  apply Fin.ext
  fin_cases role <;>
    simp [starSite, localVolumeTaskEmbed,
      localVolumeSiteEmbed, center, leftArm, spoke, rightArm, connectorLeft, connectorRight]

theorem localVolumeTask_aligned_restrict {radius volume : ℕ}
    (h : radius ≤ volume) (task : Task radius) (phase : PhaseState volume) :
    LocalAligned (localVolumeTaskEmbed h task) phase ↔
      LocalAligned task (localVolumePhaseRestrict h phase) := by
  rw [← profileAligned_iff_localAligned, ← profileAligned_iff_localAligned,
    localVolumeTask_profile_restrict]
  rfl

/-- The same core site AND cyclic direction have matching count/core updates.
The source nonalignment premises are retained as part of the common IV-03
contract; they are load-bearing for the outside-core clause above. -/
theorem localVolumeCoreAddressedUpdate_countCore_compatible
    {radius innerVolume outerVolume budget : ℕ}
    (hbudget : budget < radius)
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (innerState : LocalVolumeBudgetState innerVolume budget)
    (outerState : LocalVolumeBudgetState outerVolume budget)
    (hcount : innerState.history.count = outerState.history.count)
    (hinnerAdapted : LocalVolumeActualFieldAdapted innerVolume budget innerState)
    (houterAdapted : LocalVolumeActualFieldAdapted outerVolume budget outerState)
    (_hinnerNonaligned : LocalVolumeActiveNonaligned
      (hbudget.le.trans hinner.le) innerState)
    (_houterNonaligned : LocalVolumeActiveNonaligned
      ((hbudget.le.trans hinner.le).trans houter) outerState)
    (hphase : localVolumePhaseRestrict hinner.le innerState.phase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerState.phase)
    (index : LocalVolumeCoreSite radius × Bool) :
    localVolumeCountCoreObservation hinner
        (localVolumeAddressedUpdate innerState (localVolumeCoreAddressEmbed hinner index)) =
      localVolumeCountCoreObservation (hinner.trans_le houter)
        (localVolumeAddressedUpdate outerState
          (localVolumeCoreAddressEmbed (hinner.trans_le houter) index)) := by
  classical
  have hterminal : innerState.history.Terminal ↔ outerState.history.Terminal := by
    change innerState.history.count = budget ↔ outerState.history.count = budget
    rw [hcount]
  have hcore : localVolumeCorePhaseRestrict hinner innerState.phase =
      localVolumeCorePhaseRestrict (hinner.trans_le houter) outerState.phase := by
    rw [localVolumeCorePhaseRestrict_eq_haloRestrict,
      localVolumeCorePhaseRestrict_eq_haloRestrict, hphase]
  by_cases hi : innerState.history.Terminal
  · rw [localVolumeAddressedUpdate_of_terminal _ _ hi,
      localVolumeAddressedUpdate_of_terminal _ _ (hterminal.mp hi)]
    exact Prod.ext hcount hcore
  · have ho : ¬ outerState.history.Terminal := fun h ↦ hi (hterminal.mpr h)
    let task : Task radius := ⟨innerState.history.count,
      (ExactHistory.count_lt_budget_of_not_terminal innerState.history hi).trans hbudget⟩
    have hti : localVolumeCurrentTask (hbudget.le.trans hinner.le) innerState hi =
        localVolumeTaskEmbed hinner.le task := by apply Fin.ext; rfl
    have hto : localVolumeCurrentTask ((hbudget.le.trans hinner.le).trans houter)
        outerState ho = localVolumeTaskEmbed (hinner.le.trans houter) task := by
      apply Fin.ext
      exact hcount.symm
    have haligned :
        LocalAligned (localVolumeCurrentTask (hbudget.le.trans hinner.le) innerState hi)
          (indexedCyclicNeighbor (dyadicResolution_positive 0) innerState.phase
            (localVolumeCoreAddressEmbed hinner index)) ↔
        LocalAligned (localVolumeCurrentTask ((hbudget.le.trans hinner.le).trans houter)
          outerState ho)
          (indexedCyclicNeighbor (dyadicResolution_positive 0) outerState.phase
            (localVolumeCoreAddressEmbed (hinner.trans_le houter) index)) := by
      rw [hti, hto, localVolumeTask_aligned_restrict, localVolumeTask_aligned_restrict,
        localVolumePhaseRestrict_coreIndexedNeighbor,
        localVolumePhaseRestrict_coreIndexedNeighbor, hphase]
    apply Prod.ext
    · change (localVolumeAddressedUpdate _ _).history.count =
        (localVolumeAddressedUpdate _ _).history.count
      rw [localVolumeAddressedUpdate_count_of_active (hbudget.le.trans hinner.le)
          innerState hinnerAdapted hi,
        localVolumeAddressedUpdate_count_of_active ((hbudget.le.trans hinner.le).trans houter)
          outerState houterAdapted ho,
        propext haligned, hcount]
    · change localVolumeCorePhaseRestrict _ (localVolumeAddressedUpdate _ _).phase =
        localVolumeCorePhaseRestrict _ (localVolumeAddressedUpdate _ _).phase
      rw [localVolumeAddressedUpdate_phase_of_active _ _ hi,
        localVolumeAddressedUpdate_phase_of_active _ _ ho,
        localVolumeCorePhaseRestrict_indexedNeighbor,
        localVolumeCorePhaseRestrict_indexedNeighbor, hcore]

/-! ## Concrete controls: positive, two ambient obstructions, and stopping -/

theorem localVolumeRootState_active {volume budget : ℕ} (hbudget : 0 < budget)
    (phase : PhaseState volume) :
    ¬ (localVolumeRootState volume budget phase).history.Terminal := by
  change ¬ (0 = budget)
  omega

@[simp] theorem localVolumeRootState_currentTask {volume budget : ℕ}
    (hbudget : budget ≤ volume) (hvolume : 0 < volume) (phase : PhaseState volume)
    (hactive : ¬ (localVolumeRootState volume budget phase).history.Terminal) :
    localVolumeCurrentTask hbudget (localVolumeRootState volume budget phase) hactive =
      (⟨0, hvolume⟩ : Task volume) := by
  apply Fin.ext
  rfl

theorem localVolumeInitialRoot_nonaligned {volume budget : ℕ}
    (hbudget : budget ≤ volume) (hvolume : 0 < volume) :
    LocalVolumeActiveNonaligned hbudget
      (localVolumeRootState volume budget (initialPhase volume)) := by
  intro hactive
  rw [localVolumeRootState_currentTask hbudget hvolume]
  exact initialPhase_not_localAligned_taskZero hvolume

theorem localVolumeBudgetAddressedRawRate_positive {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) (index : Site volume × Bool) :
    0 < localVolumeBudgetAddressedRawRate state index :=
  localVolumeAddressedRawRate_positive volume _ _ index

/-- Reversing the named forward proposal returns exactly the original phase. -/
theorem localVolumeIndexedReverse_forward {volume : ℕ} (phase : PhaseState volume)
    (site : Site volume) :
    indexedCyclicNeighbor (dyadicResolution_positive 0)
      (forwardPhaseNeighbor phase site) (site, false) = phase := by
  funext other
  by_cases h : other = site
  · subst other
    simp [indexedCyclicNeighbor, cyclicBackwardConfiguration, forwardPhaseNeighbor,
      cyclicPred_succ (resolution := dyadicResolution 0) (by norm_num [dyadicResolution])]
  · simp [indexedCyclicNeighbor, cyclicBackwardConfiguration, forwardPhaseNeighbor, h]

theorem localVolumeInitialPhase_reverse_left (volume : ℕ) :
    indexedCyclicNeighbor (dyadicResolution_positive 0) (initialPhase volume)
      (leftBoundary volume, false) = zeroPhase volume := by
  funext site
  by_cases h : site = leftBoundary volume
  · subst site
    change cyclicPred (dyadicResolution_positive 0) phaseQuarter = phaseZero
    rw [← cyclicSucc_phaseZero]
    exact cyclicPred_succ (by norm_num [dyadicResolution]) phaseZero
  · simp [indexedCyclicNeighbor, cyclicBackwardConfiguration, initialPhase,
      pulsePhase, zeroPhase, h]

theorem localVolumeZeroPhase_aligned {volume : ℕ} (hvolume : 0 < volume) :
    LocalAligned (⟨0, hvolume⟩ : Task volume) (zeroPhase volume) := by
  simpa [destinationPhase, taskEven] using
    (destinationPhase_localAligned (⟨0, hvolume⟩ : Task volume))

theorem localVolumeInitialRoot_reverse_count {volume : ℕ} (hvolume : 0 < volume) :
    (localVolumeAddressedUpdate (localVolumeRootState volume 1 (initialPhase volume))
      (leftBoundary volume, false)).history.count = 1 := by
  have hactive := localVolumeRootState_active (volume := volume) (by decide : 0 < 1)
    (initialPhase volume)
  rw [localVolumeAddressedUpdate_count_of_active (by omega)
    _ (localVolumeRootState_actualFieldAdapted _ _ _) hactive]
  rw [localVolumeRootState_currentTask (by omega) hvolume,
    show (localVolumeRootState volume 1 (initialPhase volume)).phase = initialPhase volume
      from rfl, localVolumeInitialPhase_reverse_left,
    if_pos (localVolumeZeroPhase_aligned hvolume)]
  rfl

theorem localVolumeUniformRoot_reverse_count {volume : ℕ} (hvolume : 0 < volume)
    (site : Site volume) :
    (localVolumeAddressedUpdate
      (localVolumeRootState volume 1 (forwardPhaseNeighbor (uniformQuarterPhase volume) site))
      (site, false)).history.count = 1 := by
  have hactive := localVolumeRootState_active (volume := volume) (by decide : 0 < 1)
    (forwardPhaseNeighbor (uniformQuarterPhase volume) site)
  rw [localVolumeAddressedUpdate_count_of_active (by omega)
    _ (localVolumeRootState_actualFieldAdapted _ _ _) hactive]
  rw [localVolumeRootState_currentTask (by omega) hvolume,
    show (localVolumeRootState volume 1
      (forwardPhaseNeighbor (uniformQuarterPhase volume) site)).phase =
      forwardPhaseNeighbor (uniformQuarterPhase volume) site from rfl,
    localVolumeIndexedReverse_forward,
    if_pos (uniformQuarterPhase_localAligned_taskZero hvolume)]
  rfl

/-- The positive core proposal genuinely changes the observed phase. -/
theorem localVolumeInitialRoot_reverse_core_ne {radius volume : ℕ}
    (hvolume : radius < volume) :
    localVolumeCorePhaseRestrict hvolume
        (localVolumeAddressedUpdate (localVolumeRootState volume 1 (initialPhase volume))
          (leftBoundary volume, false)).phase ≠
      localVolumeCorePhaseRestrict hvolume (initialPhase volume) := by
  rw [localVolumeAddressedUpdate_phase_of_active _ _
    (localVolumeRootState_active (by decide : 0 < 1) _)]
  change localVolumeCorePhaseRestrict hvolume
    (indexedCyclicNeighbor (dyadicResolution_positive 0) (initialPhase volume)
      (leftBoundary volume, false)) ≠ _
  rw [localVolumeInitialPhase_reverse_left]
  intro h
  have hp := congrFun h (⟨0, by omega⟩ : LocalVolumeCoreSite radius)
  apply phaseZero_ne_phaseQuarter
  simpa [localVolumeCorePhaseRestrict, localVolumeCoreSiteEmbed,
    initialPhase, pulsePhase, zeroPhase, leftBoundary] using hp

/-- Explicit positive pair: accepted core moves and inert outside-core moves
both have strictly positive raw physical rates. -/
theorem localVolumeBudgetOneRadiusTwo_three_four_update_regression :
    let innerState := localVolumeRootState 3 1 (initialPhase 3)
    let outerState := localVolumeRootState 4 1 (initialPhase 4)
    let innerCore : Site 3 × Bool := (leftBoundary 3, false)
    let outerCore : Site 4 × Bool := (leftBoundary 4, false)
    let innerOutside : Site 3 × Bool := (⟨5, by decide⟩, true)
    let outerOutside : Site 4 × Bool := (⟨5, by decide⟩, true)
    LocalVolumeActualFieldAdapted 3 1 innerState ∧
    LocalVolumeActualFieldAdapted 4 1 outerState ∧
    ¬ innerState.history.Terminal ∧ ¬ outerState.history.Terminal ∧
    LocalVolumeActiveNonaligned (by decide : 1 ≤ 3) innerState ∧
    LocalVolumeActiveNonaligned (by decide : 1 ≤ 4) outerState ∧
    innerState.history.count = outerState.history.count ∧
    localVolumePhaseRestrict (by decide : 2 ≤ 3) innerState.phase =
      localVolumePhaseRestrict (by decide : 2 ≤ 4) outerState.phase ∧
    0 < localVolumeBudgetAddressedRawRate innerState innerCore ∧
    0 < localVolumeBudgetAddressedRawRate outerState outerCore ∧
    localVolumeCountCoreObservation (by decide : 2 < 3)
        (localVolumeAddressedUpdate innerState innerCore) =
      localVolumeCountCoreObservation (by decide : 2 < 4)
        (localVolumeAddressedUpdate outerState outerCore) ∧
    (localVolumeAddressedUpdate innerState innerCore).history.count = 1 ∧
    (localVolumeAddressedUpdate outerState outerCore).history.count = 1 ∧
    localVolumeCorePhaseRestrict (by decide : 2 < 3)
        (localVolumeAddressedUpdate innerState innerCore).phase ≠
      localVolumeCorePhaseRestrict (by decide : 2 < 3) innerState.phase ∧
    localVolumeCorePhaseRestrict (by decide : 2 < 4)
        (localVolumeAddressedUpdate outerState outerCore).phase ≠
      localVolumeCorePhaseRestrict (by decide : 2 < 4) outerState.phase ∧
    0 < localVolumeBudgetAddressedRawRate innerState innerOutside ∧
    0 < localVolumeBudgetAddressedRawRate outerState outerOutside ∧
    (localVolumeAddressedUpdate innerState innerOutside).history = innerState.history ∧
    (localVolumeAddressedUpdate outerState outerOutside).history = outerState.history ∧
    localVolumeCorePhaseRestrict (by decide : 2 < 3)
        (localVolumeAddressedUpdate innerState innerOutside).phase =
      localVolumeCorePhaseRestrict (by decide : 2 < 3) innerState.phase ∧
    localVolumeCorePhaseRestrict (by decide : 2 < 4)
        (localVolumeAddressedUpdate outerState outerOutside).phase =
      localVolumeCorePhaseRestrict (by decide : 2 < 4) outerState.phase := by
  dsimp only
  have ha3 := localVolumeRootState_actualFieldAdapted 3 1 (initialPhase 3)
  have ha4 := localVolumeRootState_actualFieldAdapted 4 1 (initialPhase 4)
  have hn3 := localVolumeInitialRoot_nonaligned (budget := 1) (by decide : 1 ≤ 3)
    (by decide : 0 < 3)
  have hn4 := localVolumeInitialRoot_nonaligned (budget := 1) (by decide : 1 ≤ 4)
    (by decide : 0 < 4)
  have hp : localVolumePhaseRestrict (by decide : 2 ≤ 3) (initialPhase 3) =
      localVolumePhaseRestrict (by decide : 2 ≤ 4) (initialPhase 4) := by simp
  have ho3 := localVolumeAddressedUpdate_outsideCore (by decide : 1 < 2)
    (by decide : 2 < 3) _ ha3 hn3 (⟨5, by decide⟩, true) (by decide)
  have ho4 := localVolumeAddressedUpdate_outsideCore (by decide : 1 < 2)
    (by decide : 2 < 4) _ ha4 hn4 (⟨5, by decide⟩, true) (by decide)
  refine ⟨ha3, ha4, localVolumeRootState_active (by decide) _,
    localVolumeRootState_active (by decide) _, hn3, hn4, rfl, hp,
    localVolumeBudgetAddressedRawRate_positive _ _,
    localVolumeBudgetAddressedRawRate_positive _ _, ?_,
    localVolumeInitialRoot_reverse_count (by decide),
    localVolumeInitialRoot_reverse_count (by decide),
    localVolumeInitialRoot_reverse_core_ne (by decide),
    localVolumeInitialRoot_reverse_core_ne (by decide),
    localVolumeBudgetAddressedRawRate_positive _ _,
    localVolumeBudgetAddressedRawRate_positive _ _,
    ho3.1, ho4.1, ho3.2, ho4.2⟩
  exact localVolumeCoreAddressedUpdate_countCore_compatible
    (by decide : 1 < 2) (by decide : 2 < 3) (by decide : 3 ≤ 4)
    _ _ rfl ha3 ha4 hn3 hn4 hp (⟨0, by decide⟩, false)

/-- With no strict budget buffer, the halo endpoint can complete alignment
and append a record without changing any strict-core phase. Ambient only. -/
theorem localVolumeBudgetRadiusOne_halo_countIncrement :
    let site : Site 2 := ⟨3, by decide⟩
    let state := localVolumeRootState 2 1
      (forwardPhaseNeighbor (uniformQuarterPhase 2) site)
    let index : Site 2 × Bool := (site, false)
    LocalVolumeActualFieldAdapted 2 1 state ∧
    ¬ state.history.Terminal ∧
    ¬ LocalAligned (⟨0, by decide⟩ : Task 2) state.phase ∧
    0 < localVolumeBudgetAddressedRawRate state index ∧
    (localVolumeAddressedUpdate state index).phase = uniformQuarterPhase 2 ∧
    localVolumeCorePhaseRestrict (by decide : 1 < 2)
        (localVolumeAddressedUpdate state index).phase =
      localVolumeCorePhaseRestrict (by decide : 1 < 2) state.phase ∧
    (localVolumeAddressedUpdate state index).history.count = state.history.count + 1 := by
  dsimp only
  have hactive := localVolumeRootState_active (volume := 2) (by decide : 0 < 1)
    (forwardPhaseNeighbor (uniformQuarterPhase 2) ⟨3, by decide⟩)
  refine ⟨localVolumeRootState_actualFieldAdapted _ _ _, hactive, ?_,
    localVolumeBudgetAddressedRawRate_positive _ _, ?_, ?_, ?_⟩
  · rw [← profileAligned_iff_localAligned]
    decide
  · rw [localVolumeAddressedUpdate_phase_of_active _ _ hactive]
    exact localVolumeIndexedReverse_forward _ _
  · rw [localVolumeAddressedUpdate_phase_of_active _ _ hactive]
    exact localVolumeCorePhaseRestrict_indexedNeighbor_of_outside
      (by decide : 1 < 2) _ _ (by decide)
  · exact localVolumeUniformRoot_reverse_count (by decide : 0 < 2) _

/-- Dropping only source nonalignment permits a far-boundary record write,
despite strict budget slack and an unchanged core. This is an ambient witness,
not a statement about the canonical reachable law. -/
theorem localVolumeBudgetOneRadiusTwo_alignedOutside_countIncrement :
    let site : Site 3 := ⟨7, by decide⟩
    let state := localVolumeRootState 3 1
      (forwardPhaseNeighbor (uniformQuarterPhase 3) site)
    let index : Site 3 × Bool := (site, false)
    LocalVolumeActualFieldAdapted 3 1 state ∧
    ¬ state.history.Terminal ∧
    LocalAligned (⟨0, by decide⟩ : Task 3) state.phase ∧
    0 < localVolumeBudgetAddressedRawRate state index ∧
    (localVolumeAddressedUpdate state index).phase = uniformQuarterPhase 3 ∧
    localVolumeCorePhaseRestrict (by decide : 2 < 3)
        (localVolumeAddressedUpdate state index).phase =
      localVolumeCorePhaseRestrict (by decide : 2 < 3) state.phase ∧
    (localVolumeAddressedUpdate state index).history.count = state.history.count + 1 := by
  dsimp only
  have hactive := localVolumeRootState_active (volume := 3) (by decide : 0 < 1)
    (forwardPhaseNeighbor (uniformQuarterPhase 3) ⟨7, by decide⟩)
  refine ⟨localVolumeRootState_actualFieldAdapted _ _ _, hactive, ?_,
    localVolumeBudgetAddressedRawRate_positive _ _, ?_, ?_, ?_⟩
  · rw [← profileAligned_iff_localAligned]
    decide
  · rw [localVolumeAddressedUpdate_phase_of_active _ _ hactive]
    exact localVolumeIndexedReverse_forward _ _
  · rw [localVolumeAddressedUpdate_phase_of_active _ _ hactive]
    exact localVolumeCorePhaseRestrict_indexedNeighbor_of_outside
      (by decide : 2 < 3) _ _ (by decide)
  · exact localVolumeUniformRoot_reverse_count (by decide : 0 < 3) _

theorem localVolumeBudgetZero_addressedUpdate_eq_self {volume : ℕ}
    (state : LocalVolumeBudgetState volume 0) (index : Site volume × Bool) :
    localVolumeAddressedUpdate state index = state :=
  localVolumeAddressedUpdate_of_terminal state index (ExactHistory.terminal_budget_zero _)

theorem localVolumeBudgetZero_update_stopped_policy_present
    (volume : ℕ) (hvolume : 0 < volume) (phase : PhaseState volume)
    (index : Site volume × Bool) :
    let state := localVolumeRootState volume 0 phase
    state.history.Terminal ∧
      policyAt (localJointLaw volume) state = some (⟨0, hvolume⟩ : Task volume) ∧
      localVolumeAddressedUpdate state index = state := by
  have h := localVolumeBudgetZero_stopped_but_policy_present volume hvolume phase (fun _ ↦ 0)
  exact ⟨h.1, h.2.1, localVolumeBudgetZero_addressedUpdate_eq_self _ _⟩

end
end SizeParametricStarChainJointAdaptiveProcess
end Foundation.Rung0
