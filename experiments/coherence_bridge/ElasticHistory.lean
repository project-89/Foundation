/-
CB-003L supplementary identity for one coordinate, indexed by substep.
The drive f excludes exchange and is evaluated on the actual trajectory.
This finite history permits feedback. It does not compare different
trajectories with different drives. Clipping or deletion breaks the law.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring

namespace CoherenceBridge.ElasticHistory
open Finset
noncomputable section

def integrated (f : ℕ → ℝ) (n : ℕ) := (3/64 : ℝ) * ∑ i ∈ range n, f i

def recent (f : ℕ → ℝ) (n : ℕ) :=
  (3/64 : ℝ) * ∑ i ∈ range n, (29/32 : ℝ)^(n-1-i) * f i

theorem recent_step (f : ℕ → ℝ) (n : ℕ) :
    recent f (n+1) = (29/32) * recent f n + (3/64) * f n := by
  unfold recent
  have step : (∑ i ∈ range n, (29/32 : ℝ)^(n+1-1-i) * f i) =
      (29/32) * ∑ i ∈ range n, (29/32 : ℝ)^(n-1-i) * f i := by
    rw [mul_sum]
    apply sum_congr rfl
    intro i hi
    have lt := mem_range.mp hi
    rw [show n+1-1-i = n-1-i+1 by omega, pow_succ]
    ring
  rw [sum_range_succ, step, show n+1-1-n = 0 by omega, pow_zero]
  ring

/-- Equal launch values. Both coordinates use the same pre-step state. -/
theorem history (k s f : ℕ → ℝ) (n : ℕ) (init : k 0 = s 0)
    (hk : ∀ i < n, k (i+1) = k i + (3/64)*(f i - (k i - s i)))
    (hs : ∀ i < n, s (i+1) = s i + (3/64)*(k i - s i)) :
    k n - k 0 = (integrated f n + recent f n)/2 ∧
    s n - s 0 = (integrated f n - recent f n)/2 := by
  induction n with
  | zero => simp [integrated, recent]
  | succ n ih =>
    obtain ⟨a,b⟩ := ih (fun i h => hk i (by omega)) (fun i h => hs i (by omega))
    have step : integrated f (n+1) = integrated f n + (3/64) * f n := by
      unfold integrated
      rw [sum_range_succ, mul_add]
    rw [step, recent_step, hk n (by omega), hs n (by omega)]
    constructor <;> linarith only [init, a, b]

/-- Fractions of an integrated drive contribution at the given age.
The live coordinate retains at least half, even as its own gap decays. -/
theorem weights (age : ℕ) :
    (1/2 : ℝ) < (1 + (29/32 : ℝ)^age)/2 ∧ (1 + (29/32 : ℝ)^age)/2 ≤ 1 ∧
    0 ≤ (1 - (29/32 : ℝ)^age)/2 ∧ (1 - (29/32 : ℝ)^age)/2 < 1/2 := by
  have lo := pow_pos (show (0 : ℝ) < 29/32 by norm_num) age
  have hi := pow_le_one₀ (show (0 : ℝ) ≤ 29/32 by norm_num) (by norm_num) (n := age)
  constructor
  · linarith
  · exact ⟨by linarith, by linarith, by linarith⟩

#print axioms recent_step
#print axioms history
#print axioms weights

end
end CoherenceBridge.ElasticHistory
