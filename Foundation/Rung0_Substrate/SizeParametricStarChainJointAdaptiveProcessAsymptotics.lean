/-
Rung 0 -- explicit asymptotics for the size-parametric adaptive process.

The preceding absorption module proves almost-sure finite-record completion
from an intrinsic atom floor.  Here the floor used by the quantitative
argument is deliberately restricted to the actual-field invariant: no bound
on arbitrary raw histories is silently substituted for the global infimum.

The scheduled coupling lives on exactly `2m+1` reciprocal star-chain edges,
so its entrywise L1 size is at most `(4m+2)b`.  This gives closed lower and
upper Kuramoto rate envelopes and an explicit normalized atom minorant.  A
single target-safe product-grid route performs the first missing write.  Its
endpoint is aligned with the source of the next task, after which every
remaining write needs one genuine physical edge.  Thus the honest uniform
completion block has length `5m+4`, rather than repeating a `4m+4` route for
every record.

All clocks below count sampled PMF rows.  Nothing here constructs a
continuous-time process, proves nonexplosion, claims optimal scaling, or
identifies the bound with observed runtime.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessAbsorption
import Foundation.Rung0_Substrate.DyadicKuramotoLocalCharacteristics
import Mathlib.Combinatorics.SimpleGraph.DegreeSum

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators ENNReal

namespace SizeParametricStarChainJointAdaptiveProcessAsymptotics

open SparseNoisyOscillatorThermodynamics
open SparseOscillatorFluctuationTheorem
open SparseOscillatorFluctuationTheorem.SparseUniformization
open FiniteOscillatorFluctuationTheorem
open FiniteNoisyOscillatorThermodynamics
open FinitePhaseGridGeneratorConsistency
open MeasureTheory
open CLRCouplingFieldDynamics
open DegreeThreeStarChain
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess
open FiniteBlockAbsorption
open DyadicKuramotoLocalCharacteristics
open DyadicKuramotoGeneratorDynkinBinding
open SizeParametricStarChainJointAdaptiveProcess

noncomputable section

/-! ## Exact support gives a linear coupling-L1 cap -/

theorem edgeField_eq_zero_of_not_adj {m : ℕ}
    (values : EdgeCode m → ℝ) (i j : Site m)
    (hnot : ¬ (supportGraph m).Adj i j) :
    edgeField values i j = 0 := by
  unfold edgeField
  cases hcode : edgeCodeAt s(i, j) with
  | none => rfl
  | some code =>
      exfalso
      apply hnot
      rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
      have hedge := (edgeCodeAt_eq_some_iff s(i, j) code).mp hcode
      refine ⟨⟨code, ?_⟩, ?_⟩
      · exact hedge
      · intro hij
        have hdiag : Sym2.IsDiag s(i, j) := by
          simpa [Sym2.mk_isDiag_iff] using hij
        rw [← hedge] at hdiag
        exact edgeOf_not_isDiag code hdiag

theorem abs_taskBaseNat_le_b (k : ℕ) : |taskBaseNat k| ≤ b := by
  rw [abs_of_pos (taskBaseNat_positive k)]
  unfold taskBaseNat
  split_ifs
  · exact b_gt_a.le
  · exact le_rfl

theorem abs_scheduledEdgeLevel_le_b {m : ℕ}
    (stage : Stage m) (code : EdgeCode m) :
    |scheduledEdgeLevel stage code| ≤ b := by
  rcases code with connector | task
  · change |connectorLevelAt stage connector| ≤ b
    unfold connectorLevelAt
    split_ifs <;> exact abs_taskBaseNat_le_b _
  · change |privateLevelAt stage task| ≤ b
    unfold privateLevelAt
    split_ifs <;> exact abs_taskBaseNat_le_b _

/-- A field carried by the exact star-chain edge code has L1 size at most
twice the physical edge count times a uniform edge-value bound. -/
theorem kuramotoCouplingL1_edgeField_le {m : ℕ}
    (values : EdgeCode m → ℝ) (bound : ℝ)
    (hbound : ∀ code, |values code| ≤ bound) :
    kuramotoCouplingL1 (edgeField values) ≤ (4 * m + 2 : ℝ) * bound := by
  classical
  have hboundNonnegative : 0 ≤ bound :=
    (abs_nonneg (values (.inl 0))).trans (hbound (.inl 0))
  have hentry : ∀ i j : Site m, |edgeField values i j| ≤ bound := by
    intro i j
    unfold edgeField
    cases hcode : edgeCodeAt s(i, j) with
    | none => simpa [hcode] using hboundNonnegative
    | some code => simpa [hcode] using hbound code
  have hrow : ∀ i : Site m,
      (∑ j : Site m, |edgeField values i j|) ≤
        ((supportGraph m).degree i : ℝ) * bound := by
    intro i
    calc
      (∑ j : Site m, |edgeField values i j|) =
          ∑ j ∈ (supportGraph m).neighborFinset i,
            |edgeField values i j| := by
        symm
        apply Finset.sum_subset (Finset.subset_univ _)
        intro j _hj hnotmem
        have hnotadj : ¬ (supportGraph m).Adj i j := by
          simpa using hnotmem
        simp [edgeField_eq_zero_of_not_adj values i j hnotadj]
      _ ≤ ∑ _j ∈ (supportGraph m).neighborFinset i, bound := by
        apply Finset.sum_le_sum
        intro j _hj
        exact hentry i j
      _ = ((supportGraph m).degree i : ℝ) * bound := by
        simp only [Finset.sum_const, nsmul_eq_mul,
          SimpleGraph.card_neighborFinset_eq_degree]
  unfold kuramotoCouplingL1
  calc
    (∑ i : Site m, ∑ j : Site m, |edgeField values i j|) ≤
        ∑ i : Site m, ((supportGraph m).degree i : ℝ) * bound := by
      apply Finset.sum_le_sum
      intro i _hi
      exact hrow i
    _ = ((∑ i : Site m, (supportGraph m).degree i : ℕ) : ℝ) * bound := by
      rw [Nat.cast_sum]
      simp [Finset.sum_mul]
    _ = (4 * m + 2 : ℝ) * bound := by
      have hdegrees :
          ∑ i : Site m, (supportGraph m).degree i = 4 * m + 2 := by
        calc
          _ = 2 * (supportGraph m).edgeFinset.card :=
            (supportGraph m).sum_degrees_eq_twice_card_edges
          _ = 2 * Nat.card (supportGraph m).edgeSet := by
            congr 1
            rw [Nat.card_eq_fintype_card,
              ← SimpleGraph.edgeFinset_card]
          _ = 4 * m + 2 := by
            rw [supportGraph_edge_natCard]
            omega
      rw [hdegrees]
      push_cast
      rfl

/-- The exact scheduled field has only `2m+1` reciprocal support edges and
every edge value is one of the two positive levels `a,b`. -/
theorem scheduledField_kuramotoCouplingL1_le {m : ℕ} (stage : Stage m) :
    kuramotoCouplingL1 (scheduledField stage) ≤ (4 * m + 2 : ℝ) * b := by
  unfold scheduledField
  exact kuramotoCouplingL1_edgeField_le _ _
    (abs_scheduledEdgeLevel_le_b stage)

