/-
Rung 0 — conditional composition of the archive-backed Fold runtime law with
the structural NPD quotient hierarchy.

This module does not manufacture a runtime receipt or an NPD process.  It
states the exact compatibility predicates and then derives mass, provenance,
winner, authorization, recovery, and finite traversal consequences.  Cold
archive storage remains separate from live traversal work throughout.
-/
import Foundation.Rung0_Substrate.FlatFoldRuntime
import Foundation.Rung0_Substrate.FrozenPhysicalCandidateLaw
import Foundation.Rung0_Substrate.CoherenceShannonRepair
import Foundation.Rung0_Substrate.NPDGeometricCoarsening
import Foundation.Rung0_Substrate.NestedFoldComplexity

namespace Foundation.Rung0

open scoped BigOperators

/-! ## J. Flat Fold leaves inside one NPD quotient step -/

/-- An archive-backed family of flat Fold nodes used as the leaves of one
finite quotient.  `parentOf` is the quotient map; no archive reference is
discarded by this structure. -/
structure FlatFoldNPDLeafFamily
    (NodeId Leaf ArchiveRef : Type*) where
  childCount : ℕ
  parentCount : ℕ
  parentOf : Fin childCount → Fin parentCount
  parent_surjective : Function.Surjective parentOf
  node : Fin childCount → FlatFoldNode NodeId Leaf ArchiveRef

namespace FlatFoldNPDLeafFamily

variable {NodeId Leaf ArchiveRef : Type*}

/-- The mass presented to the quotient is exactly the positive mass stored in
each archive-backed Fold node. -/
def leafMass (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    Fin family.childCount → ℝ :=
  fun a ↦ (family.node a).mass

theorem leafMass_pos (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (a : Fin family.childCount) : 0 < family.leafMass a :=
  (family.node a).mass_pos

/-- Parent mass is the existing NPD cluster-mass pushforward. -/
noncomputable def parentMass (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    Fin family.parentCount → ℝ :=
  clusterMass family.parentOf family.leafMass

/-- The quotient preserves the total Fold mass exactly. -/
theorem parentMass_total
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) :
    (∑ i, family.parentMass i) = ∑ a, (family.node a).mass := by
  simpa [parentMass, leafMass] using
    clusterMass_total family.parentOf family.leafMass

/-- Archive references belonging to one quotient parent.  This is a set of
retained references, not a reconstructed archive. -/
def parentArchiveRefs (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (i : Fin family.parentCount) : Set ArchiveRef :=
  {ref | ∃ a, family.parentOf a = i ∧ (family.node a).archiveRef = ref}

theorem child_archiveRef_preserved
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (a : Fin family.childCount) :
    (family.node a).archiveRef ∈ family.parentArchiveRefs (family.parentOf a) := by
  exact ⟨a, rfl, rfl⟩

theorem parentArchiveRefs_exact
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef)
    (i : Fin family.parentCount) (ref : ArchiveRef) :
    ref ∈ family.parentArchiveRefs i ↔
      ∃ a, family.parentOf a = i ∧ (family.node a).archiveRef = ref :=
  Iff.rfl

end FlatFoldNPDLeafFamily

/-! ### Compatibility with a populated structural NPD process -/

/-- Definitionally aligned flat leaves at one active NPD cardinality. -/
structure AlignedFlatFoldNPDStep
    (NodeId Leaf ArchiveRef : Type*)
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth) where
  node : Fin (process.activeSize l.val) → FlatFoldNode NodeId Leaf ArchiveRef
  mass_exact : ∀ a, (node a).mass = process.mass (process.activeSize l.val) a

/-- The aligned binding exposes the exact NPD component map as a flat-leaf
family, so mass and archive-reference theorems share one quotient. -/
def AlignedFlatFoldNPDStep.toLeafFamily
    {NodeId Leaf ArchiveRef : Type*}
    {process : NPDDirectedGeometricProcess} {l : Fin process.depth}
    (binding : AlignedFlatFoldNPDStep NodeId Leaf ArchiveRef process l) :
    FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef where
  childCount := process.activeSize l.val
  parentCount := process.geometry.componentCount (process.activeSize l.val)
  parentOf := (process.geometry.level (process.activeSize l.val)).parentOf
  parent_surjective :=
    (process.geometry.level (process.activeSize l.val)).parent_surjective
  node := binding.node

/-- Existing NPD successor compatibility transports exactly the masses of the
bound flat Fold leaves. -/
theorem alignedFlatFold_nextMass_eq_clusterMass
    {NodeId Leaf ArchiveRef : Type*}
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth)
    (binding : AlignedFlatFoldNPDStep NodeId Leaf ArchiveRef process l) :
    process.mass
        (process.geometry.componentCount (process.activeSize l.val)) =
      clusterMass
        (process.geometry.level (process.activeSize l.val)).parentOf
        (fun a ↦ (binding.node a).mass) := by
  rw [process.mass_compatible l]
  congr 1
  funext a
  exact (binding.mass_exact a).symm

