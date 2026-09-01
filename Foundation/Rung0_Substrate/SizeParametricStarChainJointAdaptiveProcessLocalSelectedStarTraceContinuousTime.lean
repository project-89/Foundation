/-
Rung 0 -- the reachable selected-star trace inside the genuine local direct
jump process and its physical clock.

The mark in this file is source relative and retains the complete raw edge.
The eight selected neighbors are reindexed exactly; no one-step
renormalization is called a censored chain.  Rank searches remain the
anticipative, top-capable searches of `FiniteMarkedJumpCensor`.
-/
import Foundation.Rung0_Substrate.FiniteMarkedJumpCensor
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalSelectedStarTrace
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion

namespace Foundation.Rung0

open MeasureTheory ProbabilityTheory Set
open scoped BigOperators ENNReal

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
open FiniteMarkedJumpCensor
open SizeParametricStarChainJointAdaptiveProcessLocalDirectJumpAbsorption
open SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion

noncomputable section

local instance localSelectedStarPropDecidable (p : Prop) : Decidable p :=
  Classical.propDecidable p

/-! ## The full-edge mark and its exact eight-neighbor enumeration -/

/-- The selected-star mark, kept on the complete source/destination edge. -/
abbrev localSelectedStarMark {m : ℕ} :
    TransitionMark (LocalJointState m) :=
  LocalSelectedStarTransition

/-- Embed a star role and cyclic direction into the complete phase-neighbor
index. -/
def localSelectedStarNeighborIndex {m : ℕ} (task : Task m)
    (index : Fin 4 × Bool) : Fin (2 * m + 2) × Bool :=
  (starSite task index.1, index.2)

/-- One of the eight cyclic phase neighbors in the currently selected star. -/
def localSelectedStarNeighbor {m : ℕ} (task : Task m)
    (phase : PhaseState m) (index : Fin 4 × Bool) : PhaseState m :=
  indexedCyclicNeighbor (dyadicResolution_positive 0) phase
    (localSelectedStarNeighborIndex task index)

theorem localSelectedStarNeighborIndex_injective {m : ℕ} (task : Task m) :
    Function.Injective (localSelectedStarNeighborIndex task) := by
  rintro ⟨role, direction⟩ ⟨otherRole, otherDirection⟩ heq
  have hrole : role = otherRole :=
    starSite_injective task (congrArg Prod.fst heq)
  have hdirection : direction = otherDirection := congrArg Prod.snd heq
  subst otherRole
  subst otherDirection
  rfl

theorem localSelectedStarNeighbor_injective {m : ℕ} (task : Task m)
    (phase : PhaseState m) :
    Function.Injective (localSelectedStarNeighbor task phase) := by
  intro first second heq
  apply localSelectedStarNeighborIndex_injective task
  exact indexedCyclicNeighbor_injective
    (by norm_num [dyadicResolution]) phase heq

/-- The moving site in a nearest-neighbor representation is unique. -/
theorem cyclicNearestNeighborMove_site_unique {m : ℕ}
    {before after : PhaseState m} {first second : Site m}
    (hfirst : before ≠ after ∧
      (after first = cyclicSucc (dyadicResolution_positive 0) (before first) ∨
        before first = cyclicSucc (dyadicResolution_positive 0) (after first)) ∧
      ∀ site, site ≠ first → before site = after site)
    (hsecond : before ≠ after ∧
      (after second = cyclicSucc (dyadicResolution_positive 0) (before second) ∨
        before second = cyclicSucc (dyadicResolution_positive 0) (after second)) ∧
      ∀ site, site ≠ second → before site = after site) :
    first = second := by
  by_contra hne
  have heq := hsecond.2.2 first hne
  rcases hfirst.2.1 with hforward | hbackward
  · rw [heq] at hforward
    exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) _ hforward.symm
  · rw [heq] at hbackward
    exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) _ hbackward.symm

theorem localSelectedStarNeighbor_move {m : ℕ} (task : Task m)
    (phase : PhaseState m) (index : Fin 4 × Bool) :
    LocalPhaseMove task phase
      (localSelectedStarNeighbor task phase index) := by
  rcases index with ⟨role, direction⟩
  cases direction with
  | false =>
      refine ⟨role, ?_, Or.inr ?_, ?_⟩
      · intro heq
        have hpoint := congrFun heq (starSite task role)
        simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicBackwardConfiguration] at hpoint
        exact cyclicPred_ne_self (by norm_num [dyadicResolution]) _ hpoint.symm
      · simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicBackwardConfiguration]
        exact (cyclicSucc_pred (by norm_num [dyadicResolution]) _).symm
      · intro site hsite
        simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicBackwardConfiguration,
          Function.update_of_ne hsite]
  | true =>
      refine ⟨role, ?_, Or.inl ?_, ?_⟩
      · intro heq
        have hpoint := congrFun heq (starSite task role)
        simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicForwardConfiguration] at hpoint
        exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) _ hpoint.symm
      · simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicForwardConfiguration]
      · intro site hsite
        simp [localSelectedStarNeighbor, localSelectedStarNeighborIndex,
          indexedCyclicNeighbor, cyclicForwardConfiguration,
          Function.update_of_ne hsite]

/-- Among the complete cyclic-neighbor enumeration, precisely the indices
whose moving site belongs to the selected four-site star are local moves. -/
theorem localPhaseMove_indexedCyclicNeighbor_iff {m : ℕ}
    (task : Task m) (phase : PhaseState m)
    (index : Fin (2 * m + 2) × Bool) :
    LocalPhaseMove task phase
        (indexedCyclicNeighbor (dyadicResolution_positive 0) phase index) ↔
      ∃ role : Fin 4, starSite task role = index.1 := by
  constructor
  · rintro ⟨role, _hne, _hletter, hother⟩
    refine ⟨role, ?_⟩
    by_contra hsite
    have heq := hother index.1 (Ne.symm hsite)
    rcases index with ⟨site, direction⟩
    cases direction with
    | false =>
        simp [indexedCyclicNeighbor, cyclicBackwardConfiguration] at heq
        exact cyclicPred_ne_self (by norm_num [dyadicResolution]) _ heq.symm
    | true =>
        simp [indexedCyclicNeighbor, cyclicForwardConfiguration] at heq
        exact cyclicSucc_ne_self (by norm_num [dyadicResolution]) _ heq.symm
  · rintro ⟨role, hrole⟩
    rcases index with ⟨site, direction⟩
    simp only at hrole
    subst site
    simpa [localSelectedStarNeighbor, localSelectedStarNeighborIndex] using
      localSelectedStarNeighbor_move task phase (role, direction)

