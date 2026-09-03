/-
Phase51 authoring: exact square prefixes and local physical coordinates.
The pre-proof contract is immutable; no completed infinite-process claim is
made by this partial source. Existing Phase50 dynamics are imported unchanged.
-/
import Foundation.Rung0_Substrate.TwoSquareLocalLearning
import Foundation.Rung0_Substrate.SizeParametricStarChainJointAdaptiveProcessLocalDirectJump
import Mathlib.MeasureTheory.Constructions.BorelSpace.Basic

namespace Foundation.Rung0
namespace SquareChainLocalLearning

open BoundedDegreeLearningGadgets CLRCouplingFieldDynamics
open SizeParametricStarChainCLRWitness
open FiniteRecordBudgetAdaptiveProcess FinitePhaseGridGeneratorConsistency
open FiniteNoisyOscillatorThermodynamics
open Classical

noncomputable section

def leftNat (edge : ℕ) : ℕ :=
  2 * (edge / 3) + if edge % 3 = 2 then 1 else 0

def rightNat (edge : ℕ) : ℕ :=
  if edge % 3 = 0 then 2 * (edge / 3) + 1
  else 2 * (edge / 3) + 2 + if edge % 3 = 2 then 1 else 0

theorem leftNat_lt_rightNat (edge : ℕ) : leftNat edge < rightNat edge := by
  unfold leftNat rightNat
  split_ifs <;> omega

theorem leftNat_lt {m edge : ℕ} (he : edge < 3 * m + 1) :
    leftNat edge < 2 * m + 2 := by
  unfold leftNat
  have := Nat.mod_add_div edge 3
  have := Nat.mod_lt edge (by omega : 0 < 3)
  split_ifs <;> omega

theorem rightNat_lt {m edge : ℕ} (he : edge < 3 * m + 1) :
    rightNat edge < 2 * m + 2 := by
  unfold rightNat
  have := Nat.mod_add_div edge 3
  have := Nat.mod_lt edge (by omega : 0 < 3)
  split_ifs <;> omega

theorem endpoints_injective : Function.Injective (fun edge => (leftNat edge, rightNat edge)) := by
  intro e f h
  have hl := congrArg Prod.fst h
  have hr := congrArg Prod.snd h
  have he := Nat.mod_add_div e 3
  have hf := Nat.mod_add_div f 3
  have he' := Nat.mod_lt e (by omega : 0 < 3)
  have hf' := Nat.mod_lt f (by omega : 0 < 3)
  dsimp [leftNat, rightNat] at hl hr
  split_ifs at hl hr <;> omega

def finiteLeft {m : ℕ} (edge : Fin (3 * m + 1)) : Fin (2 * m + 2) :=
  ⟨leftNat edge.val, leftNat_lt edge.isLt⟩

def finiteRight {m : ℕ} (edge : Fin (3 * m + 1)) : Fin (2 * m + 2) :=
  ⟨rightNat edge.val, rightNat_lt edge.isLt⟩

def maskEdge {m : ℕ} (k : Fin m) (role : Fin 4) : Fin (3 * m + 1) :=
  ⟨3 * k.val + role.val, by omega⟩

def finiteMask {m : ℕ} (k : Fin m) : Finset (Fin (3 * m + 1)) :=
  Finset.univ.image (maskEdge k)

theorem maskEdge_injective {m : ℕ} (k : Fin m) : Function.Injective (maskEdge k) := by
  intro i j h
  apply Fin.ext
  have := congrArg Fin.val h
  dsimp [maskEdge] at this
  omega

theorem mem_finiteMask {m : ℕ} (k : Fin m) (edge : Fin (3 * m + 1)) :
    edge ∈ finiteMask k ↔ 3 * k.val ≤ edge.val ∧ edge.val ≤ 3 * k.val + 3 := by
  constructor
  · intro h
    obtain ⟨i, _, rfl⟩ := Finset.mem_image.mp h
    dsimp [maskEdge]
    omega
  · rintro ⟨hl, hr⟩
    refine Finset.mem_image.mpr ⟨⟨edge.val - 3 * k.val, by omega⟩, Finset.mem_univ _, ?_⟩
    apply Fin.ext
    dsimp [maskEdge]
    omega

theorem finiteMask_card {m : ℕ} (k : Fin m) : (finiteMask k).card = 4 := by
  rw [finiteMask, Finset.card_image_of_injective _ (maskEdge_injective k)]
  simp

theorem finiteMask_inter_next {m : ℕ} (i j : Fin m) (h : i.val + 1 = j.val) :
    finiteMask i ∩ finiteMask j = {maskEdge j 0} := by
  ext edge
  simp only [Finset.mem_inter, mem_finiteMask, Finset.mem_singleton, Fin.ext_iff]
  dsimp [maskEdge]
  omega

theorem finiteMask_inter_far {m : ℕ} (i j : Fin m) (hne : i ≠ j)
    (hnext : ¬ (i.val + 1 = j.val ∨ j.val + 1 = i.val)) :
    finiteMask i ∩ finiteMask j = ∅ := by
  ext edge
  have hv : i.val ≠ j.val := fun h => hne (Fin.ext h)
  simp only [Finset.mem_inter, mem_finiteMask]
  simp only [Finset.notMem_empty, iff_false]
  omega

theorem finiteMask_overlap {m : ℕ} (i j : Fin m) (hne : i ≠ j) :
    (finiteMask i ∩ finiteMask j).card =
      if i.val + 1 = j.val ∨ j.val + 1 = i.val then 1 else 0 := by
  by_cases h : i.val + 1 = j.val ∨ j.val + 1 = i.val
  · rw [if_pos h]
    rcases h with h | h
    · rw [finiteMask_inter_next i j h]; simp
    · rw [Finset.inter_comm, finiteMask_inter_next j i h]; simp
  · rw [if_neg h, finiteMask_inter_far i j hne h]
    rfl

theorem finiteMask_covers {m : ℕ} (hm : 0 < m) (edge : Fin (3 * m + 1)) :
    ∃ k : Fin m, edge ∈ finiteMask k := by
  by_cases he : edge.val < 3 * m
  · refine ⟨⟨edge.val / 3, by omega⟩, ?_⟩
    rw [mem_finiteMask]
    dsimp
    have := Nat.mod_add_div edge.val 3
    have := Nat.mod_lt edge.val (by omega : 0 < 3)
    omega
  · refine ⟨⟨m - 1, by omega⟩, ?_⟩
    rw [mem_finiteMask]
    dsimp
    omega

theorem incident_edge_values (edge vertex : ℕ)
    (h : leftNat edge = vertex ∨ rightNat edge = vertex) :
    edge ∈ ({3 * (vertex / 2), 3 * (vertex / 2) + vertex % 2 + 1,
      3 * (vertex / 2 - 1) + vertex % 2 + 1} : Finset ℕ) := by
  have he := Nat.mod_add_div edge 3
  have he' := Nat.mod_lt edge (by omega : 0 < 3)
  have hv := Nat.mod_add_div vertex 2
  have hv' := Nat.mod_lt vertex (by omega : 0 < 2)
  simp only [Finset.mem_insert, Finset.mem_singleton]
  rcases h with h | h
  · dsimp [leftNat] at h
    split_ifs at h <;> omega
  · dsimp [rightNat] at h
    split_ifs at h <;> omega

theorem finite_degree_bound {m : ℕ} (vertex : Fin (2 * m + 2)) :
    (Finset.univ.filter (fun edge : Fin (3 * m + 1) =>
      finiteLeft edge = vertex ∨ finiteRight edge = vertex)).card ≤ 3 := by
  let incident := Finset.univ.filter (fun edge : Fin (3 * m + 1) =>
    finiteLeft edge = vertex ∨ finiteRight edge = vertex)
  calc
    incident.card = (incident.image Fin.val).card :=
      (Finset.card_image_of_injective _ Fin.val_injective).symm
    _ ≤ ({3 * (vertex.val / 2), 3 * (vertex.val / 2) + vertex.val % 2 + 1,
          3 * (vertex.val / 2 - 1) + vertex.val % 2 + 1} : Finset ℕ).card := by
      apply Finset.card_le_card
      intro value hvalue
      obtain ⟨edge, he, rfl⟩ := Finset.mem_image.mp hvalue
      have hh := (Finset.mem_filter.mp he).2
      apply incident_edge_values
      rcases hh with hh | hh
      · exact Or.inl (congrArg Fin.val hh)
      · exact Or.inr (congrArg Fin.val hh)
    _ ≤ 3 := Finset.card_le_three

def columnColor (vertex : ℕ) : Bool :=
  if vertex % 4 = 0 ∨ vertex % 4 = 3 then false else true

theorem columnColor_proper (edge : ℕ) : columnColor (leftNat edge) ≠ columnColor (rightNat edge) := by
  have he := Nat.mod_add_div edge 3
  have he' := Nat.mod_lt edge (by omega : 0 < 3)
  have hc := Nat.mod_add_div (edge / 3) 2
  have hc' := Nat.mod_lt (edge / 3) (by omega : 0 < 2)
  unfold columnColor leftNat rightNat
  split_ifs <;> simp_all <;> omega

def finiteGeometry (m : ℕ) (hm : 0 < m) : ChainGeometry (2 * m + 2) m (3 * m + 1) 4 3 where
  left := finiteLeft
  right := finiteRight
  edge_lt := fun e => leftNat_lt_rightNat e.val
  edge_injective := by
    intro e f h
    apply Fin.ext
    apply endpoints_injective
    exact Prod.ext (congrArg (fun pair => pair.1.val) h) (congrArg (fun pair => pair.2.val) h)
  mask := finiteMask
  mask_card := finiteMask_card
  overlap := finiteMask_overlap
  covers := finiteMask_covers hm
  degree_bound := finite_degree_bound
  color := fun _ vertex => columnColor vertex.val
  color_proper := fun _ edge _ => columnColor_proper edge.val

def twoSquareEdgeMap : Fin 7 → Fin 7 := ![0, 1, 3, 2, 4, 6, 5]

theorem twoSquareEdgeMap_injective : Function.Injective twoSquareEdgeMap := by decide

theorem twoSquare_endpoints : ∀ edge : Fin 7,
    finiteLeft (m := 2) edge = TwoSquareLocalLearning.left (twoSquareEdgeMap edge) ∧
    finiteRight (m := 2) edge = TwoSquareLocalLearning.right (twoSquareEdgeMap edge) := by decide

theorem twoSquare_masks : ∀ k : Fin 2,
    (finiteMask k).image twoSquareEdgeMap = TwoSquareLocalLearning.masks k := by decide

/-- Positive finite square prefixes and the exact physical Phase50 identification. -/
theorem finiteSquare_prefix_geometry :
    (∀ m, 0 < m → Nonempty (ChainGeometry (2 * m + 2) m (3 * m + 1) 4 3)) ∧
    Function.Injective twoSquareEdgeMap ∧
    (∀ edge : Fin 7,
      finiteLeft (m := 2) edge = TwoSquareLocalLearning.left (twoSquareEdgeMap edge) ∧
      finiteRight (m := 2) edge = TwoSquareLocalLearning.right (twoSquareEdgeMap edge)) ∧
    (∀ k : Fin 2, (finiteMask k).image twoSquareEdgeMap = TwoSquareLocalLearning.masks k) :=
  ⟨fun m hm => ⟨finiteGeometry m hm⟩, twoSquareEdgeMap_injective, twoSquare_endpoints, twoSquare_masks⟩

