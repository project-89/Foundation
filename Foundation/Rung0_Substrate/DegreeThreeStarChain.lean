/-
Rung 0 -- the size-parametric degree-three star-chain geometry.

For `m >= 1`, the carrier has `2m+2` sites and `m` three-bond masks.  The
positive support is the caterpillar tree

  0--1--3--5--...--(2m+1)
     |  |  |
     2  4  6

so mask `k` contains the left connector, private spoke, and right connector
at center `2k+1`.  Adjacent masks share exactly one reciprocal bond;
nonadjacent masks are orthogonal.

This file proves geometry only.  It contains no target table, selector,
post-state, CLR trajectory, learning conclusion, or runtime receipt.
-/
import Foundation.Rung0_Substrate.CLRCouplingFieldDynamics
import Mathlib.Combinatorics.SimpleGraph.Acyclic

namespace Foundation.Rung0

open Foundation.Meta InnerProductSpace
open CLRCouplingFieldDynamics

namespace DegreeThreeStarChain

noncomputable section

/-- The physical carrier for `m` degree-three masks. -/
abbrev Site (m : ℕ) := Fin (2 * m + 2)

/-- The `m` plastic masks. -/
abbrev Task (m : ℕ) := Fin m

/-- There are `m+1` spine connectors and `m` private spokes. -/
abbrev Connector (m : ℕ) := Fin (m + 1)
abbrev EdgeCode (m : ℕ) := Connector m ⊕ Task m

/-- A role-coded carrier used to prove that every physical site is owned:
one left boundary, `m` center/spoke pairs, and one right boundary. -/
abbrev SiteCode (m : ℕ) := Fin 1 ⊕ ((Fin m × Fin 2) ⊕ Fin 1)

/-- Exact role-preserving enumeration of the `2m+2` physical sites. -/
def siteEquiv (m : ℕ) : SiteCode m ≃ Site m :=
  ((Equiv.sumCongr (Equiv.refl (Fin 1))
      ((Equiv.sumCongr finProdFinEquiv (Equiv.refl (Fin 1))).trans
        finSumFinEquiv)).trans
    finSumFinEquiv).trans
      (finCongr (by omega))

/-- Left boundary of the connector spine. -/
def leftBoundary (m : ℕ) : Site m := ⟨0, by omega⟩

/-- Right boundary of the connector spine. -/
def rightBoundary (m : ℕ) : Site m := ⟨2 * m + 1, by omega⟩

/-- Left endpoint of connector `j`.  Truncated subtraction is intentional:
connector zero is `0--1`. -/
def connectorLeft {m : ℕ} (j : Connector m) : Site m :=
  ⟨2 * j.val - 1, by omega⟩

/-- Right endpoint of connector `j`. -/
def connectorRight {m : ℕ} (j : Connector m) : Site m :=
  ⟨2 * j.val + 1, by omega⟩

/-- Center site of task `k`. -/
def center {m : ℕ} (k : Task m) : Site m :=
  ⟨2 * k.val + 1, by omega⟩

/-- Private spoke site of task `k`. -/
def spoke {m : ℕ} (k : Task m) : Site m :=
  ⟨2 * k.val + 2, by omega⟩

/-- Left arm endpoint of task `k`. -/
def leftArm {m : ℕ} (k : Task m) : Site m :=
  connectorLeft k.castSucc

/-- Right arm endpoint of task `k`. -/
def rightArm {m : ℕ} (k : Task m) : Site m :=
  connectorRight k.succ

@[simp] theorem connectorLeft_zero {m : ℕ} :
    connectorLeft (0 : Connector m) = leftBoundary m := by
  apply Fin.ext
  simp [connectorLeft, leftBoundary]

@[simp] theorem connectorRight_last {m : ℕ} :
    connectorRight (Fin.last m : Connector m) = rightBoundary m := by
  apply Fin.ext
  simp [connectorRight, rightBoundary]

@[simp] theorem connectorRight_castSucc {m : ℕ} (k : Task m) :
    connectorRight k.castSucc = center k := by
  apply Fin.ext
  rfl

@[simp] theorem connectorLeft_succ {m : ℕ} (k : Task m) :
    connectorLeft k.succ = center k := by
  apply Fin.ext
  simp [connectorLeft, center]
  omega

theorem connector_endpoints_ne {m : ℕ} (j : Connector m) :
    connectorLeft j ≠ connectorRight j := by
  apply Fin.ne_of_val_ne
  simp only [connectorLeft, connectorRight]
  omega

theorem center_ne_spoke {m : ℕ} (k : Task m) : center k ≠ spoke k := by
  apply Fin.ne_of_val_ne
  simp only [center, spoke]
  omega