/-- Active deterministic lifting preserves the phase coordinate, hence is
injective in the proposed phase. -/
theorem localAdvance_injective_of_active {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    Function.Injective
      (fun nextPhase ↦
        advance (localJointLaw m) (policyAt (localJointLaw m) source)
          source nextPhase) := by
  intro first second heq
  have hphase := congrArg JointState.phase heq
  simpa [advance_phase_of_not_terminal (localJointLaw m)
    (policyAt (localJointLaw m) source) source first hactive,
    advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source second hactive] using hphase

theorem localSelectedStarTransition_advance_iff {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal)
    (nextPhase : PhaseState m) :
    LocalSelectedStarTransition source
        (advance (localJointLaw m) (policyAt (localJointLaw m) source)
          source nextPhase) ↔
      LocalPhaseMove (currentTask source hactive) source.phase nextPhase := by
  unfold LocalSelectedStarTransition
  constructor
  · rintro ⟨otherActive, hmove⟩
    have htask : currentTask source otherActive = currentTask source hactive := by
      apply Fin.ext
      simp [currentTask]
    rw [advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hactive] at hmove
    simpa [htask] using hmove
  · intro hmove
    refine ⟨hactive, ?_⟩
    rw [advance_phase_of_not_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hactive]
    exact hmove

theorem localSelectedStarTransition_neighbor {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal)
    (index : Fin 4 × Bool) :
    LocalSelectedStarTransition source
      (advance (localJointLaw m) (policyAt (localJointLaw m) source) source
        (localSelectedStarNeighbor (currentTask source hactive)
          source.phase index)) := by
  rw [localSelectedStarTransition_advance_iff hactive]
  exact localSelectedStarNeighbor_move _ _ _

/-! ## Exact selected intensity and its volume-independent envelope -/

/-- The genuine physical proposal intensity carried by the eight selected
phase edges. -/
noncomputable def localSelectedStarRate (m : ℕ)
    (source : LocalJointState m) : ℝ := by
  classical
  exact if hactive : ¬ source.history.Terminal then
      ∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (localSelectedStarNeighbor (currentTask source hactive)
            source.phase index)
    else 0

/-- On active states the proof-independent spelling of the selected rate. -/
theorem localSelectedStarRate_eq_active {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    localSelectedStarRate m source =
      ∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (localSelectedStarNeighbor (currentTask source hactive)
            source.phase index) := by
  unfold localSelectedStarRate
  simp only [dif_pos hactive]

/-- Eight budget-independent lower-rate units. -/
noncomputable def localSelectedStarRateLower : ℝ :=
  8 * localDirectRateLower

/-- Eight budget-independent upper-rate units. -/
noncomputable def localSelectedStarRateUpper : ℝ :=
  8 * localDirectRateUpper

theorem localSelectedStarRateLower_positive :
    0 < localSelectedStarRateLower := by
  unfold localSelectedStarRateLower
  exact mul_pos (by norm_num) localDirectRateLower_positive

theorem localSelectedStarRateUpper_positive :
    0 < localSelectedStarRateUpper := by
  unfold localSelectedStarRateUpper
  exact mul_pos (by norm_num) localDirectRateUpper_positive

theorem localSelectedStarRate_lower {m : ℕ}
    {source : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal) :
    localSelectedStarRateLower ≤ localSelectedStarRate m source := by
  rw [localSelectedStarRate_eq_active hactive]
  unfold localSelectedStarRateLower
  calc
    8 * localDirectRateLower =
        ∑ _index : Fin 4 × Bool, localDirectRateLower := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
      norm_num
    _ ≤ ∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (localSelectedStarNeighbor (currentTask source hactive)
            source.phase index) := by
      apply Finset.sum_le_sum
      intro index _
      exact localDirectPhaseProposalRate_lower_of_move hgood.1 hactive
        (localPhaseMove_is_nearestNeighbor
          (localSelectedStarNeighbor_move
            (currentTask source hactive) source.phase index))

theorem localSelectedStarRate_upper {m : ℕ}
    {source : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal) :
    localSelectedStarRate m source ≤ localSelectedStarRateUpper := by
  rw [localSelectedStarRate_eq_active hactive]
  unfold localSelectedStarRateUpper
  calc
    (∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (localSelectedStarNeighbor (currentTask source hactive)
            source.phase index)) ≤
        ∑ _index : Fin 4 × Bool, localDirectRateUpper := by
      apply Finset.sum_le_sum
      intro index _
      exact localDirectPhaseProposalRate_upper_of_move hgood.1 hactive
        (localPhaseMove_is_nearestNeighbor
          (localSelectedStarNeighbor_move
            (currentTask source hactive) source.phase index))
    _ = 8 * localDirectRateUpper := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
      norm_num

/-- The eight local indices are equivalent to the complete neighbor indices
whose moving coordinate belongs to the selected star. -/
noncomputable def localSelectedStarIndexEquiv {m : ℕ} (task : Task m) :
    (Fin 4 × Bool) ≃
      {index : Fin (2 * m + 2) × Bool //
        ∃ role : Fin 4, starSite task role = index.1} where
  toFun index := ⟨localSelectedStarNeighborIndex task index,
    ⟨index.1, rfl⟩⟩
  invFun index := (Classical.choose index.property, index.1.2)
  left_inv index := by
    apply Prod.ext
    · apply starSite_injective task
      exact Classical.choose_spec
        (show ∃ role : Fin 4,
          starSite task role =
            (localSelectedStarNeighborIndex task index).1 by
          exact ⟨index.1, rfl⟩)
    · rfl
  right_inv index := by
    apply Subtype.ext
    apply Prod.ext
    · exact Classical.choose_spec index.property
    · rfl

/-- Sum of genuine pushed rates whose full source/destination edge is marked. -/
noncomputable def localSelectedStarPushedRate (m : ℕ)
    (source : LocalJointState m) : ℝ :=
  ∑ next : LocalJointState m,
    if LocalSelectedStarTransition source next then
      localDirectPushedJointRate m source next
    else 0

/-- Expanding the collision-summed pushforward leaves precisely the local
phase proposals.  Injectivity is used only later to reindex those proposals
by the eight public neighbor indices. -/
theorem localSelectedStarPushedRate_eq_phase_sum {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    localSelectedStarPushedRate m source =
      ∑ nextPhase : PhaseState m,
        if LocalPhaseMove (currentTask source hactive) source.phase nextPhase then
          localDirectPhaseProposalRate m source nextPhase
        else 0 := by
  classical
  unfold localSelectedStarPushedRate localDirectPushedJointRate
  let lifted : PhaseState m → LocalJointState m := fun nextPhase ↦
    advance (localJointLaw m) (policyAt (localJointLaw m) source)
      source nextPhase
  calc
    (∑ next : LocalJointState m,
        if LocalSelectedStarTransition source next then
          ∑ nextPhase : PhaseState m,
            if lifted nextPhase = next then
              localDirectPhaseProposalRate m source nextPhase
            else 0
        else 0) =
      ∑ next : LocalJointState m, ∑ nextPhase : PhaseState m,
        if LocalSelectedStarTransition source next then
          if lifted nextPhase = next then
            localDirectPhaseProposalRate m source nextPhase
          else 0
        else 0 := by
      apply Finset.sum_congr rfl
      intro next _
      by_cases hmark : LocalSelectedStarTransition source next <;>
        simp [hmark]
    _ = ∑ nextPhase : PhaseState m, ∑ next : LocalJointState m,
        if LocalSelectedStarTransition source next then
          if lifted nextPhase = next then
            localDirectPhaseProposalRate m source nextPhase
          else 0
        else 0 := Finset.sum_comm
    _ = ∑ nextPhase : PhaseState m,
        if LocalSelectedStarTransition source (lifted nextPhase) then
          localDirectPhaseProposalRate m source nextPhase
        else 0 := by
      apply Finset.sum_congr rfl
      intro nextPhase _
      by_cases hmark : LocalSelectedStarTransition source (lifted nextPhase)
      · rw [if_pos hmark]
        rw [Finset.sum_eq_single (lifted nextPhase)]
        · simp [hmark]
        · intro other _ hother
          simp [Ne.symm hother]
        · simp
      · rw [if_neg hmark]
        apply Finset.sum_eq_zero
        intro next _
        by_cases hnextMark : LocalSelectedStarTransition source next
        · rw [if_pos hnextMark]
          by_cases heq : lifted nextPhase = next
          · subst next
            exact False.elim (hmark hnextMark)
          · simp [heq]
        · simp [hnextMark]
    _ = ∑ nextPhase : PhaseState m,
        if LocalPhaseMove (currentTask source hactive) source.phase nextPhase then
          localDirectPhaseProposalRate m source nextPhase
        else 0 := by
      apply Finset.sum_congr rfl
      intro nextPhase _
      rw [localSelectedStarTransition_advance_iff hactive]

/-- Exact reindexing of the selected pushed intensity by the eight distinct
star-role/direction neighbors. -/
theorem localSelectedStarPushedRate_eq_rate {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    localSelectedStarPushedRate m source = localSelectedStarRate m source := by
  classical
  rw [localSelectedStarPushedRate_eq_phase_sum hactive,
    localSelectedStarRate_eq_active hactive]
  let task := currentTask source hactive
  let allowed : PhaseState m → Prop := fun nextPhase ↦
    CyclicNearestNeighborMove (dyadicResolution_positive 0)
      source.phase nextPhase
  let summand : PhaseState m → ℝ := fun nextPhase ↦
    if LocalPhaseMove task source.phase nextPhase then
      localDirectPhaseProposalRate m source nextPhase
    else 0
  change (∑ nextPhase : PhaseState m, summand nextPhase) = _
  calc
    (∑ nextPhase : PhaseState m, summand nextPhase) =
        ∑ nextPhase ∈ Finset.univ.filter allowed, summand nextPhase := by
      symm
      apply Finset.sum_subset (Finset.filter_subset _ _)
      intro nextPhase _ hnotmem
      have hforbidden : ¬ allowed nextPhase := by
        simpa [allowed] using hnotmem
      have hnotlocal : ¬ LocalPhaseMove task source.phase nextPhase := by
        intro hlocal
        exact hforbidden (localPhaseMove_is_nearestNeighbor hlocal)
      simp [summand, hnotlocal]
    _ = ∑ nextPhase : {nextPhase // allowed nextPhase},
        summand nextPhase := by
      apply Finset.sum_subtype
      intro nextPhase
      simp [allowed]
    _ = ∑ index : Fin (2 * m + 2) × Bool,
        summand
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            source.phase index) := by
      exact (Equiv.sum_comp
        (cyclicNeighborEquiv (by norm_num [dyadicResolution]) source.phase)
        (fun next : {next // allowed next} ↦ summand next.1)).symm
    _ = ∑ index : Fin (2 * m + 2) × Bool,
        if (∃ role : Fin 4, starSite task role = index.1) then
          localDirectPhaseProposalRate m source
            (indexedCyclicNeighbor (dyadicResolution_positive 0)
              source.phase index)
        else 0 := by
      apply Finset.sum_congr rfl
      intro index _
      unfold summand
      rw [localPhaseMove_indexedCyclicNeighbor_iff]
      split_ifs <;> rfl
    _ = ∑ index : {index : Fin (2 * m + 2) × Bool //
          ∃ role : Fin 4, starSite task role = index.1},
        localDirectPhaseProposalRate m source
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            source.phase index.1) := by
      rw [← Finset.sum_filter]
      apply Finset.sum_subtype
      intro index
      simp
    _ = ∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (indexedCyclicNeighbor (dyadicResolution_positive 0) source.phase
            (localSelectedStarNeighborIndex task index)) := by
      exact (Equiv.sum_comp (localSelectedStarIndexEquiv task)
        (fun index ↦ localDirectPhaseProposalRate m source
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            source.phase index.1))).symm
    _ = ∑ index : Fin 4 × Bool,
        localDirectPhaseProposalRate m source
          (localSelectedStarNeighbor task source.phase index) := by
      rfl

/-! ## Exact marked row mass and the `1/(m+1)` envelopes -/

theorem localSelectedStar_markedRowMass_stopped {m : ℕ}
    {source : LocalJointState m} (hstopped : source.history.Terminal) :
    markedRowMass localSelectedStarMark (localDirectJumpRow m) source = 0 := by
  apply markedRowMass_eq_zero_of_no_marked_next
  intro next hmark
  exact hmark.choose hstopped

/-- On an active source, normalization of the exact eight-edge pushed rate by
the true full exit intensity is literally the generic marked row mass. -/
theorem localSelectedStar_markedRowMass_eq {m : ℕ}
    {source : LocalJointState m} (hactive : ¬ source.history.Terminal) :
    markedRowMass localSelectedStarMark (localDirectJumpRow m) source =
      ENNReal.ofReal
        (localSelectedStarRate m source / localDirectExitIntensity m source) := by
  classical
  unfold markedRowMass predicateMass
  simp only [PMF.toMeasure_apply_fintype, Set.indicator_apply,
    Set.mem_setOf_eq]
  calc
    (∑ next : LocalJointState m,
        {next | LocalSelectedStarTransition source next}.indicator
          (localDirectJumpRow m source) next) =
      ∑ next : LocalJointState m,
        ENNReal.ofReal
          ((if LocalSelectedStarTransition source next then
              localDirectPushedJointRate m source next
            else 0) / localDirectExitIntensity m source) := by
      apply Finset.sum_congr rfl
      intro next _
      by_cases hmark : LocalSelectedStarTransition source next
      · simp [Set.indicator, hmark,
          RateSystem.jumpRow_apply_of_active
            (localDirectJointRateSystem m) hactive]
        rfl
      · simp [Set.indicator, hmark]
    _ = ENNReal.ofReal
        ((∑ next : LocalJointState m,
            if LocalSelectedStarTransition source next then
              localDirectPushedJointRate m source next
            else 0) / localDirectExitIntensity m source) := by
      rw [Finset.sum_div, ENNReal.ofReal_sum_of_nonneg]
      intro next _
      exact div_nonneg (by
        split_ifs
        · exact localDirectPushedJointRate_nonnegative m source next
        · exact le_rfl)
        ((localDirectJointRateSystem m).exitIntensity_nonnegative source)
    _ = ENNReal.ofReal
        (localSelectedStarRate m source / localDirectExitIntensity m source) := by
      change ENNReal.ofReal
          (localSelectedStarPushedRate m source /
            localDirectExitIntensity m source) = _
      rw [localSelectedStarPushedRate_eq_rate hactive]

/-- Full active exit ceiling, the upper mate of
`localDirectActiveExitFloor`. -/
noncomputable def localDirectActiveExitCeiling (m : ℕ) : ℝ :=
  4 * (m + 1 : ℝ) * localDirectRateUpper

theorem localDirectActiveExitCeiling_positive (m : ℕ) :
    0 < localDirectActiveExitCeiling m := by
  unfold localDirectActiveExitCeiling
  exact mul_pos (mul_pos (by norm_num) (by positivity))
    localDirectRateUpper_positive

theorem localDirectExitIntensity_le_activeCeiling {m : ℕ}
    {source : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal) :
    localDirectExitIntensity m source ≤ localDirectActiveExitCeiling m := by
  exact localDirectExitIntensity_upper hgood.1 hactive

/-- Lower selected-jump probability.  It is exactly `s₋ / Q₊(m)` in
real arithmetic before coercion to `ENNReal`. -/
noncomputable def localSelectedStarRowLower (m : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal
    (localSelectedStarRateLower / localDirectActiveExitCeiling m)

/-- Upper selected-jump probability.  This comparison constant is not capped
at one and need not itself be a probability. -/
noncomputable def localSelectedStarRowUpper (m : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal
    (localSelectedStarRateUpper / localDirectActiveExitFloor m)

theorem localSelectedStarRowLower_positive (m : ℕ) :
    0 < localSelectedStarRowLower m := by
  unfold localSelectedStarRowLower
  exact ENNReal.ofReal_pos.mpr
    (div_pos localSelectedStarRateLower_positive
      (localDirectActiveExitCeiling_positive m))

theorem localSelectedStarRowUpper_positive (m : ℕ) :
    0 < localSelectedStarRowUpper m := by
  unfold localSelectedStarRowUpper
  exact ENNReal.ofReal_pos.mpr
    (div_pos localSelectedStarRateUpper_positive
      (localDirectActiveExitFloor_positive m))

theorem localSelectedStar_markedRowMass_lower {m : ℕ}
    {source : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal) :
    localSelectedStarRowLower m ≤
      markedRowMass localSelectedStarMark (localDirectJumpRow m) source := by
  rw [localSelectedStar_markedRowMass_eq hactive]
  apply ENNReal.ofReal_le_ofReal
  apply (div_le_div_iff₀ (localDirectActiveExitCeiling_positive m)
    ((localDirectJointRateSystem m).exitIntensity_positive hactive)).2
  calc
    localSelectedStarRateLower * localDirectExitIntensity m source ≤
        localSelectedStarRate m source * localDirectExitIntensity m source :=
      mul_le_mul_of_nonneg_right (localSelectedStarRate_lower hgood hactive)
        ((localDirectJointRateSystem m).exitIntensity_nonnegative source)
    _ ≤ localSelectedStarRate m source *
        localDirectActiveExitCeiling m :=
      mul_le_mul_of_nonneg_left
        (localDirectExitIntensity_le_activeCeiling hgood hactive)
        (le_trans localSelectedStarRateLower_positive.le
          (localSelectedStarRate_lower hgood hactive))

theorem localSelectedStar_markedRowMass_upper {m : ℕ}
    {source : LocalJointState m} (hgood : LocalSharpGood m source)
    (hactive : ¬ source.history.Terminal) :
    markedRowMass localSelectedStarMark (localDirectJumpRow m) source ≤
      localSelectedStarRowUpper m := by
  rw [localSelectedStar_markedRowMass_eq hactive]
  apply ENNReal.ofReal_le_ofReal
  apply (div_le_div_iff₀
    ((localDirectJointRateSystem m).exitIntensity_positive hactive)
    (localDirectActiveExitFloor_positive m)).2
  calc
    localSelectedStarRate m source * localDirectActiveExitFloor m ≤
        localSelectedStarRateUpper * localDirectActiveExitFloor m :=
      mul_le_mul_of_nonneg_right (localSelectedStarRate_upper hgood hactive)
        (localDirectActiveExitFloor_positive m).le
    _ ≤ localSelectedStarRateUpper * localDirectExitIntensity m source :=
      mul_le_mul_of_nonneg_left
        (localDirectActiveExitFloor_le_exitIntensity hgood.1 hactive)
        localSelectedStarRateUpper_positive.le

/-! ## Support-aware marked flow and occupation -/

/-- The lower marked-flow comparison on the actual canonical iterate.  Bad
states are discharged by zero support rather than by strengthening the law on
the ambient carrier. -/
theorem localSelectedStar_markedFlow_lower_iterate (m steps : ℕ) :
    localSelectedStarRowLower m *
        predicateMass
          (fun source : LocalJointState m ↦ ¬ source.history.Terminal)
          (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps) ≤
      markedFlow localSelectedStarMark (localDirectJumpRow m)
        (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps) := by
  rw [markedFlow_eq_sum]
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype]
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro source _
  let distribution :=
    iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps
  by_cases hmass : distribution source = 0
  · simp [distribution, hmass]
  have hpositive : 0 < distribution source := bot_lt_iff_ne_bot.mpr hmass
  have hgood : LocalSharpGood m source :=
    localSharpGood_iteratePMF_support (localSharpGood_canonicalInitial m)
      steps source hpositive
  by_cases hactive : ¬ source.history.Terminal
  · have hmem : source ∈
        {source : LocalJointState m | ¬ source.history.Terminal} := hactive
    rw [Set.indicator_of_mem hmem]
    simpa [distribution, mul_comm] using
      (mul_le_mul_right (localSelectedStar_markedRowMass_lower hgood hactive)
        (distribution source))
  · have hstopped : source.history.Terminal := not_not.mp hactive
    rw [localSelectedStar_markedRowMass_stopped hstopped]
    simp [hstopped]

/-- The matching support-aware upper marked-flow comparison. -/
theorem localSelectedStar_markedFlow_upper_iterate (m steps : ℕ) :
    markedFlow localSelectedStarMark (localDirectJumpRow m)
        (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps) ≤
      localSelectedStarRowUpper m *
        predicateMass
          (fun source : LocalJointState m ↦ ¬ source.history.Terminal)
          (iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps) := by
  rw [markedFlow_eq_sum]
  unfold predicateMass
  simp only [PMF.toMeasure_apply_fintype]
  rw [Finset.mul_sum]
  apply Finset.sum_le_sum
  intro source _
  let distribution :=
    iteratePMF (localDirectJumpRow m) (canonicalState m 0) steps
  by_cases hmass : distribution source = 0
  · simp [distribution, hmass]
  have hpositive : 0 < distribution source := bot_lt_iff_ne_bot.mpr hmass
  have hgood : LocalSharpGood m source :=
    localSharpGood_iteratePMF_support (localSharpGood_canonicalInitial m)
      steps source hpositive
  by_cases hactive : ¬ source.history.Terminal
  · have hmem : source ∈
        {source : LocalJointState m | ¬ source.history.Terminal} := hactive
    rw [Set.indicator_of_mem hmem]
    simpa [distribution, mul_comm] using
      (mul_le_mul_right (localSelectedStar_markedRowMass_upper hgood hactive)
        (distribution source))
  · have hstopped : source.history.Terminal := not_not.mp hactive
    rw [localSelectedStar_markedRowMass_stopped hstopped]
    simp [hstopped]

/-- Support-aware infinite-Tonelli comparison between selected raw edges and
active raw coordinates.  All quantities remain honest `ENNReal` values. -/
theorem localSelectedStar_expectedMarkedOccupation_bounds (m : ℕ) :
    localSelectedStarRowLower m *
        expectedActiveOccupation (localDirectJointRateSystem m)
          (canonicalState m 0) ≤
      expectedMarkedOccupation localSelectedStarMark (localDirectJumpRow m)
        (canonicalState m 0) ∧
    expectedMarkedOccupation localSelectedStarMark (localDirectJumpRow m)
        (canonicalState m 0) ≤
      localSelectedStarRowUpper m *
        expectedActiveOccupation (localDirectJointRateSystem m)
          (canonicalState m 0) := by
  unfold expectedActiveOccupation expectedMarkedOccupation
  constructor
  · rw [← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun steps ↦
      localSelectedStar_markedFlow_lower_iterate m steps
  · rw [← ENNReal.tsum_mul_left]
    exact ENNReal.tsum_le_tsum fun steps ↦
      localSelectedStar_markedFlow_upper_iterate m steps

/-- The generic true first-stopped index is definitionally the existing local
direct completion clock. -/
theorem localDirect_firstStoppedIndex_eq_completionClock (m : ℕ)
    (skeleton : ℕ → LocalJointState m) :
    firstStoppedIndex (localDirectJointRateSystem m) skeleton =
      localDirectCompletionClock m skeleton := rfl

/-- Observable form of the selected occupation sandwich against the genuine
completion clock. -/
theorem localSelectedStar_markedOccupation_completionClock_bounds (m : ℕ) :
    localSelectedStarRowLower m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) ≤
      ∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) ∧
    (∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) ≤
      localSelectedStarRowUpper m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) := by
  rw [markedOccupation_lintegral]
  have hbounds := localSelectedStar_expectedMarkedOccupation_bounds m
  rw [← firstStoppedIndex_lintegral_eq_expectedActiveOccupation
      (localDirectJointRateSystem m) (canonicalState m 0)] at hbounds
  simpa only [localDirect_firstStoppedIndex_eq_completionClock] using
    hbounds

/-! ## Full-edge rank trace and its genuine physical arrival -/

/-- Fail-closed raw index of the zero-based selected-star rank.  This remains
anticipative relative to the state filtration because it reads the edge
destination. -/
abbrev localSelectedStarRawIndex {m : ℕ} (rank : ℕ)
    (skeleton : ℕ → LocalJointState m) : ℕ∞ :=
  markedRawIndex localSelectedStarMark rank skeleton

theorem measurable_localSelectedStarRawIndex (m rank : ℕ) : Measurable
    (localSelectedStarRawIndex (m := m) rank) :=
  measurable_markedRawIndex localSelectedStarMark rank

theorem localSelectedStarRawIndex_eq_coe_iff {m : ℕ}
    (rank n : ℕ) (skeleton : ℕ → LocalJointState m) :
    localSelectedStarRawIndex rank skeleton = (n : ℕ∞) ↔
      markedPrefixCount localSelectedStarMark n skeleton = rank ∧
        RawMarked localSelectedStarMark n skeleton :=
  markedRawIndex_eq_coe_iff localSelectedStarMark rank n skeleton

/-- The complete source/destination edge at a finite selected rank; `none`
when that rank never occurs. -/
noncomputable def localSelectedStarRankEdge {m : ℕ} (rank : ℕ)
    (skeleton : ℕ → LocalJointState m) :
    Option (LocalJointState m × LocalJointState m) :=
  (localSelectedStarRawIndex rank skeleton).recTopCoe none
    (fun n ↦ some (rawTransition n skeleton))

@[simp]
theorem localSelectedStarRankEdge_eq_none_iff {m : ℕ} (rank : ℕ)
    (skeleton : ℕ → LocalJointState m) :
    localSelectedStarRankEdge rank skeleton = none ↔
      localSelectedStarRawIndex rank skeleton = ⊤ := by
  cases hindex : localSelectedStarRawIndex rank skeleton using ENat.recTopCoe with
  | top => simp [localSelectedStarRankEdge, hindex]
  | coe n => simp [localSelectedStarRankEdge, hindex]

theorem localSelectedStarRankEdge_of_index_eq {m : ℕ} (rank n : ℕ)
    (skeleton : ℕ → LocalJointState m)
    (hindex : localSelectedStarRawIndex rank skeleton = (n : ℕ∞)) :
    localSelectedStarRankEdge rank skeleton =
      some (rawTransition n skeleton) := by
  simp [localSelectedStarRankEdge, hindex]

/-- At every finite selected rank, the exposed edge has the exact rank count,
is selected-star marked, and lies in positive support of its actual source
row, simultaneously almost surely. -/
theorem localSelectedStarRankEdge_spec_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ (rank n : ℕ),
        localSelectedStarRawIndex rank skeleton = (n : ℕ∞) →
          markedPrefixCount localSelectedStarMark n skeleton = rank ∧
          RawMarked localSelectedStarMark n skeleton ∧
          0 < localDirectJumpRow m (skeleton n) (skeleton (n + 1)) := by
  filter_upwards [skeleton_jumpRow_positive_all_ae
    (localDirectJointRateSystem m) (canonicalState m 0)] with
      skeleton hpositive
  intro rank n hindex
  have hspec :=
    (localSelectedStarRawIndex_eq_coe_iff rank n skeleton).1 hindex
  exact ⟨hspec.1, hspec.2, hpositive n⟩

/-- One measurable finite-rank physical-arrival summand. -/
noncomputable def localSelectedStarPhysicalArrivalSummand {m : ℕ}
    (rank n : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ :=
  if localSelectedStarRawIndex rank sample.1 = (n : ℕ∞) then
    physicalArrival (localDirectJointRateSystem m) sample (n + 1)
  else 0

theorem measurable_localSelectedStarPhysicalArrivalSummand
    (m rank n : ℕ) : Measurable
    (localSelectedStarPhysicalArrivalSummand (m := m) rank n) := by
  unfold localSelectedStarPhysicalArrivalSummand
  have hindex : Measurable
      (fun sample : SeededJumpSample (LocalJointState m) ↦
        localSelectedStarRawIndex rank sample.1) :=
    (measurable_localSelectedStarRawIndex m rank).comp measurable_fst
  exact Measurable.ite (measurableSet_eq_fun hindex measurable_const)
    (measurable_physicalArrival (localDirectJointRateSystem m) (n + 1))
    measurable_const

/-- Physical arrival immediately after the selected edge of the given rank;
missing ranks are sent to infinity.  The countable-sum spelling makes
measurability explicit without pretending the rank search is a stopping
time. -/
noncomputable def localSelectedStarPhysicalArrival {m : ℕ} (rank : ℕ)
    (sample : SeededJumpSample (LocalJointState m)) : ℝ≥0∞ :=
  (if localSelectedStarRawIndex rank sample.1 = ⊤ then ∞ else 0) +
    ∑' n : ℕ, localSelectedStarPhysicalArrivalSummand rank n sample

theorem measurable_localSelectedStarPhysicalArrival (m rank : ℕ) :
    Measurable (localSelectedStarPhysicalArrival (m := m) rank) := by
  unfold localSelectedStarPhysicalArrival
  have hindex : Measurable
      (fun sample : SeededJumpSample (LocalJointState m) ↦
        localSelectedStarRawIndex rank sample.1) :=
    (measurable_localSelectedStarRawIndex m rank).comp measurable_fst
  exact (Measurable.ite (measurableSet_eq_fun hindex measurable_const)
      measurable_const measurable_const).add
    (Measurable.tsum fun n ↦
      measurable_localSelectedStarPhysicalArrivalSummand m rank n)

theorem localSelectedStarPhysicalArrival_eq_top_of_missing {m : ℕ}
    {rank : ℕ} {sample : SeededJumpSample (LocalJointState m)}
    (hmissing : localSelectedStarRawIndex rank sample.1 = ⊤) :
    localSelectedStarPhysicalArrival rank sample = ∞ := by
  simp [localSelectedStarPhysicalArrival, hmissing]

theorem localSelectedStarPhysicalArrival_eq_of_index_eq {m : ℕ}
    {rank n : ℕ} {sample : SeededJumpSample (LocalJointState m)}
    (hindex : localSelectedStarRawIndex rank sample.1 = (n : ℕ∞)) :
    localSelectedStarPhysicalArrival rank sample =
      physicalArrival (localDirectJointRateSystem m) sample (n + 1) := by
  unfold localSelectedStarPhysicalArrival
  rw [if_neg (by simp [hindex])]
  simp only [zero_add]
  rw [tsum_eq_single n]
  · simp [localSelectedStarPhysicalArrivalSummand, hindex]
  · intro other hother
    have hne : localSelectedStarRawIndex rank sample.1 ≠ (other : ℕ∞) := by
      rw [hindex]
      exact_mod_cast (Ne.symm hother)
    simp [localSelectedStarPhysicalArrivalSummand, hne]

/-! ## Every completed record is witnessed by a selected edge -/

theorem localAdvance_historyCount_le_succ {m : ℕ}
    (source : LocalJointState m) (nextPhase : PhaseState m) :
    (advance (localJointLaw m) (policyAt (localJointLaw m) source)
        source nextPhase).history.count ≤ source.history.count + 1 := by
  classical
  by_cases hterminal : source.history.Terminal
  · rw [advance_of_terminal (localJointLaw m)
      (policyAt (localJointLaw m) source) source nextPhase hterminal]
    omega
  · by_cases hself : nextPhase = source.phase
    · subst nextPhase
      rw [count_advance_self]
      omega
    · by_cases hadmissible : (localJointLaw m).admissible
          (preCoupling (localJointLaw m) source)
          (policyAt (localJointLaw m) source) source.phase nextPhase
      · rw [count_advance_of_actual (localJointLaw m)
          (policyAt (localJointLaw m) source) source nextPhase hterminal
          hself rfl hadmissible]
      · rw [count_advance_of_inadmissible (localJointLaw m)
          (policyAt (localJointLaw m) source) source nextPhase hterminal
          hself hadmissible]
        omega

theorem localDirectJumpRow_historyCount_le_succ {m : ℕ}
    {source next : LocalJointState m}
    (hpositive : 0 < localDirectJumpRow m source next) :
    next.history.count ≤ source.history.count + 1 := by
  by_cases hterminal : source.history.Terminal
  · change 0 < (localDirectJointRateSystem m).jumpRow source next at hpositive
    rw [RateSystem.jumpRow_stopped
      (localDirectJointRateSystem m) hterminal] at hpositive
    have heq : next = source := by
      by_contra hne
      simp [PMF.pure_apply, hne] at hpositive
    subst next
    omega
  · obtain ⟨nextPhase, _hmove, rfl⟩ :=
      exists_phaseMove_advance_eq_of_localDirectJumpRow_pos
        hterminal hpositive
    exact localAdvance_historyCount_le_succ source nextPhase

/-- Along a positive sharp-good raw path, the exact record count is bounded
by the number of earlier selected-star marks. -/
theorem localSelectedStar_historyCount_le_markedPrefixCount {m : ℕ}
    (skeleton : ℕ → LocalJointState m)
    (hzero : skeleton 0 = canonicalState m 0)
    (hgood : ∀ n, LocalSharpGood m (skeleton n))
    (hpositive : ∀ n,
      0 < localDirectJumpRow m (skeleton n) (skeleton (n + 1))) :
    ∀ n, (skeleton n).history.count ≤
      markedPrefixCount localSelectedStarMark n skeleton := by
  intro n
  induction n with
  | zero =>
      rw [hzero]
      simpa [canonicalState, markedPrefixCount] using
        (canonicalHistory_count (m := m) (step := 0) (Nat.zero_le m))
  | succ n ih =>
      have hmono := localDirectJumpRow_count_mono (hpositive n)
      have hupper := localDirectJumpRow_historyCount_le_succ (hpositive n)
      by_cases heq : (skeleton (n + 1)).history.count =
          (skeleton n).history.count
      · rw [heq]
        exact ih.trans (markedPrefixCount_mono localSelectedStarMark skeleton
          (Nat.le_succ n))
      · have hcount : (skeleton (n + 1)).history.count =
            (skeleton n).history.count + 1 := by omega
        have hmark : LocalSelectedStarTransition (skeleton n)
            (skeleton (n + 1)) :=
          localSharpGood_write_implies_selectedStar (hgood n) (hpositive n)
            hcount
        rw [markedPrefixCount_succ]
        simp [markedNatIndicator, RawMarked, hmark]
        omega

theorem localSelectedStar_markedPrefixOccupation_le_occupation {m : ℕ}
    (horizon : ℕ) (skeleton : ℕ → LocalJointState m) :
    markedPrefixOccupation localSelectedStarMark horizon skeleton ≤
      markedOccupation localSelectedStarMark skeleton := by
  unfold markedPrefixOccupation markedOccupation
  exact ENNReal.sum_le_tsum (Finset.range horizon)

/-- Completion of `m` raw records forces at least `m` selected-star marks,
almost surely. -/
theorem localSelectedStar_budget_le_markedOccupation_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      (m : ℝ≥0∞) ≤ markedOccupation localSelectedStarMark skeleton := by
  filter_upwards [localDirectSkeleton_zero_eq_initial_ae (canonicalState m 0),
    localSharpGood_skeleton_ae m,
    skeleton_jumpRow_positive_all_ae
      (localDirectJointRateSystem m) (canonicalState m 0),
    _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.localDirectCompletionClock_ne_top_ae m] with
      skeleton hzero hgood hpositive hfinite
  obtain ⟨clock, hclockReverse⟩ := ENat.ne_top_iff_exists.mp hfinite
  have hclock : localDirectCompletionClock m skeleton = (clock : ℕ∞) :=
    hclockReverse.symm
  have hterminal : (skeleton clock).history.Terminal :=
    localDirectCompletionState_terminal_of_clock_eq
      (sample := (skeleton, fun _ ↦ 0)) hclock
  have hcount : (skeleton clock).history.count ≤
      markedPrefixCount localSelectedStarMark clock skeleton :=
    localSelectedStar_historyCount_le_markedPrefixCount skeleton hzero hgood
      hpositive clock
  have hbudget : m ≤
      markedPrefixCount localSelectedStarMark clock skeleton := by
    rw [ExactHistory.Terminal] at hterminal
    rwa [hterminal] at hcount
  calc
    (m : ℝ≥0∞) ≤
        markedPrefixOccupation localSelectedStarMark clock skeleton := by
      rw [markedPrefixOccupation_eq_count]
      exact_mod_cast hbudget
    _ ≤ markedOccupation localSelectedStarMark skeleton :=
      localSelectedStar_markedPrefixOccupation_le_occupation clock skeleton

/-- The first `m` selected ranks forced by completion are genuine finite raw
edges.  This is deliberately only a finite-budget witness statement: it does
not assert eventual marking beyond the completed record budget. -/
theorem localSelectedStar_forcedRanks_finite_ae (m : ℕ) :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ rank : ℕ, rank < m →
        localSelectedStarRawIndex rank skeleton ≠ ⊤ := by
  filter_upwards [localDirectSkeleton_zero_eq_initial_ae (canonicalState m 0),
    localSharpGood_skeleton_ae m,
    skeleton_jumpRow_positive_all_ae
      (localDirectJointRateSystem m) (canonicalState m 0),
    _root_.Foundation.Rung0.SizeParametricStarChainJointAdaptiveProcessLocalContinuousTimeCompletion.localDirectCompletionClock_ne_top_ae m] with
      skeleton hzero hgood hpositive hfinite
  obtain ⟨clock, hclockReverse⟩ := ENat.ne_top_iff_exists.mp hfinite
  have hclock : localDirectCompletionClock m skeleton = (clock : ℕ∞) :=
    hclockReverse.symm
  have hterminal : (skeleton clock).history.Terminal :=
    localDirectCompletionState_terminal_of_clock_eq
      (sample := (skeleton, fun _ ↦ 0)) hclock
  have hcount : (skeleton clock).history.count ≤
      markedPrefixCount localSelectedStarMark clock skeleton :=
    localSelectedStar_historyCount_le_markedPrefixCount skeleton hzero hgood
      hpositive clock
  have hbudget : m ≤
      markedPrefixCount localSelectedStarMark clock skeleton := by
    rw [ExactHistory.Terminal] at hterminal
    rwa [hterminal] at hcount
  intro rank hrank htop
  have hprefix : rank <
      markedPrefixCount localSelectedStarMark (clock + 1) skeleton := by
    exact hrank.trans_le (hbudget.trans
      (markedPrefixCount_mono localSelectedStarMark skeleton
        (Nat.le_succ clock)))
  have hle := (markedRawIndex_le_iff localSelectedStarMark rank clock
    skeleton).2 hprefix
  change markedRawIndex localSelectedStarMark rank skeleton = ⊤ at htop
  rw [htop] at hle
  simp at hle

/-- Expected selected occupation is at least the raw record budget. -/
theorem localSelectedStar_budget_le_expectedMarkedOccupation (m : ℕ) :
    (m : ℝ≥0∞) ≤
      ∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) := by
  calc
    (m : ℝ≥0∞) =
        ∫⁻ _skeleton : ℕ → LocalJointState m, (m : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) := by simp
    _ ≤ ∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) :=
      lintegral_mono_ae (localSelectedStar_budget_le_markedOccupation_ae m)

/-- Consequently the genuine raw completion clock obeys an explicit lower
bound.  No renewal, iid-gap, or projected-chain assertion is used. -/
theorem localSelectedStar_rawClock_lower (m : ℕ) :
    (m : ℝ≥0∞) ≤
      localSelectedStarRowUpper m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) := by
  exact (localSelectedStar_budget_le_expectedMarkedOccupation m).trans
    (localSelectedStar_markedOccupation_completionClock_bounds m).2

/-- Budget-independent coefficient in the raw-clock `Ω(m(m+1))` bound. -/
noncomputable def localSelectedStarRawOmegaConstant : ℝ≥0∞ :=
  ENNReal.ofReal
    (localDirectRateLower / (2 * localDirectRateUpper))

theorem localSelectedStarRawOmegaConstant_positive :
    0 < localSelectedStarRawOmegaConstant := by
  unfold localSelectedStarRawOmegaConstant
  exact ENNReal.ofReal_pos.mpr
    (div_pos localDirectRateLower_positive
      (mul_pos (by norm_num) localDirectRateUpper_positive))

theorem localSelectedStarRawOmegaConstant_lt_top :
    localSelectedStarRawOmegaConstant < ∞ := by
  exact ENNReal.ofReal_lt_top

/-- The inverse row envelope has exactly one factor of `m+1`. -/
theorem localSelectedStarRowUpper_inv_eq (m : ℕ) :
    (localSelectedStarRowUpper m)⁻¹ =
      localSelectedStarRawOmegaConstant * (m + 1 : ℝ≥0∞) := by
  unfold localSelectedStarRowUpper localSelectedStarRawOmegaConstant
  have hnat : (m : ℝ≥0∞) + 1 =
      ENNReal.ofReal (((m + 1 : ℕ) : ℝ)) := by
    calc
      (m : ℝ≥0∞) + 1 = ((m + 1 : ℕ) : ℝ≥0∞) := by norm_cast
      _ = ENNReal.ofReal (((m + 1 : ℕ) : ℝ)) :=
        (ENNReal.ofReal_natCast (m + 1)).symm
  rw [← ENNReal.ofReal_inv_of_pos
      (div_pos localSelectedStarRateUpper_positive
        (localDirectActiveExitFloor_positive m)),
    hnat,
    ← ENNReal.ofReal_mul
      (div_nonneg localDirectRateLower_positive.le
        (mul_nonneg (by norm_num) localDirectRateUpper_positive.le))]
  congr 1
  unfold localSelectedStarRateUpper localDirectActiveExitFloor
  field_simp [ne_of_gt localDirectRateLower_positive,
    ne_of_gt localDirectRateUpper_positive]
  norm_num
  ring

/-- Explicit cancellation-safe raw-clock lower bound. -/
theorem localSelectedStar_rawClock_quadratic_lower (m : ℕ) :
    localSelectedStarRawOmegaConstant * (m : ℝ≥0∞) *
        (m + 1 : ℝ≥0∞) ≤
      ∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) := by
  have hrowZero : localSelectedStarRowUpper m ≠ 0 :=
    ne_of_gt (localSelectedStarRowUpper_positive m)
  have hrowTop : localSelectedStarRowUpper m ≠ ∞ := by
    unfold localSelectedStarRowUpper
    exact ENNReal.ofReal_ne_top
  calc
    localSelectedStarRawOmegaConstant * (m : ℝ≥0∞) *
        (m + 1 : ℝ≥0∞) =
      (m : ℝ≥0∞) * (localSelectedStarRowUpper m)⁻¹ := by
        rw [localSelectedStarRowUpper_inv_eq]
        ring
    _ ≤ (localSelectedStarRowUpper m *
          (∫⁻ skeleton,
            (localDirectCompletionClock m skeleton : ℝ≥0∞)
            ∂skeletonMeasure (localDirectJointRateSystem m)
              (canonicalState m 0))) *
        (localSelectedStarRowUpper m)⁻¹ := by
      simpa [mul_comm] using
        (mul_le_mul_right (localSelectedStar_rawClock_lower m)
          (localSelectedStarRowUpper m)⁻¹)
    _ = (∫⁻ skeleton,
          (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) *
        (localSelectedStarRowUpper m *
          (localSelectedStarRowUpper m)⁻¹) := by ring
    _ = ∫⁻ skeleton,
          (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) := by
      rw [ENNReal.mul_inv_cancel hrowZero hrowTop, mul_one]

/-! ## The exit-ceiling mirror: a genuine continuous-time lower bound -/

/-- Before completion, unit seed work divided by the full exit ceiling is no
larger than the genuine physical hold. -/
theorem localSelectedStar_seedWork_le_physicalSummand {m steps : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hgood : ∀ n, LocalSharpGood m (sample.1 n)) :
    localDirectSeedWorkSummand m steps sample *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
      localDirectPhysicalCompletionSummand m steps sample := by
  classical
  by_cases hclock : (steps : ℕ∞) < localDirectCompletionClock m sample.1
  · have hactive : ¬ (sample.1 steps).history.Terminal :=
      localDirectCompletionClock_lt_implies_active hclock
    have hrate : localDirectExitIntensity m (sample.1 steps) ≤
        localDirectActiveExitCeiling m :=
      localDirectExitIntensity_le_activeCeiling (hgood steps) hactive
    rw [localDirectSeedWorkSummand, localDirectCompletionIndicator,
      if_pos hclock, one_mul, localDirectPhysicalCompletionSummand,
      if_pos hclock,
      physicalHolding_active (localDirectJointRateSystem m) sample steps hactive]
    calc
      localDirectSeedMagnitude steps sample.2 *
          (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ =
        ENNReal.ofReal
          (max (sample.2 steps) 0 / localDirectActiveExitCeiling m) := by
            rw [ENNReal.ofReal_div_of_pos
              (localDirectActiveExitCeiling_positive m)]
            rfl
      _ ≤ ENNReal.ofReal
          (max (sample.2 steps) 0 /
            localDirectExitIntensity m (sample.1 steps)) := by
        apply ENNReal.ofReal_le_ofReal
        exact div_le_div_of_nonneg_left (le_max_right _ _)
          ((localDirectJointRateSystem m).exitIntensity_positive hactive)
          hrate
  · simp [localDirectSeedWorkSummand, localDirectCompletionIndicator,
      localDirectPhysicalCompletionSummand, hclock]

/-- Pointwise stopped-sum version of the exit-ceiling mirror. -/
theorem localSelectedStar_seedWork_le_physicalCompletionTime {m : ℕ}
    (sample : SeededJumpSample (LocalJointState m))
    (hgood : ∀ n, LocalSharpGood m (sample.1 n)) :
    localDirectSeedWork m sample *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
      localDirectPhysicalCompletionTime m sample := by
  unfold localDirectSeedWork localDirectPhysicalCompletionTime
  rw [← ENNReal.tsum_mul_right]
  exact ENNReal.tsum_le_tsum fun steps ↦
    localSelectedStar_seedWork_le_physicalSummand sample hgood

theorem localSelectedStar_seedWork_le_physicalCompletionTime_ae (m : ℕ) :
    ∀ᵐ sample
      ∂seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      localDirectSeedWork m sample *
          (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
        localDirectPhysicalCompletionTime m sample := by
  have hgoodMap : ∀ᵐ skeleton
      ∂Measure.map Prod.fst
        (seededJumpMeasure (localDirectJointRateSystem m) (canonicalState m 0)),
        ∀ n, LocalSharpGood m (skeleton n) := by
    rw [seededJumpMeasure_map_skeleton]
    exact localSharpGood_skeleton_ae m
  exact (ae_of_ae_map measurable_fst.aemeasurable hgoodMap).mono
    fun sample hsample ↦
      localSelectedStar_seedWork_le_physicalCompletionTime sample hsample

/-- Expected raw completion divided by the full exit ceiling is at most the
expected genuine physical completion time. -/
theorem localSelectedStar_completionClock_mul_exitCeiling_inv_le_physical
    (m : ℕ) :
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
      ∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) := by
  calc
    (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ =
      (∫⁻ sample, localDirectSeedWork m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ := by
      rw [localDirectSeedWork_lintegral_eq_completionClock]
    _ = ∫⁻ sample, localDirectSeedWork m sample *
          (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) := by
      rw [lintegral_mul_const _ (measurable_localDirectSeedWork m)]
    _ ≤ ∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) :=
      lintegral_mono_ae
        (localSelectedStar_seedWork_le_physicalCompletionTime_ae m)

/-- A cancellation-free physical lower bound forced by the `m` accepted
records. -/
theorem localSelectedStar_physical_lower (m : ℕ) :
    (m : ℝ≥0∞) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
      localSelectedStarRowUpper m *
        (∫⁻ sample, localDirectPhysicalCompletionTime m sample
          ∂seededJumpMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) := by
  calc
    (m : ℝ≥0∞) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ ≤
      (localSelectedStarRowUpper m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0))) *
        (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ :=
      by
        simpa [mul_comm] using
          (mul_le_mul_right (localSelectedStar_rawClock_lower m)
            (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹)
    _ = localSelectedStarRowUpper m *
        ((∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) *
          (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹) := by
      ring
    _ ≤ localSelectedStarRowUpper m *
        (∫⁻ sample, localDirectPhysicalCompletionTime m sample
          ∂seededJumpMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) :=
      by
        simpa [mul_comm] using
          (mul_le_mul_left
            (localSelectedStar_completionClock_mul_exitCeiling_inv_le_physical m)
            (localSelectedStarRowUpper m))

/-- Budget-independent coefficient in the physical `Ω(m)` lower bound. -/
noncomputable def localSelectedStarPhysicalOmegaConstant : ℝ≥0∞ :=
  ENNReal.ofReal
    (localDirectRateLower / (8 * localDirectRateUpper ^ 2))

theorem localSelectedStarPhysicalOmegaConstant_positive :
    0 < localSelectedStarPhysicalOmegaConstant := by
  unfold localSelectedStarPhysicalOmegaConstant
  exact ENNReal.ofReal_pos.mpr
    (div_pos localDirectRateLower_positive
      (mul_pos (by norm_num) (sq_pos_of_pos localDirectRateUpper_positive)))

theorem localSelectedStarPhysicalOmegaConstant_lt_top :
    localSelectedStarPhysicalOmegaConstant < ∞ := by
  exact ENNReal.ofReal_lt_top

/-- The budget factors in the exit ceiling and selected-row upper envelope
cancel exactly, leaving the fixed physical coefficient. -/
theorem localSelectedStar_physicalCoefficient_eq (m : ℕ) :
    (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹ *
        (localSelectedStarRowUpper m)⁻¹ =
      localSelectedStarPhysicalOmegaConstant := by
  unfold localSelectedStarPhysicalOmegaConstant localSelectedStarRowUpper
  rw [← ENNReal.ofReal_inv_of_pos
      (localDirectActiveExitCeiling_positive m),
    ← ENNReal.ofReal_inv_of_pos
      (div_pos localSelectedStarRateUpper_positive
        (localDirectActiveExitFloor_positive m)),
    ← ENNReal.ofReal_mul
      (inv_nonneg.mpr (localDirectActiveExitCeiling_positive m).le)]
  congr 1
  unfold localDirectActiveExitCeiling localSelectedStarRateUpper
    localDirectActiveExitFloor
  field_simp [ne_of_gt localDirectRateLower_positive,
    ne_of_gt localDirectRateUpper_positive]

/-- Explicit budget-independent physical lower bound.  It is a genuine
continuous-time statement obtained from the full exit clock, not from a
renormalized selected-edge chain. -/
theorem localSelectedStar_physical_linear_lower (m : ℕ) :
    localSelectedStarPhysicalOmegaConstant * (m : ℝ≥0∞) ≤
      ∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0) := by
  have hrowZero : localSelectedStarRowUpper m ≠ 0 :=
    ne_of_gt (localSelectedStarRowUpper_positive m)
  have hrowTop : localSelectedStarRowUpper m ≠ ∞ := by
    unfold localSelectedStarRowUpper
    exact ENNReal.ofReal_ne_top
  calc
    localSelectedStarPhysicalOmegaConstant * (m : ℝ≥0∞) =
        ((m : ℝ≥0∞) *
          (ENNReal.ofReal (localDirectActiveExitCeiling m))⁻¹) *
          (localSelectedStarRowUpper m)⁻¹ := by
      rw [← localSelectedStar_physicalCoefficient_eq m]
      ring
    _ ≤ (localSelectedStarRowUpper m *
          (∫⁻ sample, localDirectPhysicalCompletionTime m sample
            ∂seededJumpMeasure (localDirectJointRateSystem m)
              (canonicalState m 0))) *
        (localSelectedStarRowUpper m)⁻¹ :=
      by
        simpa [mul_comm] using
          (mul_le_mul_right (localSelectedStar_physical_lower m)
            (localSelectedStarRowUpper m)⁻¹)
    _ = (∫⁻ sample, localDirectPhysicalCompletionTime m sample
          ∂seededJumpMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) *
        (localSelectedStarRowUpper m *
          (localSelectedStarRowUpper m)⁻¹) := by ring
    _ = ∫⁻ sample, localDirectPhysicalCompletionTime m sample
          ∂seededJumpMeasure (localDirectJointRateSystem m)
            (canonicalState m 0) := by
      rw [ENNReal.mul_inv_cancel hrowZero hrowTop, mul_one]

/-! ## Boundary regressions and capstone -/

/-- At zero budget the genuine raw and physical clocks vanish pointwise. -/
theorem localSelectedStar_zeroBudget_completion_exact
    (sample : SeededJumpSample (LocalJointState 0)) :
    localDirectCompletionClock 0 sample.1 = 0 ∧
      localDirectPhysicalCompletionTime 0 sample = 0 :=
  localDirectZeroBudget_completion_exact sample

/-- At zero budget the expected selected occupation also vanishes. -/
theorem localSelectedStar_zeroBudget_expectedMarkedOccupation :
    (∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
      ∂skeletonMeasure (localDirectJointRateSystem 0)
        (canonicalState 0 0)) = 0 := by
  apply le_antisymm
  · calc
      (∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
          ∂skeletonMeasure (localDirectJointRateSystem 0)
            (canonicalState 0 0)) ≤
          localSelectedStarRowUpper 0 *
            (∫⁻ skeleton, (localDirectCompletionClock 0 skeleton : ℝ≥0∞)
              ∂skeletonMeasure (localDirectJointRateSystem 0)
                (canonicalState 0 0)) :=
        (localSelectedStar_markedOccupation_completionClock_bounds 0).2
      _ = 0 := by
        have hclockZero (skeleton : ℕ → LocalJointState 0) :
            localDirectCompletionClock 0 skeleton = 0 :=
          (localDirectZeroBudget_completion_exact
            (skeleton, fun _ ↦ 0)).1
        simp_rw [hclockZero]
        simp
  · exact bot_le

/-- The first selected rank exists almost surely at unit budget. -/
theorem localSelectedStar_oneBudget_firstRank_finite_ae :
    ∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem 1) (canonicalState 1 0),
      localSelectedStarRawIndex 0 skeleton ≠ ⊤ := by
  filter_upwards [localSelectedStar_forcedRanks_finite_ae 1] with
    skeleton hfinite
  exact hfinite 0 (by norm_num)

/-- Unit budget already exercises the nontrivial marked-count lower seam. -/
theorem localSelectedStar_oneBudget_expectedMarkedOccupation_lower :
    (1 : ℝ≥0∞) ≤
      ∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem 1)
          (canonicalState 1 0) := by
  simpa using localSelectedStar_budget_le_expectedMarkedOccupation 1

/-- Unit budget already exercises the genuine continuous-time lower seam. -/
theorem localSelectedStar_oneBudget_physical_lower :
    localSelectedStarPhysicalOmegaConstant ≤
      ∫⁻ sample, localDirectPhysicalCompletionTime 1 sample
        ∂seededJumpMeasure (localDirectJointRateSystem 1)
          (canonicalState 1 0) := by
  simpa using localSelectedStar_physical_linear_lower 1

/-- Honest fixed-volume selected-star trace package.  The first conjunct is
the exact eight-edge physical-rate/row-mass envelope; the remaining
conjuncts expose occupation, forced finite ranks, measurable rank/arrival
observables, and the budget-independent raw and physical lower bounds. -/
theorem localSelectedStarTraceContinuousTime_capstone (m : ℕ) :
    (∀ (source : LocalJointState m), LocalSharpGood m source →
      ¬ source.history.Terminal →
        localSelectedStarRateLower ≤ localSelectedStarRate m source ∧
        localSelectedStarRate m source ≤ localSelectedStarRateUpper ∧
        localSelectedStarRowLower m ≤
          markedRowMass localSelectedStarMark (localDirectJumpRow m) source ∧
        markedRowMass localSelectedStarMark (localDirectJumpRow m) source ≤
          localSelectedStarRowUpper m) ∧
    (localSelectedStarRowLower m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0)) ≤
      ∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) ∧
    ((∫⁻ skeleton, markedOccupation localSelectedStarMark skeleton
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) ≤
      localSelectedStarRowUpper m *
        (∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
          ∂skeletonMeasure (localDirectJointRateSystem m)
            (canonicalState m 0))) ∧
    (∀ᵐ skeleton
      ∂skeletonMeasure (localDirectJointRateSystem m) (canonicalState m 0),
      ∀ rank : ℕ, rank < m →
        localSelectedStarRawIndex rank skeleton ≠ ⊤) ∧
    (∀ rank : ℕ,
      Measurable (localSelectedStarRawIndex (m := m) rank) ∧
      Measurable (localSelectedStarPhysicalArrival (m := m) rank)) ∧
    (localSelectedStarRawOmegaConstant * (m : ℝ≥0∞) *
        (m + 1 : ℝ≥0∞) ≤
      ∫⁻ skeleton, (localDirectCompletionClock m skeleton : ℝ≥0∞)
        ∂skeletonMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) ∧
    (localSelectedStarPhysicalOmegaConstant * (m : ℝ≥0∞) ≤
      ∫⁻ sample, localDirectPhysicalCompletionTime m sample
        ∂seededJumpMeasure (localDirectJointRateSystem m)
          (canonicalState m 0)) := by
  refine ⟨?_,
    (localSelectedStar_markedOccupation_completionClock_bounds m).1,
    (localSelectedStar_markedOccupation_completionClock_bounds m).2,
    localSelectedStar_forcedRanks_finite_ae m, ?_,
    localSelectedStar_rawClock_quadratic_lower m,
    localSelectedStar_physical_linear_lower m⟩
  · intro source hgood hactive
    exact ⟨localSelectedStarRate_lower hgood hactive,
      localSelectedStarRate_upper hgood hactive,
      localSelectedStar_markedRowMass_lower hgood hactive,
      localSelectedStar_markedRowMass_upper hgood hactive⟩
  · intro rank
    exact ⟨measurable_localSelectedStarRawIndex m rank,
      measurable_localSelectedStarPhysicalArrival m rank⟩

/-- Scope fence for this finite-volume tranche. -/
def localSelectedStarTraceContinuousTimeScope : String :=
  "Fixed finite budget and volume only.  This file exactly reindexes the " ++
  "eight source-relative selected-star phase edges and, on active " ++
  "LocalSharpGood sources, bounds their statewise selected pushed rate and " ++
  "exact full-row mass.  It compares support-aware marked occupation with " ++
  "the true completion clock, exposes a measurable top-capable raw-rank " ++
  "index and measurable physical arrival, gives the exact full edge at " ++
  "finite ranks, proves the first m ranks finite almost surely via prior " ++
  "completion, and proves budget-independent raw Omega(m(m+1)) and physical " ++
  "Omega(m) lower bounds.  The raw-rank search is anticipative and is not a " ++
  "stopping time for the natural state filtration.  The source task remains " ++
  "selected by the global selectUniqueHot; " ++
  "no selector-locality theorem is claimed.  No automatic selected-rank " ++
  "hitting beyond the first m completion-forced ranks is claimed.  The " ++
  "Option-valued edge trace is not claimed measurable.  No projected or " ++
  "censored transition kernel is defined; no first-mark resolvent, linear " ++
  "marked-count upper bound, two-sided Theta estimate, iid or geometric " ++
  "gaps, renewal law, strong Markov claim, projectivity, process-limit, or " ++
  "infinite-volume claim is made."

end

end SizeParametricStarChainJointAdaptiveProcess

end Foundation.Rung0
