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

/-- A certified binary-counter/LSM frontier after `T` leaves have arrived.
`occupiedLevels` is a finset, so at most one completed bin occupies a level.
The recent window remains exact and unfolded. -/
structure BinaryFoldFrontier (Leaf : Type*) (T W : ℕ) where
  recent : List Leaf
  occupiedLevels : Finset ℕ
  recent_bound : recent.length ≤ W
  occupied_level_bound : ∀ level ∈ occupiedLevels, level ≤ Nat.log 2 T
  historicalMass : ℕ
  historicalMass_eq : historicalMass = ∑ level ∈ occupiedLevels, 2 ^ level
  total_accounting : historicalMass + recent.length = T

namespace BinaryFoldFrontier

variable {Leaf : Type*} {T W : ℕ}

/-- A finset representation gives the one-bin-per-level invariant exactly. -/
theorem at_most_one_bin_per_level (frontier : BinaryFoldFrontier Leaf T W)
    (level : ℕ) (h₁ h₂ : level ∈ frontier.occupiedLevels) : h₁ = h₂ := by
  exact Subsingleton.elim h₁ h₂

/-- Explicit finite historical-bin bound. -/
theorem occupied_bin_count_le (frontier : BinaryFoldFrontier Leaf T W) :
    frontier.occupiedLevels.card ≤ Nat.log 2 T + 1 := by
  have hsubset : frontier.occupiedLevels ⊆ Finset.range (Nat.log 2 T + 1) := by
    intro level hlevel
    simp only [Finset.mem_range]
    exact Nat.lt_succ_of_le (frontier.occupied_level_bound level hlevel)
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
    frontier.historicalMass = ∑ level ∈ frontier.occupiedLevels, 2 ^ level :=
  frontier.historicalMass_eq

end BinaryFoldFrontier

/-- Actual levels whose occupancy differs between two frontiers. -/
def binaryChangedLevels {Leaf : Type*} {T W : ℕ}
    (before : BinaryFoldFrontier Leaf T W)
    (after : BinaryFoldFrontier Leaf (T + 1) W) : Finset ℕ :=
  (before.occupiedLevels \ after.occupiedLevels) ∪
    (after.occupiedLevels \ before.occupiedLevels)

/-- A certified insertion/carry transition.  Levels below `lastChanged` were
occupied, that level was the first empty bin, and the post-frontier is obtained
by deleting the carried prefix and inserting that bin.  Thus the changed set is
derived from the two frontiers rather than stored as a free certificate. -/
structure BinaryCarryTransition (Leaf : Type*) (T W : ℕ)
    (before : BinaryFoldFrontier Leaf T W)
    (after : BinaryFoldFrontier Leaf (T + 1) W) where
  lastChanged : ℕ
  lower_occupied : ∀ level < lastChanged, level ∈ before.occupiedLevels
  first_empty : lastChanged ∉ before.occupiedLevels
  after_levels_eq : after.occupiedLevels =
    insert lastChanged (before.occupiedLevels \ Finset.range (lastChanged + 1))
  lastChanged_bound : lastChanged ≤ Nat.log 2 (T + 1)

namespace BinaryCarryTransition

variable {Leaf : Type*} {T W : ℕ}
  {before : BinaryFoldFrontier Leaf T W}
  {after : BinaryFoldFrontier Leaf (T + 1) W}

theorem level_zero_changed (step : BinaryCarryTransition Leaf T W before after) :
    0 ∈ binaryChangedLevels before after := by
  by_cases hzero : step.lastChanged = 0
  · have hempty0 : 0 ∉ before.occupiedLevels := by
      simpa [hzero] using step.first_empty
    simp [binaryChangedLevels, step.after_levels_eq, hzero, hempty0]
  · have hlt : 0 < step.lastChanged := Nat.pos_of_ne_zero hzero
    have hbefore := step.lower_occupied 0 hlt
    have hne : 0 ≠ step.lastChanged := Nat.ne_of_lt hlt
    have hnotafter : 0 ∉ after.occupiedLevels := by
      rw [step.after_levels_eq]
      simp [hne, Nat.lt_succ_of_lt hlt]
    exact Finset.mem_union_left _ (Finset.mem_sdiff.mpr ⟨hbefore, hnotafter⟩)

