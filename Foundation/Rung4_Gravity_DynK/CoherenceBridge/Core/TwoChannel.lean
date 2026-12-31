/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.TwoChannel`
- Milestone: `CB-003C` (Projected two-channel living tangent discriminant)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/TwoChannel.lean`, sha256 `bf7fe70bb098ac2d55af666c67e09dcd731ce9621584c747a0b9b9be076bd861`)
- Declarations: `11` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003C. Conditional algebra for a projected two-variable living tangent.
The scalar-loop autocorrelation in Feedback.lean does not describe the
nonsymmetric alignment gains here. The covariance is treated as instantaneous.
There is no identification of estimator sweeps with a physical clock.
-/
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Data.Complex.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.TwoChannel
noncomputable section

structure Block where
  hh : ℝ
  hv : ℝ
  vh : ℝ
  vv : ℝ

/-- The determinant equation det(s I − M) = 0. -/
def Root (M : Block) (s : ℂ) : Prop :=
  (s - M.hh) * (s - M.vv) = (M.hv : ℂ) * M.vh

def disc (M : Block) : ℝ := (M.hh - M.vv)^2 + 4 * M.hv * M.vh

variable {M : Block} {s : ℂ}

theorem root_components :
    Root M s ↔
    (s.re - M.hh) * (s.re - M.vv) - s.im^2 = M.hv * M.vh ∧
    (2*s.re - M.hh - M.vv) * s.im = 0 := by
  simp only [Root, Complex.ext_iff, Complex.mul_re, Complex.mul_im,
    Complex.sub_re, Complex.sub_im, Complex.ofReal_re, Complex.ofReal_im,
    sub_zero, mul_zero, zero_mul, add_zero, pow_two]
  rw [show (s.re - M.hh) * s.im + s.im * (s.re - M.vv) =
    (2*s.re - M.hh - M.vv) * s.im by ring]

/-- Every nonreal root has the same real part and the same squared frequency. -/
theorem root_shape (hi : s.im ≠ 0) :
    Root M s ↔ s.re = (M.hh + M.vv)/2 ∧ 4*s.im^2 = -disc M := by
  rw [root_components, mul_eq_zero, or_iff_left hi]
  unfold disc
  constructor
  · rintro ⟨h, htr⟩
    have hx : s.re = (M.hh + M.vv)/2 := by linarith
    rw [hx] at h
    exact ⟨hx, by linarith only [h]⟩
  · rintro ⟨hx, h⟩
    rw [hx]
    exact ⟨by linarith only [h], by ring⟩

theorem oscillatory_iff :
    (∃ s : ℂ, Root M s ∧ s.im ≠ 0) ↔ disc M < 0 := by
  constructor
  · rintro ⟨s, hr, hi⟩
    linarith only [((root_shape hi).mp hr).2, sq_pos_of_ne_zero hi]
  · intro hd
    let s : ℂ := ⟨(M.hh + M.vv)/2, Real.sqrt (-disc M)/2⟩
    have hi : s.im ≠ 0 := (div_pos (Real.sqrt_pos.mpr (neg_pos.mpr hd)) zero_lt_two).ne'
    refine ⟨s, (root_shape hi).mpr ⟨rfl, ?_⟩, hi⟩
    change 4 * (Real.sqrt (-disc M)/2)^2 = -disc M
    linarith only [Real.sq_sqrt (neg_pos.mpr hd).le]

theorem damped_iff :
    (∃ s : ℂ, Root M s ∧ s.im ≠ 0 ∧ s.re < 0) ↔
    disc M < 0 ∧ M.hh + M.vv < 0 := by
  constructor
  · rintro ⟨s, hr, hi, hx⟩
    exact ⟨oscillatory_iff.mp ⟨s, hr, hi⟩, by linarith only [((root_shape hi).mp hr).1, hx]⟩
  · rintro ⟨hd, ht⟩
    obtain ⟨s, hr, hi⟩ := oscillatory_iff.mpr hd
    exact ⟨s, hr, hi, by linarith only [((root_shape hi).mp hr).1, ht]⟩

/-- M = −diag(g,l) + [[p,r],[0,q]] [[u,z],[z,v]] diag(b,h).
b and h are source multipliers for horizontal and vertical couplings,
u and v are their loop variances and z is their cross covariance. -/
def tangent (p r q b h u z v g l : ℝ) : Block :=
  ⟨b*(p*u + r*z) - g, h*(p*z + r*v), b*q*z, h*q*v - l⟩

variable {p r q b h u z v g l : ℝ}

theorem disc_identity :
    disc (tangent p r q b h u z v g l) =
    (b*(p*u+r*z)-g-(h*q*v-l))^2 + 4*(b*h*q)*(z*(p*z+r*v)) := by
  unfold disc tangent
  dsimp
  ring

/-- A sharp test including mismatch of the two diagonal damping terms.
No assumption on the sign of the cross covariance is needed here. -/
theorem mismatch_iff (hp : 0 < p) :
    disc (tangent p r q b h u z v g l) < 0 ↔
    p*(b*(p*u+r*z)-g-(h*q*v-l))^2 + b*h*q*(2*p*z+r*v)^2 < b*h*q*(r*v)^2 := by
  rw [disc_identity, ← mul_lt_mul_iff_right₀ hp]
  constructor <;> intro hlt <;> linarith only [hlt]

