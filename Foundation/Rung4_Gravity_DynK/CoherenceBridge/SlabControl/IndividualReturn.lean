/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.IndividualReturn`
- Milestone: `CB-003J` (Mean return vs individual paired wall escape bounds)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/IndividualReturn.lean`, sha256 `337bab62ddd595ca8860c5790bfbfefa671dcd6b9912ffe88cf6dbadbb33f271`)
- Declarations: `4` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003J. Finite-sample return to a prescribed center.

Each index labels one intact record at the comparison time. Values are
signed errors relative to the prescribed center, so a hit requires |e| < h.
A lost path has no endpoint error and must be counted as a failure separately.
The statements use no sampling law or independence assumption.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.IndividualReturn
open Finset
noncomputable section

variable {ι : Type*} {s : Finset ι} {e : ι → ℝ} {μ h : ℝ}

/-- μ is the signed mean error, expressed without dividing by the count.
Dividing both sides by a positive count gives mean square error as squared
bias plus the empirical variance with the population denominator. -/
theorem bias_spread (hμ : ∑ i ∈ s, e i = (s.card : ℝ) * μ) :
    ∑ i ∈ s, (e i)^2 = (s.card : ℝ) * μ^2 + ∑ i ∈ s, (e i - μ)^2 := by
  have hz : ∑ i ∈ s, (e i - μ) = 0 := by
    rw [sum_sub_distrib, sum_const, nsmul_eq_mul, hμ, sub_self]
  calc
    _ = ∑ i ∈ s, (μ^2 + (e i - μ)^2 + 2 * μ * (e i - μ)) := by
      apply sum_congr rfl
      intro i _
      ring
    _ = _ := by
      rw [sum_add_distrib, sum_add_distrib, sum_const, nsmul_eq_mul,
          ← mul_sum, hz, mul_zero, add_zero]

/-- At least h² of the squared-error total is spent on every miss,
including errors exactly on the boundary of the open interval. -/
theorem miss_bound (s : Finset ι) (e : ι → ℝ) (hh : 0 < h) :
    ((s.filter fun i => h ≤ |e i|).card : ℝ) * h^2 ≤ ∑ i ∈ s, (e i)^2 := by
  calc
    _ = ∑ _i ∈ s.filter (fun i => h ≤ |e i|), h^2 := by rw [sum_const, nsmul_eq_mul]
    _ ≤ ∑ i ∈ s.filter (fun i => h ≤ |e i|), (e i)^2 := by
      apply sum_le_sum
      intro i hi
      have he := (mem_filter.mp hi).2
      rw [← sq_abs (e i)]
      exact pow_le_pow_left₀ hh.le he 2
    _ ≤ _ := sum_le_sum_of_subset_of_nonneg (filter_subset _ _) (fun i _ _ => sq_nonneg (e i))

/-- Each matched trial is counted only once even if both pushed copies
fail. The same bound applies to the two individual outer walls of a copy. -/
theorem pair_miss_bound (s : Finset ι) (p m : ι → ℝ) (hh : 0 < h) :
    ((s.filter fun i => h ≤ max |p i| |m i|).card : ℝ) * h^2 ≤
      ∑ i ∈ s, ((p i)^2 + (m i)^2) := by
  have hmax : ∀ i, abs (max |p i| |m i|) = max |p i| |m i| :=
    fun i => abs_of_nonneg (le_max_of_le_left (abs_nonneg (p i)))
  have hm := miss_bound s (fun i => max |p i| |m i|) hh
  simp only [hmax] at hm
  apply hm.trans
  apply sum_le_sum
  intro i _
  rcases le_total |p i| |m i| with he | he
  · rw [max_eq_right he, sq_abs]
    exact le_add_of_nonneg_left (sq_nonneg _)
  · rw [max_eq_left he, sq_abs]
    exact le_add_of_nonneg_right (sq_nonneg _)

/-- Opposite errors can average to zero even when both miss strictly. -/
theorem canceling_misses (hh : 0 < h) :
    ∃ a b : ℝ, (a+b)/2 = 0 ∧ h < |a| ∧ h < |b| := by
  refine ⟨2*h, -(2*h), ?_, ?_, ?_⟩
  · ring
  · exact lt_of_lt_of_le (by linarith) (le_abs_self _)
  · rw [abs_neg]
    exact lt_of_lt_of_le (by linarith) (le_abs_self _)

#print axioms bias_spread
#print axioms miss_bound
#print axioms pair_miss_bound
#print axioms canceling_misses

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_canceling_misses : NodeMeta :=
  { decl := ``canceling_misses,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: finite-sample paired releases; SCOPE: CB-003J reliability bound", "PROVENANCE: lock-introduced (CB-003J, sha256=337bab62ddd595ca)"],
    title := "CB-003J [lock-introduced] — Mean return can mask paired individual wall escapes",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/IndividualReturn.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.IndividualReturn