/-! ## Binary physical levels and exact original hotness -/

def binaryLevel (bit : Bool) : ℝ := if bit then b else a

@[simp] theorem binaryLevel_false : binaryLevel false = a := rfl
@[simp] theorem binaryLevel_true : binaryLevel true = b := rfl

theorem binaryLevel_eq (bit : Bool) : binaryLevel bit = a + if bit then d else 0 := by
  cases bit <;> simp [binaryLevel, d]

theorem binaryLevel_injective : Function.Injective binaryLevel := by
  intro bit other h
  cases bit <;> cases other <;> simp_all [binaryLevel, b_gt_a.ne, b_gt_a.ne']

theorem sum_binaryLevel {ι : Type*} (s : Finset ι) (bits : ι → Bool) :
    (∑ e ∈ s, binaryLevel (bits e)) =
      (s.card : ℝ) * a + ((s.filter (fun e => bits e)).card : ℝ) * d := by
  simp_rw [binaryLevel_eq]
  rw [Finset.sum_add_distrib]
  simp only [Finset.sum_const, nsmul_eq_mul]
  congr 1
  rw [← Finset.sum_filter]
  simp

def upperCount {n m e D : ℕ} (g : ChainGeometry n m e 4 D)
    (bits : Fin e → Bool) (k : Fin m) : ℕ :=
  ((g.mask k).filter (fun edge => bits edge)).card

theorem upperCount_le {n m e D : ℕ} (g : ChainGeometry n m e 4 D)
    (bits : Fin e → Bool) (k : Fin m) : upperCount g bits k ≤ 4 := by
  simpa [upperCount, g.mask_card] using Finset.card_filter_le (g.mask k) (fun edge => bits edge)

theorem binary_residual {n m e D : ℕ} (g : ChainGeometry n m e 4 D)
    (bits : Fin e → Bool) (k : Fin m) :
    residual g (edgeField g (fun edge => binaryLevel (bits edge))) k =
      if taskEven k.val then (10 - 2 * (upperCount g bits k : ℝ)) * d
      else -(2 * ((upperCount g bits k : ℝ) + 1)) * d := by
  unfold BoundedDegreeLearningGadgets.residual addressedTargetError
  rw [readout_edgeField, targetReadout_eq_base, sum_binaryLevel, g.mask_card]
  by_cases hk : taskEven k.val <;>
    simp [taskBaseNat, taskSignNat, hk, upperCount, d] <;> ring

/-- The original real residual threshold equals local readiness, on all binary fields. -/
theorem binary_hot_iff_ready {n m e D : ℕ} (g : ChainGeometry n m e 4 D)
    (bits : Fin e → Bool) (k : Fin m) :
    IsHot g (edgeField g (fun edge => binaryLevel (bits edge))) k ↔
      ∀ edge ∈ g.mask k, binaryLevel (bits edge) = taskBaseNat k.val := by
  have hd := d_positive
  have hu : (upperCount g bits k : ℝ) ≤ 4 := by exact_mod_cast upperCount_le g bits k
  have hu0 : 0 ≤ (upperCount g bits k : ℝ) := by positivity
  by_cases hk : taskEven k.val
  · have hz : upperCount g bits k = 0 ↔ ∀ edge ∈ g.mask k, bits edge = false := by
      simp [upperCount, Finset.card_filter_eq_zero_iff]
    have hready : (∀ edge ∈ g.mask k, binaryLevel (bits edge) = taskBaseNat k.val) ↔
        upperCount g bits k = 0 := by
      rw [hz]
      apply forall_congr'
      intro edge
      apply forall_congr'
      intro _
      cases bits edge <;> simp [binaryLevel, taskBaseNat, hk, b_gt_a.ne']
    rw [hready, IsHot, binary_residual, if_pos hk,
      abs_of_nonneg (by nlinarith : 0 ≤ (10 - 2 * (upperCount g bits k : ℝ)) * d)]
    norm_num [BoundedDegreeLearningGadgets.hotThreshold]
    constructor
    · intro h
      by_contra hn
      have hu1 : 1 ≤ (upperCount g bits k : ℝ) := by
        exact_mod_cast (show 1 ≤ upperCount g bits k by omega)
      nlinarith
    · intro h
      rw [h]
      norm_num
      linarith
  · have hf : upperCount g bits k = 4 ↔ ∀ edge ∈ g.mask k, bits edge = true := by
      simpa only [upperCount, g.mask_card] using
        (Finset.card_filter_eq_iff (s := g.mask k) (p := fun edge => bits edge))
    have hready : (∀ edge ∈ g.mask k, binaryLevel (bits edge) = taskBaseNat k.val) ↔
        upperCount g bits k = 4 := by
      rw [hf]
      apply forall_congr'
      intro edge
      apply forall_congr'
      intro _
      cases bits edge <;> simp [binaryLevel, taskBaseNat, hk, b_gt_a.ne]
    rw [hready, IsHot, binary_residual, if_neg hk,
      abs_of_nonpos (by nlinarith : -(2 * ((upperCount g bits k : ℝ) + 1)) * d ≤ 0)]
    norm_num [BoundedDegreeLearningGadgets.hotThreshold]
    constructor
    · intro h
      by_contra hn
      have hu3 : (upperCount g bits k : ℝ) ≤ 3 := by
        exact_mod_cast (show upperCount g bits k ≤ 3 by have := upperCount_le g bits k; omega)
      nlinarith
    · intro h
      rw [h]
      norm_num
      linarith

/-! ## Infinite column coordinates; the actuator remains the observed scalar fold -/

abbrev InfinitePhase := ℕ → SizeParametricStarChainJointAdaptiveProcess.Phase
abbrev InfiniteField := ℕ → ℝ

@[ext] structure ColumnState where
  phase : Bool → SizeParametricStarChainJointAdaptiveProcess.Phase
  rung : Bool
  rail : Bool → Bool
deriving DecidableEq, Fintype

abbrev PhysicalState := ℕ → ColumnState

def physicalPhase (state : PhysicalState) (vertex : ℕ) :
    SizeParametricStarChainJointAdaptiveProcess.Phase :=
  (state (vertex / 2)).phase (decide (vertex % 2 = 1))

def physicalBit (state : PhysicalState) (edge : ℕ) : Bool :=
  if edge % 3 = 0 then (state (edge / 3)).rung
  else (state (edge / 3)).rail (decide (edge % 3 = 2))

def physicalField (state : PhysicalState) (edge : ℕ) : ℝ :=
  binaryLevel (physicalBit state edge)

def infiniteAligned (k : ℕ) (phase : InfinitePhase) : Prop :=
  ∀ role : Fin 4,
    Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat (3 * k + role.val))) -
      cyclicPhaseValue (dyadicResolution 0) (phase (rightNat (3 * k + role.val)))) = taskAlignmentNat k

def infiniteReady (k : ℕ) (field : InfiniteField) : Prop :=
  ∀ role : Fin 4, field (3 * k + role.val) = taskBaseNat k

/-- One literal scalar observed-phase CLR step on the named physical edge. -/
def observedEdgeEuler (phase : InfinitePhase) (field : InfiniteField) (edge : ℕ) : InfiniteField :=
  Function.update field edge
    (field edge + clrDrift 1 cycleRadius
      (Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat edge)) -
        cyclicPhaseValue (dyadicResolution 0) (phase (rightNat edge)))) (field edge))

def observedMaskEuler (k : ℕ) (phase : InfinitePhase) (field : InfiniteField) : InfiniteField :=
  ([3 * k, 3 * k + 1, 3 * k + 2, 3 * k + 3] : List ℕ).foldl
    (observedEdgeEuler phase) field

theorem adjacentReady_impossible (k : ℕ) (field : InfiniteField)
    (hk : infiniteReady k field) : ¬ infiniteReady (k + 1) field := by
  intro hj
  have hleft := hk (3 : Fin 4)
  have hright := hj (0 : Fin 4)
  have heq : taskBaseNat k = taskBaseNat (k + 1) := by
    have he : 3 * k + 3 = 3 * (k + 1) + (0 : Fin 4).val := by simp; omega
    change field (3 * k + 3) = taskBaseNat k at hleft
    rw [he] at hleft
    exact hleft.symm.trans hright
  rw [taskBaseNat_succ] at heq
  rcases taskSignNat_eq_one_or_neg_one k with hs | hs <;> rw [hs] at heq <;>
    nlinarith [d_positive]

/-- A vertex can inspect its two incident squares without a tie-breaker. -/
theorem incidentHot_unique (field : InfiniteField) (column i j : ℕ)
    (hi : i = column ∨ i + 1 = column) (hj : j = column ∨ j + 1 = column)
    (hri : infiniteReady i field) (hrj : infiniteReady j field) : i = j := by
  by_contra hne
  have hcases : i + 1 = j ∨ j + 1 = i := by omega
  rcases hcases with h | h
  · exact adjacentReady_impossible i field hri (by simpa only [h] using hrj)
  · exact adjacentReady_impossible j field hrj (by simpa only [h] using hri)

theorem observedFold_eq (k : ℕ) (phase : InfinitePhase) (field : InfiniteField)
    (edges : List ℕ) (hnodup : edges.Nodup)
    (hready : ∀ edge ∈ edges, field edge = taskBaseNat k)
    (haligned : ∀ edge ∈ edges,
      Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat edge)) -
        cyclicPhaseValue (dyadicResolution 0) (phase (rightNat edge))) = taskAlignmentNat k) :
    edges.foldl (observedEdgeEuler phase) field =
      fun edge => if edge ∈ edges then taskBaseNat (k + 1) else field edge := by
  induction edges generalizing field with
  | nil => simp
  | cons edge tail ih =>
    have hhead : observedEdgeEuler phase field edge =
        Function.update field edge (taskBaseNat (k + 1)) := by
      unfold observedEdgeEuler
      rw [hready edge (by simp), haligned edge (by simp), taskBaseNat_euler_exact]
    rw [List.foldl_cons, hhead]
    rw [ih _ (List.nodup_cons.mp hnodup).2]
    · funext other
      by_cases ht : other ∈ tail
      · simp [ht]
      · by_cases he : other = edge
        · subst other
          simp [ht]
        · simp [ht, he, Function.update_of_ne he]
    · intro other ho
      have he : other ≠ edge := by
        intro h
        subst other
        exact (List.nodup_cons.mp hnodup).1 ho
      rw [Function.update_of_ne he]
      exact hready other (by simp [ho])
    · intro other ho
      exact haligned other (by simp [ho])

theorem maskList_nodup (k : ℕ) :
    ([3 * k, 3 * k + 1, 3 * k + 2, 3 * k + 3] : List ℕ).Nodup := by
  simp

theorem maskList_mem (k edge : ℕ) :
    edge ∈ ([3 * k, 3 * k + 1, 3 * k + 2, 3 * k + 3] : List ℕ) ↔
      ∃ role : Fin 4, edge = 3 * k + role.val := by
  simp only [List.mem_cons, List.mem_singleton]
  constructor
  · rintro (h | h | h | h)
    · exact ⟨0, by simpa using h⟩
    · exact ⟨1, by simpa using h⟩
    · exact ⟨2, by simpa using h⟩
    · exact ⟨3, by simpa using h⟩
  · rintro ⟨role, rfl⟩
    fin_cases role <;> simp