/-- Closed L1 envelope seen by every state satisfying the actual-field replay
invariant.  This theorem is intentionally Good-restricted. -/
theorem actualFieldAdapted_kuramotoCouplingL1_le {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state) :
    kuramotoCouplingL1 (preCoupling (jointLaw m) state) ≤
      (4 * m + 2 : ℝ) * b := by
  rw [hadapted, actualField_eq_scheduledField_nat
    (ExactHistory.count_le_budget state.history)]
  exact scheduledField_kuramotoCouplingL1_le _

/-! ## Closed rate, clock, and adapted atom envelopes -/

/-- Exact four-point-grid diffusion prefactor `1 / (pi/2)^2`. -/
noncomputable def phaseRatePrefactor : ℝ :=
  (cyclicPhaseMesh (dyadicResolution 0) ^ 2)⁻¹

def adaptedCouplingL1Cap (m : ℕ) : ℝ := (4 * m + 2 : ℝ) * b

noncomputable def adaptedRateLower (m : ℕ) : ℝ :=
  phaseRatePrefactor * Real.exp (-adaptedCouplingL1Cap m)

noncomputable def adaptedRateUpper (m : ℕ) : ℝ :=
  phaseRatePrefactor * Real.exp (adaptedCouplingL1Cap m)

def phaseConfigurationCount (m : ℕ) : ℕ := 4 ^ (2 * m + 2)

def phaseNeighborCount (m : ℕ) : ℕ := 4 * m + 4

noncomputable def adaptedClockUpper (m : ℕ) : ℝ :=
  1 + (phaseConfigurationCount m : ℝ) *
    (phaseNeighborCount m : ℝ) * adaptedRateUpper m

/-- The explicit Good-restricted atom minorant.  It is not asserted below the
global `phaseAtomFloor`, whose infimum also ranges over arbitrary raw states. -/
noncomputable def adaptedPhaseAtomMinorant (m : ℕ) : ℝ≥0∞ :=
  ENNReal.ofReal (adaptedRateLower m / adaptedClockUpper m)

theorem phaseRatePrefactor_positive : 0 < phaseRatePrefactor := by
  unfold phaseRatePrefactor
  exact inv_pos.mpr
    (sq_pos_of_pos (cyclicPhaseMesh_positive (dyadicResolution_positive 0)))

theorem adaptedCouplingL1Cap_nonnegative (m : ℕ) :
    0 ≤ adaptedCouplingL1Cap m := by
  unfold adaptedCouplingL1Cap
  exact mul_nonneg (by positivity) b_positive.le

theorem adaptedRateLower_positive (m : ℕ) : 0 < adaptedRateLower m := by
  unfold adaptedRateLower
  exact mul_pos phaseRatePrefactor_positive (Real.exp_pos _)

theorem adaptedRateUpper_positive (m : ℕ) : 0 < adaptedRateUpper m := by
  unfold adaptedRateUpper
  exact mul_pos phaseRatePrefactor_positive (Real.exp_pos _)

theorem adaptedClockUpper_positive (m : ℕ) : 0 < adaptedClockUpper m := by
  unfold adaptedClockUpper
  have hnonnegative : 0 ≤
      (phaseConfigurationCount m : ℝ) *
        (phaseNeighborCount m : ℝ) * adaptedRateUpper m :=
    mul_nonneg
      (mul_nonneg (Nat.cast_nonneg _) (Nat.cast_nonneg _))
      (adaptedRateUpper_positive m).le
  linarith

theorem adaptedPhaseAtomMinorant_positive (m : ℕ) :
    0 < adaptedPhaseAtomMinorant m := by
  unfold adaptedPhaseAtomMinorant
  exact ENNReal.ofReal_pos.mpr
    (div_pos (adaptedRateLower_positive m) (adaptedClockUpper_positive m))

theorem phaseState_fintype_card (m : ℕ) :
    Fintype.card (PhaseState m) = phaseConfigurationCount m := by
  simp [PhaseState, phaseConfigurationCount, dyadicResolution]

/-- Lower thermal-rate envelope from the global energy bound. -/
theorem physicalRate_lower_of_move {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    adaptedRateLower m ≤
      (physicalRates (preCoupling (jointLaw m) state)).rate before after := by
  rw [physicalRates,
    cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1
      (preCoupling (jointLaw m) state) (by norm_num) (by norm_num)
      (by simpa using hmove)]
  unfold finiteGridKuramotoEdgeRate thermalEdgeRate adaptedRateLower
    phaseRatePrefactor
  let energy := finiteKuramotoEnergy (preCoupling (jointLaw m) state)
    (cyclicPhaseValue (dyadicResolution 0))
  have hbefore := abs_finiteKuramotoEnergy_le_couplingL1
    (preCoupling (jointLaw m) state) before
  have hafter := abs_finiteKuramotoEnergy_le_couplingL1
    (preCoupling (jointLaw m) state) after
  have hcap := actualFieldAdapted_kuramotoCouplingL1_le hadapted
  have hdiff : energy after - energy before ≤
      2 * adaptedCouplingL1Cap m := by
    have hafter' : energy after ≤ adaptedCouplingL1Cap m :=
      (le_abs_self _).trans (hafter.trans hcap)
    have hbefore' : -adaptedCouplingL1Cap m ≤ energy before := by
      have := (neg_le_of_abs_le (hbefore.trans hcap))
      exact this
    linarith
  have hexponent : -adaptedCouplingL1Cap m ≤
      -(1 / 2 : ℝ) * (energy after - energy before) := by
    linarith
  have hexp := Real.exp_le_exp.mpr hexponent
  have hprefactor : 0 ≤ (cyclicPhaseMesh (dyadicResolution 0) ^ 2)⁻¹ := by
    positivity
  simpa [energy, div_eq_mul_inv, mul_assoc] using
    mul_le_mul_of_nonneg_left hexp hprefactor

/-- Matching upper thermal-rate envelope on adapted fields. -/
theorem physicalRate_upper_of_move {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    {before after : PhaseState m}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      before after) :
    (physicalRates (preCoupling (jointLaw m) state)).rate before after ≤
      adaptedRateUpper m := by
  have hraw := cyclicGridSparseKuramotoRate_le_rateScale_div_mesh_sq
    1 1 (preCoupling (jointLaw m) state) (by norm_num) (by norm_num)
    (by simpa using hmove)
  have hcap := actualFieldAdapted_kuramotoCouplingL1_le hadapted
  have hexp : Real.exp
        (kuramotoCouplingL1 (preCoupling (jointLaw m) state)) ≤
      Real.exp (adaptedCouplingL1Cap m) :=
    Real.exp_le_exp.mpr hcap
  have hprefactor : 0 ≤ phaseRatePrefactor :=
    phaseRatePrefactor_positive.le
  calc
    (physicalRates (preCoupling (jointLaw m) state)).rate before after ≤
        dyadicKuramotoRateScale 1 1
            (preCoupling (jointLaw m) state) /
          cyclicPhaseMesh (dyadicResolution 0) ^ 2 := by
      simpa [physicalRates] using hraw
    _ = phaseRatePrefactor * Real.exp
        (kuramotoCouplingL1 (preCoupling (jointLaw m) state)) := by
      simp [dyadicKuramotoRateScale, phaseRatePrefactor, div_eq_mul_inv]
      ring
    _ ≤ phaseRatePrefactor * Real.exp (adaptedCouplingL1Cap m) :=
      mul_le_mul_of_nonneg_left hexp hprefactor
    _ = adaptedRateUpper m := rfl

theorem adaptedRateLower_le_one (m : ℕ) : adaptedRateLower m ≤ 1 := by
  have hmesh : (1 : ℝ) ≤ cyclicPhaseMesh (dyadicResolution 0) := by
    change (1 : ℝ) ≤ 2 * Real.pi / 4
    ring_nf
    simpa [div_eq_mul_inv] using Real.one_le_pi_div_two
  have hprefactor : phaseRatePrefactor ≤ 1 := by
    unfold phaseRatePrefactor
    exact inv_le_one_of_one_le₀ (one_le_pow₀ hmesh)
  have hexp : Real.exp (-adaptedCouplingL1Cap m) ≤ 1 := by
    rw [← Real.exp_zero]
    exact Real.exp_le_exp.mpr (neg_nonpos.mpr
      (adaptedCouplingL1Cap_nonnegative m))
  unfold adaptedRateLower
  exact mul_le_one₀ hprefactor (Real.exp_pos _).le hexp

/-- There are exactly `4m+4` supported outgoing phase neighbors and each has
rate at most the adapted upper envelope. -/
theorem adapted_outgoingRate_le {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (configuration : PhaseState m) :
    outgoingRate (physicalRates (preCoupling (jointLaw m) state))
        configuration ≤
      (phaseNeighborCount m : ℝ) * adaptedRateUpper m := by
  rw [physicalRates,
    cyclicSparseOutgoingRate_eq_indexedNeighbors
      (by norm_num [dyadicResolution]) 1 1
      (preCoupling (jointLaw m) state) (by norm_num) (by norm_num)
      configuration]
  calc
    (∑ index : Fin (2 * m + 2) × Bool,
        (physicalRates (preCoupling (jointLaw m) state)).rate configuration
          (indexedCyclicNeighbor (dyadicResolution_positive 0)
            configuration index)) ≤
      ∑ _index : Fin (2 * m + 2) × Bool, adaptedRateUpper m := by
        apply Finset.sum_le_sum
        intro index _hindex
        exact physicalRate_upper_of_move hadapted
          (indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution])
            configuration index)
    _ = (phaseNeighborCount m : ℝ) * adaptedRateUpper m := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ]
      simp only [Fintype.card_prod, Fintype.card_fin, Fintype.card_bool]
      unfold phaseNeighborCount
      push_cast
      ring

