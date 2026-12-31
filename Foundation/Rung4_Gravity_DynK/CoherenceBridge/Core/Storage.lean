/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.Storage`
- Milestone: `CB-003D` (Closed-loop work balance & passive storage obstruction)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/Storage.lean`, sha256 `31f49a33a77586e43491a65e2ca38b9e0b483410f9d02db689bae3ef94d581cb`)
- Declarations: `7` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003D. Conditional obstruction to passive storage depending only on the
two living wall couplings x = K_h, y = K_v. At fixed K the loop means
are P_h = u + p, P_v = w + q, with (u,w) the joint zero-drift target.

Inputs are a diagonal bilinear work law with fixed weights Bh,Bv, the
stated triangular Full5D wall rates, and a passivity test on a two-sided
neighborhood of the target at each K. Physical reachability of those
perturbations, the work law and a real-time interpretation of the rates
are not derived here. Extra dynamical reservoirs, restrictions to a
trajectory and other power terms lie outside this result.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.Storage
noncomputable section

/-- Reciprocal single-channel control with derivative B*u and rate a*(P-u). -/
theorem reciprocal_work (a B u P : ℝ) :
    (B*u - B*P) * (a*(P-u)) = -B*a*(P-u)^2 := by ring

/-- With mobility a/B fixed, matching an affine alignment rate for
every independent input fixes the interaction coefficients and offset.
Apply to one row at a time, on a fixed active graph. -/
theorem matched_row {a B g c d u m n : ℝ} (ha : 0 < a)
    (h : ∀ p q : ℝ, a*(c*p+d*q-u)*B = a*(m*p+n*q-g)) :
    m = B*c ∧ n = B*d ∧ g = B*u := by
  have hh : ∀ p q : ℝ, (c*p+d*q-u)*B = m*p+n*q-g := by
    intro p q
    apply mul_left_cancel₀ ha.ne'
    rw [← mul_assoc, h]
  have hz := hh 0 0
  have hx := hh 1 0
  have hy := hh 0 1
  constructor
  · linarith only [hz, hx]
  constructor
  · linarith only [hz, hy]
  · linarith only [hz]

/-- A nonpositive quadratic on both sides of its zero has no linear term. -/
theorem linear_vanish {L C δ : ℝ} (hδ : 0 < δ)
    (h : ∀ t : ℝ, |t| < δ → L*t - C*t^2 ≤ 0) : L = 0 := by
  by_contra hn
  let r := min (δ/2) (|L| / (|C|+1))
  have hr : 0 < r := lt_min (by positivity) (by positivity)
  have hsmall : r < δ := (min_le_left _ _).trans_lt (by linarith)
  have hp := h r (by rwa [abs_of_pos hr])
  have hm := h (-r) (by rwa [abs_neg, abs_of_pos hr])
  have hbound : |L| ≤ C*r := by
    apply abs_le.mpr
    constructor
    · apply (mul_le_mul_iff_left₀ hr).mp
      linarith only [hm]
    · apply (mul_le_mul_iff_left₀ hr).mp
      linarith only [hp]
  have hrL : r*(|C|+1) ≤ |L| :=
    (le_div_iff₀ (by positivity)).mp (min_le_right _ _)
  linarith only [hrL, hr, hbound, mul_le_mul_of_nonneg_right (le_abs_self C) hr.le]

/-- Nonpositive instantaneous power (∇Φ − B P) · K̇ for all small independent
loop perturbations, at one fixed pair of couplings. -/
def PassiveAt (a b Bh Bv gh gv u w : ℝ) : Prop :=
  ∃ δ : ℝ, 0 < δ ∧ ∀ p q : ℝ, |p| < δ → |q| < δ →
    (gh - Bh*(u+p)) * (a*((12*p+q)/13)) + (gv - Bv*(w+q)) * (b*q) ≤ 0

