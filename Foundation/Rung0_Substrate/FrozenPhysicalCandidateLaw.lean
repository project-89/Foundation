/-
Rung 0 — frozen R34/R35 physical-path candidate and coherence authorization law.

This file formalizes only the deterministic law sealed before R35 measurement.  In
particular it contains no model outcomes and makes no claim that a Python receipt
satisfies these definitions.  Physical features, residual score, owner phase units,
and payload digests are inputs.  The degenerate min/max convention is exactly `1/2`.
-/
import Mathlib
import Foundation.Rung0_Substrate.TopOneMarginStability
import Foundation.Rung0_Substrate.WeightedDirectedQuotient

namespace Foundation.Rung0

open scoped BigOperators

/-! ## E. Full-set physical action -/

/-- The four frozen physical-path features, all with the deployed "larger is
better" orientation. -/
structure PhysicalPathFeatures where
  attentionMassTotalVariationMin : ℝ
  tangentScoreCurvatureAbs : ℝ
  attentionMassMean : ℝ
  valueFlowNormMean : ℝ

/-- The three owner layers are a closed type, so no fourth or substituted
layer can inhabit a frozen-law receipt. -/
inductive FrozenOwnerLayer where
  | layer4
  | layer9
  | layer14
  deriving DecidableEq, Fintype

def FrozenOwnerLayer.number : FrozenOwnerLayer → ℕ
  | .layer4 => 4
  | .layer9 => 9
  | .layer14 => 14

@[simp] theorem FrozenOwnerLayer.number_layer4 : FrozenOwnerLayer.layer4.number = 4 := rfl
@[simp] theorem FrozenOwnerLayer.number_layer9 : FrozenOwnerLayer.layer9.number = 9 := rfl
@[simp] theorem FrozenOwnerLayer.number_layer14 : FrozenOwnerLayer.layer14.number = 14 := rfl

/-- Raw measurements indexed by the exact owner-layer type `(4,9,14)`, before
the four frozen features are formed.  The layer labels are now load-bearing. -/
structure ThreeOwnerPhysicalMeasurements where
  attentionMassTotalVariation : FrozenOwnerLayer → ℝ
  tangentScoreCurvature : ℝ
  attentionMass : FrozenOwnerLayer → ℝ
  valueFlowNorm : FrozenOwnerLayer → ℝ

/-- Exact feature construction used by the frozen law: weakest-owner TV,
absolute curvature, and the two three-owner arithmetic means. -/
noncomputable def frozenPhysicalPathFeatures
    (m : ThreeOwnerPhysicalMeasurements) : PhysicalPathFeatures where
  attentionMassTotalVariationMin :=
    min (m.attentionMassTotalVariation .layer4)
      (min (m.attentionMassTotalVariation .layer9)
        (m.attentionMassTotalVariation .layer14))
  tangentScoreCurvatureAbs := |m.tangentScoreCurvature|
  attentionMassMean :=
    (m.attentionMass .layer4 + m.attentionMass .layer9 + m.attentionMass .layer14) / 3
  valueFlowNormMean :=
    (m.valueFlowNorm .layer4 + m.valueFlowNorm .layer9 + m.valueFlowNorm .layer14) / 3

theorem frozen_attentionVariationMin_le
    (m : ThreeOwnerPhysicalMeasurements) (owner : FrozenOwnerLayer) :
    (frozenPhysicalPathFeatures m).attentionMassTotalVariationMin ≤
      m.attentionMassTotalVariation owner := by
  fin_cases owner <;> simp [frozenPhysicalPathFeatures]

theorem frozen_tangentScoreCurvatureAbs_nonneg
    (m : ThreeOwnerPhysicalMeasurements) :
    0 ≤ (frozenPhysicalPathFeatures m).tangentScoreCurvatureAbs := by
  exact abs_nonneg _

@[simp] theorem frozen_attentionMassMean
    (m : ThreeOwnerPhysicalMeasurements) :
    (frozenPhysicalPathFeatures m).attentionMassMean =
      (m.attentionMass .layer4 + m.attentionMass .layer9 + m.attentionMass .layer14) / 3 := rfl

@[simp] theorem frozen_valueFlowNormMean
    (m : ThreeOwnerPhysicalMeasurements) :
    (frozenPhysicalPathFeatures m).valueFlowNormMean =
      (m.valueFlowNorm .layer4 + m.valueFlowNorm .layer9 + m.valueFlowNorm .layer14) / 3 := rfl

/-- Runtime-compatible min/max normalization.  A degenerate range maps every
value to exactly one half. -/
noncomputable def minMaxNormalize (lo hi x : ℝ) : ℝ :=
  if lo < hi then (x - lo) / (hi - lo) else 1 / 2

@[simp] theorem minMaxNormalize_degenerate (x a : ℝ) :
    minMaxNormalize a a x = 1 / 2 := by
  simp [minMaxNormalize]

theorem minMaxNormalize_of_lt {lo hi x : ℝ} (h : lo < hi) :
    minMaxNormalize lo hi x = (x - lo) / (hi - lo) := by
  simp [minMaxNormalize, h]

theorem minMaxNormalize_nonneg {lo hi x : ℝ}
    (hlo : lo ≤ x) (_hhi : x ≤ hi) :
    0 ≤ minMaxNormalize lo hi x := by
  by_cases h : lo < hi
  · rw [minMaxNormalize_of_lt h]
    exact div_nonneg (sub_nonneg.mpr hlo) (sub_nonneg.mpr h.le)
  · simp [minMaxNormalize, h]