/-- The strict exit-sum clock is bounded by the number of four-point phase
configurations times the outgoing envelope, plus its defining strict slack. -/
theorem adapted_finiteExitSumClock_frequency_le {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state) :
    (TwoActualJumpAdaptiveProcess.finiteExitSumClock
      (physicalRates (preCoupling (jointLaw m) state))).frequency ≤
        adaptedClockUpper m := by
  change (∑ configuration : PhaseState m,
      outgoingRate (physicalRates (preCoupling (jointLaw m) state))
        configuration) + 1 ≤ adaptedClockUpper m
  calc
    (∑ configuration : PhaseState m,
        outgoingRate (physicalRates (preCoupling (jointLaw m) state))
          configuration) + 1 ≤
      (∑ _configuration : PhaseState m,
        (phaseNeighborCount m : ℝ) * adaptedRateUpper m) + 1 := by
      gcongr with configuration
      exact adapted_outgoingRate_le hadapted configuration
    _ = adaptedClockUpper m := by
      rw [Finset.sum_const, nsmul_eq_mul, Finset.card_univ,
        phaseState_fintype_card]
      unfold adaptedClockUpper
      ring

/-- The Good-restricted atom bound covers both the strict-clock self atom and
every genuine nearest-neighbor atom. -/
theorem adaptedPhaseAtomMinorant_le_phaseRow {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (next : PhaseState m)
    (hgenuine : next = state.phase ∨
      (phaseConfigurationGraph m).Adj state.phase next) :
    adaptedPhaseAtomMinorant m ≤ phaseRow (jointLaw m) state next := by
  let rates := physicalRates (preCoupling (jointLaw m) state)
  let clock := TwoActualJumpAdaptiveProcess.finiteExitSumClock rates
  have hfrequencyPositive : 0 < clock.frequency :=
    TwoActualJumpAdaptiveProcess.finiteExitSumClock_frequency_positive rates
  have hfrequencyUpper : clock.frequency ≤ adaptedClockUpper m := by
    simpa [rates, clock] using
      adapted_finiteExitSumClock_frequency_le hadapted
  rcases hgenuine with hself | hmove
  · subst next
    rw [phaseRow_apply]
    change ENNReal.ofReal (adaptedRateLower m / adaptedClockUpper m) ≤
      ENNReal.ofReal ((clock.kernel rates).transition state.phase state.phase)
    apply ENNReal.ofReal_le_ofReal
    simp only [SparseUniformization.Clock.kernel, if_pos]
    have houtLeTotal : outgoingRate rates state.phase ≤
        ∑ configuration : PhaseState m, outgoingRate rates configuration :=
      Finset.single_le_sum
        (fun configuration _ ↦ outgoingRate_nonnegative rates configuration)
        (Finset.mem_univ state.phase)
    have hleftover : 1 ≤ clock.frequency - outgoingRate rates state.phase := by
      change 1 ≤
        ((∑ configuration : PhaseState m, outgoingRate rates configuration) + 1) -
          outgoingRate rates state.phase
      linarith
    have hcross : adaptedRateLower m * clock.frequency ≤
        (clock.frequency - outgoingRate rates state.phase) *
          adaptedClockUpper m := by
      calc
        adaptedRateLower m * clock.frequency ≤ 1 * adaptedClockUpper m :=
          mul_le_mul (adaptedRateLower_le_one m) hfrequencyUpper
            hfrequencyPositive.le (by norm_num)
        _ ≤ (clock.frequency - outgoingRate rates state.phase) *
            adaptedClockUpper m := by
          exact mul_le_mul_of_nonneg_right hleftover
            (adaptedClockUpper_positive m).le
    rw [show 1 - outgoingRate rates state.phase / clock.frequency =
        (clock.frequency - outgoingRate rates state.phase) / clock.frequency by
      field_simp]
    exact (div_le_div_iff₀ (adaptedClockUpper_positive m)
      hfrequencyPositive).2 hcross
  · have hne : state.phase ≠ next := hmove.ne
    rw [phaseRow_apply_of_ne (jointLaw m) state next hne]
    apply ENNReal.ofReal_le_ofReal
    change adaptedRateLower m / adaptedClockUpper m ≤
      rates.rate state.phase next / clock.frequency
    apply (div_le_div_iff₀ (adaptedClockUpper_positive m)
      hfrequencyPositive).2
    exact mul_le_mul
      (physicalRate_lower_of_move hadapted hmove)
      hfrequencyUpper hfrequencyPositive.le
      (rates.nonnegative state.phase next)

theorem adaptedPhaseAtomMinorant_le_one (m : ℕ) :
    adaptedPhaseAtomMinorant m ≤ 1 := by
  calc
    adaptedPhaseAtomMinorant m ≤
        phaseRow (jointLaw m) (canonicalState m 0)
          (canonicalState m 0).phase :=
      adaptedPhaseAtomMinorant_le_phaseRow
        (canonical_initial_actualFieldAdapted m) _ (Or.inl rfl)
    _ ≤ 1 := PMF.coe_le_one _ _

/-! ## One general route followed by aligned one-edge writes -/

/-- Every edge of the existing target-safe one-write route remains inside the
actual-field invariant, so the adapted minorant applies edge by edge. -/
theorem oneStagePath_edge_adaptedMinorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal)
    (index : Fin (phaseRouteLength m)) :
    adaptedPhaseAtomMinorant m ≤
      policyRow (jointLaw m)
        (oneStagePath state hnonterminal index.castSucc)
        (oneStagePath state hnonterminal index.succ) := by
  rw [oneStagePath_transition hadapted hnonterminal index]
  change adaptedPhaseAtomMinorant m ≤ controlledRow (jointLaw m)
    (policyAt (jointLaw m)
      (oneStagePath state hnonterminal index.castSucc))
    (oneStagePath state hnonterminal index.castSucc)
    (advance (jointLaw m)
      (policyAt (jointLaw m)
        (oneStagePath state hnonterminal index.castSucc))
      (oneStagePath state hnonterminal index.castSucc)
      ((adaptedCompletionRoute state hnonterminal).path index.succ))
  rw [controlledRow_apply_advance_of_not_terminal]
  · apply adaptedPhaseAtomMinorant_le_phaseRow
    · exact oneStagePath_before_actualFieldAdapted
        hadapted hnonterminal index
    · rw [oneStagePath_before]
      rcases (adaptedCompletionRoute state hnonterminal).step index with
          hself | hmove
      · exact Or.inl hself.symm
      · exact Or.inr hmove
  · rw [oneStagePath_before_history]
    exact hnonterminal

