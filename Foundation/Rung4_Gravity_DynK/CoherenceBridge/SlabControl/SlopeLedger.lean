/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SlopeLedger`
- Milestone: `CB-003N` (Per-trajectory closing-rate telescope along wall paths)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/SlopeLedger.lean`, sha256 `277a5d741c6d5f2da3d9e6e598ab215a7b9331db0a80f0fbfccdc71567d03216`)
- Declarations: `2` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003N post-lock supplement. The labels lo and hi follow the launch
kicks even if the paths cross. Evaluate each response at its own wall.
This splits the measured return along the realized trajectories. Removing
the support can change every term through the subsequent motion.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.SlopeLedger
open Finset
noncomputable section

def rate (c r x J g : ℝ) := (c + J) * r - g * x

/-- Degree, response, alignment and direct support terms in the closing rate. -/
theorem closing_rate (cl ch rl rh xl xh J g : ℝ) :
    rate cl rl xl J g - rate ch rh xh J g =
      g * (xh - xl) - ((ch + cl) / 2) * (rh - rl)
        - ((rh + rl) / 2) * (ch - cl) - J * (rh - rl) := by
  unfold rate
  ring

/-- A constant Euler step converts the loss of signed gap per unit time
into the mean closing rate divided by the initial gap. The recurrence
requires unclipped updates. -/
theorem accumulated (gap L : ℕ → ℝ) {h dt : ℝ} {N : ℕ}
    (hh : 0 < h) (hd : 0 < dt) (hn : 0 < N) (start : gap 0 = 2*h)
    (step : ∀ i < N, gap (i+1) = gap i - dt * L i) :
    (1 - gap N / (2*h)) / (N*dt) = (∑ i ∈ range N, L i) / (2*h*N) := by
  have total : gap N - gap 0 = -(dt * ∑ i ∈ range N, L i) := by
    rw [← sum_range_sub gap N, mul_sum, ← sum_neg_distrib]
    apply sum_congr rfl
    intro i hi
    rw [step i (mem_range.mp hi)]
    ring
  have hN : (0 : ℝ) < N := by exact_mod_cast hn
  rw [sub_eq_iff_eq_add.mp total, start]
  field_simp
  ring

#print axioms closing_rate
#print axioms accumulated

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_accumulated : NodeMeta :=
  { decl := ``accumulated,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: discrete telescoping sum; SCOPE: post-lock CB-003N diagnostic", "PROVENANCE: post-lock (CB-003N, sha256=277a5d741c6d5f2d)"],
    title := "CB-003N [post-lock] — Per-trajectory closing-rate telescope along realized wall paths",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SlopeLedger.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.SlopeLedger
