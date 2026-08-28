/-
Rung 0 — load-bearing composition of the archive-backed Fold runtime law,
the frozen physical authorizer, and the populated structural NPD quotient.

The central witness in this file binds one actual frontier, one NPD hierarchy,
one frozen deployment receipt, one quotient-derived score process, one
registered recursive selector, and the retained archives.  None of these
bindings asserts that Python has produced such a witness.
-/
import Foundation.Rung0_Substrate.FlatFoldRuntime
import Foundation.Rung0_Substrate.FrozenPhysicalCandidateLaw
import Foundation.Rung0_Substrate.CoherenceShannonRepair
import Foundation.Rung0_Substrate.NPDGeometricCoarsening
import Foundation.Rung0_Substrate.NestedFoldComplexity

namespace Foundation.Rung0

open scoped BigOperators

/-! ## Archive-backed flat nodes as one quotient carrier -/

structure FlatFoldNPDLeafFamily
    (NodeId Leaf ArchiveRef : Type*) where
  childCount : ℕ
  parentCount : ℕ
  parentOf : Fin childCount → Fin parentCount
  parent_surjective : Function.Surjective parentOf
  node : Fin childCount → FlatFoldNode NodeId Leaf ArchiveRef

namespace FlatFoldNPDLeafFamily

variable {NodeId Leaf ArchiveRef : Type*}

