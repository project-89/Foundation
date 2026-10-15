import Foundation.Rung0_Substrate.OscillatoryCoherenceCapitalGrowth
import Foundation.Rung0_Substrate.FoldRuntimeNPDComposition

/-!
# Coherence-capital growth across an NPD/Fold structural boundary

Continuous oscillator production alone does not justify a topology change.  This module treats one
active NPD quotient as a discrete physical boundary.  The boundary is admissible when its actual
post-quotient Kuramoto energy does not exceed its pre-quotient energy, both are measured on the
states stored by the populated hierarchy, and the nested-richness parameters are nonnegative.

From those premises we derive rather than store:

* energy-reserve phase alignment is nondecreasing;
* NPD depth advances from `level` to `level + 1`;
* nested coherence capital is nondecreasing;
* strict energy descent, or a positive structural dividend with positive alignment, gives strict
  capital growth;
* the existing NPD/Fold witness simultaneously preserves total mass, bounds the actual quotient
  error, and retains the selected archive path for exact recovery;
* a bound whole-system state is accepted exactly when certified, while a capital-decreasing
  proposal restores the complete previous state.

The energy-boundary receipt remains an obligation.  Approximate locking by itself does not imply
energy descent, and this file does not claim that a current runtime constructs the receipt.
-/

namespace Foundation.Rung0

open Foundation.Meta
open scoped BigOperators

namespace OscillatoryStructuralCapitalGrowth

noncomputable section

universe u

