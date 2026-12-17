/-
Exploratory algebra for the pre-opening response. The two windows share
constant speed and resistance. Their forcing and load integrals must be
available or bounded independently. This does not certify interpolation,
phase unwrapping, integration accuracy or prediction of terminal outcomes.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace ResistanceReadout

/-- Each orientation receives the same centering and radial terms. -/
def rate (x s r₂ h center : ℝ) :=
  (1 - 2.4 * r₂) * x + 1.4 * (2 * x^2 - r₂) + 0.60 * (1 - h) * s - center

/-- The gap is driven only by the instantaneous input difference, with a
state-dependent multiplier on its own past. This is a continuous rate identity. -/
theorem gap (x y z s t r₂ h center : ℝ) (plane : x + y + z = 0) :
    rate x s r₂ h center - rate y t r₂ h center =
      (1 - 2.4 * r₂ - 2.8 * z) * (x - y) + 0.60 * (1 - h) * (s - t) := by
  have hz : z = -(x + y) := by linarith
  rw [hz]
  unfold rate
  ring

variable {a b c d x y v p : ℝ}

/-- Integrating the response law gives x = v(a − p b) and y = v(c − p d).
The resistance comes from a ratio in which the common speed cancels. -/
theorem recover (hx : x = v * (a - p * b)) (hy : y = v * (c - p * d))
    (hv : v ≠ 0) (hd : a * d - b * c ≠ 0) :
    (d * x - b * y) / (a * d - b * c) = v ∧
    (c * x - a * y) / (d * x - b * y) = p := by
  have den : d * x - b * y = v * (a * d - b * c) := by rw [hx, hy]; ring
  rw [den]
  constructor
  · exact (div_eq_iff hd).mpr rfl
  · apply (div_eq_iff (mul_ne_zero hv hd)).mpr
    rw [hx, hy]
    ring

/-- A bound on the two integrated law residuals controls error even when
the window coefficients themselves are approximate. Denominator is observed.
The caller must justify the residuals and an upper bound on resistance. -/
theorem resistance_error {e f P : ℝ}
    (hx : |x - v * (a - p * b)| ≤ e) (hy : |y - v * (c - p * d)| ≤ f)
    (hp : |p| ≤ P) (hd : d * x - b * y ≠ 0) :
    |(c * x - a * y) / (d * x - b * y) - p| ≤
      ((|c| + P * |d|) * e + (|a| + P * |b|) * f) / |d * x - b * y| := by
  have bound (u w : ℝ) : |u - p * w| ≤ |u| + P * |w| := by
    refine (abs_sub _ _).trans ?_
    rw [abs_mul]
    exact add_le_add le_rfl (mul_le_mul_of_nonneg_right hp (abs_nonneg w))
  have iden : c * x - a * y - p * (d * x - b * y) =
      (c - p * d) * (x - v * (a - p * b)) - (a - p * b) * (y - v * (c - p * d)) := by ring
  rw [div_sub' hd, mul_comm (d * x - b * y) p, abs_div, iden]
  apply div_le_div_of_nonneg_right _ (abs_nonneg _)
  refine (abs_sub _ _).trans ?_
  rw [abs_mul, abs_mul (a - p * b)]
  exact add_le_add
    (mul_le_mul (bound c d) hx (abs_nonneg _) ((abs_nonneg _).trans (bound c d)))
    (mul_le_mul (bound a b) hy (abs_nonneg _) ((abs_nonneg _).trans (bound a b)))

end ResistanceReadout

#print axioms ResistanceReadout.gap
#print axioms ResistanceReadout.recover
#print axioms ResistanceReadout.resistance_error
