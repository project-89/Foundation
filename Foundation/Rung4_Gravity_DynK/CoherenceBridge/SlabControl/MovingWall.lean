/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.MovingWall`
- Milestone: `CB-003Q` (Moving-target wall predictor & paired exchange gain)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/MovingWall.lean`, sha256 `5f179aaac7d1b765a4960cd4f62c8d3904c017272b308da28cfcc7c61197ec3b`)
- Declarations: `6` public + `1` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003Q. The two outer walls of the mirrored 11-layer slab. Check the
local predictor only. Its mobility is evaluated at the reference profile.
This is not a dynamical closure, covariance estimate or continuum law.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.MovingWall
noncomputable section

/-- At these walls the degree is six. Check the quotient-rule expression for K/(3 R) with
respect to K using the supplied local response and slope. -/
theorem cost_tangent (x R slope : ℝ) (hr : 0 < R) :
    R * ((R-x*slope)/(3*R^2)) = 1/3 - (x/(3*R))*slope := by
  field_simp

/-- The even and odd equations give the unique two-wall offset from
the reference, conditional on a nonsingular mirrored wall block. -/
theorem conditioned (a b l r u v : ℝ) (hp : 0 < a+b) (hm : 0 < a-b) :
    (a*l + b*r = u ∧ b*l + a*r = v) ↔
      (l+r = (u+v)/(a+b) ∧ l-r = (u-v)/(a-b)) := by
  rw [eq_div_iff hp.ne', eq_div_iff hm.ne']
  constructor <;> rintro ⟨h, g⟩ <;> constructor <;> linarith

def d : ℝ := 3/64

/-- Errors about the predicted target for either wall parity.
The gain includes the reference mobility and the parity eigenvalue. -/
def live (q e s : ℝ) := e + d * (-q*e - (e-s))
def slow (e s : ℝ) := s + d * (e-s)

theorem unpaired (q e : ℝ) (hq : 0 < q) (small : q ≤ 1) :
    0 < 1-d*q ∧ 1-d*q < 1 ∧ e + d*(-q*e) = (1-d*q)*e := by
  unfold d
  refine ⟨by linarith, by linarith, by ring⟩

theorem exchange_step (q e s : ℝ) :
    live q e s + slow e s = e+s-d*q*e ∧
    live q e s - slow e s = (1-2*d)*(e-s)-d*q*e := by
  unfold live slow
  constructor <;> ring

private theorem upper (q e s M : ℝ) (hq : 0 < q) (small : q ≤ 1)
    (hm : 0 ≤ M) (he : e ≤ M) (hs : s ≤ M) :
    live q (live q e s) (slow e s) ≤ (1-d^2*q)*M ∧
    slow (live q e s) (slow e s) ≤ (1-d^2*q)*M := by
  have c : 0 ≤ 1-d*(1+q) := by unfold d; linarith
  have hl : live q e s ≤ (1-d*q)*M := by
    unfold live
    linarith [mul_nonneg c (sub_nonneg.mpr he),
      mul_nonneg (show 0 ≤ d by unfold d; norm_num) (sub_nonneg.mpr hs)]
  have ht : slow e s ≤ M := by unfold slow d; linarith
  have hw : live q e s ≤ M := by
    unfold d at hl
    linarith [mul_nonneg hq.le hm]
  constructor
  · have h := mul_nonneg c (sub_nonneg.mpr hw)
    unfold live
    unfold d at *
    unfold live at h
    unfold d at h
    linarith [mul_nonneg hq.le hm]
  · unfold slow
    unfold d at *
    unfold slow d at ht
    linarith

/-- For a held forecast target, both errors contract in two simultaneous
steps even though a partner at zero lag can sit still for one step. -/
theorem exchange_bound (q e s M : ℝ) (hq : 0 < q) (small : q ≤ 1)
    (he : |e| ≤ M) (hs : |s| ≤ M) :
    0 < 1-d^2*q ∧ 1-d^2*q < 1 ∧
    |live q (live q e s) (slow e s)| ≤ (1-d^2*q)*M ∧
    |slow (live q e s) (slow e s)| ≤ (1-d^2*q)*M := by
  have hm := (abs_nonneg e).trans he
  obtain ⟨h₁,h₂⟩ := upper q e s M hq small hm (le_trans (le_abs_self _) he)
    (le_trans (le_abs_self _) hs)
  obtain ⟨h₃,h₄⟩ := upper q (-e) (-s) M hq small hm (le_trans (neg_le_abs _) he)
    (le_trans (neg_le_abs _) hs)
  refine ⟨?_, ?_, abs_le.mpr ⟨?_, h₁⟩, abs_le.mpr ⟨?_, h₂⟩⟩
  · unfold d; linarith
  · unfold d; linarith
  · unfold live slow at *
    linarith
  · unfold slow live at *
    linarith

/-- A and B are the two repeat errors with their own interior.
Swapping just the additive interior contribution changes the errors
by opposite amounts. A common displacement gives zero advantage. -/
theorem paired_gain (A B δ : ℝ) :
    ((A+δ)^2+(B-δ)^2)/2 - (A^2+B^2)/2 = (A-B+δ)*δ := by ring

#print axioms cost_tangent
#print axioms conditioned
#print axioms unpaired
#print axioms exchange_step
#print axioms exchange_bound
#print axioms paired_gain

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_paired_gain : NodeMeta :=
  { decl := ``paired_gain,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: mirrored 11-layer moving-target predictor; SCOPE: CB-003Q predictor algebra", "PROVENANCE: lock-introduced (CB-003Q, sha256=5f179aaac7d1b765)"],
    title := "CB-003Q [lock-introduced] — Paired elastic-exchange gain on moving-target wall predictor",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MovingWall.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.MovingWall