theorem observedMaskEuler_eq (k : ℕ) (phase : InfinitePhase) (field : InfiniteField)
    (hready : infiniteReady k field) (haligned : infiniteAligned k phase) :
    observedMaskEuler k phase field = fun edge =>
      if ∃ role : Fin 4, edge = 3 * k + role.val then taskBaseNat (k + 1) else field edge := by
  unfold observedMaskEuler
  rw [observedFold_eq k phase field _ (maskList_nodup k)]
  · simp_rw [maskList_mem]
  · intro edge he
    obtain ⟨role, rfl⟩ := (maskList_mem k edge).mp he
    exact hready role
  · intro edge he
    obtain ⟨role, rfl⟩ := (maskList_mem k edge).mp he
    exact haligned role

def BinaryField (field : InfiniteField) : Prop := ∀ edge, field edge = a ∨ field edge = b

theorem physicalField_binary (state : PhysicalState) : BinaryField (physicalField state) := by
  intro edge
  unfold physicalField binaryLevel
  split_ifs <;> simp

theorem observedMaskEuler_binary (k : ℕ) (phase : InfinitePhase) (field : InfiniteField)
    (hbinary : BinaryField field) (hready : infiniteReady k field)
    (haligned : infiniteAligned k phase) : BinaryField (observedMaskEuler k phase field) := by
  rw [observedMaskEuler_eq k phase field hready haligned]
  intro edge
  dsimp only
  split_ifs
  · unfold taskBaseNat
    split_ifs <;> simp
  · exact hbinary edge

def changedPhase (column : ℕ) (side forward : Bool) (phase : InfinitePhase) : InfinitePhase :=
  let vertex := 2 * column + if side then 1 else 0
  Function.update phase vertex
    (if forward then cyclicSucc (dyadicResolution_positive 0) (phase vertex)
      else cyclicPred (dyadicResolution_positive 0) (phase vertex))

def Trigger (k : ℕ) (_before after : InfinitePhase) (field : InfiniteField) : Prop :=
  infiniteReady k field ∧ infiniteAligned k after

/-- Only the two incident squares are inspected; their simultaneous readiness is impossible. -/
def localSelected (column : ℕ) (before after : InfinitePhase) (field : InfiniteField) : Option ℕ :=
  if Trigger column before after field then some column
  else if 0 < column ∧ Trigger (column - 1) before after field then some (column - 1)
  else none

theorem localSelected_some (column k : ℕ) (before after : InfinitePhase) (field : InfiniteField)
    (h : localSelected column before after field = some k) :
    (k = column ∨ k + 1 = column) ∧ Trigger k before after field := by
  unfold localSelected at h
  split_ifs at h with hcurrent hprevious
  · cases h
    exact ⟨Or.inl rfl, hcurrent⟩
  · cases h
    exact ⟨Or.inr (by omega), hprevious.2⟩

/-- The new phase is observed by the literal scalar CLR fold. No scheduled field is consulted. -/
def actualLocalUpdate (column : ℕ) (side forward : Bool) (phase : InfinitePhase)
    (field : InfiniteField) : InfinitePhase × InfiniteField :=
  let after := changedPhase column side forward phase
  (after, match localSelected column phase after field with
    | none => field
    | some k => observedMaskEuler k after field)

theorem actualLocalUpdate_binary (column : ℕ) (side forward : Bool) (phase : InfinitePhase)
    (field : InfiniteField) (hbinary : BinaryField field) :
    BinaryField (actualLocalUpdate column side forward phase field).2 := by
  unfold actualLocalUpdate
  dsimp only
  split
  · exact hbinary
  · rename_i k hk
    have htrigger := (localSelected_some column k _ _ field hk).2
    exact observedMaskEuler_binary k _ field hbinary htrigger.1 htrigger.2

/-! ## Exact edge energy; the ordered-pair convention contributes a factor two. -/

theorem edgeCue_cosCode {n m e q D : ℕ} (g : ChainGeometry n m e q D)
    (edge : Fin e) (phase : EuclideanSpace ℝ (Fin n)) :
    inner ℝ (edgeCue g edge) (cosCode phase) =
      2 * Real.cos (phase (g.left edge) - phase (g.right edge)) := by
  unfold edgeCue reciprocalBondCue
  simp only [inner_add_left, EuclideanSpace.inner_single_left, cosCode_apply,
    map_one, one_mul]
  have hcos : Real.cos (phase (g.right edge) - phase (g.left edge)) =
      Real.cos (phase (g.left edge) - phase (g.right edge)) := by
    rw [← Real.cos_neg (phase (g.left edge) - phase (g.right edge)), neg_sub]
  rw [hcos]
  ring

theorem edgeField_energy {n m e q D : ℕ} (g : ChainGeometry n m e q D)
    (weights : Fin e → ℝ) (phase : EuclideanSpace ℝ (Fin n)) :
    kuramotoEnergy (edgeField g weights) phase =
      -2 * ∑ edge, weights edge * Real.cos (phase (g.left edge) - phase (g.right edge)) := by
  rw [kuramotoEnergy_eq_neg_inner, couplingVec_edgeField]
  simp only [fieldVector, sum_inner, real_inner_smul_left, edgeCue_cosCode]
  simp_rw [show ∀ edge, weights edge * (2 * Real.cos (phase (g.left edge) - phase (g.right edge))) =
    2 * (weights edge * Real.cos (phase (g.left edge) - phase (g.right edge))) by intro edge; ring]
  rw [← Finset.mul_sum]
  ring

theorem abs_edgeField_energy_sub_le {n m e q D : ℕ} (g : ChainGeometry n m e q D)
    (weights : Fin e → ℝ) (B : ℝ) (hB : 0 ≤ B) (hw : ∀ edge, |weights edge| ≤ B)
    (before after : EuclideanSpace ℝ (Fin n)) (site : Fin n)
    (hother : ∀ i, i ≠ site → before i = after i) :
    |kuramotoEnergy (edgeField g weights) after - kuramotoEnergy (edgeField g weights) before| ≤
      4 * (D : ℝ) * B := by
  let S := Finset.univ.filter (fun edge => g.left edge = site ∨ g.right edge = site)
  let delta := fun edge => weights edge *
    (Real.cos (after (g.left edge) - after (g.right edge)) -
      Real.cos (before (g.left edge) - before (g.right edge)))
  have hsum : (∑ edge, delta edge) = ∑ edge ∈ S, delta edge := by
    symm
    apply Finset.sum_subset (Finset.subset_univ _)
    intro edge _ hnot
    have hne : g.left edge ≠ site ∧ g.right edge ≠ site := by simpa [S] using hnot
    simp [delta, hother _ hne.1, hother _ hne.2]
  have hdifference : kuramotoEnergy (edgeField g weights) after -
      kuramotoEnergy (edgeField g weights) before = -2 * ∑ edge, delta edge := by
    rw [edgeField_energy, edgeField_energy]
    simp only [delta, mul_sub, Finset.sum_sub_distrib]
  have hterm (edge : Fin e) : |delta edge| ≤ 2 * B := by
    dsimp [delta]
    rw [abs_mul]
    calc
      _ ≤ B * 2 := mul_le_mul (hw edge)
        (SizeParametricStarChainJointAdaptiveProcess.abs_cos_sub_cos_le_two _ _)
        (abs_nonneg _) hB
      _ = 2 * B := by ring
  have hcard : (S.card : ℝ) ≤ D := by exact_mod_cast g.degree_bound site
  rw [hdifference, hsum, abs_mul]
  norm_num only [abs_neg, abs_two]
  calc
    _ ≤ 2 * ∑ edge ∈ S, |delta edge| :=
      mul_le_mul_of_nonneg_left (Finset.abs_sum_le_sum_abs _ _) (by norm_num)
    _ ≤ 2 * ∑ _edge ∈ S, (2 * B) :=
      mul_le_mul_of_nonneg_left (Finset.sum_le_sum (fun edge _ => hterm edge)) (by norm_num)
    _ = 4 * (S.card : ℝ) * B := by simp; ring
    _ ≤ 4 * (D : ℝ) * B := by nlinarith

def ratePrefactor : ℝ := 1 / (cyclicPhaseMesh (dyadicResolution 0)) ^ 2
def rateLower : ℝ := ratePrefactor * Real.exp (-6 * b)
def rateUpper : ℝ := ratePrefactor * Real.exp (6 * b)

theorem ratePrefactor_positive : 0 < ratePrefactor := by
  exact one_div_pos.mpr (sq_pos_of_pos (cyclicPhaseMesh_positive (dyadicResolution_positive 0)))

theorem rateLower_positive : 0 < rateLower := mul_pos ratePrefactor_positive (Real.exp_pos _)
theorem rateUpper_positive : 0 < rateUpper := mul_pos ratePrefactor_positive (Real.exp_pos _)

theorem binaryLevel_abs_le (bit : Bool) : |binaryLevel bit| ≤ b := by
  cases bit
  · norm_num [binaryLevel, a]
    exact b_gt_a.le
  · simpa [binaryLevel, abs_of_pos b_positive]

def finiteIncidentIncrement {n m e q D : ℕ} (g : ChainGeometry n m e q D)
    (weights : Fin e → ℝ) (before after : GadgetPhase n) (site : Fin n) : ℝ :=
  2 * ∑ edge ∈ Finset.univ.filter (fun edge => g.left edge = site ∨ g.right edge = site),
    weights edge *
      (Real.cos (phaseVector before (g.left edge) - phaseVector before (g.right edge)) -
        Real.cos (phaseVector after (g.left edge) - phaseVector after (g.right edge)))

theorem finiteIncidentIncrement_eq {n m e q D : ℕ} (g : ChainGeometry n m e q D)
    (weights : Fin e → ℝ) (before after : GadgetPhase n) (site : Fin n)
    (hother : ∀ i, i ≠ site → before i = after i) :
    finiteIncidentIncrement g weights before after site =
      finiteKuramotoEnergy (edgeField g weights) (cyclicPhaseValue (dyadicResolution 0)) after -
        finiteKuramotoEnergy (edgeField g weights) (cyclicPhaseValue (dyadicResolution 0)) before := by
  change _ = kuramotoEnergy (edgeField g weights) (phaseVector after) -
    kuramotoEnergy (edgeField g weights) (phaseVector before)
  rw [edgeField_energy, edgeField_energy]
  have hsum : (∑ edge, weights edge *
      (Real.cos (phaseVector before (g.left edge) - phaseVector before (g.right edge)) -
        Real.cos (phaseVector after (g.left edge) - phaseVector after (g.right edge)))) =
      ∑ edge ∈ Finset.univ.filter (fun edge => g.left edge = site ∨ g.right edge = site),
        weights edge *
          (Real.cos (phaseVector before (g.left edge) - phaseVector before (g.right edge)) -
            Real.cos (phaseVector after (g.left edge) - phaseVector after (g.right edge))) := by
    symm
    apply Finset.sum_subset (Finset.filter_subset _ _)
    intro edge _ hnot
    have hn : g.left edge ≠ site ∧ g.right edge ≠ site := by simpa using hnot
    simp [phaseVector, finitePhaseVector, hother _ hn.1, hother _ hn.2]
  unfold finiteIncidentIncrement
  rw [← hsum]
  simp only [mul_sub, Finset.sum_sub_distrib]
  ring

