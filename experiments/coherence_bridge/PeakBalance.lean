/-
CB-003P post-lock diagnostic. At one check the ordered errors are m-g
and m+g. The index of the worst check can change under exchange.
These identities compare observations without assuming a common drive.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring

namespace CoherenceBridge.PeakBalance
noncomputable section

theorem mean_square (m g : ℝ) :
    ((m-g)^2 + (m+g)^2)/2 = m^2 + g^2 := by
  ring

/-- The worse copy also pays for drift and separation occurring together. -/
theorem worst_square (m g : ℝ) (hg : 0 ≤ g) :
    max ((m-g)^2) ((m+g)^2) = m^2 + g^2 + 2 * |m| * g := by
  rcases le_total 0 m with hm | hm
  · rw [max_eq_right (by linarith only [mul_nonneg hm hg]), abs_of_nonneg hm]
    ring
  · rw [max_eq_left (by linarith only [mul_nonpos_of_nonpos_of_nonneg hm hg]),
        abs_of_nonpos hm]
    ring

/-- Change at the old peak bounds the peak change below, and change at
the new peak bounds it above. This holds for any real-valued costs. -/
theorem peak_bounds {ι : Type*} (cF cE : ι → ℝ) (f e : ι)
    (hf : ∀ i, cF i ≤ cF f) (he : ∀ i, cE i ≤ cE e) :
    cE f - cF f ≤ cE e - cF f ∧ cE e - cF f ≤ cE e - cF e :=
  ⟨sub_le_sub (he f) le_rfl, sub_le_sub le_rfl (hf e)⟩

/-- Evaluate each pair at its own worst check for a signed breakdown. -/
theorem peak_change (mF gF mE gE : ℝ) (hf : 0 ≤ gF) (he : 0 ≤ gE) :
    max ((mE-gE)^2) ((mE+gE)^2) - max ((mF-gF)^2) ((mF+gF)^2) =
      (mE^2-mF^2) + (gE^2-gF^2) + 2 * (|mE| * gE - |mF| * gF) := by
  rw [worst_square _ _ he, worst_square _ _ hf]
  ring

#print axioms mean_square
#print axioms worst_square
#print axioms peak_bounds
#print axioms peak_change

end
end CoherenceBridge.PeakBalance