theorem minMaxNormalize_le_one {lo hi x : ℝ}
    (_hlo : lo ≤ x) (hhi : x ≤ hi) :
    minMaxNormalize lo hi x ≤ 1 := by
  by_cases h : lo < hi
  · rw [minMaxNormalize_of_lt h]
    apply (div_le_one (sub_pos.mpr h)).2
    linarith
  · simp [minMaxNormalize, h]
    norm_num

/-- Permitted changes of feature units are positive affine maps. -/
theorem minMaxNormalize_positive_affine
    (lo hi x a b : ℝ) (ha : 0 < a) :
    minMaxNormalize (a * lo + b) (a * hi + b) (a * x + b) =
      minMaxNormalize lo hi x := by
  by_cases h : lo < hi
  · have hah : a * lo + b < a * hi + b := by nlinarith
    rw [minMaxNormalize_of_lt h, minMaxNormalize_of_lt hah]
    rw [show a * x + b - (a * lo + b) = a * (x - lo) by ring,
      show a * hi + b - (a * lo + b) = a * (hi - lo) by ring]
    exact mul_div_mul_left (x - lo) (hi - lo) (ne_of_gt ha)
  · have hge : a * hi + b ≤ a * lo + b := by
      have : hi ≤ lo := le_of_not_gt h
      nlinarith
    simp [minMaxNormalize, h, not_lt.mpr hge]

/-- Full-candidate-set extrema supplied for each frozen physical feature. -/
structure PhysicalFeatureExtrema where
  attentionVariationLo : ℝ
  attentionVariationHi : ℝ
  curvatureLo : ℝ
  curvatureHi : ℝ
  attentionMeanLo : ℝ
  attentionMeanHi : ℝ
  valueFlowLo : ℝ
  valueFlowHi : ℝ

/-- All candidates, not a top-k subset, lie between the supplied extrema. -/
def AreFullSetExtrema {candidate : Type*}
    (feature : candidate → PhysicalPathFeatures)
    (e : PhysicalFeatureExtrema) : Prop :=
  (∀ j, e.attentionVariationLo ≤ (feature j).attentionMassTotalVariationMin ∧
    (feature j).attentionMassTotalVariationMin ≤ e.attentionVariationHi) ∧
  (∀ j, e.curvatureLo ≤ (feature j).tangentScoreCurvatureAbs ∧
    (feature j).tangentScoreCurvatureAbs ≤ e.curvatureHi) ∧
  (∀ j, e.attentionMeanLo ≤ (feature j).attentionMassMean ∧
    (feature j).attentionMassMean ≤ e.attentionMeanHi) ∧
  (∀ j, e.valueFlowLo ≤ (feature j).valueFlowNormMean ∧
    (feature j).valueFlowNormMean ≤ e.valueFlowHi) ∧
  (∃ j, (feature j).attentionMassTotalVariationMin = e.attentionVariationLo) ∧
  (∃ j, (feature j).attentionMassTotalVariationMin = e.attentionVariationHi) ∧
  (∃ j, (feature j).tangentScoreCurvatureAbs = e.curvatureLo) ∧
  (∃ j, (feature j).tangentScoreCurvatureAbs = e.curvatureHi) ∧
  (∃ j, (feature j).attentionMassMean = e.attentionMeanLo) ∧
  (∃ j, (feature j).attentionMassMean = e.attentionMeanHi) ∧
  (∃ j, (feature j).valueFlowNormMean = e.valueFlowLo) ∧
  (∃ j, (feature j).valueFlowNormMean = e.valueFlowHi)

/-- Mean of the four full-set normalized physical features. -/
noncomputable def physicalActionScore {candidate : Type*}
    (feature : candidate → PhysicalPathFeatures)
    (e : PhysicalFeatureExtrema) (j : candidate) : ℝ :=
  (minMaxNormalize e.attentionVariationLo e.attentionVariationHi
      (feature j).attentionMassTotalVariationMin +
    minMaxNormalize e.curvatureLo e.curvatureHi
      (feature j).tangentScoreCurvatureAbs +
    minMaxNormalize e.attentionMeanLo e.attentionMeanHi
      (feature j).attentionMassMean +
    minMaxNormalize e.valueFlowLo e.valueFlowHi
      (feature j).valueFlowNormMean) / 4

/-- Independent positive changes of units for the four physical features. -/
structure PositiveAffineFeatureMap where
  attentionScale : ℝ
  attentionOffset : ℝ
  curvatureScale : ℝ
  curvatureOffset : ℝ
  attentionMeanScale : ℝ
  attentionMeanOffset : ℝ
  valueFlowScale : ℝ
  valueFlowOffset : ℝ
  attentionScale_pos : 0 < attentionScale
  curvatureScale_pos : 0 < curvatureScale
  attentionMeanScale_pos : 0 < attentionMeanScale
  valueFlowScale_pos : 0 < valueFlowScale

def PositiveAffineFeatureMap.mapFeatures (t : PositiveAffineFeatureMap)
    (f : PhysicalPathFeatures) : PhysicalPathFeatures where
  attentionMassTotalVariationMin :=
    t.attentionScale * f.attentionMassTotalVariationMin + t.attentionOffset
  tangentScoreCurvatureAbs :=
    t.curvatureScale * f.tangentScoreCurvatureAbs + t.curvatureOffset
  attentionMassMean :=
    t.attentionMeanScale * f.attentionMassMean + t.attentionMeanOffset
  valueFlowNormMean :=
    t.valueFlowScale * f.valueFlowNormMean + t.valueFlowOffset

