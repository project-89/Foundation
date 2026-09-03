/-
Original Phase50: raw-record replay and genuinely supported local ownership.
The primitive law has no budget, stage, destination table or scheduled phase.
Generic sharp-good statements use record budget equal to the finite task count.
-/
import Foundation.Rung0_Substrate.BoundedDegreeLearningGadgetCascade

namespace Foundation.Rung0
namespace BoundedDegreeLearningGadgets

open CLRCouplingFieldDynamics SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess FinitePhaseGridGeneratorConsistency
open FiniteNoisyOscillatorThermodynamics DyadicKuramotoGeneratorDynkinBinding
open SparseNoisyOscillatorThermodynamics
open FiniteOscillatorFluctuationTheorem
open Classical

noncomputable section
variable {n m e q D : ℕ}

abbrev GadgetAction (m : ℕ) := Option (Fin m)
abbrev GadgetState (n m budget : ℕ) := JointState (GadgetPhase n) (GadgetAction m) budget

def gadgetActuator (g : ChainGeometry n m e q D) (field : CouplingField n)
    (action : GadgetAction m) (_before after : GadgetPhase n) : CouplingField n :=
  match action with
  | none => field
  | some k => maskCLREuler g k after field

def gadgetRates (field : CouplingField n) : ReversibleSparseMarkovRates (GadgetPhase n) :=
  cyclicGridSparseKuramotoRates 1 1 field (by norm_num) (by norm_num)

def gadgetAdmissible (g : ChainGeometry n m e q D) (field : CouplingField n)
    (action : GadgetAction m) (before after : GadgetPhase n) : Prop :=
  match action with
  | none => False
  | some k => selectUniqueHot g field = some k ∧ LocalAligned g k after ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 0) before after

def gadgetLaw (g : ChainGeometry n m e q D) :
    Law (Phase := GadgetPhase n) (Action := GadgetAction m) (Coupling := CouplingField n) where
  initialCoupling := initialCoupling g
  actuator := gadgetActuator g
  phaseRates := gadgetRates
  policy := fun field _ => selectUniqueHot g field
  admissible := gadgetAdmissible g

def gadgetRoot (g : ChainGeometry n m e q D) (budget : ℕ) (phase : GadgetPhase n) :
    GadgetState n m budget := ⟨ExactHistory.root, phase⟩

@[simp] theorem gadgetRoot_count (g : ChainGeometry n m e q D) (budget : ℕ)
    (phase : GadgetPhase n) : (gadgetRoot g budget phase).history.count = 0 := rfl

@[simp] theorem gadgetRoot_decode (g : ChainGeometry n m e q D) (budget : ℕ)
    (phase : GadgetPhase n) : preCoupling (gadgetLaw g) (gadgetRoot g budget phase) =
      initialCoupling g := ExactHistory.decodeCoupling_root _ _

def GadgetAdapted (g : ChainGeometry n m e q D) (state : GadgetState n m m) : Prop :=
  preCoupling (gadgetLaw g) state = cascadeField g state.history.count

def currentTask (state : GadgetState n m m) (hactive : ¬ state.history.Terminal) : Fin m :=
  ⟨state.history.count, ExactHistory.count_lt_budget_of_not_terminal state.history hactive⟩

def GadgetSharpGood (g : ChainGeometry n m e q D) (state : GadgetState n m m) : Prop :=
  GadgetAdapted g state ∧ ∀ hactive : ¬ state.history.Terminal,
    ¬ LocalAligned g (currentTask state hactive) state.phase

theorem gadgetRoot_adapted (g : ChainGeometry n m e q D) (phase : GadgetPhase n) :
    GadgetAdapted g (gadgetRoot g m phase) := by
  unfold GadgetAdapted
  rw [gadgetRoot_decode, gadgetRoot_count]
  rfl

theorem gadgetRoot_sharpGood (g : ChainGeometry n m e q D) (phase : GadgetPhase n)
    (hphase : ∀ k : Fin m, k.val = 0 → ¬ LocalAligned g k phase) :
    GadgetSharpGood g (gadgetRoot g m phase) := by
  refine ⟨gadgetRoot_adapted g phase, ?_⟩
  intro hactive
  exact hphase (currentTask (gadgetRoot g m phase) hactive) rfl

theorem gadgetRoot_sharpGood_empty (g : ChainGeometry n 0 e q D) (phase : GadgetPhase n) :
    GadgetSharpGood g (gadgetRoot g 0 phase) := by
  apply gadgetRoot_sharpGood
  intro k
  exact Fin.elim0 k