/-- Each coordinate axis separately forces one component of the gradient. -/
theorem passive_gradient {a b Bh Bv gh gv u w : ℝ} (ha : 0 < a) (hb : 0 < b)
    (hp : PassiveAt a b Bh Bv gh gv u w) :
    gh = Bh*u ∧ gv = Bv*w := by
  obtain ⟨δ, hδ, h⟩ := hp
  have hz : |(0 : ℝ)| < δ := by rwa [abs_zero]
  have hL : (12*a/13)*(gh - Bh*u) = 0 := by
    apply linear_vanish (C := 12*a*Bh/13) hδ
    intro t ht
    linarith only [h t 0 ht hz]
  have hh := sub_eq_zero.mp ((mul_eq_zero.mp hL).resolve_left (by positivity))
  refine ⟨hh, ?_⟩
  rw [hh] at h
  have hM : b*(gv - Bv*w) = 0 := by
    apply linear_vanish (C := b*Bv) hδ
    intro t ht
    linarith only [h 0 t hz ht]
  exact sub_eq_zero.mp ((mul_eq_zero.mp hM).resolve_left hb.ne')

/-- Integrate a constant first derivative using the mean value theorem. -/
theorem constant_increment {f : ℝ → ℝ} {s t c : ℝ} (hst : s < t)
    (h : ∀ z ∈ Set.Icc s t, HasDerivAt f c z) : f t - f s = c*(t-s) := by
  obtain ⟨_, _, heq⟩ := exists_hasDerivAt_eq_slope f (fun _ => c) hst
    (fun z hz => (h z hz).continuousAt.continuousWithinAt)
    (fun z hz => h z (Set.Ioo_subset_Icc_self hz))
  exact ((eq_div_iff (sub_ne_zero.mpr hst.ne')).mp heq).symm

variable {Φ : ℝ → ℝ → ℝ} {dh dv : ℝ → ℝ} {Bh Bv x₀ x₁ y₀ y₁ : ℝ}

/-- Zero drift requires (12*u+w)/13 = dh x and w = dv y. The two pairs
of opposite edges of a scalar storage must give the same mixed increment.
This uses only first derivatives and allows nonlinear target functions. -/
theorem rectangle_circulation (hx : x₀ < x₁) (hy : y₀ < y₁)
    (hgrad : ∀ x ∈ Set.Icc x₀ x₁, ∀ y ∈ Set.Icc y₀ y₁,
      HasDerivAt (fun s => Φ s y) (Bh*((13*dh x - dv y)/12)) x ∧
      HasDerivAt (fun t => Φ x t) (Bv*dv y) y) :
    Bh*(x₁-x₀)*(dv y₁ - dv y₀)/12 = 0 := by
  have hh : (Φ x₁ y₀ - Φ x₁ y₁) - (Φ x₀ y₀ - Φ x₀ y₁) =
      (Bh*(dv y₁ - dv y₀)/12)*(x₁-x₀) := by
    apply constant_increment (f := fun x => Φ x y₀ - Φ x y₁) hx
    intro x h
    rw [show Bh*(dv y₁ - dv y₀)/12 =
      Bh*((13*dh x - dv y₀)/12) - Bh*((13*dh x - dv y₁)/12) by ring]
    exact (hgrad x h y₀ (Set.left_mem_Icc.mpr hy.le)).1.sub
      (hgrad x h y₁ (Set.right_mem_Icc.mpr hy.le)).1
  have hv : (Φ x₁ y₁ - Φ x₀ y₁) - (Φ x₁ y₀ - Φ x₀ y₀) = 0*(y₁-y₀) := by
    apply constant_increment (f := fun y => Φ x₁ y - Φ x₀ y) hy
    intro y h
    have d := (hgrad x₁ (Set.right_mem_Icc.mpr hx.le) y h).2.sub
      (hgrad x₀ (Set.left_mem_Icc.mpr hx.le) y h).2
    rwa [sub_self] at d
  linarith only [hh, hv]

/-- No differentiable K-only storage passes this work test on a rectangle
with a changing vertical target. Both positive rates and the neighborhood
radius may vary from point to point. -/
theorem no_storage {gh gv a b : ℝ → ℝ → ℝ}
    (hx : x₀ < x₁) (hy : y₀ < y₁) (hB : 0 < Bh) (hd : dv y₁ ≠ dv y₀)
    (hderiv : ∀ x ∈ Set.Icc x₀ x₁, ∀ y ∈ Set.Icc y₀ y₁,
      HasDerivAt (fun s => Φ s y) (gh x y) x ∧ HasDerivAt (fun t => Φ x t) (gv x y) y)
    (hrate : ∀ x ∈ Set.Icc x₀ x₁, ∀ y ∈ Set.Icc y₀ y₁, 0 < a x y ∧ 0 < b x y) :
    ¬ (∀ x ∈ Set.Icc x₀ x₁, ∀ y ∈ Set.Icc y₀ y₁,
      PassiveAt (a x y) (b x y) Bh Bv (gh x y) (gv x y) ((13*dh x - dv y)/12) (dv y)) := by
  intro hp
  have hc : Bh*(x₁-x₀)*(dv y₁ - dv y₀)/12 = 0 := by
    apply rectangle_circulation (Φ := Φ) (dh := dh) (Bv := Bv) hx hy
    intro x hxx y hyy
    obtain ⟨ha, hb⟩ := hrate x hxx y hyy
    obtain ⟨hh, hv⟩ := passive_gradient ha hb (hp x hxx y hyy)
    rw [← hh, ← hv]
    exact hderiv x hxx y hyy
  exact div_ne_zero (mul_ne_zero (mul_ne_zero hB.ne' (sub_ne_zero.mpr hx.ne'))
    (sub_ne_zero.mpr hd)) (by positivity) hc

#print axioms reciprocal_work
#print axioms matched_row
#print axioms linear_vanish
#print axioms passive_gradient
#print axioms constant_increment
#print axioms rectangle_circulation
#print axioms no_storage

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_reciprocal_work : NodeMeta :=
  { decl := ``reciprocal_work,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: single-channel reciprocal control; SCOPE: algebraic power identity (B*u - B*P)*(a*(P-u)) = -B*a*(P-u)^2", "PROVENANCE: lock-introduced (CB-003D, sha256=31f49a33a77586e4)"],
    title := "CB-003D [lock-introduced] — Single-channel reciprocal-control algebraic power identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Storage.lean" }

def node_rectangle_circulation : NodeMeta :=
  { decl := ``rectangle_circulation,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 2-channel gradient-potential hypotheses on rectangle; SCOPE: necessary integrability condition Bh*(x1-x0)*(dv y1 - dv y0)/12 = 0 (paired with no_storage)", "PROVENANCE: lock-introduced (CB-003D, sha256=31f49a33a77586e4)"],
    title := "CB-003D [lock-introduced] — Mixed rectangle increment vanishes under 2-channel gradient-potential hypotheses",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Storage.lean" }

def node_no_storage : NodeMeta :=
  { decl := ``no_storage,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: 2-channel slab with varying vertical target dv y1 ≠ dv y0; SCOPE: conditional obstruction to differentiable K-only storage", "PROVENANCE: lock-introduced (CB-003D, sha256=31f49a33a77586e4)"],
    title := "CB-003D [lock-introduced] — Conditional obstruction to passive K-only storage when vertical target varies",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/Storage.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.Storage
