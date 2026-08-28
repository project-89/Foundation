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

/-- Raw measurements at the exact owner layers `(4, 9, 14)`, before the four
frozen features are formed. -/
structure ThreeOwnerPhysicalMeasurements where
  attentionMassTotalVariation : Fin 3 → ℝ
  tangentScoreCurvature : ℝ
  attentionMass : Fin 3 → ℝ
  valueFlowNorm : Fin 3 → ℝ

/-- The concrete frozen owner-layer labels. -/
def frozenOwnerLayer : Fin 3 → ℕ := ![4, 9, 14]

@[simp] theorem frozenOwnerLayer_zero : frozenOwnerLayer 0 = 4 := rfl
@[simp] theorem frozenOwnerLayer_one : frozenOwnerLayer 1 = 9 := rfl
@[simp] theorem frozenOwnerLayer_two : frozenOwnerLayer 2 = 14 := rfl

/-- Exact feature construction used by the frozen law: weakest-owner TV,
absolute curvature, and the two three-owner arithmetic means. -/
noncomputable def frozenPhysicalPathFeatures
    (m : ThreeOwnerPhysicalMeasurements) : PhysicalPathFeatures where
  attentionMassTotalVariationMin :=
    min (m.attentionMassTotalVariation 0)
      (min (m.attentionMassTotalVariation 1)
        (m.attentionMassTotalVariation 2))
  tangentScoreCurvatureAbs := |m.tangentScoreCurvature|
  attentionMassMean :=
    (m.attentionMass 0 + m.attentionMass 1 + m.attentionMass 2) / 3
  valueFlowNormMean :=
    (m.valueFlowNorm 0 + m.valueFlowNorm 1 + m.valueFlowNorm 2) / 3

theorem frozen_attentionVariationMin_le
    (m : ThreeOwnerPhysicalMeasurements) (owner : Fin 3) :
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
      (m.attentionMass 0 + m.attentionMass 1 + m.attentionMass 2) / 3 := rfl

@[simp] theorem frozen_valueFlowNormMean
    (m : ThreeOwnerPhysicalMeasurements) :
    (frozenPhysicalPathFeatures m).valueFlowNormMean =
      (m.valueFlowNorm 0 + m.valueFlowNorm 1 + m.valueFlowNorm 2) / 3 := rfl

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

/-- Full frozen selector boundary.  The candidate type is exactly the eligible
set, is finite, contains at least the runtime-required four alternatives, and
binds raw native ranks plus injective payload digests. -/
structure FinitePhysicalSelectionReceipt
    (candidate digest : Type*) [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (nativeScore rawResidual action : candidate → ℝ)
    (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest)
    extends PhysicalSelectionReceipt nativeScore action nativeRank payloadDigest where
  at_least_four : 4 ≤ Fintype.card candidate
  nativeRanks_valid : ValidNativeRanks rawResidual payloadDigest nativeRank
  payloadDigest_injective : Function.Injective payloadDigest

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

theorem finitePhysicalSelectionReceipt_deterministic
    {candidate digest : Type*} [Fintype candidate] [Nonempty candidate]
    [LinearOrder digest]
    (nativeScore rawResidual action : candidate → ℝ)
    (nativeRank : candidate → ℕ)
    (payloadDigest : candidate → digest)
    (a b : FinitePhysicalSelectionReceipt candidate digest nativeScore
      rawResidual action nativeRank payloadDigest) :
    a.native = b.native ∧ a.physical = b.physical :=
  physicalSelectionReceipt_deterministic nativeScore action nativeRank payloadDigest
    a.payloadDigest_injective a.toPhysicalSelectionReceipt
      b.toPhysicalSelectionReceipt

/-- A checkable mathematical nearest-integer, ties-to-even relation. -/
def IsTiesToEvenRounded (x : ℝ) (z : ℤ) : Prop :=
  (∀ w : ℤ, |x - z| ≤ |x - w|) ∧
  (|x - z| = 1 / 2 → Even z)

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

/-- Integer moving-phase units at exactly the frozen owner layers `(4,9,14)`;
the indexing type has exactly three inhabitants. -/
structure ThreeOwnerPhaseUnits where
  cosineUnits : Fin 3 → ℤ
  sineUnits : Fin 3 → ℤ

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

/-- Exact frozen activation predicate. -/
def PhysicalAuthorizerActive {candidate : Type*}
    (native physical : candidate) (strength threshold : ℝ)
    (coherence : candidate → ℤ) : Prop :=
  physical ≠ native ∧ threshold ≤ strength ∧
    coherence native ≤ coherence physical

/-- Budget-one deployment with exact native fallback. -/
noncomputable def deployedCandidate {candidate : Type*}
    (native physical : candidate) (strength threshold : ℝ)
    (coherence : candidate → ℤ) : candidate := by
  classical
  exact if PhysicalAuthorizerActive native physical strength threshold coherence
    then physical else native

theorem deployedCandidate_of_active {candidate : Type*}
    (native physical : candidate) (strength threshold : ℝ)
    (coherence : candidate → ℤ)
    (h : PhysicalAuthorizerActive native physical strength threshold coherence) :
    deployedCandidate native physical strength threshold coherence = physical := by
  simp [deployedCandidate, h]

theorem deployedCandidate_native_fallback {candidate : Type*}
    (native physical : candidate) (strength threshold : ℝ)
    (coherence : candidate → ℤ)
    (h : ¬ PhysicalAuthorizerActive native physical strength threshold coherence) :
    deployedCandidate native physical strength threshold coherence = native := by
  simp [deployedCandidate, h]

theorem deployedCandidate_budget_one {candidate : Type*}
    (native physical : candidate) (strength threshold : ℝ)
    (coherence : candidate → ℤ) :
    ({deployedCandidate native physical strength threshold coherence} : Set candidate).encard = 1 := by
  simp

/-- Explicit-slack stability of both scalar locks.  Candidate identity is kept
separate and is supplied by `physicalWinner_stable_of_pointwise_error`. -/
theorem physicalAuthorizerActive_of_error_slack {candidate : Type*}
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
  exact physicalAuthorizerActive_of_error_slack hswitch hme hte hce hstrength
    hstrengthErr hthresholdErr hcoherence hcoherenceErr

end Foundation.Rung0
