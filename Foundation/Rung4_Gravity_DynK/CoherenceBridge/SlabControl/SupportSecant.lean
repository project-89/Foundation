/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SupportSecant`
- Milestone: `CB-003N` (One-step support ablation secant decomposition)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SupportSecant.lean`, sha256 `dec299fdbbe3a6147a90503de1839ac9e3078a81658767d187df7e913a34e2b2`)
- Declarations: `3` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003N. Support ablation before the first coupling step. The two
gauge alignments at opposite kicks may differ. At each kick the
supported and unsupported copies must share that alignment.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.SupportSecant
noncomputable section

def drive (r c degreeTerm j : ℝ) := r * (c+j) - degreeTerm
def stiffness (low high h : ℝ) := (low-high)/(2*h)

theorem shift (r c g j : ℝ) :
    drive r c g j - drive r c g 0 = j*r := by
  unfold drive
  ring

theorem slope_change (rl rh cl ch gl gh h j : ℝ) :
    stiffness (drive rl cl gl j) (drive rh ch gh j) h -
      stiffness (drive rl cl gl 0) (drive rh ch gh 0) h =
    j*(rl-rh)/(2*h) := by
  unfold drive stiffness
  ring

/-- Positive load increases common drive but reduces this instantaneous
symmetric restoring slope when response increases over the kick. -/
theorem shift_and_soften {r rl rh h j : ℝ} (c g cl ch gl gh : ℝ)
    (hr : 0 < r) (hresp : rl < rh) (hh : 0 < h) (hj : 0 < j) :
    drive r c g 0 < drive r c g j ∧
    stiffness (drive rl cl gl j) (drive rh ch gh j) h <
      stiffness (drive rl cl gl 0) (drive rh ch gh 0) h := by
  constructor
  · rw [← sub_pos, shift]
    exact mul_pos hj hr
  · rw [← sub_neg, slope_change]
    exact div_neg_of_neg_of_pos (mul_neg_of_pos_of_neg hj (sub_neg.mpr hresp))
      (mul_pos (by norm_num) hh)

#print axioms shift
#print axioms slope_change
#print axioms shift_and_soften

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_shift_and_soften : NodeMeta :=
  { decl := ``shift_and_soften,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: support ON vs OFF secant; SCOPE: CB-003N ablation accounting", "PROVENANCE: lock-introduced (CB-003N, sha256=dec299fdbbe3a614)"],
    title := "CB-003N [lock-introduced] — One-step support ablation secant shift-and-soften decomposition",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SupportSecant.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.SupportSecant