theorem finiteBinary_energy_bound {n m e : ℕ} (g : ChainGeometry n m e 4 3)
    (bits : Fin e → Bool) {before after : GadgetPhase n}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) before after) :
    |finiteKuramotoEnergy (edgeField g (fun edge => binaryLevel (bits edge)))
        (cyclicPhaseValue (dyadicResolution 0)) after -
      finiteKuramotoEnergy (edgeField g (fun edge => binaryLevel (bits edge)))
        (cyclicPhaseValue (dyadicResolution 0)) before| ≤ 12 * b := by
  obtain ⟨site, _, _, hother⟩ := hmove
  convert abs_edgeField_energy_sub_le g (fun edge => binaryLevel (bits edge)) b b_positive.le
    (fun edge => binaryLevel_abs_le (bits edge)) (phaseVector before) (phaseVector after) site
    (fun i hi => by simp [phaseVector, finitePhaseVector, hother i hi]) using 1 <;> norm_num

theorem finiteBinary_rawRate_eq_and_bounds {n m e : ℕ} (g : ChainGeometry n m e 4 3)
    (bits : Fin e → Bool) {before after : GadgetPhase n}
    (hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) before after)
    (site : Fin n) (hother : ∀ i, i ≠ site → before i = after i) :
    (gadgetRates (edgeField g (fun edge => binaryLevel (bits edge)))).rate before after =
        ratePrefactor * Real.exp (-finiteIncidentIncrement g
          (fun edge => binaryLevel (bits edge)) before after site / 2) ∧
      rateLower ≤ (gadgetRates (edgeField g (fun edge => binaryLevel (bits edge)))).rate before after ∧
      (gadgetRates (edgeField g (fun edge => binaryLevel (bits edge)))).rate before after ≤ rateUpper := by
  have hbound := finiteBinary_energy_bound g bits hmove
  have heq : (gadgetRates (edgeField g (fun edge => binaryLevel (bits edge)))).rate before after =
      ratePrefactor * Real.exp (-finiteIncidentIncrement g
        (fun edge => binaryLevel (bits edge)) before after site / 2) := by
    rw [gadgetRates, cyclicGridSparseKuramotoRate_eq_thermalEdgeRate 1 1 _
      (by norm_num) (by norm_num) hmove]
    rw [finiteIncidentIncrement_eq g _ before after site hother]
    unfold finiteGridKuramotoEdgeRate thermalEdgeRate ratePrefactor
    congr 1 <;> congr 1 <;> ring
  refine ⟨heq, ?_, ?_⟩
  · rw [heq, rateLower, finiteIncidentIncrement_eq g _ before after site hother]
    apply mul_le_mul_of_nonneg_left _ ratePrefactor_positive.le
    apply Real.exp_le_exp.mpr
    have hupper := (abs_le.mp hbound).2
    linarith
  · rw [heq, rateUpper, finiteIncidentIncrement_eq g _ before after site hother]
    apply mul_le_mul_of_nonneg_left _ ratePrefactor_positive.le
    apply Real.exp_le_exp.mpr
    have hlower := (abs_le.mp hbound).1
    linarith

/-! ## The finite-alphabet physical representation -/

instance : MeasurableSpace ColumnState := ⊤
instance : MeasurableSingletonClass ColumnState := ⟨fun _ => trivial⟩
instance : TopologicalSpace ColumnState := ⊥
instance : DiscreteTopology ColumnState := ⟨rfl⟩

def encodePhysical (phase : InfinitePhase) (field : InfiniteField) : PhysicalState :=
  fun column =>
    { phase := fun side => phase (2 * column + if side then 1 else 0)
      rung := decide (field (3 * column) = b)
      rail := fun side => decide (field (3 * column + if side then 2 else 1) = b) }

theorem physicalPhase_encode (phase : InfinitePhase) (field : InfiniteField) :
    physicalPhase (encodePhysical phase field) = phase := by
  funext vertex
  dsimp [physicalPhase, encodePhysical]
  congr 1
  have hmod := Nat.mod_lt vertex (by omega : 0 < 2)
  have hdiv := Nat.mod_add_div vertex 2
  split_ifs <;> simp_all <;> omega

theorem physicalBit_encode (phase : InfinitePhase) (field : InfiniteField) (edge : ℕ) :
    physicalBit (encodePhysical phase field) edge = decide (field edge = b) := by
  have hmod := Nat.mod_lt edge (by omega : 0 < 3)
  have hdiv := Nat.mod_add_div edge 3
  have hcases : edge % 3 = 0 ∨ edge % 3 = 1 ∨ edge % 3 = 2 := by omega
  rcases hcases with h | h | h
  · have he : 3 * (edge / 3) = edge := by omega
    simp [physicalBit, encodePhysical, h, he]
  · have he : 3 * (edge / 3) + 1 = edge := by omega
    simp [physicalBit, encodePhysical, h, he]
  · have he : 3 * (edge / 3) + 2 = edge := by omega
    simp [physicalBit, encodePhysical, h, he]

theorem physicalField_encode (phase : InfinitePhase) (field : InfiniteField)
    (hbinary : BinaryField field) : physicalField (encodePhysical phase field) = field := by
  funext edge
  unfold physicalField
  rw [physicalBit_encode]
  rcases hbinary edge with h | h <;> simp [h, binaryLevel, b_gt_a.ne]

theorem encodePhysical_projections (state : PhysicalState) :
    encodePhysical (physicalPhase state) (physicalField state) = state := by
  funext column
  have h2 : (2 * column + 1) / 2 = column := by omega
  have h31 : (3 * column + 1) / 3 = column := by omega
  have h32 : (3 * column + 2) / 3 = column := by omega
  apply ColumnState.ext
  · funext side
    cases side <;> simp [encodePhysical, physicalPhase, h2]
  · simp [encodePhysical, physicalField, physicalBit, binaryLevel]
    cases (state column).rung <;> simp [binaryLevel, b_gt_a.ne]
  · funext side
    cases side <;> simp [encodePhysical, physicalField, physicalBit, binaryLevel, h31, h32]
    all_goals cases (state column).rail _ <;> simp [b_gt_a.ne]

def actualPhysicalUpdate (column : ℕ) (side forward : Bool) (state : PhysicalState) : PhysicalState :=
  let result := actualLocalUpdate column side forward (physicalPhase state) (physicalField state)
  encodePhysical result.1 result.2

theorem actualPhysicalUpdate_intertwines (column : ℕ) (side forward : Bool) (state : PhysicalState) :
    (physicalPhase (actualPhysicalUpdate column side forward state),
      physicalField (actualPhysicalUpdate column side forward state)) =
      actualLocalUpdate column side forward (physicalPhase state) (physicalField state) := by
  unfold actualPhysicalUpdate
  dsimp only
  apply Prod.ext
  · dsimp only
    rw [physicalPhase_encode]
  · dsimp only
    exact physicalField_encode _ _
      (actualLocalUpdate_binary column side forward _ _ (physicalField_binary state))

/-! ## Explicit radius-one read and write footprints -/

def Near (center coordinate : ℕ) : Prop := coordinate ≤ center + 1 ∧ center ≤ coordinate + 1

theorem address_column (column : ℕ) (side : Bool) :
    (2 * column + if side then 1 else 0) / 2 = column := by cases side <;> simp <;> omega

theorem mask_edge_near (center k : ℕ) (hincident : k = center ∨ k + 1 = center) (role : Fin 4) :
    Near center ((3 * k + role.val) / 3) := by
  have := role.isLt
  unfold Near
  omega

theorem mask_endpoints_near (center k : ℕ) (hincident : k = center ∨ k + 1 = center) (role : Fin 4) :
    Near center (leftNat (3 * k + role.val) / 2) ∧
      Near center (rightNat (3 * k + role.val) / 2) := by
  have := role.isLt
  unfold Near leftNat rightNat
  split_ifs <;> omega

theorem physicalPhase_congr_near (center : ℕ) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (vertex : ℕ) (hv : Near center (vertex / 2)) :
    physicalPhase state vertex = physicalPhase other vertex := by
  simp only [physicalPhase, hagree _ hv]

theorem physicalField_congr_near (center : ℕ) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (edge : ℕ) (he : Near center (edge / 3)) :
    physicalField state edge = physicalField other edge := by
  simp only [physicalField, physicalBit, hagree _ he]

theorem changedPhase_congr_near (center : ℕ) (side forward : Bool) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (vertex : ℕ) (hv : Near center (vertex / 2)) :
    changedPhase center side forward (physicalPhase state) vertex =
      changedPhase center side forward (physicalPhase other) vertex := by
  have hsource := physicalPhase_congr_near center hagree vertex hv
  have haddress := physicalPhase_congr_near center hagree
    (2 * center + if side then 1 else 0) (by rw [address_column]; exact ⟨by omega, by omega⟩)
  simp only [changedPhase, haddress, Function.update_apply, hsource]

theorem localSelected_congr_near (center : ℕ) (side forward : Bool) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate) :
    localSelected center (physicalPhase state) (changedPhase center side forward (physicalPhase state))
      (physicalField state) =
    localSelected center (physicalPhase other) (changedPhase center side forward (physicalPhase other))
      (physicalField other) := by
  have htrigger (k : ℕ) (hik : k = center ∨ k + 1 = center) :
      Trigger k (physicalPhase state) (changedPhase center side forward (physicalPhase state))
        (physicalField state) ↔
      Trigger k (physicalPhase other) (changedPhase center side forward (physicalPhase other))
        (physicalField other) := by
    unfold Trigger infiniteReady infiniteAligned
    apply and_congr
    · apply forall_congr'
      intro role
      rw [physicalField_congr_near center hagree _ (mask_edge_near center k hik role)]
    · apply forall_congr'
      intro role
      rw [changedPhase_congr_near center side forward hagree _ (mask_endpoints_near center k hik role).1,
        changedPhase_congr_near center side forward hagree _ (mask_endpoints_near center k hik role).2]
  unfold localSelected
  rw [propext (htrigger center (Or.inl rfl)),
    propext (htrigger (center - 1) (by omega))]

theorem actualLocalUpdate_field (column : ℕ) (side forward : Bool) (phase : InfinitePhase)
    (field : InfiniteField) (edge : ℕ) :
    (actualLocalUpdate column side forward phase field).2 edge =
      match localSelected column phase (changedPhase column side forward phase) field with
      | none => field edge
      | some k => if ∃ role : Fin 4, edge = 3 * k + role.val then taskBaseNat (k + 1) else field edge := by
  unfold actualLocalUpdate
  dsimp only
  split
  · rename_i hk
    simp only [hk]
  · rename_i k hk
    have htr := (localSelected_some column k _ _ field hk).2
    simp only [hk]
    rw [observedMaskEuler_eq k _ field htr.1 htr.2]

def incidentNat (vertex : ℕ) : Finset ℕ :=
  ({3 * (vertex / 2), 3 * (vertex / 2) + vertex % 2 + 1,
      3 * (vertex / 2 - 1) + vertex % 2 + 1} : Finset ℕ).filter
    (fun edge => leftNat edge = vertex ∨ rightNat edge = vertex)

theorem mem_incidentNat (edge vertex : ℕ) :
    edge ∈ incidentNat vertex ↔ leftNat edge = vertex ∨ rightNat edge = vertex := by
  simp only [incidentNat, Finset.mem_filter]
  exact ⟨And.right, fun h => ⟨incident_edge_values edge vertex h, h⟩⟩

theorem incidentNat_card_le (vertex : ℕ) : (incidentNat vertex).card ≤ 3 :=
  (Finset.card_filter_le _ _).trans Finset.card_le_three

def localIncidentIncrement (vertex : ℕ) (before after : InfinitePhase) (field : InfiniteField) : ℝ :=
  2 * ∑ edge ∈ incidentNat vertex, field edge *
    (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge))) -
    Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge))))

