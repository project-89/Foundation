/-
Rung 0 -- reachable selected-star locality for the phase-local direct jump
process.

This file isolates the strengthened invariant needed to distinguish causal
selected-star writes from arbitrary adapted ambient states.  The invariant is
proved directly on the unchanged Phase 46 law: no stronger gate is installed.
The `selectUniqueHot` controller remains global; locality here marks only the
phase coordinate changed by an accepted reachable edge.
Thus `LocalSelectedStarTransition` localizes the phase edge only: it is not a
spatially local controller and establishes no infinite-volume result.
-/
import Foundation.Rung0_Substrate.FinitePushedRateJumpProcessClock
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalDirectJump

namespace Foundation.Rung0

open MeasureTheory
open scoped ENNReal

namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding
open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open FinitePushedRateJumpProcess
open FinitePushedRateJumpProcessClock

noncomputable section

/-! ## The sharp reachable-state invariant -/

/-- An adapted state is sharp-good when its active current task is not already
locally aligned.  At terminal states the second conjunct is vacuous. -/
def LocalSharpGood (m : ℕ) (state : LocalJointState m) : Prop :=
  LocalActualFieldAdapted m state ∧
    ∀ hactive : ¬ state.history.Terminal,
      ¬ LocalAligned (currentTask state hactive) state.phase

/-- The alignment target alternates strictly between consecutive tasks. -/
theorem taskAlignmentNat_succ_ne (k : ℕ) :
    taskAlignmentNat (k + 1) ≠ taskAlignmentNat k := by
  unfold taskAlignmentNat
  by_cases hk : taskEven k
  · have hsucc : ¬ taskEven (k + 1) := by
      intro h
      exact (taskEven_succ_iff k).mp h hk
    simp [hk, hsucc]
  · have hsucc : taskEven (k + 1) :=
      (taskEven_succ_iff k).mpr hk
    simp [hk, hsucc]

/-- Adjacent selected stars share one connector with reversed orientation.
Cosine symmetry and the alternating target make simultaneous alignment
impossible. -/
theorem localAligned_adjacent_incompatible {m : ℕ} (task : Task m)
    (hnext : task.val + 1 < m) (phase : PhaseState m) :
    ¬ (LocalAligned task phase ∧
      LocalAligned (nextTask task hnext) phase) := by
  rintro ⟨hfirst, hsecond⟩
  have hright := hfirst.2.2
  have hleft := hsecond.1
  rw [center_nextTask_eq_rightArm task hnext,
    leftArm_nextTask_eq_center task hnext] at hleft
  have hcos :
      Real.cos
          (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (rightArm task) -
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (center task)) =
        Real.cos
          (finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (center task) -
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (rightArm task)) := by
    rw [show
        finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (rightArm task) -
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
              (center task) =
          -(
            finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
                (center task) -
              finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase
                (rightArm task)) by ring,
      Real.cos_neg]
  rw [hcos, hright] at hleft
  exact taskAlignmentNat_succ_ne task.val hleft.symm

/-- Public one-sided form of adjacent-task incompatibility. -/
theorem localAligned_not_nextTask {m : ℕ} (task : Task m)
    (hnext : task.val + 1 < m) {phase : PhaseState m}
    (haligned : LocalAligned task phase) :
    ¬ LocalAligned (nextTask task hnext) phase := by
  intro hnextAligned
  exact localAligned_adjacent_incompatible task hnext phase
    ⟨haligned, hnextAligned⟩

/-- The canonical first phase deliberately carries a pulse on task zero's
left arm, so the first selected star is not already aligned. -/
theorem initialPhase_not_localAligned_taskZero {m : ℕ} (hm : 0 < m) :
    ¬ LocalAligned (⟨0, hm⟩ : Task m) (initialPhase m) := by
  intro haligned
  have hleft := haligned.1
  have hcenter : (center (⟨0, hm⟩ : Task m)) ≠ leftBoundary m := by
    apply Fin.ne_of_val_ne
    simp [center, leftBoundary]
  have hleftArm : leftArm (⟨0, hm⟩ : Task m) = leftBoundary m := by
    simp [leftArm]
  rw [hleftArm] at hleft
  simp [initialPhase, pulsePhase, hcenter, taskAlignmentNat, taskEven] at hleft