def PositiveAffineFeatureMap.mapExtrema (t : PositiveAffineFeatureMap)
    (e : PhysicalFeatureExtrema) : PhysicalFeatureExtrema where
  attentionVariationLo := t.attentionScale * e.attentionVariationLo + t.attentionOffset
  attentionVariationHi := t.attentionScale * e.attentionVariationHi + t.attentionOffset
  curvatureLo := t.curvatureScale * e.curvatureLo + t.curvatureOffset
  curvatureHi := t.curvatureScale * e.curvatureHi + t.curvatureOffset
  attentionMeanLo := t.attentionMeanScale * e.attentionMeanLo + t.attentionMeanOffset
  attentionMeanHi := t.attentionMeanScale * e.attentionMeanHi + t.attentionMeanOffset
  valueFlowLo := t.valueFlowScale * e.valueFlowLo + t.valueFlowOffset
  valueFlowHi := t.valueFlowScale * e.valueFlowHi + t.valueFlowOffset

theorem physicalActionScore_positive_affine {candidate : Type*}
    (feature : candidate → PhysicalPathFeatures) (e : PhysicalFeatureExtrema)
    (t : PositiveAffineFeatureMap) (j : candidate) :
    physicalActionScore (fun i ↦ t.mapFeatures (feature i)) (t.mapExtrema e) j =
      physicalActionScore feature e j := by
  unfold physicalActionScore PositiveAffineFeatureMap.mapFeatures
    PositiveAffineFeatureMap.mapExtrema
  rw [minMaxNormalize_positive_affine _ _ _ _ _ t.attentionScale_pos,
    minMaxNormalize_positive_affine _ _ _ _ _ t.curvatureScale_pos,
    minMaxNormalize_positive_affine _ _ _ _ _ t.attentionMeanScale_pos,
    minMaxNormalize_positive_affine _ _ _ _ _ t.valueFlowScale_pos]

theorem physicalActionScore_all_degenerate {candidate : Type*}
    (feature : candidate → PhysicalPathFeatures) (e : PhysicalFeatureExtrema)
    (h1 : e.attentionVariationLo = e.attentionVariationHi)
    (h2 : e.curvatureLo = e.curvatureHi)
    (h3 : e.attentionMeanLo = e.attentionMeanHi)
    (h4 : e.valueFlowLo = e.valueFlowHi) (j : candidate) :
    physicalActionScore feature e j = 1 / 2 := by
  simp [physicalActionScore, h1, h2, h3, h4]
  norm_num

theorem physicalActionScore_bounds {candidate : Type*}
    (feature : candidate → PhysicalPathFeatures)
    (e : PhysicalFeatureExtrema) (he : AreFullSetExtrema feature e) (j : candidate) :
    0 ≤ physicalActionScore feature e j ∧
      physicalActionScore feature e j ≤ 1 := by
  rcases he with ⟨h1, h2, h3, h4, _⟩
  have a0 := minMaxNormalize_nonneg (h1 j).1 (h1 j).2
  have a1 := minMaxNormalize_le_one (h1 j).1 (h1 j).2
  have b0 := minMaxNormalize_nonneg (h2 j).1 (h2 j).2
  have b1 := minMaxNormalize_le_one (h2 j).1 (h2 j).2
  have c0 := minMaxNormalize_nonneg (h3 j).1 (h3 j).2
  have c1 := minMaxNormalize_le_one (h3 j).1 (h3 j).2
  have d0 := minMaxNormalize_nonneg (h4 j).1 (h4 j).2
  have d1 := minMaxNormalize_le_one (h4 j).1 (h4 j).2
  unfold physicalActionScore
  constructor <;> linarith

/-- Native selection order: emitted native score units first, payload digest
only on an exact tie.  Digest injectivity is a receipt obligation. -/
def IsNativeWinner {candidate digest : Type*} [LinearOrder digest]
    (residual : candidate → ℝ) (payloadDigest : candidate → digest)
    (n : candidate) : Prop :=
  ∀ j, residual j < residual n ∨
    (residual j = residual n ∧ payloadDigest n ≤ payloadDigest j)

/-- Physical selection order: action score first, native rank second, and
payload digest third. -/
def IsPhysicalWinner {candidate digest : Type*} [LinearOrder digest]
    (action : candidate → ℝ) (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest) (p : candidate) : Prop :=
  ∀ j, action j < action p ∨
    (action j = action p ∧
      (nativeRank p < nativeRank j ∨
        (nativeRank p = nativeRank j ∧ payloadDigest p ≤ payloadDigest j)))

/-- Raw residuals and digest order determine native ranks.  This prevents a
receipt from silently ranking rounded native score units instead of the frozen
raw residual ordering. -/
def ValidNativeRanks {candidate digest : Type*} [LinearOrder digest]
    (residual : candidate → ℝ) (payloadDigest : candidate → digest)
    (nativeRank : candidate → ℕ) : Prop :=
  Function.Injective nativeRank ∧
  (∀ i j, residual j < residual i → nativeRank i < nativeRank j) ∧
  (∀ i j, residual i = residual j → payloadDigest i < payloadDigest j →
    nativeRank i < nativeRank j)