/-- Probability of the target-safe one-write cylinder under the explicit
adapted atom minorant. -/
theorem oneStagePath_mass_adaptedMinorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    adaptedPhaseAtomMinorant m ^ phaseRouteLength m ≤
      adaptiveFinitePathPMF (jointLaw m) state (phaseRouteLength m)
        (oneStagePath state hnonterminal) := by
  apply finitePathPMF_pow_le
  · exact oneStagePath_initial state hnonterminal
  · exact oneStagePath_edge_adaptedMinorant hadapted hnonterminal

/-- The first accepted write therefore has an explicit adapted endpoint
atom, without any comparison to the raw-state global infimum. -/
theorem oneStageSuccessor_atom_adaptedMinorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    adaptedPhaseAtomMinorant m ^ phaseRouteLength m ≤
      iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m)
        (oneStageSuccessor state hnonterminal) :=
  (oneStagePath_mass_adaptedMinorant hadapted hnonterminal).trans
    (oneStagePath_mass_le_successor state hnonterminal)

/-- At a nonterminal state, source alignment means that the currently selected
task can be accepted by its canonical destination in a single physical edge.
The universal formulation is proof-irrelevant and vacuous at terminal states. -/
def SourceAligned (m : ℕ) (state : CanonicalJointState m) : Prop :=
  ∀ hnonterminal : ¬ state.history.Terminal,
    state.phase = sourcePhase (currentTask state hnonterminal)

/-- Consecutive task indices glue exactly: the destination of one task is the
source of its successor. -/
theorem destinationPhase_eq_sourcePhase_of_succ {m : ℕ}
    (first second : Task m) (hval : second.val = first.val + 1) :
    destinationPhase first = sourcePhase second := by
  unfold sourcePhase
  rw [dif_neg (by omega : second.val ≠ 0)]
  apply congrArg destinationPhase
  apply Fin.ext
  dsimp
  omega