theorem localIncidentIncrement_bound (vertex : ℕ) (before after : InfinitePhase) (state : PhysicalState) :
    |localIncidentIncrement vertex before after (physicalField state)| ≤ 12 * b := by
  have ht (edge : ℕ) : |physicalField state edge *
      (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge)) -
        cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge))) -
      Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge)) -
        cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge))))| ≤ 2 * b := by
    rw [abs_mul]
    calc
      _ ≤ b * 2 := mul_le_mul (binaryLevel_abs_le (physicalBit state edge))
        (SizeParametricStarChainJointAdaptiveProcess.abs_cos_sub_cos_le_two _ _)
        (abs_nonneg _) b_positive.le
      _ = _ := by ring
  unfold localIncidentIncrement
  rw [abs_mul, abs_two]
  calc
    _ ≤ 2 * ∑ edge ∈ incidentNat vertex, |physicalField state edge *
        (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge)) -
          cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge))) -
        Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge)) -
          cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge))))| :=
      mul_le_mul_of_nonneg_left (Finset.abs_sum_le_sum_abs _ _) (by norm_num)
    _ ≤ 2 * ∑ _edge ∈ incidentNat vertex, (2 * b) :=
      mul_le_mul_of_nonneg_left (Finset.sum_le_sum (fun edge _ => ht edge)) (by norm_num)
    _ = 4 * ((incidentNat vertex).card : ℝ) * b := by simp; ring
    _ ≤ 12 * b := by
      have hc : ((incidentNat vertex).card : ℝ) ≤ 3 := by exact_mod_cast incidentNat_card_le vertex
      nlinarith [b_positive]

def localAddressRate (center : ℕ) (side forward : Bool) (state : PhysicalState) : ℝ :=
  ratePrefactor * Real.exp (-localIncidentIncrement (2 * center + if side then 1 else 0)
    (physicalPhase state) (changedPhase center side forward (physicalPhase state)) (physicalField state) / 2)

theorem localAddressRate_bounds (center : ℕ) (side forward : Bool) (state : PhysicalState) :
    0 < rateLower ∧ rateLower ≤ localAddressRate center side forward state ∧
      localAddressRate center side forward state ≤ rateUpper := by
  have hb := localIncidentIncrement_bound (2 * center + if side then 1 else 0)
    (physicalPhase state) (changedPhase center side forward (physicalPhase state)) state
  refine ⟨rateLower_positive, ?_, ?_⟩
  · unfold localAddressRate rateLower
    apply mul_le_mul_of_nonneg_left _ ratePrefactor_positive.le
    apply Real.exp_le_exp.mpr
    have := (abs_le.mp hb).2
    linarith
  · unfold localAddressRate rateUpper
    apply mul_le_mul_of_nonneg_left _ ratePrefactor_positive.le
    apply Real.exp_le_exp.mpr
    have := (abs_le.mp hb).1
    linarith

theorem actualLocalUpdate_field_outside (center : ℕ) (side forward : Bool) (phase : InfinitePhase)
    (field : InfiniteField) (edge : ℕ) (hout : ¬ Near center (edge / 3)) :
    (actualLocalUpdate center side forward phase field).2 edge = field edge := by
  rw [actualLocalUpdate_field]
  split
  · rfl
  · rename_i k hk
    have hik := (localSelected_some center k _ _ field hk).1
    rw [if_neg]
    rintro ⟨role, rfl⟩
    exact hout (mask_edge_near center k hik role)

theorem actualLocalUpdate_field_congr_near (center : ℕ) (side forward : Bool) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (edge : ℕ) (he : Near center (edge / 3)) :
    (actualLocalUpdate center side forward (physicalPhase state) (physicalField state)).2 edge =
      (actualLocalUpdate center side forward (physicalPhase other) (physicalField other)).2 edge := by
  rw [actualLocalUpdate_field, actualLocalUpdate_field,
    localSelected_congr_near center side forward hagree,
    physicalField_congr_near center hagree edge he]

theorem actualPhysicalUpdate_outside (center : ℕ) (side forward : Bool) (state : PhysicalState)
    (coordinate : ℕ) (hout : ¬ Near center coordinate) :
    actualPhysicalUpdate center side forward state coordinate = state coordinate := by
  have hencode := congrFun (encodePhysical_projections state) coordinate
  apply Eq.trans _ hencode
  apply ColumnState.ext
  · funext row
    change changedPhase center side forward (physicalPhase state)
      (2 * coordinate + if row then 1 else 0) = physicalPhase state
      (2 * coordinate + if row then 1 else 0)
    unfold changedPhase
    apply Function.update_of_ne
    have hne : coordinate ≠ center := by intro h; subst coordinate; exact hout ⟨by omega, by omega⟩
    cases side <;> cases row <;> simp <;> omega
  · change decide ((actualLocalUpdate center side forward (physicalPhase state) (physicalField state)).2
      (3 * coordinate) = b) = decide (physicalField state (3 * coordinate) = b)
    rw [actualLocalUpdate_field_outside center side forward _ _ _ (by simpa using hout)]
  · funext row
    change decide ((actualLocalUpdate center side forward (physicalPhase state) (physicalField state)).2
      (3 * coordinate + if row then 2 else 1) = b) =
      decide (physicalField state (3 * coordinate + if row then 2 else 1) = b)
    have hcol : (3 * coordinate + if row then 2 else 1) / 3 = coordinate := by cases row <;> simp <;> omega
    rw [actualLocalUpdate_field_outside center side forward _ _ _ (by simpa only [hcol] using hout)]

theorem actualPhysicalUpdate_reads (center : ℕ) (side forward : Bool) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (coordinate : ℕ) (hc : Near center coordinate) :
    actualPhysicalUpdate center side forward state coordinate =
      actualPhysicalUpdate center side forward other coordinate := by
  apply ColumnState.ext
  · funext row
    exact changedPhase_congr_near center side forward hagree _ (by simpa only [address_column] using hc)
  · change decide ((actualLocalUpdate center side forward (physicalPhase state) (physicalField state)).2
      (3 * coordinate) = b) = decide ((actualLocalUpdate center side forward (physicalPhase other)
        (physicalField other)).2 (3 * coordinate) = b)
    rw [actualLocalUpdate_field_congr_near center side forward hagree _ (by simpa using hc)]
  · funext row
    change decide ((actualLocalUpdate center side forward (physicalPhase state) (physicalField state)).2
      (3 * coordinate + if row then 2 else 1) = b) =
      decide ((actualLocalUpdate center side forward (physicalPhase other) (physicalField other)).2
        (3 * coordinate + if row then 2 else 1) = b)
    have hcol : (3 * coordinate + if row then 2 else 1) / 3 = coordinate := by cases row <;> simp <;> omega
    rw [actualLocalUpdate_field_congr_near center side forward hagree _ (by simpa only [hcol] using hc)]

theorem incidentNat_footprint (center : ℕ) (side : Bool) (edge : ℕ)
    (hincident : edge ∈ incidentNat (2 * center + if side then 1 else 0)) :
    Near center (edge / 3) ∧ Near center (leftNat edge / 2) ∧
      Near center (rightNat edge / 2) := by
  rw [mem_incidentNat] at hincident
  unfold leftNat rightNat at *
  unfold Near
  cases side <;> simp only [Bool.false_eq_true, if_false, if_true] at * <;>
    split_ifs at * <;> omega

theorem localAddressRate_reads (center : ℕ) (side forward : Bool) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate) :
    localAddressRate center side forward state = localAddressRate center side forward other := by
  unfold localAddressRate localIncidentIncrement
  congr 5
  apply Finset.sum_congr rfl
  intro edge he
  have hf := incidentNat_footprint center side edge he
  rw [physicalField_congr_near center hagree edge hf.1,
    physicalPhase_congr_near center hagree _ hf.2.1,
    physicalPhase_congr_near center hagree _ hf.2.2,
    changedPhase_congr_near center side forward hagree _ hf.2.1,
    changedPhase_congr_near center side forward hagree _ hf.2.2]

def localCoordinates (center : ℕ) (state : PhysicalState) : Fin 3 → ColumnState :=
  fun index => if index = 0 then state (center - 1)
    else if index = 1 then state center else state (center + 1)

def localRepresentative (center : ℕ) (block : Fin 3 → ColumnState) : PhysicalState :=
  fun coordinate => if coordinate + 1 = center then block 0
    else if coordinate = center then block 1 else block 2

theorem localRepresentative_agrees (center : ℕ) (state : PhysicalState) (coordinate : ℕ)
    (hc : Near center coordinate) :
    localRepresentative center (localCoordinates center state) coordinate = state coordinate := by
  by_cases hprev : coordinate + 1 = center
  · simp [localRepresentative, localCoordinates, hprev, show center - 1 = coordinate by omega]
  · by_cases heq : coordinate = center
    · simp [localRepresentative, localCoordinates, hprev, heq]
    · have hnext : center + 1 = coordinate := by rcases hc with ⟨_, _⟩; omega
      simp [localRepresentative, localCoordinates, hprev, heq, hnext]

theorem measurable_localCoordinates (center : ℕ) :
    Measurable (localCoordinates center) := by
  apply measurable_pi_lambda
  intro index
  unfold localCoordinates
  split_ifs <;> exact measurable_pi_apply _

theorem measurable_of_local {Target : Type*} [MeasurableSpace Target]
    (center : ℕ) (f : PhysicalState → Target)
    (hf : ∀ state other, (∀ coordinate, Near center coordinate → state coordinate = other coordinate) →
      f state = f other) : Measurable f := by
  have h : Measurable (fun block : Fin 3 → ColumnState => f (localRepresentative center block)) :=
    Measurable.of_discrete
  convert h.comp (measurable_localCoordinates center) using 1
  funext state
  exact (hf _ _ (localRepresentative_agrees center state)).symm

theorem measurable_localAddressRate (center : ℕ) (side forward : Bool) :
    Measurable (localAddressRate center side forward) :=
  measurable_of_local center _ (fun _ _ h => localAddressRate_reads center side forward h)

theorem measurable_actualPhysicalUpdate (center : ℕ) (side forward : Bool) :
    Measurable (actualPhysicalUpdate center side forward) := by
  apply measurable_pi_lambda
  intro coordinate
  by_cases hc : Near center coordinate
  · exact measurable_of_local center _
      (fun _ _ h => actualPhysicalUpdate_reads center side forward h coordinate hc)
  · have heq : (fun state => actualPhysicalUpdate center side forward state coordinate) =
        (fun state : PhysicalState => state coordinate) := by
      funext state
      exact actualPhysicalUpdate_outside center side forward state coordinate hc
    rw [heq]
    exact measurable_pi_apply _

/-- Labels 0,1,2,3 are respectively lower-backward, lower-forward,
upper-backward and upper-forward. -/
def labelSide (label : Fin 4) : Bool := decide (label.val / 2 = 1)
def labelForward (label : Fin 4) : Bool := decide (label.val % 2 = 1)

def markedPhysicalUpdate (center : ℕ) (mark : Fin 4 × ℝ) (state : PhysicalState) : PhysicalState :=
  if mark.2 ≤ localAddressRate center (labelSide mark.1) (labelForward mark.1) state / rateUpper
  then actualPhysicalUpdate center (labelSide mark.1) (labelForward mark.1) state else state

