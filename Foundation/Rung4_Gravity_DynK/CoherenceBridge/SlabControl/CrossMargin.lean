/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CrossMargin`
- Milestone: `CB-003C` (Unconstrained cross-coupling discriminant margin)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/CrossMargin.lean`, sha256 `0661ec9cd630737ee27f6337fb9623e67bc7b88a4ff15805729412758b249d21`)
- Declarations: `8` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003C. Conditional post-lock algebra for the instantaneous two-channel
tangent. Hold D = b*p*u − g − (h*q*v − l) and the other coefficients fixed
while varying z over the entire real line. This relaxes the covariance
constraint z² ≤ u*v. Exclusion survives this relaxation. A negative minimum
alone does not guarantee a realizable covariance or negative trace.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.CrossMargin
noncomputable section

/-- The discriminant retains the z dependence of the diagonal mismatch. -/
def delta (p r q b h v D z : ℝ) :=
  (D + b*r*z)^2 + 4*b*h*q*z*(p*z + r*v)

def A (p r q b h : ℝ) := (b*r)^2 + 4*b*h*q*p
def B (r q b h v D : ℝ) := D*b*r + 2*b*h*q*r*v

def minimum (p r q b h v D : ℝ) :=
  D^2 - (B r q b h v D)^2 / A p r q b h

variable {p r q b h v D z : ℝ}

theorem curvature_pos (hp : 0 < p) (hb : 0 < b) (hh : 0 < h) (hq : 0 < q) :
    0 < A p r q b h := by
  unfold A
  positivity

theorem square_identity :
    A p r q b h * delta p r q b h v D z =
      (A p r q b h*z + B r q b h v D)^2 + A p r q b h*D^2 - (B r q b h v D)^2 := by
  unfold A B delta
  ring

theorem exact_gap (ha : 0 < A p r q b h) :
    delta p r q b h v D z - minimum p r q b h v D =
      (A p r q b h*z + B r q b h v D)^2 / A p r q b h := by
  unfold minimum
  field_simp
  linarith only [square_identity (p := p) (r := r) (q := q) (b := b)
    (h := h) (v := v) (D := D) (z := z)]

theorem lower_bound (ha : 0 < A p r q b h) :
    minimum p r q b h v D ≤ delta p r q b h v D z := by
  rw [← sub_nonneg, exact_gap ha]
  exact div_nonneg (sq_nonneg _) ha.le

theorem attained (ha : 0 < A p r q b h) :
    delta p r q b h v D (-(B r q b h v D) / A p r q b h) = minimum p r q b h v D := by
  rw [← sub_eq_zero, exact_gap ha, mul_div_cancel₀ _ ha.ne', neg_add_cancel]
  simp

theorem exclusion (ha : 0 < A p r q b h) (hm : 0 ≤ minimum p r q b h v D) :
    ∀ z : ℝ, 0 ≤ delta p r q b h v D z :=
  fun _ => hm.trans (lower_bound ha)

/-- Exact unrestricted test. The right side contains no cross covariance. -/
theorem negative_possible_iff (hp : 0 < p) (hb : 0 < b) (hh : 0 < h) (hq : 0 < q) :
    (∃ z : ℝ, delta p r q b h v D z < 0) ↔ p*D^2 < b*r^2*v*(D + h*q*v) := by
  have ha : 0 < A p r q b h := curvature_pos hp hb hh hq
  have hf : 0 < 4*b*h*q := by positivity
  have factor : A p r q b h*D^2 - (B r q b h v D)^2 =
      (4*b*h*q)*(p*D^2 - b*r^2*v*(D + h*q*v)) := by
    unfold A B
    ring
  have hm : minimum p r q b h v D < 0 ↔ p*D^2 < b*r^2*v*(D + h*q*v) := by
    unfold minimum
    rw [sub_neg, lt_div_iff₀ ha, mul_comm (D^2), ← sub_neg, factor,
        ← mul_zero (4*b*h*q), mul_lt_mul_iff_right₀ hf, sub_neg]
  refine Iff.trans ?_ hm
  constructor
  · rintro ⟨z, hz⟩
    exact lt_of_le_of_lt (lower_bound ha) hz
  · intro hn
    exact ⟨_, (attained ha).trans_lt hn⟩

/-- For nonreal roots, the left side is four times the squared frequency. -/
theorem frequency_ceiling (hp : 0 < p) (hb : 0 < b) (hh : 0 < h) (hq : 0 < q) :
    -delta p r q b h v D z ≤ b*h*q*(r*v)^2 / p := by
  rw [le_div_iff₀ hp]
  have h₁ : 0 ≤ p*(D + b*r*z)^2 := by positivity
  have h₂ : 0 ≤ b*h*q*(2*p*z + r*v)^2 := by positivity
  unfold delta
  linarith only [h₁, h₂]

#print axioms curvature_pos
#print axioms square_identity
#print axioms exact_gap
#print axioms lower_bound
#print axioms attained
#print axioms exclusion
#print axioms negative_possible_iff
#print axioms frequency_ceiling

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_lower_bound : NodeMeta :=
  { decl := ``lower_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: real 2x2 tangent block; SCOPE: post-lock CB-003C oscillation exclusion", "PROVENANCE: post-lock (CB-003C, sha256=0661ec9cd630737e)"],
    title := "CB-003C [post-lock] — Minimum two-channel discriminant margin over unconstrained cross-coupling",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/CrossMargin.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.CrossMargin
