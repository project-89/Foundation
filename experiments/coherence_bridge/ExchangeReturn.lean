/-
CB-003P. Signed return under unit elastic exchange. The ordinary drive f
includes the fixed wall load and is evaluated on the realized path.
The paths may have different feedback. No clipping or deletion is allowed.
This accounting does not predict how either drive changes without exchange.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoherenceBridge.ExchangeReturn
open Finset
noncomputable section

/-- The ordinary drive moves the sum of the two coordinates. The remaining
live-minus-slow lag gives the split at each observation. -/
theorem displacement (K S f : ℕ → ℝ) (d : ℝ) (n : ℕ) (init : S 0 = K 0)
    (live : ∀ i < n, K (i+1) = K i + d * (f i - (K i - S i)))
    (slow : ∀ i < n, S (i+1) = S i + d * (K i - S i)) :
    2 * (K n - K 0) = (∑ i ∈ range n, d * f i) + (K n - S n) := by
  have total : (K n + S n) - (K 0 + S 0) = ∑ i ∈ range n, d * f i := by
    rw [← sum_range_sub (fun i => K i + S i) n]
    apply sum_congr rfl
    intro i hi
    rw [live i (mem_range.mp hi), slow i (mem_range.mp hi)]
    ring
  linarith only [init, total]

-- The displacement identity is linear, so these hypotheses also hold
-- for wall means. The labels follow the launch signs even after crossing.
variable {x h kp km Ip Im rp rm : ℝ}
    (plus : 2 * (kp - (x+h)) = Ip + rp)
    (minus : 2 * (km - (x-h)) = Im + rm)
include plus minus

/-- The push response retains the launch gap plus two signed contributions. -/
theorem response (hh : 0 < h) :
    (kp-km)/(2*h) = 1 + ((Ip-Im) + (rp-rm))/(4*h) := by
  field_simp
  linarith only [plus, minus]

/-- Closing rate over a positive time interval, split into the ordinary
drive contrast and the terminal lag contrast. -/
theorem closing {τ : ℝ} (hh : 0 < h) (ht : 0 < τ) :
    (1 - (kp-km)/(2*h))/τ = -(Ip-Im)/(4*h*τ) - (rp-rm)/(4*h*τ) := by
  rw [response plus minus hh]
  field_simp
  ring

/-- A common shift is invisible in the signed gap but moves the midpoint. -/
theorem midpoint :
    (kp+km)/2 - x = (Ip+Im)/4 + (rp+rm)/4 := by
  linarith only [plus, minus]

#print axioms displacement
#print axioms response
#print axioms closing
#print axioms midpoint

end
end CoherenceBridge.ExchangeReturn