def leafMass (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    Fin family.childCount → ℝ :=
  fun child ↦ (family.node child).mass

theorem leafMass_pos (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (child : Fin family.childCount) : 0 < family.leafMass child :=
  (family.node child).mass_pos

noncomputable def parentMass
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    Fin family.parentCount → ℝ :=
  clusterMass family.parentOf family.leafMass

theorem parentMass_total
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    (∑ parent, family.parentMass parent) =
      ∑ child, (family.node child).mass := by
  simpa [parentMass, leafMass] using
    clusterMass_total family.parentOf family.leafMass

/-- Exact retained child content for one quotient parent.  Pairing the archive
reference with the archive itself prevents a degenerate reference type from
erasing provenance. -/
noncomputable def parentArchiveBundle
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (parent : Fin family.parentCount) :
    List (ArchiveRef × FoldArchive NodeId Leaf) :=
  ((Finset.univ.filter (fun child => family.parentOf child = parent)).toList.map
    (fun child => ((family.node child).archiveRef,
      (family.node child).coldArchive)))

/-- A formal quotient parent stores, rather than retrospectively rediscovers,
the mass and exact archive bundle of its child fiber. -/
structure QuotientParent
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) where
  index : Fin family.parentCount
  mass : ℝ
  archivedChildren : List (ArchiveRef × FoldArchive NodeId Leaf)

noncomputable def coarsenParent
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (parent : Fin family.parentCount) : family.QuotientParent where
  index := parent
  mass := family.parentMass parent
  archivedChildren := family.parentArchiveBundle parent

@[simp] theorem coarsenParent_mass
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (parent : Fin family.parentCount) :
    (family.coarsenParent parent).mass = family.parentMass parent := rfl

theorem mem_coarsenParent_archivedChildren_iff
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (parent : Fin family.parentCount)
    (entry : ArchiveRef × FoldArchive NodeId Leaf) :
    entry ∈ (family.coarsenParent parent).archivedChildren ↔
      ∃ child, family.parentOf child = parent ∧
        entry = ((family.node child).archiveRef,
          (family.node child).coldArchive) := by
  simp [coarsenParent, parentArchiveBundle, eq_comm]

theorem child_archive_stored
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (child : Fin family.childCount) :
    ((family.node child).archiveRef, (family.node child).coldArchive) ∈
      (family.coarsenParent (family.parentOf child)).archivedChildren := by
  exact (family.mem_coarsenParent_archivedChildren_iff
    (family.parentOf child) _).2 ⟨child, rfl, rfl⟩

end FlatFoldNPDLeafFamily

/-! ## A genuine recursive NPD index path -/

/-- One active component map, with its codomain cast to the next stored active
cardinality. -/
def NPDDirectedGeometricProcess.parentIndexAt
    (process : NPDDirectedGeometricProcess)
    (level : ℕ) (hlevel : level < process.depth) :
    Fin (process.activeSize level) → Fin (process.activeSize (level + 1)) :=
  fun child ↦
    Fin.cast (process.activeSize_succ level hlevel).symm
      ((process.geometry.level (process.activeSize level)).parentOf child)

/-- Compose every registered component map from the flat base through a chosen
level. -/
def NPDDirectedGeometricProcess.ascendIndex
    (process : NPDDirectedGeometricProcess) :
    (level : ℕ) → level ≤ process.depth →
      Fin (process.activeSize 0) → Fin (process.activeSize level)
  | 0, _, child => child
  | level + 1, hdepth, child =>
      let hlevel : level < process.depth := Nat.lt_of_succ_le hdepth
      process.parentIndexAt level hlevel
        (process.ascendIndex level (Nat.le_of_lt hlevel) child)

/-- A registered top-down selector returns a base child whose composed parent
is exactly the queried top node. -/
structure NPDRecursiveLeafSelector (process : NPDDirectedGeometricProcess) where
  selectLeaf : Fin (process.activeSize process.depth) →
    Fin (process.activeSize 0)
  reaches_selected_parent : ∀ parent,
    process.ascendIndex process.depth (Nat.le_refl _)
      (selectLeaf parent) = parent

/-- The real number of sibling candidates inspected at one selected level:
the cardinality of the chosen parent's child fiber. -/
noncomputable def NPDRecursiveLeafSelector.candidatesScoredAt
    (process : NPDDirectedGeometricProcess)
    (selector : NPDRecursiveLeafSelector process)
    (top : Fin (process.activeSize process.depth))
    (level : ℕ) : ℕ :=
  if hlevel : level < process.depth then
    (Finset.univ.filter (fun child : Fin (process.activeSize level) =>
      process.parentIndexAt level hlevel child =
        process.ascendIndex (level + 1) hlevel (selector.selectLeaf top))).card
  else 0

/-! ## One load-bearing composition witness -/

/-- The complete conditional bridge.  Candidate selection, emitted scores,
NPD quotient errors, recursive retrieval, frontier work, and archives are
jointly bound here rather than passed as unrelated theorem arguments. -/
structure FoldRuntimeNPDCompositionWitness
    (Leaf candidate digest : Type*)
    [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
    (T W branching contraction : ℕ)
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (referenceStrength : Fin 32 → ℝ) where
  frontier : BinaryFoldFrontier Leaf T W
  hierarchy : NPDDirectedGeometricProcess
  hierarchy_depth_pos : 0 < hierarchy.depth
  baseNode : Fin (hierarchy.activeSize 0) → FlatFoldNode ℕ Leaf ℕ
  baseMass_exact : ∀ child,
    (baseNode child).mass = hierarchy.mass (hierarchy.activeSize 0) child
  baseNode_window_bound : ∀ child, 0 < (baseNode child).coveredLeaves.length ∧
    (baseNode child).coveredLeaves.length ≤ W
  base_covers_frontier :
    foldForestLeaves (List.ofFn baseNode) =
      binaryHistoricalLeaves frontier.historicalBins ++ frontier.recent
  initial_size_exact : hierarchy.activeSize 0 = T ⌈/⌉ W
  recursiveSelector : NPDRecursiveLeafSelector hierarchy
  selectedTop : Fin (hierarchy.activeSize hierarchy.depth)
  candidateLeaf : candidate → Fin (hierarchy.activeSize 0)
  candidateLeaf_bijective : Function.Bijective candidateLeaf
  storageReceipt : ∀ _child, FoldRuntimeReceipt ℕ Leaf ℕ
  storageReceipt_valid : ∀ child,
    ValidFoldRuntimeReceipt (storageReceipt child) (baseNode child)
  deployment : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
    nativeRank payloadDigest nativeEmission physicalEmission referenceStrength
  selected_leaf_exact : recursiveSelector.selectLeaf selectedTop =
    candidateLeaf deployment.deployed
  scoreProcess : CandidateDirectedFoldProcess candidate hierarchy.depth
  exactScore_is_emittedAction :
    scoreProcess.exactScore = emittedPhysicalAction physicalEmission
  quotient_steps_are_hierarchy_steps : ∀ c level (hlevel : level < hierarchy.depth),
    (scoreProcess.chain c).step level = hierarchy.stepAt ⟨level, hlevel⟩
  contraction_gt_one : 1 < contraction
  terminal_nonempty : 0 < hierarchy.activeSize hierarchy.depth
  contracts : GeometricContraction hierarchy.activeSize contraction hierarchy.depth
  branching_bound : ∀ level < hierarchy.depth,
    recursiveSelector.candidatesScoredAt hierarchy selectedTop level ≤ branching

namespace FoldRuntimeNPDCompositionWitness

variable {Leaf candidate digest : Type*}
  [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
  {T W branching contraction : ℕ}
  {aggregateResidual idealAction : candidate → ℝ}
  {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
  {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
  {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
  {referenceStrength : Fin 32 → ℝ}

noncomputable def baseFamily
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    FlatFoldNPDLeafFamily ℕ Leaf ℕ where
  childCount := w.hierarchy.activeSize 0
  parentCount :=
    w.hierarchy.geometry.componentCount (w.hierarchy.activeSize 0)
  parentOf :=
    (w.hierarchy.geometry.level (w.hierarchy.activeSize 0)).parentOf
  parent_surjective :=
    (w.hierarchy.geometry.level (w.hierarchy.activeSize 0)).parent_surjective
  node := w.baseNode

noncomputable def candidateLeafEquiv
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    candidate ≃ Fin (w.hierarchy.activeSize 0) :=
  Equiv.ofBijective w.candidateLeaf w.candidateLeaf_bijective

theorem candidate_card_eq_baseSize
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    Fintype.card candidate = w.hierarchy.activeSize 0 := by
  simpa using Fintype.card_congr w.candidateLeafEquiv

/-- A stored parent at any recursive NPD level retains exact base archive
content, not only opaque reference values. -/
structure StoredArchiveParent (NodeId Leaf ArchiveRef : Type*) (count : ℕ) where
  index : Fin count
  archivedBaseChildren : List (ArchiveRef × FoldArchive NodeId Leaf)

noncomputable def archiveBundleAt
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : ℕ) (hlevel : level ≤ w.hierarchy.depth)
    (parent : Fin (w.hierarchy.activeSize level)) :
    List (ℕ × FoldArchive ℕ Leaf) :=
  ((Finset.univ.filter (fun child : Fin (w.hierarchy.activeSize 0) =>
      w.hierarchy.ascendIndex level hlevel child = parent)).toList.map
    (fun child => ((w.baseNode child).archiveRef,
      (w.baseNode child).coldArchive)))

noncomputable def storedParentAt
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : ℕ) (hlevel : level ≤ w.hierarchy.depth)
    (parent : Fin (w.hierarchy.activeSize level)) :
    StoredArchiveParent ℕ Leaf ℕ (w.hierarchy.activeSize level) where
  index := parent
  archivedBaseChildren := w.archiveBundleAt level hlevel parent

theorem mem_storedParentAt_iff
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : ℕ) (hlevel : level ≤ w.hierarchy.depth)
    (parent : Fin (w.hierarchy.activeSize level))
    (entry : ℕ × FoldArchive ℕ Leaf) :
    entry ∈ (w.storedParentAt level hlevel parent).archivedBaseChildren ↔
      ∃ child, w.hierarchy.ascendIndex level hlevel child = parent ∧
        entry = ((w.baseNode child).archiveRef,
          (w.baseNode child).coldArchive) := by
  simp [storedParentAt, archiveBundleAt, eq_comm]

/-- The first NPD parent really stores every child archive in its exact fiber. -/
theorem firstParent_stores_child_archive
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (child : Fin (w.hierarchy.activeSize 0)) :
    ((w.baseNode child).archiveRef, (w.baseNode child).coldArchive) ∈
      (w.baseFamily.coarsenParent
        ((w.hierarchy.geometry.level (w.hierarchy.activeSize 0)).parentOf child)
      ).archivedChildren :=
  w.baseFamily.child_archive_stored child

/-- The mass stored at the first successor state is the mass of the exact
archive-backed flat family, not an unrelated quotient carrier. -/
theorem firstSuccessorMass_eq_flatParentMass
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    w.hierarchy.mass
        (w.hierarchy.geometry.componentCount (w.hierarchy.activeSize 0)) =
      w.baseFamily.parentMass := by
  have hmass := w.hierarchy.mass_compatible
    (⟨0, w.hierarchy_depth_pos⟩ : Fin w.hierarchy.depth)
  rw [hmass]
  congr 1
  funext child
  exact (w.baseMass_exact child).symm

/-- Every active NPD mass pushforward preserves total mass. -/
theorem activeStep_totalMass_preserved
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : Fin w.hierarchy.depth) :
    (∑ parent,
        w.hierarchy.mass
          (w.hierarchy.geometry.componentCount
            (w.hierarchy.activeSize level.val)) parent) =
      ∑ child, w.hierarchy.mass (w.hierarchy.activeSize level.val) child := by
  rw [w.hierarchy.mass_compatible level]
  exact clusterMass_total
    (w.hierarchy.geometry.level
      (w.hierarchy.activeSize level.val)).parentOf
    (w.hierarchy.mass (w.hierarchy.activeSize level.val))

/-- Recursive NPD selection reaches the deployed flat node, after which the
validated retained archive unfolds to exactly that node's ordered leaves. -/
theorem selectedPath_twoStageRecovery_exact
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    w.hierarchy.ascendIndex w.hierarchy.depth (Nat.le_refl _)
        (w.candidateLeaf w.deployment.deployed) = w.selectedTop ∧
      (w.storageReceipt (w.candidateLeaf w.deployment.deployed)).archive.recursiveUnfold =
        (w.baseNode (w.candidateLeaf w.deployment.deployed)).coveredLeaves ∧
      ((w.baseNode (w.candidateLeaf w.deployment.deployed)).archiveRef,
          (w.baseNode (w.candidateLeaf w.deployment.deployed)).coldArchive) ∈
        (w.storedParentAt w.hierarchy.depth (Nat.le_refl _) w.selectedTop
          ).archivedBaseChildren := by
  have hroute := w.recursiveSelector.reaches_selected_parent w.selectedTop
  rw [w.selected_leaf_exact] at hroute
  refine ⟨hroute, ?_, ?_⟩
  · rw [validReceipt_recursive_unfold_exact
      (w.storageReceipt_valid (w.candidateLeaf w.deployment.deployed))]
    exact (w.storageReceipt_valid
      (w.candidateLeaf w.deployment.deployed)).2.2.2.2.2.1
  · exact (w.mem_storedParentAt_iff w.hierarchy.depth (Nat.le_refl _)
      w.selectedTop _).2
      ⟨w.candidateLeaf w.deployment.deployed, hroute, rfl⟩

/-- The frozen physical winner survives the quotient error envelope, and the
score process's local steps are simultaneously certified as the stored NPD
hierarchy's real steps. -/
theorem physicalWinner_preserved_by_bound_hierarchy
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (hmargin : HasWinnerMargin (emittedPhysicalAction physicalEmission)
      w.deployment.selector.physical
      (foldErrorEnvelope (fun _ ↦ 1) w.scoreProcess.uniformLocalError 0
        w.hierarchy.depth)) :
    IsStrictTopOne w.scoreProcess.foldedScore w.deployment.selector.physical ∧
      ∀ level (hlevel : level < w.hierarchy.depth),
        (w.scoreProcess.chain w.deployment.selector.physical).step level =
          w.hierarchy.stepAt ⟨level, hlevel⟩ := by
  have hmargin' : HasWinnerMargin w.scoreProcess.exactScore
      w.deployment.selector.physical
      (foldErrorEnvelope (fun _ ↦ 1) w.scoreProcess.uniformLocalError 0
        w.hierarchy.depth) := by
    rw [w.exactScore_is_emittedAction]
    exact hmargin
  exact ⟨topOne_stable_of_candidateDirectedFoldProcess w.scoreProcess
      w.deployment.selector.physical hmargin',
    fun level hlevel ↦
      w.quotient_steps_are_hierarchy_steps w.deployment.selector.physical
        level hlevel⟩

/-- Explicit slack preserves the scalar and coherence locks derived by the
same frozen deployment receipt. -/
theorem authorization_preserved_of_slack
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    {strength' threshold' : ℝ} {coherence' : candidate → ℝ}
    {strengthError thresholdError coherenceError : ℝ}
    (hswitch : w.deployment.selector.physical ≠ w.deployment.selector.native)
    (hse : 0 ≤ strengthError) (hte : 0 ≤ thresholdError)
    (hce : 0 ≤ coherenceError)
    (hstrength : w.deployment.threshold + strengthError + thresholdError ≤
      w.deployment.strength)
    (hstrengthErr : |strength' - w.deployment.strength| ≤ strengthError)
    (hthresholdErr : |threshold' - w.deployment.threshold| ≤ thresholdError)
    (hcoherence : (w.deployment.coherence w.deployment.selector.native : ℝ) +
        2 * coherenceError ≤
      (w.deployment.coherence w.deployment.selector.physical : ℝ))
    (hcoherenceErr : ∀ j,
      |coherence' j - (w.deployment.coherence j : ℝ)| ≤ coherenceError) :
    w.deployment.selector.physical ≠ w.deployment.selector.native ∧
      threshold' ≤ strength' ∧
      coherence' w.deployment.selector.native ≤
        coherence' w.deployment.selector.physical :=
  scalarAuthorizationLocks_stable_of_error_slack hswitch hse hte hce
    hstrength hstrengthErr hthresholdErr hcoherence hcoherenceErr

/-- The selected-path fiber count is the actual candidates-scored function;
there is no caller-supplied zero-work escape hatch. -/
noncomputable def candidatesScored
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) : ℕ → ℕ :=
  w.recursiveSelector.candidatesScoredAt w.hierarchy w.selectedTop

theorem activeWork_le_window_add_branching_mul_depth
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    w.frontier.recent.length +
        traversalScoreWork w.candidatesScored w.hierarchy.depth ≤
      W + branching * w.hierarchy.depth := by
  exact Nat.add_le_add w.frontier.recent_bound
    (traversalScoreWork_le w.candidatesScored branching w.hierarchy.depth
      w.branching_bound)

theorem depth_le_log_ceilDiv
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    w.hierarchy.depth ≤ Nat.log contraction (T ⌈/⌉ W) := by
  rw [← w.initial_size_exact]
  exact contraction_depth_le_log w.hierarchy.activeSize contraction
    w.hierarchy.depth w.contraction_gt_one w.terminal_nonempty w.contracts

theorem activeWork_le_window_add_branching_mul_log
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    w.frontier.recent.length +
        traversalScoreWork w.candidatesScored w.hierarchy.depth ≤
      W + branching * Nat.log contraction (T ⌈/⌉ W) := by
  exact w.activeWork_le_window_add_branching_mul_depth.trans
    (Nat.add_le_add_left (Nat.mul_le_mul_left branching w.depth_le_log_ceilDiv) W)

/-- The base flat partition covers the same ordered material as the actual
frontier and therefore contains exactly `T` leaves. -/
theorem baseLeafCount_eq_arrivals
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    (foldForestLeaves (List.ofFn w.baseNode)).length = T := by
  calc
    (foldForestLeaves (List.ofFn w.baseNode)).length =
        (binaryHistoricalLeaves w.frontier.historicalBins).length +
          w.frontier.recent.length := by
      simpa using congrArg List.length w.base_covers_frontier
    _ = w.frontier.historicalMass + w.frontier.recent.length := by
      rw [BinaryFoldFrontier.historicalMass,
        binaryHistoricalMass_eq_leaves_length]
    _ = T := w.frontier.total_archived_and_recent_mass

theorem basePartition_window_bound
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    (foldForestLeaves (List.ofFn w.baseNode)).length = T ∧
      ∀ child, 0 < (w.baseNode child).coveredLeaves.length ∧
        (w.baseNode child).coveredLeaves.length ≤ W :=
  ⟨w.baseLeafCount_eq_arrivals, w.baseNode_window_bound⟩

/-- Actual cold archive nodes are linearly bounded by the exact historical
leaf count, separately from live attention/traversal work. -/
theorem archiveNodeCount_le_twice_arrivals
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    binaryHistoricalArchiveNodeCount w.frontier.historicalBins ≤ 2 * T := by
  have harchive :=
    frontier_archiveNodeCount_le_twice_historicalMass w.frontier
  have hmass : w.frontier.historicalMass ≤ T := by
    have htotal := w.frontier.total_archived_and_recent_mass
    omega
  exact harchive.trans (Nat.mul_le_mul_left 2 hmass)

/-- The two finite resource statements are returned together but never
identified: cold archive storage is linear in arrivals, while live work is
bounded by the recent window plus selected-path traversal. -/
theorem archiveStorage_and_liveWork_separated
    (w : FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) :
    binaryHistoricalArchiveNodeCount w.frontier.historicalBins ≤ 2 * T ∧
      w.frontier.recent.length +
          traversalScoreWork w.candidatesScored w.hierarchy.depth ≤
        W + branching * w.hierarchy.depth :=
  ⟨w.archiveNodeCount_le_twice_arrivals,
    w.activeWork_le_window_add_branching_mul_depth⟩

end FoldRuntimeNPDCompositionWitness

/-!
Scientific boundary.  The witness is conditional and is not constructed from
the Python runtime.  Nothing here proves runtime clustering equals
`CoherentBond`, the four-feature action is universally semantic, R35 passes,
coherence equals current/Fiedler/residual/Shannon information, summaries
reconstruct archives, generalized vector/Lohe dynamics, hardware latency,
inference speed, arbitrary-text transfer, larger-model transfer, or
billion-token behavior.  Python floating-point conformance, current/residual
bridges, and empirical/statistical gates remain separate checked obligations.
-/

end Foundation.Rung0