/-- Explicit finite selector receipt.  Existence is witnessed, and uniqueness
is subsequently proved rather than assumed. -/
structure PhysicalSelectionReceipt {candidate digest : Type*} [LinearOrder digest]
    (residual action : candidate → ℝ) (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest) where
  native : candidate
  physical : candidate
  native_contract : IsNativeWinner residual payloadDigest native
  physical_contract : IsPhysicalWinner action nativeRank payloadDigest physical

theorem nativeWinner_deterministic {candidate digest : Type*} [LinearOrder digest]
    (residual : candidate → ℝ) (payloadDigest : candidate → digest)
    (hinj : Function.Injective payloadDigest) {a b : candidate}
    (ha : IsNativeWinner residual payloadDigest a)
    (hb : IsNativeWinner residual payloadDigest b) : a = b := by
  rcases ha b with hab | ⟨heq, hdab⟩
  · rcases hb a with hba | hba
    · linarith
    · linarith [hba.1]
  · rcases hb a with hba | ⟨_, hdba⟩
    · linarith
    · exact hinj (le_antisymm hdab hdba)

theorem physicalWinner_deterministic {candidate digest : Type*} [LinearOrder digest]
    (action : candidate → ℝ) (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest) (hinj : Function.Injective payloadDigest)
    {a b : candidate}
    (ha : IsPhysicalWinner action nativeRank payloadDigest a)
    (hb : IsPhysicalWinner action nativeRank payloadDigest b) : a = b := by
  rcases ha b with hab | ⟨heq, hr⟩
  · rcases hb a with hba | hba
    · linarith
    · linarith [hba.1]
  · rcases hb a with hba | ⟨_, hs⟩
    · linarith
    · rcases hr with hr | ⟨hre, hdab⟩
      · rcases hs with hs | hs <;> omega
      · rcases hs with hs | ⟨_, hdba⟩
        · omega
        · exact hinj (le_antisymm hdab hdba)

theorem physicalSelectionReceipt_deterministic
    {candidate digest : Type*} [LinearOrder digest]
    (residual action : candidate → ℝ) (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest) (hinj : Function.Injective payloadDigest)
    (a b : PhysicalSelectionReceipt residual action nativeRank payloadDigest) :
    a.native = b.native ∧ a.physical = b.physical := by
  exact ⟨nativeWinner_deterministic residual payloadDigest hinj
      a.native_contract b.native_contract,
    physicalWinner_deterministic action nativeRank payloadDigest hinj
      a.physical_contract b.physical_contract⟩

/-- Exact nearest-integer rounding with half ties sent to the even integer. -/
noncomputable def tiesToEvenRound (x : ℝ) : ℤ :=
  let lower : ℤ := ⌊x⌋
  if Int.fract x < 1 / 2 then lower
  else if 1 / 2 < Int.fract x then lower + 1
  else if Even lower then lower else lower + 1

/-- Checkable graph of `tiesToEvenRound`. -/
def IsTiesToEvenRounded (x : ℝ) (z : ℤ) : Prop :=
  z = tiesToEvenRound x

theorem tiesToEvenRounded_deterministic {x : ℝ} {a b : ℤ}
    (ha : IsTiesToEvenRounded x a) (hb : IsTiesToEvenRounded x b) : a = b := by
  exact ha.trans hb.symm

/-- Native score receipt: winner units are rounded from the aggregate residual,
while `ValidNativeRanks` separately consumes the unrounded residual.  IEEE
binary-float/Python execution remains outside this real-valued relation. -/
structure EmittedNativeScoreReceipt {candidate : Type*}
    (aggregateResidual : candidate → ℝ) where
  pico : ℕ
  pico_positive : 0 < pico
  emittedUnits : candidate → ℤ
  emitted_rounding : ∀ j,
    IsTiesToEvenRounded ((pico : ℝ) * aggregateResidual j) (emittedUnits j)

/-- The Python runtime emits ties-to-even integer score units after computing
its floating-point mean.  This receipt binds emitted integers to an ideal-real
input through a checkable rounding relation.  Supplying it remains an external
runtime-conformance obligation; Lean does not identify Python floats with reals. -/
structure EmittedPhysicalScoreReceipt {candidate : Type*}
    (idealAction : candidate → ℝ) where
  pico : ℕ
  pico_positive : 0 < pico
  emittedUnits : candidate → ℤ
  emitted_rounding : ∀ j,
    IsTiesToEvenRounded ((pico : ℝ) * idealAction j) (emittedUnits j)

/-- Checked emitted unit for the PICO-scaled normalized native margin. -/
structure EmittedNormalizedMarginReceipt (idealUnits : ℝ) where
  emittedUnits : ℤ
  emitted_rounding : IsTiesToEvenRounded idealUnits emittedUnits

theorem emittedNormalizedMarginReceipt_deterministic {idealUnits : ℝ}
    (a b : EmittedNormalizedMarginReceipt idealUnits) :
    a.emittedUnits = b.emittedUnits :=
  tiesToEvenRounded_deterministic a.emitted_rounding b.emitted_rounding

/-- Exact frozen integer scale used by the runtime law. -/
def foldPico : ℕ := 10 ^ 12

theorem foldPico_eq : foldPico = 1000000000000 := by norm_num [foldPico]

/-- Hostile rounding boundary: the ideal one-third-PICO value is not the
integer emitted unit, so deployment must consume a rounding receipt. -/
theorem oneThirdPico_unrounded_ne_emitted :
    (foldPico : ℝ) / 3 ≠ (333333333333 : ℝ) := by
  norm_num [foldPico]

