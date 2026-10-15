/-
Original Phase50: two genuine four-cycles sharing one rung. Every edge is
physical and active. Witness phases are theorem data, never primitive law data.
-/
import Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetProcess

namespace Foundation.Rung0
namespace TwoSquareLocalLearning

open Foundation.Meta InnerProductSpace
open BoundedDegreeLearningGadgets CLRCouplingFieldDynamics
open SizeParametricStarChainCLRWitness (a b d d_positive b_positive taskEven taskSignNat
  taskAlignmentNat taskBaseNat taskBaseNat_positive)
open FiniteRecordBudgetAdaptiveProcess FiniteOscillatorFluctuationTheorem
open FinitePhaseGridGeneratorConsistency FiniteNoisyOscillatorThermodynamics
open DyadicKuramotoGeneratorDynkinBinding SparseNoisyOscillatorThermodynamics
open Classical

noncomputable section

def left : Fin 7 → Fin 6 := ![0, 0, 2, 1, 2, 4, 3]
def right : Fin 7 → Fin 6 := ![1, 2, 3, 3, 4, 5, 5]
def masks : Fin 2 → Finset (Fin 7) := ![{0, 1, 2, 3}, {2, 4, 5, 6}]
def colors (_ : Fin 2) : Fin 6 → Bool := ![false, true, true, false, false, true]

def geometry : ChainGeometry 6 2 7 4 3 where
  left := left
  right := right
  edge_lt := by decide
  edge_injective := by decide
  mask := masks
  mask_card := by decide
  overlap := by decide
  covers := by decide
  degree_bound := by decide
  color := colors
  color_proper := by decide

def cycleVertex : Fin 2 → Fin 4 → Fin 6 := ![![0, 1, 3, 2], ![2, 3, 5, 4]]
def cycleEdge : Fin 2 → Fin 4 → Fin 7 := ![![0, 3, 2, 1], ![2, 6, 5, 4]]

theorem geometry_cycles :
    (∀ k, Function.Injective (cycleVertex k)) ∧
    (∀ k, Function.Injective (cycleEdge k)) ∧
    (∀ k, masks k = Finset.univ.image (cycleEdge k)) ∧
    (∀ k i, (left (cycleEdge k i) = cycleVertex k i ∧
        right (cycleEdge k i) = cycleVertex k (i + 1)) ∨
      (right (cycleEdge k i) = cycleVertex k i ∧
        left (cycleEdge k i) = cycleVertex k (i + 1))) ∧
    (∀ k, ¬ ∃ hub : Fin 6, ∀ edge ∈ masks k, left edge = hub ∨ right edge = hub) := by
  decide

theorem geometry_degrees : ∀ v : Fin 6,
    (Finset.univ.filter (fun edge : Fin 7 => left edge = v ∨ right edge = v)).card =
      (![2, 2, 3, 3, 2, 2] : Fin 6 → ℕ) v := by decide

def phase0 : GadgetPhase 6 := ![1, 0, 0, 0, 0, 1]
def phase1 : GadgetPhase 6 := ![0, 0, 0, 0, 0, 1]
def phase2 : GadgetPhase 6 := ![0, 0, 1, 0, 0, 1]
def shiftedPhase0 : GadgetPhase 6 := ![2, 1, 1, 1, 1, 2]
def shiftedPhase1 : GadgetPhase 6 := ![1, 1, 1, 1, 1, 2]
def unsupportedPhase : GadgetPhase 6 := fun _ => 1
def ambientAfter : GadgetPhase 6 := fun _ => 0

theorem phase1_aligned : LocalAligned geometry 0 phase1 := by
  have hz : ∀ edge ∈ masks 0, phase1 (left edge) = 0 ∧ phase1 (right edge) = 0 := by decide
  intro edge he
  have hl := (hz edge he).1
  have hr := (hz edge he).2
  change Real.cos (phaseVector phase1 (left edge) - phaseVector phase1 (right edge)) = _
  simp [phaseVector, finitePhaseVector, hl, hr, taskAlignmentNat, taskEven]

theorem phase2_aligned : LocalAligned geometry 1 phase2 := by
  have hz : ∀ edge ∈ masks 1,
      (phase2 (left edge) = 0 ∧ phase2 (right edge) = 1) ∨
      (phase2 (left edge) = 1 ∧ phase2 (right edge) = 0) := by decide
  intro edge he
  change Real.cos (phaseVector phase2 (left edge) - phaseVector phase2 (right edge)) = _
  rcases hz edge he with ⟨hl, hr⟩ | ⟨hl, hr⟩
  all_goals simp [phaseVector, finitePhaseVector, hl, hr, taskAlignmentNat, taskEven,
    cyclicPhaseValue, dyadicResolution]
  all_goals rw [show 2 * Real.pi / 4 = Real.pi / 2 by ring, Real.cos_pi_div_two]

