/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReleaseBalance`
- Milestone: `CB-003H` (Initial release drift sign under fixed wall load)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/ReleaseBalance.lean`, sha256 `d383436411b6e13f6c49e0467bf7f84328970bd2a18613ff881f188e0ad1569b`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003H. Release of the common wall coordinate x under a fixed load J.
Each initial profile has both walls at x and the interior rebalanced there.
j x is the load required at that profile. R x is the common wall response.

The statements concern initial raw mean drift only. After release all
couplings evolve, so the interior need not stay on the balanced curve.
No branch existence, finite-step return or long-time behavior is proved.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ReleaseBalance
noncomputable section

def drift (R j : ℝ → ℝ) (J x : ℝ) : ℝ := R x * (J - j x)

variable {R j : ℝ → ℝ} {J x₀ x : ℝ} {I : Set ℝ}

/-- The mean of the two loaded CLR wall rates at a common wall position.
The raw alignments l and r can differ. d is the common wall target. -/
theorem mean_drift {l r d : ℝ} (hreq : j x = d - (l + r) / 2) :
    (R x * (l + J - d) + R x * (r + J - d)) / 2 = drift R j J x := by
  rw [drift, hreq]
  ring

/-- On a rising branch the drift opposes either displacement. -/
theorem restoring (hrise : StrictMonoOn j I) (h₀ : x₀ ∈ I) (hx : x ∈ I)
    (hJ : J = j x₀) (hR : 0 < R x) (hne : x ≠ x₀) :
    (x - x₀) * drift R j J x < 0 := by
  rw [drift, hJ]
  rcases lt_or_gt_of_ne hne with h | h
  · exact mul_neg_of_neg_of_pos (sub_neg.mpr h) (mul_pos hR (sub_pos.mpr (hrise hx h₀ h)))
  · exact mul_neg_of_pos_of_neg (sub_pos.mpr h)
      (mul_neg_of_pos_of_neg hR (sub_neg.mpr (hrise h₀ hx h)))

/-- On a falling branch the drift reinforces either displacement. -/
theorem repelling (hfall : StrictAntiOn j I) (h₀ : x₀ ∈ I) (hx : x ∈ I)
    (hJ : J = j x₀) (hR : 0 < R x) (hne : x ≠ x₀) :
    0 < (x - x₀) * drift R j J x := by
  rw [drift, hJ]
  rcases lt_or_gt_of_ne hne with h | h
  · exact mul_pos_of_neg_of_neg (sub_neg.mpr h)
      (mul_neg_of_pos_of_neg hR (sub_neg.mpr (hfall hx h₀ h)))
  · exact mul_pos (sub_pos.mpr h) (mul_pos hR (sub_pos.mpr (hfall h₀ hx h)))

/-- Use σ = 1 on a rising branch or σ = −1 on a falling branch.
If the signed slope is bounded below throughout the interval, a load
mismatch smaller than that bound times the displacement preserves the
predicted initial direction. Endpoint estimates alone do not suffice. -/
theorem residual_margin {σ m : ℝ} {E : ℝ → ℝ}
    (hI : Convex ℝ I) (h₀ : x₀ ∈ I) (hx : x ∈ I) (hR : 0 < R x)
    (hc : ContinuousOn j I)
    (hd : ∀ t ∈ interior I, HasDerivAt j (E t / 10) t)
    (hb : ∀ t ∈ interior I, m ≤ σ * (E t / 10))
    (herr : |σ * (J - j x₀)| < m * |x - x₀|) :
    σ * ((x - x₀) * drift R j J x) < 0 := by
  have hs (t : ℝ) (ht : t ∈ interior I) := (hd t ht).const_mul σ
  have hbound := hI.mul_sub_le_image_sub_of_le_deriv (f := fun t => σ * j t)
    (continuousOn_const.mul hc)
    (fun t ht => (hs t ht).differentiableAt.differentiableWithinAt)
    (C := m) (fun t ht => (hs t ht).deriv.symm ▸ hb t ht)
  rw [drift, show σ * ((x - x₀) * (R x * (J - j x))) =
    (x - x₀) * (R x * (σ * (J - j x))) by ring]
  rcases lt_trichotomy x x₀ with h | h | h
  · rw [abs_of_neg (sub_neg.mpr h)] at herr
    apply mul_neg_of_neg_of_pos (sub_neg.mpr h) (mul_pos hR ?_)
    linarith only [(abs_lt.mp herr).1, hbound x hx x₀ h₀ h.le]
  · rw [h, sub_self, abs_zero, mul_zero] at herr
    exact ((abs_nonneg _).not_gt herr).elim
  · rw [abs_of_pos (sub_pos.mpr h)] at herr
    apply mul_neg_of_pos_of_neg (sub_pos.mpr h) (mul_neg_of_pos_of_neg hR ?_)
    linarith only [(abs_lt.mp herr).2, hbound x₀ h₀ x hx h.le]

/-- With the slope law from WallLoad.source_slope, the derivative of the
initial rate with respect to the prepared position at balance loses the
response derivative term. This is a spatial derivative at fixed J. -/
theorem drift_slope {E : ℝ} (hJ : J = j x₀) (hR : DifferentiableAt ℝ R x₀)
    (hd : HasDerivAt j (E / 10) x₀) :
    HasDerivAt (drift R j J) (-R x₀ * E / 10) x₀ := by
  apply (hR.hasDerivAt.mul (hd.const_sub J)).congr_deriv
  rw [hJ, sub_self]
  ring

#print axioms mean_drift
#print axioms restoring
#print axioms repelling
#print axioms residual_margin
#print axioms drift_slope

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_restoring : NodeMeta :=
  { decl := ``restoring,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: single-step slab wall release; SCOPE: CB-003H release sign", "PROVENANCE: lock-introduced (CB-003H, sha256=d383436411b6e13f)"],
    title := "CB-003H [lock-introduced] — Initial release drift sign under fixed external wall load",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ReleaseBalance.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ReleaseBalance
