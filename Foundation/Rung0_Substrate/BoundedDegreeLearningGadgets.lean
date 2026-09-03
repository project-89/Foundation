/-
Original Phase50: simple reciprocal local masks. Structural hypotheses are
edge incidence, finite size/degree and local bipartitions, never a supplied
Gram matrix, selector trace, or successful update. No destination oracle.
-/
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocal

namespace Foundation.Rung0
namespace BoundedDegreeLearningGadgets

open InnerProductSpace CLRCouplingFieldDynamics
open SizeParametricStarChainCLRWitness
open SizeParametricStarChainJointAdaptiveProcess
open FinitePhaseGridGeneratorConsistency FiniteNoisyOscillatorThermodynamics
open DyadicKuramotoGeneratorDynkinBinding
open Classical

noncomputable section

/-- A bounded family of simple local masks with path-shaped EDGE overlap.
No dynamical success statement is part of this structure. -/
structure ChainGeometry (n m e q D : ℕ) where
  left : Fin e → Fin n
  right : Fin e → Fin n
  edge_lt : ∀ edge, left edge < right edge
  edge_injective : Function.Injective (fun edge => (left edge, right edge))
  mask : Fin m → Finset (Fin e)
  mask_card : ∀ k, (mask k).card = q
  overlap : ∀ i j, i ≠ j →
    (mask i ∩ mask j).card =
      if i.val + 1 = j.val ∨ j.val + 1 = i.val then 1 else 0
  covers : ∀ edge, ∃ k, edge ∈ mask k
  degree_bound : ∀ vertex,
    (Finset.univ.filter (fun edge => left edge = vertex ∨ right edge = vertex)).card ≤ D
  color : Fin m → Fin n → Bool
  color_proper : ∀ k edge, edge ∈ mask k → color k (left edge) ≠ color k (right edge)

variable {n m e q D : ℕ}

abbrev GadgetPhase (n : ℕ) := Fin n → Phase
abbrev FieldVector (n : ℕ) := EuclideanSpace ℝ (Fin n × Fin n)

def edgeCue (g : ChainGeometry n m e q D) (edge : Fin e) : FieldVector n :=
  reciprocalBondCue (g.left edge) (g.right edge)

def maskCue (g : ChainGeometry n m e q D) (k : Fin m) : FieldVector n :=
  ∑ edge ∈ g.mask k, edgeCue g edge

def support (g : ChainGeometry n m e q D) (k : Fin m) : Finset (Fin n) :=
  (g.mask k).biUnion (fun edge => {g.left edge, g.right edge})

theorem mem_support (g : ChainGeometry n m e q D) (k : Fin m) (vertex : Fin n) :
    vertex ∈ support g k ↔
      ∃ edge ∈ g.mask k, vertex = g.left edge ∨ vertex = g.right edge := by
  simp [support, eq_comm]

theorem support_card_le (g : ChainGeometry n m e q D) (k : Fin m) :
    (support g k).card ≤ 2 * q := by
  calc
    (support g k).card ≤ ∑ edge ∈ g.mask k, ({g.left edge, g.right edge} : Finset _).card :=
      Finset.card_biUnion_le
    _ ≤ ∑ _edge ∈ g.mask k, 2 := by
      apply Finset.sum_le_sum
      intro edge _
      exact Finset.card_le_two
    _ = 2 * q := by simp [g.mask_card, Nat.mul_comm]

theorem edgeCue_inner (g : ChainGeometry n m e q D) (edge other : Fin e) :
    inner ℝ (edgeCue g edge) (edgeCue g other) = if edge = other then 2 else 0 := by
  have hdirect : (g.left edge = g.left other ∧ g.right edge = g.right other) ↔
      edge = other := by
    constructor
    · intro h
      exact g.edge_injective (Prod.ext h.1 h.2)
    · rintro rfl
      exact ⟨rfl, rfl⟩
  have hreverse : ¬ (g.left edge = g.right other ∧ g.right edge = g.left other) := by
    rintro ⟨hl, hr⟩
    have h1 := g.edge_lt edge
    have h2 := g.edge_lt other
    rw [hl, hr] at h1
    exact (lt_asymm h1 h2)
  have hraw : inner ℝ (edgeCue g edge) (edgeCue g other) =
      (if g.left edge = g.left other ∧ g.right edge = g.right other then 2 else 0) +
        (if g.left edge = g.right other ∧ g.right edge = g.left other then 2 else 0) := by
    unfold edgeCue reciprocalBondCue
    simp only [inner_add_left, inner_add_right, EuclideanSpace.inner_single_left,
      PiLp.single_apply, map_one, one_mul]
    by_cases h1 : g.left edge = g.left other <;>
      by_cases h2 : g.right edge = g.right other <;>
        by_cases h3 : g.left edge = g.right other <;>
          by_cases h4 : g.right edge = g.left other <;> simp_all <;> norm_num
  simpa [hreverse, hdirect] using hraw

