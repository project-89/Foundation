/-
A weighted collection of subcontacts can share one living coupling or
relax separately under the Module 99 edge potential. A lower energy in the
second model is automatic. The ordering of different geometries is open.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing

set_option autoImplicit false
noncomputable section
namespace ContactResolution
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds

variable {ι : Type*} [Fintype ι]

/-- Splitting a weight with a common coupling is exactly averaging the
alignments first. This also holds at any fixed control value, including zero. -/
theorem pooled (w c : ι → ℝ) (r K : ℝ) (hw : ∑ i, w i = 1) :
    ∑ i, w i * edgeClrPotential r (c i) K =
      edgeClrPotential r (∑ i, w i * c i) K := by
  simp only [edgeClrPotential, mul_sub, ← mul_assoc, Finset.sum_sub_distrib,
    ← Finset.sum_mul, hw, one_mul]

/-- The existing subcritical and positive-equilibrium theorems supply strict
optimality on the nonnegative half line. -/
theorem optimum {r c k : ℝ} (hr : 0 < r) (hc : 0 ≤ c)
    (hk : (c * r ≤ 4 ∧ k = 0) ∨
      (0 < c ∧ 0 < k ∧ alignedCliffordCLR_U1 1 r c k = 0))
    (K : ℝ) (hK : 0 ≤ K) (hne : K ≠ k) :
    edgeClrPotential r c k < edgeClrPotential r c K := by
  rcases hk with ⟨h, rfl⟩ | ⟨hp, hpos, heq⟩
  · exact edgeClrPotential_unique_min_subcrit hr hc h (lt_of_le_of_ne hK (Ne.symm hne))
  · exact (edgeClrPotential_unique_min_supercrit one_pos hr hp hpos heq).1 K hK hne

/-- Sharing a coupling cannot lower the sum of independently minimized
energies. Strictness is witnessed by a positive-weight disagreement. -/
theorem resolution (w c k : ι → ℝ) (r K : ℝ) (hr : 0 < r) (hK : 0 ≤ K)
    (hw : ∑ i, w i = 1) (hn : ∀ i, 0 ≤ w i) (hc : ∀ i, 0 ≤ c i)
    (hk : ∀ i, (c i * r ≤ 4 ∧ k i = 0) ∨
      (0 < c i ∧ 0 < k i ∧ alignedCliffordCLR_U1 1 r (c i) (k i) = 0)) :
    (∑ i, w i * edgeClrPotential r (c i) (k i) ≤
        edgeClrPotential r (∑ i, w i * c i) K) ∧
    ((∃ i, 0 < w i ∧ K ≠ k i) →
      ∑ i, w i * edgeClrPotential r (c i) (k i) <
        edgeClrPotential r (∑ i, w i * c i) K) := by
  rw [← pooled w c r K hw]
  have hle (i : ι) (_ : i ∈ Finset.univ) :
      w i * edgeClrPotential r (c i) (k i) ≤ w i * edgeClrPotential r (c i) K := by
    by_cases e : K = k i
    · rw [e]
    · exact mul_le_mul_of_nonneg_left (optimum hr (hc i) (hk i) K hK e).le (hn i)
  refine ⟨Finset.sum_le_sum hle, ?_⟩
  rintro ⟨i, hi, hne⟩
  exact Finset.sum_lt_sum hle ⟨i, Finset.mem_univ i,
    mul_lt_mul_of_pos_left (optimum hr (hc i) (hk i) K hK hne) hi⟩

#print axioms pooled
#print axioms optimum
#print axioms resolution
end ContactResolution
