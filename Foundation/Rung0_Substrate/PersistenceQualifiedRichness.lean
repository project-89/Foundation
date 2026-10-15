/-
PERSISTENCE-QUALIFIED RICHNESS

This file is a typed bookkeeping layer.  It prevents six experimentally different quantities
from being silently identified: canonical graph depth, spectral-gap depth, recursively measured
phase depth, effective rank, protected semantic rank, and temporal persistence horizon.

Theorems below say only:

* fixed nonnegative weights turn componentwise certified growth into scalar-richness growth;
* a genuinely novel protected cue advances the protected-rank coordinate by exactly one;
* an explicit cross-sector compensation receipt can keep C = I * rho nondecreasing even when
  alignment I falls.

No theorem says that NPD causes memory, that temporal criticality raises protected rank, that a
device realizes any coordinate, or that arbitrary physical dynamics increase coherence capital.
-/

import Foundation.Rung0_Substrate.ProtectedSubspaceGrowth
import Foundation.Rung0_Substrate.UniversalCoherenceProduction
import Foundation.Meta

namespace Foundation.Rung0.PersistenceQualifiedRichness

open Foundation.Rung0
open Foundation.Meta
open Foundation.Rung0.UniversalCoherence
open Foundation.Rung0.ProtectedSubspaceGrowth

noncomputable section

/-! ## Noninterchangeable richness coordinates -/

structure CanonDepth where
  value : ℕ
deriving DecidableEq

structure SpectralGapDepth where
  value : ℝ
deriving DecidableEq

structure RecursivePhaseDepth where
  value : ℕ
deriving DecidableEq

structure EffectiveRank where
  value : ℝ
deriving DecidableEq

structure ProtectedRank where
  value : ℕ
deriving DecidableEq

structure TemporalHorizon where
  value : ℝ
deriving DecidableEq

/-- A vector of certified richness coordinates.  The field types deliberately prevent, for
example, an NPD number from being used as a temporal horizon or protected rank. -/
structure RichnessCoordinates where
  canonDepth : CanonDepth
  spectralGapDepth : SpectralGapDepth
  recursivePhaseDepth : RecursivePhaseDepth
  effectiveRank : EffectiveRank
  protectedRank : ProtectedRank
  temporalHorizon : TemporalHorizon

/-- Frozen scalarization weights.  Choosing them is a modeling decision outside this file. -/
structure RichnessWeights where
  canonDepth : ℝ
  spectralGapDepth : ℝ
  recursivePhaseDepth : ℝ
  effectiveRank : ℝ
  protectedRank : ℝ
  temporalHorizon : ℝ

def RichnessWeights.Nonnegative (w : RichnessWeights) : Prop :=
  0 ≤ w.canonDepth ∧
  0 ≤ w.spectralGapDepth ∧
  0 ≤ w.recursivePhaseDepth ∧
  0 ≤ w.effectiveRank ∧
  0 ≤ w.protectedRank ∧
  0 ≤ w.temporalHorizon

/-- Coordinatewise order is evidence in every axis, not an equality between axes. -/
def RichnessCoordinates.ComponentwiseLE
    (before after : RichnessCoordinates) : Prop :=
  before.canonDepth.value ≤ after.canonDepth.value ∧
  before.spectralGapDepth.value ≤ after.spectralGapDepth.value ∧
  before.recursivePhaseDepth.value ≤ after.recursivePhaseDepth.value ∧
  before.effectiveRank.value ≤ after.effectiveRank.value ∧
  before.protectedRank.value ≤ after.protectedRank.value ∧
  before.temporalHorizon.value ≤ after.temporalHorizon.value

/-- A weighted scalarization only after the caller freezes all six weights.  Its units and any
normalization are supplied by those weights; this definition does not make heterogeneous axes
commensurate by itself. -/
def scalarRichness (w : RichnessWeights) (x : RichnessCoordinates) : ℝ :=
  w.canonDepth * x.canonDepth.value +
  w.spectralGapDepth * x.spectralGapDepth.value +
  w.recursivePhaseDepth * x.recursivePhaseDepth.value +
  w.effectiveRank * x.effectiveRank.value +
  w.protectedRank * x.protectedRank.value +
  w.temporalHorizon * x.temporalHorizon.value

theorem scalarRichness_mono
    {w : RichnessWeights} {before after : RichnessCoordinates}
    (hw : w.Nonnegative) (h : before.ComponentwiseLE after) :
    scalarRichness w before ≤ scalarRichness w after := by
  rcases hw with ⟨hwc, hwg, hwr, hwe, hwp, hwt⟩
  rcases h with ⟨hc, hg, hr, he, hp, ht⟩
  have hc' : (before.canonDepth.value : ℝ) ≤ after.canonDepth.value := by
    exact_mod_cast hc
  have hr' : (before.recursivePhaseDepth.value : ℝ) ≤
      after.recursivePhaseDepth.value := by
    exact_mod_cast hr
  have hp' : (before.protectedRank.value : ℝ) ≤ after.protectedRank.value := by
    exact_mod_cast hp
  have h1 := mul_le_mul_of_nonneg_left hc' hwc
  have h2 := mul_le_mul_of_nonneg_left hg hwg
  have h3 := mul_le_mul_of_nonneg_left hr' hwr
  have h4 := mul_le_mul_of_nonneg_left he hwe
  have h5 := mul_le_mul_of_nonneg_left hp' hwp
  have h6 := mul_le_mul_of_nonneg_left ht hwt
  dsimp [scalarRichness]
  linarith

