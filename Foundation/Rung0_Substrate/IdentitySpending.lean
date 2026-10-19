/-
Rung 0 (controller statistics) — A FAMILY-WISE IDENTITY BUDGET PER REGISTER: RUN-INDEXED SPENDING BY THE BASEL IDENTITY.

The identity decision tests a register's failure runs with a per-run schedule whose levels sum to α = 0.05 (looks at
failures 3, 4, 5 at 0.002 and 6 at 0.044; `PermutationTest.organism_split_schedule_le`). A near-copy can make one
register face many runs (v15/DESIGN.md 9.14: 11–27 identity tests per world), so per-run control lets a false 'changed'
(an overwrite of the original) compound across runs. Spending run r at the schedule's levels times (6/π²)/r² keeps the
whole family within the budget, because the multipliers sum to exactly 1 (Basel: Σ 1/r² = π²/6).

WHAT IS PROVEN (Mathlib):
* `runWeight_hasSum`: Σ_{r ≥ 1} (6/π²)/r² = 1 (the r = 0 term is 0).
* `runBudget_hasSum`: with per-run budget α·(6/π²)/r², the budgets over all runs sum to α.
* `runBudget_le`: each run's budget is at most the per-run schedule's α (so no run spends more than before).
* `familywise_le`: if run r's false-'changed' probability is at most its budget (each run's looks controlled at their
  scaled levels), the sum over every run is at most α: the register's family-wise risk stays within the schedule.

Used by `v15/combined_arms.RunSpendingMixin` (d200).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.IdentitySpending

open Foundation.Meta Real

/-- The weight of run r: (6/π²)/r² (0 at r = 0). -/
noncomputable def runWeight (r : ℕ) : ℝ := 6 / π ^ 2 * (1 / (r : ℝ) ^ 2)

/-- **THE RUN WEIGHTS SUM TO ONE** (Basel). -/
theorem runWeight_hasSum : HasSum runWeight 1 := by
  have h := hasSum_zeta_two.mul_left (6 / π ^ 2)
  have hpi : π ^ 2 ≠ 0 := by positivity
  have h1 : 6 / π ^ 2 * (π ^ 2 / 6) = 1 := by field_simp
  rw [h1] at h
  exact h

/-- Run r's budget: α · (6/π²)/r². -/
noncomputable def runBudget (α : ℝ) (r : ℕ) : ℝ := α * runWeight r

/-- **THE BUDGETS OVER ALL RUNS SUM TO α.** -/
theorem runBudget_hasSum (α : ℝ) : HasSum (runBudget α) α := by
  have h := runWeight_hasSum.mul_left α
  rw [mul_one] at h
  exact h

/-- Each run's weight is at most 6/π² < 1, so no run spends more than the per-run schedule. -/
theorem runWeight_le_one (r : ℕ) : runWeight r ≤ 1 := by
  unfold runWeight
  have hpi : 9 < π ^ 2 := by nlinarith [Real.pi_gt_three]
  have h6 : 6 / π ^ 2 ≤ 1 := by rw [div_le_one (by positivity)]; linarith
  have hr : 1 / (r : ℝ) ^ 2 ≤ 1 := by
    rcases Nat.eq_zero_or_pos r with h | h
    · subst h; simp
    · have : (1 : ℝ) ≤ (r : ℝ) ^ 2 := by
        have : (1 : ℝ) ≤ r := by exact_mod_cast h
        nlinarith
      exact div_le_one_of_le₀ this (by positivity)
  calc 6 / π ^ 2 * (1 / (r : ℝ) ^ 2) ≤ 1 * 1 := by
        apply mul_le_mul h6 hr (by positivity) (by norm_num)
    _ = 1 := by norm_num

theorem runBudget_le {α : ℝ} (hα : 0 ≤ α) (r : ℕ) : runBudget α r ≤ α := by
  unfold runBudget
  have := runWeight_le_one r
  nlinarith [show 0 ≤ runWeight r from by unfold runWeight; positivity]

/-- **THE FAMILY-WISE BOUND.** If run r's false-'changed' probability `p r` is at most its budget and the `p r` are
summable, their sum is at most α: the register's total risk over all its runs stays within the schedule's α. -/
theorem familywise_le {α : ℝ} (p : ℕ → ℝ) (hp : ∀ r, p r ≤ runBudget α r) (hs : Summable p) :
    ∑' r, p r ≤ α := by
  have := hs.tsum_le_tsum hp (runBudget_hasSum α).summable
  rwa [(runBudget_hasSum α).tsum_eq] at this

/-! ## Registered nodes -/

def node_runWeight_hasSum : NodeMeta :=
  { decl := ``runWeight_hasSum, rung := 0, kind := .proven, root := .mathematics,
    title := "The run weights (6/pi^2)/r^2 sum to one (Basel)",
    paper := "IdentitySpending.lean; v15/combined_arms.py RunSpendingMixin (d200)" }

def node_runBudget_hasSum : NodeMeta :=
  { decl := ``runBudget_hasSum, rung := 0, kind := .proven, root := .controller,
    title := "A FAMILY-WISE IDENTITY BUDGET PER REGISTER: run-indexed budgets alpha (6/pi^2)/r^2 sum to alpha over all of a register's failure runs",
    paper := "IdentitySpending.lean; v15/DESIGN.md 9.14 (repeated testing compounds false 'changed')" }

def node_runBudget_le : NodeMeta :=
  { decl := ``runBudget_le, rung := 0, kind := .proven, root := .controller,
    title := "No run spends more than the per-run schedule's alpha",
    paper := "IdentitySpending.lean" }

def node_familywise_le : NodeMeta :=
  { decl := ``familywise_le, rung := 0, kind := .proven, root := .controller,
    title := "If each run's false-'changed' probability is within its budget, the register's total over all runs is at most alpha",
    paper := "IdentitySpending.lean; PermutationTest.organism_split_schedule_le" }

end Foundation.Rung0.IdentitySpending