theorem maskCue_inner_eq_card (g : ChainGeometry n m e q D) (i j : Fin m) :
    inner ℝ (maskCue g i) (maskCue g j) = 2 * ((g.mask i ∩ g.mask j).card : ℝ) := by
  simp only [maskCue, sum_inner, inner_sum, edgeCue_inner]
  simp only [Finset.sum_ite_eq']
  rw [← Finset.sum_filter]
  simp [Finset.filter_mem_eq_inter, Finset.inter_comm, mul_comm]

/-- Gram values are a theorem of simple-edge incidence, not an input. -/
theorem maskCue_gram_of_chainGeometry (g : ChainGeometry n m e q D) (i j : Fin m) :
    inner ℝ (maskCue g i) (maskCue g j) =
      if i = j then 2 * (q : ℝ)
      else if i.val + 1 = j.val ∨ j.val + 1 = i.val then 2 else 0 := by
  rw [maskCue_inner_eq_card]
  by_cases hij : i = j
  · subst j
    simp [g.mask_card]
  · rw [g.overlap i j hij]
    by_cases hn : i.val + 1 = j.val ∨ j.val + 1 = i.val <;> simp [hij, hn]

def phaseVector (phase : GadgetPhase n) : EuclideanSpace ℝ (Fin n) :=
  finitePhaseVector (cyclicPhaseValue (dyadicResolution 0)) phase

def LocalAligned (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) : Prop :=
  ∀ edge ∈ g.mask k,
    Real.cos (phaseVector phase (g.left edge) - phaseVector phase (g.right edge)) =
      taskAlignmentNat k.val

/-- Bipartitions witness nonempty local alignment sets, not a destination
consulted by the rate law, policy, gate or actuator. -/
theorem localAligned_nonempty (g : ChainGeometry n m e q D) (k : Fin m) :
    ∃ phase : GadgetPhase n, LocalAligned g k phase := by
  by_cases hk : taskEven k.val
  · refine ⟨fun _ => phaseZero, ?_⟩
    intro edge _
    simp [phaseVector, finitePhaseVector, taskAlignmentNat, hk]
  · refine ⟨fun vertex => if g.color k vertex then phaseQuarter else phaseZero, ?_⟩
    intro edge he
    have hc := g.color_proper k edge he
    cases hl : g.color k (g.left edge) <;> cases hr : g.color k (g.right edge)
    all_goals simp_all [phaseVector, finitePhaseVector, taskAlignmentNat,
      phaseZero, phaseQuarter, cyclicPhaseValue, dyadicResolution]
    all_goals rw [show 2 * Real.pi / 4 = Real.pi / 2 by ring, Real.cos_pi_div_two]

/-- An odd-cycle exclusion of the sufficient bipartite hypothesis. -/
theorem quarterTriangle_not_zeroAligned (x y z : Phase) :
    ¬ (Real.cos (cyclicPhaseValue (dyadicResolution 0) x -
          cyclicPhaseValue (dyadicResolution 0) y) = 0 ∧
      Real.cos (cyclicPhaseValue (dyadicResolution 0) y -
          cyclicPhaseValue (dyadicResolution 0) z) = 0 ∧
      Real.cos (cyclicPhaseValue (dyadicResolution 0) z -
          cyclicPhaseValue (dyadicResolution 0) x) = 0) := by
  rintro ⟨hxy, hyz, hzx⟩
  have hn : ∀ a b c : Phase,
      ¬ (phaseAlphabetGraph.Adj a b ∧ phaseAlphabetGraph.Adj b c ∧
        phaseAlphabetGraph.Adj c a) := by decide
  exact hn x y z ⟨phaseAlphabet_adj_of_cos_eq_zero hxy,
    phaseAlphabet_adj_of_cos_eq_zero hyz, phaseAlphabet_adj_of_cos_eq_zero hzx⟩

theorem edge_not_matching (g : ChainGeometry n m e q D) {edge other : Fin e}
    (hne : other ≠ edge) :
    ¬ ((g.left other = g.left edge ∧ g.right other = g.right edge) ∨
      (g.left other = g.right edge ∧ g.right other = g.left edge)) := by
  rintro (h | h)
  · exact hne (g.edge_injective (Prod.ext h.1 h.2))
  · have ho := g.edge_lt other
    rw [h.1, h.2] at ho
    exact lt_asymm ho (g.edge_lt edge)

/-- Literal left fold of the old scalar reciprocal CLR Euler operator. -/
def foldCLREuler (g : ChainGeometry n m e q D) (phase : GadgetPhase n)
    (field : CouplingField n) (edges : List (Fin e)) : CouplingField n :=
  edges.foldl (fun current edge => selectedReciprocalCLREuler 1 cycleRadius 1
    (phaseVector phase) current (g.left edge) (g.right edge)) field

def maskCLREuler (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (field : CouplingField n) : CouplingField n :=
  foldCLREuler g phase field (g.mask k).toList

/-- Comparison operator with the observed local cosines reduced by their
gate equations. It is not a phase table or a replacement-by-schedule update. -/
def alignedFoldCLREuler (g : ChainGeometry n m e q D) (k : Fin m)
    (field : CouplingField n) (edges : List (Fin e)) : CouplingField n :=
  edges.foldl (fun current edge => setReciprocalBond current (g.left edge) (g.right edge)
    (current (g.left edge) (g.right edge) +
      clrDrift 1 cycleRadius (taskAlignmentNat k.val)
        (current (g.left edge) (g.right edge)))) field

def alignedMaskCLREuler (g : ChainGeometry n m e q D) (k : Fin m)
    (field : CouplingField n) : CouplingField n :=
  alignedFoldCLREuler g k field (g.mask k).toList

theorem foldCLREuler_aligned (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (edges : List (Fin e))
    (haligned : ∀ edge ∈ edges,
      Real.cos (phaseVector phase (g.left edge) - phaseVector phase (g.right edge)) =
        taskAlignmentNat k.val) (field : CouplingField n) :
    foldCLREuler g phase field edges = alignedFoldCLREuler g k field edges := by
  induction edges generalizing field with
  | nil => rfl
  | cons edge tail ih =>
    have hh := haligned edge (by simp)
    change foldCLREuler g phase
      (selectedReciprocalCLREuler 1 cycleRadius 1 (phaseVector phase) field
        (g.left edge) (g.right edge)) tail =
      alignedFoldCLREuler g k
        (setReciprocalBond field (g.left edge) (g.right edge)
          (field (g.left edge) (g.right edge) + clrDrift 1 cycleRadius
            (taskAlignmentNat k.val) (field (g.left edge) (g.right edge)))) tail
    have hhead : selectedReciprocalCLREuler 1 cycleRadius 1 (phaseVector phase) field
        (g.left edge) (g.right edge) =
      setReciprocalBond field (g.left edge) (g.right edge)
        (field (g.left edge) (g.right edge) + clrDrift 1 cycleRadius
          (taskAlignmentNat k.val) (field (g.left edge) (g.right edge))) := by
      simp only [selectedReciprocalCLREuler, hh, one_mul]
    rw [hhead]
    exact ih (fun other ho => haligned other (by simp [ho])) _

theorem maskCLREuler_localAligned_eq (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (field : CouplingField n)
    (haligned : LocalAligned g k phase) :
    maskCLREuler g k phase field = alignedMaskCLREuler g k field :=
  foldCLREuler_aligned g k phase _ (by simpa [LocalAligned] using haligned) field

/-- Off-mask coordinates are untouched for arbitrary fields and phases. -/
theorem foldCLREuler_offEdge (g : ChainGeometry n m e q D) (phase : GadgetPhase n)
    (edges : List (Fin e)) (x y : Fin n)
    (hout : ∀ edge ∈ edges,
      ¬ ((x = g.left edge ∧ y = g.right edge) ∨
        (x = g.right edge ∧ y = g.left edge))) (field : CouplingField n) :
    foldCLREuler g phase field edges x y = field x y := by
  induction edges generalizing field with
  | nil => rfl
  | cons edge tail ih =>
    change foldCLREuler g phase
      (selectedReciprocalCLREuler 1 cycleRadius 1 (phaseVector phase) field
        (g.left edge) (g.right edge)) tail x y = _
    rw [ih (fun other ho => hout other (by simp [ho]))]
    exact setReciprocalBond_of_other _ _ (hout edge (by simp))

theorem foldCLREuler_displacement (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (edges : List (Fin e)) (hnodup : edges.Nodup)
    (field : CouplingField n) (hsym : ∀ x y, field x y = field y x)
    (hready : ∀ edge ∈ edges, field (g.left edge) (g.right edge) = taskBaseNat k.val)
    (haligned : ∀ edge ∈ edges,
      Real.cos (phaseVector phase (g.left edge) - phaseVector phase (g.right edge)) =
        taskAlignmentNat k.val) :
    couplingVec (foldCLREuler g phase field edges) =
      couplingVec field + (taskSignNat k.val * d) • (edges.map (edgeCue g)).sum := by
  induction edges generalizing field with
  | nil => simp [foldCLREuler]
  | cons edge tail ih =>
    have hbase := hready edge (by simp)
    have hphase := haligned edge (by simp)
    have ht : selectedReciprocalCLREuler 1 cycleRadius 1 (phaseVector phase) field
        (g.left edge) (g.right edge) =
      setReciprocalBond field (g.left edge) (g.right edge) (taskBaseNat (k.val + 1)) := by
      unfold selectedReciprocalCLREuler
      rw [hbase, hphase, one_mul, taskBaseNat_euler_exact]
    have htailReady : ∀ other ∈ tail,
        setReciprocalBond field (g.left edge) (g.right edge) (taskBaseNat (k.val + 1))
          (g.left other) (g.right other) = taskBaseNat k.val := by
      intro other ho
      have hne : other ≠ edge := by
        intro he
        subst other
        exact (List.nodup_cons.mp hnodup).1 ho
      rw [setReciprocalBond_of_other _ _ (edge_not_matching g hne)]
      exact hready other (by simp [ho])
    change couplingVec (foldCLREuler g phase
      (selectedReciprocalCLREuler 1 cycleRadius 1 (phaseVector phase) field
        (g.left edge) (g.right edge)) tail) = _
    rw [ht, ih (List.nodup_cons.mp hnodup).2 _
      (setReciprocalBond_symmetric_of_symmetric field _ _ _ hsym) htailReady
      (fun other ho => haligned other (by simp [ho])),
      couplingVec_setReciprocalBond_eq_add_smul field (g.edge_lt edge).ne hsym,
      hbase, taskBaseNat_succ, List.map_cons, List.sum_cons]
    simp only [edgeCue]
    module

/-- Whole actual-field identity from observed phase evidence and scalar
ready levels. The output vector equality is a conclusion, never an input. -/
theorem maskCLREuler_selected_displacement (g : ChainGeometry n m e q D) (k : Fin m)
    (phase : GadgetPhase n) (field : CouplingField n)
    (hsym : ∀ x y, field x y = field y x)
    (hready : ∀ edge ∈ g.mask k, field (g.left edge) (g.right edge) = taskBaseNat k.val)
    (haligned : LocalAligned g k phase) :
    couplingVec (maskCLREuler g k phase field) =
      couplingVec field + (taskSignNat k.val * d) • maskCue g k := by
  have h := foldCLREuler_displacement g k phase (g.mask k).toList
    (Finset.nodup_toList _) field hsym (by simpa using hready)
      (by simpa [LocalAligned] using haligned)
  simpa only [← List.sum_toFinset _ (Finset.nodup_toList _), Finset.toList_toFinset,
    maskCLREuler, maskCue] using h

end
end BoundedDegreeLearningGadgets
end Foundation.Rung0