/-- The canonical root is sharp-good for every finite budget, including the
vacuous zero-budget boundary. -/
theorem local_canonical_initial_sharpGood (m : ℕ) :
    LocalSharpGood m (canonicalState m 0) := by
  refine ⟨local_canonical_initial_actualFieldAdapted m, ?_⟩
  intro hactive
  have hm : 0 < m := by
    by_contra hzero
    have : m = 0 := Nat.eq_zero_of_not_pos hzero
    subst m
    exact hactive (ExactHistory.terminal_budget_zero
      (canonicalState 0 0).history)
  have htask : currentTask (canonicalState m 0) hactive =
      (⟨0, hm⟩ : Task m) := by
    apply Fin.ext
    simp [currentTask, canonicalState,
      canonicalHistory_count (m := m) (step := 0) (by omega)]
  rw [htask]
  simpa [canonicalState, canonicalPhase] using
    initialPhase_not_localAligned_taskZero hm

/-- Public canonical-root spelling used by the selected-star trace API. -/
theorem localSharpGood_canonicalInitial (m : ℕ) :
    LocalSharpGood m (canonicalState m 0) :=
  local_canonical_initial_sharpGood m

/-! ## Deterministic move closure -/

/-- Adaptedness identifies the current selector without reading the phase. -/
theorem localSharpGood_policy_currentTask {m : ℕ}
    {state : LocalJointState m} (hgood : LocalSharpGood m state)
    (hactive : ¬ state.history.Terminal) :
    policyAt (localJointLaw m) state =
      some (currentTask state hactive) := by
  change selectUniqueHot (preCoupling (localJointLaw m) state) =
    some (currentTask state hactive)
  rw [hgood.1]
  exact actual_selection (currentTask state hactive)