/-- The endpoint of the general route visibly carries the accepted
destination phase. -/
theorem oneStageSuccessor_phase {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    (oneStageSuccessor state hnonterminal).phase =
      destinationPhase (currentTask state hnonterminal) := by
  let task := currentTask state hnonterminal
  let route := adaptedCompletionRoute state hnonterminal
  let source := phaseOnlyState state
    (route.path (finalPhaseTransition m).castSucc)
  unfold oneStageSuccessor
  change (advance (jointLaw m) (some task) source
      (destinationPhase task)).phase = destinationPhase task
  apply advance_phase_of_not_terminal
  simpa [source] using hnonterminal

/-- After the general route, either capacity is already full or the state is
aligned for the next one-edge write. -/
theorem oneStageSuccessor_sourceAligned {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    SourceAligned m (oneStageSuccessor state hnonterminal) := by
  intro hsuccessorNonterminal
  rw [oneStageSuccessor_phase state hnonterminal]
  apply destinationPhase_eq_sourcePhase_of_succ
  simp only [currentTask_val, oneStageSuccessor_count hadapted hnonterminal]

/-- The deterministic state reached by taking the canonical destination edge
from a source-aligned nonterminal state. -/
noncomputable def alignedSuccessor {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) : CanonicalJointState m :=
  advance (jointLaw m) (some (currentTask state hnonterminal)) state
    (destinationPhase (currentTask state hnonterminal))

theorem adapted_policy_currentTask {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    policyAt (jointLaw m) state = some (currentTask state hnonterminal) := by
  change selectUniqueHot (preCoupling (jointLaw m) state) =
    some (currentTask state hnonterminal)
  rw [hadapted]
  exact actual_selection (currentTask state hnonterminal)

theorem alignedSuccessor_actualFieldAdapted {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (hnonterminal : ¬ state.history.Terminal) :
    ActualFieldAdapted m (alignedSuccessor state hnonterminal) := by
  unfold alignedSuccessor
  rw [← adapted_policy_currentTask hadapted hnonterminal]
  exact actualFieldAdapted_advance hadapted _

theorem alignedSuccessor_count {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state)
    (hnonterminal : ¬ state.history.Terminal) :
    (alignedSuccessor state hnonterminal).history.count =
      state.history.count + 1 := by
  let task := currentTask state hnonterminal
  have hpolicy : some task = policyAt (jointLaw m) state :=
    (adapted_policy_currentTask hadapted hnonterminal).symm
  have hself : destinationPhase task ≠ state.phase := by
    rw [haligned hnonterminal]
    exact (sourcePhase_ne_destinationPhase task).symm
  have hadmissible : (jointLaw m).admissible
      (preCoupling (jointLaw m) state) (some task) state.phase
        (destinationPhase task) := by
    change writeAdmissible (preCoupling (jointLaw m) state) (some task)
      state.phase (destinationPhase task)
    refine ⟨?_, rfl, ?_⟩
    · exact adapted_policy_currentTask hadapted hnonterminal
    · simpa [haligned hnonterminal] using source_to_destination_supported task
  unfold alignedSuccessor
  exact count_advance_of_actual (jointLaw m) (some task) state
    (destinationPhase task) hnonterminal hself hpolicy hadmissible

theorem alignedSuccessor_phase {m : ℕ}
    (state : CanonicalJointState m)
    (hnonterminal : ¬ state.history.Terminal) :
    (alignedSuccessor state hnonterminal).phase =
      destinationPhase (currentTask state hnonterminal) := by
  unfold alignedSuccessor
  exact advance_phase_of_not_terminal _ _ _ _ hnonterminal

theorem alignedSuccessor_sourceAligned {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state)
    (hnonterminal : ¬ state.history.Terminal) :
    SourceAligned m (alignedSuccessor state hnonterminal) := by
  intro hsuccessorNonterminal
  rw [alignedSuccessor_phase state hnonterminal]
  apply destinationPhase_eq_sourcePhase_of_succ
  simp only [currentTask_val,
    alignedSuccessor_count hadapted haligned hnonterminal]

/-- Every aligned nonterminal accepted edge has at least the explicit adapted
atom mass. -/
theorem alignedSuccessor_atom_adaptedMinorant {m : ℕ}
    {state : CanonicalJointState m} (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state)
    (hnonterminal : ¬ state.history.Terminal) :
    adaptedPhaseAtomMinorant m ≤
      policyRow (jointLaw m) state (alignedSuccessor state hnonterminal) := by
  change adaptedPhaseAtomMinorant m ≤ controlledRow (jointLaw m)
    (policyAt (jointLaw m) state) state (alignedSuccessor state hnonterminal)
  rw [adapted_policy_currentTask hadapted hnonterminal]
  unfold alignedSuccessor
  rw [controlledRow_apply_advance_of_not_terminal]
  · apply adaptedPhaseAtomMinorant_le_phaseRow hadapted
    exact Or.inr (by
      simpa [phaseConfigurationGraph, haligned hnonterminal] using
        source_to_destination_supported (currentTask state hnonterminal))
  · exact hnonterminal

/-- From a source-aligned adapted state, `ticks` sampled rows have a selected
endpoint atom that is either already terminal or has advanced the raw-record
count by at least `ticks`.  Terminal states alone are padded. -/
theorem alignedTicks_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state) :
    ∀ ticks : ℕ, ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ SourceAligned m final ∧
      (final.history.Terminal ∨
        state.history.count + ticks ≤ final.history.count) ∧
      adaptedPhaseAtomMinorant m ^ ticks ≤
        iteratePMF (policyRow (jointLaw m)) state ticks final := by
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
        have hstay : adaptedPhaseAtomMinorant m ≤
            iteratePMF (policyRow (jointLaw m)) middle 1 middle := by
          rw [iteratePolicyRow_terminal middle hmiddleTerminal]
          simpa using adaptedPhaseAtomMinorant_le_one m
        simpa [pow_succ] using
          (iteratePMF_atom_mul_le hmiddleMass hstay)
      · let final := alignedSuccessor middle hmiddleTerminal
        have hfinalAdapted : ActualFieldAdapted m final :=
          alignedSuccessor_actualFieldAdapted hmiddleAdapted hmiddleTerminal
        have hfinalAligned : SourceAligned m final :=
          alignedSuccessor_sourceAligned hmiddleAdapted hmiddleAligned
            hmiddleTerminal
        have hfinalCount : final.history.count = middle.history.count + 1 :=
          alignedSuccessor_count hmiddleAdapted hmiddleAligned hmiddleTerminal
        have hstep : adaptedPhaseAtomMinorant m ≤
            iteratePMF (policyRow (jointLaw m)) middle 1 final := by
          simpa [iteratePMF, final] using
            alignedSuccessor_atom_adaptedMinorant hmiddleAdapted
              hmiddleAligned hmiddleTerminal
        refine ⟨final, hfinalAdapted, hfinalAligned, ?_, ?_⟩
        · right
          rcases hmiddleProgress with hbad | hcount
          · exact False.elim (hmiddleTerminal hbad)
          · omega
        · simpa [pow_succ] using
            (iteratePMF_atom_mul_le hmiddleMass hstep)

/-- At most `m` aligned one-edge ticks fill every remaining raw-record slot,
independently of the shape of the adapted history. -/
theorem alignedCompletionTail_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state)
    (haligned : SourceAligned m state) :
    ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ final.history.Terminal ∧
      adaptedPhaseAtomMinorant m ^ m ≤
        iteratePMF (policyRow (jointLaw m)) state m final := by
  obtain ⟨final, hfinalAdapted, _hfinalAligned, hprogress, hmass⟩ :=
    alignedTicks_witness state hadapted haligned m
  have hterminal : final.history.Terminal := by
    rcases hprogress with hterminal | hcount
    · exact hterminal
    · rw [ExactHistory.Terminal]
      have hbudget := ExactHistory.count_le_budget final.history
      omega
  exact ⟨final, hfinalAdapted, hterminal, hmass⟩

/-! ## Linear full-completion block and certificate -/

/-- One arbitrary target-safe route plus at most one direct edge per remaining
task. -/
def linearCompletionBlockLength (m : ℕ) : ℕ := phaseRouteLength m + m

theorem linearCompletionBlockLength_eq (m : ℕ) :
    linearCompletionBlockLength m = 5 * m + 4 := by
  simp [linearCompletionBlockLength, phaseRouteLength]
  omega

theorem linearCompletionBlockLength_pos (m : ℕ) :
    0 < linearCompletionBlockLength m := by
  rw [linearCompletionBlockLength_eq]
  omega

/-- Uniform success probability of the honest linear completion block. -/
noncomputable def linearCompletionEpsilon (m : ℕ) : ℝ≥0∞ :=
  adaptedPhaseAtomMinorant m ^ linearCompletionBlockLength m

theorem linearCompletionEpsilon_positive (m : ℕ) :
    0 < linearCompletionEpsilon m := by
  unfold linearCompletionEpsilon
  exact ENNReal.pow_pos (adaptedPhaseAtomMinorant_positive m) _

theorem linearCompletionEpsilon_le_one (m : ℕ) :
    linearCompletionEpsilon m ≤ 1 := by
  unfold linearCompletionEpsilon
  exact pow_le_one₀ bot_le (adaptedPhaseAtomMinorant_le_one m)

/-- Every adapted state has a terminal endpoint atom after exactly `5m+4`
sampled rows.  A terminal input is self-padded; a nonterminal input uses one
general route and then only aligned physical writes. -/
theorem linearFullCompletionBlock_witness {m : ℕ}
    (state : CanonicalJointState m) (hadapted : ActualFieldAdapted m state) :
    ∃ final : CanonicalJointState m,
      ActualFieldAdapted m final ∧ final.history.Terminal ∧
      linearCompletionEpsilon m ≤
        iteratePMF (policyRow (jointLaw m)) state
          (linearCompletionBlockLength m) final := by
  by_cases hterminal : state.history.Terminal
  · refine ⟨state, hadapted, hterminal, ?_⟩
    rw [iteratePolicyRow_terminal state hterminal]
    simpa using linearCompletionEpsilon_le_one m
  · let middle := oneStageSuccessor state hterminal
    have hmiddleAdapted : ActualFieldAdapted m middle :=
      oneStageSuccessor_actualFieldAdapted hadapted hterminal
    have hmiddleAligned : SourceAligned m middle :=
      oneStageSuccessor_sourceAligned hadapted hterminal
    obtain ⟨final, hfinalAdapted, hfinalTerminal, htailMass⟩ :=
      alignedCompletionTail_witness middle hmiddleAdapted hmiddleAligned
    refine ⟨final, hfinalAdapted, hfinalTerminal, ?_⟩
    have hfirstMass : adaptedPhaseAtomMinorant m ^ phaseRouteLength m ≤
        iteratePMF (policyRow (jointLaw m)) state (phaseRouteLength m)
          middle := by
      simpa [middle] using
        oneStageSuccessor_atom_adaptedMinorant hadapted hterminal
    have hcombined := iteratePMF_atom_mul_le hfirstMass htailMass
    simpa [linearCompletionEpsilon, linearCompletionBlockLength,
      pow_add] using hcombined

/-- The linear-block progress package consumed by the generic finite-block
absorption engine. -/
noncomputable def linearActualFieldAbsorptionCertificate (m : ℕ) :
    Certificate (policyRow (jointLaw m)) (ActualFieldAdapted m)
      (fun state : CanonicalJointState m ↦ state.history.Terminal) where
  blockLength := linearCompletionBlockLength m
  blockLength_pos := linearCompletionBlockLength_pos m
  epsilon := linearCompletionEpsilon m
  epsilon_pos := linearCompletionEpsilon_positive m
  epsilon_le_one := linearCompletionEpsilon_le_one m
  terminal_absorbing := fun state hterminal ↦
    policyRow_terminal (jointLaw m) state hterminal
  good_closed := fun {_ _} hadapted hpositive ↦
    actualFieldAdapted_policyRow_closed hadapted hpositive
  block_success := by
    intro state hadapted _hnonterminal
    obtain ⟨final, _hfinalAdapted, hterminal, hmass⟩ :=
      linearFullCompletionBlock_witness state hadapted
    exact hmass.trans
      (terminalAtom_le_predicateMass
        (iteratePMF (policyRow (jointLaw m)) state
          (linearCompletionBlockLength m)) final hterminal)

/-- Explicit geometric failure tail at the linear completion scale. -/
theorem linearTerminalFailure_blocks_le (m blocks : ℕ) :
    predicateMass
        (fun state : CanonicalJointState m ↦ ¬ state.history.Terminal)
        (iteratePMF (policyRow (jointLaw m)) (canonicalState m 0)
          (blocks * linearCompletionBlockLength m)) ≤
      (1 - linearCompletionEpsilon m) ^ blocks := by
  simpa [linearActualFieldAbsorptionCertificate, Certificate.failureRatio] using
    Certificate.survival_blocks_le_pow
      (linearActualFieldAbsorptionCertificate m)
      (canonical_initial_actualFieldAdapted m) blocks

/-- Closed sampled-clock expectation bound with `L=5m+4` and the explicit
adapted atom `q_m`: `E tau ≤ L * (q_m^L)⁻¹`. -/
theorem linearCompletionClock_expectation_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) ≤
      (linearCompletionBlockLength m : ℝ≥0∞) *
        (linearCompletionEpsilon m)⁻¹ := by
  have hbound := completionClock_lintegral_le_of_certificate
    (jointLaw m) (ActualFieldAdapted m)
    (linearActualFieldAbsorptionCertificate m) (canonicalState m 0)
    (canonical_initial_actualFieldAdapted m)
  calc
    _ ≤ (linearCompletionBlockLength m : ℝ≥0∞) *
        (1 - (linearActualFieldAbsorptionCertificate m).failureRatio)⁻¹ :=
      hbound
    _ = (linearCompletionBlockLength m : ℝ≥0∞) *
        (linearCompletionEpsilon m)⁻¹ := by
      congr 1
      unfold Certificate.failureRatio
      change (1 - (1 - linearCompletionEpsilon m))⁻¹ =
        (linearCompletionEpsilon m)⁻¹
      rw [ENNReal.sub_sub_cancel ENNReal.one_ne_top
        (linearCompletionEpsilon_le_one m)]

theorem linearCompletionClock_expectation_lt_top (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) < ∞ :=
  completionClock_lintegral_lt_top_of_certificate
    (jointLaw m) (ActualFieldAdapted m)
    (linearActualFieldAbsorptionCertificate m) (canonicalState m 0)
    (canonical_initial_actualFieldAdapted m)

/-! ## Exact zero-budget boundary -/

theorem linearCompletionBlockLength_zero :
    linearCompletionBlockLength 0 = 4 := by
  rw [linearCompletionBlockLength_eq]

/-- With no raw-record slots, every skeleton is terminal at clock zero. -/
theorem completionClock_budget_zero
    (skeleton : ℕ → CanonicalJointState 0) :
    completionClock skeleton = 0 := by
  apply le_antisymm
  · unfold completionClock
    exact hittingAfter_le_of_mem (u := fun steps path ↦ path steps)
      (s := {state : CanonicalJointState 0 | state.history.Terminal})
      (n := 0) (i := 0) (ω := skeleton) le_rfl
      (ExactHistory.terminal_budget_zero (skeleton 0).history)
  · exact bot_le

/-- The sampled completion-time expectation is exactly zero at `m=0`; the
positive four-tick certificate block is only a uniform proof device. -/
theorem linearCompletionClock_expectation_zero :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw 0) (canonicalState 0 0) = 0 := by
  simp_rw [completionClock_budget_zero]
  simp