theorem leftArm_ne_center {m : ℕ} (k : Task m) : leftArm k ≠ center k := by
  rw [leftArm, ← connectorRight_castSucc]
  exact connector_endpoints_ne k.castSucc

theorem center_ne_rightArm {m : ℕ} (k : Task m) : center k ≠ rightArm k := by
  rw [rightArm, ← connectorLeft_succ]
  exact connector_endpoints_ne k.succ

/-- The unordered physical edge named by an edge code. -/
def edgeOf {m : ℕ} : EdgeCode m → Sym2 (Site m)
  | .inl j => s(connectorLeft j, connectorRight j)
  | .inr k => s(center k, spoke k)

theorem edgeOf_injective {m : ℕ} : Function.Injective (edgeOf (m := m)) := by
  intro e f hef
  rcases e with e | e <;> rcases f with f | f
  · have h := Sym2.eq_iff.mp hef
    rcases h with h | h
    · have hv := congrArg Fin.val h.2
      simp only [connectorRight] at hv
      have : e = f := Fin.ext (by omega)
      simp [this]
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [connectorLeft, connectorRight] at h₁ h₂
      omega
  · have h := Sym2.eq_iff.mp hef
    rcases h with h | h
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [connectorLeft, connectorRight, center, spoke] at h₁ h₂
      omega
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [connectorLeft, connectorRight, center, spoke] at h₁ h₂
      omega
  · have h := Sym2.eq_iff.mp hef
    rcases h with h | h
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [connectorLeft, connectorRight, center, spoke] at h₁ h₂
      omega
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [connectorLeft, connectorRight, center, spoke] at h₁ h₂
      omega
  · have h := Sym2.eq_iff.mp hef
    rcases h with h | h
    · have hv := congrArg Fin.val h.1
      simp only [center] at hv
      have : e = f := Fin.ext (by omega)
      simp [this]
    · have h₁ := congrArg Fin.val h.1
      have h₂ := congrArg Fin.val h.2
      simp only [center, spoke] at h₁ h₂
      omega

theorem edgeOf_not_isDiag {m : ℕ} (e : EdgeCode m) :
    ¬ Sym2.IsDiag (edgeOf e) := by
  rcases e with e | e
  · simpa [edgeOf, Sym2.mk_isDiag_iff] using connector_endpoints_ne e
  · simpa [edgeOf, Sym2.mk_isDiag_iff] using center_ne_spoke e

/-- Exact physical support: the range of the `m+1` connector codes and `m`
private-spoke codes. -/
def supportGraph (m : ℕ) : SimpleGraph (Site m) :=
  SimpleGraph.fromEdgeSet (Set.range (edgeOf (m := m)))

theorem supportGraph_edgeSet {m : ℕ} :
    (supportGraph m).edgeSet = Set.range (edgeOf (m := m)) := by
  rw [supportGraph, SimpleGraph.edgeSet_fromEdgeSet]
  ext edge
  constructor
  · exact fun hedge ↦ hedge.1
  · intro hedge
    refine ⟨hedge, ?_⟩
    obtain ⟨code, rfl⟩ := hedge
    simpa [Sym2.mem_diagSet] using edgeOf_not_isDiag code

theorem connector_adj {m : ℕ} (j : Connector m) :
    (supportGraph m).Adj (connectorLeft j) (connectorRight j) := by
  rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
  exact ⟨⟨Sum.inl j, rfl⟩, connector_endpoints_ne j⟩

theorem spoke_adj {m : ℕ} (k : Task m) :
    (supportGraph m).Adj (center k) (spoke k) := by
  rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
  exact ⟨⟨Sum.inr k, rfl⟩, center_ne_spoke k⟩

theorem leftArm_adj_center {m : ℕ} (k : Task m) :
    (supportGraph m).Adj (leftArm k) (center k) := by
  simpa [leftArm] using connector_adj k.castSucc

theorem center_adj_rightArm {m : ℕ} (k : Task m) :
    (supportGraph m).Adj (center k) (rightArm k) := by
  simpa [rightArm] using connector_adj k.succ

theorem star_arms_pairwise_ne {m : ℕ} (k : Task m) :
    leftArm k ≠ spoke k ∧ leftArm k ≠ rightArm k ∧ spoke k ≠ rightArm k := by
  constructor
  · apply Fin.ne_of_val_ne
    change 2 * k.val - 1 ≠ 2 * k.val + 2
    omega
  constructor
  · apply Fin.ne_of_val_ne
    change 2 * k.val - 1 ≠ 2 * (k.val + 1) + 1
    omega
  · apply Fin.ne_of_val_ne
    change 2 * k.val + 2 ≠ 2 * (k.val + 1) + 1
    omega

