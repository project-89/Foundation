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

end
end SquareChainLocalLearning
end Foundation.Rung0