/-! ## A closed exponential-quadratic envelope -/

/-- Linear exponent controlling the reciprocal adapted atom.  This is a
single model constant: it does not depend on the task budget `m`. -/
noncomputable def adaptedAtomExponentConstant : ℝ :=
  20 + 2 * |Real.log phaseRatePrefactor| + 8 * b

/-- Named quadratic exponent for the final completion-time corollary. -/
noncomputable def completionQuadraticExponentConstant : ℝ :=
  5 * (adaptedAtomExponentConstant + 1)

theorem adaptedAtomExponentConstant_nonnegative :
    0 ≤ adaptedAtomExponentConstant := by
  unfold adaptedAtomExponentConstant
  nlinarith [abs_nonneg (Real.log phaseRatePrefactor), b_positive.le]

theorem completionQuadraticExponentConstant_positive :
    0 < completionQuadraticExponentConstant := by
  unfold completionQuadraticExponentConstant
  have := adaptedAtomExponentConstant_nonnegative
  positivity

theorem adaptedCouplingL1Cap_le_linear (m : ℕ) :
    adaptedCouplingL1Cap m ≤ 4 * b * (m + 1 : ℝ) := by
  unfold adaptedCouplingL1Cap
  nlinarith [b_positive.le]

/-- The four-point configuration count is at most an exponential with a
linear exponent.  The deliberately coarse coefficient keeps the proof
independent of numerical approximations to logarithms. -/
theorem phaseConfigurationCount_le_exp (m : ℕ) :
    (phaseConfigurationCount m : ℝ) ≤ Real.exp (8 * (m + 1 : ℝ)) := by
  have hbase : (4 : ℝ) ≤ Real.exp 4 := by
    calc
      (4 : ℝ) ≤ 1 + 4 := by norm_num
      _ ≤ Real.exp 4 := by
        simpa [add_comm] using Real.add_one_le_exp 4
  have hpow : (4 : ℝ) ^ (2 * m + 2) ≤
      Real.exp 4 ^ (2 * m + 2) :=
    pow_le_pow_left₀ (by norm_num) hbase _
  calc
    (phaseConfigurationCount m : ℝ) = (4 : ℝ) ^ (2 * m + 2) := by
      simp [phaseConfigurationCount]
    _ ≤ Real.exp 4 ^ (2 * m + 2) := hpow
    _ = Real.exp (8 * (m + 1 : ℝ)) := by
      rw [← Real.exp_nat_mul]
      push_cast
      congr 1
      ring

