/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.RateFilter`
- Milestone: `CB-003M` (DC-preserving discrete rate filter & reversal damping)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/RateFilter.lean`, sha256 `d8d650dd3ec969970c1e7c6326fa1ea758468152e6d5f6045ae04be38acaec28`)
- Declarations: `8` public + `2` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003M. Filter one prescribed scalar drive before moving the coupling.
On an unclipped substep the coupling changes by (3/64) times the new
rate. Launch with zero rate. Input bounds and attenuation concern this
filter alone. Feedback through the evolving lattice can change its drive.
-/
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.RateFilter
open Filter Topology
noncomputable section

def q : ℝ := 127/128

def step (v f : ℝ) : ℝ := q*v + (1-q)*f

def run (f : ℕ → ℝ) (v : ℝ) : ℕ → ℝ
  | 0 => v
  | n+1 => step (run f v n) (f n)

private theorem qpos : 0 < q := by norm_num [q]
private theorem qlt : q < 1 := by norm_num [q]

/-- A steady input is a fixed point of the rate update. -/
theorem steady (f : ℝ) : step f f = f := by
  unfold step
  ring

/-- Initial discrepancies decay geometrically for the same incoming drive. -/
theorem contraction (f : ℕ → ℝ) (v w : ℝ) (n : ℕ) :
    run f v n - run f w n = q^n * (v-w) := by
  induction n with
  | zero => simp [run]
  | succ n ih =>
    rw [run, run, pow_succ, show ∀ x y z, step x z - step y z = q*(x-y) by
        intro x y z; unfold step; ring, ih]
    ring

/-- No amplification of a uniform input bound that includes the initial rate. -/
theorem peak_bound (f : ℕ → ℝ) (v B : ℝ) (n : ℕ) (hv : |v| ≤ B)
    (hf : ∀ i < n, |f i| ≤ B) : |run f v n| ≤ B := by
  induction n with
  | zero => exact hv
  | succ n ih =>
    rw [run, step]
    apply (abs_add_le _ _).trans
    rw [abs_mul, abs_mul, abs_of_pos qpos, abs_of_pos (sub_pos.mpr qlt)]
    have a := mul_le_mul_of_nonneg_left
      (ih (fun i hi => hf i (Nat.lt_succ_of_lt hi))) qpos.le
    have b := mul_le_mul_of_nonneg_left (hf n (Nat.lt_succ_self n)) (sub_nonneg.mpr qlt.le)
    linarith only [a,b]

/-- Exact response, including the startup transient for v = 0. -/
theorem constant (v a : ℝ) (n : ℕ) :
    run (fun _ => a) v n = a + q^n * (v-a) := by
  induction n with
  | zero => simp [run]
  | succ n ih => rw [run, step, ih, pow_succ]; ring

/-- Tracking error vanishes under a sustained input of either sign. -/
theorem zero_drag (v a : ℝ) :
    Tendsto (fun n => run (fun _ => a) v n - a) atTop (𝓝 0) := by
  have decay := tendsto_pow_atTop_nhds_zero_of_lt_one qpos.le qlt
  simpa only [constant, add_sub_cancel_left, zero_mul] using decay.mul_const (v-a)

/-- The coupling increment per unclipped substep tends to the original increment. -/
theorem steady_increment (a : ℝ) :
    Tendsto (fun n => (3/64 : ℝ) * run (fun _ => a) 0 (n+1))
      atTop (𝓝 ((3/64 : ℝ)*a)) := by
  have t := ((zero_drag 0 a).add_const a).comp (tendsto_add_atTop_nat 1)
  simpa only [Function.comp_def, sub_add_cancel, zero_add] using t.const_mul (3/64 : ℝ)

/-- The steady two-cycle under alternating substep drives ±a. -/
theorem alternating (a : ℝ) :
    step (-(a/255)) a = a/255 ∧ step (a/255) (-a) = -(a/255) ∧
      (a ≠ 0 → |a/255| < |a|) := by
  refine ⟨?_, ?_, ?_⟩
  · norm_num [step, q]; ring
  · norm_num [step, q]; ring
  · intro ha
    rw [abs_div, abs_of_pos (by norm_num : (0:ℝ) < 255)]
    linarith only [abs_pos.mpr ha]

/-- Steady endpoints under alternating runs of n strictly constant substeps.
Actual gauge blocks need not have constant ordinary rate. -/
theorem alternating_blocks (a : ℝ) (n : ℕ) (hn : 0 < n) :
    let g := (1-q^n)/(1+q^n)
    0 < g ∧ g < 1 ∧
    run (fun _ => a) (-(g*a)) n = g*a ∧
    run (fun _ => -a) (g*a) n = -(g*a) := by
  have hp := pow_pos qpos n
  have hl := pow_lt_one₀ qpos.le qlt hn.ne'
  have hd : 0 < 1+q^n := by linarith
  dsimp only
  refine ⟨div_pos (sub_pos.mpr hl) hd, (div_lt_one hd).mpr (by linarith), ?_, ?_⟩
  · rw [constant]; field_simp; ring
  · rw [constant]; field_simp; ring

#print axioms steady
#print axioms contraction
#print axioms peak_bound
#print axioms constant
#print axioms zero_drag
#print axioms steady_increment
#print axioms alternating
#print axioms alternating_blocks

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_alternating_blocks : NodeMeta :=
  { decl := ``alternating_blocks,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: linear discrete rate filter; SCOPE: CB-003M filter behavior", "PROVENANCE: lock-introduced (CB-003M, sha256=d8d650dd3ec96997)"],
    title := "CB-003M [lock-introduced] — DC-preserving rate filter attenuates alternating sign reversals",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/RateFilter.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.RateFilter