theorem gadgetPolicy_current (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state : GadgetState n m m} (hadapted : GadgetAdapted g state)
    (hactive : ¬ state.history.Terminal) :
    policyAt (gadgetLaw g) state = some (currentTask state hactive) := by
  change selectUniqueHot g (preCoupling (gadgetLaw g) state) = _
  rw [hadapted]
  exact cascadeSelector_eq_current g hq (currentTask state hactive)

/-- Every proposed phase is replay-compatible; only actual accepted records
apply the observed-phase actuator. This does not assert sharp-good closure for
unsupported ambient proposals. -/
theorem gadgetLaw_replay_closed (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state : GadgetState n m m} (hadapted : GadgetAdapted g state)
    (nextPhase : GadgetPhase n) :
    GadgetAdapted g (advance (gadgetLaw g) (policyAt (gadgetLaw g) state) state nextPhase) := by
  by_cases ht : state.history.Terminal
  · rw [advance_of_terminal _ _ _ _ ht]; exact hadapted
  by_cases hs : nextPhase = state.phase
  · subst nextPhase; rw [advance_self]; exact hadapted
  let k := currentTask state ht
  have hp : policyAt (gadgetLaw g) state = some k := gadgetPolicy_current g hq hadapted ht
  by_cases ha : (gadgetLaw g).admissible (preCoupling (gadgetLaw g) state)
      (policyAt (gadgetLaw g) state) state.phase nextPhase
  · have haligned : LocalAligned g k nextPhase := by rw [hp] at ha; exact ha.2.1
    unfold GadgetAdapted
    rw [preCoupling_advance_of_actual _ _ _ _ ht hs rfl ha,
      count_advance_of_actual _ _ _ _ ht hs rfl ha, hp]
    change maskCLREuler g k nextPhase (preCoupling (gadgetLaw g) state) = _
    rw [hadapted]
    exact (cascadeField_selected_delta g hq k nextPhase haligned).1
  · rw [advance_of_inadmissible _ _ _ _ ht hs ha]
    exact hadapted

theorem localAligned_not_successor (g : ChainGeometry n m e q D) (k j : Fin m)
    (hkj : k.val + 1 = j.val) (phase : GadgetPhase n) (hk : LocalAligned g k phase) :
    ¬ LocalAligned g j phase := by
  have hne : k ≠ j := by intro h; have := congrArg Fin.val h; omega
  have hc : (g.mask k ∩ g.mask j).card = 1 := by
    rw [g.overlap k j hne]; simp [hkj]
  obtain ⟨edge, he⟩ := Finset.card_pos.mp (by omega : 0 < (g.mask k ∩ g.mask j).card)
  intro hj
  have hx := hk edge (Finset.mem_inter.mp he).1
  have hy := hj edge (Finset.mem_inter.mp he).2
  have heq : taskAlignmentNat k.val = taskAlignmentNat (k.val + 1) := by
    rw [hkj]; exact hx.symm.trans hy
  by_cases heven : taskEven k.val
  · have hodd : ¬ taskEven (k.val + 1) := by
      intro hs
      exact (taskEven_succ_iff k.val).mp hs heven
    simp [taskAlignmentNat, heven, hodd] at heq
  · have heven' : taskEven (k.val + 1) := (taskEven_succ_iff k.val).mpr heven
    simp [taskAlignmentNat, heven, heven'] at heq

theorem gadgetSharpGood_advance_move (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state : GadgetState n m m} (hgood : GadgetSharpGood g state)
    {nextPhase : GadgetPhase n}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase nextPhase) :
    GadgetSharpGood g (advance (gadgetLaw g) (policyAt (gadgetLaw g) state) state nextPhase) := by
  by_cases ht : state.history.Terminal
  · rw [advance_of_terminal _ _ _ _ ht]; exact hgood
  let k := currentTask state ht
  have hp : policyAt (gadgetLaw g) state = some k := gadgetPolicy_current g hq hgood.1 ht
  have hs : nextPhase ≠ state.phase := (Classical.choose_spec hmove).1.symm
  refine ⟨gadgetLaw_replay_closed g hq hgood.1 nextPhase, ?_⟩
  intro hnextActive
  by_cases ha : (gadgetLaw g).admissible (preCoupling (gadgetLaw g) state)
      (policyAt (gadgetLaw g) state) state.phase nextPhase
  · have hc := count_advance_of_actual (gadgetLaw g) (policyAt (gadgetLaw g) state)
      state nextPhase ht hs rfl ha
    have halign : LocalAligned g k nextPhase := by rw [hp] at ha; exact ha.2.1
    rw [advance_phase_of_not_terminal _ _ _ _ ht]
    apply localAligned_not_successor g k _ _ nextPhase halign
    change state.history.count + 1 = _
    exact hc.symm
  · have hh := history_advance_of_inadmissible (gadgetLaw g)
      (policyAt (gadgetLaw g) state) state nextPhase ht hs ha
    have hk : currentTask (advance (gadgetLaw g) (policyAt (gadgetLaw g) state)
        state nextPhase) hnextActive = k := by
      apply Fin.ext
      change (advance (gadgetLaw g) (policyAt (gadgetLaw g) state)
        state nextPhase).history.count = state.history.count
      rw [hh]
    rw [hk, advance_phase_of_not_terminal _ _ _ _ ht]
    intro haligned
    apply ha
    rw [hp]
    exact ⟨hp, haligned, hmove⟩

