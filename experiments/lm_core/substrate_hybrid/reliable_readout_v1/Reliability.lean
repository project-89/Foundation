/- RR-01 focused, conditional mathematics. Unverified until focused compilation.
The independent endpoint law and a truth-aligned reachable mean margin are
explicit premises. SHAKE words and Python translation are NOT proved here. -/
import Foundation.Rung0_Substrate.ExecutableAssociationKernel
import Mathlib.Probability.Moments.SubGaussian

open MeasureTheory ProbabilityTheory
open scoped BigOperators

namespace RR01

set_option maxRecDepth 4096
set_option maxHeartbeats 2000000

noncomputable def trueBitMean (k : ℤ) : ℝ :=
  (63 / 64 : ℝ) * (1 - Foundation.Rung0.BoundedLocalAssociationLearning.samplerProbability (-k))

theorem inherited_true_bit_mean (k : ℤ) (hk : |k| ≤ 65536) :
    Foundation.Rung0.BoundedLocalAssociationLearning.predictionRisk k false false =
      trueBitMean k := by
  rw [Foundation.Rung0.BoundedLocalAssociationLearning.predictionRisk_formula k hk]
  norm_num [Foundation.Rung0.BoundedLocalAssociationLearning.sign,
    Foundation.Rung0.BoundedLocalAssociationLearning.alignment,
    Foundation.Rung0.BoundedLocalAssociationLearning.signZ, trueBitMean]
  ring

theorem zero_center : trueBitMean 0 = 63 / 128 := by
  simp only [trueBitMean, neg_zero,
    Foundation.Rung0.BoundedLocalAssociationLearning.zero_sampler]
  norm_num

def countDecision (c : ℕ) : Option Bool :=
  if 128 * c > 64 * 8192 then some true
  else if 128 * c < 62 * 8192 then some false else none

noncomputable def meanDecision (x : ℝ) : Option Bool :=
  if (1 / 2 : ℝ) < x then some true
  else if x < (31 / 64 : ℝ) then some false else none

theorem count_thresholds (c : ℕ) :
    countDecision c = if 4096 < c then some true else if c < 3968 then some false else none := by
  have ht : 128 * c > 64 * 8192 ↔ 4096 < c := by omega
  have hf : 128 * c < 62 * 8192 ↔ c < 3968 := by omega
  simp only [countDecision, ht, hf]

theorem count_mean_bridge (c : ℕ) : countDecision c = meanDecision ((c : ℝ) / 8192) := by
  rw [count_thresholds]
  have ht : (1 / 2 : ℝ) < (c : ℝ) / 8192 ↔ 4096 < c := by
    rw [lt_div_iff₀ (by norm_num : (0 : ℝ) < 8192)]
    norm_num
  have hf : (c : ℝ) / 8192 < (31 / 64 : ℝ) ↔ c < 3968 := by
    rw [div_lt_iff₀ (by norm_num : (0 : ℝ) < 8192)]
    norm_num
  simp only [meanDecision, ht, hf]

theorem positive_failure (x : ℝ) : meanDecision x ≠ some true ↔ x ≤ 1 / 2 := by
  unfold meanDecision
  split_ifs <;> simp_all <;> linarith

theorem negative_failure (x : ℝ) : meanDecision x ≠ some false ↔ 31 / 64 ≤ x := by
  unfold meanDecision
  split_ifs <;> simp_all <;> linarith

theorem positive_margin_correct (p x : ℝ) (hp : 63 / 128 + 1 / 40 ≤ p)
    (hx : |x - p| < 11 / 640) : meanDecision x = some true := by
  have he := (abs_lt.mp hx).1
  have ht : (1 / 2 : ℝ) < x := by linarith
  simp only [meanDecision, if_pos ht]

theorem negative_margin_correct (p x : ℝ) (hp : p ≤ 63 / 128 - 1 / 40)
    (hx : |x - p| < 11 / 640) : meanDecision x = some false := by
  have he := (abs_lt.mp hx).2
  have hf : x < (31 / 64 : ℝ) := by linarith
  have ht : ¬ (1 / 2 : ℝ) < x := by linarith
  simp only [meanDecision, if_neg ht, if_pos hf]

variable {Ω : Type*} [MeasurableSpace Ω] (μ : Measure Ω) [IsProbabilityMeasure μ]

theorem bounded_centered_subgaussian (X : Ω → ℝ) (hm : AEMeasurable X μ)
    (hb : ∀ᵐ ω ∂μ, X ω ∈ Set.Icc (0 : ℝ) 1) :
    HasSubgaussianMGF (fun ω => X ω - ∫ z, X z ∂μ) (1 / 4) μ := by
  convert hasSubgaussianMGF_of_mem_Icc hm hb using 1 <;> norm_num