/-! ## The protected-rank coordinate has a real semantic growth witness -/

def protectedRankOfSubspace {V : Type*} [NormedAddCommGroup V]
    [InnerProductSpace ℝ V] (P : Submodule ℝ V) : ProtectedRank :=
  ⟨Module.finrank ℝ P⟩

theorem protectedRankOfSubspace_mono
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    [FiniteDimensional ℝ V] {P Q : Submodule ℝ V} (hPQ : P ≤ Q) :
    (protectedRankOfSubspace P).value ≤ (protectedRankOfSubspace Q).value := by
  exact Submodule.finrank_mono hPQ

/-- One nonzero protected innovation advances only the typed protected-rank axis by exactly one. -/
theorem protectedRank_extended_eq_succ
    {V : Type*} [NormedAddCommGroup V] [InnerProductSpace ℝ V]
    {n : ℕ} (cue : Fin n → V) (newCue : V)
    (hcue : Orthonormal ℝ cue)
    (hinnovation : protectedInnovation cue newCue ≠ 0) :
    (protectedRankOfSubspace
      (protectedSpan (extendedProtectedCue cue newCue))).value =
      (protectedRankOfSubspace (protectedSpan cue)).value + 1 := by
  exact extendedProtectedSpan_finrank_eq_succ cue newCue hcue hinnovation

/-! ## Exact discrete phase--richness compensation -/

/-- The finite-step debt paid by richness when alignment decreases.  This is an input receipt,
not a theorem that any dynamics supplies the debt payment. -/
def CapitalCompensates
    (alignmentBefore alignmentAfter richnessBefore richnessAfter : ℝ) : Prop :=
  richnessBefore * (alignmentBefore - alignmentAfter) ≤
    alignmentAfter * (richnessAfter - richnessBefore)

/-- Exact finite product identity underlying the compensation gate. -/
theorem capital_difference_eq_sector_exchange
    (alignmentBefore alignmentAfter richnessBefore richnessAfter : ℝ) :
    capital alignmentAfter richnessAfter - capital alignmentBefore richnessBefore =
      alignmentAfter * (richnessAfter - richnessBefore) -
        richnessBefore * (alignmentBefore - alignmentAfter) := by
  unfold capital
  ring

/-- Alignment may fall.  If the explicit richness contribution pays the exact product debt,
coherence capital still cannot fall. -/
theorem capital_mono_of_compensation
    {alignmentBefore alignmentAfter richnessBefore richnessAfter : ℝ}
    (hcomp : CapitalCompensates
      alignmentBefore alignmentAfter richnessBefore richnessAfter) :
    capital alignmentBefore richnessBefore ≤ capital alignmentAfter richnessAfter := by
  have hdiff :
      0 ≤ capital alignmentAfter richnessAfter -
        capital alignmentBefore richnessBefore := by
    rw [capital_difference_eq_sector_exchange]
    exact sub_nonneg.mpr hcomp
  exact sub_nonneg.mp hdiff

/-- A fail-closed certificate surface: every coordinate order and the exact compensation debt are
supplied separately.  It establishes bookkeeping legality, not physical realization. -/
structure CompensatedRichnessReceipt where
  weights : RichnessWeights
  before : RichnessCoordinates
  after : RichnessCoordinates
  alignmentBefore : ℝ
  alignmentAfter : ℝ
  weights_nonnegative : weights.Nonnegative
  coordinates_nondec : before.ComponentwiseLE after
  compensation : CapitalCompensates alignmentBefore alignmentAfter
    (scalarRichness weights before) (scalarRichness weights after)

theorem CompensatedRichnessReceipt.richness_nondec
    (r : CompensatedRichnessReceipt) :
    scalarRichness r.weights r.before ≤ scalarRichness r.weights r.after :=
  scalarRichness_mono r.weights_nonnegative r.coordinates_nondec

theorem CompensatedRichnessReceipt.capital_nondec
    (r : CompensatedRichnessReceipt) :
    capital r.alignmentBefore (scalarRichness r.weights r.before) ≤
      capital r.alignmentAfter (scalarRichness r.weights r.after) :=
  capital_mono_of_compensation r.compensation

/-! ## Theorem-graph registration -/

def node_compensatedRichnessReceipt_capital_nondec : NodeMeta :=
  { decl := ``CompensatedRichnessReceipt.capital_nondec
    rung := 0
    kind := .proven
    root := .unrooted
    imports := ["receipt: PersistenceQualifiedRichness.CompensatedRichnessReceipt"]
    title := "COMPENSATED QUALIFIED RICHNESS: supplied coordinatewise richness evidence plus exact cross-sector compensation makes C = I rho nondecreasing; no dynamics or NPD-to-learning bridge"
    paper := "PersistenceQualifiedRichness.lean; UniversalCoherenceProduction.lean" }

end
end Foundation.Rung0.PersistenceQualifiedRichness
