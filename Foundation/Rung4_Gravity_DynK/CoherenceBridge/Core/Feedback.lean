/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Feedback`
- Milestone: `CB-003B` (Scalar relaxation coupled to passive susceptibility)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/Feedback.lean`, sha256 `9046e08d28dfd6d020bfac6a2dab9ff40ff68f5273e3028186fcf2b116d995d8`)
- Declarations: `3` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003B. Conditional post-run calculation for one scalar relaxation channel.
For s = x + i y and χ(s) = ∑ cᵢ/(s² + ωᵢ²), the two real equations below
encode s + d − a χ(s) = 0 away from poles. They are assumptions here.
Singular denominators and uncoupled poles lie outside this argument.
It does not cover nonreciprocal feedback or multiple relaxation channels.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Feedback
noncomputable section
open Finset

variable {ι : Type*} {I : Finset ι} {c ω : ι → ℝ} {a d x y : ℝ}

/-- Squared modulus of a denominator, evaluated at s = x + i y. -/
def denom (x y w : ℝ) := (x^2 - y^2 + w^2)^2 + (2*x*y)^2

/-- In the closed right half-plane, each imaginary feedback term
has the same weak sign as y. The free y term makes the sign strict. -/
theorem imaginary_zero (hx : 0 ≤ x) (ha : 0 ≤ a) (hc : ∀ i ∈ I, 0 ≤ c i)
    (hreg : ∀ i ∈ I, 0 < denom x y (ω i))
    (him : y + a * (∑ i ∈ I, c i * 2 * x * y / denom x y (ω i)) = 0) :
    y = 0 := by
  have hnum : ∀ i ∈ I, 0 ≤ c i * 2 * x :=
    fun i hi => mul_nonneg (mul_nonneg (hc i hi) zero_le_two) hx
  rcases lt_trichotomy y 0 with hy | hy | hy
  · have hneg : y + a * (∑ i ∈ I, c i * 2 * x * y / denom x y (ω i)) < 0 :=
      add_neg_of_neg_of_nonpos hy (mul_nonpos_of_nonneg_of_nonpos ha
        (sum_nonpos fun i hi => div_nonpos_of_nonpos_of_nonneg
          (mul_nonpos_of_nonneg_of_nonpos (hnum i hi) hy.le) (hreg i hi).le))
    exact (hneg.ne him).elim
  · exact hy
  · have hpos : 0 < y + a * (∑ i ∈ I, c i * 2 * x * y / denom x y (ω i)) :=
      add_pos_of_pos_of_nonneg hy (mul_nonneg ha
        (sum_nonneg fun i hi => div_nonneg (mul_nonneg (hnum i hi) hy.le) (hreg i hi).le))
    exact (hpos.ne' him).elim

/-- Strict static margin excludes a nonnegative real root. -/
theorem real_exclusion (hx : 0 ≤ x) (ha : 0 ≤ a) (hc : ∀ i ∈ I, 0 ≤ c i)
    (hw : ∀ i ∈ I, 0 < ω i)
    (hgap : a * (∑ i ∈ I, c i / (ω i)^2) < d) :
    x + d ≠ a * (∑ i ∈ I, c i / (x^2 + (ω i)^2)) := by
  have hle : (∑ i ∈ I, c i / (x^2 + (ω i)^2)) ≤ ∑ i ∈ I, c i / (ω i)^2 :=
    sum_le_sum fun i hi => div_le_div_of_nonneg_left (hc i hi)
      (pow_pos (hw i hi) 2) (le_add_of_nonneg_left (sq_nonneg x))
  exact ((lt_of_le_of_lt (mul_le_mul_of_nonneg_left hle ha) hgap).trans_le
    (le_add_of_nonneg_left hx)).ne'

/-- Every regular solution of both component equations has x < 0. -/
theorem regular_root_left (ha : 0 ≤ a) (hc : ∀ i ∈ I, 0 ≤ c i)
    (hw : ∀ i ∈ I, 0 < ω i) (hgap : a * (∑ i ∈ I, c i / (ω i)^2) < d)
    (hreg : ∀ i ∈ I, 0 < denom x y (ω i))
    (him : y + a * (∑ i ∈ I, c i * 2 * x * y / denom x y (ω i)) = 0)
    (hre : x + d = a * (∑ i ∈ I, c i * (x^2 - y^2 + (ω i)^2) / denom x y (ω i))) :
    x < 0 := by
  apply lt_of_not_ge
  intro hx
  have hy := imaginary_zero hx ha hc hreg him
  subst y
  apply real_exclusion hx ha hc hw hgap
  rw [hre]
  congr 1
  refine sum_congr rfl ?_
  intro i hi
  have hp : 0 < x^2 + (ω i)^2 := add_pos_of_nonneg_of_pos (sq_nonneg x) (pow_pos (hw i hi) 2)
  simp only [denom, zero_pow (by decide : 2 ≠ 0), sub_zero, mul_zero, add_zero]
  rw [pow_two (x^2 + (ω i)^2), mul_div_mul_right _ _ hp.ne']

#print axioms imaginary_zero
#print axioms real_exclusion
#print axioms regular_root_left

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_real_exclusion : NodeMeta :=
  { decl := ``real_exclusion,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: scalar relaxation with passive susceptibility chi(s); SCOPE: post-lock CB-003B exclusion", "PROVENANCE: post-lock (CB-003B, sha256=9046e08d28dfd6d0)"],
    title := "CB-003B [post-lock] — Pole-exclusion for scalar relaxation coupled to passive susceptibility",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Feedback.lean" }

def node_regular_root_left : NodeMeta :=
  { decl := ``regular_root_left,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: passive Stieltjes susceptibility; SCOPE: pure complex-plane root bound (post-lock CB-003B)", "PROVENANCE: post-lock (CB-003B, sha256=9046e08d28dfd6d0)"],
    title := "CB-003B [post-lock] — Left-half-plane confinement of regular passive-feedback roots",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Feedback.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Feedback
