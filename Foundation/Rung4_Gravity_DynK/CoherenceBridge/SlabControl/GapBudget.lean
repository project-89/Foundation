/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.GapBudget`
- Milestone: `CB-003I` (Euler gap-change bare-vs-alignment decomposition)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/GapBudget.lean`, sha256 `afbbbdc9b0bb3c3d715a79384087d9b99e18e7975cddcb91378bf0ec61d13ab7`)
- Declarations: `4` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003I, supplementary calculation after lock.

Follow the same outer wall in two copies while both update by raw Euler
steps. All arguments use the values just before the step. A bound or
deletion that changes a step breaks the recurrence. For two outer walls
apply the identity separately, then average. Nonlinear response is
evaluated at each wall's own coupling.

The split is a symmetric algebraic identity on realized paths. Both
contributions can depend on the full history of both observables.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.GapBudget
open Finset
noncomputable section

def rate (R : ℝ → ℝ) (J d x a : ℝ) : ℝ :=
  R x * (a + J) - 2 * x / d

/-- Difference at the current mean alignment, including the degree term. -/
def responsePart (R : ℝ → ℝ) (J d p m ap am : ℝ) : ℝ :=
  (R p - R m) * ((ap + am) / 2 + J) - 2 * (p - m) / d

/-- Difference of the alignments times the mean response. -/
def alignmentPart (R : ℝ → ℝ) (p m ap am : ℝ) : ℝ :=
  (R p + R m) * (ap - am) / 2

theorem rate_difference (R : ℝ → ℝ) (J d p m ap am : ℝ) :
    rate R J d p ap - rate R J d m am =
      responsePart R J d p m ap am + alignmentPart R p m ap am := by
  unfold rate responsePart alignmentPart
  ring

/-- The two integrated terms account for the entire signed gap change.
The step lengths and alignments may vary at every step. -/
theorem total_change {R : ℝ → ℝ} {J d : ℝ} {p m ap am dt : ℕ → ℝ} {n : ℕ}
    (hp : ∀ i < n, p (i+1) = p i + dt i * rate R J d (p i) (ap i))
    (hm : ∀ i < n, m (i+1) = m i + dt i * rate R J d (m i) (am i)) :
    (p n - m n) - (p 0 - m 0) =
      (∑ i ∈ range n, dt i * responsePart R J d (p i) (m i) (ap i) (am i)) +
      (∑ i ∈ range n, dt i * alignmentPart R (p i) (m i) (ap i) (am i)) := by
  rw [← sum_range_sub (fun i => p i - m i) n, ← sum_add_distrib]
  apply sum_congr rfl
  intro i hi
  have ht := mem_range.mp hi
  rw [hp i ht, hm i ht, ← mul_add, ← rate_difference]
  ring

variable {start finish C A h : ℝ}

/-- C and A are the integrated contributions. The identity applies also
to averages with a common push magnitude. -/
theorem normalized_gain (hh : 0 < h) (hs : start = 2*h)
    (ht : finish - start = C + A) :
    finish / (2*h) = 1 + C / (2*h) + A / (2*h) := by
  have hn : 2*h ≠ 0 := (mul_pos (by norm_num) hh).ne'
  rw [show finish = 2*h + C + A by linarith only [hs, ht],
      add_div, add_div, div_self hn]

/-- A reduction of the signed gap can still reverse the order and increase
the absolute gap. The lower bound excludes that overshoot. -/
theorem contraction_iff (hh : 0 < h) (hs : start = 2*h)
    (ht : finish - start = C + A) :
    |finish / (2*h)| < 1 ↔ -4*h - C < A ∧ A < -C := by
  have hd : 0 < 2*h := mul_pos (by norm_num) hh
  rw [abs_lt, lt_div_iff₀ hd, div_lt_iff₀ hd]
  constructor <;> rintro ⟨hl, hu⟩ <;> constructor <;> linarith only [hl, hu, hs, ht]

#print axioms rate_difference
#print axioms total_change
#print axioms normalized_gain
#print axioms contraction_iff

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_contraction_iff : NodeMeta :=
  { decl := ``contraction_iff,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: discrete Euler gap ledger; SCOPE: post-lock CB-003I accounting", "PROVENANCE: post-lock (CB-003I, sha256=afbbbdc9b0bb3c3d)"],
    title := "CB-003I [post-lock] — Euler gap-change bare-vs-alignment contraction condition",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/GapBudget.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.GapBudget