variable {Leaf candidate digest : Type*}
  [Fintype candidate] [Nonempty candidate] [LinearOrder digest]
  {T W branching contraction : ℕ}
  {aggregateResidual idealAction : candidate → ℝ}
  {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
  {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
  {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
  {referenceStrength : Fin 32 → ℝ}

/-- Fully parameterized shorthand; parameters remain syntactically visible at every use site so
Lean cannot drop frozen-selector dependencies from a declaration. -/
abbrev CompositionWitness
    (Leaf candidate digest : Type*)
    (T W branching contraction : ℕ)
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (referenceStrength : Fin 32 → ℝ)
    [Fintype candidate] [Nonempty candidate] [LinearOrder digest] :=
  FoldRuntimeNPDCompositionWitness Leaf candidate digest T W branching contraction
    aggregateResidual idealAction nativeRank payloadDigest nativeEmission
    physicalEmission referenceStrength

/-- Actual Kuramoto energy stored at one active hierarchy level. -/
def hierarchyEnergyAt
    (w : CompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) (level : ℕ) : ℝ :=
  kuramotoEnergy (w.hierarchy.coupling (w.hierarchy.activeSize level))
    (w.hierarchy.phase (w.hierarchy.activeSize level))

/-- Energy-reserve alignment at one active hierarchy level. -/
def hierarchyAlignmentAt
    (w : CompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength) (ceiling : ℝ) (level : ℕ) : ℝ :=
  ceiling - hierarchyEnergyAt w level

/-- Capital at one active hierarchy level, using the documented nested-depth richness law. -/
def hierarchyCapitalAt
    (w : CompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (ceiling base beta : ℝ) (level : ℕ) : ℝ :=
  UniversalCoherence.nestedCapital (hierarchyAlignmentAt w ceiling level) base beta level

/-- One admitted structural quotient boundary.  No capital conclusion is a field. -/
structure AdmissibleNPDStructuralBoundary
    (w : CompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : Fin w.hierarchy.depth) where
  ceiling : ℝ
  richnessBase : ℝ
  richnessBeta : ℝ
  richnessBaseNonnegative : 0 ≤ richnessBase
  richnessBetaNonnegative : 0 ≤ richnessBeta
  beforeEnergyBelowCeiling : hierarchyEnergyAt w level.val ≤ ceiling
  energyNonincrease : hierarchyEnergyAt w (level.val + 1) ≤ hierarchyEnergyAt w level.val

variable
  {w : CompositionWitness Leaf candidate digest T W branching contraction
    aggregateResidual idealAction nativeRank payloadDigest nativeEmission
    physicalEmission referenceStrength}
  {level : Fin w.hierarchy.depth}

theorem npdBoundary_beforeAlignmentNonnegative
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    0 ≤ hierarchyAlignmentAt w boundary.ceiling level.val := by
  unfold hierarchyAlignmentAt
  linarith [boundary.beforeEnergyBelowCeiling]

theorem npdBoundary_afterEnergyBelowCeiling
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    hierarchyEnergyAt w (level.val + 1) ≤ boundary.ceiling :=
  boundary.energyNonincrease.trans boundary.beforeEnergyBelowCeiling

theorem npdBoundary_afterAlignmentNonnegative
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    0 ≤ hierarchyAlignmentAt w boundary.ceiling (level.val + 1) := by
  unfold hierarchyAlignmentAt
  linarith [npdBoundary_afterEnergyBelowCeiling boundary]

theorem npdBoundary_alignmentNondecreasing
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    hierarchyAlignmentAt w boundary.ceiling level.val ≤
      hierarchyAlignmentAt w boundary.ceiling (level.val + 1) := by
  unfold hierarchyAlignmentAt
  linarith [boundary.energyNonincrease]

theorem npdBoundary_richnessNondecreasing
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    UniversalCoherence.nestedStructuralRichness boundary.richnessBase
        boundary.richnessBeta level.val ≤
      UniversalCoherence.nestedStructuralRichness boundary.richnessBase
        boundary.richnessBeta (level.val + 1) :=
  UniversalCoherence.nestedStructuralRichness_mono
    boundary.richnessBaseNonnegative le_rfl boundary.richnessBetaNonnegative
    (Nat.le_add_right level.val 1)

/-- The discrete structural capital law.  It follows from the actual energy ordering and the
one-level NPD depth increase. -/
theorem npdBoundary_capitalNondecreasing
    (boundary : AdmissibleNPDStructuralBoundary w level) :
    hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta level.val ≤
      hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta
        (level.val + 1) := by
  exact UniversalCoherence.nestedCapital_mono
    (npdBoundary_beforeAlignmentNonnegative boundary)
    (npdBoundary_alignmentNondecreasing boundary)
    boundary.richnessBaseNonnegative le_rfl boundary.richnessBetaNonnegative
    (Nat.le_add_right level.val 1)

/-- Strict energy descent produces strict capital growth when base richness is positive. -/
theorem npdBoundary_capitalStrict_of_energyDecrease
    (boundary : AdmissibleNPDStructuralBoundary w level)
    (hbase : 0 < boundary.richnessBase)
    (henergy : hierarchyEnergyAt w (level.val + 1) < hierarchyEnergyAt w level.val) :
    hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta level.val <
      hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta
        (level.val + 1) := by
  let alignment₀ := hierarchyAlignmentAt w boundary.ceiling level.val
  let alignment₁ := hierarchyAlignmentAt w boundary.ceiling (level.val + 1)
  let richness₀ := UniversalCoherence.nestedStructuralRichness boundary.richnessBase
    boundary.richnessBeta level.val
  let richness₁ := UniversalCoherence.nestedStructuralRichness boundary.richnessBase
    boundary.richnessBeta (level.val + 1)
  have haStrict : alignment₀ < alignment₁ := by
    dsimp [alignment₀, alignment₁, hierarchyAlignmentAt]
    linarith
  have ha₁ : 0 ≤ alignment₁ := npdBoundary_afterAlignmentNonnegative boundary
  have hr₀ : 0 < richness₀ :=
    OscillatoryCoherenceCapitalGrowth.nestedStructuralRichness_pos
      hbase boundary.richnessBetaNonnegative
  have hrMono : richness₀ ≤ richness₁ := npdBoundary_richnessNondecreasing boundary
  change capital alignment₀ richness₀ < capital alignment₁ richness₁
  unfold capital
  exact (mul_lt_mul_of_pos_right haStrict hr₀).trans_le
    (mul_le_mul_of_nonneg_left hrMono ha₁)

theorem npdBoundary_richnessStrict
    (boundary : AdmissibleNPDStructuralBoundary w level)
    (hbase : 0 < boundary.richnessBase) (hbeta : 0 < boundary.richnessBeta) :
    UniversalCoherence.nestedStructuralRichness boundary.richnessBase
        boundary.richnessBeta level.val <
      UniversalCoherence.nestedStructuralRichness boundary.richnessBase
        boundary.richnessBeta (level.val + 1) := by
  unfold UniversalCoherence.nestedStructuralRichness UniversalCoherence.depthMultiplier
  rw [Nat.cast_add, Nat.cast_one]
  nlinarith

/-- Even with equal energy, a genuine positive structural dividend strictly raises capital when
the pre-boundary energy reserve is positive. -/
theorem npdBoundary_capitalStrict_of_structuralDividend
    (boundary : AdmissibleNPDStructuralBoundary w level)
    (hbase : 0 < boundary.richnessBase) (hbeta : 0 < boundary.richnessBeta)
    (halignment : hierarchyEnergyAt w level.val < boundary.ceiling) :
    hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta level.val <
      hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta
        (level.val + 1) := by
  let alignment₀ := hierarchyAlignmentAt w boundary.ceiling level.val
  let alignment₁ := hierarchyAlignmentAt w boundary.ceiling (level.val + 1)
  let richness₀ := UniversalCoherence.nestedStructuralRichness boundary.richnessBase
    boundary.richnessBeta level.val
  let richness₁ := UniversalCoherence.nestedStructuralRichness boundary.richnessBase
    boundary.richnessBeta (level.val + 1)
  have ha₀ : 0 < alignment₀ := by
    dsimp [alignment₀, hierarchyAlignmentAt]
    linarith
  have haMono : alignment₀ ≤ alignment₁ := npdBoundary_alignmentNondecreasing boundary
  have hrStrict : richness₀ < richness₁ := npdBoundary_richnessStrict boundary hbase hbeta
  have hr₁ : 0 ≤ richness₁ :=
    (OscillatoryCoherenceCapitalGrowth.nestedStructuralRichness_pos
      hbase boundary.richnessBetaNonnegative).le
  change capital alignment₀ richness₀ < capital alignment₁ richness₁
  unfold capital
  exact (mul_lt_mul_of_pos_left hrStrict ha₀).trans_le
    (mul_le_mul_of_nonneg_right haMono hr₁)

/-! ### Hostile controls -/

/-- Merely increasing the recorded structural depth does not force capital growth: destroying the
phase-alignment channel can erase the entire structural dividend. -/
theorem depthIncrease_alone_does_not_force_capitalGrowth :
    UniversalCoherence.nestedCapital (1 : ℝ) 1 1 0 >
      UniversalCoherence.nestedCapital 0 1 1 1 := by
  norm_num [UniversalCoherence.nestedCapital,
    UniversalCoherence.nestedStructuralRichness,
    UniversalCoherence.depthMultiplier, capital]

/-- With zero depth weight, a one-level topology change earns no structural dividend at all. -/
theorem zeroBeta_depthIncrease_preserves_nestedCapital
    (alignment base : ℝ) (depth : ℕ) :
    UniversalCoherence.nestedCapital alignment base 0 (depth + 1) =
      UniversalCoherence.nestedCapital alignment base 0 depth := by
  simp [UniversalCoherence.nestedCapital,
    UniversalCoherence.nestedStructuralRichness,
    UniversalCoherence.depthMultiplier]

/-- The same boundary simultaneously carries the already-proved physical conservation, actual
quotient error, and exact selected archive recovery facts. -/
theorem npdBoundary_mass_error_and_recovery
    (_boundary : AdmissibleNPDStructuralBoundary w level) :
    ((∑ parent,
        w.hierarchy.mass
          (w.hierarchy.geometry.componentCount
            (w.hierarchy.activeSize level.val)) parent) =
      ∑ child, w.hierarchy.mass (w.hierarchy.activeSize level.val) child) ∧
    (|(w.hierarchy.stepAt level).childAggregate -
        (w.hierarchy.stepAt level).coarseAggregate| ≤
      (w.hierarchy.stepAt level).localErrorBound) ∧
    (w.hierarchy.ascendIndex w.hierarchy.depth (Nat.le_refl _)
          (w.candidateLeaf w.deployment.deployed) = w.selectedTop ∧
      (w.storageReceipt (w.candidateLeaf w.deployment.deployed)).archive.recursiveUnfold =
        (w.baseNode (w.candidateLeaf w.deployment.deployed)).coveredLeaves ∧
      ((w.baseNode (w.candidateLeaf w.deployment.deployed)).archiveRef,
          (w.baseNode (w.candidateLeaf w.deployment.deployed)).coldArchive) ∈
        (w.storedParentAt w.hierarchy.depth (Nat.le_refl _) w.selectedTop
          ).archivedBaseChildren) :=
  ⟨w.activeStep_totalMass_preserved level,
    w.hierarchy.local_aggregate_error level,
    w.selectedPath_twoStageRecovery_exact⟩

/-! ## Whole-state boundary execution -/

variable {S : Type u}

/-- Bind a concrete whole-system before/after pair to one physical structural boundary. -/
structure RealizedNPDStructuralBoundary
    (w : CompositionWitness Leaf candidate digest T W branching contraction
      aggregateResidual idealAction nativeRank payloadDigest nativeEmission
      physicalEmission referenceStrength)
    (level : Fin w.hierarchy.depth)
    (capitalMeasure : S → ℝ) where
  boundary : AdmissibleNPDStructuralBoundary w level
  before : S
  after : S
  beforeCapitalBound : capitalMeasure before =
    hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta level.val
  afterCapitalBound : capitalMeasure after =
    hierarchyCapitalAt w boundary.ceiling boundary.richnessBase boundary.richnessBeta
      (level.val + 1)

variable
  {w : CompositionWitness Leaf candidate digest T W branching contraction
    aggregateResidual idealAction nativeRank payloadDigest nativeEmission
    physicalEmission referenceStrength}
  {level : Fin w.hierarchy.depth}
  {capitalMeasure : S → ℝ}

theorem realizedNPDStructuralBoundary_capitalLegal
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure) :
    CertifiedCoherenceGrowth.CapitalLegal capitalMeasure
      realization.before realization.after := by
  unfold CertifiedCoherenceGrowth.CapitalLegal
  rw [realization.beforeCapitalBound, realization.afterCapitalBound]
  exact npdBoundary_capitalNondecreasing realization.boundary

theorem realizedNPDStructuralBoundary_certifiedStep
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure) :
    CertifiedCoherenceGrowth.CertifiedStep capitalMeasure
      realization.before realization.after :=
  CertifiedCoherenceGrowth.CertifiedStep.commit
    (realizedNPDStructuralBoundary_capitalLegal realization)

theorem realizedNPDStructuralBoundary_execute_eq_after
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure) :
    CertifiedCoherenceGrowth.legalityGate capitalMeasure
      realization.before realization.after = realization.after := by
  have hlegal : capitalMeasure realization.before ≤ capitalMeasure realization.after :=
    realizedNPDStructuralBoundary_capitalLegal realization
  unfold CertifiedCoherenceGrowth.legalityGate
  rw [if_pos hlegal]

theorem realizedNPDStructuralBoundary_capitalStrict_of_energyDecrease
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure)
    (hbase : 0 < realization.boundary.richnessBase)
    (henergy : hierarchyEnergyAt w (level.val + 1) < hierarchyEnergyAt w level.val) :
    capitalMeasure realization.before < capitalMeasure realization.after := by
  rw [realization.beforeCapitalBound, realization.afterCapitalBound]
  exact npdBoundary_capitalStrict_of_energyDecrease realization.boundary hbase henergy

