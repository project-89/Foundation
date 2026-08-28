/-
Rung 0 — flat Fold storage, binary frontier, exact archive, and receipt interface.

This module separates the live compressed summary from the cold archive.  In
particular, no theorem reconstructs a child or a leaf from `summaryMoment`.
Exact recovery below follows only from the retained `FoldArchive` and its
registered child provenance.

The binary frontier is an abstract conformance interface: its finite bounds
follow from explicit level and accounting certificates.  No claim is made that
an external runtime has produced such a certificate.
-/
import Mathlib
import Foundation.Rung0_Substrate.MassWeightedModeMap

namespace Foundation.Rung0

open scoped BigOperators

/-! ## A. Flat Fold nodes and conservative merge algebra -/

/-- The exact cold object.  Parent nodes retain the two registered subtrees;
the summary stored by `FlatFoldNode` is deliberately absent from this type. -/
inductive FoldArchive (NodeId Leaf : Type*) where
  | leaf (nodeId : NodeId) (token : Leaf)
  | parent (nodeId : NodeId) (left right : FoldArchive NodeId Leaf)

namespace FoldArchive

variable {NodeId Leaf : Type*}

def nodeId : FoldArchive NodeId Leaf → NodeId
  | .leaf id _ => id
  | .parent id _ _ => id

def leaves : FoldArchive NodeId Leaf → List Leaf
  | .leaf _ token => [token]
  | .parent _ left right => leaves left ++ leaves right

def children : FoldArchive NodeId Leaf → List NodeId
  | .leaf _ _ => []
  | .parent _ left right => [left.nodeId, right.nodeId]

def nodeCount : FoldArchive NodeId Leaf → ℕ
  | .leaf _ _ => 1
  | .parent _ left right => 1 + left.nodeCount + right.nodeCount

/-- A full binary cold archive has exactly one fewer node than twice its leaf
count.  The successor form avoids truncated-subtraction bookkeeping. -/
theorem nodeCount_add_one_eq_two_mul_leaves_length
    (archive : FoldArchive NodeId Leaf) :
    archive.nodeCount + 1 = 2 * archive.leaves.length := by
  induction archive with
  | leaf id token => rfl
  | parent id left right ihLeft ihRight =>
      simp only [nodeCount, leaves, List.length_append]
      omega

theorem nodeCount_eq_two_mul_leaves_length_sub_one
    (archive : FoldArchive NodeId Leaf) :
    archive.nodeCount = 2 * archive.leaves.length - 1 := by
  have h := nodeCount_add_one_eq_two_mul_leaves_length archive
  omega

@[simp] theorem leaves_leaf (id : NodeId) (token : Leaf) :
    leaves (.leaf id token) = [token] := rfl

@[simp] theorem leaves_parent (id : NodeId)
    (left right : FoldArchive NodeId Leaf) :
    leaves (.parent id left right) = leaves left ++ leaves right := rfl

@[simp] theorem children_parent (id : NodeId)
    (left right : FoldArchive NodeId Leaf) :
    children (.parent id left right) = [left.nodeId, right.nodeId] := rfl

end FoldArchive

/-- A live flat Fold node.  `summaryMoment` is the extensive mass-weighted
summary.  `coldArchive` and `archiveRef` are separate exact-recovery data. -/
structure FlatFoldNode (NodeId Leaf ArchiveRef : Type*) where
  id : NodeId
  level : ℕ
  capacityClass : ℕ
  mass : ℝ
  mass_pos : 0 < mass
  coveredLeaves : List Leaf
  childProvenance : List NodeId
  summaryMoment : ℝ
  phaseFingerprint : Option ℂ
  coldArchive : FoldArchive NodeId Leaf
  archiveRef : ArchiveRef
  archive_id_exact : coldArchive.nodeId = id
  provenance_exact : coldArchive.children = childProvenance
  archive_exact : coldArchive.leaves = coveredLeaves

namespace FlatFoldNode

variable {NodeId Leaf ArchiveRef : Type*}

/-- The intensive summary obtained from the extensive moment.  Positivity of
node mass makes the division physical, but the definition is total. -/
noncomputable def meanSummary (node : FlatFoldNode NodeId Leaf ArchiveRef) : ℝ :=
  node.mass⁻¹ * node.summaryMoment

/-- A singleton archive-backed node. -/
def singleton (id : NodeId) (archiveRef : ArchiveRef) (token : Leaf)
    (mass summary : ℝ) (hmass : 0 < mass) :
    FlatFoldNode NodeId Leaf ArchiveRef where
  id := id
  level := 0
  capacityClass := 0
  mass := mass
  mass_pos := hmass
  coveredLeaves := [token]
  childProvenance := []
  summaryMoment := mass * summary
  phaseFingerprint := none
  coldArchive := .leaf id token
  archiveRef := archiveRef
  archive_id_exact := rfl
  provenance_exact := rfl
  archive_exact := rfl

