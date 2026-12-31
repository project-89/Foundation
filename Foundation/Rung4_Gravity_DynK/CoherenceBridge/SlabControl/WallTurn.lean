/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.WallTurn`
- Milestone: `CB-003F` (Finite-time wall detachment below equilibrium target)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/WallTurn.lean`, sha256 `839992d0b2365eed1a27d13bd97379c69a95a7f0454f82365f31c9c8843002fd`)
- Declarations: `8` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003F. One coordinate of the living CLR on a fixed active graph.
The alignment c and the response R can vary along a run. The degree r
is fixed until disconnection. Time is in CLR units.

The lower bounds, continued alignment deficit, sign of the covariance
and positive stiffness test are hypotheses. No particular spline,
Monte Carlo mean, graph lifetime or critical thickness is proved here.
-/
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.Calculus.LocalExtr.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.WallTurn
noncomputable section

def target (R : ℝ → ℝ) (r k : ℝ) := 2*k / (r*R k)
def drift (R : ℝ → ℝ) (r k c : ℝ) := c*R k - 2*k/r

variable {R : ℝ → ℝ} {r k c m : ℝ}

theorem factor (hr : 0 < r) (hR : 0 < R k) (c : ℝ) :
    drift R r k c = R k * (c - target R r k) := by
  unfold drift target
  field_simp

theorem target_slope {v : ℝ} (hr : 0 < r) (hR : 0 < R k)
    (hv : HasDerivAt R v k) :
    HasDerivAt (target R r) (2*(R k-k*v)/(r*(R k)^2)) k := by
  have hd := ((hasDerivAt_id k).const_mul (2 : ℝ)).fun_div
    (hv.const_mul r) (mul_pos hr hR).ne'
  convert hd using 1
  simp only [id_eq]
  field_simp

/-- Even a single substep has strictly negative drift when the alignment
falls below a lower bound on the required alignment. -/
theorem below_target (hr : 0 < r) (hR : 0 < R k)
    (hm : m ≤ target R r k) (hc : c < m) : drift R r k c < 0 := by
  rw [factor hr hR]
  exact mul_neg_of_pos_of_neg hR (sub_neg.mpr (hc.trans_le hm))

/-- While the path remains active, an Euler update loses at least
h Rmin ε whenever the alignment deficit is at least ε. The inequality
permits clamping to zero and removal of disconnected coordinates. -/
theorem step_loss {k' h Rmin ε : ℝ} (hr : 0 < r) (hh : 0 < h)
    (hpos : 0 < Rmin) (hR : Rmin ≤ R k) (he : 0 < ε)
    (hm : m ≤ target R r k) (hc : c ≤ m-ε)
    (hstep : k' ≤ max 0 (k+h*drift R r k c)) (hlive : 0 < k') :
    k' ≤ k - h*(Rmin*ε) := by
  have hp := hpos.trans_le hR
  have hl : Rmin*ε ≤ R k*(target R r k-c) :=
    (mul_le_mul_of_nonneg_right hR he.le).trans
      (mul_le_mul_of_nonneg_left (by linarith only [hc, hm]) hp.le)
  have hs := (le_max_iff.mp hstep).resolve_left (not_le.mpr hlive)
  rw [factor hr hp] at hs
  linarith only [hs, mul_le_mul_of_nonneg_left hl hh.le]

/-- A persistent deficit forces exit by step n. Bounds are needed only
on substeps whose initial coordinate exceeds the active cutoff. -/
theorem finite_exit {x a : ℕ → ℝ} {n : ℕ} {cut h Rmin ε : ℝ}
    (hr : 0 < r) (hh : 0 < h) (hcut : 0 ≤ cut) (hpos : 0 < Rmin) (he : 0 < ε)
    (hb : ∀ j < n, cut < x j →
      Rmin ≤ R (x j) ∧ m ≤ target R r (x j) ∧ a j ≤ m-ε ∧
      x (j+1) ≤ max 0 (x j+h*drift R r (x j) (a j)))
    (horizon : x 0 - cut ≤ (n : ℝ)*(h*(Rmin*ε))) :
    ∃ j ≤ n, x j ≤ cut := by
  by_contra! hsurv
  have drop (j : ℕ) (hj : j ≤ n) : x j ≤ x 0 - (j : ℝ)*(h*(Rmin*ε)) := by
    induction j with
    | zero => simp
    | succ j ih =>
      have hjn : j < n := hj
      obtain ⟨hR, hm, hc, hs⟩ := hb j hjn (hsurv j hjn.le)
      have hl := step_loss hr hh hpos hR he hm hc hs (hcut.trans_lt (hsurv (j+1) hj))
      rw [Nat.cast_succ]
      linarith only [hl, ih hjn.le]
  linarith only [drop n le_rfl, hsurv n le_rfl, horizon]

variable {B S slope : ℝ}

/-- S is the feedback curvature in the wall coordinate alone. A nonpositive
bare curvature cannot yield strictly positive curvature in that direction. -/
theorem diagonal_obstruction (hB : 0 < B) (hS : 0 ≤ S) (hd : slope ≤ 0) :
    B*slope-S ≤ 0 :=
  sub_nonpos.mpr ((mul_nonpos_of_nonneg_of_nonpos hB.le hd).trans hS)

/-- Evaluating a uniform cancellation bound on a single wall direction
already constrains b when the bare wall stiffness is positive. -/
theorem wall_lower_bound {b : ℝ} (hB : 0 < B) (hd : 0 < slope)
    (hbound : S ≤ b*(B*slope)) : S/(B*slope) ≤ b :=
  (div_le_iff₀ (mul_pos hB hd)).mpr hbound

/-- At a stationary wall with strictly positive net diagonal stiffness,
the target slope is positive. Equality to an interval lower bound is
impossible in the interior because a differentiable local minimum has
zero slope. No uniqueness of the minimum is required. -/
theorem stationary_wall {lo hi : ℝ} (hr : 0 < r) (hR : 0 < R k)
    (hB : 0 < B) (hS : 0 ≤ S) (hstiff : 0 < B*slope-S)
    (hd : HasDerivAt (target R r) slope k)
    (hk : k ∈ Set.Ioo lo hi)
    (hmin : ∀ t ∈ Set.Ioo lo hi, m ≤ target R r t)
    (heq : drift R r k c = 0) :
    0 < slope ∧ m < c := by
  have hp : 0 < slope := lt_of_not_ge fun h =>
    (not_le.mpr hstiff) (diagonal_obstruction hB hS h)
  rw [factor hr hR] at heq
  have hc := sub_eq_zero.mp ((mul_eq_zero.mp heq).resolve_left hR.ne')
  refine ⟨hp, ?_⟩
  rw [hc]
  refine lt_of_le_of_ne (hmin k hk) fun h =>
    hp.ne' ((show IsLocalMin (target R r) k from ?_).hasDerivAt_eq_zero hd)
  have hm : IsMinOn (target R r) (Set.Ioo lo hi) k :=
    fun t ht => h ▸ hmin t ht
  exact hm.isLocalMin (Ioo_mem_nhds hk.1 hk.2)

#print axioms factor
#print axioms target_slope
#print axioms below_target
#print axioms step_loss
#print axioms finite_exit
#print axioms diagonal_obstruction
#print axioms wall_lower_bound
#print axioms stationary_wall

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_finite_exit : NodeMeta :=
  { decl := ``finite_exit,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: scalar living wall dynamics; SCOPE: CB-003F finite-duration detachment", "PROVENANCE: lock-introduced (CB-003F, sha256=839992d0b2365eed)"],
    title := "CB-003F [lock-introduced] — Finite-time wall detachment bound below local equilibrium target",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WallTurn.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.WallTurn
