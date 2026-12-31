/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.BlockMemory`
- Milestone: `CB-003M` (Block-held linear filter memory weights & lag bounds)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `post-lock` (`wayfaring` `experiments/physics/coherence_bridge/BlockMemory.lean`, sha256 `d6ad5297bee511d834a01f07c5ddddd23d097588a0aa708d5fbadf0fac475ef7`)
- Declarations: `6` public + `2` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003M supplementary calculation. One prescribed drive per block
held for 32 unclipped Euler substeps. This is a linear reference case.
In a living path the ordinary rate is recomputed at changing K.
These coefficient identities alone imply no noise law or physical floor.
-/
import Mathlib.Analysis.SpecificLimits.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.BlockMemory
open Finset Filter Topology
noncomputable section

def d : ℝ := 3/64
def q : ℝ := 127/128
def r : ℝ := q^32
def a : ℝ := 127*(1-r)/32
def weight (age : ℕ) : ℝ := 1-a*r^age

/-- A constant segment of any length. The second identity tracks the
signed impulse carried at its boundaries by the filter rate. -/
theorem segment (k v : ℕ → ℝ) (u : ℝ) (n : ℕ)
    (hv : ∀ i < n, v (i+1) = (127*v i+u)/128)
    (hk : ∀ i < n, k (i+1) = k i + d*v (i+1)) :
    v n = q^n*v 0 + (1-q^n)*u ∧
    k n - k 0 + 127*d*(v n-v 0) = n*d*u := by
  induction n with
  | zero => simp
  | succ n ih =>
    obtain ⟨h,t⟩ := ih (fun i hi => hv i (by omega)) (fun i hi => hk i (by omega))
    constructor
    · rw [hv n (by omega), h, pow_succ]
      unfold q
      ring
    · rw [hk n (by omega), hv n (by omega), Nat.cast_succ]
      linarith only [t]

def memory (f : ℕ → ℝ) (n : ℕ) : ℝ :=
  ∑ i ∈ range n, r^(n-1-i)*f i

private theorem memory_step (f : ℕ → ℝ) (n : ℕ) :
    memory f (n+1) = r*memory f n + f n := by
  unfold memory
  rw [sum_range_succ, show n+1-1-n = 0 by omega, pow_zero, one_mul, mul_sum]
  congr 1
  apply sum_congr rfl
  intro i hi
  have lt := mem_range.mp hi
  rw [show n+1-1-i = n-1-i+1 by omega, pow_succ]
  ring

variable (k v f : ℕ → ℝ) (n : ℕ)
  (init : v 0 = 0)
  (hv : ∀ b < n, ∀ i < 32, v (32*b+i+1) = (127*v (32*b+i)+f b)/128)
  (hk : ∀ b < n, ∀ i < 32, k (32*b+i+1) = k (32*b+i) + d*v (32*b+i+1))

include init hv hk in
theorem boundary :
    v (32*n) = (1-r)*memory f n ∧
    k (32*n) - k 0 + 127*d*v (32*n) = 32*d * ∑ i ∈ range n, f i := by
  induction n with
  | zero => simp [init, memory]
  | succ n ih =>
    obtain ⟨h,t⟩ := ih (fun b hb => hv b (by omega)) (fun b hb => hk b (by omega))
    obtain ⟨h',t'⟩ := segment (fun i => k (32*n+i)) (fun i => v (32*n+i))
      (f n) 32 (hv n (by omega)) (hk n (by omega))
    simp only [Nat.add_zero, Nat.cast_ofNat] at h' t'
    rw [Nat.mul_succ, memory_step, sum_range_succ]
    constructor
    · rw [h', h]
      unfold r
      ring
    · linarith only [t,t']

include init hv hk in
/-- Exact displacement after n complete blocks, starting at zero rate.
The last block has age zero. -/
theorem endpoint :
    k (32*n) - k 0 = 32*d * ∑ i ∈ range n, weight (n-1-i)*f i := by
  obtain ⟨h,t⟩ := boundary k v f n init hv hk
  rw [h] at t
  have expand : (∑ i ∈ range n, weight (n-1-i)*f i) =
      (∑ i ∈ range n, f i) - a*memory f n := by
    unfold memory
    rw [mul_sum, ← sum_sub_distrib]
    apply sum_congr rfl
    intro i _
    unfold weight
    ring
  rw [expand]
  unfold a
  linarith only [t]

private theorem ranges : 0 < r ∧ r < 1 ∧ 0 < a ∧ a < 1 := by
  norm_num [a, r, q]

theorem weight_bounds (age : ℕ) : 0 < weight age ∧ weight age < 1 := by
  obtain ⟨p,l,h,t⟩ := ranges
  have b := mul_le_of_le_one_right h.le (pow_le_one₀ p.le l.le (n := age))
  unfold weight
  exact ⟨sub_pos.mpr (b.trans_lt t), sub_lt_self _ (mul_pos h (pow_pos p age))⟩

/-- Relative to the unfiltered sum n, the total loss in squared normalized
weights is uniformly bounded, no matter how many blocks are accumulated. -/
theorem loss_bounds (N : ℕ) :
    0 ≤ (N : ℝ) - ∑ i ∈ range N, (weight i)^2 ∧
    (N : ℝ) - ∑ i ∈ range N, (weight i)^2 ≤ 2*a/(1-r) := by
  obtain ⟨p,l,h,_⟩ := ranges
  have count : (∑ _i ∈ range N, (1:ℝ)) = N := by simp
  rw [← count, ← sum_sub_distrib]
  constructor
  · apply sum_nonneg
    intro i _
    obtain ⟨lo,hi⟩ := weight_bounds i
    exact sub_nonneg.mpr (pow_le_one₀ lo.le hi.le)
  · calc
      _ ≤ ∑ i ∈ range N, 2*a*r^i := by
        apply sum_le_sum
        intro i _
        unfold weight
        linarith only [sq_nonneg (a*r^i)]
      _ ≤ 2*a/(1-r) := by
        rw [← mul_sum, le_div_iff₀ (sub_pos.mpr l), mul_assoc, geom_sum_mul_neg]
        exact mul_le_of_le_one_right (by linarith only [h]) (sub_le_self _ (pow_pos p N).le)

/-- The long-horizon squared-weight ratio converges to one. -/
theorem normalized_limit :
    Tendsto (fun N : ℕ => (∑ i ∈ range N, (weight i)^2) / (N:ℝ)) atTop (𝓝 1) := by
  have lower := (tendsto_const_nhds (x := (1:ℝ)) (f := (atTop : Filter ℕ))).sub
    (tendsto_const_div_atTop_nhds_zero_nat (2*a/(1-r)))
  rw [sub_zero] at lower
  apply tendsto_of_tendsto_of_tendsto_of_le_of_le'
    lower (tendsto_const_nhds (x := (1:ℝ)))
  · filter_upwards [eventually_gt_atTop 0] with N hN
    have hp : (0:ℝ) < N := Nat.cast_pos.mpr hN
    rw [le_div_iff₀ hp, sub_mul, div_mul_cancel₀ _ hp.ne']
    linarith only [(loss_bounds N).2]
  · filter_upwards [eventually_gt_atTop 0] with N hN
    rw [div_le_iff₀ (Nat.cast_pos.mpr hN : (0:ℝ) < N)]
    linarith only [(loss_bounds N).1]

#print axioms segment
#print axioms boundary
#print axioms endpoint
#print axioms weight_bounds
#print axioms loss_bounds
#print axioms normalized_limit

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_weight_bounds : NodeMeta :=
  { decl := ``weight_bounds,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: block-held linear recursion; SCOPE: post-lock CB-003M memory bounds", "PROVENANCE: post-lock (CB-003M, sha256=d6ad5297bee511d8)"],
    title := "CB-003M [post-lock] — 32-substep block-held filter memory weight & lag bounds",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/BlockMemory.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.BlockMemory
