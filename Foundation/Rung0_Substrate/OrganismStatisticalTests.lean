/-
Rung 0 (substrate) — THE ORGANISM'S STATISTICAL TESTS: tail guarantees for the identity test, the coherence filter and
committed-memory sleep acceptance (nursery v0.12–v0.13).

WHAT IS PROVEN (kernel-checked; Mathlib + `EvidenceGatedScaling`):
1. IDENTITY TEST (V012e). Before a reopen, the failing presentations' mean match to the memory's own centroid is
   compared with a lower bound below the own mean.
   * `identity_test_false_block_le`: if the deviations below the true mean match are independent and sub-Gaussian
     with variance proxy σ², a GENUINE group (the memory's own stimulus) falls below μ − t with probability at most
     exp(−k t² / (2σ²)).
   * `identity_test_alpha`: with t = σ √(2 log(1/α) / k) that probability is ≤ α. The organism instead uses the
     normal quantile, t = z_α σ / √k, with z_0.01 ≈ 2.326 < √(2 log 100) ≈ 3.035. That is a normal approximation,
     LESS conservative than this distribution-free sub-Gaussian guarantee. (`sqrt_two_log_hundred_gt` certifies the
     constant.)
2. COHERENCE FILTER (V013d). A prototype counts toward familiarity only when its members agree at the same-stimulus
   boundary θ_join(n). For two members the leave-one-out match is their mutual overlap.
   * `chance_pair_coheres_le`: two UNRELATED random-phase observations (d independent mean-zero site terms in [−1, 1])
     reach real overlap θ with probability at most exp(−d θ² / 2) (Hoeffding, via `overlap_tail`).
   * `example_w1_chance_pair`: at W1's d = 16, θ = 1/2 this is exp(−2) < 0.14. A chance pair CAN pass. The filter
     reduces noise prototypes; it does not exclude them.
3. COMMITTED-MEMORY SLEEP ACCEPTANCE (V013a). A sleep is accepted iff the empirical accuracy on the committed
   memories' presentations does not fall.
   * `accept_implies_deviation` (deterministic): if the TRUE accuracy fell by at least 2δ but the sleep was
     accepted, one of the two empirical accuracies deviated by ≥ δ from its truth.
   * `degrading_sleep_accept_le`: a sleep that truly lowers protected accuracy by ≥ 2δ is accepted with probability
     at most the sum of the two one-sided deviation probabilities.
   * `mean_dev_le`: each such deviation of a mean of m independent [0,1] outcomes has probability at most
     exp(−2 m δ²) (Hoeffding).
   * `example_acceptance`: m = 96 protected presentations, δ = 3/20: each deviation term ≤ exp(−4.32) < 0.014.
     A sleep costing ≥ 0.3 of protected accuracy is accepted with probability < 0.03.

SCOPE (do not round up):
- Independence and the sub-Gaussian proxy are ASSUMPTIONS. The organism's presentations are independent draws given
  the organism's state, but the state changes between episodes, and σ² is estimated, not known.
- The organism estimates the own-mean μ by a leave-one-out mean of past own presentations (unbiased for a fresh
  presentation in the equicorrelated model: `PrototypeCentroidLaw`). Estimation error in μ and σ is not bounded here.
- The coherence bound is for the REAL part of the overlap (the organism uses the modulus) and is unconditional. The
  organism only absorbs a pair already matching at θ*, which this file does not condition on.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.EvidenceGatedScaling

namespace Foundation.Rung0.OrganismStatisticalTests

open MeasureTheory ProbabilityTheory

/-! ## 1. The identity test -/

/-- With independent deviations `D i = μ − X i` (below the true mean match), sub-Gaussian with proxy σ², a genuine
group of `k` presentations has its summed deviation reach `k t` with probability at most `exp(−k t² / (2σ²))`. -/
theorem identity_test_false_block_le {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {D : ℕ → Ω → ℝ} (hind : iIndepFun D P) {σ2 : NNReal} (hσ : 0 < (σ2 : ℝ))
    (hs : ∀ i, HasSubgaussianMGF (D i) σ2 P) (k : ℕ) (hk : 0 < k) {t : ℝ} (ht : 0 ≤ t) :
    P.real {ω | (k : ℝ) * t ≤ ∑ i ∈ Finset.range k, D i ω} ≤ Real.exp (-(k : ℝ) * t ^ 2 / (2 * σ2)) := by
  have hs' : ∀ i < k, HasSubgaussianMGF (D i) σ2 P := fun i _ => hs i
  have h := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun hind hs'
    (ε := (k : ℝ) * t) (mul_nonneg (Nat.cast_nonneg k) ht)
  refine h.trans (le_of_eq ?_)
  congr 1
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  field_simp

/-- With `t = σ √(2 log(1/α)/k)` the false-block probability is at most α. -/
theorem identity_test_alpha {σ2 α : ℝ} (hσ : 0 < σ2) (hα0 : 0 < α) (hα1 : α < 1) (k : ℕ) (hk : 0 < k) :
    Real.exp (-(k : ℝ) * (Real.sqrt (σ2 * (2 * Real.log (1 / α) / k))) ^ 2 / (2 * σ2)) = α := by
  have hk' : (0 : ℝ) < k := by exact_mod_cast hk
  have hL : 0 < Real.log (1 / α) := by
    rw [one_div, Real.log_inv]; linarith [Real.log_neg hα0 hα1]
  rw [Real.sq_sqrt (mul_nonneg hσ.le (div_nonneg (by linarith) hk'.le))]
  have e : -(k : ℝ) * (σ2 * (2 * Real.log (1 / α) / k)) / (2 * σ2) = Real.log α := by
    rw [one_div, Real.log_inv]; field_simp
  rw [e, Real.exp_log hα0]

/-- The organism's normal quantile z_0.01 ≈ 2.326 is below the sub-Gaussian factor √(2 log 100) > 3. -/
theorem sqrt_two_log_hundred_gt : (3 : ℝ) < Real.sqrt (2 * Real.log 100) := by
  have hlog : (9 : ℝ) / 2 < Real.log 100 := by
    rw [Real.lt_log_iff_exp_lt (by norm_num)]
    have he := Real.exp_one_lt_d9
    have he0 : 0 < Real.exp 1 := Real.exp_pos 1
    have hy0 : 0 < Real.exp (1 / 2) := Real.exp_pos _
    have hy : Real.exp (1 / 2) ^ 2 = Real.exp 1 := by rw [← Real.exp_nat_mul]; norm_num
    have hy1 : Real.exp (1 / 2) < 1.65 := by nlinarith
    have hsplit : Real.exp (9 / 2) = Real.exp 1 ^ 4 * Real.exp (1 / 2) := by
      rw [← Real.exp_nat_mul, ← Real.exp_add]; norm_num
    have h4 : Real.exp 1 ^ 4 < 2.7182818286 ^ 4 := pow_lt_pow_left₀ he he0.le (by norm_num)
    rw [hsplit]
    have hm : Real.exp 1 ^ 4 * Real.exp (1 / 2) < 2.7182818286 ^ 4 * 1.65 :=
      mul_lt_mul'' h4 hy1 (by positivity) hy0.le
    have hnum : (2.7182818286 : ℝ) ^ 4 * 1.65 < 100 := by norm_num
    linarith
  rw [Real.lt_sqrt (by norm_num)]
  linarith

/-! ## 2. The coherence filter -/

/-- Two unrelated random-phase observations reach real overlap `θ` (per site) with probability at most
`exp(−d θ² / 2)`. -/
theorem chance_pair_coheres_le {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {X : ℕ → Ω → ℝ} (hind : iIndepFun X P) (hm : ∀ i, AEMeasurable (X i) P)
    (hb : ∀ i, ∀ᵐ ω ∂P, X i ω ∈ Set.Icc (-1 : ℝ) 1) (hc : ∀ i, P[X i] = 0) (d : ℕ) {θ : ℝ} (hθ : 0 ≤ θ) :
    P.real {ω | (d : ℝ) * θ ≤ ∑ i ∈ Finset.range d, X i ω} ≤ Real.exp (-(d : ℝ) * θ ^ 2 / 2) :=
  Foundation.Rung0.EvidenceGatedScaling.overlap_tail hind hm hb hc d hθ

/-- At W1's d = 16 sites and the coherence boundary θ = 1/2, the chance-pair bound is exp(−2) < 0.14. -/
theorem example_w1_chance_pair : Real.exp (-((16 : ℕ) : ℝ) * (1 / 2 : ℝ) ^ 2 / 2) < 0.14 := by
  have e : -((16 : ℕ) : ℝ) * (1 / 2 : ℝ) ^ 2 / 2 = -2 := by norm_num
  rw [e]
  have he := Real.exp_one_gt_d9
  have hpos : 0 < (Real.exp 1)⁻¹ := inv_pos.mpr (Real.exp_pos 1)
  have h2 : Real.exp (-2) = (Real.exp 1)⁻¹ ^ 2 := by
    rw [← Real.exp_neg, ← Real.exp_nat_mul]; norm_num
  have hinv : (Real.exp 1)⁻¹ < 0.37 := by
    rw [inv_lt_comm₀ (Real.exp_pos 1) (by norm_num)]; norm_num; linarith
  rw [h2]
  nlinarith

/-! ## 3. Committed-memory sleep acceptance -/

/-- Deterministic core: if the true accuracy fell by at least `2δ` (`pa ≤ pb − 2δ`) but the empirical accuracies did
not fall (`p̂b ≤ p̂a`), one of them deviated from its truth by at least `δ`. -/
theorem accept_implies_deviation {pa pb pha phb δ : ℝ} (hdrop : pa ≤ pb - 2 * δ) (hacc : phb ≤ pha) :
    δ ≤ pha - pa ∨ δ ≤ pb - phb := by
  by_contra h
  rw [not_or, not_le, not_le] at h
  linarith [h.1, h.2]

/-- A sleep that truly lowers protected accuracy by at least `2δ` is accepted with probability at most the sum of the
two one-sided deviation probabilities. -/
theorem degrading_sleep_accept_le {Ω : Type*} [MeasurableSpace Ω] (P : Measure Ω) {pha phb : Ω → ℝ}
    {pa pb δ : ℝ} (hdrop : pa ≤ pb - 2 * δ) :
    P {ω | phb ω ≤ pha ω} ≤ P {ω | δ ≤ pha ω - pa} + P {ω | δ ≤ pb - phb ω} := by
  calc P {ω | phb ω ≤ pha ω} ≤ P ({ω | δ ≤ pha ω - pa} ∪ {ω | δ ≤ pb - phb ω}) := by
        apply measure_mono
        intro ω hω
        exact accept_implies_deviation hdrop hω
    _ ≤ _ := measure_union_le _ _

/-- Hoeffding for the empirical accuracy: a sum of `m` independent centered outcomes in an interval of length 1
reaches `m δ` with probability at most `exp(−2 m δ²)`. -/
theorem mean_dev_le {Ω : Type*} [MeasurableSpace Ω] {P : Measure Ω} [IsProbabilityMeasure P]
    {Y : ℕ → Ω → ℝ} (hind : iIndepFun Y P) (hm : ∀ i, AEMeasurable (Y i) P) {a : ℝ}
    (hb : ∀ i, ∀ᵐ ω ∂P, Y i ω ∈ Set.Icc a (a + 1)) (hc : ∀ i, P[Y i] = 0) (m : ℕ) (hm0 : 0 < m) {δ : ℝ}
    (hδ : 0 ≤ δ) :
    P.real {ω | (m : ℝ) * δ ≤ ∑ i ∈ Finset.range m, Y i ω} ≤ Real.exp (-2 * m * δ ^ 2) := by
  have hs : ∀ i < m, HasSubgaussianMGF (Y i) ((‖(a + 1) - a‖₊ / 2) ^ 2) P :=
    fun i _ => hasSubgaussianMGF_of_mem_Icc_of_integral_eq_zero (hm i) (hb i) (hc i)
  have h := HasSubgaussianMGF.measure_sum_range_ge_le_of_iIndepFun hind hs
    (ε := (m : ℝ) * δ) (mul_nonneg (Nat.cast_nonneg m) hδ)
  refine h.trans (le_of_eq ?_)
  congr 1
  have e : (((‖(a + 1) - a‖₊ / 2) ^ 2 : NNReal) : ℝ) = 1 / 4 := by
    simp; norm_num
  rw [e]
  have hm' : (0 : ℝ) < m := by exact_mod_cast hm0
  field_simp
  ring

/-- m = 96 protected presentations, δ = 3/20: each deviation term is at most exp(−4.32) < 0.014. -/
theorem example_acceptance : Real.exp (-2 * ((96 : ℕ) : ℝ) * (3 / 20 : ℝ) ^ 2) < 0.014 := by
  have e : -2 * ((96 : ℕ) : ℝ) * (3 / 20 : ℝ) ^ 2 = -4 + -(32 / 100) := by norm_num
  rw [e, Real.exp_add]
  have he := Real.exp_one_gt_d9
  have hpos : 0 < (Real.exp 1)⁻¹ := inv_pos.mpr (Real.exp_pos 1)
  have h2 : Real.exp (-4) = (Real.exp 1)⁻¹ ^ 4 := by
    rw [← Real.exp_neg, ← Real.exp_nat_mul]; norm_num
  have hinv : (Real.exp 1)⁻¹ < 0.368 := by
    rw [inv_lt_comm₀ (Real.exp_pos 1) (by norm_num)]; norm_num; linarith
  have h4 : Real.exp (-4) < 0.0184 := by
    rw [h2]
    have := pow_lt_pow_left₀ hinv hpos.le (by norm_num : (4 : ℕ) ≠ 0)
    have hn : (0.368 : ℝ) ^ 4 < 0.0184 := by norm_num
    linarith
  have h032 : Real.exp (-(32 / 100 : ℝ)) < 0.73 := by
    have hq := Real.quadratic_le_exp_of_nonneg (show (0 : ℝ) ≤ 32 / 100 by norm_num)
    rw [Real.exp_neg, inv_lt_comm₀ (Real.exp_pos _) (by norm_num)]
    norm_num at hq ⊢; linarith
  have hm := mul_lt_mul'' h4 h032 (Real.exp_pos _).le (Real.exp_pos _).le
  have hn : (0.0184 : ℝ) * 0.73 < 0.014 := by norm_num
  linarith


/-! ## Registered nodes (rooting program 2026-10-14) -/

open Foundation.Meta in
section RegisteredNodes

def node_identity_test_false_block_le : Foundation.Meta.NodeMeta :=
  { decl := ``identity_test_false_block_le, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: independent sub-Gaussian match deviations with KNOWN proxy σ² (the organism estimates σ and uses the normal quantile z_α < √(2 log(1/α)))"],
    title := "Identity test: a genuine group falls below μ − t with probability ≤ exp(−k t²/(2σ²))",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_identity_test_alpha : Foundation.Meta.NodeMeta :=
  { decl := ``identity_test_alpha, rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "With t = σ√(2 log(1/α)/k) the sub-Gaussian false-block bound equals α",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_chance_pair_coheres_le : Foundation.Meta.NodeMeta :=
  { decl := ``chance_pair_coheres_le, rung := 0, kind := .proven, root := .controller,
    imports := ["MODEL: independent uniform random phases; REAL part (the organism uses the modulus); unconditional"],
    title := "Coherence filter: an unrelated chance pair reaches overlap θ with probability ≤ exp(−dθ²/2) (W1: ≤ 0.14; the filter does not exclude chance pairs)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_degrading_sleep_accept_le : Foundation.Meta.NodeMeta :=
  { decl := ``degrading_sleep_accept_le, rung := 0, kind := .proven, root := .controller,
    imports := [],
    title := "Committed-memory acceptance: a sleep that truly costs ≥ 2δ protected accuracy is accepted with probability ≤ the sum of the two deviation probabilities",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

def node_mean_dev_le : Foundation.Meta.NodeMeta :=
  { decl := ``mean_dev_le, rung := 0, kind := .proven, root := .mathematics,
    imports := ["MODEL: m independent validation outcomes"],
    title := "Hoeffding for an empirical accuracy: P(deviation ≥ δ) ≤ exp(−2 m δ²)",
    paper := "nursery Lean bridges; Lean↔sim audit 2026-10-14" }

end RegisteredNodes

end Foundation.Rung0.OrganismStatisticalTests
