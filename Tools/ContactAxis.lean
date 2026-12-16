/-
Best projection of the quadratic angular signal onto one prescribed axis.
The Euclidean space here may be the space of traceless symmetric tensors
with Frobenius inner product. No hypothesis about a molecular force.
-/
import Mathlib

set_option autoImplicit false
noncomputable section
namespace ContactAxis

open scoped RealInnerProductSpace
variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Decompose the error into the part no scalar coefficient can repair and
the cost of choosing the wrong strength along the prescribed direction. -/
theorem decompose (T D : E) (a : ℝ) (h : ‖D‖ ^ 2 = 2 / 3) :
    ‖T - a • D‖ ^ 2 =
      (‖T‖ ^ 2 - (3 / 2) * ⟪T, D⟫ ^ 2) +
      (2 / 3) * (a - (3 / 2) * ⟪T, D⟫) ^ 2 := by
  rw [norm_sub_sq_real, real_inner_smul_right, norm_smul, mul_pow,
      Real.norm_eq_abs, sq_abs, h]
  ring

theorem optimal (T D : E) (a : ℝ) (h : ‖D‖ ^ 2 = 2 / 3) :
    ‖T - ((3 / 2 : ℝ) * ⟪T, D⟫) • D‖ ^ 2 ≤ ‖T - a • D‖ ^ 2 := by
  rw [decompose T D _ h, decompose T D a h, sub_self]
  simp only [zero_pow (by decide : 2 ≠ 0), mul_zero, add_zero]
  exact le_add_of_nonneg_right (by positivity)

#print axioms decompose
#print axioms optimal
end ContactAxis