theorem phase0_nonaligned : ¬ LocalAligned geometry 0 phase0 := by
  intro h
  have he := h 0 (by decide)
  norm_num [geometry, left, right, phase0, phaseVector, finitePhaseVector,
    taskAlignmentNat, taskEven, cyclicPhaseValue, dyadicResolution] at he
  rw [show 2 * Real.pi / 4 = Real.pi / 2 by ring, Real.cos_pi_div_two] at he
  norm_num at he

theorem phase1_nonaligned_next : ¬ LocalAligned geometry 1 phase1 :=
  localAligned_not_successor geometry 0 1 rfl phase1 phase1_aligned

theorem move01 : CyclicNearestNeighborMove (dyadicResolution_positive 0) phase0 phase1 := by
  refine ⟨0, by decide, Or.inr ?_, ?_⟩
  · decide
  · decide

theorem move12 : CyclicNearestNeighborMove (dyadicResolution_positive 0) phase1 phase2 := by
  refine ⟨2, by decide, Or.inl ?_, ?_⟩
  · decide
  · decide

abbrev State := GadgetState 6 2 2
def law := gadgetLaw geometry
def state0 : State := gadgetRoot geometry 2 phase0
def state1 : State := advance law (policyAt law state0) state0 phase1
def state2 : State := advance law (policyAt law state1) state1 phase2

theorem state0_active : ¬ state0.history.Terminal := by change (0 : ℕ) ≠ 2; decide
theorem state0_count : state0.history.count = 0 := rfl
theorem state0_decode : preCoupling law state0 = initialCoupling geometry :=
  gadgetRoot_decode geometry 2 phase0

theorem state0_policy : policyAt law state0 = some 0 := by
  have h := gadgetPolicy_current geometry (by decide) (gadgetRoot_adapted geometry phase0)
    state0_active
  exact h

theorem state0_good : GadgetSharpGood geometry state0 := by
  refine ⟨gadgetRoot_adapted geometry phase0, ?_⟩
  intro hactive
  exact phase0_nonaligned

theorem gate01 : law.admissible (preCoupling law state0) (policyAt law state0) phase0 phase1 := by
  rw [state0_policy]
  exact ⟨state0_policy, phase1_aligned, move01⟩

theorem state1_count : state1.history.count = 1 := by
  exact count_advance_of_actual law (policyAt law state0) state0 phase1 state0_active
    (by decide) rfl gate01

theorem state1_phase : state1.phase = phase1 :=
  advance_phase_of_not_terminal law (policyAt law state0) state0 phase1 state0_active

theorem state1_active : ¬ state1.history.Terminal := by
  change state1.history.count ≠ 2
  rw [state1_count]
  decide

theorem state1_good : GadgetSharpGood geometry state1 :=
  gadgetSharpGood_advance_move geometry (by decide) state0_good move01

theorem state1_decode : preCoupling law state1 = cascadeField geometry 1 := by
  have h := state1_good.1
  simpa only [GadgetAdapted, state1_count, law] using h

theorem state1_policy : policyAt law state1 = some 1 := by
  have h := gadgetPolicy_current geometry (by decide) state1_good.1 state1_active
  have hk : currentTask state1 state1_active = (1 : Fin 2) := by
    apply Fin.ext
    exact state1_count
  rw [hk] at h
  exact h

theorem gate12 : law.admissible (preCoupling law state1) (policyAt law state1)
    state1.phase phase2 := by
  rw [state1_policy, state1_phase]
  exact ⟨state1_policy, phase2_aligned, move12⟩

theorem state2_count : state2.history.count = 2 := by
  rw [state2, count_advance_of_actual law (policyAt law state1) state1 phase2 state1_active
    (by rw [state1_phase]; decide) rfl gate12, state1_count]

theorem state2_terminal : state2.history.Terminal := state2_count
theorem state2_phase : state2.phase = phase2 :=
  advance_phase_of_not_terminal law (policyAt law state1) state1 phase2 state1_active

theorem state2_good : GadgetSharpGood geometry state2 := by
  apply gadgetSharpGood_advance_move geometry (by decide) state1_good
  rw [state1_phase]
  exact move12

theorem state2_decode : preCoupling law state2 = cascadeField geometry 2 := by
  have h := state2_good.1
  simpa only [GadgetAdapted, state2_count, law] using h

theorem state2_policy : policyAt law state2 = none := by
  change selectUniqueHot geometry (preCoupling law state2) = none
  rw [state2_decode]
  exact (cascade_terminal_retention geometry (by decide)).1

theorem twoSquare_initial_residuals :
    representedGain 4 = 1 / 10 ∧ hotThreshold 4 = 9 * d ∧
    residual geometry (initialCoupling geometry) 0 = 10 * d ∧
    residual geometry (initialCoupling geometry) 1 = -8 * d := by
  constructor
  · norm_num [representedGain]
  constructor
  · norm_num [hotThreshold]
  constructor <;> rw [initial_residual] <;> norm_num [taskSignNat, taskEven]