theorem realizedNPDStructuralBoundary_capitalStrict_of_structuralDividend
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure)
    (hbase : 0 < realization.boundary.richnessBase)
    (hbeta : 0 < realization.boundary.richnessBeta)
    (halignment : hierarchyEnergyAt w level.val < realization.boundary.ceiling) :
    capitalMeasure realization.before < capitalMeasure realization.after := by
  rw [realization.beforeCapitalBound, realization.afterCapitalBound]
  exact npdBoundary_capitalStrict_of_structuralDividend
    realization.boundary hbase hbeta halignment

/-- An unrelated capital-decreasing proposal cannot contaminate the accepted structural state. -/
theorem realizedNPDStructuralBoundary_exactRollback_after_rejectedProposal
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure)
    (proposed : S) (hrejected : capitalMeasure proposed < capitalMeasure realization.after) :
    CertifiedCoherenceGrowth.legalityGate capitalMeasure realization.after proposed =
      realization.after := by
  simp [CertifiedCoherenceGrowth.legalityGate, not_le.mpr hrejected]

/-- Joined boundary result: accept the NPD/Fold transition, preserve its physical/archive facts,
and restore exactly after a later rejected proposal. -/
theorem realizedNPDStructuralBoundary_accepted_preserved_recoverable_and_exactRollback
    (realization : RealizedNPDStructuralBoundary w level capitalMeasure)
    (proposed : S) (hrejected : capitalMeasure proposed < capitalMeasure realization.after) :
    CertifiedCoherenceGrowth.legalityGate capitalMeasure
      realization.before realization.after = realization.after ∧
      ((∑ parent,
          w.hierarchy.mass
            (w.hierarchy.geometry.componentCount
              (w.hierarchy.activeSize level.val)) parent) =
        ∑ child, w.hierarchy.mass (w.hierarchy.activeSize level.val) child) ∧
      (|(w.hierarchy.stepAt level).childAggregate -
          (w.hierarchy.stepAt level).coarseAggregate| ≤
        (w.hierarchy.stepAt level).localErrorBound) ∧
      (w.storageReceipt (w.candidateLeaf w.deployment.deployed)).archive.recursiveUnfold =
        (w.baseNode (w.candidateLeaf w.deployment.deployed)).coveredLeaves ∧
      CertifiedCoherenceGrowth.legalityGate capitalMeasure realization.after proposed =
        realization.after := by
  have hphysical := npdBoundary_mass_error_and_recovery realization.boundary
  exact ⟨realizedNPDStructuralBoundary_execute_eq_after realization,
    hphysical.1, hphysical.2.1,
    hphysical.2.2.2.1,
    realizedNPDStructuralBoundary_exactRollback_after_rejectedProposal
      realization proposed hrejected⟩

