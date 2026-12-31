/-
CB-003N post-lock supplement. The labels lo and hi follow the launch
kicks even if the paths cross. Evaluate each response at its own wall.
This splits the measured return along the realized trajectories. Removing
the support can change every term through the subsequent motion.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring

namespace CoherenceBridge.SlopeLedger
open Finset
noncomputable section

def rate (c r x J g : ℝ) := (c + J) * r - g * x

/-- Degree, response, alignment and direct support terms in the closing rate. -/
theorem closing_rate (cl ch rl rh xl xh J g : ℝ) :
    rate cl rl xl J g - rate ch rh xh J g =
      g * (xh - xl) - ((ch + cl) / 2) * (rh - rl)
        - ((rh + rl) / 2) * (ch - cl) - J * (rh - rl) := by
  unfold rate
  ring

/-- A constant Euler step converts the loss of signed gap per unit time
into the mean closing rate divided by the initial gap. The recurrence
requires unclipped updates. -/
theorem accumulated (gap L : ℕ → ℝ) {h dt : ℝ} {N : ℕ}
    (hh : 0 < h) (hd : 0 < dt) (hn : 0 < N) (start : gap 0 = 2*h)
    (step : ∀ i < N, gap (i+1) = gap i - dt * L i) :
    (1 - gap N / (2*h)) / (N*dt) = (∑ i ∈ range N, L i) / (2*h*N) := by
  have total : gap N - gap 0 = -(dt * ∑ i ∈ range N, L i) := by
    rw [← sum_range_sub gap N, mul_sum, ← sum_neg_distrib]
    apply sum_congr rfl
    intro i hi
    rw [step i (mem_range.mp hi)]
    ring
  have hN : (0 : ℝ) < N := by exact_mod_cast hn
  rw [sub_eq_iff_eq_add.mp total, start]
  field_simp
  ring

#print axioms closing_rate
#print axioms accumulated

end
end CoherenceBridge.SlopeLedger