theorem tiesToEvenRound_oneThirdPico :
    tiesToEvenRound ((foldPico : ℝ) / 3) = 333333333333 := by
  norm_num [tiesToEvenRound, foldPico, Int.fract]

def emittedNativeScore {candidate : Type*} {aggregateResidual : candidate → ℝ}
    (receipt : EmittedNativeScoreReceipt aggregateResidual) (j : candidate) : ℝ :=
  receipt.emittedUnits j

def emittedPhysicalAction {candidate : Type*} {idealAction : candidate → ℝ}
    (receipt : EmittedPhysicalScoreReceipt idealAction) (j : candidate) : ℝ :=
  receipt.emittedUnits j

/-- One combined finite frozen-selector receipt.  Native winner selection uses
emitted native units, native ranks use the unrounded aggregate residual,
physical selection uses emitted physical-action units, and both emissions are
fixed at exactly `10^12`. -/
structure FrozenFiniteSelectorReceipt
    (candidate digest : Type*) [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction) where
  at_least_four : 4 ≤ Fintype.card candidate
  candidateMeasurements : candidate → ThreeOwnerPhysicalMeasurements
  featureExtrema : PhysicalFeatureExtrema
  fullSetExtrema : AreFullSetExtrema
    (fun j ↦ frozenPhysicalPathFeatures (candidateMeasurements j)) featureExtrema
  idealAction_binding : idealAction = physicalActionScore
    (fun j ↦ frozenPhysicalPathFeatures (candidateMeasurements j)) featureExtrema
  native_pico_exact : nativeEmission.pico = foldPico
  physical_pico_exact : physicalEmission.pico = foldPico
  nativeRanks_valid : ValidNativeRanks aggregateResidual payloadDigest nativeRank
  payloadDigest_injective : Function.Injective payloadDigest
  native : candidate
  physical : candidate
  native_contract : IsNativeWinner (emittedNativeScore nativeEmission) payloadDigest native
  physical_contract : IsPhysicalWinner (emittedPhysicalAction physicalEmission)
    nativeRank payloadDigest physical

theorem frozenSelector_idealAction_eq_physicalAction
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (r : FrozenFiniteSelectorReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission) (j : candidate) :
    idealAction j = physicalActionScore
      (fun i ↦ frozenPhysicalPathFeatures (r.candidateMeasurements i))
      r.featureExtrema j := by
  exact congrFun r.idealAction_binding j

theorem frozenSelector_idealAction_bounds
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (r : FrozenFiniteSelectorReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission) (j : candidate) :
    0 ≤ idealAction j ∧ idealAction j ≤ 1 := by
  rw [frozenSelector_idealAction_eq_physicalAction aggregateResidual idealAction nativeRank
    payloadDigest nativeEmission physicalEmission r j]
  exact physicalActionScore_bounds _ _ r.fullSetExtrema j

theorem frozenFiniteSelectorReceipt_deterministic
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (a b : FrozenFiniteSelectorReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission) :
    a.native = b.native ∧ a.physical = b.physical := by
  exact ⟨nativeWinner_deterministic (emittedNativeScore nativeEmission) payloadDigest
      a.payloadDigest_injective a.native_contract b.native_contract,
    physicalWinner_deterministic (emittedPhysicalAction physicalEmission) nativeRank
      payloadDigest a.payloadDigest_injective a.physical_contract b.physical_contract⟩

