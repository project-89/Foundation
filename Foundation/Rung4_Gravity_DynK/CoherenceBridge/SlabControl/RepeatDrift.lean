/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RepeatDrift`
- Milestone: `CB-003K` (Repeat-release midpoint contrast variance identities)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/RepeatDrift.lean`, sha256 `796a720e20b37889c57186fd19557af75d01ae30cffef869f9560d6d5a31c3b9`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003K. Signed midpoint drift of matched microscopic starts.

At one checkpoint, take a contrast between two distinct starts in the
same preparation stratum. Repeat the contrast using new release streams.
These finite identities concern intact observations. They make no
claim about independence, predictability or physical origin.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.RepeatDrift
open Finset

/-- p and m are the two pushed endpoints for a start. A common target x
and a shared additive offset c cancel within a matched pair. -/
theorem midpoint_contrast (p m p' m' x c : ℝ) :
    ((p+m)/2 - x + c) - ((p'+m')/2 - x + c) = ((p-p') + (m-m'))/2 := by
  ring

/-- For two releases of one state, the squared sample mean includes
both the cross product and the observed variance with denominator two. -/
theorem repeat_mean_square (y z : ℝ) :
    ((y+z)/2)^2 = y*z + ((y-z)/2)^2 := by
  ring

variable {ι : Type*} (s : Finset ι) (a b : ι → ℝ)

/-- Each index denotes one matched pair. The reference is the sum
of squares of the two sets of signed contrasts. -/
theorem contrast_identity :
    ∑ i ∈ s, (a i - b i)^2 =
      (∑ i ∈ s, ((a i)^2 + (b i)^2)) - 2 * ∑ i ∈ s, a i * b i := by
  rw [mul_sum, ← sum_sub_distrib]
  apply sum_congr rfl
  intro i _
  ring

/-- Positive agreement is equivalent to less squared disagreement
than the zero-cross-product reference. -/
theorem positive_cross_iff :
    0 < ∑ i ∈ s, a i * b i ↔
      ∑ i ∈ s, (a i - b i)^2 < ∑ i ∈ s, ((a i)^2 + (b i)^2) := by
  rw [contrast_identity]
  constructor <;> intro h <;> linarith only [h]

/-- The normalized agreement lies between −1 and 1 whenever its
denominator is positive. The undivided bound also covers zero data. -/
theorem cross_bound :
    |2 * ∑ i ∈ s, a i * b i| ≤ ∑ i ∈ s, ((a i)^2 + (b i)^2) := by
  rw [mul_sum, abs_le, ← sum_neg_distrib]
  constructor
  · apply sum_le_sum
    intro i _
    linarith only [sq_nonneg (a i + b i)]
  · apply sum_le_sum
    intro i _
    linarith only [sq_nonneg (a i - b i)]

#print axioms midpoint_contrast
#print axioms repeat_mean_square
#print axioms contrast_identity
#print axioms positive_cross_iff
#print axioms cross_bound


/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_contrast_identity : NodeMeta :=
  { decl := ``contrast_identity,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: two-release paired sample; SCOPE: CB-003K drift predictability accounting", "PROVENANCE: lock-introduced (CB-003K, sha256=796a720e20b37889)"],
    title := "CB-003K [lock-introduced] — Repeat-release midpoint contrast variance identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RepeatDrift.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.RepeatDrift
