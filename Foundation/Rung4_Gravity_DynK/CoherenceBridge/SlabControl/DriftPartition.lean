/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.DriftPartition`
- Milestone: `CB-003K` (Deterministic within-state/matched/shared drift split)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/DriftPartition.lean`, sha256 `f007c8df7e40963cac91bf97d9bbdeefcaae2413e5e6f85f352470f3910bae69`)
- Declarations: `4` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003K supplementary accounting. For one matched pair of preparations
let a,b be two signed midpoint outcomes of one state and c,d those of
the other. All statements are deterministic. Interpreting the terms in
expectation requires assumptions about how the starts and releases
were sampled, and the cross products may have either sign.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Mathlib.Tactic.Linarith
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.DriftPartition
noncomputable section

def energy (a b c d : ℝ) := (a^2+b^2+c^2+d^2)/4

def withinState (a b c d : ℝ) := ((a-b)^2+(c-d)^2)/4

def matched (a b c d : ℝ) := (a-c)*(b-d)/2

def shared (a b c d : ℝ) := (a*d+c*b)/2

theorem partition (a b c d : ℝ) :
    energy a b c d = withinState a b c d + matched a b c d + shared a b c d := by
  unfold energy withinState matched shared
  ring

/-- The same-state predictor may reduce squared error relative to
swapping identities. This gain equals twice the matched term. -/
theorem swap_gain (a b c d : ℝ) :
    ((a-d)^2+(c-b)^2)/2 - ((a-b)^2+(c-d)^2)/2 = 2*matched a b c d := by
  unfold matched
  ring

/-- Adding a common offset leaves the release and matched terms alone. -/
theorem offset (a b c d k : ℝ) :
    withinState (a+k) (b+k) (c+k) (d+k) = withinState a b c d ∧
    matched (a+k) (b+k) (c+k) (d+k) = matched a b c d := by
  unfold withinState matched
  constructor <;> ring

#print axioms partition
#print axioms swap_gain
#print axioms offset

/-- For a nonempty collection of observed errors with attained extremes,
a common subtraction can place them all strictly inside the target
exactly when their spread is smaller than the full interval. The choice
in the reverse direction uses outcomes and is not a prediction. -/
theorem common_correction {ι : Type*} (e : ι → ℝ) (lo hi : ι) (h : ℝ)
    (lower : ∀ i, e lo ≤ e i) (upper : ∀ i, e i ≤ e hi) :
    (∃ k : ℝ, ∀ i, |e i - k| < h) ↔ e hi - e lo < 2*h := by
  constructor
  · rintro ⟨k, hk⟩
    linarith only [(abs_lt.mp (hk hi)).2, (abs_lt.mp (hk lo)).1]
  · intro width
    refine ⟨(e hi + e lo)/2, fun i => abs_lt.mpr ⟨?_, ?_⟩⟩
    · linarith only [width, lower i]
    · linarith only [width, upper i]

#print axioms common_correction

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_partition : NodeMeta :=
  { decl := ``partition,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: deterministic sample decomposition; SCOPE: post-lock CB-003K diagnostic", "PROVENANCE: post-lock (CB-003K, sha256=f007c8df7e40963c)"],
    title := "CB-003K [post-lock] — Exact partition of repeat drift into within-state, matched & shared parts",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/DriftPartition.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.DriftPartition