theorem residual_trace :
    residual geometry (preCoupling law state1) 0 = 2 * d ∧
    residual geometry (preCoupling law state1) 1 = -10 * d ∧
    residual geometry (preCoupling law state2) 0 = 4 * d ∧
    residual geometry (preCoupling law state2) 1 = -2 * d := by
  rw [state1_decode, state2_decode]
  repeat' constructor
  all_goals rw [cascadeResidual_closed geometry (by decide) _ (by decide)]
  all_goals norm_num [residualCoefficient, taskSignNat, taskEven]

theorem twoSquare_twoStep_learning :
    state0.history.count = 0 ∧ state1.history.count = 1 ∧ state2.history.count = 2 ∧
    state1.phase = phase1 ∧ state2.phase = phase2 ∧
    GadgetSharpGood geometry state0 ∧ GadgetSharpGood geometry state1 ∧
    ¬ state1.history.Terminal ∧ ¬ LocalAligned geometry 1 state1.phase ∧
    state2.history.Terminal ∧
    policyAt law state0 = some 0 ∧ policyAt law state1 = some 1 ∧ policyAt law state2 = none ∧
    residual geometry (preCoupling law state1) 0 = 2 * d ∧
    residual geometry (preCoupling law state1) 1 = -10 * d ∧
    residual geometry (preCoupling law state2) 0 = 4 * d ∧
    residual geometry (preCoupling law state2) 1 = -2 * d := by
  exact ⟨state0_count, state1_count, state2_count, state1_phase, state2_phase,
    state0_good, state1_good, state1_active, by rw [state1_phase]; exact phase1_nonaligned_next,
    state2_terminal, state0_policy, state1_policy, state2_policy, residual_trace⟩

theorem atom01_positive : 0 < policyRow law state0 state1 := by
  apply policyRow_advance_mass_positive law state0 phase1 state0_active (by decide)
  exact gadgetRate_positive_of_move _ move01

theorem atom12_positive : 0 < policyRow law state1 state2 := by
  apply policyRow_advance_mass_positive law state1 phase2 state1_active
    (by rw [state1_phase]; decide)
  apply gadgetRate_positive_of_move
  rw [state1_phase]
  exact move12

def witnessPath : FinitePath State 2 :=
  snocPath (snocPath (fun _ : Fin 1 => state0) state1) state2

theorem twoSquare_twoStep_kernel_cylinder_positive :
    0 < policyRow law state0 state1 ∧ 0 < policyRow law state1 state2 ∧
    finitePathPMF (policyRow law) state0 2 witnessPath =
      policyRow law state0 state1 * policyRow law state1 state2 ∧
    0 < finitePathPMF (policyRow law) state0 2 witnessPath := by
  have heq : finitePathPMF (policyRow law) state0 2 witnessPath =
      policyRow law state0 state1 * policyRow law state1 state2 := by
    rw [witnessPath, finitePathPMF_snoc_apply, finitePathPMF_snoc_apply]
    simp only [terminalState_snocPath]
    simp [finitePathPMF, terminalState]
  refine ⟨atom01_positive, atom12_positive, heq, ?_⟩
  rw [heq]
  exact ENNReal.mul_pos_iff.mpr ⟨atom01_positive, atom12_positive⟩

theorem initial_edges_positive (edge : Fin 7) :
    0 < initialCoupling geometry (left edge) (right edge) := by
  change 0 < edgeField geometry (initialLevel geometry) (geometry.left edge) (geometry.right edge)
  rw [edgeField_forward]
  exact taskBaseNat_positive _