theorem finite_one_sided_tail (Y : Fin 8192 → Ω → ℝ) (hi : iIndepFun Y μ)
    (hs : ∀ i, HasSubgaussianMGF (Y i) (1 / 4) μ) :
    μ.real {ω | (704 / 5 : ℝ) ≤ ∑ i, Y i ω} ≤ Real.exp (-(121 / 25 : ℝ)) := by
  have h := HasSubgaussianMGF.measure_sum_ge_le_of_iIndepFun hi
    (s := Finset.univ) (c := fun _ => (1 / 4 : NNReal))
    (fun i _ => hs i) (by norm_num : (0 : ℝ) ≤ 704 / 5)
  -- Reduce the constant sum symbolically before any arithmetic tactic runs.
  -- Do not send the unrelated 8192-term random-variable sum through norm_num.
  have hc : -(704 / 5 : ℝ) ^ 2 / (2 * ∑ _ : Fin 8192, (1 / 4 : ℝ)) =
      -(121 / 25 : ℝ) := by
    rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin]
    norm_num
  simpa only [NNReal.coe_sum, NNReal.coe_div, NNReal.coe_one, NNReal.coe_ofNat, hc] using h

theorem tail_below_one_eightieth : Real.exp (-(121 / 25 : ℝ)) < 1 / 80 := by
  have ht := Real.sum_le_exp_of_nonneg (by norm_num : (0 : ℝ) ≤ 121 / 25) 6
  have hl : (80 : ℝ) < Real.exp (121 / 25) := by
    norm_num [Finset.sum_range_succ] at ht
    linarith
  rw [Real.exp_neg, inv_eq_one_div]
  exact one_div_lt_one_div_of_lt (by norm_num) hl

/- Y is the truth-oriented centered error: p-X for a true label and X-p
for a false label. Its independence and sub-Gaussian law must hold under the
current reached history. These are not inferred from deterministic seeds. -/
theorem positive_read_failure_bound (p : ℝ) (Y : Fin 8192 → Ω → ℝ)
    (hp : 63 / 128 + 1 / 40 ≤ p) (hi : iIndepFun Y μ)
    (hs : ∀ i, HasSubgaussianMGF (Y i) (1 / 4) μ) :
    μ.real {ω | meanDecision (p - (∑ i, Y i ω) / 8192) ≠ some true} < 1 / 80 := by
  have hm : {ω | meanDecision (p - (∑ i, Y i ω) / 8192) ≠ some true} ⊆
      {ω | (704 / 5 : ℝ) ≤ ∑ i, Y i ω} := by
    intro ω hω
    have h := (positive_failure _).mp hω
    dsimp only [Set.mem_setOf_eq]
    linarith
  exact lt_of_le_of_lt ((measureReal_mono hm).trans (finite_one_sided_tail μ Y hi hs))
    tail_below_one_eightieth

theorem negative_read_failure_bound (p : ℝ) (Y : Fin 8192 → Ω → ℝ)
    (hp : p ≤ 63 / 128 - 1 / 40) (hi : iIndepFun Y μ)
    (hs : ∀ i, HasSubgaussianMGF (Y i) (1 / 4) μ) :
    μ.real {ω | meanDecision (p + (∑ i, Y i ω) / 8192) ≠ some false} < 1 / 80 := by
  have hm : {ω | meanDecision (p + (∑ i, Y i ω) / 8192) ≠ some false} ⊆
      {ω | (704 / 5 : ℝ) ≤ ∑ i, Y i ω} := by
    intro ω hω
    have h := (negative_failure _).mp hω
    dsimp only [Set.mem_setOf_eq]
    linarith
  exact lt_of_le_of_lt ((measureReal_mono hm).trans (finite_one_sided_tail μ Y hi hs))
    tail_below_one_eightieth

def permission (prediction : Option Bool) (observed : Bool) : Prop :=
  ∃ p, prediction = some p ∧ p ≠ observed

theorem correct_gate_detects_change (old observed : Bool) :
    permission (some old) observed ↔ old ≠ observed := by simp [permission]

theorem abstention_denies (observed : Bool) : ¬ permission none observed := by
  simp [permission]

theorem guarded_other_cell
    (k : Foundation.Rung0.BoundedLocalAssociationLearning.State)
    (y : Bool) (w : Foundation.Rung0.BoundedLocalAssociationLearning.TrainingWords) :
    Foundation.Rung0.ExecutableAssociationKernel.guardedTrain k 0 false y w 1 = k 1 :=
  Foundation.Rung0.ExecutableAssociationKernel.other_preserved k 0 1 (by decide) false y w

/- Each event must mean error/abstention on the actual reached trajectory,
including failed tails. No independence between the eight events is needed. -/
theorem eight_step_failure_bound (failure : Fin 8 → Set Ω)
    (h : ∀ i, μ.real (failure i) ≤ 1 / 80) :
    μ.real (⋃ i, failure i) ≤ 1 / 10 := by
  calc
    μ.real (⋃ i, failure i) ≤ ∑ i, μ.real (failure i) := measureReal_iUnion_fintype_le failure
    _ ≤ ∑ _ : Fin 8, (1 / 80 : ℝ) := Finset.sum_le_sum (fun i _ => h i)
    _ = 1 / 10 := by norm_num

end RR01