/-- Reuse of the Foundation top-one margin theorem for the physical score.
Tie-breaking becomes irrelevant once a strict margin is certified. -/
theorem physicalWinner_stable_of_pointwise_error {candidate : Type*}
    (action action' : candidate → ℝ) (p : candidate) (error : ℝ)
    (hmargin : HasWinnerMargin action p error)
    (herror : UniformScorePerturbation action action' error) :
    IsStrictTopOne action' p :=
  topOne_stable_of_winnerMargin action action' p error hmargin herror

/-! ## F. Bottleneck and rankwise reference threshold -/

noncomputable def normalizedNativeMargin
    (top second fullLo fullHi : ℝ) : ℝ :=
  if fullLo < fullHi then (top - second) / (fullHi - fullLo) else 0

@[simp] theorem normalizedNativeMargin_degenerate (top second a : ℝ) :
    normalizedNativeMargin top second a a = 0 := by
  simp [normalizedNativeMargin]

theorem normalizedNativeMargin_bounds {top second fullLo fullHi : ℝ}
    (hsecond : second ≤ top) (hlo : fullLo ≤ second) (hhi : top ≤ fullHi) :
    0 ≤ normalizedNativeMargin top second fullLo fullHi ∧
      normalizedNativeMargin top second fullLo fullHi ≤ 1 := by
  by_cases h : fullLo < fullHi
  · simp only [normalizedNativeMargin, h, if_true]
    constructor
    · exact div_nonneg (sub_nonneg.mpr hsecond) (sub_nonneg.mpr h.le)
    · apply (div_le_one (sub_pos.mpr h)).2
      linarith
  · simp [normalizedNativeMargin, h]

def bottleneckStrength (nativeNormalizedMargin physicalActionMargin : ℝ) : ℝ :=
  min nativeNormalizedMargin physicalActionMargin

/-- The frozen 32-reference one-indexed 3/4 rank is 25. -/
theorem referenceQuantileRank :
    Nat.ceil (((32 + 1 : ℕ) : ℚ) * (3 / 4 : ℚ)) = 25 := by norm_num

theorem referenceInventory_cardinality : Fintype.card (Fin 32) = 32 := by simp

theorem rank25_zero_index : 25 - 1 = 24 := by norm_num

/-- Genuine order-statistic receipt: a permutation enumerates all 32 values
monotonically.  The threshold is then defined, not assumed, as zero-index 24. -/
structure Rank25ReferenceReceipt (reference : Fin 32 → ℝ) where
  order : Equiv.Perm (Fin 32)
  sorted : ∀ i j, i ≤ j → reference (order i) ≤ reference (order j)

def Rank25ReferenceReceipt.threshold {reference : Fin 32 → ℝ}
    (receipt : Rank25ReferenceReceipt reference) : ℝ :=
  reference (receipt.order ⟨24, by omega⟩)

theorem rank25Threshold_rank_property (reference : Fin 32 → ℝ)
    (receipt : Rank25ReferenceReceipt reference) :
    receipt.threshold = reference (receipt.order ⟨24, by omega⟩) ∧
    (∀ i : Fin 32, i ≤ ⟨24, by omega⟩ →
      reference (receipt.order i) ≤ receipt.threshold) ∧
    (∀ i : Fin 32, ⟨24, by omega⟩ ≤ i →
      receipt.threshold ≤ reference (receipt.order i)) := by
  refine ⟨rfl, ?_, ?_⟩
  · intro i hi
    exact receipt.sorted i ⟨24, by omega⟩ hi
  · intro i hi
    exact receipt.sorted ⟨24, by omega⟩ i hi

/-- Any two valid monotone enumerations of the same 32-reference multiset give
the same rank-25 value.  Thus the receipt witnesses ordering but cannot choose
an alternative threshold. -/
theorem rank25Threshold_deterministic (reference : Fin 32 → ℝ)
    (a b : Rank25ReferenceReceipt reference) :
    a.threshold = b.threshold := by
  have ha : (List.ofFn (reference ∘ a.order)).SortedLE := by
    rw [List.sortedLE_ofFn_iff]
    exact a.sorted
  have hb : (List.ofFn (reference ∘ b.order)).SortedLE := by
    rw [List.sortedLE_ofFn_iff]
    exact b.sorted
  have hp : List.Perm (List.ofFn (reference ∘ a.order))
      (List.ofFn (reference ∘ b.order)) :=
    (a.order.ofFn_comp_perm reference).trans
      (b.order.ofFn_comp_perm reference).symm
  have heq := hp.eq_of_sortedLE ha hb
  have hfun : (reference ∘ a.order) = (reference ∘ b.order) :=
    List.ofFn_inj.mp heq
  exact congrFun hfun ⟨24, by omega⟩

/-! ## G. Exact three-owner coherence lock -/

/-- Integer moving-phase units indexed by the load-bearing owner-layer type. -/
structure ThreeOwnerPhaseUnits where
  cosineUnits : FrozenOwnerLayer → ℤ
  sineUnits : FrozenOwnerLayer → ℤ

/-- Candidate-indexed receipt binding every cosine/sine unit to one of the
exact owner layers 4, 9, or 14. -/
structure CandidateOwnerPhaseUnitReceipt (candidate : Type*) where
  phaseUnits : candidate → ThreeOwnerPhaseUnits

def coherencePowerUnits (u : ThreeOwnerPhaseUnits) : ℤ :=
  (∑ i, u.cosineUnits i) ^ 2 + (∑ i, u.sineUnits i) ^ 2

theorem coherencePowerUnits_nonneg (u : ThreeOwnerPhaseUnits) :
    0 ≤ coherencePowerUnits u := by
  unfold coherencePowerUnits
  positivity

/-- Real squared resultant, used to state continuous rotation invariance. -/
noncomputable def resultantPower {owner : Type*} [Fintype owner]
    (cosine sine : owner → ℝ) : ℝ :=
  (∑ i, cosine i) ^ 2 + (∑ i, sine i) ^ 2

theorem resultantPower_eq_normSq {owner : Type*} [Fintype owner]
    (cosine sine : owner → ℝ) :
    resultantPower cosine sine =
      Complex.normSq ((∑ i, cosine i : ℝ) + (∑ i, sine i : ℝ) * Complex.I) := by
  simp [resultantPower, Complex.normSq_apply]
  ring

/-- A common rotation leaves squared resultant magnitude unchanged. -/
theorem resultantPower_common_rotation {owner : Type*} [Fintype owner]
    (cosine sine : owner → ℝ) (c s : ℝ) (hunit : c ^ 2 + s ^ 2 = 1) :
    resultantPower
        (fun i ↦ c * cosine i - s * sine i)
        (fun i ↦ s * cosine i + c * sine i) =
      resultantPower cosine sine := by
  simp only [resultantPower, Finset.sum_sub_distrib, Finset.sum_add_distrib,
    ← Finset.mul_sum]
  nlinarith [sq_nonneg (∑ i, cosine i), sq_nonneg (∑ i, sine i)]

/-- Exact integer coherence comparison uses only addition, multiplication and
order.  This names the no-angle/no-square-root comparison consumed by the lock. -/
def CoherenceNonweakening (path native : ThreeOwnerPhaseUnits) : Prop :=
  coherencePowerUnits native ≤ coherencePowerUnits path

/-- The existing mass-weighted phasor conservation theorem, specialized to
the three-owner domain.  It is an aggregation relationship, not an identity
between integer coherence units and Fold current. -/
theorem threeOwnerMassWeightedPhasor_cluster_merge
    {parent : ℕ} (k : ℕ) (parentOf : Fin 3 → Fin parent)
    (mass : Fin 3 → ℝ) (phase : Fin parent → ℝ) :
    massWeightedPhasor k mass (fun a ↦ phase (parentOf a)) =
      massWeightedPhasor k (clusterMass parentOf mass) phase :=
  massWeightedPhasor_cluster_merge k parentOf mass phase

/-- `second` is a top score after excluding `winner`.  Ties need no arbitrary
identity because the margins consume only the emitted score value. -/
def IsSecondTopOne {candidate : Type*} (score : candidate → ℝ)
    (winner second : candidate) : Prop :=
  second ≠ winner ∧ ∀ j, j ≠ winner → score j ≤ score second

/-- Ideal real before the runtime's final ties-to-even integer emission. -/
noncomputable def idealNormalizedNativeMarginUnits
    {candidate : Type*} {aggregateResidual : candidate → ℝ}
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (native nativeSecond : candidate) (nativeFullLo : ℝ) : ℝ :=
  (foldPico : ℝ) * normalizedNativeMargin
    (emittedNativeScore nativeEmission native)
    (emittedNativeScore nativeEmission nativeSecond)
    nativeFullLo
    (emittedNativeScore nativeEmission native)

/-- Complete frozen deployment-law receipt.  Its strength, threshold, and
coherence are derived below from these bound receipts; none is a substitutable
scalar input. -/
structure FrozenDeploymentLawReceipt
    (candidate digest : Type*) [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (aggregateResidual idealAction : candidate → ℝ)
    (nativeRank : candidate → ℕ) (payloadDigest : candidate → digest)
    (nativeEmission : EmittedNativeScoreReceipt aggregateResidual)
    (physicalEmission : EmittedPhysicalScoreReceipt idealAction)
    (referenceStrength : Fin 32 → ℝ) where
  selector : FrozenFiniteSelectorReceipt candidate digest aggregateResidual idealAction
    nativeRank payloadDigest nativeEmission physicalEmission
  nativeSecond : candidate
  physicalSecond : candidate
  nativeSecond_contract : IsSecondTopOne (emittedNativeScore nativeEmission)
    selector.native nativeSecond
  physicalSecond_contract : IsSecondTopOne (emittedPhysicalAction physicalEmission)
    selector.physical physicalSecond
  nativeFullLo : ℝ
  nativeFullLo_lower : ∀ j, nativeFullLo ≤ emittedNativeScore nativeEmission j
  nativeFullLo_attained : ∃ j, emittedNativeScore nativeEmission j = nativeFullLo
  nativeMarginEmission : EmittedNormalizedMarginReceipt
    (idealNormalizedNativeMarginUnits nativeEmission selector.native nativeSecond nativeFullLo)
  thresholdReceipt : Rank25ReferenceReceipt referenceStrength
  ownerPhaseReceipt : CandidateOwnerPhaseUnitReceipt candidate

noncomputable def FrozenDeploymentLawReceipt.nativeNormalizedMargin
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : ℝ :=
  r.nativeMarginEmission.emittedUnits

noncomputable def FrozenDeploymentLawReceipt.idealNativeNormalizedMargin
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : ℝ :=
  idealNormalizedNativeMarginUnits nativeEmission r.selector.native r.nativeSecond r.nativeFullLo

theorem frozenDeployment_nativeMargin_is_emitted
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    r.nativeNormalizedMargin = r.nativeMarginEmission.emittedUnits := rfl

theorem frozenDeployment_nativeMargin_rounding
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    IsTiesToEvenRounded r.idealNativeNormalizedMargin
      r.nativeMarginEmission.emittedUnits :=
  r.nativeMarginEmission.emitted_rounding

def FrozenDeploymentLawReceipt.physicalActionMargin
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : ℝ :=
  emittedPhysicalAction physicalEmission r.selector.physical -
    emittedPhysicalAction physicalEmission r.physicalSecond

noncomputable def FrozenDeploymentLawReceipt.strength
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : ℝ :=
  bottleneckStrength r.nativeNormalizedMargin r.physicalActionMargin

def FrozenDeploymentLawReceipt.threshold
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : ℝ :=
  r.thresholdReceipt.threshold

def FrozenDeploymentLawReceipt.coherence
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength)
    (j : candidate) : ℤ :=
  coherencePowerUnits (r.ownerPhaseReceipt.phaseUnits j)

noncomputable def FrozenDeploymentLawReceipt.active
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : Prop :=
  r.selector.physical ≠ r.selector.native ∧
    r.threshold ≤ r.strength ∧
    r.coherence r.selector.native ≤ r.coherence r.selector.physical

noncomputable def FrozenDeploymentLawReceipt.deployed
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) : candidate :=
  by
    classical
    exact if r.active then r.selector.physical else r.selector.native

/-- The actual non-native intervention list.  Native fallback is represented by
the deployed candidate, not miscounted as a physical alternative intervention. -/
noncomputable def FrozenDeploymentLawReceipt.alternativeInterventions
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    List candidate :=
  by
    classical
    exact if r.active then [r.selector.physical] else []

theorem frozenDeployment_active_iff
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    r.active ↔
      r.selector.physical ≠ r.selector.native ∧
      r.thresholdReceipt.threshold ≤
        bottleneckStrength r.nativeNormalizedMargin r.physicalActionMargin ∧
      coherencePowerUnits (r.ownerPhaseReceipt.phaseUnits r.selector.native) ≤
        coherencePowerUnits (r.ownerPhaseReceipt.phaseUnits r.selector.physical) := by
  rfl

theorem frozenDeployment_native_fallback
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength)
    (h : ¬ r.active) : r.deployed = r.selector.native := by
  simp [FrozenDeploymentLawReceipt.deployed, h]