theorem actual_selected_edge_changes (k : Fin 2) (phase : GadgetPhase 6)
    (haligned : LocalAligned geometry k phase) (edge : Fin 7) (he : edge ∈ masks k) :
    maskCLREuler geometry k phase (cascadeField geometry k.val) (left edge) (right edge) ≠
      cascadeField geometry k.val (left edge) (right edge) := by
  rw [(cascadeField_selected_delta geometry (by decide) k phase haligned).1,
    cascadeField_eq_scheduledField geometry (by decide) (k.val + 1) k.isLt,
    cascadeField_eq_scheduledField geometry (by decide) k.val k.isLt.le]
  change edgeField geometry (scheduledLevel geometry (k.val + 1)) (geometry.left edge)
    (geometry.right edge) ≠ edgeField geometry (scheduledLevel geometry k.val)
      (geometry.left edge) (geometry.right edge)
  have he' : edge ∈ geometry.mask k := he
  rw [edgeField_forward, edgeField_forward, scheduledLevel_succ, if_pos he']
  have hd := d_positive
  rcases SizeParametricStarChainCLRWitness.taskSignNat_eq_one_or_neg_one k.val with hs | hs <;>
    rw [hs] <;> nlinarith

/-- Full four-cycle geometry and actual nonzero updates on every selected
edge, including both cycle-closing edges. No edge is decorative padding. -/
theorem twoSquare_geometry_nonstar_active :
    (∀ k, Function.Injective (cycleVertex k)) ∧
    (∀ k, masks k = Finset.univ.image (cycleEdge k)) ∧
    (∀ k, ¬ ∃ hub : Fin 6, ∀ edge ∈ masks k, left edge = hub ∨ right edge = hub) ∧
    (∀ v : Fin 6, (Finset.univ.filter (fun edge : Fin 7 =>
      left edge = v ∨ right edge = v)).card ≤ 3) ∧
    (∀ edge, 0 < initialCoupling geometry (left edge) (right edge)) ∧
    (∀ k phase, LocalAligned geometry k phase → ∀ edge ∈ masks k,
      maskCLREuler geometry k phase (cascadeField geometry k.val) (left edge) (right edge) ≠
        cascadeField geometry k.val (left edge) (right edge)) := by
  exact ⟨geometry_cycles.1, geometry_cycles.2.2.1, geometry_cycles.2.2.2.2,
    geometry.degree_bound, initial_edges_positive, actual_selected_edge_changes⟩

/-- The ablation really omits an edge from the actual scalar-CLR fold. Full
readout masks and the phase gate are unchanged. -/
def ablatedField (omitted : Fin 7) : CouplingField 6 :=
  foldCLREuler geometry phase1 (initialCoupling geometry)
    ((geometry.mask 0).erase omitted).toList

theorem ablatedField_vector (omitted : Fin 7) (he : omitted ∈ geometry.mask 0) :
    couplingVec (ablatedField omitted) = couplingVec (initialCoupling geometry) +
      d • (maskCue geometry 0 - edgeCue geometry omitted) := by
  have hready : ∀ edge ∈ ((geometry.mask 0).erase omitted).toList,
      initialCoupling geometry (geometry.left edge) (geometry.right edge) = taskBaseNat 0 := by
    intro edge hedge
    rw [initialCoupling, edgeField_forward]
    exact initialLevel_on_mask_zero geometry 0 rfl edge
      (Finset.mem_erase.mp (by simpa using hedge)).2
  have halign : ∀ edge ∈ ((geometry.mask 0).erase omitted).toList,
      Real.cos (phaseVector phase1 (geometry.left edge) -
        phaseVector phase1 (geometry.right edge)) = taskAlignmentNat 0 := by
    intro edge hedge
    exact phase1_aligned edge (Finset.mem_erase.mp (by simpa using hedge)).2
  have h := foldCLREuler_displacement geometry 0 phase1 _ (Finset.nodup_toList _)
    (initialCoupling geometry) (edgeField_symmetric geometry (initialLevel geometry)) hready halign
  have hsum : (∑ edge ∈ (geometry.mask 0).erase omitted, edgeCue geometry edge) =
      maskCue geometry 0 - edgeCue geometry omitted := by
    apply eq_sub_iff_add_eq.mpr
    exact Finset.sum_erase_add _ _ he
  simpa only [ablatedField, ← List.sum_toFinset _ (Finset.nodup_toList _),
    Finset.toList_toFinset, hsum, show (0 : Fin 2).val = 0 from rfl,
    SizeParametricStarChainCLRWitness.taskSignNat_zero, one_mul] using h

theorem edgeCue_inner_mask (edge : Fin 7) (k : Fin 2) :
    inner ℝ (edgeCue geometry edge) (maskCue geometry k) =
      if edge ∈ geometry.mask k then 2 else 0 := by
  simp [maskCue, inner_sum, edgeCue_inner]

theorem ablatedField_residual (omitted : Fin 7) (he : omitted ∈ geometry.mask 0)
    (k : Fin 2) :
    residual geometry (ablatedField omitted) k = residual geometry (initialCoupling geometry) k -
      d * ((if (0 : Fin 2) = k then 8 else 2) -
        (if omitted ∈ geometry.mask k then 2 else 0)) := by
  unfold BoundedDegreeLearningGadgets.residual addressedTargetError
  rw [ablatedField_vector omitted he]
  simp only [priorReadout, inner_add_left, real_inner_smul_left, inner_sub_left,
    edgeCue_inner_mask, maskCue_gram_of_chainGeometry]
  have hk : (0 : Fin 2) = k ∨ k = 1 := by fin_cases k <;> simp
  rcases hk with rfl | rfl <;> norm_num <;> ring

theorem twoSquare_sharedRung_ablation_halts :
    residual geometry (ablatedField 2) 0 = 4 * d ∧
    residual geometry (ablatedField 2) 1 = -8 * d ∧
    selectUniqueHot geometry (ablatedField 2) = none ∧
    ∀ phase, law.policy (ablatedField 2) phase = none := by
  have h0 : residual geometry (ablatedField 2) 0 = 4 * d := by
    rw [ablatedField_residual 2 (by decide), twoSquare_initial_residuals.2.2.1]
    norm_num [geometry, masks]
    ring
  have h1 : residual geometry (ablatedField 2) 1 = -8 * d := by
    rw [ablatedField_residual 2 (by decide), twoSquare_initial_residuals.2.2.2]
    norm_num [geometry, masks]
  have hn : selectUniqueHot geometry (ablatedField 2) = none := by
    apply selectUniqueHot_eq_none
    intro k
    have hk : k = 0 ∨ k = 1 := by omega
    rcases hk with rfl | rfl
    · rw [IsHot, h0, hotThreshold]
      have hd := d_positive
      rw [abs_of_pos (by positivity : 0 < 4 * d)]
      norm_num
      nlinarith
    · rw [IsHot, h1, hotThreshold]
      have hd := d_positive
      rw [abs_of_neg (by nlinarith : -8 * d < 0)]
      norm_num
      nlinarith
  exact ⟨h0, h1, hn, fun _ => hn⟩

theorem twoSquare_cycleEdge_ablation_differs :
    residual geometry (ablatedField 3) 0 = 4 * d ∧
    ablatedField 3 ≠ maskCLREuler geometry 0 phase1 (initialCoupling geometry) := by
  have h0 : residual geometry (ablatedField 3) 0 = 4 * d := by
    rw [ablatedField_residual 3 (by decide), twoSquare_initial_residuals.2.2.1]
    norm_num [geometry, masks]
    ring
  refine ⟨h0, ?_⟩
  intro heq
  have hfull : maskCLREuler geometry 0 phase1 (initialCoupling geometry) = cascadeField geometry 1 :=
    (cascadeField_selected_delta geometry (by decide) 0 phase1 phase1_aligned).1
  rw [heq, hfull, cascadeResidual_closed geometry (by decide) 1 (by decide)] at h0
  norm_num [residualCoefficient, taskSignNat, taskEven] at h0
  have hd := d_positive
  nlinarith

theorem shifted_phase_aligned : LocalAligned geometry 0 shiftedPhase1 := by
  have hz : ∀ edge ∈ masks 0,
      shiftedPhase1 (left edge) = 1 ∧ shiftedPhase1 (right edge) = 1 := by decide
  intro edge he
  change Real.cos (phaseVector shiftedPhase1 (left edge) - phaseVector shiftedPhase1 (right edge)) = _
  simp [phaseVector, finitePhaseVector, (hz edge he).1, (hz edge he).2,
    taskAlignmentNat, taskEven]

theorem shifted_move : CyclicNearestNeighborMove (dyadicResolution_positive 0)
    shiftedPhase0 shiftedPhase1 := by
  exact ⟨0, by decide, Or.inr (by decide), by decide⟩

def shiftedState : State := gadgetRoot geometry 2 shiftedPhase0
def shiftedNext : State := advance law (policyAt law shiftedState) shiftedState shiftedPhase1

theorem shifted_policy : policyAt law shiftedState = some 0 :=
  gadgetPolicy_current geometry (by decide) (gadgetRoot_adapted geometry shiftedPhase0)
    (by change (0 : ℕ) ≠ 2; decide)

theorem shifted_gate : law.admissible (preCoupling law shiftedState)
    (policyAt law shiftedState) shiftedPhase0 shiftedPhase1 := by
  rw [shifted_policy]
  exact ⟨shifted_policy, shifted_phase_aligned, shifted_move⟩

theorem twoSquare_nonoracle_localGate_control :
    (∀ v, shiftedPhase0 v = phase0 v + 1 ∧ shiftedPhase1 v = phase1 v + 1) ∧
    shiftedPhase0 ≠ phase0 ∧ shiftedPhase1 ≠ phase1 ∧
    law.admissible (preCoupling law shiftedState) (policyAt law shiftedState)
      shiftedPhase0 shiftedPhase1 ∧
    shiftedNext.history.count = 1 ∧ 0 < policyRow law shiftedState shiftedNext := by
  refine ⟨by decide, by decide, by decide, shifted_gate, ?_, ?_⟩
  · exact count_advance_of_actual law (policyAt law shiftedState) shiftedState shiftedPhase1
      (by change (0 : ℕ) ≠ 2; decide) (by decide) rfl shifted_gate
  · apply policyRow_advance_mass_positive law shiftedState shiftedPhase1
      (by change (0 : ℕ) ≠ 2; decide) (by decide)
    exact gadgetRate_positive_of_move _ shifted_move

theorem unsupported_not_move : ¬ CyclicNearestNeighborMove (dyadicResolution_positive 0)
    phase0 unsupportedPhase := by
  rintro ⟨site, _, _, hother⟩
  have h1 : site = (1 : Fin 6) := by
    by_contra hn
    exact (by decide : phase0 1 ≠ unsupportedPhase 1) (hother 1 (Ne.symm hn))
  have h2 : site = (2 : Fin 6) := by
    by_contra hn
    exact (by decide : phase0 2 ≠ unsupportedPhase 2) (hother 2 (Ne.symm hn))
  have heq := h1.symm.trans h2
  exact (by decide : (1 : Fin 6) ≠ 2) heq

theorem unsupported_aligned : LocalAligned geometry 0 unsupportedPhase := by
  intro edge _
  simp [phaseVector, finitePhaseVector, unsupportedPhase, taskAlignmentNat, taskEven]

theorem unsupported_gate_fails : ¬ law.admissible (preCoupling law state0)
    (policyAt law state0) state0.phase unsupportedPhase := by
  rw [state0_policy]
  intro h
  exact unsupported_not_move h.2.2

def frozenLaw : Law (Phase := GadgetPhase 6) (Action := GadgetAction 2)
    (Coupling := CouplingField 6) := { law with actuator := fun field _ _ _ => field }
def frozenNext : State := advance frozenLaw (policyAt frozenLaw state0) state0 phase1

theorem frozen_decode (state : State) : preCoupling frozenLaw state = initialCoupling geometry :=
  preCoupling_eq_initial_of_actuator_identity frozenLaw (fun _ _ _ _ => rfl) state

theorem frozen_policy : policyAt frozenLaw state0 = some 0 := by
  change selectUniqueHot geometry (preCoupling frozenLaw state0) = some 0
  rw [frozen_decode]
  exact cascadeSelector_eq_current geometry (by decide) 0

theorem frozen_gate : frozenLaw.admissible (preCoupling frozenLaw state0)
    (policyAt frozenLaw state0) state0.phase phase1 := by
  rw [frozen_policy]
  exact ⟨frozen_policy, phase1_aligned, move01⟩

theorem actual_first_ne_initial : cascadeField geometry 1 ≠ initialCoupling geometry := by
  have hc := actual_selected_edge_changes 0 phase1 phase1_aligned 0 (by decide)
  have hstep := (cascadeField_selected_delta geometry (by decide) 0 phase1 phase1_aligned).1
  rw [hstep] at hc
  change cascadeField geometry 1 (left 0) (right 0) ≠
    initialCoupling geometry (left 0) (right 0) at hc
  intro h
  exact hc (congrArg (fun field : CouplingField 6 => field (left 0) (right 0)) h)

theorem zero_budget_policy : policyAt law (gadgetRoot geometry 0 phase0) = some 0 := by
  change selectUniqueHot geometry (preCoupling (gadgetLaw geometry) (gadgetRoot geometry 0 phase0)) = _
  rw [gadgetRoot_decode]
  exact cascadeSelector_eq_current geometry (by decide) 0

theorem twoSquare_process_boundary_controls :
    0 < (gadgetRates (preCoupling law state0)).rate phase0 phase1 ∧
    (advance law (some 1) state0 phase1).history = state0.history ∧
    advance law (policyAt law state0) state0 state0.phase = state0 ∧
    LocalAligned geometry 0 unsupportedPhase ∧
    (gadgetRates (preCoupling law state0)).rate phase0 unsupportedPhase = 0 ∧
    (advance law (policyAt law state0) state0 unsupportedPhase).history = state0.history ∧
    policyAt law (gadgetRoot geometry 0 phase0) = some 0 ∧
    (∀ phase, advance law (policyAt law (gadgetRoot geometry 0 phase0))
      (gadgetRoot geometry 0 phase0) phase = gadgetRoot geometry 0 phase0) ∧
    (∀ phase, advance law (policyAt law state2) state2 phase = state2) ∧
    frozenNext.history.count = 1 ∧
    preCoupling frozenLaw frozenNext = initialCoupling geometry ∧
    preCoupling frozenLaw frozenNext ≠ preCoupling law state1 := by
  refine ⟨gadgetRate_positive_of_move _ move01, ?_, advance_self _ _ _, unsupported_aligned,
    ?_, ?_, zero_budget_policy, ?_, ?_, ?_, frozen_decode frozenNext, ?_⟩
  · exact history_advance_of_offPolicy law (some 1) state0 phase1 state0_active
      (by decide) (by rw [state0_policy]; decide)
  · exact cyclicGridSparseKuramotoRate_eq_zero_of_forbidden 1 1 _
      (by norm_num) (by norm_num) unsupported_not_move
  · exact history_advance_of_inadmissible law (policyAt law state0) state0 unsupportedPhase
      state0_active (by decide) unsupported_gate_fails
  · intro phase
    exact advance_of_terminal _ _ _ _ (ExactHistory.terminal_budget_zero _)
  · intro phase
    exact advance_of_terminal _ _ _ _ state2_terminal
  · exact count_advance_of_actual frozenLaw (policyAt frozenLaw state0) state0 phase1
      state0_active (by decide) rfl frozen_gate
  · rw [frozen_decode, state1_decode]
    exact Ne.symm actual_first_ne_initial

def ambientState : State := gadgetRoot geometry 2 phase1
def ambientNext : State := advance law (policyAt law ambientState) ambientState ambientAfter

theorem ambient_policy : policyAt law ambientState = some 0 :=
  gadgetPolicy_current geometry (by decide) (gadgetRoot_adapted geometry phase1)
    (by change (0 : ℕ) ≠ 2; decide)

theorem ambient_move : CyclicNearestNeighborMove (dyadicResolution_positive 0) phase1 ambientAfter :=
  ⟨5, by decide, Or.inr (by decide), by decide⟩

theorem ambient_aligned : LocalAligned geometry 0 ambientAfter := by
  intro edge _
  simp [phaseVector, finitePhaseVector, ambientAfter, taskAlignmentNat, taskEven]

theorem ambient_gate : law.admissible (preCoupling law ambientState)
    (policyAt law ambientState) ambientState.phase ambientAfter := by
  rw [ambient_policy]
  exact ⟨ambient_policy, ambient_aligned, ambient_move⟩

theorem ambient_profile : gadgetProfile geometry 0 phase1 = gadgetProfile geometry 0 ambientAfter := by
  have hz : ∀ edge ∈ masks 0, phase1 (left edge) = 0 ∧ phase1 (right edge) = 0 := by decide
  funext v
  change phase1 v.val = 0
  obtain ⟨edge, he, hv⟩ := (mem_support geometry 0 v.val).mp v.property
  rcases hv with hv | hv
  · rw [hv]; exact (hz edge he).1
  · rw [hv]; exact (hz edge he).2

theorem twoSquare_ambient_alignedOutside_control :
    ¬ GadgetSharpGood geometry ambientState ∧
    (5 : Fin 6) ∉ support geometry 0 ∧
    CyclicNearestNeighborMove (dyadicResolution_positive 0) ambientState.phase ambientAfter ∧
    ambientNext.history.count = 1 ∧
    0 < policyRow law ambientState ambientNext ∧
    ¬ GadgetMarked geometry ambientState ambientNext ∧
    gadgetProfile geometry 0 ambientNext.phase = gadgetProfile geometry 0 ambientState.phase := by
  have ht : ¬ ambientState.history.Terminal := by change (0 : ℕ) ≠ 2; decide
  have hp : ambientNext.phase = ambientAfter := advance_phase_of_not_terminal _ _ _ _ ht
  have hprof : gadgetProfile geometry 0 ambientNext.phase = gadgetProfile geometry 0 ambientState.phase := by
    rw [hp]
    exact ambient_profile.symm
  refine ⟨?_, ?_, ambient_move, ?_, ?_, ?_, hprof⟩
  · intro hg
    exact hg.2 ht phase1_aligned
  · have hn : ∀ edge ∈ masks 0, left edge ≠ (5 : Fin 6) ∧ right edge ≠ 5 := by decide
    intro hs
    obtain ⟨edge, he, hv⟩ := (mem_support geometry 0 5).mp hs
    exact hv.elim (Ne.symm (hn edge he).1) (Ne.symm (hn edge he).2)
  · exact count_advance_of_actual law (policyAt law ambientState) ambientState ambientAfter
      ht (by decide) rfl ambient_gate
  · apply policyRow_advance_mass_positive law ambientState ambientAfter ht (by decide)
    exact gadgetRate_positive_of_move _ ambient_move
  · rintro ⟨k, hk, hne⟩
    change policyAt law ambientState = some k at hk
    rw [ambient_policy] at hk
    have heq : k = 0 := (Option.some.inj hk).symm
    subst k
    exact hne hprof.symm

/-- The off-policy control itself has positive normalized controlled-row
mass, while its exact history is unchanged. -/
theorem offPolicy_atom_positive :
    0 < controlledRow law (some 1) state0 (advance law (some 1) state0 phase1) := by
  apply controlledRow_advance_mass_positive law (some 1) state0 phase1
    state0_active (by decide)
  exact gadgetRate_positive_of_move _ move01

/-- One capstone combines the derived finite structural theorem with a fully
active non-star realization and the actual two-step kernel probability.
Sufficient hypotheses are explicit; arbitrary targets and process limits are
not conclusions. The separate named controls retain the failure boundaries. -/
theorem twoSquare_phase50_capstone :
    (∀ (n m e q D : ℕ) (g : ChainGeometry n m e q D), 3 ≤ q →
      (∀ i j, inner ℝ (maskCue g i) (maskCue g j) =
        if i = j then 2 * (q : ℝ) else if i.val + 1 = j.val ∨ j.val + 1 = i.val then 2 else 0) ∧
      (∀ t, t ≤ m → cascadeField g t = scheduledField g t) ∧
      (∀ k : Fin m, selectUniqueHot g (cascadeField g k.val) = some k) ∧
      (∀ (state : GadgetState n m m), GadgetAdapted g state → ∀ phase,
        GadgetAdapted g (advance (gadgetLaw g) (policyAt (gadgetLaw g) state) state phase)) ∧
      (∀ state next : GadgetState n m m, GadgetSharpGood g state →
        0 < policyRow (gadgetLaw g) state next → GadgetSharpGood g next) ∧
      (∀ j : Fin m, |residual g (cascadeField g m) j| < |residual g (initialCoupling g) j|)) ∧
    (∀ k, Function.Injective (cycleVertex k)) ∧
    (∀ k, Function.Injective (cycleEdge k)) ∧
    (∀ k, masks k = Finset.univ.image (cycleEdge k)) ∧
    (∀ k, ¬ ∃ hub : Fin 6, ∀ edge ∈ masks k, left edge = hub ∨ right edge = hub) ∧
    (∀ k i, (left (cycleEdge k i) = cycleVertex k i ∧
        right (cycleEdge k i) = cycleVertex k (i + 1)) ∨
      (right (cycleEdge k i) = cycleVertex k i ∧
        left (cycleEdge k i) = cycleVertex k (i + 1))) ∧
    (∀ edge, 0 < initialCoupling geometry (left edge) (right edge)) ∧
    (∀ k phase, LocalAligned geometry k phase → ∀ edge ∈ masks k,
      maskCLREuler geometry k phase (cascadeField geometry k.val) (left edge) (right edge) ≠
        cascadeField geometry k.val (left edge) (right edge)) ∧
    state1.history.count = 1 ∧ GadgetSharpGood geometry state1 ∧ state2.history.Terminal ∧
    0 < finitePathPMF (policyRow law) state0 2 witnessPath ∧
    selectUniqueHot geometry (ablatedField 2) = none ∧
    ablatedField 3 ≠ maskCLREuler geometry 0 phase1 (initialCoupling geometry) ∧
    ¬ GadgetSharpGood geometry ambientState ∧
    ambientNext.history.count = 1 ∧ ¬ GadgetMarked geometry ambientState ambientNext := by
  refine ⟨?_, geometry_cycles.1, geometry_cycles.2.1, geometry_cycles.2.2.1,
    geometry_cycles.2.2.2.2, geometry_cycles.2.2.2.1,
    initial_edges_positive, actual_selected_edge_changes, state1_count, state1_good,
    state2_terminal, twoSquare_twoStep_kernel_cylinder_positive.2.2.2,
    twoSquare_sharedRung_ablation_halts.2.2.1, twoSquare_cycleEdge_ablation_differs.2,
    twoSquare_ambient_alignedOutside_control.1, twoSquare_ambient_alignedOutside_control.2.2.2.1,
    twoSquare_ambient_alignedOutside_control.2.2.2.2.2.1⟩
  intro n m e q D g hq
  exact ⟨maskCue_gram_of_chainGeometry g, cascadeField_eq_scheduledField g hq,
    cascadeSelector_eq_current g hq, fun _ h => gadgetLaw_replay_closed g hq h,
    fun _ _ hg hp => gadgetLaw_sharpGood_supported_closed g hq hg hp,
    fun j => ((cascade_terminal_retention g hq).2 j).2⟩

def node_twoSquare_phase50_capstone : NodeMeta :=
  { decl := ``twoSquare_phase50_capstone, rung := 0, kind := .proven, root := .unrooted,
    title := "FINITE BOUNDED-DEGREE LOCAL LEARNING: structural CLR cascade, raw-record replay and positive two-step learning on two fully active four-cycles",
    paper := "RSCH-da622ed4f0e74fd717e3 original Phase50; finite sufficient-hypothesis non-star capstone" }

def phase50Scope : String :=
  "Finite q>=3 local reciprocal masks with bounded degree, exact path-shaped edge overlap and exhibited bipartitions. First-owner initialization, Gram coefficients, actual CLR fold displacement, residual-driven selector order, replay and positive-kernel sharp-good closure are derived. The fixed six-site two-square carrier uses all seven physical edges; its two normalized accepted atoms and finite-path probability are positive. Co-calibrated prospective targets are explicit, not arbitrary-target learning. Controls retain shared/private edge ablation, frozen actuator, off-policy and unsupported moves, self/B0/B2 boundaries, translated witnesses and already-aligned ambient outside acceptance. No all-topology or logical-minimality theorem, a.s. completion, infinite-volume process, physical entropy/export/efficiency result, runtime or architecture/integration/rung credit is asserted."

end
end TwoSquareLocalLearning
end Foundation.Rung0
