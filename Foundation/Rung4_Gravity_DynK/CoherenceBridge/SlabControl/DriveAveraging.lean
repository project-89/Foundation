/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.DriveAveraging`
- Milestone: `CB-003L` (Sweep averaging & simultaneous elastic exchange step)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/DriveAveraging.lean`, sha256 `70f974a02afe0ff5341e7916cc4b7eb3638d7b9096edb86ec88ec9d766d1a64e`)
- Declarations: `7` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003L. Fixed-block sampling and one unclipped, simultaneous Euler substep.

The finite averages describe uniform choice over masks for a given block.
No assumptions about independence of the sweeps are needed. Feedback can
alter later blocks, so the comparison does not establish pathwise recovery.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.IntervalCases
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.DriveAveraging
open Finset
noncomputable section

def thin (x : ℕ → ℝ) (i : ℕ) := (x i + x (9-i) + x (8+i) + x (17-i))/4

def full (x : ℕ → ℝ) := (∑ j ∈ range 16, x (j+1))/16

def masks (q : ℕ → ℝ) := (q 1 + q 2 + q 3 + q 4)/4

/-- The mean sample position is the block center for every mask. -/
theorem centered (i : ℕ) (lo : 1 ≤ i) (hi : i ≤ 4) :
    thin (fun j => (j : ℝ)) i = 17/2 := by
  interval_cases i <;> norm_num [thin]

/-- Every one of the sixteen positions has the same weight across masks. -/
theorem mask_mean (x : ℕ → ℝ) : masks (thin x) = full x := by
  norm_num [masks, thin, full, sum_range_succ]
  ring

/-- For any fixed reference, using the block mean removes exactly the
conditional variance due to mask choice in this scalar squared error. -/
theorem mask_variance (x : ℕ → ℝ) (r : ℝ) :
    masks (fun i => (thin x i - r)^2) =
      (full x - r)^2 + masks (fun i => (thin x i - full x)^2) := by
  rw [← mask_mean]
  unfold masks
  ring

def fast (d k s f : ℝ) := k + d*(f - (k-s))
def slow (d k s : ℝ) := s + d*(k-s)

/-- Internal exchange cancels from the sum. The original drive remains. -/
theorem sum_step (d k s f : ℝ) :
    fast d k s f + slow d k s = k + s + d*f := by
  unfold fast slow
  ring

/-- This gap is between the live coupling and its own auxiliary coordinate,
not between the oppositely pushed copies. -/
theorem gap_step (d k s f : ℝ) :
    fast d k s f - slow d k s = (1-2*d)*(k-s) + d*f := by
  unfold fast slow
  ring

/-- At the study substep, pure exchange shrinks the gap and leaves every
common value fixed. There is no preferred target in the exchange term. -/
theorem exchange (k s : ℝ) :
    fast (3/64) k s 0 - slow (3/64) k s = (29/32)*(k-s) ∧
    fast (3/64) k k 0 = k ∧ slow (3/64) k k = k := by
  unfold fast slow
  constructor
  · ring
  · constructor <;> ring

/-- Quadratic decrease under pure exchange, relative to any common origin.
This norm is a diagnostic, with no physical energy assignment. -/
theorem exchange_norm (d k s r : ℝ) :
    (fast d k s 0 - r)^2 + (slow d k s - r)^2 =
      (k-r)^2 + (s-r)^2 - 2*d*(1-d)*(k-s)^2 := by
  unfold fast slow
  ring

#print axioms centered
#print axioms mask_mean
#print axioms mask_variance
#print axioms sum_step
#print axioms gap_step
#print axioms exchange
#print axioms exchange_norm

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_exchange_norm : NodeMeta :=
  { decl := ``exchange_norm,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: 16-sweep averaging + elastic partner; SCOPE: CB-003L step accounting (strict contraction requires 0 < d < 1 and k ≠ s)", "PROVENANCE: lock-introduced (CB-003L, sha256=70f974a02afe0ff5)"],
    title := "CB-003L [lock-introduced] — Pure elastic partner exchange quadratic norm identity (strict contraction for 0 < d < 1 and k ≠ s)",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/DriveAveraging.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.DriveAveraging
