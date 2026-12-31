/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.FilterWork`
- Milestone: `CB-003M` (Discrete work ledger of rate-filtered coupling updates)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/FilterWork.lean`, sha256 `75b811241763155655856b48a903e760023c8b0bedb541c40aa49cec17fac3c0`)
- Declarations: `10` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003M. Finite work and squared response of one filtered coordinate.

The input f is the actual pre-step ordinary rate. Its product with Δk
is a diagnostic of the discrete filter. This identity assigns no physical
energy to the lattice, and gives no stability claim for the feedback law.
Clipping or deletion invalidates the k update. The separate support ledger
uses the source potential per cell and the sum of the two outer couplings.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.FilterWork
open Finset
noncomputable section

def dt : ℝ := 3/64

/-- Input times displacement pays for the response, the change in stored
motion and a nonnegative loss from changing the rate. -/
theorem work_step (k v f k' v' : ℝ)
    (hv : v' = (127*v + f)/128) (hk : k' = k + dt*v') :
    f*(k'-k) = dt*v'^2 + (127*dt/2)*(v'^2-v^2) + (127*dt/2)*(v'-v)^2 := by
  rw [hk, hv]
  ring

theorem norm_step (v f v' : ℝ) (hv : v' = (127*v + f)/128) :
    f^2 = v'^2 + 127*(v'^2-v^2) + 127*128*(v'-v)^2 := by
  rw [hv]
  ring

variable (k v f : ℕ → ℝ) (n : ℕ)

/-- The missing signed displacement is a boundary term. Matching initial
and terminal rates restores the whole signed impulse, even though the
sum of squared rates may be strictly smaller. -/
theorem impulse_sum
    (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128)
    (hk : ∀ i < n, k (i+1) = k i + dt*v (i+1)) :
    ∑ i ∈ range n, dt * f i = k n - k 0 + 127*dt*(v n - v 0) := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prior := ih (fun i h => hv i (by omega)) (fun i h => hk i (by omega))
    rw [sum_range_succ, prior, hk n (by omega), hv n (by omega)]
    ring

theorem work_sum
    (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128)
    (hk : ∀ i < n, k (i+1) = k i + dt*v (i+1)) :
    ∑ i ∈ range n, f i * (k (i+1)-k i) =
      dt * (∑ i ∈ range n, v (i+1)^2) + (127*dt/2)*(v n^2-v 0^2) +
      (127*dt/2) * ∑ i ∈ range n, (v (i+1)-v i)^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prior := ih (fun i h => hv i (by omega)) (fun i h => hk i (by omega))
    rw [sum_range_succ, sum_range_succ, sum_range_succ, prior,
        work_step _ _ _ _ _ (hv n (by omega)) (hk n (by omega))]
    ring

theorem norm_sum (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128) :
    ∑ i ∈ range n, f i^2 =
      (∑ i ∈ range n, v (i+1)^2) + 127*(v n^2-v 0^2) +
      127*128 * ∑ i ∈ range n, (v (i+1)-v i)^2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prior := ih (fun i h => hv i (by omega))
    rw [sum_range_succ, sum_range_succ, sum_range_succ, prior,
        norm_step _ _ _ (hv n (by omega))]
    ring

/-- No gain in squared norm on any finite prefix from rest. -/
theorem no_gain (init : v 0 = 0)
    (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128) :
    ∑ i ∈ range n, v (i+1)^2 ≤ ∑ i ∈ range n, f i^2 := by
  have changes : 0 ≤ ∑ i ∈ range n, (v (i+1)-v i)^2 :=
    sum_nonneg fun _ _ => sq_nonneg _
  have h := norm_sum v f n hv
  rw [init] at h
  linarith only [h, sq_nonneg (v n), changes]

/-- Any nonzero pulse from rest gives strict attenuation over the chosen
finite window. No uniform margin as the window grows is asserted. -/
theorem pulse_attenuation (init : v 0 = 0)
    (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128)
    (pulse : ∃ j < n, f j ≠ 0) :
    ∑ i ∈ range n, v (i+1)^2 < ∑ i ∈ range n, f i^2 := by
  obtain ⟨j,hj,hf⟩ := pulse
  have changes : 0 < ∑ i ∈ range n, (v (i+1)-v i)^2 := by
    apply sum_pos' (fun _ _ => sq_nonneg _)
    by_contra flat
    have rest (m : ℕ) (hm : m ≤ n) : v m = 0 := by
      induction m with
      | zero => exact init
      | succ m ih =>
        have eq : v (m+1)-v m = 0 := by
          by_contra ne
          exact flat ⟨m, mem_range.mpr (by omega), sq_pos_of_ne_zero ne⟩
        exact (sub_eq_zero.mp eq).trans (ih (by omega))
    apply hf
    linarith only [hv j hj, rest j (by omega), rest (j+1) (by omega)]
  have h := norm_sum v f n hv
  rw [init] at h
  linarith only [h, sq_nonneg (v n), changes]

/-- From rest, cumulative drive work lies between zero and the integrated
squared input. Individual substeps need not have nonnegative work. -/
theorem work_bounds (init : v 0 = 0)
    (hv : ∀ i < n, v (i+1) = (127*v i + f i)/128)
    (hk : ∀ i < n, k (i+1) = k i + dt*v (i+1)) :
    0 ≤ ∑ i ∈ range n, f i * (k (i+1)-k i) ∧
    (∑ i ∈ range n, f i * (k (i+1)-k i)) ≤ dt * ∑ i ∈ range n, f i^2 := by
  have changes : 0 ≤ ∑ i ∈ range n, (v (i+1)-v i)^2 :=
    sum_nonneg fun _ _ => sq_nonneg _
  have outputs : 0 ≤ ∑ i ∈ range n, v (i+1)^2 :=
    sum_nonneg fun _ _ => sq_nonneg _
  rw [work_sum k v f n hv hk, norm_sum v f n hv, init]
  unfold dt
  constructor <;> linarith only [sq_nonneg (v n), outputs, changes]

def support (j x : ℝ) := -10*j*x

/-- Move the walls at fixed j, then change the support at the new position.
The first term is minus the work done on the walls, the second the work
of changing j. Only the latter must vanish when j is fixed. -/
theorem support_step (j j' x x' : ℝ) :
    support j' x' - support j x = -10*j*(x'-x) - 10*(j'-j)*x' := by
  unfold support
  ring

theorem fixed_support (j : ℝ) (x : ℕ → ℝ) (m : ℕ) :
    support j (x m) - support j (x 0) =
      -(∑ i ∈ range m, 10*j*(x (i+1)-x i)) ∧
    (∑ i ∈ range m, -10*(j-j)*x (i+1)) = 0 := by
  constructor
  · induction m with
    | zero => simp
    | succ m ih =>
      rw [sum_range_succ]
      unfold support at *
      linarith only [ih]
  · simp

#print axioms work_step
#print axioms norm_step
#print axioms impulse_sum
#print axioms work_sum
#print axioms norm_sum
#print axioms no_gain
#print axioms pulse_attenuation
#print axioms work_bounds
#print axioms support_step
#print axioms fixed_support

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_no_gain : NodeMeta :=
  { decl := ``no_gain,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: rate-filtered discrete work sum; SCOPE: CB-003M passivity accounting", "PROVENANCE: lock-introduced (CB-003M, sha256=75b8112417631556)"],
    title := "CB-003M [lock-introduced] — Discrete work ledger shows rate filtering cannot amplify steady energy",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/FilterWork.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.FilterWork