/-- Admissible binary merge.  Ordered coverage is left-to-right, provenance is
the registered child pair, and extensive summaries add. -/
def merge (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    FlatFoldNode NodeId Leaf ArchiveRef where
  id := newId
  level := max left.level right.level + 1
  capacityClass := max left.capacityClass right.capacityClass + 1
  mass := left.mass + right.mass
  mass_pos := add_pos left.mass_pos right.mass_pos
  coveredLeaves := left.coveredLeaves ++ right.coveredLeaves
  childProvenance := [left.id, right.id]
  summaryMoment := left.summaryMoment + right.summaryMoment
  phaseFingerprint := none
  coldArchive := .parent newId left.coldArchive right.coldArchive
  archiveRef := newArchiveRef
  archive_id_exact := rfl
  provenance_exact := by simp [left.archive_id_exact, right.archive_id_exact]
  archive_exact := by simp [left.archive_exact, right.archive_exact]

@[simp] theorem merge_mass (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    (merge newId newArchiveRef left right).mass = left.mass + right.mass := rfl

@[simp] theorem merge_leaves (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    (merge newId newArchiveRef left right).coveredLeaves =
      left.coveredLeaves ++ right.coveredLeaves := rfl

@[simp] theorem merge_children (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    (merge newId newArchiveRef left right).childProvenance =
      [left.id, right.id] := rfl

@[simp] theorem merge_summaryMoment (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    (merge newId newArchiveRef left right).summaryMoment =
      left.summaryMoment + right.summaryMoment := rfl

theorem merge_meanSummary (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) :
    (merge newId newArchiveRef left right).meanSummary =
      (left.mass + right.mass)⁻¹ *
        (left.summaryMoment + right.summaryMoment) := rfl

/-- Explicit admissibility for leaf coverage: repeated leaf identifiers are
forbidden both within a child and across the child boundary. -/
def DisjointCompleteMerge [DecidableEq Leaf]
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) : Prop :=
  left.coveredLeaves.Nodup ∧ right.coveredLeaves.Nodup ∧
    ∀ a ∈ left.coveredLeaves, ∀ b ∈ right.coveredLeaves, a ≠ b

theorem merge_coverage_nodup [DecidableEq Leaf]
    (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef)
    (h : DisjointCompleteMerge left right) :
    (merge newId newArchiveRef left right).coveredLeaves.Nodup := by
  exact List.nodup_append.mpr h

theorem merge_coverage_complete (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef) (token : Leaf) :
    token ∈ (merge newId newArchiveRef left right).coveredLeaves ↔
      token ∈ left.coveredLeaves ∨ token ∈ right.coveredLeaves := by
  simp

/-- Quantities for which reassociation is meaningful.  Archive tree shape and
immediate-child identifiers are intentionally excluded: those record the real
merge history and generally differ between bracketings. -/
@[ext] structure ConservativeView (NodeId Leaf ArchiveRef : Type*) where
  mass : ℝ
  orderedLeaves : List Leaf
  summaryMoment : ℝ

def conservativeView (node : FlatFoldNode NodeId Leaf ArchiveRef) :
    ConservativeView NodeId Leaf ArchiveRef where
  mass := node.mass
  orderedLeaves := node.coveredLeaves
  summaryMoment := node.summaryMoment

/-- Compatible repeated merges are associative on conservative state, not on
the provenance tree. -/
theorem merge_assoc_conservativeView
    (idAB idBC idL idR : NodeId) (refAB refBC refL refR : ArchiveRef)
    (a b c : FlatFoldNode NodeId Leaf ArchiveRef) :
    conservativeView (merge idL refL (merge idAB refAB a b) c) =
      conservativeView (merge idR refR a (merge idBC refBC b c)) := by
  ext <;> simp [conservativeView, merge, add_assoc, List.append_assoc]

/-- A node agrees with a supplied positive leaf-mass measure. -/
def LeafMassConsistent (leafMass : Leaf → ℝ)
    (node : FlatFoldNode NodeId Leaf ArchiveRef) : Prop :=
  node.mass = (node.coveredLeaves.map leafMass).sum

theorem merge_leafMass_consistent (leafMass : Leaf → ℝ)
    (newId : NodeId) (newArchiveRef : ArchiveRef)
    (left right : FlatFoldNode NodeId Leaf ArchiveRef)
    (hl : LeafMassConsistent leafMass left)
    (hr : LeafMassConsistent leafMass right) :
    LeafMassConsistent leafMass (merge newId newArchiveRef left right) := by
  unfold LeafMassConsistent at *
  simp only [merge_mass, merge_leaves, List.map_append, List.sum_append]
  exact congrArg₂ (· + ·) hl hr

/-- Exact archive mass follows from the explicit archive/coverage certificate;
it is not inferred from the compressed summary. -/
theorem archive_mass_exact (leafMass : Leaf → ℝ)
    (node : FlatFoldNode NodeId Leaf ArchiveRef)
    (h : LeafMassConsistent leafMass node) :
    node.mass = (node.coldArchive.leaves.map leafMass).sum := by
  rw [node.archive_exact]
  exact h

/-- Reordering a forest preserves the order-independent total mass. -/
theorem forest_mass_perm
    {xs ys : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (hperm : xs.Perm ys) :
    (xs.map mass).sum = (ys.map mass).sum := by
  exact (hperm.map mass).sum_eq

/-- Reordering a forest preserves the order-independent extensive summary. -/
theorem forest_summaryMoment_perm
    {xs ys : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (hperm : xs.Perm ys) :
    (xs.map summaryMoment).sum = (ys.map summaryMoment).sum := by
  exact (hperm.map summaryMoment).sum_eq

end FlatFoldNode

/-! ### Reuse of the mass-weighted mode-map refinement law -/

/-- A Fold refinement witness packages exactly the hypotheses used by the
existing `MassWeightedModeMap` theorem. -/
structure FoldModeRefinement (Parent Child : Type*)
    [Fintype Parent] [Fintype Child] [DecidableEq Parent] where
  parentOf : Child → Parent
  parentMass : Parent → ℝ
  childMass : Child → ℝ
  parentPhase : Parent → ℝ
  childPhase : Child → ℝ
  mass_conservative : ∀ i, ∑ j with parentOf j = i, childMass j = parentMass i
  phase_locked : ∀ j, childPhase j = parentPhase (parentOf j)

theorem foldFingerprint_conservative_refinement
    {Parent Child : Type*} [Fintype Parent] [Fintype Child]
    [DecidableEq Parent] (k : ℕ) (refinement : FoldModeRefinement Parent Child) :
    massWeightedFingerprint k refinement.childMass refinement.childPhase =
      massWeightedFingerprint k refinement.parentMass refinement.parentPhase := by
  exact massWeightedFingerprint_conservative_refinement k refinement.parentOf
    refinement.parentMass refinement.childMass refinement.parentPhase
    refinement.childPhase refinement.mass_conservative refinement.phase_locked

/-! ## B. Binary-carry frontier -/

/-- One actually stored historical bin.  It contains an archive-backed Fold
node, not merely an occupied-level bit.  Natural identifiers/references are the
runtime-neutral storage carrier for this frontier interface. -/
structure BinaryHistoricalBin (Leaf : Type*) where
  level : ℕ
  node : FlatFoldNode ℕ Leaf ℕ
  capacityClass_exact : node.capacityClass = level
  leafCapacity_exact : node.coveredLeaves.length = 2 ^ level

def binaryHistoricalMass {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) : ℕ :=
  (bins.map (fun bin ↦ bin.node.coveredLeaves.length)).sum

/-- A certified binary-counter/LSM frontier after `T` leaves have arrived.
Historical bins themselves are stored by level; `occupiedLevels` and
`historicalMass` below are derived projections.  The recent window remains
exact and unfolded. -/
structure BinaryFoldFrontier (Leaf : Type*) (T W : ℕ) where
  recent : List Leaf
  historicalBins : List (BinaryHistoricalBin Leaf)
  levels_nodup : (historicalBins.map BinaryHistoricalBin.level).Nodup
  levels_strict : (historicalBins.map BinaryHistoricalBin.level).Pairwise (· < ·)
  recent_bound : recent.length ≤ W
  occupied_level_bound : ∀ bin ∈ historicalBins, bin.level ≤ Nat.log 2 T
  total_accounting : binaryHistoricalMass historicalBins + recent.length = T

namespace BinaryFoldFrontier

variable {Leaf : Type*} {T W : ℕ}

/-- Occupancy is the finite projection of actually stored bins. -/
def occupiedLevels (frontier : BinaryFoldFrontier Leaf T W) : Finset ℕ :=
  frontier.historicalBins.map BinaryHistoricalBin.level |>.toFinset

/-- Historical mass is the exact number of leaves retained in actual bins. -/
def historicalMass (frontier : BinaryFoldFrontier Leaf T W) : ℕ :=
  binaryHistoricalMass frontier.historicalBins

/-- The actual stored levels are unique. -/
theorem historical_bin_levels_nodup (frontier : BinaryFoldFrontier Leaf T W) :
    (frontier.historicalBins.map BinaryHistoricalBin.level).Nodup :=
  frontier.levels_nodup

theorem historical_bin_levels_strict (frontier : BinaryFoldFrontier Leaf T W) :
    (frontier.historicalBins.map BinaryHistoricalBin.level).Pairwise (· < ·) :=
  frontier.levels_strict

/-- Two stored-bin positions with the same level are the same position.  This
is the actual one-resident-bin-per-level invariant, not proof irrelevance for
membership in the finite projection. -/
theorem at_most_one_bin_per_level (frontier : BinaryFoldFrontier Leaf T W)
    (i j : Fin (frontier.historicalBins.map BinaryHistoricalBin.level).length)
    (hsame :
      (frontier.historicalBins.map BinaryHistoricalBin.level).get i =
        (frontier.historicalBins.map BinaryHistoricalBin.level).get j) :
    i = j := by
  apply Fin.ext
  by_contra hne
  rcases lt_or_gt_of_ne hne with hij | hji
  · have hlt :=
      (List.pairwise_iff_get.mp frontier.levels_strict) i j hij
    exact (Nat.ne_of_lt hlt) hsame
  · have hlt :=
      (List.pairwise_iff_get.mp frontier.levels_strict) j i hji
    exact (Nat.ne_of_lt hlt) hsame.symm

theorem occupiedLevels_card_eq_bin_count (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.occupiedLevels.card = frontier.historicalBins.length := by
  simpa [occupiedLevels] using
    List.toFinset_card_of_nodup frontier.levels_nodup

/-- Explicit finite historical-bin bound. -/
theorem occupied_bin_count_le (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.occupiedLevels.card ≤ Nat.log 2 T + 1 := by
  have hsubset : frontier.occupiedLevels ⊆ Finset.range (Nat.log 2 T + 1) := by
    intro level hlevel
    simp only [Finset.mem_range]
    simp only [occupiedLevels, List.mem_toFinset, List.mem_map] at hlevel
    obtain ⟨bin, hbin, rfl⟩ := hlevel
    exact Nat.lt_succ_of_le (frontier.occupied_level_bound bin hbin)
  simpa only [Finset.card_range] using Finset.card_le_card hsubset

/-- Explicit finite live-frontier bound: exact recent leaves plus historical bins. -/
theorem live_flat_frontier_le (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.recent.length + frontier.occupiedLevels.card ≤
      W + (Nat.log 2 T + 1) := by
  exact Nat.add_le_add frontier.recent_bound frontier.occupied_bin_count_le

/-- Total retained leaf mass is exactly arrival count.  Archive storage and
recent exact storage are both counted; this is not a live-attention bound. -/
theorem total_archived_and_recent_mass (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.historicalMass + frontier.recent.length = T :=
  frontier.total_accounting

/-- The sharper finite binary-mass equation exposed by the receipt. -/
theorem historical_mass_eq_binary_sum (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.historicalMass =
      (frontier.historicalBins.map (fun bin ↦ 2 ^ bin.level)).sum := by
  unfold historicalMass
  unfold binaryHistoricalMass
  induction frontier.historicalBins with
  | nil => rfl
  | cons bin bins ih =>
      simp only [List.map_cons, List.sum_cons]
      rw [bin.leafCapacity_exact, ih]

end BinaryFoldFrontier

/-! Repeated carries derive conservation from actual adjacent-bin merges. -/

def foldForestMass {NodeId Leaf ArchiveRef : Type*}
    (forest : List (FlatFoldNode NodeId Leaf ArchiveRef)) : ℝ :=
  (forest.map FlatFoldNode.mass).sum

def foldForestLeaves {NodeId Leaf ArchiveRef : Type*}
    (forest : List (FlatFoldNode NodeId Leaf ArchiveRef)) : List Leaf :=
  forest.flatMap FlatFoldNode.coveredLeaves

def foldForestSummaryMoment {NodeId Leaf ArchiveRef : Type*}
    (forest : List (FlatFoldNode NodeId Leaf ArchiveRef)) : ℝ :=
  (forest.map FlatFoldNode.summaryMoment).sum

/-- One physical carry replaces two adjacent equal-capacity bins by their
actual `FlatFoldNode.merge`. -/
inductive FoldCarryStep {NodeId Leaf ArchiveRef : Type*} :
    List (FlatFoldNode NodeId Leaf ArchiveRef) →
      List (FlatFoldNode NodeId Leaf ArchiveRef) → Prop
  | mergeAdjacent (pre post : List (FlatFoldNode NodeId Leaf ArchiveRef))
      (left right : FlatFoldNode NodeId Leaf ArchiveRef)
      (newId : NodeId) (newArchiveRef : ArchiveRef)
      (equalCapacity : left.capacityClass = right.capacityClass) :
      FoldCarryStep
        (pre ++ left :: right :: post)
        (pre ++ FlatFoldNode.merge newId newArchiveRef left right :: post)

theorem carryStep_mass_preserved
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : FoldCarryStep before after) :
    foldForestMass before = foldForestMass after := by
  cases h
  simp [foldForestMass, FlatFoldNode.merge, add_assoc]

theorem carryStep_orderedLeaves_preserved
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : FoldCarryStep before after) :
    foldForestLeaves before = foldForestLeaves after := by
  cases h
  simp [foldForestLeaves, FlatFoldNode.merge, List.append_assoc]

theorem carryStep_summaryMoment_preserved
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : FoldCarryStep before after) :
    foldForestSummaryMoment before = foldForestSummaryMoment after := by
  cases h
  simp [foldForestSummaryMoment, FlatFoldNode.merge, add_assoc]

theorem repeated_carries_preserve_mass
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : Relation.ReflTransGen FoldCarryStep before after) :
    foldForestMass before = foldForestMass after := by
  induction h with
  | refl => rfl
  | tail _ hstep ih => exact ih.trans (carryStep_mass_preserved hstep)

theorem repeated_carries_preserve_orderedLeaves
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : Relation.ReflTransGen FoldCarryStep before after) :
    foldForestLeaves before = foldForestLeaves after := by
  induction h with
  | refl => rfl
  | tail _ hstep ih => exact ih.trans (carryStep_orderedLeaves_preserved hstep)

theorem repeated_carries_preserve_summaryMoment
    {NodeId Leaf ArchiveRef : Type*}
    {before after : List (FlatFoldNode NodeId Leaf ArchiveRef)}
    (h : Relation.ReflTransGen FoldCarryStep before after) :
    foldForestSummaryMoment before = foldForestSummaryMoment after := by
  induction h with
  | refl => rfl
  | tail _ hstep ih => exact ih.trans (carryStep_summaryMoment_preserved hstep)

/-! ### Actual binary insertion over stored historical nodes -/

def binaryHistoricalNodeForest {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) :
    List (FlatFoldNode ℕ Leaf ℕ) :=
  bins.map BinaryHistoricalBin.node

def binaryHistoricalLeaves {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) : List Leaf :=
  foldForestLeaves (binaryHistoricalNodeForest bins)

def binaryHistoricalNodeMass {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) : ℝ :=
  foldForestMass (binaryHistoricalNodeForest bins)

def binaryHistoricalSummaryMoment {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) : ℝ :=
  foldForestSummaryMoment (binaryHistoricalNodeForest bins)

theorem binaryHistoricalMass_eq_leaves_length {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) :
    binaryHistoricalMass bins = (binaryHistoricalLeaves bins).length := by
  simp [binaryHistoricalMass, binaryHistoricalLeaves,
    binaryHistoricalNodeForest, foldForestLeaves, Function.comp_def]

/-- Insert one actual bin into an ordered binary frontier.  Unequal levels stop;
equal levels must take a genuine `FoldCarryStep`, after which insertion
continues with the actual merged bin.  There is no constructor from an
unrelated before-forest to an arbitrary after-forest. -/
inductive BinaryHistoricalInsert {Leaf : Type*} :
    BinaryHistoricalBin Leaf → List (BinaryHistoricalBin Leaf) →
      List (BinaryHistoricalBin Leaf) → ℕ → Prop
  | placeEmpty (bin : BinaryHistoricalBin Leaf) :
      BinaryHistoricalInsert bin [] [bin] 0
  | placeBefore (bin head : BinaryHistoricalBin Leaf)
      (rest : List (BinaryHistoricalBin Leaf)) (hlt : bin.level < head.level) :
      BinaryHistoricalInsert bin (head :: rest) (bin :: head :: rest) 0
  | carryEqual (bin head merged : BinaryHistoricalBin Leaf)
      (rest out : List (BinaryHistoricalBin Leaf)) (carries : ℕ)
      (heq : bin.level = head.level)
      (hmergedLevel : merged.level = bin.level + 1)
      (hstep : FoldCarryStep
        (bin.node :: head.node :: binaryHistoricalNodeForest rest)
        (merged.node :: binaryHistoricalNodeForest rest))
      (htail : BinaryHistoricalInsert merged rest out carries) :
      BinaryHistoricalInsert bin (head :: rest) out (carries + 1)

theorem binaryHistoricalInsert_induces_carries {Leaf : Type*}
    {bin : BinaryHistoricalBin Leaf} {before after : List (BinaryHistoricalBin Leaf)}
    {carries : ℕ} (h : BinaryHistoricalInsert bin before after carries) :
    Relation.ReflTransGen FoldCarryStep
      (bin.node :: binaryHistoricalNodeForest before)
      (binaryHistoricalNodeForest after) := by
  induction h with
  | placeEmpty => exact .refl
  | placeBefore => exact .refl
  | carryEqual bin head merged rest out carries heq hlevel hstep htail ih =>
      exact (Relation.ReflTransGen.single hstep).trans ih

theorem binaryHistoricalInsert_orderedLeaves {Leaf : Type*}
    {bin : BinaryHistoricalBin Leaf} {before after : List (BinaryHistoricalBin Leaf)}
    {carries : ℕ} (h : BinaryHistoricalInsert bin before after carries) :
    binaryHistoricalLeaves after =
      bin.node.coveredLeaves ++ binaryHistoricalLeaves before := by
  have hp := repeated_carries_preserve_orderedLeaves
    (binaryHistoricalInsert_induces_carries h)
  simpa [binaryHistoricalLeaves, binaryHistoricalNodeForest, foldForestLeaves] using hp.symm

theorem binaryHistoricalInsert_nodeMass {Leaf : Type*}
    {bin : BinaryHistoricalBin Leaf} {before after : List (BinaryHistoricalBin Leaf)}
    {carries : ℕ} (h : BinaryHistoricalInsert bin before after carries) :
    binaryHistoricalNodeMass after =
      bin.node.mass + binaryHistoricalNodeMass before := by
  have hp := repeated_carries_preserve_mass
    (binaryHistoricalInsert_induces_carries h)
  simpa [binaryHistoricalNodeMass, binaryHistoricalNodeForest, foldForestMass] using hp.symm

theorem binaryHistoricalInsert_summaryMoment {Leaf : Type*}
    {bin : BinaryHistoricalBin Leaf} {before after : List (BinaryHistoricalBin Leaf)}
    {carries : ℕ} (h : BinaryHistoricalInsert bin before after carries) :
    binaryHistoricalSummaryMoment after =
      bin.node.summaryMoment + binaryHistoricalSummaryMoment before := by
  have hp := repeated_carries_preserve_summaryMoment
    (binaryHistoricalInsert_induces_carries h)
  simpa [binaryHistoricalSummaryMoment, binaryHistoricalNodeForest,
    foldForestSummaryMoment] using hp.symm

theorem binaryHistoricalInsert_result_level {Leaf : Type*}
    {bin : BinaryHistoricalBin Leaf} {before after : List (BinaryHistoricalBin Leaf)}
    {carries : ℕ} (h : BinaryHistoricalInsert bin before after carries) :
    ∃ result ∈ after, result.level = bin.level + carries := by
  induction h with
  | placeEmpty bin => exact ⟨bin, by simp⟩
  | placeBefore bin head rest hlt => exact ⟨bin, by simp⟩
  | carryEqual bin head merged rest out carries heq hlevel hstep htail ih =>
      obtain ⟨result, hresult, hresultLevel⟩ := ih
      refine ⟨result, hresult, ?_⟩
      omega

/-- A complete incoming-leaf transition.  Material stays in the exact recent
window while space remains.  Once the window is full, its oldest leaf becomes
an actual level-zero archive bin and enters the genuine carry relation. -/
inductive BinaryFrontierInsertion {Leaf : Type*} {T W : ℕ}
    (incoming : Leaf) (before : BinaryFoldFrontier Leaf T W)
    (after : BinaryFoldFrontier Leaf (T + 1) W) : Prop
  | retainRecent
      (hspace : before.recent.length < W)
      (hrecent : after.recent = before.recent ++ [incoming])
      (hbins : after.historicalBins = before.historicalBins) :
      BinaryFrontierInsertion incoming before after
  | expireAndCarry
      (expired : Leaf) (tail : List Leaf)
      (expiredBin : BinaryHistoricalBin Leaf) (carries : ℕ)
      (hfull : before.recent.length = W)
      (hbeforeRecent : before.recent = expired :: tail)
      (hafterRecent : after.recent = tail ++ [incoming])
      (hexpiredLeaves : expiredBin.node.coveredLeaves = [expired])
      (hexpiredLevel : expiredBin.level = 0)
      (hcarry : BinaryHistoricalInsert expiredBin before.historicalBins
        after.historicalBins carries) :
      BinaryFrontierInsertion incoming before after

theorem frontierInsertion_total_leaf_count {Leaf : Type*} {T W : ℕ}
    {incoming : Leaf} {before : BinaryFoldFrontier Leaf T W}
    {after : BinaryFoldFrontier Leaf (T + 1) W}
    (h : BinaryFrontierInsertion incoming before after) :
    after.historicalMass + after.recent.length =
      before.historicalMass + before.recent.length + 1 := by
  cases h with
  | retainRecent hspace hrecent hbins =>
      simp [BinaryFoldFrontier.historicalMass, hrecent, hbins, Nat.add_assoc]
  | expireAndCarry expired tail expiredBin carries hfull hbefore hafter hexpired hlevel hcarry =>
      have hleaves := binaryHistoricalInsert_orderedLeaves hcarry
      have hmassAfter := binaryHistoricalMass_eq_leaves_length after.historicalBins
      have hmassBefore := binaryHistoricalMass_eq_leaves_length before.historicalBins
      rw [BinaryFoldFrontier.historicalMass, BinaryFoldFrontier.historicalMass,
        hmassAfter, hmassBefore, hleaves, hexpired, hbefore, hafter]
      simp only [List.length_append, List.length_cons, List.length_nil, Nat.zero_add]
      omega

theorem frontierInsertion_expired_archive_exact {Leaf : Type*} {T W : ℕ}
    {incoming expired : Leaf} {tail : List Leaf}
    {before : BinaryFoldFrontier Leaf T W}
    {after : BinaryFoldFrontier Leaf (T + 1) W}
    {expiredBin : BinaryHistoricalBin Leaf} {carries : ℕ}
    (_hbefore : before.recent = expired :: tail)
    (_hafter : after.recent = tail ++ [incoming])
    (hexpired : expiredBin.node.coveredLeaves = [expired])
    (_hlevel : expiredBin.level = 0)
    (hcarry : BinaryHistoricalInsert expiredBin before.historicalBins
      after.historicalBins carries) :
    binaryHistoricalLeaves after.historicalBins =
      [expired] ++ binaryHistoricalLeaves before.historicalBins := by
  rw [binaryHistoricalInsert_orderedLeaves hcarry, hexpired]

/-- The actual terminal carried bin lies in the post-frontier.  Its certified
level gives the finite logarithmic carry bound. -/
theorem frontierInsertion_carryCount_le_log {Leaf : Type*} {T W : ℕ}
    {before : BinaryFoldFrontier Leaf T W}
    {after : BinaryFoldFrontier Leaf (T + 1) W}
    {expiredBin : BinaryHistoricalBin Leaf} {carries : ℕ}
    (hlevel : expiredBin.level = 0)
    (hcarry : BinaryHistoricalInsert expiredBin before.historicalBins
      after.historicalBins carries) :
    carries ≤ Nat.log 2 (T + 1) := by
  obtain ⟨result, hresult, hresultLevel⟩ :=
    binaryHistoricalInsert_result_level hcarry
  have hbound := after.occupied_level_bound result hresult
  omega

theorem frontierInsertion_changedLevelCount_le_log {Leaf : Type*} {T W : ℕ}
    {before : BinaryFoldFrontier Leaf T W}
    {after : BinaryFoldFrontier Leaf (T + 1) W}
    {expiredBin : BinaryHistoricalBin Leaf} {carries : ℕ}
    (hlevel : expiredBin.level = 0)
    (hcarry : BinaryHistoricalInsert expiredBin before.historicalBins
      after.historicalBins carries) :
    carries + 1 ≤ Nat.log 2 (T + 1) + 1 :=
  Nat.succ_le_succ (frontierInsertion_carryCount_le_log hlevel hcarry)

/-- Total cold-archive nodes across resident bins.  Bins are separate roots, so
the list sum counts each stored archive node exactly once. -/
def binaryHistoricalArchiveNodeCount {Leaf : Type*}
    (bins : List (BinaryHistoricalBin Leaf)) : ℕ :=
  (bins.map (fun bin ↦ bin.node.coldArchive.nodeCount)).sum

/-- Exact forest form of the full-binary-tree identity, with one root discount
per independently stored historical bin. -/
theorem binaryHistoricalArchiveNodeCount_add_binCount
    {Leaf : Type*} (bins : List (BinaryHistoricalBin Leaf)) :
    binaryHistoricalArchiveNodeCount bins + bins.length =
      2 * binaryHistoricalMass bins := by
  induction bins with
  | nil => rfl
  | cons bin bins ih =>
      have harchive :=
        FoldArchive.nodeCount_add_one_eq_two_mul_leaves_length bin.node.coldArchive
      rw [bin.node.archive_exact] at harchive
      change bin.node.coldArchive.nodeCount +
          binaryHistoricalArchiveNodeCount bins + (bins.length + 1) =
        2 * (bin.node.coveredLeaves.length + binaryHistoricalMass bins)
      calc
        bin.node.coldArchive.nodeCount + binaryHistoricalArchiveNodeCount bins +
              (bins.length + 1) =
            (bin.node.coldArchive.nodeCount + 1) +
              (binaryHistoricalArchiveNodeCount bins + bins.length) := by omega
        _ = 2 * bin.node.coveredLeaves.length +
              2 * binaryHistoricalMass bins := by rw [harchive, ih]
        _ = 2 * (bin.node.coveredLeaves.length + binaryHistoricalMass bins) := by omega

/-- Finite archive-node bound for an actual frontier.  This is archive storage,
not live attention work and not an asymptotic claim. -/
theorem frontier_archiveNodeCount_le_twice_historicalMass
    {Leaf : Type*} {T W : ℕ} (frontier : BinaryFoldFrontier Leaf T W) :
    binaryHistoricalArchiveNodeCount frontier.historicalBins ≤
      2 * frontier.historicalMass := by
  have h := binaryHistoricalArchiveNodeCount_add_binCount frontier.historicalBins
  unfold BinaryFoldFrontier.historicalMass
  omega

/-! ## C. Exact provenance and unfold -/

namespace FoldArchive

variable {NodeId Leaf : Type*}

/-- One unfold step exists only for an archive parent and returns precisely its
registered children in order. -/
inductive OneStepUnfold : FoldArchive NodeId Leaf → List (FoldArchive NodeId Leaf) → Prop
  | parent (id : NodeId) (left right : FoldArchive NodeId Leaf) :
      OneStepUnfold (.parent id left right) [left, right]

theorem oneStep_registered_children
    {archive : FoldArchive NodeId Leaf} {children : List (FoldArchive NodeId Leaf)}
    (h : OneStepUnfold archive children) :
    children.map nodeId = archive.children := by
  cases h
  rfl

theorem oneStep_leaf_coverage
    {archive : FoldArchive NodeId Leaf} {children : List (FoldArchive NodeId Leaf)}
    (h : OneStepUnfold archive children) :
    children.flatMap leaves = archive.leaves := by
  cases h
  simp

/-- When the registered parent coverage has no duplicates, its two exact child
spans are disjoint. -/
theorem parent_child_spans_disjoint (id : NodeId)
    (left right : FoldArchive NodeId Leaf)
    (h : (leaves (.parent id left right)).Nodup) :
    ∀ a ∈ left.leaves, ∀ b ∈ right.leaves, a ≠ b := by
  exact (List.nodup_append.mp h).2.2

/-- Complete recursive unfold is structurally recursive and therefore
terminates.  It returns ordered archive leaves, not an approximation. -/
def recursiveUnfold : FoldArchive NodeId Leaf → List Leaf
  | .leaf _ token => [token]
  | .parent _ left right => recursiveUnfold left ++ recursiveUnfold right

theorem recursiveUnfold_eq_leaves (archive : FoldArchive NodeId Leaf) :
    recursiveUnfold archive = archive.leaves := by
  induction archive with
  | leaf => rfl
  | parent id left right ihLeft ihRight => simp [recursiveUnfold, leaves, ihLeft, ihRight]

theorem recursiveUnfold_no_new_leaf (archive : FoldArchive NodeId Leaf) (token : Leaf)
    (h : token ∈ recursiveUnfold archive) : token ∈ archive.leaves := by
  simpa [recursiveUnfold_eq_leaves archive] using h

/-- Localized unfolding changes one archive entry and preserves every unrelated
prefix and suffix exactly. -/
theorem localized_unfold_preserves_forest
    (pre post : List (FoldArchive NodeId Leaf))
    {archive : FoldArchive NodeId Leaf} {children : List (FoldArchive NodeId Leaf)}
    (h : OneStepUnfold archive children) :
    (pre ++ children ++ post).flatMap leaves =
      (pre ++ [archive] ++ post).flatMap leaves := by
  simp only [List.flatMap_append]
  rw [oneStep_leaf_coverage h]
  simp

end FoldArchive

namespace FlatFoldNode

variable {NodeId Leaf ArchiveRef : Type*}

/-- Exact admissibility conditions for refolding two registered children into
an existing parent.  They explicitly mention archive and provenance. -/
def AdmissibleRefold (parent left right : FlatFoldNode NodeId Leaf ArchiveRef) : Prop :=
  parent.mass = left.mass + right.mass ∧
  parent.coveredLeaves = left.coveredLeaves ++ right.coveredLeaves ∧
  parent.childProvenance = [left.id, right.id] ∧
  parent.summaryMoment = left.summaryMoment + right.summaryMoment ∧
  parent.coldArchive = .parent parent.id left.coldArchive right.coldArchive

/-- This projection theorem uses only the mass, coverage, and summary clauses
of admissibility.  Archive/provenance preservation is stated by the stronger
`unfold_refold_verifiedView` below. -/
theorem unfold_refold_preserves_conservativeView
    (parent left right : FlatFoldNode NodeId Leaf ArchiveRef)
    (newArchiveRef : ArchiveRef) (h : AdmissibleRefold parent left right) :
    conservativeView (merge parent.id newArchiveRef left right) =
      conservativeView parent := by
  rcases h with ⟨hmass, hleaves, _hchildren, hsummary, _harchive⟩
  ext <;> simp [conservativeView, merge, hmass, hleaves, hsummary]

/-- The refold view whose equality includes the registered children and exact
cold archive, rather than silently projecting them away. -/
@[ext] structure VerifiedRefoldView (NodeId Leaf ArchiveRef : Type*) where
  mass : ℝ
  orderedLeaves : List Leaf
  childProvenance : List NodeId
  summaryMoment : ℝ
  coldArchive : FoldArchive NodeId Leaf

def verifiedRefoldView (node : FlatFoldNode NodeId Leaf ArchiveRef) :
    VerifiedRefoldView NodeId Leaf ArchiveRef where
  mass := node.mass
  orderedLeaves := node.coveredLeaves
  childProvenance := node.childProvenance
  summaryMoment := node.summaryMoment
  coldArchive := node.coldArchive

/-- Unfold followed by admissible refold preserves conservation, ordered
coverage, registered child provenance, and the exact archive.  Every clause of
`AdmissibleRefold` is load-bearing in this conclusion. -/
theorem unfold_refold_verifiedView
    (parent left right : FlatFoldNode NodeId Leaf ArchiveRef)
    (newArchiveRef : ArchiveRef) (h : AdmissibleRefold parent left right) :
    verifiedRefoldView (merge parent.id newArchiveRef left right) =
      verifiedRefoldView parent := by
  rcases h with ⟨hmass, hleaves, hchildren, hsummary, harchive⟩
  ext <;> simp [verifiedRefoldView, merge, hmass, hleaves, hchildren,
    hsummary, harchive]

end FlatFoldNode

/-! ## D. Runtime conformance receipts -/

/-- Untrusted runtime data.  Validation below relates every semantic field to a
formal node.  Merely constructing this record proves nothing. -/
structure FoldRuntimeReceipt (NodeId Leaf ArchiveRef : Type*) where
  nodeId : NodeId
  level : ℕ
  capacityClass : ℕ
  mass : ℝ
  childIds : List NodeId
  coveredLeaves : List Leaf
  summaryMoment : ℝ
  phaseFingerprint : Option ℂ
  archiveRef : ArchiveRef
  archive : FoldArchive NodeId Leaf

/-- The checkable storage correspondence predicate.  Candidate scores and
payload digests are deliberately absent: the selector layer owns and validates
those fields in its separate physical-selection receipt. -/
def ValidFoldRuntimeReceipt
    {NodeId Leaf ArchiveRef : Type*}
    (receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef)
    (node : FlatFoldNode NodeId Leaf ArchiveRef) : Prop :=
  receipt.nodeId = node.id ∧
  receipt.level = node.level ∧
  receipt.capacityClass = node.capacityClass ∧
  receipt.mass = node.mass ∧
  receipt.childIds = node.childProvenance ∧
  receipt.coveredLeaves = node.coveredLeaves ∧
  receipt.summaryMoment = node.summaryMoment ∧
  receipt.phaseFingerprint = node.phaseFingerprint ∧
  receipt.archiveRef = node.archiveRef ∧
  receipt.archive = node.coldArchive

theorem validReceipt_mass_positive
    {NodeId Leaf ArchiveRef : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) : 0 < receipt.mass := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, hmass, _hchildren,
    _hleaves, _hsummary, _hphase, _href, _harchive⟩
  rw [hmass]
  exact node.mass_pos

theorem validReceipt_archive_exact
    {NodeId Leaf ArchiveRef : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) :
    receipt.archive.leaves = receipt.coveredLeaves := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, _hmass, _hchildren,
    hleaves, _hsummary, _hphase, _href, harchive⟩
  rw [harchive, hleaves]
  exact node.archive_exact

theorem validReceipt_child_provenance_exact
    {NodeId Leaf ArchiveRef : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) :
    receipt.archive.children = receipt.childIds := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, _hmass, hchildren,
    _hleaves, _hsummary, _hphase, _href, harchive⟩
  rw [harchive, hchildren]
  exact node.provenance_exact

theorem validReceipt_recursive_unfold_exact
    {NodeId Leaf ArchiveRef : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) :
    receipt.archive.recursiveUnfold = receipt.coveredLeaves := by
  rw [FoldArchive.recursiveUnfold_eq_leaves, validReceipt_archive_exact h]

/-- Untrusted frontier receipt. -/
structure FoldFrontierReceipt where
  time : ℕ
  window : ℕ
  recentCount : ℕ
  occupiedLevels : Finset ℕ
  historicalMass : ℕ

def ValidFoldFrontierReceipt {Leaf : Type*} {T W : ℕ}
    (receipt : FoldFrontierReceipt) (frontier : BinaryFoldFrontier Leaf T W) : Prop :=
  receipt.time = T ∧
  receipt.window = W ∧
  receipt.recentCount = frontier.recent.length ∧
  receipt.occupiedLevels = frontier.occupiedLevels ∧
  receipt.historicalMass = frontier.historicalMass

theorem validFrontierReceipt_inherits_bounds
    {Leaf : Type*} {T W : ℕ} {receipt : FoldFrontierReceipt}
    {frontier : BinaryFoldFrontier Leaf T W}
    (h : ValidFoldFrontierReceipt receipt frontier) :
    receipt.occupiedLevels.card ≤ Nat.log 2 receipt.time + 1 ∧
    receipt.recentCount + receipt.occupiedLevels.card ≤
      receipt.window + (Nat.log 2 receipt.time + 1) ∧
    receipt.historicalMass + receipt.recentCount = receipt.time := by
  rcases h with ⟨htime, hwindow, hrecent, hlevels, hmass⟩
  constructor
  · simpa [htime, hlevels] using frontier.occupied_bin_count_le
  constructor
  · simpa [htime, hwindow, hrecent, hlevels] using frontier.live_flat_frontier_le
  · simpa [htime, hrecent, hmass] using frontier.total_archived_and_recent_mass

/-!
Scientific boundary: these inheritance theorems are conditional.  This module
does not construct a receipt from Python or assert that any current runtime
satisfies `ValidFoldRuntimeReceipt` or
`ValidFoldFrontierReceipt`.
-/

end Foundation.Rung0
