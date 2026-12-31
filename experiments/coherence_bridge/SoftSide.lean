/-
CB-003G post-lock corollary. E is net curvature on a relaxed test
direction of unit wall norm. A is the bare cost on that same direction,
bounded below by the bare wall cost h. b is the maximum feedback fraction.
No source interval, profile, sample, or dynamical spectrum is certified.
-/
import Mathlib.Topology.Algebra.Ring.Real
import Mathlib.Topology.Order.Basic
import Mathlib.Tactic.Linarith

namespace CoherenceBridge.SoftSide
open Filter Set
open scoped Topology

/-- If the maximum is attained and net curvature is positive on every
tested direction, the maximum is strictly below one. -/
theorem stable_max {X : Type*} {A S : X → ℝ} {b : ℝ}
    (hstable : ∀ v, 0 < A v - S v) (hpos : ∀ v, 0 < A v)
    (hmax : ∃ v, S v = b * A v) : b < 1 := by
  obtain ⟨v, hv⟩ := hmax
  exact (mul_lt_mul_iff_of_pos_right (hpos v)).mp (by
    rw [one_mul, ← hv]
    exact sub_pos.mp (hstable v))

/-- Evaluate the uniform bound on the relaxed direction. The denominator
h can be used without knowing the precise interior correction to A. -/
theorem cost_bound {h A E b : ℝ} (ha : h ≤ A) (hb : b < 1)
    (htest : A - E ≤ b * A) : (1 - b) * h ≤ E := by
  have hle := mul_le_mul_of_nonneg_left ha (sub_nonneg.mpr hb.le)
  linarith only [hle, htest]

/-- Arbitrarily high static cancellation on the strictly stable side,
provided the turn is reached with positive bare wall curvature. -/
theorem near_turn {x : ℝ} {h E A b : ℝ → ℝ}
    (hh : ContinuousAt h x) (he : ContinuousAt E x)
    (hp : 0 < h x) (hz : E x = 0)
    (hr : ∀ᶠ y in 𝓝[>] x, h y ≤ A y ∧ b y < 1 ∧ A y - E y ≤ b y * A y)
    {ε : ℝ} (hε : 0 < ε) :
    ∀ᶠ y in 𝓝[>] x, 1 - ε < b y ∧ b y < 1 := by
  have hlt : E x < ε * h x := hz.trans_lt (mul_pos hε hp)
  have hsmall := he.eventually_lt (continuousAt_const.mul hh) hlt
  have hpos := (continuousAt_const.eventually_lt hh hp)
  filter_upwards [hr, hsmall.filter_mono nhdsWithin_le_nhds,
    hpos.filter_mono nhdsWithin_le_nhds] with y hy hys hyp
  have hyb := lt_of_le_of_lt (cost_bound hy.1 hy.2.1 hy.2.2) hys
  have := (mul_lt_mul_iff_of_pos_right hyp).mp hyb
  exact ⟨by linarith only [this], hy.2.1⟩

end CoherenceBridge.SoftSide

#print axioms CoherenceBridge.SoftSide.stable_max
#print axioms CoherenceBridge.SoftSide.cost_bound
#print axioms CoherenceBridge.SoftSide.near_turn