/-! ## Theorem metadata -/

def node_npdStructuralBoundary_capital : NodeMeta :=
  { decl := ``npdBoundary_capitalNondecreasing
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "NPD STRUCTURAL CAPITAL LAW: an actual one-level hierarchy quotient with nonincreasing Kuramoto energy and nonnegative nested-richness parameters has nondecreasing coherence capital"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_npdStructuralBoundary_strict : NodeMeta :=
  { decl := ``npdBoundary_capitalStrict_of_structuralDividend
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "POSITIVE STRUCTURAL DIVIDEND: positive base richness, positive depth weight, positive energy reserve, and nonincreasing quotient energy make one NPD depth increase strictly raise coherence capital"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

def node_npdStructuralBoundary_transaction : NodeMeta :=
  { decl := ``realizedNPDStructuralBoundary_accepted_preserved_recoverable_and_exactRollback
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: EmittedNativeScoreReceipt", "receipt: EmittedPhysicalScoreReceipt"]
    title := "NPD/FOLD CAPITAL TRANSACTION: accept an admissible structural boundary with mass conservation, derived quotient error, exact archive recovery, and complete-state rollback after a rejected proposal"
    paper := "experiments/lm_core/intake/OSCILLATORY_SYSTEM_REALIZATION_2026-08-27.md" }

end

end OscillatoryStructuralCapitalGrowth

end Foundation.Rung0