/-- A genuine physical phase move preserves sharp goodness after the local
law's deterministic lift.  An accepted branch is aligned for the old task and
therefore misaligned for its successor; an inadmissible branch cannot end
aligned, since selection and physical support would then make it admissible. -/
theorem localSharpGood_advance_of_move {m : ℕ}
    {state : LocalJointState m} (hgood : LocalSharpGood m state)
    {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    LocalSharpGood m
      (advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase) := by
  by_cases hterminal : state.history.Terminal
  · rw [advance_of_terminal (localJointLaw m)
      (policyAt (localJointLaw m) state) state nextPhase hterminal]
    exact hgood
  · let task := currentTask state hterminal
    have hpolicy : policyAt (localJointLaw m) state = some task := by
      simpa [task] using localSharpGood_policy_currentTask hgood hterminal
    have hselect :
        selectUniqueHot (preCoupling (localJointLaw m) state) = some task := by
      change policyAt (localJointLaw m) state = some task
      exact hpolicy
    have hself : nextPhase ≠ state.phase :=
      (Classical.choose_spec hmove).1.symm
    refine ⟨localActualFieldAdapted_advance hgood.1 nextPhase, ?_⟩
    intro hnextActive
    by_cases hadmissible : (localJointLaw m).admissible
        (preCoupling (localJointLaw m) state)
        (policyAt (localJointLaw m) state) state.phase nextPhase
    · have hcount :
          (advance (localJointLaw m) (policyAt (localJointLaw m) state)
              state nextPhase).history.count = state.history.count + 1 :=
        count_advance_of_actual (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal
          hself rfl hadmissible
      have hnext : task.val + 1 < m := by
        have hbound := ExactHistory.count_lt_budget_of_not_terminal
          (advance (localJointLaw m) (policyAt (localJointLaw m) state)
            state nextPhase).history hnextActive
        simpa [task, currentTask, hcount] using hbound
      have hcurrent :
          currentTask
              (advance (localJointLaw m) (policyAt (localJointLaw m) state)
                state nextPhase) hnextActive =
            nextTask task hnext := by
        apply Fin.ext
        simp only [currentTask_val, nextTask_val]
        rw [hcount]
        rfl
      have haligned : LocalAligned task nextPhase := by
        rw [hpolicy] at hadmissible
        exact hadmissible.2.1
      rw [hcurrent,
        advance_phase_of_not_terminal (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal]
      exact localAligned_not_nextTask task hnext haligned
    · have hhistory :
          (advance (localJointLaw m) (policyAt (localJointLaw m) state)
              state nextPhase).history = state.history :=
        history_advance_of_inadmissible (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal
          hself hadmissible
      have hcurrent :
          currentTask
              (advance (localJointLaw m) (policyAt (localJointLaw m) state)
                state nextPhase) hnextActive = task := by
        apply Fin.ext
        simp only [currentTask_val]
        rw [hhistory]
        simp [task, currentTask]
      rw [hcurrent,
        advance_phase_of_not_terminal (localJointLaw m)
          (policyAt (localJointLaw m) state) state nextPhase hterminal]
      intro haligned
      apply hadmissible
      rw [hpolicy]
      exact ⟨hselect, haligned, hmove⟩

/-- Public short spelling for deterministic physical-move closure. -/
theorem localSharpGood_advance {m : ℕ}
    {state : LocalJointState m} (hgood : LocalSharpGood m state)
    {nextPhase : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase) :
    LocalSharpGood m
      (advance (localJointLaw m) (policyAt (localJointLaw m) state)
        state nextPhase) :=
  localSharpGood_advance_of_move hgood hmove

/-! ## Positive direct-row closure -/

/-- Inverting a positive active direct-row atom produces an actual positive
phase proposal whose deterministic image is the named successor.  The proof
passes through the collision-summed pushed rate; it does not identify the
direct row with the older uniformized phase row. -/
theorem exists_phaseMove_advance_eq_of_localDirectJumpRow_pos {m : ℕ}
    {state next : LocalJointState m}
    (hactive : ¬ state.history.Terminal)
    (hpositive : 0 < localDirectJumpRow m state next) :
    ∃ nextPhase : PhaseState m,
      CyclicNearestNeighborMove (dyadicResolution_positive 0)
          state.phase nextPhase ∧
        advance (localJointLaw m) (policyAt (localJointLaw m) state)
          state nextPhase = next := by
  classical
  change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
  rw [RateSystem.jumpRow_apply_of_active
    (localDirectJointRateSystem m) hactive] at hpositive
  have hratio : 0 < localDirectPushedJointRate m state next /
      localDirectExitIntensity m state := ENNReal.ofReal_pos.mp hpositive
  have hpushed : 0 < localDirectPushedJointRate m state next := by
    have hexit :=
      (localDirectJointRateSystem m).exitIntensity_positive hactive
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
    · exact False.elim (lt_irrefl 0 hnextPhasePositive)
  have hproposal : 0 <
      (physicalRates (preCoupling (localJointLaw m) state)).rate
        state.phase nextPhase := by
    rw [if_pos heq] at hnextPhasePositive
    simpa [localDirectPhaseProposalRate, hactive] using hnextPhasePositive
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      state.phase nextPhase := by
    by_contra hforbidden
    rw [physicalRates,
      cyclicGridSparseKuramotoRate_eq_zero_of_forbidden 1 1
        (preCoupling (localJointLaw m) state) (by norm_num) (by norm_num)
        (by simpa using hforbidden)] at hproposal
    exact (lt_irrefl 0) hproposal
  exact ⟨nextPhase, hmove, heq⟩

/-- Sharp goodness is closed under every positive direct-jump successor. -/
theorem localSharpGood_directJumpRow_closed {m : ℕ}
    {state next : LocalJointState m} (hgood : LocalSharpGood m state)
    (hpositive : 0 < localDirectJumpRow m state next) :
    LocalSharpGood m next := by
  by_cases hterminal : state.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow state next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hterminal] at hpositive
    have heq : next = state := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    simpa [heq] using hgood
  · obtain ⟨nextPhase, hmove, rfl⟩ :=
      exists_phaseMove_advance_eq_of_localDirectJumpRow_pos hterminal hpositive
    exact localSharpGood_advance hgood hmove

/-! ## Finite marginals and the all-coordinate skeleton event -/

/-- Every positive atom in every finite direct-row iterate remains sharp-good.
The induction uses PMF supports, so no summation formula is exposed here. -/
theorem localSharpGood_iteratePMF_support {m : ℕ}
    {initial : LocalJointState m} (hinitial : LocalSharpGood m initial) :
    ∀ (steps : ℕ) (state : LocalJointState m),
      0 < iteratePMF (localDirectJumpRow m) initial steps state →
        LocalSharpGood m state := by
  intro steps
  induction steps with
  | zero =>
      intro state hpositive
      have hsupport : state ∈
          (iteratePMF (localDirectJumpRow m) initial 0).support :=
        (PMF.apply_pos_iff _ _).mp hpositive
      rw [iteratePMF_zero, PMF.mem_support_pure_iff] at hsupport
      subst state
      exact hinitial
  | succ steps ih =>
      intro state hpositive
      have hsupport : state ∈
          (iteratePMF (localDirectJumpRow m) initial (steps + 1)).support :=
        (PMF.apply_pos_iff _ _).mp hpositive
      rw [iteratePMF_succ, PMF.mem_support_bind_iff] at hsupport
      obtain ⟨middle, hmiddleSupport, hstepSupport⟩ := hsupport
      have hmiddlePositive :
          0 < iteratePMF (localDirectJumpRow m) initial steps middle :=
        (PMF.apply_pos_iff _ _).mpr hmiddleSupport
      have hstepPositive : 0 < localDirectJumpRow m middle state :=
        (PMF.apply_pos_iff _ _).mpr hstepSupport
      exact localSharpGood_directJumpRow_closed
        (ih middle hmiddlePositive) hstepPositive

/-- At a fixed coordinate, the canonical direct skeleton leaves sharp-good
states only on a null event. -/
theorem localDirectSkeleton_coordinate_not_sharpGood_zero
    (m steps : ℕ) :
    skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
      {skeleton | ¬ LocalSharpGood m (skeleton steps)} = 0 := by
  have hmap := skeletonMeasure_map_coordinate
    (localDirectJointRateSystem m) (canonicalState m 0) steps
  have hmeas : MeasurableSet
      {state : LocalJointState m | ¬ LocalSharpGood m state} :=
    MeasurableSet.of_discrete
  have hcoordinate := congrArg
    (fun measure : Measure (LocalJointState m) ↦
      measure {state | ¬ LocalSharpGood m state}) hmap
  rw [Measure.map_apply (measurable_pi_apply steps) hmeas] at hcoordinate
  have hexact :
      skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0)
          {skeleton | ¬ LocalSharpGood m (skeleton steps)} =
        (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps).toMeasure
          {state | ¬ LocalSharpGood m state} := by
    simpa only [Set.preimage_setOf_eq] using hcoordinate
  rw [hexact, PMF.toMeasure_apply_fintype]
  apply Finset.sum_eq_zero
  intro state _
  by_cases hgood : LocalSharpGood m state
  · simp [hgood]
  · have hzero :
        iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps state = 0 := by
      by_contra hne
      have hpositive : 0 <
          iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps state :=
        bot_lt_iff_ne_bot.mpr hne
      exact hgood (localSharpGood_iteratePMF_support
        (localSharpGood_canonicalInitial m) steps state hpositive)
    simp [hgood, hzero]

/-- The canonical direct skeleton is sharp-good at every discrete coordinate
almost surely. -/
theorem localDirectSkeleton_sharpGood_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalSharpGood m (skeleton steps) := by
  apply ae_all_iff.mpr
  intro steps
  rw [ae_iff]
  exact localDirectSkeleton_coordinate_not_sharpGood_zero m steps

/-- Public invariant-first spelling of the all-coordinate skeleton theorem. -/
theorem localSharpGood_skeleton_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalSharpGood m (skeleton steps) :=
  localDirectSkeleton_sharpGood_ae m

/-- Qualification spelling of the all-coordinate sharp-good theorem. -/
theorem localDirectSkeleton_localSharpGood_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ steps, LocalSharpGood m (skeleton steps) :=
  localDirectSkeleton_sharpGood_ae m

/-! ## Source-relative selected-star marks -/

/-- A transition is selected-star marked relative to its source exactly when
the source is active and its phase edge moves one coordinate of the source's
currently selected four-site star. -/
def LocalSelectedStarTransition {m : ℕ}
    (source next : LocalJointState m) : Prop :=
  ∃ hactive : ¬ source.history.Terminal,
    LocalPhaseMove (currentTask source hactive) source.phase next.phase

/-- Along one genuine physical phase edge, moving inside a selected star is
equivalent to changing that star's four-letter profile. -/
theorem localPhaseMove_iff_starProfile_ne_of_move {m : ℕ}
    (task : Task m) {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    LocalPhaseMove task before after ↔
      starProfile task before ≠ starProfile task after := by
  constructor
  · rintro ⟨role, hne, _hletter, hother⟩ hprofile
    apply hne
    funext site
    by_cases hsite : site = starSite task role
    · subst site
      have hpoint := congrFun hprofile role
      simpa [starProfile] using hpoint
    · exact hother site hsite
  · intro hprofile
    rcases hmove with ⟨site, hne, hletter, hother⟩
    have hins : ∃ role : Fin 4, starSite task role = site := by
      by_contra houtside
      apply hprofile
      funext role
      change before (starSite task role) = after (starSite task role)
      apply hother
      intro heq
      exact houtside ⟨role, heq⟩
    obtain ⟨role, rfl⟩ := hins
    exact ⟨role, hne, hletter, hother⟩

/-- Local alignment depends only on the selected four-letter profile. -/
theorem localAligned_iff_of_starProfile_eq {m : ℕ} (task : Task m)
    {before after : PhaseState m}
    (hprofile : starProfile task before = starProfile task after) :
    LocalAligned task before ↔ LocalAligned task after := by
  rw [← profileAligned_iff_localAligned,
    ← profileAligned_iff_localAligned, hprofile]

/-- Every accepted write from a sharp-good source is selected-star marked.
Here acceptance is witnessed by an exact change of raw history. -/
theorem localSharpGood_acceptedWrite_selectedStar {m : ℕ}
    {source next : LocalJointState m} (hgood : LocalSharpGood m source)
    (hpositive : 0 < localDirectJumpRow m source next)
    (hwrite : next.history ≠ source.history) :
    LocalSelectedStarTransition source next := by
  by_cases hactive : source.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow source next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hactive] at hpositive
    have heq : next = source := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    exact False.elim (hwrite (congrArg JointState.history heq))
  · obtain ⟨nextPhase, hmove, rfl⟩ :=
      exists_phaseMove_advance_eq_of_localDirectJumpRow_pos hactive hpositive
    let task := currentTask source hactive
    have hself : nextPhase ≠ source.phase :=
      (Classical.choose_spec hmove).1.symm
    have hadmissible : (localJointLaw m).admissible
        (preCoupling (localJointLaw m) source)
        (policyAt (localJointLaw m) source) source.phase nextPhase := by
      by_contra hinadmissible
      apply hwrite
      exact history_advance_of_inadmissible (localJointLaw m)
        (policyAt (localJointLaw m) source) source nextPhase hactive hself
        hinadmissible
    have hpolicy : policyAt (localJointLaw m) source = some task := by
      simpa [task] using localSharpGood_policy_currentTask hgood hactive
    have haligned : LocalAligned task nextPhase := by
      rw [hpolicy] at hadmissible
      exact hadmissible.2.1
    have hprofile :
        starProfile task source.phase ≠ starProfile task nextPhase := by
      intro heq
      exact hgood.2 hactive
        ((localAligned_iff_of_starProfile_eq task heq).mpr haligned)
    refine ⟨hactive, ?_⟩
    rw [advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hactive]
    exact (localPhaseMove_iff_starProfile_ne_of_move task hmove).mpr hprofile

/-- An unmarked positive transition from an active sharp-good source is inert
for both the exact raw history and the source task's selected-star profile. -/
theorem localSharpGood_unmarked_preserves_history_starProfile {m : ℕ}
    {source next : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal)
    (hpositive : 0 < localDirectJumpRow m source next)
    (hunmarked : ¬ LocalSelectedStarTransition source next) :
    next.history = source.history ∧
      starProfile (currentTask source hactive) next.phase =
        starProfile (currentTask source hactive) source.phase := by
  have hhistory : next.history = source.history := by
    by_contra hwrite
    exact hunmarked
      (localSharpGood_acceptedWrite_selectedStar hgood hpositive hwrite)
  obtain ⟨nextPhase, hmove, heq⟩ :=
    exists_phaseMove_advance_eq_of_localDirectJumpRow_pos hactive hpositive
  refine ⟨hhistory, ?_⟩
  have hphase : next.phase = nextPhase := by
    rw [← heq]
    exact advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hactive
  rw [hphase]
  by_contra hprofile
  apply hunmarked
  refine ⟨hactive, ?_⟩
  rw [hphase]
  apply (localPhaseMove_iff_starProfile_ne_of_move
    (currentTask source hactive) hmove).mpr
  intro heqProfile
  exact hprofile heqProfile.symm

/-- Qualification spelling: a one-count accepted write is selected-star
marked. -/
theorem localSharpGood_write_implies_selectedStar {m : ℕ}
    {source next : LocalJointState m} (hgood : LocalSharpGood m source)
    (hpositive : 0 < localDirectJumpRow m source next)
    (hcount : next.history.count = source.history.count + 1) :
    LocalSelectedStarTransition source next := by
  apply localSharpGood_acceptedWrite_selectedStar hgood hpositive
  intro hhistory
  have hcountEq := congrArg ExactHistory.count hhistory
  rw [hcount] at hcountEq
  omega

/-- Qualification spelling: every unmarked positive transition is inert, with
the source-current profile statement quantified over the active proof. -/
theorem localSharpGood_unmarked_transition_inert {m : ℕ}
    {source next : LocalJointState m} (hgood : LocalSharpGood m source)
    (hpositive : 0 < localDirectJumpRow m source next)
    (hunmarked : ¬ LocalSelectedStarTransition source next) :
    next.history = source.history ∧
      ∀ hactive : ¬ source.history.Terminal,
        starProfile (currentTask source hactive) next.phase =
          starProfile (currentTask source hactive) source.phase := by
  by_cases hterminal : source.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow source next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hterminal] at hpositive
    have heq : next = source := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    subst next
    exact ⟨rfl, fun hactive ↦ False.elim (hactive hterminal)⟩
  · have hinert := localSharpGood_unmarked_preserves_history_starProfile
      hgood hterminal hpositive hunmarked
    refine ⟨hinert.1, ?_⟩
    intro hactive
    simpa only using hinert.2

/-! ## Ambient adaptedness is not enough -/

/-- A root-history ambient state whose visible phase differs from the aligned
uniform phase only at the far boundary. -/
def ambientOutsideStarSource (m : ℕ) : LocalJointState m :=
  phaseOnlyState (canonicalState m 0)
    (forwardPhaseNeighbor (uniformQuarterPhase m) (rightBoundary m))

/-- The state obtained when that ambient source proposes the aligned uniform
phase. -/
noncomputable def ambientOutsideStarSuccessor (m : ℕ) : LocalJointState m :=
  advance (localJointLaw m)
    (policyAt (localJointLaw m) (ambientOutsideStarSource m))
    (ambientOutsideStarSource m) (uniformQuarterPhase m)

/-- For `m ≥ 2`, the far boundary is outside every role of task zero's
selected star. -/
theorem taskZero_starSite_ne_rightBoundary {m : ℕ} (hm : 2 ≤ m)
    (role : Fin 4) :
    starSite (⟨0, by omega⟩ : Task m) role ≠ rightBoundary m := by
  fin_cases role <;>
    apply Fin.ne_of_val_ne <;>
    simp [starSite, center, leftArm, spoke, rightArm, connectorLeft,
      connectorRight, rightBoundary] <;> omega

/-- The outside-boundary excursion leaves task zero's selected profile
byte-for-byte unchanged. -/
theorem ambientOutsideStarSource_taskZero_profile {m : ℕ} (hm : 2 ≤ m) :
    starProfile (⟨0, by omega⟩ : Task m)
        (ambientOutsideStarSource m).phase =
      starProfile (⟨0, by omega⟩ : Task m) (uniformQuarterPhase m) := by
  funext role
  change Function.update (uniformQuarterPhase m) (rightBoundary m)
      (cyclicSucc (dyadicResolution_positive 0)
        (uniformQuarterPhase m (rightBoundary m)))
      (starSite (⟨0, by omega⟩ : Task m) role) =
    uniformQuarterPhase m (starSite (⟨0, by omega⟩ : Task m) role)
  rw [Function.update_of_ne]
  exact taskZero_starSite_ne_rightBoundary hm role

/-- The ambient source retains root replay adaptedness. -/
theorem ambientOutsideStarSource_actualFieldAdapted (m : ℕ) :
    LocalActualFieldAdapted m (ambientOutsideStarSource m) := by
  change preCoupling (localJointLaw m) (canonicalState m 0) =
    actualField m (canonicalState m 0).history.count
  exact local_canonical_initial_actualFieldAdapted m

/-- For a nontrivial budget the ambient root history is active. -/
theorem ambientOutsideStarSource_active {m : ℕ} (hm : 2 ≤ m) :
    ¬ (ambientOutsideStarSource m).history.Terminal := by
  change ¬ (canonicalHistory m 0).Terminal
  exact canonicalHistory_not_terminal (⟨0, by omega⟩ : Task m)

/-- The ambient root still selects task zero. -/
theorem ambientOutsideStarSource_currentTask {m : ℕ} (hm : 2 ≤ m) :
    currentTask (ambientOutsideStarSource m)
        (ambientOutsideStarSource_active hm) =
      (⟨0, by omega⟩ : Task m) := by
  apply Fin.ext
  change (canonicalHistory m 0).count = 0
  exact canonicalHistory_count (by omega)

/-- Both ends of the outside-boundary proposal are aligned for task zero. -/
theorem ambientOutsideStarSource_aligned {m : ℕ} (hm : 2 ≤ m) :
    LocalAligned
      (currentTask (ambientOutsideStarSource m)
        (ambientOutsideStarSource_active hm))
      (ambientOutsideStarSource m).phase := by
  rw [ambientOutsideStarSource_currentTask hm]
  apply (localAligned_iff_of_starProfile_eq
    (⟨0, by omega⟩ : Task m)
    (ambientOutsideStarSource_taskZero_profile hm)).mpr
  exact uniformQuarterPhase_localAligned_taskZero (by omega)

/-- The proposal really is one physical phase edge, oriented from the ambient
source back to the uniform aligned phase. -/
theorem ambientOutsideStar_phaseMove {m : ℕ} (_hm : 2 ≤ m) :
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      (ambientOutsideStarSource m).phase (uniformQuarterPhase m) := by
  change (phaseConfigurationGraph m).Adj
    (forwardPhaseNeighbor (uniformQuarterPhase m) (rightBoundary m))
    (uniformQuarterPhase m)
  simpa using
    (forwardPhaseNeighbor_adj (uniformQuarterPhase m) (rightBoundary m)).symm

/-- Replay adaptedness makes the ambient root select task zero. -/
theorem ambientOutsideStarSource_policy {m : ℕ} (hm : 2 ≤ m) :
    policyAt (localJointLaw m) (ambientOutsideStarSource m) =
      some (currentTask (ambientOutsideStarSource m)
        (ambientOutsideStarSource_active hm)) := by
  change selectUniqueHot
      (preCoupling (localJointLaw m) (ambientOutsideStarSource m)) =
    some (currentTask (ambientOutsideStarSource m)
      (ambientOutsideStarSource_active hm))
  rw [ambientOutsideStarSource_actualFieldAdapted]
  exact actual_selection
    (currentTask (ambientOutsideStarSource m)
      (ambientOutsideStarSource_active hm))

/-- The uniform endpoint is aligned for the ambient source's current task. -/
theorem ambientOutsideStar_after_aligned {m : ℕ} (hm : 2 ≤ m) :
    LocalAligned
      (currentTask (ambientOutsideStarSource m)
        (ambientOutsideStarSource_active hm))
      (uniformQuarterPhase m) := by
  rw [ambientOutsideStarSource_currentTask hm]
  exact uniformQuarterPhase_localAligned_taskZero (by omega)

/-- The unchanged Phase 46 local gate accepts this outside-star physical
move, precisely because adaptedness alone does not enforce source
nonalignment. -/
theorem ambientOutsideStar_admissible {m : ℕ} (hm : 2 ≤ m) :
    (localJointLaw m).admissible
      (preCoupling (localJointLaw m) (ambientOutsideStarSource m))
      (policyAt (localJointLaw m) (ambientOutsideStarSource m))
      (ambientOutsideStarSource m).phase (uniformQuarterPhase m) := by
  rw [ambientOutsideStarSource_policy hm]
  exact ⟨by
      change policyAt (localJointLaw m) (ambientOutsideStarSource m) =
        some (currentTask (ambientOutsideStarSource m)
          (ambientOutsideStarSource_active hm))
      exact ambientOutsideStarSource_policy hm,
    ambientOutsideStar_after_aligned hm,
    ambientOutsideStar_phaseMove hm⟩

/-- The ambient proposal is accepted and appends exactly one raw record. -/
theorem ambientOutsideStarSuccessor_count {m : ℕ} (hm : 2 ≤ m) :
    (ambientOutsideStarSuccessor m).history.count =
      (ambientOutsideStarSource m).history.count + 1 := by
  unfold ambientOutsideStarSuccessor
  exact count_advance_of_actual (localJointLaw m)
    (policyAt (localJointLaw m) (ambientOutsideStarSource m))
    (ambientOutsideStarSource m) (uniformQuarterPhase m)
    (ambientOutsideStarSource_active hm)
    (Classical.choose_spec (ambientOutsideStar_phaseMove hm)).1.symm rfl
    (ambientOutsideStar_admissible hm)

/-- The collision-summed direct row assigns positive mass to the accepted
outside-star successor. -/
theorem ambientOutsideStarSuccessor_positive {m : ℕ} (hm : 2 ≤ m) :
    0 < localDirectJumpRow m (ambientOutsideStarSource m)
      (ambientOutsideStarSuccessor m) := by
  have hlower := localDirectAtomMinorant_le_jumpRow_advance
    (ambientOutsideStarSource_actualFieldAdapted m)
    (ambientOutsideStarSource_active hm)
    (ambientOutsideStar_phaseMove hm)
  exact (localDirectAtomMinorant_positive m).trans_le (by
    simpa [ambientOutsideStarSuccessor] using hlower)

/-- The accepted successor exposes the proposed uniform phase. -/
theorem ambientOutsideStarSuccessor_phase {m : ℕ} (hm : 2 ≤ m) :
    (ambientOutsideStarSuccessor m).phase = uniformQuarterPhase m := by
  unfold ambientOutsideStarSuccessor
  exact advance_phase_of_not_terminal (localJointLaw m)
    (policyAt (localJointLaw m) (ambientOutsideStarSource m))
    (ambientOutsideStarSource m) (uniformQuarterPhase m)
    (ambientOutsideStarSource_active hm)

/-- The source current star profile is unchanged across the accepted edge. -/
theorem ambientOutsideStarSuccessor_currentProfile {m : ℕ} (hm : 2 ≤ m) :
    starProfile
        (currentTask (ambientOutsideStarSource m)
          (ambientOutsideStarSource_active hm))
        (ambientOutsideStarSuccessor m).phase =
      starProfile
        (currentTask (ambientOutsideStarSource m)
          (ambientOutsideStarSource_active hm))
        (ambientOutsideStarSource m).phase := by
  rw [ambientOutsideStarSource_currentTask hm,
    ambientOutsideStarSuccessor_phase hm,
    ambientOutsideStarSource_taskZero_profile hm]

/-- Consequently the accepted ambient edge is not a selected-star phase
move. -/
theorem ambientOutsideStarSuccessor_not_localPhaseMove {m : ℕ}
    (hm : 2 ≤ m) :
    ¬ LocalPhaseMove
      (currentTask (ambientOutsideStarSource m)
        (ambientOutsideStarSource_active hm))
      (ambientOutsideStarSource m).phase
      (ambientOutsideStarSuccessor m).phase := by
  rw [ambientOutsideStarSource_currentTask hm,
    ambientOutsideStarSuccessor_phase hm]
  intro hlocal
  have hprofile := (localPhaseMove_iff_starProfile_ne_of_move
    (⟨0, by omega⟩ : Task m) (ambientOutsideStar_phaseMove hm)).mp hlocal
  exact hprofile (ambientOutsideStarSource_taskZero_profile hm)

/-- The source is adapted but not sharp-good: it is already aligned. -/
theorem ambientOutsideStarSource_not_sharpGood {m : ℕ} (hm : 2 ≤ m) :
    ¬ LocalSharpGood m (ambientOutsideStarSource m) := by
  intro hgood
  exact hgood.2 (ambientOutsideStarSource_active hm)
    (ambientOutsideStarSource_aligned hm)

/-- The accepted ambient edge is unmarked relative to its source. -/
theorem ambientOutsideStarSuccessor_not_selectedStar {m : ℕ}
    (hm : 2 ≤ m) :
    ¬ LocalSelectedStarTransition (ambientOutsideStarSource m)
      (ambientOutsideStarSuccessor m) := by
  rintro ⟨hactive, hlocal⟩
  exact ambientOutsideStarSuccessor_not_localPhaseMove hm (by
    simpa only using hlocal)

/-- Explicit hostile regression: for every `m ≥ 2`, ambient
`LocalActualFieldAdapted` admits an already-aligned, positive, accepted
outside-star write.  The witness is intentionally ambient; sharp-good
canonical reachability excludes its source. -/
theorem ambientActualFieldAdapted_outsideStar_write_counterexample
    {m : ℕ} (hm : 2 ≤ m) :
    LocalActualFieldAdapted m (ambientOutsideStarSource m) ∧
      ¬ LocalSharpGood m (ambientOutsideStarSource m) ∧
      LocalAligned
        (currentTask (ambientOutsideStarSource m)
          (ambientOutsideStarSource_active hm))
        (ambientOutsideStarSource m).phase ∧
      0 < localDirectJumpRow m (ambientOutsideStarSource m)
        (ambientOutsideStarSuccessor m) ∧
      (ambientOutsideStarSuccessor m).history.count =
        (ambientOutsideStarSource m).history.count + 1 ∧
      starProfile
          (currentTask (ambientOutsideStarSource m)
            (ambientOutsideStarSource_active hm))
          (ambientOutsideStarSuccessor m).phase =
        starProfile
          (currentTask (ambientOutsideStarSource m)
            (ambientOutsideStarSource_active hm))
          (ambientOutsideStarSource m).phase ∧
      ¬ LocalSelectedStarTransition (ambientOutsideStarSource m)
        (ambientOutsideStarSuccessor m) := by
  exact ⟨ambientOutsideStarSource_actualFieldAdapted m,
    ambientOutsideStarSource_not_sharpGood hm,
    ambientOutsideStarSource_aligned hm,
    ambientOutsideStarSuccessor_positive hm,
    ambientOutsideStarSuccessor_count hm,
    ambientOutsideStarSuccessor_currentProfile hm,
    ambientOutsideStarSuccessor_not_selectedStar hm⟩

/-- Qualification-facing existential form of the ambient hostile regression.
It exposes the source, successor, and active witness while retaining the exact
profile equality and the explicit failure of selected-star phase locality. -/
theorem localActualFieldAdapted_allows_outsideStar_write
    {m : ℕ} (hm : 2 ≤ m) :
    ∃ (source next : LocalJointState m)
        (hactive : ¬ source.history.Terminal),
      LocalActualFieldAdapted m source ∧
        ¬ LocalSharpGood m source ∧
        LocalAligned (currentTask source hactive) source.phase ∧
        0 < localDirectJumpRow m source next ∧
        next.history.count = source.history.count + 1 ∧
        starProfile (currentTask source hactive) next.phase =
          starProfile (currentTask source hactive) source.phase ∧
        ¬ LocalPhaseMove (currentTask source hactive)
          source.phase next.phase := by
  refine ⟨ambientOutsideStarSource m, ambientOutsideStarSuccessor m,
    ambientOutsideStarSource_active hm,
    ambientOutsideStarSource_actualFieldAdapted m,
    ambientOutsideStarSource_not_sharpGood hm,
    ambientOutsideStarSource_aligned hm,
    ambientOutsideStarSuccessor_positive hm,
    ambientOutsideStarSuccessor_count hm,
    ambientOutsideStarSuccessor_currentProfile hm,
    ambientOutsideStarSuccessor_not_localPhaseMove hm⟩

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