theorem phaseNeighborCount_le_exp (m : ℕ) :
    (phaseNeighborCount m : ℝ) ≤ Real.exp (4 * (m + 1 : ℝ)) := by
  calc
    (phaseNeighborCount m : ℝ) ≤ 1 + 4 * (m + 1 : ℝ) := by
      unfold phaseNeighborCount
      push_cast
      linarith
    _ ≤ Real.exp (4 * (m + 1 : ℝ)) := by
      simpa [add_comm] using Real.add_one_le_exp (4 * (m + 1 : ℝ))

theorem phaseRatePrefactor_lower_exp (m : ℕ) :
    Real.exp (-|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) ≤
      phaseRatePrefactor := by
  have habs : -|Real.log phaseRatePrefactor| ≤
      Real.log phaseRatePrefactor := neg_abs_le _
  have hu : (1 : ℝ) ≤ (m + 1 : ℝ) := by norm_num
  have hscale : -|Real.log phaseRatePrefactor| * (m + 1 : ℝ) ≤
      -|Real.log phaseRatePrefactor| := by
    nlinarith [abs_nonneg (Real.log phaseRatePrefactor)]
  calc
    Real.exp (-|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) ≤
        Real.exp (Real.log phaseRatePrefactor) :=
      Real.exp_le_exp.mpr (hscale.trans habs)
    _ = phaseRatePrefactor := Real.exp_log phaseRatePrefactor_positive

theorem phaseRatePrefactor_upper_exp (m : ℕ) :
    phaseRatePrefactor ≤
      Real.exp (|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) := by
  have habs : Real.log phaseRatePrefactor ≤
      |Real.log phaseRatePrefactor| := le_abs_self _
  have hu : (1 : ℝ) ≤ (m + 1 : ℝ) := by norm_num
  have hscale : |Real.log phaseRatePrefactor| ≤
      |Real.log phaseRatePrefactor| * (m + 1 : ℝ) := by
    nlinarith [abs_nonneg (Real.log phaseRatePrefactor)]
  calc
    phaseRatePrefactor = Real.exp (Real.log phaseRatePrefactor) :=
      (Real.exp_log phaseRatePrefactor_positive).symm
    _ ≤ Real.exp (|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) :=
      Real.exp_le_exp.mpr (habs.trans hscale)

theorem adaptedRateLower_exp_lower (m : ℕ) :
    Real.exp
        (-(|Real.log phaseRatePrefactor| + 4 * b) * (m + 1 : ℝ)) ≤
      adaptedRateLower m := by
  have hcap := adaptedCouplingL1Cap_le_linear m
  have hexp : Real.exp (-4 * b * (m + 1 : ℝ)) ≤
      Real.exp (-adaptedCouplingL1Cap m) :=
    Real.exp_le_exp.mpr (by linarith)
  calc
    Real.exp
        (-(|Real.log phaseRatePrefactor| + 4 * b) * (m + 1 : ℝ)) =
        Real.exp (-|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) *
          Real.exp (-4 * b * (m + 1 : ℝ)) := by
      rw [← Real.exp_add]
      congr 1
      ring
    _ ≤ phaseRatePrefactor * Real.exp (-adaptedCouplingL1Cap m) :=
      mul_le_mul (phaseRatePrefactor_lower_exp m) hexp
        (Real.exp_pos _).le phaseRatePrefactor_positive.le
    _ = adaptedRateLower m := rfl

theorem adaptedRateUpper_exp_upper (m : ℕ) :
    adaptedRateUpper m ≤
      Real.exp
        ((|Real.log phaseRatePrefactor| + 4 * b) * (m + 1 : ℝ)) := by
  have hcap := adaptedCouplingL1Cap_le_linear m
  have hexp : Real.exp (adaptedCouplingL1Cap m) ≤
      Real.exp (4 * b * (m + 1 : ℝ)) := Real.exp_le_exp.mpr hcap
  calc
    adaptedRateUpper m = phaseRatePrefactor *
        Real.exp (adaptedCouplingL1Cap m) := rfl
    _ ≤ Real.exp (|Real.log phaseRatePrefactor| * (m + 1 : ℝ)) *
        Real.exp (4 * b * (m + 1 : ℝ)) :=
      mul_le_mul (phaseRatePrefactor_upper_exp m) hexp
        (Real.exp_pos _).le (Real.exp_pos _).le
    _ = Real.exp
        ((|Real.log phaseRatePrefactor| + 4 * b) * (m + 1 : ℝ)) := by
      rw [← Real.exp_add]
      congr 1
      ring

theorem adaptedClockUpper_exp_upper (m : ℕ) :
    adaptedClockUpper m ≤
      Real.exp
        ((13 + |Real.log phaseRatePrefactor| + 4 * b) *
          (m + 1 : ℝ)) := by
  let u : ℝ := m + 1
  let d : ℝ := 12 + |Real.log phaseRatePrefactor| + 4 * b
  have hu : 1 ≤ u := by dsimp [u]; norm_num
  have hd : 0 ≤ d := by
    dsimp [d]
    nlinarith [abs_nonneg (Real.log phaseRatePrefactor), b_positive.le]
  have hproduct :
      (phaseConfigurationCount m : ℝ) * (phaseNeighborCount m : ℝ) *
          adaptedRateUpper m ≤ Real.exp (d * u) := by
    calc
      (phaseConfigurationCount m : ℝ) * (phaseNeighborCount m : ℝ) *
          adaptedRateUpper m ≤
          Real.exp (8 * u) * Real.exp (4 * u) *
            Real.exp ((|Real.log phaseRatePrefactor| + 4 * b) * u) := by
        apply mul_le_mul
        · apply mul_le_mul
          · simpa [u] using phaseConfigurationCount_le_exp m
          · simpa [u] using phaseNeighborCount_le_exp m
          · exact Nat.cast_nonneg _
          · exact (Real.exp_pos _).le
        · simpa [u] using adaptedRateUpper_exp_upper m
        · exact (adaptedRateUpper_positive m).le
        · exact mul_nonneg (Real.exp_pos _).le (Real.exp_pos _).le
      _ = Real.exp (d * u) := by
        rw [← Real.exp_add, ← Real.exp_add]
        congr 1
        dsimp [d]
        ring
  have hone : 1 ≤ Real.exp (d * u) := by
    rw [← Real.exp_zero]
    exact Real.exp_le_exp.mpr (mul_nonneg hd (by positivity))
  have htwo : (2 : ℝ) ≤ Real.exp u := by
    calc
      (2 : ℝ) ≤ 1 + u := by linarith
      _ ≤ Real.exp u := by
        simpa [add_comm] using Real.add_one_le_exp u
  unfold adaptedClockUpper
  calc
    1 + (phaseConfigurationCount m : ℝ) *
        (phaseNeighborCount m : ℝ) * adaptedRateUpper m ≤
        1 + Real.exp (d * u) := add_le_add_right hproduct 1
    _ ≤ 2 * Real.exp (d * u) := by linarith
    _ ≤ Real.exp u * Real.exp (d * u) :=
      mul_le_mul_of_nonneg_right htwo (Real.exp_pos _).le
    _ = Real.exp
        ((13 + |Real.log phaseRatePrefactor| + 4 * b) *
          (m + 1 : ℝ)) := by
      rw [← Real.exp_add]
      dsimp [u, d]
      congr 1
      ring

