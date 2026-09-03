/-
IV05: the stopped raw proposal pushforward on count/core observables.
This is the actual unchanged policy/update, not a phase-only relabeling.
Equal counts and full halos remain premises; there is no normalized-kernel,
path-law, matched-state coupling, or infinite-volume conclusion.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalFixedBudgetSharpGood

namespace Foundation.Rung0
namespace SizeParametricStarChainJointAdaptiveProcess

open CLRCouplingFieldDynamics DegreeThreeStarChain SizeParametricStarChainCLRWitness
open FiniteNoisyOscillatorThermodynamics FinitePhaseGridGeneratorConsistency
open DyadicKuramotoGeneratorDynkinBinding FiniteRecordBudgetAdaptiveProcess
open SizeParametricStarChainJointAdaptiveProcessAsymptotics
open Classical

noncomputable section

/-- Sum over every proposed PHASE using the actual decoded physical rate and
the actual policy-driven JOINT update. Capacity, not selector absence, stops it. -/
def localVolumeStoppedJointProposalGenerator {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget)
    (observable : LocalVolumeBudgetState volume budget → ℝ) : ℝ :=
  if state.history.Terminal then 0 else
    ∑ nextPhase : PhaseState volume,
      (physicalRates (preCoupling (localJointLaw volume) state)).rate
          state.phase nextPhase *
        (observable (advance (localJointLaw volume)
          (policyAt (localJointLaw volume) state) state nextPhase) - observable state)

/-- Count is global record bookkeeping; the other component is a strict phase
core. This does not project the exact history or the coupling field. -/
def localVolumeCountCoreRawGenerator {radius volume budget : ℕ}
    (h : radius < volume) (state : LocalVolumeBudgetState volume budget)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ) : ℝ :=
  localVolumeStoppedJointProposalGenerator state
    (fun next => observable (localVolumeCountCoreObservation h next))

/-- Sparse support reindexes the genuine all-destination pushforward. No
injectivity of the joint update is assumed: this is a pushed observable sum.
The unconditional addressed sum also vanishes at terminal states. -/
theorem localVolumeStoppedJointProposalGenerator_eq_addressed
    {volume budget : ℕ} (state : LocalVolumeBudgetState volume budget)
    (observable : LocalVolumeBudgetState volume budget → ℝ) :
    localVolumeStoppedJointProposalGenerator state observable =
      ∑ index : Site volume × Bool,
        localVolumeBudgetAddressedRawRate state index *
          (observable (localVolumeAddressedUpdate state index) - observable state) := by
  unfold localVolumeStoppedJointProposalGenerator
  by_cases ht : state.history.Terminal
  · rw [if_pos ht]
    symm
    apply Fintype.sum_eq_zero
    intro index
    rw [localVolumeAddressedUpdate_of_terminal _ _ ht]
    simp
  · rw [if_neg ht]
    have h := cyclicSparseRateGenerator_eq_indexedNeighbors
      (by norm_num [dyadicResolution]) 1 1
      (preCoupling (localJointLaw volume) state) (by norm_num) (by norm_num)
      (fun nextPhase => observable (advance (localJointLaw volume)
        (policyAt (localJointLaw volume) state) state nextPhase)) state.phase
    simpa only [FiniteGridDynkinMartingale.rateGenerator, advance_self,
      localVolumeBudgetAddressedRawRate, localVolumeAddressedRawRate,
      localVolumeAddressedUpdate, physicalRates] using h

/-- Outside-core terms cancel by exact-history/core preservation, including
the halo endpoint. The remaining terms retain the actual admitted count. -/
theorem localVolumeCountCoreRawGenerator_eq_coreSum
    {radius volume budget : ℕ} (hbudget : budget < radius) (h : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (hgood : LocalVolumeSharpGood (hbudget.le.trans h.le) state)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ) :
    localVolumeCountCoreRawGenerator h state observable =
      ∑ index : LocalVolumeCoreSite radius × Bool,
        localVolumeBudgetAddressedRawRate state (localVolumeCoreAddressEmbed h index) *
          (observable (localVolumeCountCoreObservation h
              (localVolumeAddressedUpdate state (localVolumeCoreAddressEmbed h index))) -
            observable (localVolumeCountCoreObservation h state)) := by
  rw [localVolumeCountCoreRawGenerator,
    localVolumeStoppedJointProposalGenerator_eq_addressed, Fintype.sum_prod_type]
  rw [localVolume_sum_eq_coreSum_of_outside_zero h]
  · rw [Fintype.sum_prod_type]
    rfl
  · intro site houtside
    apply Fintype.sum_eq_zero
    intro direction
    have hout := localVolumeAddressedUpdate_outsideCore hbudget h state
      hgood.1 hgood.2 (site, direction) houtside
    have hobs : localVolumeCountCoreObservation h
        (localVolumeAddressedUpdate state (site, direction)) =
          localVolumeCountCoreObservation h state :=
      Prod.ext (congrArg ExactHistory.count hout.1) hout.2
    rw [hobs]
    simp

