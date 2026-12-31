/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RepeatHold`
- Milestone: `CB-003O` (Joint two-repeat hold bounds vs pooled single rates)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/RepeatHold.lean`, sha256 `2a2f39691a883a54b1fb52aece9ed91a5efd2de9db1dee168619467982fee0f1`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003O. Reliability of two releases from the same microscopic start.

p i is the chance that both push directions stay in range throughout
the late window in one repeat. j i is the chance both repeats pass.
The hypothesis j i = (p i)^2 assumes identical, independent repeats
conditional on i. It requires no independence across times or pushes.
These are model probabilities. The last identity concerns counts.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.RepeatHold
open Finset
noncomputable section

variable {ι : Type*} (s : Finset ι) (w p j : ι → ℝ)

def avg (s : Finset ι) (w f : ι → ℝ) := ∑ i ∈ s, w i * f i

def variance := avg s w (fun i => (p i - avg s w p)^2)

/-- Squaring the pooled chance misses variation across starting states. -/
theorem pooled (total : ∑ i ∈ s, w i = 1) (ind : ∀ i ∈ s, j i = (p i)^2) :
    avg s w j = (avg s w p)^2 + variance s w p := by
  let m := avg s w p
  have expand : variance s w p =
      avg s w j - 2*m * avg s w p + m^2 * ∑ i ∈ s, w i := by
    change (∑ i ∈ s, w i * (p i - m)^2) = _
    unfold avg
    rw [mul_sum, mul_sum, ← sum_sub_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i hi
    rw [ind i hi]
    ring
  rw [expand, total]
  dsimp only [m]
  ring

theorem bounds (hw : ∀ i ∈ s, 0 ≤ w i) (total : ∑ i ∈ s, w i = 1)
    (hp : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1) (ind : ∀ i ∈ s, j i = (p i)^2) :
    (avg s w p)^2 ≤ avg s w j ∧ avg s w j ≤ avg s w p := by
  constructor
  · rw [pooled s w p j total ind]
    exact le_add_of_nonneg_right (sum_nonneg fun i hi =>
      mul_nonneg (hw i hi) (sq_nonneg (p i - avg s w p)))
  · apply sum_le_sum
    intro i hi
    rw [ind i hi, sq]
    exact mul_le_mul_of_nonneg_left
      (mul_le_of_le_one_right (hp i hi).1 (hp i hi).2) (hw i hi)

/-- A necessary and a sufficient single-repeat criterion for the joint target. -/
theorem target (hw : ∀ i ∈ s, 0 ≤ w i) (total : ∑ i ∈ s, w i = 1)
    (hp : ∀ i ∈ s, 0 ≤ p i ∧ p i ≤ 1) (ind : ∀ i ∈ s, j i = (p i)^2) :
    (3/4 ≤ avg s w j → 3/4 ≤ avg s w p) ∧
    (3/4 ≤ (avg s w p)^2 → 3/4 ≤ avg s w j) := by
  obtain ⟨lo, hi⟩ := bounds s w p j hw total hp ind
  exact ⟨fun h => h.trans hi, fun h => h.trans lo⟩

/-- Exactly one repeat succeeds with conditional chance 2 p (1-p). -/
theorem exactly_one (ind : ∀ i ∈ s, j i = (p i)^2) :
    avg s w (fun i => 2 * p i * (1 - p i)) = 2 * (avg s w p - avg s w j) := by
  unfold avg
  rw [← sum_sub_distrib, mul_sum]
  apply sum_congr rfl
  intro i hi
  rw [ind i hi]
  ring

def count (s : Finset ι) (pass : ι → Bool) := ∑ i ∈ s, (pass i).toNat

/-- Observed total successes equal twice the joint count plus the split count.
No distribution or independence hypothesis enters this sample criterion. -/
theorem observed (a b : ι → Bool) :
    24 ≤ count s (fun i => a i && b i) ↔
    48 + count s (fun i => a i != b i) ≤ count s a + count s b := by
  have h : count s a + count s b =
      2 * count s (fun i => a i && b i) + count s (fun i => a i != b i) := by
    unfold count
    rw [mul_sum, ← sum_add_distrib, ← sum_add_distrib]
    apply sum_congr rfl
    intro i _
    dsimp only
    cases a i <;> cases b i <;> decide
  rw [h, Nat.add_le_add_iff_right]
  omega

#print axioms pooled
#print axioms bounds
#print axioms target
#print axioms exactly_one
#print axioms observed

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_bounds : NodeMeta :=
  { decl := ``bounds,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: binary indicator coupling; SCOPE: CB-003O repeat-hold accounting", "PROVENANCE: lock-introduced (CB-003O, sha256=2a2f39691a883a54)"],
    title := "CB-003O [lock-introduced] — Joint two-repeat hold probability bounds vs pooled single rates",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RepeatHold.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.RepeatHold
