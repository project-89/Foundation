/-
CB-003N post-lock diagnostic. Center the no-kick coordinates within each
start at updates four (x) and eight (y). Each start/release pair has
weight 1 / (32 * 3) for the average of the within-start sample variances.
The identities hold for any scalar a, including an estimated secant.
The residual can contain feedback and model errors as well as noise.
-/
import Mathlib.Algebra.Order.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring

namespace CoherenceBridge.CorridorResidual
open Finset
noncomputable section

variable {ι : Type*} (s : Finset ι) (w x y : ι → ℝ) (a : ℝ)

def moment (z : ι → ℝ) := ∑ i ∈ s, w i * (z i)^2
def residual (i : ι) := y i - a * x i
def cross := ∑ i ∈ s, w i * x i * residual x y a i

/-- Q₈ − (1 + a²) Q₄ = (W − Q₄) + 2 a C. The two terms can cancel. -/
theorem departure :
    moment s w y - (1 + a^2) * moment s w x =
      (moment s w (residual x y a) - moment s w x) + 2*a * cross s w x y a := by
  unfold moment cross residual
  simp only [mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
  apply sum_congr rfl
  intro i _
  ring

/-- C² ≤ Q₄ W. Equality is attainable when the residual is proportional to x. -/
theorem cross_bound (hw : ∀ i ∈ s, 0 ≤ w i) :
    (cross s w x y a)^2 ≤ moment s w x * moment s w (residual x y a) := by
  unfold cross moment
  apply sum_sq_le_sum_mul_sum_of_sq_le_mul
  · exact fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  · exact fun i hi => mul_nonneg (hw i hi) (sq_nonneg _)
  · intro i _
    apply le_of_eq
    ring

/-- Equal residual variance and zero cross moment suffice for exact propagation.
Independence in a population need not give either sample equality. -/
theorem propagate (hW : moment s w (residual x y a) = moment s w x)
    (hC : cross s w x y a = 0) :
    moment s w y = (1 + a^2) * moment s w x := by
  apply sub_eq_zero.mp
  rw [departure, hW, hC, sub_self, mul_zero, add_zero]

#print axioms departure
#print axioms cross_bound
#print axioms propagate

end
end CoherenceBridge.CorridorResidual