/-- Conditional raw-generator equality, with strict buffer, actual-field
adaptedness, active nonalignment, equal counts and FULL halo matching. -/
theorem localVolumeCountCoreRawGenerator_compatible
    {radius innerVolume outerVolume budget : ℕ}
    (hbudget : budget < radius)
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (innerState : LocalVolumeBudgetState innerVolume budget)
    (outerState : LocalVolumeBudgetState outerVolume budget)
    (hcount : innerState.history.count = outerState.history.count)
    (hinnerGood : LocalVolumeSharpGood (hbudget.le.trans hinner.le) innerState)
    (houterGood : LocalVolumeSharpGood
      ((hbudget.le.trans hinner.le).trans houter) outerState)
    (hphase : localVolumePhaseRestrict hinner.le innerState.phase =
      localVolumePhaseRestrict (hinner.le.trans houter) outerState.phase)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ) :
    localVolumeCountCoreRawGenerator hinner innerState observable =
      localVolumeCountCoreRawGenerator (hinner.trans_le houter) outerState observable := by
  have hsource : localVolumeCountCoreObservation hinner innerState =
      localVolumeCountCoreObservation (hinner.trans_le houter) outerState := by
    apply Prod.ext hcount
    change localVolumeCorePhaseRestrict hinner innerState.phase =
      localVolumeCorePhaseRestrict (hinner.trans_le houter) outerState.phase
    rw [localVolumeCorePhaseRestrict_eq_haloRestrict,
      localVolumeCorePhaseRestrict_eq_haloRestrict, hphase]
  rw [localVolumeCountCoreRawGenerator_eq_coreSum hbudget hinner innerState hinnerGood,
    localVolumeCountCoreRawGenerator_eq_coreSum hbudget (hinner.trans_le houter)
      outerState houterGood]
  apply Fintype.sum_congr
  intro index
  rw [localVolumeBudgetAddressedRawRate_core_eq hbudget.le hinner houter
    innerState outerState hcount hinnerGood.1 houterGood.1 hphase index,
    localVolumeCoreAddressedUpdate_countCore_compatible hbudget hinner houter
      innerState outerState hcount hinnerGood.1 houterGood.1
      hinnerGood.2 houterGood.2 hphase index, hsource]

/-- Reachability is the finite deterministic addressed path from the canonical
initial root. Matching counts/halos remain hypotheses, not coupling invariants. -/
theorem localVolumeCountCoreRawGenerator_reachable_compatible
    {radius innerVolume outerVolume budget : ℕ}
    (hbudget : budget < radius)
    (hinner : radius < innerVolume) (houter : innerVolume ≤ outerVolume)
    (innerPath : List (Site innerVolume × Bool))
    (outerPath : List (Site outerVolume × Bool))
    (hcount : (localVolumeAddressedPath
        (localVolumeRootState innerVolume budget (initialPhase innerVolume)) innerPath).history.count =
      (localVolumeAddressedPath
        (localVolumeRootState outerVolume budget (initialPhase outerVolume)) outerPath).history.count)
    (hphase : localVolumePhaseRestrict hinner.le
        (localVolumeAddressedPath
          (localVolumeRootState innerVolume budget (initialPhase innerVolume)) innerPath).phase =
      localVolumePhaseRestrict (hinner.le.trans houter)
        (localVolumeAddressedPath
          (localVolumeRootState outerVolume budget (initialPhase outerVolume)) outerPath).phase)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ) :
    localVolumeCountCoreRawGenerator hinner
        (localVolumeAddressedPath
          (localVolumeRootState innerVolume budget (initialPhase innerVolume)) innerPath) observable =
      localVolumeCountCoreRawGenerator (hinner.trans_le houter)
        (localVolumeAddressedPath
          (localVolumeRootState outerVolume budget (initialPhase outerVolume)) outerPath) observable :=
  localVolumeCountCoreRawGenerator_compatible hbudget hinner houter _ _ hcount
    (localVolumeSharpGood_addressedPath (hbudget.le.trans hinner.le) innerPath)
    (localVolumeSharpGood_addressedPath ((hbudget.le.trans hinner.le).trans houter) outerPath)
    hphase observable