/-- The same compatibility stated through the shared flat-leaf family. -/
theorem alignedFlatFold_nextMass_eq_parentMass
    {NodeId Leaf ArchiveRef : Type*}
    (process : NPDDirectedGeometricProcess) (l : Fin process.depth)
    (binding : AlignedFlatFoldNPDStep NodeId Leaf ArchiveRef process l) :
    process.mass
        (process.geometry.componentCount (process.activeSize l.val)) =
      binding.toLeafFamily.parentMass := by
  change process.mass
      (process.geometry.componentCount (process.activeSize l.val)) =
    clusterMass
      (process.geometry.level (process.activeSize l.val)).parentOf
      (fun a ↦ (binding.node a).mass)
  exact alignedFlatFold_nextMass_eq_clusterMass process l binding

/-- Compatible NPD coarsening retains every selected flat node's archive
reference in the exact parent fiber. -/
theorem alignedFlatFold_archiveRef_preserved
    {NodeId Leaf ArchiveRef : Type*}
    {process : NPDDirectedGeometricProcess} {l : Fin process.depth}
    (binding : AlignedFlatFoldNPDStep NodeId Leaf ArchiveRef process l)
    (a : Fin (process.activeSize l.val)) :
    (binding.node a).archiveRef ∈
      binding.toLeafFamily.parentArchiveRefs
        ((process.geometry.level (process.activeSize l.val)).parentOf a) :=
  binding.toLeafFamily.child_archiveRef_preserved a

/-! ## Winner and second-lock preservation -/

/-- Bounded quotient error plus the existing strict winner margin preserves a
physical-action winner.  The caller must bind `exactScore` to the frozen
physical action through its runtime receipt; no parallel margin theory is
introduced here. -/
theorem foldNPD_physicalWinner_preserved
    {candidate : Type*} [Fintype candidate] {depth : ℕ}
    (process : CandidateDirectedFoldProcess candidate depth)
    (physical : candidate)
    (hmargin : HasWinnerMargin process.exactScore physical
      (foldErrorEnvelope (fun _ ↦ 1) process.uniformLocalError 0 depth)) :
    IsStrictTopOne process.foldedScore physical :=
  topOne_stable_of_candidateDirectedFoldProcess process physical hmargin