/-- For nonnegative vertical variance and alignment mixing, the cross
covariance must be negative but smaller in magnitude than r v / p. -/
theorem cross_window (hp : 0 < p) (hr : 0 ≤ r) (hq : 0 < q)
    (hb : 0 < b) (hh : 0 < h) (hv : 0 ≤ v)
    (hd : disc (tangent p r q b h u z v g l) < 0) :
    -(r*v)/p < z ∧ z < 0 := by
  rw [disc_identity] at hd
  have hprod : z * (p*z + r*v) < 0 := by
    by_contra! hn
    exact (not_lt_of_ge (add_nonneg (sq_nonneg _)
      (mul_nonneg (mul_nonneg (by norm_num) (mul_nonneg (mul_nonneg hb.le hh.le) hq.le)) hn))) hd
  have hz : z < 0 := by
    by_contra! hn
    exact (not_lt_of_ge (mul_nonneg hn (add_nonneg (mul_nonneg hp.le hn)
      (mul_nonneg hr hv)))) hprod
  have hij : 0 < p*z + r*v := by
    by_contra! hn
    exact (not_lt_of_ge (mul_nonneg_of_nonpos_of_nonpos hz.le hn)) hprod
  exact ⟨(div_lt_iff₀ hp).mpr (by linarith only [hij]), hz⟩

/-- Full5D wall gains in per-loop mean units have p = 12 r.
The bound changes under rescaling of the two observables. -/
theorem wall_window (hr : 0 < r) (hq : 0 < q) (hb : 0 < b)
    (hh : 0 < h) (hv : 0 ≤ v)
    (hd : disc (tangent (12*r) r q b h u z v g l) < 0) :
    -v/12 < z ∧ z < 0 := by
  have hp : 0 < 12*r := mul_pos (by norm_num) hr
  obtain ⟨hlo, hhi⟩ := cross_window hp hr.le hq hb hh hv hd
  have hlow := (div_lt_iff₀ hp).mp hlo
  have hpos : 0 < r * (12*z + v) := by linarith only [hlow]
  exact ⟨by linarith only [pos_of_mul_pos_right hpos hr.le], hhi⟩

/-- Removing the triangular mixing excludes any oscillatory roots in
this instantaneous projection, even when the damping terms differ. -/
theorem unmixed (hp : 0 < p) (hq : 0 < q) (hb : 0 < b)
    (hh : 0 < h) (hv : 0 ≤ v) :
    0 ≤ disc (tangent p 0 q b h u z v g l) := by
  apply le_of_not_gt
  intro hd
  obtain ⟨hlo, hhi⟩ := cross_window hp le_rfl hq hb hh hv hd
  rw [zero_mul, neg_zero, zero_div] at hlo
  exact (lt_asymm hlo hhi)

/-- A strictly positive definite two-loop covariance in normalized units. -/
theorem witness_positive (x y : ℝ) (hn : x ≠ 0 ∨ y ≠ 0) :
    0 < 289/288*x^2 + 2*(-1/24)*x*y + y^2 := by
  by_cases hx : x = 0
  · rw [hx]
    simpa using sq_pos_of_ne_zero (hn.resolve_left (not_not_intro hx))
  · linarith only [sq_pos_of_ne_zero hx, sq_nonneg (y - x/24)]

/-- Algebraic witness with the wall gain ratio. The normalized constants
are illustrative and do not define an observed lattice equilibrium. -/
theorem witness_roots :
    let M := tangent 1 (1/12) 1 1 1 (289/288) (-1/24) 1 2 2
    Root M ⟨-1, 1/24⟩ ∧ Root M ⟨-1, -1/24⟩ := by
  dsimp
  rw [root_components, root_components]
  norm_num [tangent]

#print axioms root_components
#print axioms root_shape
#print axioms oscillatory_iff
#print axioms damped_iff
#print axioms disc_identity
#print axioms mismatch_iff
#print axioms cross_window
#print axioms wall_window
#print axioms unmixed
#print axioms witness_positive
#print axioms witness_roots

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_oscillatory_iff : NodeMeta :=
  { decl := ``oscillatory_iff,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: 2x2 real block tangent matrix; SCOPE: exact complex-pair iff criterion", "PROVENANCE: lock-introduced (CB-003C, sha256=bf7fe70bb098ac2d)"],
    title := "CB-003C [lock-introduced] — Two-channel living tangent oscillation discriminant criterion",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/TwoChannel.lean" }

def node_cross_window : NodeMeta :=
  { decl := ``cross_window,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: horizontal/vertical plaquette feedback tangent; SCOPE: negative cross-covariance prerequisite", "PROVENANCE: lock-introduced (CB-003C, sha256=bf7fe70bb098ac2d)"],
    title := "CB-003C [lock-introduced] — Cross-coupling window required for two-channel slab oscillation",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/TwoChannel.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.TwoChannel