/-- At arbitrary states, ignoring count recovers exactly IV02's stopped raw
phase generator. Active phase advance equals the proposed phase even if the
record gate rejects it. No sharp-good premise is necessary here. -/
theorem localVolumeCountCoreRawGenerator_phaseOnly
    {radius volume budget : ℕ} (h : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (observable : LocalVolumeCorePhase radius → ℝ) :
    localVolumeCountCoreRawGenerator h state (fun pair => observable pair.2) =
      localVolumeStoppedRawPhaseGenerator state (localVolumeCoreObservable h observable) := by
  unfold localVolumeCountCoreRawGenerator localVolumeStoppedJointProposalGenerator
    localVolumeStoppedRawPhaseGenerator
  by_cases ht : state.history.Terminal
  · simp [ht]
  · simp only [ht, if_false, FiniteGridDynkinMartingale.rateGenerator]
    apply Fintype.sum_congr
    intro nextPhase
    simp only [localVolumeCountCoreObservation, localVolumeCoreObservable,
      advance_phase_of_not_terminal _ _ _ _ ht]

/-- A terminal history kills the actual raw joint/count-core generator. -/
theorem localVolumeCountCoreRawGenerator_terminal
    {radius volume budget : ℕ} (h : radius < volume)
    (state : LocalVolumeBudgetState volume budget)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ)
    (hterminal : state.history.Terminal) :
    localVolumeCountCoreRawGenerator h state observable = 0 := by
  simp [localVolumeCountCoreRawGenerator, localVolumeStoppedJointProposalGenerator, hterminal]

/-- At a canonical budget-one root, every count summand is nonnegative, and
the accepted reverse-left proposal contributes a strictly positive summand.
This proves positivity of the full sum, not just positivity of one rate. -/
theorem localVolumeCountCoreRawGenerator_initial_count_positive
    {radius volume : ℕ} (h : radius < volume) :
    0 < localVolumeCountCoreRawGenerator h
      (localVolumeRootState volume 1 (initialPhase volume))
      (fun pair => (pair.1 : ℝ)) := by
  rw [localVolumeCountCoreRawGenerator,
    localVolumeStoppedJointProposalGenerator_eq_addressed]
  simp only [localVolumeCountCoreObservation, localVolumeRootState_count,
    Nat.cast_zero, sub_zero]
  apply Finset.sum_pos'
  · intro index _hindex
    exact mul_nonneg (localVolumeBudgetAddressedRawRate_positive _ _).le
      (Nat.cast_nonneg _)
  · refine ⟨(leftBoundary volume, false), Finset.mem_univ _, ?_⟩
    rw [localVolumeInitialRoot_reverse_count (by omega), Nat.cast_one, mul_one]
    exact localVolumeBudgetAddressedRawRate_positive _ _

/-- Literal B=1, r=2, V=3/4 canonical-root regression for F(k,phase)=k.
Both complete raw generator values are equal and strictly positive. -/
theorem localVolumeCountCoreRawGenerator_positive_regression :
    let innerState := localVolumeRootState 3 1 (initialPhase 3)
    let outerState := localVolumeRootState 4 1 (initialPhase 4)
    let observable : ℕ × LocalVolumeCorePhase 2 → ℝ := fun pair => (pair.1 : ℝ)
    localVolumeCountCoreRawGenerator (by decide : 2 < 3) innerState observable =
        localVolumeCountCoreRawGenerator (by decide : 2 < 4) outerState observable ∧
      0 < localVolumeCountCoreRawGenerator (by decide : 2 < 3) innerState observable ∧
      0 < localVolumeCountCoreRawGenerator (by decide : 2 < 4) outerState observable := by
  dsimp only
  refine ⟨?_, localVolumeCountCoreRawGenerator_initial_count_positive (by decide),
    localVolumeCountCoreRawGenerator_initial_count_positive (by decide)⟩
  apply localVolumeCountCoreRawGenerator_compatible (by decide : 1 < 2)
    (by decide : 2 < 3) (by decide : 3 ≤ 4) _ _ rfl
    (localVolumeSharpGood_initial (by decide)) (localVolumeSharpGood_initial (by decide))
  change localVolumePhaseRestrict (by decide : 2 ≤ 3) (initialPhase 3) =
    localVolumePhaseRestrict (by decide : 2 ≤ 4) (initialPhase 4)
  simp

/-- One addressed summand for the count observable. It is not an aggregate
generator value and need not be localized by the phase core alone. -/
def localVolumeAddressedCountContribution {volume budget : ℕ}
    (state : LocalVolumeBudgetState volume budget) (index : Site volume × Bool) : ℝ :=
  localVolumeBudgetAddressedRawRate state index *
    (((localVolumeAddressedUpdate state index).history.count : ℝ) -
      (state.history.count : ℝ))