theorem markedPhysicalUpdate_outside (center : ℕ) (mark : Fin 4 × ℝ) (state : PhysicalState)
    (coordinate : ℕ) (hc : ¬ Near center coordinate) :
    markedPhysicalUpdate center mark state coordinate = state coordinate := by
  unfold markedPhysicalUpdate
  split_ifs
  · exact actualPhysicalUpdate_outside center _ _ state coordinate hc
  · rfl

theorem markedPhysicalUpdate_reads (center : ℕ) (mark : Fin 4 × ℝ) {state other : PhysicalState}
    (hagree : ∀ coordinate, Near center coordinate → state coordinate = other coordinate)
    (coordinate : ℕ) (hc : Near center coordinate) :
    markedPhysicalUpdate center mark state coordinate = markedPhysicalUpdate center mark other coordinate := by
  unfold markedPhysicalUpdate
  rw [localAddressRate_reads center _ _ hagree]
  split_ifs
  · exact actualPhysicalUpdate_reads center _ _ hagree coordinate hc
  · exact hagree coordinate hc

theorem measurable_markedPhysicalUpdate (center : ℕ) :
    Measurable (fun pair : (Fin 4 × ℝ) × PhysicalState =>
      markedPhysicalUpdate center pair.1 pair.2) := by
  have hfixed (label : Fin 4) : Measurable
      (fun pair : ℝ × PhysicalState => markedPhysicalUpdate center (label, pair.1) pair.2) := by
    have hr : Measurable (fun pair : ℝ × PhysicalState =>
        localAddressRate center (labelSide label) (labelForward label) pair.2 / rateUpper) :=
      ((measurable_localAddressRate center (labelSide label) (labelForward label)).comp
        measurable_snd).div_const rateUpper
    have ha : Measurable (fun pair : ℝ × PhysicalState =>
        actualPhysicalUpdate center (labelSide label) (labelForward label) pair.2) :=
      (measurable_actualPhysicalUpdate center (labelSide label) (labelForward label)).comp measurable_snd
    exact Measurable.ite (measurableSet_le measurable_fst hr) ha measurable_snd
  have h : Measurable (fun pair : Fin 4 × (ℝ × PhysicalState) =>
      markedPhysicalUpdate center (pair.1, pair.2.1) pair.2.2) :=
    measurable_from_prod_countable_right hfixed
  exact h.comp (measurable_fst.fst.prodMk
    (measurable_fst.snd.prodMk measurable_snd))

theorem mem_finiteMask_iff_role {m : ℕ} (k : Fin m) (edge : Fin (3 * m + 1)) :
    edge ∈ finiteMask k ↔ ∃ role : Fin 4, edge.val = 3 * k.val + role.val := by
  rw [finiteMask, Finset.mem_image]
  constructor
  · rintro ⟨role, _, rfl⟩
    exact ⟨role, rfl⟩
  · rintro ⟨role, hrole⟩
    exact ⟨role, Finset.mem_univ _, Fin.ext hrole.symm⟩

theorem finiteReady_iff_infiniteReady (m : ℕ) (hm : 0 < m) (k : Fin m) (field : InfiniteField) :
    (∀ edge ∈ (finiteGeometry m hm).mask k, field edge.val = taskBaseNat k.val) ↔
      infiniteReady k.val field := by
  constructor
  · intro h role
    exact h (maskEdge k role) (Finset.mem_image.mpr ⟨role, Finset.mem_univ _, rfl⟩)
  · intro h edge he
    obtain ⟨role, hrole⟩ := (mem_finiteMask_iff_role k edge).mp he
    simpa only [hrole] using h role

theorem finiteAligned_iff_infiniteAligned (m : ℕ) (hm : 0 < m) (k : Fin m) (phase : InfinitePhase) :
    LocalAligned (finiteGeometry m hm) k (fun vertex => phase vertex.val) ↔ infiniteAligned k.val phase := by
  constructor
  · intro h role
    have hh := h (maskEdge k role) (Finset.mem_image.mpr ⟨role, Finset.mem_univ _, rfl⟩)
    simpa [phaseVector, finitePhaseVector, finiteGeometry, finiteLeft, finiteRight, maskEdge] using hh
  · intro h edge he
    obtain ⟨role, hrole⟩ := (mem_finiteMask_iff_role k edge).mp he
    change Real.cos (cyclicPhaseValue (dyadicResolution 0) (phase (leftNat edge.val)) -
      cyclicPhaseValue (dyadicResolution 0) (phase (rightNat edge.val))) = _
    simpa only [hrole] using h role

theorem observedMaskEuler_restrict_displacement (m : ℕ) (hm : 0 < m)
    (k : Fin m) (phase : InfinitePhase) (field : InfiniteField)
    (hready : infiniteReady k.val field) (haligned : infiniteAligned k.val phase) :
    (fun edge : Fin (3 * m + 1) => observedMaskEuler k.val phase field edge.val) =
      fun edge => field edge.val +
        if edge ∈ (finiteGeometry m hm).mask k then taskSignNat k.val * d else 0 := by
  funext edge
  rw [observedMaskEuler_eq k.val phase field hready haligned]
  change (if ∃ role : Fin 4, edge.val = 3 * k.val + role.val
      then taskBaseNat (k.val + 1) else field edge.val) =
    field edge.val + if edge ∈ finiteMask k then taskSignNat k.val * d else 0
  by_cases he : edge ∈ finiteMask k
  · obtain ⟨role, hrole⟩ := (mem_finiteMask_iff_role k edge).mp he
    have hlevel : field edge.val = taskBaseNat k.val := by simpa only [hrole] using hready role
    rw [if_pos ⟨role, hrole⟩, if_pos he, hlevel, taskBaseNat_succ]
  · have hex : ¬ ∃ role : Fin 4, edge.val = 3 * k.val + role.val :=
      fun h => he ((mem_finiteMask_iff_role k edge).mpr h)
    rw [if_neg hex, if_neg he, add_zero]

/-- Full finite coupling-matrix transport of the literal observed scalar fold. -/
theorem maskCLREuler_restrict_observed (m : ℕ) (hm : 0 < m)
    (k : Fin m) (phase : InfinitePhase) (field : InfiniteField)
    (hready : infiniteReady k.val field) (haligned : infiniteAligned k.val phase) :
    maskCLREuler (finiteGeometry m hm) k (fun vertex => phase vertex.val)
      (edgeField (finiteGeometry m hm) (fun edge => field edge.val)) =
    edgeField (finiteGeometry m hm) (fun edge => observedMaskEuler k.val phase field edge.val) := by
  have hr : ∀ edge ∈ (finiteGeometry m hm).mask k,
      edgeField (finiteGeometry m hm) (fun edge => field edge.val)
        ((finiteGeometry m hm).left edge) ((finiteGeometry m hm).right edge) = taskBaseNat k.val := by
    intro edge he
    rw [edgeField_forward]
    exact (finiteReady_iff_infiniteReady m hm k field).mpr hready edge he
  have ha := (finiteAligned_iff_infiniteAligned m hm k phase).mpr haligned
  apply couplingVec_injective
  rw [maskCLREuler_selected_displacement (finiteGeometry m hm) k (fun vertex => phase vertex.val)
    (edgeField (finiteGeometry m hm) (fun edge => field edge.val)) (edgeField_symmetric _ _) hr ha]
  rw [couplingVec_edgeField, couplingVec_edgeField,
    observedMaskEuler_restrict_displacement m hm k phase field hready haligned,
    fieldVector_add, fieldVector_mask]

theorem finiteIncident_image (m : ℕ) (site : Fin (2 * m + 2)) :
    (Finset.univ.filter (fun edge : Fin (3 * m + 1) =>
      finiteLeft edge = site ∨ finiteRight edge = site)).image Fin.val =
      (incidentNat site.val).filter (fun edge => edge < 3 * m + 1) := by
  ext edge
  simp only [Finset.mem_image, Finset.mem_filter, Finset.mem_univ, true_and, mem_incidentNat]
  constructor
  · rintro ⟨e, he, rfl⟩
    refine ⟨?_, e.isLt⟩
    simpa only [finiteLeft, finiteRight, Fin.ext_iff] using he
  · rintro ⟨he, hlt⟩
    refine ⟨⟨edge, hlt⟩, ?_, rfl⟩
    simpa only [finiteLeft, finiteRight, Fin.ext_iff] using he

theorem sum_finiteIncident_reindex (m : ℕ) (site : Fin (2 * m + 2)) (f : ℕ → ℝ) :
    (∑ edge ∈ Finset.univ.filter (fun edge : Fin (3 * m + 1) =>
      finiteLeft edge = site ∨ finiteRight edge = site), f edge.val) =
    ∑ edge ∈ (incidentNat site.val).filter (fun edge => edge < 3 * m + 1), f edge := by
  rw [← finiteIncident_image m site, Finset.sum_image (fun _ _ _ _ h => Fin.val_injective h)]

theorem incidentNat_edge_lt (m vertex edge : ℕ) (hinterior : vertex / 2 < m)
    (he : edge ∈ incidentNat vertex) : edge < 3 * m + 1 := by
  have hh := incident_edge_values edge vertex ((mem_incidentNat edge vertex).mp he)
  have hmod := Nat.mod_lt vertex (by omega : 0 < 2)
  simp only [Finset.mem_insert, Finset.mem_singleton] at hh
  omega

theorem incidentNat_filter_interior (m vertex : ℕ) (hinterior : vertex / 2 < m) :
    (incidentNat vertex).filter (fun edge => edge < 3 * m + 1) = incidentNat vertex := by
  apply Finset.filter_eq_self.mpr
  intro edge he
  exact incidentNat_edge_lt m vertex edge hinterior he

/-- The finite boundary uses exactly its present edges; no outgoing ghost rails. -/
def truncatedLocalIncidentIncrement (m vertex : ℕ) (before after : InfinitePhase)
    (field : InfiniteField) : ℝ :=
  2 * ∑ edge ∈ (incidentNat vertex).filter (fun edge => edge < 3 * m + 1), field edge *
    (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge))) -
    Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge))))