/-- No hidden fourth neighbor: the support neighbors of a task center are
exactly its three mask arms. -/
theorem center_adj_iff {m : ℕ} (k : Task m) (x : Site m) :
    (supportGraph m).Adj (center k) x ↔
      x = leftArm k ∨ x = spoke k ∨ x = rightArm k := by
  constructor
  · rw [supportGraph, SimpleGraph.fromEdgeSet_adj]
    rintro ⟨⟨code, hcode⟩, _⟩
    rcases code with j | i
    · change s(connectorLeft j, connectorRight j) = s(center k, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · right
        right
        have hval := congrArg Fin.val h.1
        change 2 * j.val - 1 = 2 * k.val + 1 at hval
        have hj : j = k.succ := by
          apply Fin.ext
          change j.val = k.val + 1
          omega
        subst j
        simpa [rightArm] using h.2.symm
      · left
        have hval := congrArg Fin.val h.2
        change 2 * j.val + 1 = 2 * k.val + 1 at hval
        have hj : j = k.castSucc := by
          apply Fin.ext
          change j.val = k.val
          omega
        subst j
        simpa [leftArm] using h.1.symm
    · change s(center i, spoke i) = s(center k, x) at hcode
      rcases Sym2.eq_iff.mp hcode with h | h
      · right
        left
        have hi : i = k := by
          apply Fin.ext
          have hval := congrArg Fin.val h.1
          change 2 * i.val + 1 = 2 * k.val + 1 at hval
          omega
        subst i
        exact h.2.symm
      · have h₁ := congrArg Fin.val h.1
        have h₂ := congrArg Fin.val h.2
        change 2 * i.val + 1 = x.val at h₁
        change 2 * i.val + 2 = 2 * k.val + 1 at h₂
        omega
  · rintro (rfl | rfl | rfl)
    · exact (leftArm_adj_center k).symm
    · exact spoke_adj k
    · exact center_adj_rightArm k

theorem center_neighborFinset {m : ℕ} (k : Task m) :
    (supportGraph m).neighborFinset (center k) =
      {leftArm k, spoke k, rightArm k} := by
  classical
  ext x
  rw [SimpleGraph.mem_neighborFinset]
  simp [center_adj_iff]

/-- Every task center has physical degree exactly three. -/
theorem center_degree {m : ℕ} (k : Task m) :
    (supportGraph m).degree (center k) = 3 := by
  classical
  rw [← SimpleGraph.card_neighborFinset_eq_degree, center_neighborFinset]
  rcases star_arms_pairwise_ne k with ⟨hls, hlr, hsr⟩
  simp [hls, hlr, hsr]

/-- The physical support has exactly `2m+1` edges, stated first with
instance-independent `Nat.card`. -/
theorem supportGraph_edge_natCard (m : ℕ) :
    Nat.card (supportGraph m).edgeSet = 2 * m + 1 := by
  rw [Nat.card_coe_set_eq, supportGraph_edgeSet,
    Set.ncard_range_of_injective edgeOf_injective]
  simp [EdgeCode, Connector, Task]
  omega

theorem supportGraph_edge_count (m : ℕ) :
    (supportGraph m).edgeFinset.card = 2 * m + 1 := by
  have h := supportGraph_edge_natCard m
  rw [Nat.card_eq_fintype_card, ← SimpleGraph.edgeFinset_card] at h
  exact h

/-- The reciprocal matrix cue of one physical support edge. -/
def bondCue {m : ℕ} (u v : Site m) : EuclideanSpace ℝ (Site m × Site m) :=
  reciprocalBondCue u v

/-- Universal reciprocal-bond inner product.  No off-diagonal hypothesis is
hidden: a loop honestly has squared norm four. -/
theorem inner_bondCue {m : ℕ} (i j k l : Site m) :
    inner ℝ (bondCue i j) (bondCue k l) =
      (if i = k ∧ j = l then (2 : ℝ) else 0) +
        (if i = l ∧ j = k then (2 : ℝ) else 0) := by
  classical
  unfold bondCue reciprocalBondCue
  simp only [inner_add_left, inner_add_right,
    EuclideanSpace.inner_single_left, PiLp.single_apply,
    map_one, one_mul]
  by_cases hik : i = k <;>
    by_cases hjl : j = l <;>
      by_cases hil : i = l <;>
        by_cases hjk : j = k <;> simp_all <;> norm_num

/-- Canonically oriented physical bond.  This packages away unordered-edge
bookkeeping before the mask Gram calculation. -/
@[ext]
structure IncreasingBond (m : ℕ) where
  lo : Site m
  hi : Site m
  ordered : lo < hi
  deriving DecidableEq

def IncreasingBond.cue {m : ℕ} (edge : IncreasingBond m) :
    EuclideanSpace ℝ (Site m × Site m) :=
  bondCue edge.lo edge.hi

theorem IncreasingBond.cue_inner {m : ℕ} (edge₁ edge₂ : IncreasingBond m) :
    inner ℝ edge₁.cue edge₂.cue = if edge₁ = edge₂ then 2 else 0 := by
  classical
  rw [IncreasingBond.cue, IncreasingBond.cue, inner_bondCue]
  by_cases heq : edge₁ = edge₂
  · subst edge₂
    simp [edge₁.ordered.ne]
  · have hdirect : ¬(edge₁.lo = edge₂.lo ∧ edge₁.hi = edge₂.hi) := by
      rintro ⟨hlo, hhi⟩
      apply heq
      exact IncreasingBond.ext hlo hhi
    have hreverse : ¬(edge₁.lo = edge₂.hi ∧ edge₁.hi = edge₂.lo) := by
      rintro ⟨hlo, hhi⟩
      have h₁ : edge₁.lo.val < edge₁.hi.val := edge₁.ordered
      have h₂ : edge₂.lo.val < edge₂.hi.val := edge₂.ordered
      have hlo' := congrArg Fin.val hlo
      have hhi' := congrArg Fin.val hhi
      omega
    simp [heq, hdirect, hreverse]

def connectorBond {m : ℕ} (j : Connector m) : IncreasingBond m where
  lo := connectorLeft j
  hi := connectorRight j
  ordered := by
    change 2 * j.val - 1 < 2 * j.val + 1
    omega

def privateBond {m : ℕ} (k : Task m) : IncreasingBond m where
  lo := center k
  hi := spoke k
  ordered := by
    change 2 * k.val + 1 < 2 * k.val + 2
    omega

theorem connectorBond_injective {m : ℕ} :
    Function.Injective (connectorBond (m := m)) := by
  intro i j h
  have hv := congrArg (fun edge : IncreasingBond m ↦ edge.hi.val) h
  simp only [connectorBond, connectorRight] at hv
  apply Fin.ext
  omega

theorem privateBond_injective {m : ℕ} :
    Function.Injective (privateBond (m := m)) := by
  intro i j h
  have hv := congrArg (fun edge : IncreasingBond m ↦ edge.hi.val) h
  simp only [privateBond, spoke] at hv
  apply Fin.ext
  omega

theorem connectorBond_ne_privateBond {m : ℕ} (j : Connector m) (k : Task m) :
    connectorBond j ≠ privateBond k := by
  intro h
  have hv := congrArg (fun edge : IncreasingBond m ↦ edge.hi.val) h
  simp only [connectorBond, privateBond, connectorRight, spoke] at hv
  omega

def connectorCue {m : ℕ} (j : Connector m) :
    EuclideanSpace ℝ (Site m × Site m) :=
  (connectorBond j).cue

def privateCue {m : ℕ} (k : Task m) :
    EuclideanSpace ℝ (Site m × Site m) :=
  (privateBond k).cue

@[simp] theorem connectorCue_inner_connectorCue {m : ℕ}
    (i j : Connector m) :
    inner ℝ (connectorCue i) (connectorCue j) = if i = j then 2 else 0 := by
  rw [connectorCue, connectorCue, IncreasingBond.cue_inner]
  by_cases hij : i = j
  · simp [hij]
  · simp [hij, connectorBond_injective.ne hij]

@[simp] theorem privateCue_inner_privateCue {m : ℕ} (i j : Task m) :
    inner ℝ (privateCue i) (privateCue j) = if i = j then 2 else 0 := by
  rw [privateCue, privateCue, IncreasingBond.cue_inner]
  by_cases hij : i = j
  · simp [hij]
  · simp [hij, privateBond_injective.ne hij]

@[simp] theorem connectorCue_inner_privateCue {m : ℕ}
    (i : Connector m) (j : Task m) :
    inner ℝ (connectorCue i) (privateCue j) = 0 := by
  rw [connectorCue, privateCue, IncreasingBond.cue_inner]
  simp [connectorBond_ne_privateBond]

@[simp] theorem privateCue_inner_connectorCue {m : ℕ}
    (i : Task m) (j : Connector m) :
    inner ℝ (privateCue i) (connectorCue j) = 0 := by
  rw [privateCue, connectorCue, IncreasingBond.cue_inner]
  simp [Ne.symm (connectorBond_ne_privateBond j i)]

/-- The three reciprocal bonds addressed by task `k`. -/
def starCue {m : ℕ} (k : Task m) : EuclideanSpace ℝ (Site m × Site m) :=
  connectorCue k.castSucc + privateCue k + connectorCue k.succ

@[simp] theorem task_castSucc_eq_succ_iff {m : ℕ} (i j : Task m) :
    i.castSucc = j.succ ↔ i.val = j.val + 1 := by
  constructor
  · intro h
    simpa using congrArg Fin.val h
  · intro h
    apply Fin.ext
    simpa using h

@[simp] theorem task_succ_eq_castSucc_iff {m : ℕ} (i j : Task m) :
    i.succ = j.castSucc ↔ i.val + 1 = j.val := by
  constructor
  · intro h
    simpa using congrArg Fin.val h
  · intro h
    apply Fin.ext
    simpa using h

/-- Exact tridiagonal Gram matrix of the star-chain masks. -/
theorem starCue_gram {m : ℕ} (i j : Task m) :
    inner ℝ (starCue i) (starCue j) =
      if i = j then 6
      else if i.val + 1 = j.val ∨ j.val + 1 = i.val then 2
      else 0 := by
  classical
  unfold starCue
  simp only [inner_add_left, inner_add_right]
  simp only [connectorCue_inner_connectorCue, privateCue_inner_privateCue,
    connectorCue_inner_privateCue, privateCue_inner_connectorCue]
  simp only [task_castSucc_eq_succ_iff, task_succ_eq_castSucc_iff]
  by_cases hij : i = j
  · subst j
    simp
    norm_num
  · have hval : i.val ≠ j.val := by
      intro h
      exact hij (Fin.ext h)
    by_cases hforward : i.val + 1 = j.val
    · have hbackward : j.val + 1 ≠ i.val := by omega
      have hother : i.val ≠ j.val + 1 := by omega
      simp [hij, hval, hforward, hbackward, hother, Fin.ext_iff]
    · by_cases hbackward : j.val + 1 = i.val
      · simp [hij, hval, hforward, hbackward, Fin.ext_iff]
      · have hother : i.val ≠ j.val + 1 := by omega
        simp [hij, hval, hforward, hbackward, hother, Fin.ext_iff]

@[simp] theorem starCue_normSq {m : ℕ} (i : Task m) :
    inner ℝ (starCue i) (starCue i) = 6 := by
  rw [starCue_gram]
  simp

theorem adjacent_starCue_overlap {m : ℕ} {i j : Task m}
    (hij : i.val + 1 = j.val) :
    inner ℝ (starCue i) (starCue j) = 2 := by
  rw [starCue_gram]
  have hne : i ≠ j := by
    intro h
    subst j
    omega
  simp [hne, hij]

theorem nonadjacent_starCue_orthogonal {m : ℕ} {i j : Task m}
    (hne : i ≠ j)
    (hfar : i.val + 1 ≠ j.val ∧ j.val + 1 ≠ i.val) :
    inner ℝ (starCue i) (starCue j) = 0 := by
  rw [starCue_gram]
  simp [hne, hfar]

/-! ## Exhaustive site custody and connected tree support -/

@[simp] theorem siteEquiv_leftBoundary {m : ℕ} (u : Fin 1) :
    siteEquiv m (Sum.inl u) = leftBoundary m := by
  fin_cases u
  apply Fin.ext
  simp [siteEquiv, leftBoundary]

@[simp] theorem siteEquiv_center {m : ℕ} (k : Task m) :
    siteEquiv m (Sum.inr (Sum.inl (k, (0 : Fin 2)))) = center k := by
  apply Fin.ext
  simp [siteEquiv, center, finProdFinEquiv]
  omega

@[simp] theorem siteEquiv_spoke {m : ℕ} (k : Task m) :
    siteEquiv m (Sum.inr (Sum.inl (k, (1 : Fin 2)))) = spoke k := by
  apply Fin.ext
  simp [siteEquiv, spoke, finProdFinEquiv]
  omega

@[simp] theorem siteEquiv_rightBoundary {m : ℕ} (u : Fin 1) :
    siteEquiv m (Sum.inr (Sum.inr u)) = rightBoundary m := by
  fin_cases u
  apply Fin.ext
  simp [siteEquiv, rightBoundary]
  omega

/-- Every physical site is exactly one boundary, center, or private spoke. -/
theorem site_cases {m : ℕ} (x : Site m) :
    x = leftBoundary m ∨
      (∃ k : Task m, x = center k) ∨
      (∃ k : Task m, x = spoke k) ∨
      x = rightBoundary m := by
  obtain ⟨code, rfl⟩ := (siteEquiv m).surjective x
  rcases code with u | code
  · exact Or.inl (siteEquiv_leftBoundary u)
  · rcases code with pair | u
    · rcases pair with ⟨k, bit⟩
      fin_cases bit
      · exact Or.inr (Or.inl ⟨k, siteEquiv_center k⟩)
      · exact Or.inr (Or.inr (Or.inl ⟨k, siteEquiv_spoke k⟩))
    · exact Or.inr (Or.inr (Or.inr (siteEquiv_rightBoundary u)))

/-- The `m+2` spine vertices, before attaching the private spokes. -/
def spineVertex {m : ℕ} (j : Fin (m + 2)) : Site m :=
  ⟨2 * j.val - 1, by omega⟩

@[simp] theorem spineVertex_zero {m : ℕ} :
    spineVertex (0 : Fin (m + 2)) = leftBoundary m := by
  apply Fin.ext
  simp [spineVertex, leftBoundary]

theorem spineVertex_castSucc {m : ℕ} (j : Connector m) :
    spineVertex j.castSucc = connectorLeft j := by
  apply Fin.ext
  rfl

theorem spineVertex_succ {m : ℕ} (j : Connector m) :
    spineVertex j.succ = connectorRight j := by
  apply Fin.ext
  simp [spineVertex, connectorRight]
  omega

/-- The ordinary path graph on the spine maps into the physical support. -/
def spineHom (m : ℕ) :
    SimpleGraph.pathGraph (m + 2) →g supportGraph m where
  toFun := spineVertex
  map_rel' := by
    intro u v huv
    rw [SimpleGraph.pathGraph_adj] at huv
    rcases huv with huv | hvu
    · let j : Connector m := ⟨u.val, by omega⟩
      have h := connector_adj j
      have hu : spineVertex u = connectorLeft j := by
        apply Fin.ext
        simp [spineVertex, connectorLeft, j]
      have hv : spineVertex v = connectorRight j := by
        apply Fin.ext
        simp [spineVertex, connectorRight, j]
        omega
      simpa [hu, hv] using h
    · let j : Connector m := ⟨v.val, by omega⟩
      have h := (connector_adj j).symm
      have hv : spineVertex v = connectorLeft j := by
        apply Fin.ext
        simp [spineVertex, connectorLeft, j]
      have hu : spineVertex u = connectorRight j := by
        apply Fin.ext
        simp [spineVertex, connectorRight, j]
        omega
      simpa [hu, hv] using h

theorem leftBoundary_reachable_spine {m : ℕ} (j : Fin (m + 2)) :
    (supportGraph m).Reachable (leftBoundary m) (spineVertex j) := by
  have hpath := (SimpleGraph.pathGraph_connected (m + 1))
    (0 : Fin (m + 2)) j
  have hmapped := hpath.map (spineHom m)
  simpa [spineHom] using hmapped

theorem leftBoundary_reachable_center {m : ℕ} (k : Task m) :
    (supportGraph m).Reachable (leftBoundary m) (center k) := by
  let j : Fin (m + 2) := ⟨k.val + 1, by omega⟩
  have h := leftBoundary_reachable_spine (m := m) j
  have hj : spineVertex j = center k := by
    apply Fin.ext
    simp [spineVertex, center, j]
    omega
  simpa [hj] using h

theorem leftBoundary_reachable_spoke {m : ℕ} (k : Task m) :
    (supportGraph m).Reachable (leftBoundary m) (spoke k) :=
  (leftBoundary_reachable_center k).trans (spoke_adj k).reachable

theorem leftBoundary_reachable_rightBoundary {m : ℕ} :
    (supportGraph m).Reachable (leftBoundary m) (rightBoundary m) := by
  have h := leftBoundary_reachable_spine (m := m) (Fin.last (m + 1))
  have hlast : spineVertex (Fin.last (m + 1)) = rightBoundary m := by
    apply Fin.ext
    simp [spineVertex, rightBoundary]
    omega
  simpa [hlast] using h

/-- The support is connected for every `m`; the nonempty carrier is explicit. -/
theorem supportGraph_connected (m : ℕ) : (supportGraph m).Connected := by
  rw [SimpleGraph.connected_iff_exists_forall_reachable]
  refine ⟨leftBoundary m, fun x ↦ ?_⟩
  rcases site_cases x with rfl | ⟨k, rfl⟩ | ⟨k, rfl⟩ | rfl
  · exact SimpleGraph.Reachable.rfl
  · exact leftBoundary_reachable_center k
  · exact leftBoundary_reachable_spoke k
  · exact leftBoundary_reachable_rightBoundary

/-- Connectedness plus the exact edge count certifies that the support is a tree. -/
theorem supportGraph_isTree (m : ℕ) : (supportGraph m).IsTree := by
  rw [SimpleGraph.isTree_iff_connected_and_card]
  refine ⟨supportGraph_connected m, ?_⟩
  rw [Nat.card_eq_fintype_card, ← SimpleGraph.edgeFinset_card,
    supportGraph_edge_count]
  simp [Site]

/-- Unit reciprocal coupling carried by exactly the support tree. -/
noncomputable def unitCoupling {m : ℕ} (i j : Site m) : ℝ := by
  classical
  exact if (supportGraph m).Adj i j then 1 else 0

theorem unitCoupling_symmetric {m : ℕ} (i j : Site m) :
    unitCoupling i j = unitCoupling j i := by
  classical
  by_cases hij : (supportGraph m).Adj i j
  · have hji := hij.symm
    simp [unitCoupling, hij, hji]
  · have hji : ¬(supportGraph m).Adj j i := fun h ↦ hij h.symm
    simp [unitCoupling, hij, hji]

theorem unitCoupling_nonnegative {m : ℕ} (i j : Site m) :
    0 ≤ unitCoupling i j := by
  classical
  by_cases hij : (supportGraph m).Adj i j <;> simp [unitCoupling, hij]

theorem unitCoupling_positive_iff {m : ℕ} (i j : Site m) :
    0 < unitCoupling i j ↔ (supportGraph m).Adj i j := by
  classical
  by_cases hij : (supportGraph m).Adj i j <;> simp [unitCoupling, hij]

/-- Each task center really carries three distinct positive physical bonds. -/
theorem center_three_positive_bonds {m : ℕ} (k : Task m) :
    0 < unitCoupling (center k) (leftArm k) ∧
      0 < unitCoupling (center k) (spoke k) ∧
      0 < unitCoupling (center k) (rightArm k) := by
  exact ⟨(unitCoupling_positive_iff (center k) (leftArm k)).mpr
      (leftArm_adj_center k).symm,
    (unitCoupling_positive_iff (center k) (spoke k)).mpr (spoke_adj k),
    (unitCoupling_positive_iff (center k) (rightArm k)).mpr
      (center_adj_rightArm k)⟩

/-- No-padding theorem: every physical site lies on a strictly positive
reciprocal support edge.  The graph layer remains valid at `m=0`; the later
scientific learning family will require at least one task. -/
theorem every_site_active {m : ℕ} (x : Site m) :
    ∃ y : Site m, 0 < unitCoupling x y := by
  rcases site_cases x with rfl | ⟨k, rfl⟩ | ⟨k, rfl⟩ | rfl
  · let j : Connector m := 0
    refine ⟨connectorRight j,
      (unitCoupling_positive_iff (leftBoundary m) (connectorRight j)).mpr ?_⟩
    simpa [j] using connector_adj j
  · exact ⟨spoke k,
      (unitCoupling_positive_iff (center k) (spoke k)).mpr (spoke_adj k)⟩
  · exact ⟨center k,
      (unitCoupling_positive_iff (spoke k) (center k)).mpr (spoke_adj k).symm⟩
  · let j : Connector m := Fin.last m
    refine ⟨connectorLeft j,
      (unitCoupling_positive_iff (rightBoundary m) (connectorLeft j)).mpr ?_⟩
    simpa [j] using (connector_adj j).symm

/-! ## Literal family specializations (never separate witnesses) -/

theorem n4_site_count : Fintype.card (Site 1) = 4 := by decide
theorem n4_task_count : Fintype.card (Task 1) = 1 := by decide
theorem n4_edge_count : (supportGraph 1).edgeFinset.card = 3 := by
  simpa using supportGraph_edge_count 1
theorem n4_support_tree : (supportGraph 1).IsTree := supportGraph_isTree 1
theorem n4_every_site_active (x : Site 1) : ∃ y, 0 < unitCoupling x y :=
  every_site_active x

theorem n4_mask_exact :
    starCue (0 : Task 1) =
      bondCue (0 : Site 1) 1 + bondCue 1 2 + bondCue 1 3 := by
  simp [starCue, connectorCue, privateCue, IncreasingBond.cue,
    connectorBond, privateBond, bondCue, connectorLeft, connectorRight, center, spoke]

theorem n8_site_count : Fintype.card (Site 3) = 8 := by decide
theorem n8_task_count : Fintype.card (Task 3) = 3 := by decide
theorem n8_edge_count : (supportGraph 3).edgeFinset.card = 7 := by
  simpa using supportGraph_edge_count 3
theorem n8_support_tree : (supportGraph 3).IsTree := supportGraph_isTree 3
theorem n8_every_site_active (x : Site 3) : ∃ y, 0 < unitCoupling x y :=
  every_site_active x

theorem n8_mask_zero_exact :
    starCue (0 : Task 3) =
      bondCue (0 : Site 3) 1 + bondCue 1 2 + bondCue 1 3 := by
  simp [starCue, connectorCue, privateCue, IncreasingBond.cue,
    connectorBond, privateBond, bondCue, connectorLeft, connectorRight, center, spoke]

theorem n8_mask_one_exact :
    starCue (1 : Task 3) =
      bondCue (1 : Site 3) 3 + bondCue 3 4 + bondCue 3 5 := by
  simp [starCue, connectorCue, privateCue, IncreasingBond.cue,
    connectorBond, privateBond, bondCue, connectorLeft, connectorRight, center, spoke]

theorem n8_mask_two_exact :
    starCue (2 : Task 3) =
      bondCue (3 : Site 3) 5 + bondCue 5 6 + bondCue 5 7 := by
  simp [starCue, connectorCue, privateCue, IncreasingBond.cue,
    connectorBond, privateBond, bondCue, connectorLeft, connectorRight, center, spoke]

/-- Literal seven-edge census of the `m=3`, `n=8` member. -/
theorem n8_edgeSet_exact :
    (supportGraph 3).edgeSet =
      ({s((0 : Site 3), (1 : Site 3)), s((1 : Site 3), (2 : Site 3)),
          s((1 : Site 3), (3 : Site 3)), s((3 : Site 3), (4 : Site 3)),
          s((3 : Site 3), (5 : Site 3)), s((5 : Site 3), (6 : Site 3)),
          s((5 : Site 3), (7 : Site 3))} : Set (Sym2 (Site 3))) := by
  rw [supportGraph_edgeSet]
  ext edge
  constructor
  · rintro ⟨code, rfl⟩
    rcases code with j | k
    · fin_cases j <;> simp [edgeOf, connectorLeft, connectorRight]
    · fin_cases k <;> simp [edgeOf, center, spoke]
  · intro hedge
    simp only [Set.mem_insert_iff, Set.mem_singleton_iff] at hedge
    rcases hedge with rfl | rfl | rfl | rfl | rfl | rfl | rfl
    · exact ⟨Sum.inl (0 : Connector 3), rfl⟩
    · exact ⟨Sum.inr (0 : Task 3), rfl⟩
    · exact ⟨Sum.inl (1 : Connector 3), rfl⟩
    · exact ⟨Sum.inr (1 : Task 3), rfl⟩
    · exact ⟨Sum.inl (2 : Connector 3), rfl⟩
    · exact ⟨Sum.inr (2 : Task 3), rfl⟩
    · exact ⟨Sum.inl (3 : Connector 3), rfl⟩

theorem n8_adjacent_overlap_zero_one :
    inner ℝ (starCue (0 : Task 3)) (starCue (1 : Task 3)) = 2 := by
  simpa using adjacent_starCue_overlap (m := 3) (i := (0 : Task 3))
    (j := (1 : Task 3)) (by decide)

theorem n8_adjacent_overlap_one_two :
    inner ℝ (starCue (1 : Task 3)) (starCue (2 : Task 3)) = 2 := by
  simpa using adjacent_starCue_overlap (m := 3) (i := (1 : Task 3))
    (j := (2 : Task 3)) (by decide)

theorem n8_skip_middle_orthogonal :
    inner ℝ (starCue (0 : Task 3)) (starCue (2 : Task 3)) = 0 := by
  exact nonadjacent_starCue_orthogonal (by decide) ⟨by decide, by decide⟩

theorem n100_site_count : Fintype.card (Site 49) = 100 := by decide
theorem n100_task_count : Fintype.card (Task 49) = 49 := by decide
theorem n100_edge_count : (supportGraph 49).edgeFinset.card = 99 := by
  simpa using supportGraph_edge_count 49
theorem n100_support_tree : (supportGraph 49).IsTree := supportGraph_isTree 49
theorem n100_every_site_active (x : Site 49) : ∃ y, 0 < unitCoupling x y :=
  every_site_active x
theorem n100_last_site_active :
    ∃ y : Site 49, 0 < unitCoupling (99 : Site 49) y :=
  n100_every_site_active 99

end

end DegreeThreeStarChain
end Foundation.Rung0
