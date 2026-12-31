/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.LoadWindow`
- Milestone: `CB-003H` (Quadratic precision window on wall load near fold)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/LoadWindow.lean`, sha256 `e46df32a8c827ce8df6092c1d4cc5bd9c5b7d9c7c9723837382f89d933ae68be`)
- Declarations: `3` public + `1` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
An upper bound on the source change when a relaxed wall stiffness
approaches zero. This post-lock calculation assumes pointwise slope
bounds along a stationary branch. Grid samples cannot certify those
assumptions or the physical existence of such a branch.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Analysis.Calculus.Deriv.Pow
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.LoadWindow
open Set
noncomputable section

variable {c x m M : ℝ} {j E : ℝ → ℝ}

/-- Derivative bounds, when available, supply the linear bounds on E.
The latter can also be used directly without a second derivative of j. -/
theorem stiffness_bounds (hx : c ≤ x) (hz : E c = 0)
    (hc : ContinuousOn E (Icc c x)) (hd : DifferentiableOn ℝ E (Ioo c x))
    (hb : ∀ t ∈ Ioo c x, m ≤ deriv E t ∧ deriv E t ≤ M) :
    m * (x-c) ≤ E x ∧ E x ≤ M * (x-c) := by
  have hdi : DifferentiableOn ℝ E (interior (Icc c x)) := by simpa using hd
  have hlo := (convex_Icc c x).mul_sub_le_image_sub_of_le_deriv hc hdi
    (C := m) (fun t ht => (hb t (by simpa using ht)).1)
    c (left_mem_Icc.mpr hx) x (right_mem_Icc.mpr hx) hx
  have hhi := (convex_Icc c x).image_sub_le_mul_sub_of_deriv_le hc hdi
    (C := M) (fun t ht => (hb t (by simpa using ht)).2)
    c (left_mem_Icc.mpr hx) x (right_mem_Icc.mpr hx) hx
  simpa [hz] using And.intro hlo hhi

private theorem lower (hx : c ≤ x) (hc : ContinuousOn j (Icc c x))
    (hd : ∀ t ∈ Ioo c x, HasDerivAt j (E t / 10) t)
    (hb : ∀ t ∈ Ioo c x, m * (t-c) ≤ E t) :
    m * (x-c)^2 / 20 ≤ j x - j c := by
  let f := fun t => j t - m * (t-c)^2 / 20
  have hf : ContinuousOn f (Icc c x) :=
    hc.sub ((continuous_const.mul ((continuous_id.sub continuous_const).pow 2)).div_const _).continuousOn
  have df (t : ℝ) (ht : t ∈ interior (Icc c x)) :
      HasDerivAt f (E t / 10 - m * (t-c) / 10) t := by
    have hg := ((((hasDerivAt_id' t).sub_const c).pow 2).const_mul m).div_const 20
    apply ((hd t (by simpa using ht)).sub hg).congr_deriv
    ring
  have inc := monotoneOn_of_deriv_nonneg (convex_Icc c x) hf
    (fun t ht => (df t ht).differentiableAt.differentiableWithinAt)
    (fun t ht => by rw [(df t ht).deriv]; linarith only [hb t (by simpa using ht)])
  have h := inc (left_mem_Icc.mpr hx) (right_mem_Icc.mpr hx) hx
  simp [f] at h
  linarith only [h]

/-- If the relaxed stiffness grows linearly between two bounds, the
load increment lies between the corresponding quadratic bounds. -/
theorem source_window (hx : c ≤ x) (hc : ContinuousOn j (Icc c x))
    (hd : ∀ t ∈ Ioo c x, HasDerivAt j (E t / 10) t)
    (hb : ∀ t ∈ Ioo c x, m * (t-c) ≤ E t ∧ E t ≤ M * (t-c)) :
    m * (x-c)^2 / 20 ≤ j x - j c ∧ j x - j c ≤ M * (x-c)^2 / 20 := by
  refine ⟨lower hx hc hd (fun t ht => (hb t ht).1), ?_⟩
  have h := lower (E := fun t => -E t) (m := -M) hx hc.neg
    (fun t ht => by rw [neg_div]; exact (hd t ht).neg)
    (fun t ht => by simpa only [neg_mul] using neg_le_neg (hb t ht).2)
  linarith only [h]

/-- A load error exceeding the entire predicted rise can move the
actual drive below the minimum. A slope sign alone cannot prevent it. -/
theorem below_minimum {J : ℝ} (hu : j x - j c ≤ M * (x-c)^2 / 20)
    (herr : M * (x-c)^2 / 20 < j x - J) : J < j c := by
  linarith only [hu, herr]

#print axioms stiffness_bounds
#print axioms source_window
#print axioms below_minimum

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_source_window : NodeMeta :=
  { decl := ``source_window,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: local quadratic load curve; SCOPE: post-lock CB-003H sensitivity window", "PROVENANCE: post-lock (CB-003H, sha256=e46df32a8c827ce8)"],
    title := "CB-003H [post-lock] — Quadratic precision window on external wall load near soft fold",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/LoadWindow.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.LoadWindow