theorem finiteIncidentIncrement_eq_truncated (m : ℕ) (hm : 0 < m) (site : Fin (2 * m + 2))
    (before after : InfinitePhase) (field : InfiniteField) :
    finiteIncidentIncrement (finiteGeometry m hm) (fun edge => field edge.val)
      (fun vertex => before vertex.val) (fun vertex => after vertex.val) site =
      truncatedLocalIncidentIncrement m site.val before after field := by
  unfold finiteIncidentIncrement truncatedLocalIncidentIncrement
  change 2 * (∑ edge ∈ Finset.univ.filter (fun edge : Fin (3 * m + 1) =>
      finiteLeft edge = site ∨ finiteRight edge = site), field edge.val *
      (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge.val)) -
        cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge.val))) -
      Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge.val)) -
        cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge.val))))) = _
  congr 1
  exact sum_finiteIncident_reindex m site (fun edge => field edge *
    (Real.cos (cyclicPhaseValue (dyadicResolution 0) (before (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (before (rightNat edge))) -
    Real.cos (cyclicPhaseValue (dyadicResolution 0) (after (leftNat edge)) -
      cyclicPhaseValue (dyadicResolution 0) (after (rightNat edge)))))

theorem truncatedLocalIncidentIncrement_interior (m vertex : ℕ) (hinterior : vertex / 2 < m)
    (before after : InfinitePhase) (field : InfiniteField) :
    truncatedLocalIncidentIncrement m vertex before after field = localIncidentIncrement vertex before after field := by
  unfold truncatedLocalIncidentIncrement localIncidentIncrement
  rw [incidentNat_filter_interior m vertex hinterior]

open DyadicKuramotoGeneratorDynkinBinding

theorem infiniteAligned_changedPhase_nonincident_local (center front : ℕ) (side forward : Bool)
    (phase : InfinitePhase) (hc : center ≠ front) (hc1 : center ≠ front + 1) :
    infiniteAligned front (changedPhase center side forward phase) ↔ infiniteAligned front phase := by
  have hend (role : Fin 4) :
      leftNat (3 * front + role.val) ≠ (2 * center + if side then 1 else 0) ∧
      rightNat (3 * front + role.val) ≠ (2 * center + if side then 1 else 0) := by
    have hr := role.isLt
    unfold leftNat rightNat
    split_ifs <;> omega
  unfold infiniteAligned
  apply forall_congr'
  intro role
  simp only [changedPhase, Function.update_of_ne (hend role).1, Function.update_of_ne (hend role).2]

/-- Actual finite boundary: candidates outside the prefix are absent. -/
def truncatedSelected (m center : ℕ) (before after : InfinitePhase) (field : InfiniteField) : Option ℕ :=
  if center < m ∧ Trigger center before after field then some center
  else if 0 < center ∧ center - 1 < m ∧ Trigger (center - 1) before after field then some (center - 1)
  else none

theorem truncatedSelected_of_uniqueReady (m center front : ℕ) (hn : front < m)
    (side forward : Bool) (phase : InfinitePhase) (field : InfiniteField)
    (hready : ∀ k, k < m → (infiniteReady k field ↔ k = front))
    (hnot : ¬ infiniteAligned front phase) :
    truncatedSelected m center phase (changedPhase center side forward phase) field =
      if infiniteAligned front (changedPhase center side forward phase) then some front else none := by
  let after := changedPhase center side forward phase
  have hcurrent : (center < m ∧ Trigger center phase after field) ↔
      center = front ∧ infiniteAligned front after := by
    constructor
    · rintro ⟨hc, hr, ha⟩
      have he := (hready center hc).mp hr
      exact ⟨he, he ▸ ha⟩
    · rintro ⟨he, ha⟩
      subst center
      exact ⟨hn, (hready front hn).mpr rfl, ha⟩
  have hprevious : (0 < center ∧ center - 1 < m ∧ Trigger (center - 1) phase after field) ↔
      front + 1 = center ∧ infiniteAligned front after := by
    constructor
    · rintro ⟨hc, hk, hr, ha⟩
      have he := (hready (center - 1) hk).mp hr
      exact ⟨by omega, he ▸ ha⟩
    · rintro ⟨hc, ha⟩
      have hp : center - 1 = front := by omega
      refine ⟨by omega, by omega, ?_⟩
      rw [hp]
      exact ⟨(hready front hn).mpr rfl, ha⟩
  change (if center < m ∧ Trigger center phase after field then some center
    else if 0 < center ∧ center - 1 < m ∧ Trigger (center - 1) phase after field then some (center - 1)
    else none) = (if infiniteAligned front after then some front else none)
  simp only [hcurrent, hprevious]
  by_cases ha : infiniteAligned front after
  · have hi : center = front ∨ front + 1 = center := by
      by_contra h
      push_neg at h
      exact hnot ((infiniteAligned_changedPhase_nonincident_local center front side forward phase
        h.1 (Ne.symm h.2)).mp ha)
    rcases hi with hc | hc
    · simp [hc, ha]
    · have hp : center - 1 = front := by omega
      simp [hc, ha, hp]
  · simp [ha]

def truncatedLocalUpdate (m center : ℕ) (side forward : Bool) (phase : InfinitePhase) (field : InfiniteField) :
    InfinitePhase × InfiniteField :=
  let after := changedPhase center side forward phase
  (after, match truncatedSelected m center phase after field with
    | none => field
    | some k => observedMaskEuler k after field)

theorem finite_changedPhase_eq_indexed (m center : ℕ) (hc : center ≤ m) (side forward : Bool) (phase : InfinitePhase) :
    (fun v : Fin (2 * m + 2) => changedPhase center side forward phase v.val) =
      indexedCyclicNeighbor (dyadicResolution_positive 0) (fun v : Fin (2 * m + 2) => phase v.val)
        (⟨2 * center + (if side then 1 else 0), by split_ifs <;> omega⟩, forward) := by
  funext v
  cases forward <;>
    simp [changedPhase, indexedCyclicNeighbor, cyclicForwardConfiguration,
      cyclicBackwardConfiguration, Function.update_apply, Fin.ext_iff]

theorem finiteSharpGood_ready_iff (m : ℕ) (hm : 0 < m)
    (state : GadgetState (2 * m + 2) m m) (hadapted : GadgetAdapted (finiteGeometry m hm) state)
    (field : InfiniteField) (hbinary : BinaryField field)
    (hfield : preCoupling (gadgetLaw (finiteGeometry m hm)) state =
      edgeField (finiteGeometry m hm) (fun e => field e.val))
    (k : ℕ) (hk : k < m) : infiniteReady k field ↔ k = state.history.count := by
  let j : Fin m := ⟨k, hk⟩
  let bits : Fin (3 * m + 1) → Bool := fun e => decide (field e.val = b)
  have hbits : (fun e : Fin (3 * m + 1) => binaryLevel (bits e)) = (fun e => field e.val) := by
    funext e
    rcases hbinary e.val with h | h <;> simp [bits, h, binaryLevel, b_gt_a.ne, b_gt_a.ne']
  have hfieldbits : preCoupling (gadgetLaw (finiteGeometry m hm)) state =
      edgeField (finiteGeometry m hm) (fun e => binaryLevel (bits e)) :=
    hfield.trans (congrArg (edgeField (finiteGeometry m hm)) hbits.symm)
  have hhot : IsHot (finiteGeometry m hm) (preCoupling (gadgetLaw (finiteGeometry m hm)) state) j ↔
      j.val = state.history.count := by
    rw [hadapted, cascadeField_eq_scheduledField (finiteGeometry m hm) (by norm_num)
      state.history.count (ExactHistory.count_le_budget state.history)]
    exact scheduled_hot_iff (finiteGeometry m hm) (by norm_num) state.history.count
      (ExactHistory.count_le_budget state.history) j
  calc
    infiniteReady k field ↔ (∀ e ∈ (finiteGeometry m hm).mask j, field e.val = taskBaseNat j.val) :=
      (finiteReady_iff_infiniteReady m hm j field).symm
    _ ↔ IsHot (finiteGeometry m hm) (preCoupling (gadgetLaw (finiteGeometry m hm)) state) j := by
      rw [hfieldbits, binary_hot_iff_ready]
      apply forall_congr'
      intro e
      apply forall_congr'
      intro _
      rw [congrFun hbits e]
    _ ↔ k = state.history.count := hhot

/-- Exact original finite raw learner, including its genuine right boundary.
The unique-ready fact is derived from sharp-goodness, not supplied separately. -/
theorem localUpdate_finiteLaw_equiv (m : ℕ) (hm : 0 < m) (center : ℕ) (hc : center ≤ m)
    (side forward : Bool) (state : GadgetState (2 * m + 2) m m)
    (hgood : GadgetSharpGood (finiteGeometry m hm) state) (hactive : ¬ state.history.Terminal)
    (phase : InfinitePhase) (field : InfiniteField) (hbinary : BinaryField field)
    (hphase : state.phase = fun v => phase v.val)
    (hfield : preCoupling (gadgetLaw (finiteGeometry m hm)) state =
      edgeField (finiteGeometry m hm) (fun e => field e.val)) :
    let law := gadgetLaw (finiteGeometry m hm)
    let next : GadgetPhase (2 * m + 2) := fun v => changedPhase center side forward phase v.val
    let advanced := advance law (policyAt law state) state next
    (advanced.phase, preCoupling law advanced) =
      ((fun v : Fin (2 * m + 2) => (truncatedLocalUpdate m center side forward phase field).1 v.val),
       edgeField (finiteGeometry m hm) (fun e => (truncatedLocalUpdate m center side forward phase field).2 e.val)) := by
  let g := finiteGeometry m hm
  let law := gadgetLaw g
  let after := changedPhase center side forward phase
  let next : GadgetPhase (2 * m + 2) := fun v => after v.val
  let k := currentTask state hactive
  change ((advance law (policyAt law state) state next).phase,
    preCoupling law (advance law (policyAt law state) state next)) = _
  have hn : state.history.count < m := ExactHistory.count_lt_budget_of_not_terminal state.history hactive
  have hp : policyAt law state = some k := gadgetPolicy_current g (by norm_num) hgood.1 hactive
  have hready : ∀ j, j < m → (infiniteReady j field ↔ j = state.history.count) :=
    fun j hj => finiteSharpGood_ready_iff m hm state hgood.1 field hbinary hfield j hj
  have hnot : ¬ infiniteAligned state.history.count phase := by
    intro ha
    apply hgood.2 hactive
    rw [hphase]
    exact (finiteAligned_iff_infiniteAligned m hm k phase).mpr ha
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0) state.phase next := by
    rw [hphase]
    change CyclicNearestNeighborMove (dyadicResolution_positive 0) (fun v : Fin (2 * m + 2) => phase v.val)
      (fun v => changedPhase center side forward phase v.val)
    rw [finite_changedPhase_eq_indexed m center hc side forward phase]
    exact indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  have hself : next ≠ state.phase := (Classical.choose_spec hmove).1.symm
  have haiff : law.admissible (preCoupling law state) (policyAt law state) state.phase next ↔
      infiniteAligned state.history.count after := by
    rw [hp]
    constructor
    · intro ha
      exact (finiteAligned_iff_infiniteAligned m hm k after).mp ha.2.1
    · intro ha
      exact ⟨hp, (finiteAligned_iff_infiniteAligned m hm k after).mpr ha, hmove⟩
  have hresult : truncatedLocalUpdate m center side forward phase field =
      (after, if infiniteAligned state.history.count after then
        observedMaskEuler state.history.count after field else field) := by
    dsimp only [truncatedLocalUpdate]
    rw [truncatedSelected_of_uniqueReady m center state.history.count hn side forward phase field hready hnot]
    split_ifs <;> rfl
  rw [hresult]
  apply Prod.ext
  · exact advance_phase_of_not_terminal law (policyAt law state) state next hactive
  · change preCoupling law (advance law (policyAt law state) state next) =
      edgeField g (fun e => (if infiniteAligned state.history.count after
        then observedMaskEuler state.history.count after field else field) e.val)
    by_cases ha : infiniteAligned state.history.count after
    · rw [if_pos ha, preCoupling_advance_of_actual law (policyAt law state) state next
        hactive hself rfl (haiff.mpr ha)]
      change gadgetActuator g (preCoupling law state) (policyAt law state) state.phase next = _
      rw [hp]
      change maskCLREuler g k next (preCoupling law state) = _
      rw [hfield]
      exact maskCLREuler_restrict_observed m hm k after field
        ((hready state.history.count hn).mpr rfl) ha
    · rw [if_neg ha, preCoupling_advance_of_inadmissible law (policyAt law state) state next
        hactive hself (fun h => ha (haiff.mp h))]
      exact hfield

def truncatedLocalAddressRate (m center : ℕ) (side forward : Bool) (state : PhysicalState) : ℝ :=
  ratePrefactor * Real.exp (-truncatedLocalIncidentIncrement m
    (2 * center + if side then 1 else 0) (physicalPhase state)
    (changedPhase center side forward (physicalPhase state)) (physicalField state) / 2)

/-- The original finite rate, including its genuine right boundary; interior rates
agree with the infinite local rate. The ordered-pair factor two is retained. -/
theorem localRates_finiteLaw_equiv_and_bounds (m : ℕ) (hm : 0 < m)
    (center : ℕ) (hc : center ≤ m) (side forward : Bool) (state : PhysicalState) :
    (gadgetRates (edgeField (finiteGeometry m hm) (fun e => physicalField state e.val))).rate
      (fun v => physicalPhase state v.val)
      (fun v => changedPhase center side forward (physicalPhase state) v.val) =
      truncatedLocalAddressRate m center side forward state ∧
    rateLower ≤ truncatedLocalAddressRate m center side forward state ∧
    truncatedLocalAddressRate m center side forward state ≤ rateUpper ∧
    (center < m → truncatedLocalAddressRate m center side forward state =
      localAddressRate center side forward state) := by
  let site : Fin (2 * m + 2) := ⟨2 * center + if side then 1 else 0, by
    cases side <;> simp <;> omega⟩
  have hmove : CyclicNearestNeighborMove (dyadicResolution_positive 0)
      (fun v : Fin (2*m+2) => physicalPhase state v.val)
      (fun v => changedPhase center side forward (physicalPhase state) v.val) := by
    rw [finite_changedPhase_eq_indexed m center hc side forward]
    exact indexedCyclicNeighbor_allowed (by norm_num [dyadicResolution]) _ _
  have hother : ∀ i : Fin (2*m+2), i ≠ site → physicalPhase state i.val =
      changedPhase center side forward (physicalPhase state) i.val := by
    intro i hi
    have hv : i.val ≠ 2 * center + if side then 1 else 0 := by
      intro h
      exact hi (Fin.ext h)
    simp only [changedPhase, Function.update_of_ne hv]
  have h := finiteBinary_rawRate_eq_and_bounds (finiteGeometry m hm)
    (fun e => physicalBit state e.val) hmove site hother
  change _ = ratePrefactor * Real.exp (-finiteIncidentIncrement (finiteGeometry m hm)
    (fun e => physicalField state e.val) (fun v => physicalPhase state v.val)
    (fun v => changedPhase center side forward (physicalPhase state) v.val) site / 2) ∧ _ at h
  rw [finiteIncidentIncrement_eq_truncated] at h
  change _ = truncatedLocalAddressRate m center side forward state ∧ _ at h
  refine ⟨h.1, ?_, ?_, ?_⟩
  · exact h.1 ▸ h.2.1
  · exact h.1 ▸ h.2.2
  · intro hinterior
    unfold truncatedLocalAddressRate localAddressRate
    rw [truncatedLocalIncidentIncrement_interior m _ (by rwa [address_column])]

def ambientControlGeometry := finiteGeometry 3 (by decide)
def ambientNearField (edge : ℕ) : ℝ := binaryLevel (decide (edge=6))
def ambientExtraField (_edge : ℕ) : ℝ := a
def ambientControlPhase (vertex : ℕ) : SizeParametricStarChainJointAdaptiveProcess.Phase := if vertex=0 then 1 else 0
def ambientNearCoupling := edgeField ambientControlGeometry (fun edge => ambientNearField edge.val)
def ambientExtraCoupling := edgeField ambientControlGeometry (fun edge => ambientExtraField edge.val)
theorem ambientControl_phase_step : changedPhase 0 false false ambientControlPhase=(fun _ => 0) := by
  funext vertex
  by_cases hv : vertex=0
  · subst vertex
    norm_num [changedPhase,ambientControlPhase,cyclicPred,dyadicResolution]
  · simp [changedPhase,ambientControlPhase,hv,Function.update_of_ne hv]
theorem ambientControl_nonaligned : ¬ infiniteAligned 0 ambientControlPhase := by
  intro h
  have he := h (0 : Fin 4)
  norm_num [leftNat,rightNat,ambientControlPhase,taskAlignmentNat,taskEven,cyclicPhaseValue,dyadicResolution] at he
  rw [show 2*Real.pi/4=Real.pi/2 by ring,Real.cos_pi_div_two] at he
  norm_num at he
theorem ambientControl_after_aligned : infiniteAligned 0 (changedPhase 0 false false ambientControlPhase) := by
  rw [ambientControl_phase_step]
  intro role
  simp [cyclicPhaseValue,taskAlignmentNat,taskEven]
theorem ambientNear_hot_zero : IsHot ambientControlGeometry ambientNearCoupling 0 := by
  apply (binary_hot_iff_ready ambientControlGeometry (fun edge : Fin 10 => decide (edge.val=6)) 0).mpr
  intro edge he
  have hh := (mem_finiteMask (0 : Fin 3) edge).mp he
  have hne : edge.val≠6 := by omega
  simp [ambientNearField,binaryLevel,hne,taskBaseNat,taskEven]
theorem ambientNear_selector : selectUniqueHot ambientControlGeometry ambientNearCoupling=some 0 := by
  apply selectUniqueHot_eq_some _ _ 0 ambientNear_hot_zero
  intro k hk
  fin_cases k
  · rfl
  · have h := (binary_hot_iff_ready ambientControlGeometry (fun edge : Fin 10 => decide (edge.val=6)) 1).mp hk
      (3 : Fin 10) (by decide)
    simp [binaryLevel,taskBaseNat,taskEven,b_gt_a.ne] at h
  · have h := (binary_hot_iff_ready ambientControlGeometry (fun edge : Fin 10 => decide (edge.val=6)) 2).mp hk
      (6 : Fin 10) (by decide)
    simp [binaryLevel,taskBaseNat,taskEven,b_gt_a.ne'] at h
theorem ambientExtra_hot (k : Fin 3) (hk : taskEven k.val) : IsHot ambientControlGeometry ambientExtraCoupling k := by
  apply (binary_hot_iff_ready ambientControlGeometry (fun _ : Fin 10 => false) k).mpr
  intro edge he
  simp [binaryLevel,taskBaseNat,hk]
theorem ambientExtra_selector : selectUniqueHot ambientControlGeometry ambientExtraCoupling=none := by
  have hn : ¬ ∃! k,IsHot ambientControlGeometry ambientExtraCoupling k := by
    rintro ⟨k,hk,hu⟩
    have h0 := hu 0 (ambientExtra_hot 0 (by decide))
    have h2 := hu 2 (ambientExtra_hot 2 (by decide))
    exact (by decide : (0 : Fin 3)≠2) (h0.trans h2.symm)
  simp only [BoundedDegreeLearningGadgets.selectUniqueHot,dif_neg hn]
theorem ambientControl_localSelected :
    localSelected 0 ambientControlPhase (changedPhase 0 false false ambientControlPhase) ambientNearField=some 0 ∧
    localSelected 0 ambientControlPhase (changedPhase 0 false false ambientControlPhase) ambientExtraField=some 0 := by
  have ha := ambientControl_after_aligned
  have hr : infiniteReady 0 ambientNearField := by
    intro role
    have hne : 3*0+role.val≠6 := by have := role.isLt; omega
    simp only [Nat.mul_zero,Nat.zero_add] at hne
    simp [ambientNearField,binaryLevel,hne,taskBaseNat,taskEven]
  have hr' : infiniteReady 0 ambientExtraField := by intro role; simp [ambientExtraField,taskBaseNat,taskEven]
  constructor
  · simp only [localSelected,if_pos (show Trigger 0 ambientControlPhase
      (changedPhase 0 false false ambientControlPhase) ambientNearField from ⟨hr,ha⟩)]
  · simp only [localSelected,if_pos (show Trigger 0 ambientControlPhase
      (changedPhase 0 false false ambientControlPhase) ambientExtraField from ⟨hr',ha⟩)]
theorem ambientExtra_actual_write : (actualLocalUpdate 0 false false ambientControlPhase ambientExtraField).2 0≠ambientExtraField 0 := by
  rw [actualLocalUpdate_field,ambientControl_localSelected.2]
  have he : ∃ role : Fin 4,(0 : ℕ)=3*0+role.val := ⟨0,rfl⟩
  simp only [if_pos he]
  simpa [ambientExtraField,taskBaseNat,taskEven] using b_gt_a.ne'
def AmbientDistantControl : Prop :=
  BinaryField ambientNearField ∧ BinaryField ambientExtraField ∧
  (∀ edge,edge<6 → ambientNearField edge=ambientExtraField edge) ∧
  ambientNearField 6≠ambientExtraField 6 ∧
  infiniteReady 2 ambientExtraField ∧ ¬ infiniteReady 2 ambientNearField ∧
  (¬ ∃! k : ℕ,infiniteReady k ambientExtraField) ∧ ¬ infiniteAligned 0 ambientControlPhase ∧
  localSelected 0 ambientControlPhase (changedPhase 0 false false ambientControlPhase) ambientNearField=some 0 ∧
  localSelected 0 ambientControlPhase (changedPhase 0 false false ambientControlPhase) ambientExtraField=some 0 ∧
  selectUniqueHot ambientControlGeometry ambientNearCoupling=some 0 ∧
  selectUniqueHot ambientControlGeometry ambientExtraCoupling=none ∧
  (actualLocalUpdate 0 false false ambientControlPhase ambientExtraField).2 0≠ambientExtraField 0
theorem ambient_distant_hot_control : AmbientDistantControl := by
  refine ⟨?_,?_,?_,?_,?_,?_,?_,ambientControl_nonaligned,ambientControl_localSelected.1,
    ambientControl_localSelected.2,ambientNear_selector,ambientExtra_selector,ambientExtra_actual_write⟩
  · intro edge
    by_cases he : edge=6 <;> simp [ambientNearField,binaryLevel,he]
  · intro edge; exact Or.inl rfl
  · intro edge he
    have hne : edge≠6 := by omega
    simp [ambientNearField,ambientExtraField,binaryLevel,hne]
  · simpa [ambientNearField,ambientExtraField,binaryLevel] using b_gt_a.ne'
  · intro role; simp [ambientExtraField,taskBaseNat,taskEven]
  · intro h
    have he := h (0 : Fin 4)
    simp [ambientNearField,binaryLevel,taskBaseNat,taskEven,b_gt_a.ne'] at he
  · rintro ⟨k,hk,hu⟩
    have h0 : infiniteReady 0 ambientExtraField := by intro role; simp [ambientExtraField,taskBaseNat,taskEven]
    have h2 : infiniteReady 2 ambientExtraField := by intro role; simp [ambientExtraField,taskBaseNat,taskEven]
    have hz := hu 0 h0
    have ht := hu 2 h2
    omega
open TwoSquareLocalLearning in
theorem ambient_locality_controls : AmbientDistantControl ∧
    (¬ GadgetSharpGood geometry ambientState ∧ (5 : Fin 6) ∉ support geometry 0 ∧
      CyclicNearestNeighborMove (dyadicResolution_positive 0) ambientState.phase ambientAfter ∧
      ambientNext.history.count=1 ∧ 0<policyRow law ambientState ambientNext ∧
      ¬ GadgetMarked geometry ambientState ambientNext ∧
      gadgetProfile geometry 0 ambientNext.phase=gadgetProfile geometry 0 ambientState.phase) :=
  ⟨ambient_distant_hot_control,twoSquare_ambient_alignedOutside_control⟩

end
end SquareChainLocalLearning
end Foundation.Rung0