theorem alternativeInterventions_length_le_one
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    r.alternativeInterventions.length ≤ 1 := by
  classical
  by_cases h : r.active <;>
    simp [FrozenDeploymentLawReceipt.alternativeInterventions, h]

theorem alternativeInterventions_length_eq_one_iff
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength) :
    r.alternativeInterventions.length = 1 ↔ r.active := by
  classical
  by_cases h : r.active <;>
    simp [FrozenDeploymentLawReceipt.alternativeInterventions, h]

theorem alternativeInterventions_inactive
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    {aggregateResidual idealAction : candidate → ℝ}
    {nativeRank : candidate → ℕ} {payloadDigest : candidate → digest}
    {nativeEmission : EmittedNativeScoreReceipt aggregateResidual}
    {physicalEmission : EmittedPhysicalScoreReceipt idealAction}
    {referenceStrength : Fin 32 → ℝ}
    (r : FrozenDeploymentLawReceipt candidate digest aggregateResidual idealAction
      nativeRank payloadDigest nativeEmission physicalEmission referenceStrength)
    (h : ¬ r.active) : r.alternativeInterventions = [] := by
  simp [FrozenDeploymentLawReceipt.alternativeInterventions, h]

/-- Explicit-slack stability of both scalar locks.  Candidate identity is kept
separate and is supplied by `physicalWinner_stable_of_pointwise_error`. -/
theorem scalarAuthorizationLocks_stable_of_error_slack {candidate : Type*}
    {native physical : candidate} {strength strength' threshold threshold' : ℝ}
    {coherence coherence' : candidate → ℝ} {marginError thresholdError coherenceError : ℝ}
    (hswitch : physical ≠ native)
    (_hme : 0 ≤ marginError) (_hte : 0 ≤ thresholdError) (_hce : 0 ≤ coherenceError)
    (hstrength : threshold + marginError + thresholdError ≤ strength)
    (hstrengthErr : |strength' - strength| ≤ marginError)
    (hthresholdErr : |threshold' - threshold| ≤ thresholdError)
    (hcoherence : coherence native + 2 * coherenceError ≤ coherence physical)
    (hcoherenceErr : ∀ j, |coherence' j - coherence j| ≤ coherenceError) :
    physical ≠ native ∧ threshold' ≤ strength' ∧
      coherence' native ≤ coherence' physical := by
  have hslo := (abs_le.mp hstrengthErr).1
  have hthi := (abs_le.mp hthresholdErr).2
  have hnhi := (abs_le.mp (hcoherenceErr native)).2
  have hplo := (abs_le.mp (hcoherenceErr physical)).1
  constructor
  · exact hswitch
  constructor <;> linarith

/-- Composed stability: both score selectors remain fixed by the existing
top-one theorem, while explicit scalar and coherence slack preserve the two
authorization locks. -/
theorem selection_and_authorization_stable {candidate : Type*}
    (selectNative selectPhysical : (candidate → ℝ) → candidate)
    (hNativeTop : ∀ s, IsTopOne s (selectNative s))
    (hPhysicalTop : ∀ s, IsTopOne s (selectPhysical s))
    (nativeScore nativeScore' physicalScore physicalScore' : candidate → ℝ)
    (n p : candidate) (nativeError physicalError : ℝ)
    (hnmargin : HasWinnerMargin nativeScore n nativeError)
    (hpmargin : HasWinnerMargin physicalScore p physicalError)
    (hnerror : UniformScorePerturbation nativeScore nativeScore' nativeError)
    (hperror : UniformScorePerturbation physicalScore physicalScore' physicalError)
    {strength strength' threshold threshold' : ℝ}
    {coherence coherence' : candidate → ℝ}
    {marginError thresholdError coherenceError : ℝ}
    (hswitch : p ≠ n)
    (hme : 0 ≤ marginError) (hte : 0 ≤ thresholdError) (hce : 0 ≤ coherenceError)
    (hstrength : threshold + marginError + thresholdError ≤ strength)
    (hstrengthErr : |strength' - strength| ≤ marginError)
    (hthresholdErr : |threshold' - threshold| ≤ thresholdError)
    (hcoherence : coherence n + 2 * coherenceError ≤ coherence p)
    (hcoherenceErr : ∀ j, |coherence' j - coherence j| ≤ coherenceError) :
    selectNative nativeScore = selectNative nativeScore' ∧
    selectPhysical physicalScore = selectPhysical physicalScore' ∧
    p ≠ n ∧ threshold' ≤ strength' ∧ coherence' n ≤ coherence' p := by
  refine ⟨topOneSelector_invariant selectNative hNativeTop nativeScore nativeScore'
      n nativeError hnmargin hnerror,
    topOneSelector_invariant selectPhysical hPhysicalTop physicalScore physicalScore'
      p physicalError hpmargin hperror, ?_⟩
  exact scalarAuthorizationLocks_stable_of_error_slack hswitch hme hte hce hstrength
    hstrengthErr hthresholdErr hcoherence hcoherenceErr

end Foundation.Rung0