/-- The occupancy update makes the actual symmetric-difference set exactly the
contiguous carry chain. -/
theorem changedLevels_eq_range
    (step : BinaryCarryTransition Leaf T W before after) :
    binaryChangedLevels before after = Finset.range (step.lastChanged + 1) := by
  ext level
  rw [binaryChangedLevels, step.after_levels_eq]
  by_cases hlt : level < step.lastChanged
  · have hbefore := step.lower_occupied level hlt
    have hne : level ≠ step.lastChanged := Nat.ne_of_lt hlt
    have hrange : level < step.lastChanged + 1 :=
      lt_trans hlt (Nat.lt_succ_self step.lastChanged)
    simp [hbefore, hne, hrange]
  · by_cases heq : level = step.lastChanged
    · subst level
      simp [step.first_empty]
    · have hklt : step.lastChanged < level :=
        lt_of_le_of_ne (Nat.le_of_not_gt hlt) (Ne.symm heq)
      have hnotrange : ¬ level < step.lastChanged + 1 :=
        Nat.not_lt_of_ge (Nat.succ_le_of_lt hklt)
      simp [heq, hnotrange]

/-- One insertion touches at most one finite binary carry chain. -/
theorem changed_level_count_le (step : BinaryCarryTransition Leaf T W before after) :
    (binaryChangedLevels before after).card ≤ Nat.log 2 (T + 1) + 1 := by
  rw [changedLevels_eq_range step, Finset.card_range]
  exact Nat.succ_le_succ step.lastChanged_bound

end BinaryCarryTransition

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

/-- Unfold followed by an admissible refold preserves exactly the conservative
view.  The theorem needs the archive/provenance witness; summary data alone is
insufficient. -/
theorem unfold_refold_preserves_conservativeView
    (parent left right : FlatFoldNode NodeId Leaf ArchiveRef)
    (newArchiveRef : ArchiveRef) (h : AdmissibleRefold parent left right) :
    conservativeView (merge parent.id newArchiveRef left right) =
      conservativeView parent := by
  rcases h with ⟨hmass, hleaves, _hchildren, hsummary, _harchive⟩
  ext <;> simp [conservativeView, merge, hmass, hleaves, hsummary]

end FlatFoldNode

/-! ## D. Runtime conformance receipts -/

/-- Untrusted runtime data.  Validation below relates every semantic field to a
formal node.  Merely constructing this record proves nothing. -/
structure FoldRuntimeReceipt
    (NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*) where
  nodeId : NodeId
  level : ℕ
  capacityClass : ℕ
  mass : ℝ
  childIds : List NodeId
  coveredLeaves : List Leaf
  summaryMoment : ℝ
  phaseFingerprint : Option ℂ
  candidateScores : List (Candidate × ℝ)
  payloadDigest : PayloadDigest
  archiveRef : ArchiveRef
  archive : FoldArchive NodeId Leaf

/-- The checkable correspondence predicate.  Candidate scores and payload
digest remain receipt data for later laws; this layer makes no claim about
their empirical origin. -/
def ValidFoldRuntimeReceipt
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    (receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest)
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
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) : 0 < receipt.mass := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, hmass, _hchildren,
    _hleaves, _hsummary, _hphase, _href, _harchive⟩
  rw [hmass]
  exact node.mass_pos

theorem validReceipt_archive_exact
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) :
    receipt.archive.leaves = receipt.coveredLeaves := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, _hmass, _hchildren,
    hleaves, _hsummary, _hphase, _href, harchive⟩
  rw [harchive, hleaves]
  exact node.archive_exact

theorem validReceipt_child_provenance_exact
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest}
    {node : FlatFoldNode NodeId Leaf ArchiveRef}
    (h : ValidFoldRuntimeReceipt receipt node) :
    receipt.archive.children = receipt.childIds := by
  rcases h with ⟨_hid, _hlevel, _hcapacity, _hmass, hchildren,
    _hleaves, _hsummary, _hphase, _href, harchive⟩
  rw [harchive, hchildren]
  exact node.provenance_exact

theorem validReceipt_recursive_unfold_exact
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    {receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest}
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
does not construct a receipt from Python, validate a payload digest, or assert
that any current runtime satisfies `ValidFoldRuntimeReceipt` or
`ValidFoldFrontierReceipt`.
-/

end Foundation.Rung0