/-- The explicit adapted atom is at least `exp(-A(m+1))`. -/
theorem exp_neg_adaptedAtomExponentConstant_le_minorant (m : ℕ) :
    ENNReal.ofReal
        (Real.exp (-adaptedAtomExponentConstant * (m + 1 : ℝ))) ≤
      adaptedPhaseAtomMinorant m := by
  unfold adaptedPhaseAtomMinorant
  apply ENNReal.ofReal_le_ofReal
  apply (le_div_iff₀ (adaptedClockUpper_positive m)).2
  have hclock := adaptedClockUpper_exp_upper m
  have hlower := adaptedRateLower_exp_lower m
  calc
    Real.exp (-adaptedAtomExponentConstant * (m + 1 : ℝ)) *
        adaptedClockUpper m ≤
      Real.exp (-adaptedAtomExponentConstant * (m + 1 : ℝ)) *
        Real.exp
          ((13 + |Real.log phaseRatePrefactor| + 4 * b) *
            (m + 1 : ℝ)) :=
      mul_le_mul_of_nonneg_left hclock (Real.exp_pos _).le
    _ = Real.exp
        ((13 + |Real.log phaseRatePrefactor| + 4 * b -
          adaptedAtomExponentConstant) * (m + 1 : ℝ)) := by
      rw [← Real.exp_add]
      congr 1
      ring
    _ ≤ Real.exp
        (-(|Real.log phaseRatePrefactor| + 4 * b) *
          (m + 1 : ℝ)) := by
      apply Real.exp_le_exp.mpr
      unfold adaptedAtomExponentConstant
      have hu : (0 : ℝ) ≤ (m + 1 : ℝ) := by positivity
      nlinarith [abs_nonneg (Real.log phaseRatePrefactor), b_positive.le]
    _ ≤ adaptedRateLower m := hlower

theorem adaptedPhaseAtomMinorant_inv_le_exp (m : ℕ) :
    (adaptedPhaseAtomMinorant m)⁻¹ ≤
      ENNReal.ofReal
        (Real.exp (adaptedAtomExponentConstant * (m + 1 : ℝ))) := by
  calc
    (adaptedPhaseAtomMinorant m)⁻¹ ≤
        (ENNReal.ofReal
          (Real.exp (-adaptedAtomExponentConstant * (m + 1 : ℝ))))⁻¹ :=
      ENNReal.inv_le_inv.mpr
        (exp_neg_adaptedAtomExponentConstant_le_minorant m)
    _ = ENNReal.ofReal
        (Real.exp (adaptedAtomExponentConstant * (m + 1 : ℝ))) := by
      rw [← ENNReal.ofReal_inv_of_pos (Real.exp_pos _)]
      congr 1
      calc
        (Real.exp (-adaptedAtomExponentConstant * (m + 1 : ℝ)))⁻¹ =
            Real.exp (-(-adaptedAtomExponentConstant * (m + 1 : ℝ))) :=
          (Real.exp_neg
            (-adaptedAtomExponentConstant * (m + 1 : ℝ))).symm
        _ = Real.exp (adaptedAtomExponentConstant * (m + 1 : ℝ)) := by
          congr 1
          ring

theorem linearCompletionEpsilon_inv_le_exp (m : ℕ) :
    (linearCompletionEpsilon m)⁻¹ ≤
      ENNReal.ofReal
        (Real.exp
          (adaptedAtomExponentConstant * (m + 1 : ℝ) *
            linearCompletionBlockLength m)) := by
  unfold linearCompletionEpsilon
  rw [ENNReal.inv_pow]
  calc
    (adaptedPhaseAtomMinorant m)⁻¹ ^ linearCompletionBlockLength m ≤
        ENNReal.ofReal
            (Real.exp (adaptedAtomExponentConstant * (m + 1 : ℝ))) ^
          linearCompletionBlockLength m :=
      ENNReal.pow_le_pow_left (adaptedPhaseAtomMinorant_inv_le_exp m)
    _ = ENNReal.ofReal
        (Real.exp
          (adaptedAtomExponentConstant * (m + 1 : ℝ) *
            linearCompletionBlockLength m)) := by
      rw [← ENNReal.ofReal_pow (Real.exp_pos _).le]
      congr 1
      rw [← Real.exp_nat_mul]
      congr 1
      ring

theorem linearCompletionBlockLength_real_le (m : ℕ) :
    (linearCompletionBlockLength m : ℝ) ≤ 5 * (m + 1 : ℝ) := by
  rw [linearCompletionBlockLength_eq]
  push_cast
  linarith

theorem linearCompletionBlockLength_ennreal_le_exp (m : ℕ) :
    (linearCompletionBlockLength m : ℝ≥0∞) ≤
      ENNReal.ofReal (Real.exp (5 * (m + 1 : ℝ))) := by
  rw [← ENNReal.ofReal_natCast (linearCompletionBlockLength m)]
  apply ENNReal.ofReal_le_ofReal
  calc
    (linearCompletionBlockLength m : ℝ) ≤ 5 * (m + 1 : ℝ) :=
      linearCompletionBlockLength_real_le m
    _ ≤ 1 + 5 * (m + 1 : ℝ) := by linarith
    _ ≤ Real.exp (5 * (m + 1 : ℝ)) := by
      simpa [add_comm] using Real.add_one_le_exp (5 * (m + 1 : ℝ))

/-- Formal exponential-quadratic completion bound.  Both the exponent
constant and all model parameters in it are independent of `m`. -/
theorem linearCompletionClock_expectation_exp_quadratic_le (m : ℕ) :
    ∫⁻ skeleton,
        (completionClock skeleton : ℝ≥0∞)
          ∂trajectoryMeasure (jointLaw m) (canonicalState m 0) ≤
      ENNReal.ofReal
        (Real.exp
          (completionQuadraticExponentConstant * (m + 1 : ℝ) ^ 2)) := by
  apply (linearCompletionClock_expectation_le m).trans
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
  unfold completionQuadraticExponentConstant
  nlinarith

end

end SizeParametricStarChainJointAdaptiveProcessAsymptotics
end Foundation.Rung0
