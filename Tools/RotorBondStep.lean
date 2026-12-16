/-
One explicit scalar bond update for the discrete rotor model.
An alignment is held fixed during this substep only. The result concerns
the exact real-valued step, without clipping or a positive floor.
-/
import Foundation.Rung3_Biology.LivingPeptideCliffordRotorsAndKineticAnnealing
import Foundation.Rung0_Substrate.ProjectedAscent

set_option autoImplicit false
noncomputable section
namespace RotorBondStep

open Foundation.Bessel (I0 I0_pos I1_pos R0 R0_strictMonoOn hasDerivAt_log_I0)
open Foundation.Rung0 (clrDrift R0_lt_one)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1_eq_R0)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung3.LivingPeptideCliffordRotorsAndKineticAnnealing (edgeClrPotential)

/-- Unit step, unit learning rate, coordination six. -/
def step (c K : ℝ) : ℝ := K + alignedCliffordCLR_U1 1 6 c K

/-- The alignment-dependent Clifford update uses the scalar Bessel response
of the Mother Primitive and coincides with the Rung 0 bulk drift. -/
theorem step_eq (c K : ℝ) :
    step c K = K + clrDrift 1 6 c K ∧ step c K = K + c * R0 K - K / 3 := by
  unfold step alignedCliffordCLR_U1 clrDrift
  rw [R_U1_eq_R0]
  exact ⟨rfl, by ring⟩

/-- Every allowed alignment leaves the positive interval invariant. -/
theorem step_mem {c K : ℝ} (hc : c ∈ Set.Icc (0 : ℝ) 1) (hK : K ∈ Set.Ioc (0 : ℝ) 3) :
    step c K ∈ Set.Ioc (0 : ℝ) 3 := by
  have hR : 0 < R0 K := div_pos (I1_pos K hK.1) (I0_pos K)
  have upper : c * R0 K ≤ 1 := mul_le_one₀ hc.2 hR.le (R0_lt_one K).le
  rw [(step_eq c K).2]
  exact ⟨by linarith only [hK.1, mul_nonneg hc.1 hR.le], by linarith only [hK.2, upper]⟩

private theorem log_bounds {a b : ℝ} (ha : 0 ≤ a) (hab : a < b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) ∧
    Real.log (I0 b) - Real.log (I0 a) ≤ R0 b * (b - a) := by
  obtain ⟨x, hx, he⟩ := exists_hasDerivAt_eq_slope (fun k => Real.log (I0 k)) R0 hab
    (fun k _ => (hasDerivAt_log_I0 k).continuousAt.continuousWithinAt)
    (fun k _ => hasDerivAt_log_I0 k)
  have hx0 := ha.trans hx.1.le
  rw [← (eq_div_iff (sub_ne_zero.mpr hab.ne')).mp he]
  exact ⟨mul_le_mul_of_nonneg_right (R0_strictMonoOn ha hx0 hx.1).le (sub_nonneg.mpr hab.le),
    mul_le_mul_of_nonneg_right (R0_strictMonoOn hx0 (ha.trans hab.le) hx.2).le
      (sub_nonneg.mpr hab.le)⟩

/-- Tangent support holds for both directions of the update. -/
theorem log_support {a b : ℝ} (ha : 0 ≤ a) (hb : 0 ≤ b) :
    R0 a * (b - a) ≤ Real.log (I0 b) - Real.log (I0 a) := by
  rcases lt_trichotomy a b with h | h | h
  · exact (log_bounds ha h).1
  · simp [h]
  · linarith only [(log_bounds hb h).2]

/-- At fixed geometry a nonzero update strictly lowers the Module 99 potential. -/
theorem descent {c K : ℝ} (hc : c ∈ Set.Icc (0 : ℝ) 1) (hK : K ∈ Set.Ioc (0 : ℝ) 3) :
    edgeClrPotential 6 c (step c K) + 5 / 6 * (step c K - K)^2 ≤ edgeClrPotential 6 c K := by
  have h := mul_le_mul_of_nonneg_left (log_support hK.1.le (step_mem hc hK).1.le) hc.1
  unfold edgeClrPotential
  rw [(step_eq c K).2] at h ⊢
  linear_combination h

/-- All bonds can advance simultaneously with their own current alignments
and nonnegative weights. An unchanged geometry cost cancels. -/
theorem weighted_descent {ι : Type*} [Fintype ι] (w c K : ι → ℝ)
    (hw : ∀ i, 0 ≤ w i) (hc : ∀ i, c i ∈ Set.Icc (0 : ℝ) 1)
    (hK : ∀ i, K i ∈ Set.Ioc (0 : ℝ) 3) :
    (∑ i, w i * edgeClrPotential 6 (c i) (step (c i) (K i))) +
      5 / 6 * (∑ i, w i * (step (c i) (K i) - K i)^2) ≤
      ∑ i, w i * edgeClrPotential 6 (c i) (K i) := by
  rw [Finset.mul_sum, ← Finset.sum_add_distrib]
  refine Finset.sum_le_sum fun i _ => ?_
  rw [mul_left_comm (5 / 6 : ℝ) (w i), ← mul_add]
  exact mul_le_mul_of_nonneg_left (descent (hc i) (hK i)) (hw i)

#print axioms step_eq
#print axioms step_mem
#print axioms log_support
#print axioms descent
#print axioms weighted_descent
end RotorBondStep
