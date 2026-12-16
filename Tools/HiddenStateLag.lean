/-
A finite-step relaxation model. The target can depend on a changing visible state.
These identities assume the specified ordering of the update. They do not derive a
transition rate or an equilibrium assumption from the microscopic oscillator law.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

set_option autoImplicit false
namespace HiddenStateLag

variable {p q p' : ℕ → ℝ} {ρ δ : ℝ} {n : ℕ}

/-- A fraction ρ of the previous occupancy is retained when the new target arrives.
Only the finite prefix through n matters. -/
def Tracks (ρ : ℝ) (p q : ℕ → ℝ) (n : ℕ) : Prop :=
  ∀ j < n, p (j + 1) = ρ * p j + (1 - ρ) * q (j + 1)

private theorem shorter_prefix (h : Tracks ρ p q (n + 1)) : Tracks ρ p q n :=
  fun j hj => h j (Nat.lt_succ_of_lt hj)

/-- Eliminating the occupancy leaves an exact sum of the targets already encountered. -/
theorem weighted_history (h : Tracks ρ p q n) :
    p n = ρ ^ n * p 0 + (1 - ρ) *
      ∑ i ∈ Finset.range n, ρ ^ (n - (i + 1)) * q (i + 1) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have shifted : (∑ i ∈ Finset.range n, ρ ^ (n + 1 - (i + 1)) * q (i + 1)) =
        ρ * ∑ i ∈ Finset.range n, ρ ^ (n - (i + 1)) * q (i + 1) := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl ?_
      intro i hi
      rw [Nat.succ_sub (Nat.succ_le_of_lt (Finset.mem_range.mp hi)), pow_succ]
      ring
    rw [h n (Nat.lt_succ_self _), ih (shorter_prefix h), Finset.sum_range_succ, shifted,
      Nat.sub_self, pow_zero, one_mul, pow_succ]
    ring

/-- This cancellation requires a common target history. Different self-consistent
visible trajectories need not generate the same targets. -/
theorem same_targets (h : Tracks ρ p q n) (h' : Tracks ρ p' q n) :
    p n - p' n = ρ ^ n * (p 0 - p' 0) := by
  rw [weighted_history h, weighted_history h']
  ring

/-- A geometric transient plus a term for motion of the target. The drift bound
only has to hold along the trajectory, through the time of the observation. -/
theorem lag_bound (h : Tracks ρ p q n) (hρ : 0 ≤ ρ) (h₁ : ρ < 1)
    (drift : ∀ j < n, |q (j + 1) - q j| ≤ δ) :
    |p n - q n| ≤ ρ ^ n * |p 0 - q 0| + ρ * δ * (1 - ρ ^ n) / (1 - ρ) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prev := ih (shorter_prefix h) (fun j hj => drift j (Nat.lt_succ_of_lt hj))
    have step := drift n (Nat.lt_succ_self _)
    have ne : 1 - ρ ≠ 0 := (sub_pos.mpr h₁).ne'
    calc
      |p (n + 1) - q (n + 1)| = ρ * |p n - q (n + 1)| := by
        rw [h n (Nat.lt_succ_self _), show ρ * p n + (1 - ρ) * q (n + 1) - q (n + 1) =
          ρ * (p n - q (n + 1)) by ring, abs_mul, abs_of_nonneg hρ]
      _ ≤ ρ * (|p n - q n| + |q n - q (n + 1)|) :=
        mul_le_mul_of_nonneg_left (abs_sub_le _ _ _) hρ
      _ ≤ ρ * (ρ ^ n * |p 0 - q 0| + ρ * δ * (1 - ρ ^ n) / (1 - ρ) + δ) := by
        rw [abs_sub_comm (q n)]
        exact mul_le_mul_of_nonneg_left (add_le_add prev step) hρ
      _ = _ := by
        rw [pow_succ]
        field_simp
        ring

/-- Evaluate both responses at the same visible state. The intercept and slope
may be chosen at that state. This controls instantaneous error, not path error. -/
theorem affine_response_bound (h : Tracks ρ p q n) (hρ : 0 ≤ ρ) (h₁ : ρ < 1)
    (drift : ∀ j < n, |q (j + 1) - q j| ≤ δ) (a b : ℝ) :
    |(a + b * p n) - (a + b * q n)| ≤
      |b| * (ρ ^ n * |p 0 - q 0| + ρ * δ * (1 - ρ ^ n) / (1 - ρ)) := by
  rw [add_sub_add_left_eq_sub, ← mul_sub, abs_mul]
  exact mul_le_mul_of_nonneg_left (lag_bound h hρ h₁ drift) (abs_nonneg b)

#print axioms weighted_history
#print axioms same_targets
#print axioms lag_bound
#print axioms affine_response_bound
end HiddenStateLag