theorem gadgetRate_positive_of_move (field : CouplingField n)
    {before after : GadgetPhase n}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) before after) :
    0 < (gadgetRates field).rate before after := by
  rw [gadgetRates, cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1 field
    (by norm_num) (by norm_num) hmove]
  exact thermalEdgeRate_positive 1 1 (cyclicPhaseMesh (dyadicResolution 0))
    (finiteKuramotoEnergy field (cyclicPhaseValue (dyadicResolution 0))) before after
    (by norm_num) (by norm_num) (cyclicPhaseMesh_positive (dyadicResolution_positive 0))

theorem gadget_policyRow_positive_inverse (g : ChainGeometry n m e q D)
    {budget : ℕ} {state next : GadgetState n m budget}
    (ht : ¬ state.history.Terminal) (hpos : 0 < policyRow (gadgetLaw g) state next) :
    ∃ phase, (phase = state.phase ∨
      CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase phase) ∧
      advance (gadgetLaw g) (policyAt (gadgetLaw g) state) state phase = next := by
  rw [policyRow_eq_phaseRow_map_of_not_terminal _ _ ht] at hpos
  have hs := (PMF.apply_pos_iff _ _).mp hpos
  rw [PMF.support_map] at hs
  obtain ⟨phase, hphase, rfl⟩ := hs
  refine ⟨phase, ?_, rfl⟩
  by_cases heq : phase = state.phase
  · exact Or.inl heq
  right
  by_contra hnot
  have hz : ((gadgetLaw g).phaseRates (preCoupling (gadgetLaw g) state)).rate state.phase phase = 0 :=
    cyclicGridSparseKuramotoRate_eq_zero_of_forbidden 1 1 _
      (by norm_num) (by norm_num) hnot
  have hpp := (PMF.apply_pos_iff _ _).mpr hphase
  rw [phaseRow_apply_of_ne _ _ _ (Ne.symm heq), hz] at hpp
  simp at hpp

/-- Closure is tied to positive atoms of the actual normalized joint kernel,
not merely to a hand-selected proposal list. -/
theorem gadgetLaw_sharpGood_supported_closed (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state next : GadgetState n m m} (hgood : GadgetSharpGood g state)
    (hpos : 0 < policyRow (gadgetLaw g) state next) : GadgetSharpGood g next := by
  by_cases ht : state.history.Terminal
  · rw [eq_of_policyRow_pos_of_terminal _ _ _ ht hpos]; exact hgood
  obtain ⟨phase, hphase, rfl⟩ := gadget_policyRow_positive_inverse g ht hpos
  rcases hphase with hself | hmove
  · rw [hself, advance_self]; exact hgood
  · exact gadgetSharpGood_advance_move g hq hgood hmove

