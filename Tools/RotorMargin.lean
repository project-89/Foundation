/-
Sufficient margin for retaining a discrete angle throughout a box of
possible future log-Bessel values. The change in the geometric cost
includes steric repulsion. d is the signed change in weighted alignment.
-/
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith

set_option autoImplicit false
namespace RotorMargin

variable {J : Type*} [Fintype J]

theorem endpoint {a b x d : ℝ} (h : min a b ≤ x ∧ x ≤ max a b) :
    d * x ≤ max (d * a) (d * b) := by
  rcases le_total a b with e | e
  · rw [min_eq_left e, max_eq_right e] at h
    rcases le_total 0 d with hd | hd
    · exact (mul_le_mul_of_nonneg_left h.2 hd).trans (le_max_right _ _)
    · exact (mul_le_mul_of_nonpos_left h.1 hd).trans (le_max_left _ _)
  · rw [min_eq_right e, max_eq_left e] at h
    rcases le_total 0 d with hd | hd
    · exact (mul_le_mul_of_nonneg_left h.2 hd).trans (le_max_left _ _)
    · exact (mul_le_mul_of_nonpos_left h.1 hd).trans (le_max_right _ _)

/-- If every term moves within its own interval, a worst-case margin
rules out a strict improving turn by more than ε throughout the box. -/
theorem no_turn (a b x d : J → ℝ) (G ε : ℝ)
    (box : ∀ j, min (a j) (b j) ≤ x j ∧ x j ≤ max (a j) (b j))
    (safe : -ε ≤ G - ∑ j, max (d j * a j) (d j * b j)) :
    ¬ G - ∑ j, d j * x j < -ε := by
  have le : ∑ j, d j * x j ≤ ∑ j, max (d j * a j) (d j * b j) :=
    Finset.sum_le_sum fun j _ => endpoint (box j)
  linarith

#print axioms endpoint
#print axioms no_turn
end RotorMargin