theorem localVolumeAddressedCountContribution_eq_rate_of_countIncrement
    {volume budget : ℕ} (state : LocalVolumeBudgetState volume budget)
    (index : Site volume × Bool)
    (hincrement : (localVolumeAddressedUpdate state index).history.count =
      state.history.count + 1) :
    localVolumeAddressedCountContribution state index =
      localVolumeBudgetAddressedRawRate state index := by
  unfold localVolumeAddressedCountContribution
  rw [hincrement, Nat.cast_add, Nat.cast_one]
  ring

/-- These two ambient terms resist dropping strict buffer or nonalignment.
The first is B=r=1, V=2, halo site3; the second B=1,r=2,V=3, aligned site7.
They do NOT assert an aggregate cross-volume inequality or reachable obstruction. -/
theorem localVolumeCountCoreRawGenerator_ambient_controls :
    (let site : Site 2 := ⟨3, by decide⟩
     let state := localVolumeRootState 2 1
       (forwardPhaseNeighbor (uniformQuarterPhase 2) site)
     let index : Site 2 × Bool := (site, false)
     LocalVolumeActualFieldAdapted 2 1 state ∧
       ¬ state.history.Terminal ∧
       ¬ LocalAligned (⟨0, by decide⟩ : Task 2) state.phase ∧
       0 < localVolumeBudgetAddressedRawRate state index ∧
       localVolumeCorePhaseRestrict (by decide : 1 < 2)
           (localVolumeAddressedUpdate state index).phase =
         localVolumeCorePhaseRestrict (by decide : 1 < 2) state.phase ∧
       (localVolumeAddressedUpdate state index).history.count = state.history.count + 1 ∧
       0 < localVolumeAddressedCountContribution state index) ∧
    (let site : Site 3 := ⟨7, by decide⟩
     let state := localVolumeRootState 3 1
       (forwardPhaseNeighbor (uniformQuarterPhase 3) site)
     let index : Site 3 × Bool := (site, false)
     LocalVolumeActualFieldAdapted 3 1 state ∧
       ¬ state.history.Terminal ∧
       LocalAligned (⟨0, by decide⟩ : Task 3) state.phase ∧
       0 < localVolumeBudgetAddressedRawRate state index ∧
       localVolumeCorePhaseRestrict (by decide : 2 < 3)
           (localVolumeAddressedUpdate state index).phase =
         localVolumeCorePhaseRestrict (by decide : 2 < 3) state.phase ∧
       (localVolumeAddressedUpdate state index).history.count = state.history.count + 1 ∧
       0 < localVolumeAddressedCountContribution state index) := by
  constructor
  · obtain ⟨hadapted, hactive, hnonaligned, hrate, _hphase, hcore, hcount⟩ :=
      localVolumeBudgetRadiusOne_halo_countIncrement
    refine ⟨hadapted, hactive, hnonaligned, hrate, hcore, hcount, ?_⟩
    rw [localVolumeAddressedCountContribution_eq_rate_of_countIncrement _ _ hcount]
    exact hrate
  · obtain ⟨hadapted, hactive, haligned, hrate, _hphase, hcore, hcount⟩ :=
      localVolumeBudgetOneRadiusTwo_alignedOutside_countIncrement
    refine ⟨hadapted, hactive, haligned, hrate, hcore, hcount, ?_⟩
    rw [localVolumeAddressedCountContribution_eq_rate_of_countIncrement _ _ hcount]
    exact hrate

/-- Zero budget is stopped even while the real decoder still selects task0.
This tests capacity gating rather than silently relying on selector absence. -/
theorem localVolumeCountCoreRawGenerator_budgetZero_policy_present
    {radius volume : ℕ} (h : radius < volume) (phase : PhaseState volume)
    (observable : ℕ × LocalVolumeCorePhase radius → ℝ) :
    let state := localVolumeRootState volume 0 phase
    policyAt (localJointLaw volume) state = some (⟨0, by omega⟩ : Task volume) ∧
      localVolumeCountCoreRawGenerator h state observable = 0 := by
  have hp := localVolumeBudgetZero_stopped_but_policy_present volume (by omega)
    phase (fun _ => 0)
  exact ⟨hp.2.1, localVolumeCountCoreRawGenerator_terminal h _ observable
    (ExactHistory.terminal_budget_zero _)⟩

end

end SizeParametricStarChainJointAdaptiveProcess
end Foundation.Rung0
