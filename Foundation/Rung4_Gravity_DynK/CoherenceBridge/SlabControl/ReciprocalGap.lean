/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ReciprocalGap`
- Milestone: `CB-003D` (Clock-free 99% stiffness cancellation necessary bound)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/ReciprocalGap.lean`, sha256 `e2c51a3ec16a969e730a3e030258f0135c3cf843fb7b110aea85808963b97508`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003D, analytical follow-up. Necessary conditions for a regular
nonreal pole with nonzero K component in a reciprocal finite oscillator
model. The projected real and imaginary equations are hypotheses. We do
not identify a microscopic theory with this model. a i and G are squared
frequencies. The positive coefficient μ may set any relative rate.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ReciprocalGap
noncomputable section
open Finset

def radiusSq (x y : ℝ) := x^2 + y^2
def den (x y a : ℝ) := (a + x^2 - y^2)^2 + (2*x*y)^2
def reTerm (x y a w : ℝ) := w*a*(a+x^2-y^2)/den x y a
def imTerm (x y a w : ℝ) := w*a*(2*x*y)/den x y a
def reduced (x y a w : ℝ) := w + w*radiusSq x y*(a-radiusSq x y)/den x y a

theorem eliminate (x y a w : ℝ) (hd : 0 < den x y a) :
    y*reduced x y a w = y*reTerm x y a w + x*imTerm x y a w := by
  unfold reduced reTerm imTerm
  field_simp
  unfold den radiusSq
  ring

/-- Each line separately obeys the radius bound below the bath gap. -/
theorem line_bound {x y a w G : ℝ} (hg : radiusSq x y < G) (ha : G ≤ a)
    (hw : 0 ≤ w) (hd : 0 < den x y a) :
    (G-radiusSq x y)*reduced x y a w ≤ G*w := by
  have hr : 0 ≤ radiusSq x y := add_nonneg (sq_nonneg x) (sq_nonneg y)
  have ha0 := (hr.trans hg.le).trans ha
  have hpos : 0 ≤ w * radiusSq x y *
      ((a-G)*(a-radiusSq x y) + 4*x^2*a) :=
    mul_nonneg (mul_nonneg hw hr) (add_nonneg
      (mul_nonneg (sub_nonneg.mpr ha) (sub_nonneg.mpr (hg.le.trans ha))) (by positivity))
  apply (mul_le_mul_iff_left₀ hd).mp
  apply sub_nonneg.mp
  rw [show G*w*den x y a - (G-radiusSq x y)*reduced x y a w*den x y a =
      w * radiusSq x y * ((a-G)*(a-radiusSq x y) + 4*x^2*a) by
        unfold reduced
        field_simp
        unfold radiusSq den
        ring]
  exact hpos

variable {ι : Type*} {I : Finset ι} {a w : ι → ℝ} {x y μ κ G : ℝ}

/-- A positive mobility, however small or large, cannot turn a regular
oscillatory mode with a K component into a growing or undamped mode.
A static margin κ - Σw > 0 gives the lower bound |s|² ≥ G(1 - Σw/κ). -/
theorem regular_nonreal (hy : y ≠ 0) (hm : 0 < μ) (hk : 0 < κ) (hg : 0 < G)
    (ha : ∀ i ∈ I, G ≤ a i) (hw : ∀ i ∈ I, 0 ≤ w i)
    (hd : ∀ i ∈ I, 0 < den x y (a i))
    (hre : μ*x + κ = ∑ i ∈ I, reTerm x y (a i) (w i))
    (him : μ*y + ∑ i ∈ I, imTerm x y (a i) (w i) = 0) :
    x < 0 ∧ G*(κ - ∑ i ∈ I, w i) ≤ radiusSq x y * κ := by
  constructor
  · have hz : μ + ∑ i ∈ I, w i*a i*(2*x)/den x y (a i) = 0 := by
      apply mul_left_cancel₀ hy
      rw [mul_zero, mul_add, Finset.mul_sum, mul_comm y μ]
      refine Eq.trans ?_ him
      congr 1
      apply Finset.sum_congr rfl
      intro i _
      unfold imTerm
      ring
    by_contra! hx
    have hn : 0 ≤ ∑ i ∈ I, w i*a i*(2*x)/den x y (a i) := by
      apply Finset.sum_nonneg
      intro i hi
      exact div_nonneg (mul_nonneg (mul_nonneg (hw i hi) (hg.le.trans (ha i hi)))
        (mul_nonneg zero_le_two hx)) (hd i hi).le
    linarith only [hm, hn, hz]
  · by_cases h : radiusSq x y < G
    · have he : κ = ∑ i ∈ I, reduced x y (a i) (w i) := by
        apply mul_left_cancel₀ hy
        rw [Finset.mul_sum, Finset.sum_congr rfl (fun i hi => eliminate x y (a i) (w i) (hd i hi)),
            Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.mul_sum, ← hre]
        linarith only [congrArg (fun z => x*z) him]
      have hb : (G-radiusSq x y)*κ ≤ G * ∑ i ∈ I, w i := by
        rw [he, Finset.mul_sum, Finset.mul_sum]
        exact Finset.sum_le_sum fun i hi => line_bound h (ha i hi) (hw i hi) (hd i hi)
      linarith only [hb]
    · have hn := Finset.sum_nonneg hw
      exact (mul_le_mul_of_nonneg_left (sub_le_self κ hn) hg.le).trans
        (mul_le_mul_of_nonneg_right (le_of_not_gt h) hk.le)

/-- On the nonnegative real axis, each line is bounded by its DC weight. -/
theorem real_exclusion (hx : 0 ≤ x) (hm : 0 < μ) (ha : ∀ i ∈ I, 0 < a i)
    (hw : ∀ i ∈ I, 0 ≤ w i) (hmargin : ∑ i ∈ I, w i < κ) :
    μ*x + κ ≠ ∑ i ∈ I, w i * a i / (x^2 + a i) := by
  have hb : (∑ i ∈ I, w i * a i / (x^2 + a i)) ≤ ∑ i ∈ I, w i := by
    apply Finset.sum_le_sum
    intro i hi
    apply (div_le_iff₀ (add_pos_of_nonneg_of_pos (sq_nonneg x) (ha i hi))).mpr
    rw [mul_add]
    exact le_add_of_nonneg_left (mul_nonneg (hw i hi) (sq_nonneg x))
  exact ((hb.trans_lt hmargin).trans_le
    (le_add_of_nonneg_left (mul_nonneg hm.le hx))).ne'

/-- Example of the margin required by a pole within a tenth of the gap. -/
theorem tenth_gap {W : ℝ} (hg : 0 < G) (hk : 0 < κ)
    (hbound : G*(κ-W) ≤ radiusSq x y * κ) (hsmall : 100*radiusSq x y ≤ G) :
    99*κ ≤ 100*W := by
  apply (mul_le_mul_iff_right₀ hg).mp
  linarith only [hbound, mul_le_mul_of_nonneg_right hsmall hk.le]

#print axioms real_exclusion
#print axioms tenth_gap
#print axioms eliminate
#print axioms line_bound
#print axioms regular_nonreal

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_tenth_gap : NodeMeta :=
  { decl := ``tenth_gap,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: reciprocal scalar-bath coupling; SCOPE: post-lock CB-003D screen", "PROVENANCE: post-lock (CB-003D, sha256=e2c51a3ec16a969e)"],
    title := "CB-003D [post-lock] — Clock-free >=99% stiffness cancellation prerequisite for pole within 0.1x gap",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ReciprocalGap.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ReciprocalGap
