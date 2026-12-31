/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.MatchedKick`
- Milestone: `CB-003I` (Matched opposite-kick gap contraction vs drift)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/MatchedKick.lean`, sha256 `079fa1e650adf9060e4a25c765668ffa2b747084d4621b84ddc67ecf58087a5d`)
- Declarations: `7` public + `1` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003I. Sudden kicks at identical microscopic links.

At launch the two outer couplings within a copy are equal. Their raw
mean CLR rate uses the average alignment a and the common load J. The
intact wall degree is d = 6. This is an instantaneous comparison before
any new sweep. The first implemented block already updates the links.
No interval derivative bound, stationary branch or return is assumed
to have been measured by these lemmas.
-/
import Mathlib.Analysis.Calculus.Deriv.MeanValue
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.MatchedKick
open Set
noncomputable section

def rate (R : ℝ → ℝ) (a J d x : ℝ) : ℝ := R x * (a + J) - 2 * x / d

variable {R : ℝ → ℝ} {x h a J d M : ℝ}

/-- At equal wall couplings the alignments of the two walls can differ. -/
theorem mean_rate (l r : ℝ) :
    (rate R l J d x + rate R r J d x) / 2 = rate R ((l + r) / 2) J d x := by
  unfold rate
  ring

/-- The change of the signed normalized gap at launch contains the response
secant and the degree term. Common support still multiplies the secant. -/
theorem launch_secant (hh : 0 < h) (hd : 0 < d) :
    (rate R a J d (x+h) - rate R a J d (x-h)) / (2*h) =
      (R (x+h) - R (x-h)) / (2*h) * (a+J) - 2/d := by
  unfold rate
  field_simp
  ring

/-- Once alignments differ between copies, the increment over the common
alignment calculation is exactly a weighted difference. This identity
compares rates at the same two positions, before any Euler integration. -/
theorem alignment_correction (lo hi l r : ℝ) :
    (rate R r J d hi - rate R l J d lo) - (rate R a J d hi - rate R a J d lo) =
      R hi * (r-a) - R lo * (l-a) := by
  unfold rate
  ring

/-- An upper derivative bound on the kick interval suffices even with a
load error e, provided the worst case stays below the degree term. Apply
separately at each launch. Both displaced rates then point inward relative
to the unpushed rate. This allows a nonzero unpushed rate. -/
theorem inward_relative {e ε : ℝ} (hh : 0 < h)
    (hc : ContinuousOn R (Icc (x-h) (x+h)))
    (hd : ∀ t ∈ Ioo (x-h) (x+h), DifferentiableAt ℝ R t)
    (hb : ∀ t ∈ Ioo (x-h) (x+h), deriv R t ≤ M)
    (hm : 0 ≤ M) (he : |e| ≤ ε) (ha : ε ≤ a+J)
    (hgap : M * (a+J+ε) < 2/d) :
    rate R a (J+e) d (x+h) < rate R a (J+e) d x ∧
      rate R a (J+e) d x < rate R a (J+e) d (x-h) := by
  have hn : 0 ≤ a+(J+e) := by linarith only [ha, (abs_le.mp he).1]
  have hu : a+(J+e) ≤ a+J+ε := by linarith only [(abs_le.mp he).2]
  have hc' : ContinuousOn (rate R a (J+e) d) (Icc (x-h) (x+h)) :=
    (hc.mul continuousOn_const).sub ((continuous_const.mul continuous_id).div_const _).continuousOn
  have hs := strictAntiOn_of_deriv_neg (convex_Icc _ _) hc' (by
    intro t ht
    have hi : t ∈ Ioo (x-h) (x+h) := by simpa using ht
    have df : HasDerivAt (rate R a (J+e) d) (deriv R t * (a+(J+e)) - 2/d) t := by
      apply (((hd t hi).hasDerivAt.mul_const (a+(J+e))).sub
        (((hasDerivAt_id' t).const_mul 2).div_const d)).congr_deriv
      ring
    rw [df.deriv, sub_neg]
    exact (mul_le_mul (hb t hi) hu hn hm).trans_lt hgap)
  have hl := sub_lt_self x hh
  have hr := lt_add_of_pos_right x hh
  have hx : x ∈ Icc (x-h) (x+h) := ⟨hl.le, hr.le⟩
  exact ⟨hs hx (right_mem_Icc.mpr (hl.trans hr).le) hr,
    hs (left_mem_Icc.mpr (hl.trans hr).le) hx hl⟩

private theorem abs_pair (u v : ℝ) :
    max |u+v| |u-v| = |u| + |v| := by
  apply le_antisymm
  · exact max_le (abs_add_le _ _) (by simpa [sub_eq_add_neg] using abs_add_le u (-v))
  · rcases le_total 0 u with hu | hu <;> rcases le_total 0 v with hv | hv
    · rw [abs_of_nonneg hu, abs_of_nonneg hv]
      exact le_max_of_le_left (le_abs_self _)
    · rw [abs_of_nonneg hu, abs_of_nonpos hv, ← sub_eq_add_neg]
      exact le_max_of_le_right (le_abs_self _)
    · rw [abs_of_nonpos hu, abs_of_nonneg hv, show -u + v = -(u-v) by ring]
      exact le_max_of_le_right (neg_le_abs _)
    · rw [abs_of_nonpos hu, abs_of_nonpos hv, ← neg_add]
      exact le_max_of_le_left (neg_le_abs _)

/-- For pushed values p,m and the unpushed value c, the larger absolute
error equals the absolute sum of center drift and paired midpoint bias,
plus half the absolute gap. This also holds for group means. -/
theorem return_identity (p m c x : ℝ) :
    max |p-x| |m-x| = |(c-x) + ((p-c) + (m-c))/2| + |(p-m)/2| := by
  rw [← abs_pair]
  congr 2 <;> ring

/-- A conservative sufficient test uses only an upper bound on center
drift and the two paired displacements. -/
theorem return_margin {p m c δ : ℝ} (hc : |c-x| ≤ δ)
    (hp : max |p-c| |m-c| + δ < h) :
    |p-x| < h ∧ |m-x| < h := by
  constructor
  · exact (abs_sub_le p c x).trans_lt
      ((add_le_add (le_max_left _ _) hc).trans_lt hp)
  · exact (abs_sub_le m c x).trans_lt
      ((add_le_add (le_max_right _ _) hc).trans_lt hp)

/-- Complete coincidence with the unpushed arm can fail the absolute test. -/
theorem common_drift {p m c : ℝ} (hp : p = c) (hm : m = c) (hc : h ≤ |c-x|) :
    p-m = 0 ∧ h ≤ max |p-x| |m-x| := by
  simpa [hp, hm] using hc

#print axioms mean_rate
#print axioms launch_secant
#print axioms alignment_correction
#print axioms inward_relative
#print axioms return_identity
#print axioms return_margin
#print axioms common_drift

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_return_identity : NodeMeta :=
  { decl := ``return_identity,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: CRN-matched triplet release; SCOPE: CB-003I gap/midpoint bookkeeping", "PROVENANCE: lock-introduced (CB-003I, sha256=079fa1e650adf906)"],
    title := "CB-003I [lock-introduced] — Matched opposite-kick gap contraction vs shared midpoint drift identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/MatchedKick.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.MatchedKick