def gadgetProfile (g : ChainGeometry n m e q D) (k : Fin m) (phase : GadgetPhase n) :
    {v : Fin n // v ∈ support g k} → SizeParametricStarChainJointAdaptiveProcess.Phase :=
  fun v => phase v.val

theorem localAligned_of_profile_eq (g : ChainGeometry n m e q D) (k : Fin m)
    {before after : GadgetPhase n} (hprofile : gadgetProfile g k before = gadgetProfile g k after)
    (haligned : LocalAligned g k after) : LocalAligned g k before := by
  intro edge he
  have hl : before (g.left edge) = after (g.left edge) :=
    congrFun hprofile ⟨g.left edge, (mem_support g k _).mpr ⟨edge, he, Or.inl rfl⟩⟩
  have hr : before (g.right edge) = after (g.right edge) :=
    congrFun hprofile ⟨g.right edge, (mem_support g k _).mpr ⟨edge, he, Or.inr rfl⟩⟩
  change Real.cos (_ - _) = _
  simpa only [phaseVector, finitePhaseVector, hl, hr] using haligned edge he

def GadgetMarked (g : ChainGeometry n m e q D) (state next : GadgetState n m m) : Prop :=
  ∃ k, policyAt (gadgetLaw g) state = some k ∧
    gadgetProfile g k state.phase ≠ gadgetProfile g k next.phase

theorem gadget_admissible_advance_marked (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state : GadgetState n m m} (hgood : GadgetSharpGood g state)
    (ht : ¬ state.history.Terminal) (phase : GadgetPhase n)
    (ha : (gadgetLaw g).admissible (preCoupling (gadgetLaw g) state)
      (policyAt (gadgetLaw g) state) state.phase phase) :
    GadgetMarked g state (advance (gadgetLaw g) (policyAt (gadgetLaw g) state) state phase) := by
  let k := currentTask state ht
  have hp : policyAt (gadgetLaw g) state = some k := gadgetPolicy_current g hq hgood.1 ht
  have halign : LocalAligned g k phase := by rw [hp] at ha; exact ha.2.1
  refine ⟨k, hp, ?_⟩
  rw [advance_phase_of_not_terminal _ _ _ _ ht]
  intro heq
  exact hgood.2 ht (localAligned_of_profile_eq g k heq halign)

theorem gadgetLaw_unmarked_supported_inert (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state next : GadgetState n m m} (hgood : GadgetSharpGood g state)
    (hpos : 0 < policyRow (gadgetLaw g) state next) (hunmarked : ¬ GadgetMarked g state next) :
    next.history = state.history ∧ ∀ k, policyAt (gadgetLaw g) state = some k →
      gadgetProfile g k next.phase = gadgetProfile g k state.phase := by
  have hprofiles : ∀ k, policyAt (gadgetLaw g) state = some k →
      gadgetProfile g k next.phase = gadgetProfile g k state.phase := by
    intro k hk
    by_contra hne
    exact hunmarked ⟨k, hk, Ne.symm hne⟩
  refine ⟨?_, hprofiles⟩
  by_cases ht : state.history.Terminal
  · rw [eq_of_policyRow_pos_of_terminal _ _ _ ht hpos]
  obtain ⟨phase, hphase, rfl⟩ := gadget_policyRow_positive_inverse g ht hpos
  by_cases hs : phase = state.phase
  · rw [hs, advance_self]
  by_cases ha : (gadgetLaw g).admissible (preCoupling (gadgetLaw g) state)
      (policyAt (gadgetLaw g) state) state.phase phase
  · exact (hunmarked (gadget_admissible_advance_marked g hq hgood ht phase ha)).elim
  · exact history_advance_of_inadmissible _ _ _ _ ht hs ha

/-- Actual positive joint-kernel atoms with a changed raw history must be
marked in the current selected local phase profile. -/
theorem gadgetLaw_acceptedWrite_marked (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {state next : GadgetState n m m} (hgood : GadgetSharpGood g state)
    (hpos : 0 < policyRow (gadgetLaw g) state next) (hwrite : next.history ≠ state.history) :
    GadgetMarked g state next := by
  by_contra hnot
  exact hwrite (gadgetLaw_unmarked_supported_inert g hq hgood hpos hnot).1

/-- An outside-support coordinate update preserves the entire selected phase
profile. Inside-support unsuccessful moves are deliberately not called inert. -/
theorem gadgetProfile_update_outside (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (site : Fin n) (letter : SizeParametricStarChainJointAdaptiveProcess.Phase)
    (houtside : site ∉ support g k) :
    gadgetProfile g k (Function.update phase site letter) = gadgetProfile g k phase := by
  funext vertex
  apply Function.update_of_ne
  intro heq
  exact houtside (heq ▸ vertex.property)

theorem gadgetSharpGood_finitePath (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    {steps : ℕ} (path : FinitePath (GadgetState n m m) steps)
    (hroot : GadgetSharpGood g (path 0))
    (hsupport : ∀ i : Fin steps, 0 < policyRow (gadgetLaw g) (path i.castSucc) (path i.succ)) :
    ∀ i, GadgetSharpGood g (path i) := by
  intro i
  induction i using Fin.induction with
  | zero => exact hroot
  | succ i ih => exact gadgetLaw_sharpGood_supported_closed g hq ih (hsupport i)

/-- Finite supported paths inherit the sharp invariant; the preceding theorem
supplies the actual-kernel one-step binding used at each edge. -/
theorem gadgetSharpGood_path (g : ChainGeometry n m e q D) (hq : 3 ≤ q)
    (path : ℕ → GadgetState n m m) (hroot : GadgetSharpGood g (path 0))
    (hsupport : ∀ t, 0 < policyRow (gadgetLaw g) (path t) (path (t + 1))) :
    ∀ t, GadgetSharpGood g (path t) := by
  intro t
  induction t with
  | zero => exact hroot
  | succ t ih => exact gadgetLaw_sharpGood_supported_closed g hq ih (hsupport t)

end
end BoundedDegreeLearningGadgets
end Foundation.Rung0