/-- Threshold and coherence slack preserve the second authorization lock once
the native and physical identities are fixed. -/
theorem foldNPD_authorization_preserved_of_slack
    {candidate : Type*} {native physical : candidate}
    {strength strength' threshold threshold' : ℝ}
    {coherence coherence' : candidate → ℝ}
    {strengthError thresholdError coherenceError : ℝ}
    (hswitch : physical ≠ native)
    (hse : 0 ≤ strengthError) (hte : 0 ≤ thresholdError)
    (hce : 0 ≤ coherenceError)
    (hstrength : threshold + strengthError + thresholdError ≤ strength)
    (hstrengthErr : |strength' - strength| ≤ strengthError)
    (hthresholdErr : |threshold' - threshold| ≤ thresholdError)
    (hcoherence : coherence native + 2 * coherenceError ≤ coherence physical)
    (hcoherenceErr : ∀ j, |coherence' j - coherence j| ≤ coherenceError) :
    physical ≠ native ∧ threshold' ≤ strength' ∧
      coherence' native ≤ coherence' physical :=
  physicalAuthorizerActive_of_error_slack hswitch hse hte hce hstrength
    hstrengthErr hthresholdErr hcoherence hcoherenceErr

/-! ## Exact two-stage recovery -/

/-- A selected NPD leaf is tied to an untrusted runtime receipt whose validity
has actually been checked against that archive-backed flat node. -/
structure FlatFoldNPDRecoveryRoute
    (NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*)
    (family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef) where
  parent : Fin family.parentCount
  child : Fin family.childCount
  child_in_parent : family.parentOf child = parent
  receipt : FoldRuntimeReceipt NodeId Leaf ArchiveRef Candidate PayloadDigest
  receipt_valid : ValidFoldRuntimeReceipt receipt (family.node child)

/-- Recursive NPD selection first returns the registered flat node; recursive
archive unfold then returns exactly its ordered leaves, with the selected
archive reference still present in the parent reference set. -/
theorem flatFoldNPD_two_stage_recovery_exact
    {NodeId Leaf ArchiveRef Candidate PayloadDigest : Type*}
    {family : FlatFoldNPDLeafFamily NodeId Leaf ArchiveRef}
    (route : FlatFoldNPDRecoveryRoute NodeId Leaf ArchiveRef Candidate
      PayloadDigest family) :
    route.receipt.archive.recursiveUnfold =
        (family.node route.child).coveredLeaves ∧
      (family.node route.child).archiveRef ∈
        family.parentArchiveRefs route.parent := by
  constructor
  · rw [validReceipt_recursive_unfold_exact route.receipt_valid]
    exact route.receipt_valid.2.2.2.2.2.1
  · rw [← route.child_in_parent]
    exact family.child_archiveRef_preserved route.child

/-! ## Explicit live-work and logarithmic-depth bounds -/

/-- Exact finite live work: the unfolded recent window plus at most `branching`
candidate evaluations at each of `depth` quotient levels. -/
theorem foldNPD_activeWork_le
    {Leaf : Type*} {T W : ℕ}
    (frontier : BinaryFoldFrontier Leaf T W)
    (candidatesScored : ℕ → ℕ) (branching depth : ℕ)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    frontier.recent.length + traversalScoreWork candidatesScored depth ≤
      W + branching * depth := by
  exact Nat.add_le_add frontier.recent_bound
    (traversalScoreWork_le candidatesScored branching depth hbounded)

/-- Rounded-up `T/W` written as an explicit finite natural expression.  The
definition is used only under `0 < W`; no asymptotic claim is hidden here. -/
def foldInitialQuotientCount (T W : ℕ) : ℕ :=
  (T + W - 1) / W

theorem foldInitialQuotientCount_eq_ceilDiv (T W : ℕ) :
    foldInitialQuotientCount T W = T ⌈/⌉ W := by
  exact (Nat.ceilDiv_eq_add_pred_div T W).symm

/-- Genuine contraction gives the requested explicit depth inequality in the
rounded-up initial quotient count. -/
theorem foldNPD_depth_le_logQuotientCount
    (size : ℕ → ℕ) (T W contraction depth : ℕ)
    (_hwindow : 0 < W)
    (hinitial : size 0 = foldInitialQuotientCount T W)
    (hcontraction : 1 < contraction)
    (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size contraction depth) :
    depth ≤ Nat.log contraction (foldInitialQuotientCount T W) := by
  simpa [hinitial] using contraction_depth_le_log size contraction depth
    hcontraction hterminal hcontract

/-- Under a genuine contraction, the same live-work bound is logarithmic in
the explicitly certified initial quotient count `(T+W-1)/W`. -/
theorem foldNPD_activeWork_le_logQuotientCount
    {Leaf : Type*} {T W : ℕ}
    (frontier : BinaryFoldFrontier Leaf T W)
    (size candidatesScored : ℕ → ℕ)
    (contraction branching depth : ℕ)
    (_hwindow : 0 < W)
    (hinitial : size 0 = foldInitialQuotientCount T W)
    (hcontraction : 1 < contraction)
    (hterminal : 0 < size depth)
    (hcontract : GeometricContraction size contraction depth)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    frontier.recent.length + traversalScoreWork candidatesScored depth ≤
      W + branching * Nat.log contraction (foldInitialQuotientCount T W) := by
  have hwork := boundedTraversal_with_logDepth size candidatesScored
    contraction branching depth frontier.recent.length hcontraction hterminal
    hcontract hbounded
  rw [hinitial] at hwork
  exact hwork.trans (Nat.add_le_add_right frontier.recent_bound _)

/-- Archive accounting and live traversal accounting are separate finite
facts.  The archive/recent mass remains exactly `T`; only live work receives a
`W + branching * depth` bound. -/
theorem foldNPD_archive_and_live_work_separated
    {Leaf : Type*} {T W : ℕ}
    (frontier : BinaryFoldFrontier Leaf T W)
    (candidatesScored : ℕ → ℕ) (branching depth : ℕ)
    (hbounded : ∀ level < depth, candidatesScored level ≤ branching) :
    frontier.historicalMass + frontier.recent.length = T ∧
      frontier.recent.length + traversalScoreWork candidatesScored depth ≤
        W + branching * depth :=
  ⟨frontier.total_archived_and_recent_mass,
    foldNPD_activeWork_le frontier candidatesScored branching depth hbounded⟩

/-!
Scientific boundary.  These theorems do not prove that Python emits a valid
receipt, that runtime clusters are `CoherentBond` components, that physical
action is universally semantic, that R35 passes, or that coherence equals
current, a Fiedler gap, residual power, or Shannon information.  They also do
not reconstruct archives from summaries, supply generalized vector/Lohe
dynamics, or assert hardware latency, inference speed, larger-model transfer,
or billion-token behavior.
-/

end Foundation.Rung0
