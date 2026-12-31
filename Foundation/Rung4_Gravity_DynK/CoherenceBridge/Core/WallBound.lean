/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.Core.WallBound`
- Milestone: `CB-003B` (Discrete wall-to-layer trace & residue bound)
- Track / Clearinghouse Tier: `Core` (Mode B trunk-intake candidate)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/WallBound.lean`, sha256 `e7130a708d19cef7cfbc6e80f104e68ef0d324516ac0799e69a642d0efd8f553`)
- Declarations: `4` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003B. A finite trace estimate for any real profile on n+1 layers.
The weighted corollary only assumes an energy bound for the trial state.
-/
import Mathlib.Data.Real.Basic
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.FieldSimp
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.Core.WallBound
noncomputable section
open Finset

def mass (n : ℕ) (u : ℕ → ℝ) := ∑ i ∈ range (n+1), (u i)^2
def strain (n : ℕ) (u : ℕ → ℝ) := ∑ i ∈ range n, (u (i+1) - u i)^2

variable {n : ℕ} {u : ℕ → ℝ} {a : ℝ}

theorem edge (ha : 0 < a) (x y : ℝ) :
    -(y^2 - x^2) ≤ a / 2 * (x^2 + y^2) + a⁻¹ * (y-x)^2 := by
  field_simp
  nlinarith [sq_nonneg (2*(x-y)-a*(x+y)), sq_nonneg (a*(x-y))]

theorem wall_to_layer (ha : 0 < a) (i : ℕ) (hi : i ≤ n) :
    (u 0)^2 - (u i)^2 ≤ a * mass n u + strain n u / a := by
  have left : ∑ j ∈ range i, (u j)^2 ≤ mass n u :=
    sum_le_sum_of_subset_of_nonneg (range_mono (Nat.le_succ_of_le hi))
      (fun _ _ _ => sq_nonneg _)
  have right : ∑ j ∈ range i, (u (j+1))^2 ≤ mass n u := by
    apply le_trans (le_add_of_nonneg_right (sq_nonneg (u 0)))
    rw [← sum_range_succ' (fun j => (u j)^2)]
    exact sum_le_sum_of_subset_of_nonneg (range_mono (Nat.succ_le_succ hi))
      (fun _ _ _ => sq_nonneg _)
  have diff : ∑ j ∈ range i, (u (j+1) - u j)^2 ≤ strain n u :=
    sum_le_sum_of_subset_of_nonneg (range_mono hi) (fun _ _ _ => sq_nonneg _)
  have h := sum_le_sum (s := range i) (fun j _ => edge ha (u j) (u (j+1)))
  rw [sum_neg_distrib, sum_range_sub (fun j => (u j)^2), neg_sub,
    sum_add_distrib, ← mul_sum, ← mul_sum, sum_add_distrib] at h
  refine h.trans (add_le_add ?_ ?_)
  · have h' := mul_le_mul_of_nonneg_left (add_le_add left right) (show 0 ≤ a/2 by positivity)
    linarith
  · rw [div_eq_inv_mul]
    exact mul_le_mul_of_nonneg_left diff (by positivity)

/-- Averaging the telescoped difference over all layers keeps the exact
constant-profile contribution. The estimate also covers n = 0. -/
theorem trace_bound (ha : 0 < a) :
    (u 0)^2 ≤ mass n u / ((n : ℝ)+1) + a * mass n u + strain n u / a := by
  rw [add_assoc, ← sub_le_iff_le_add, le_div_iff₀ (by positivity), mul_comm]
  have h : ∑ _i ∈ range (n+1), ((u 0)^2 - (a * mass n u + strain n u / a)) ≤
      mass n u := by
    apply sum_le_sum
    intro i hi
    have hb := wall_to_layer (u := u) ha i (Nat.lt_succ_iff.mp (mem_range.mp hi))
    linarith
  simpa only [sum_const, card_range, nsmul_eq_mul, Nat.cast_add, Nat.cast_one] using h

/-- M is the inertia norm squared and t bounds the energy per unit M.
Positive h and v are lower bounds on layer inertia and link stiffness. -/
theorem residue_bound {m k : ℕ → ℝ} {M t h v : ℝ}
    (ha : 0 < a) (hh : 0 < h) (hv : 0 < v) (hM : 0 < M)
    (hm : ∀ i ≤ n, h ≤ m i) (hk : ∀ i < n, v ≤ k i)
    (hnorm : (∑ i ∈ range (n+1), m i * (u i)^2) = M)
    (hen : (∑ i ∈ range n, k i * (u (i+1) - u i)^2) ≤ t * M) :
    (u 0)^2 / M ≤ 1 / (((n : ℝ)+1) * h) + a / h + t / (a * v) := by
  have hm' : mass n u ≤ M / h := by
    rw [le_div_iff₀ hh, mul_comm, ← hnorm, mass, mul_sum]
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
      (hm i (Nat.lt_succ_iff.mp (mem_range.mp hi))) (sq_nonneg _)
  have hk' : strain n u ≤ t * M / v := by
    rw [le_div_iff₀ hv, mul_comm, strain, mul_sum]
    refine le_trans ?_ hen
    exact sum_le_sum fun i hi => mul_le_mul_of_nonneg_right
      (hk i (mem_range.mp hi)) (sq_nonneg _)
  rw [div_le_iff₀ hM]
  refine (trace_bound (n := n) ha).trans ?_
  calc
    _ ≤ M / h / ((n : ℝ)+1) + a * (M/h) + (t*M/v) / a :=
      add_le_add (add_le_add (div_le_div_of_nonneg_right hm' (by positivity))
        (mul_le_mul_of_nonneg_left hm' ha.le)) (div_le_div_of_nonneg_right hk' ha.le)
    _ = _ := by field_simp

#print axioms edge
#print axioms wall_to_layer
#print axioms trace_bound
#print axioms residue_bound

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_trace_bound : NodeMeta :=
  { decl := ``trace_bound,
    rung := 4, kind := .proven, root := .mathematics,
    imports := ["MODEL: finite symmetric slab coupling chain; SCOPE: pure discrete linear algebra bound", "PROVENANCE: lock-introduced (CB-003B, sha256=e7130a708d19cef7)"],
    title := "CB-003B [lock-introduced] — Discrete wall-to-layer trace inequality",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WallBound.lean" }

def node_residue_bound : NodeMeta :=
  { decl := ``residue_bound,
    rung := 4, kind := .proven, root := .unrooted,
    imports := ["MODEL: open gauge slab local wall source; SCOPE: limits extended-mode wall overlap", "PROVENANCE: lock-introduced (CB-003B, sha256=e7130a708d19cef7)"],
    title := "CB-003B [lock-introduced] — Upper bound on light extended-mode coupling to a local wall source",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/WallBound.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.Core.WallBound
