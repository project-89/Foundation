/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ExchangeWork`
- Milestone: `CB-003P` (Elastic partner exchange passivity & lag telescope)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/ExchangeWork.lean`, sha256 `4f29f3dca9cacb4c2d01bed2a3f33825cd4e790cc2524e90e4282e6e1b9e5615`)
- Declarations: `4` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003P. Work of one coordinate under simultaneous unit elastic exchange.

The ordinary drive f includes the fixed load and is evaluated along the
actual trajectory. These identities concern the unweighted rate ledger,
separate from physical support transfer. They require intact, unclipped
Euler steps and imply no stability or recovery of the driven lattice.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ExchangeWork
open Finset
noncomputable section

def dt : ℝ := 3/64

/-- The Euler correction is negative. Both rates use the old gap r. -/
theorem work_step (k s f k' s' r u : ℝ) (hr : r = k-s) (hu : u = f-r)
    (hk : k' = k + dt*u) (hs : s' = s + dt*r) :
    f*(k'-k) = dt*(u^2+r^2) + ((k'-s')^2 - (k-s)^2)/2 - (dt*(u-r))^2/2 := by
  rw [hk, hs, hu, hr]
  ring

/-- After the correction the remaining dissipation still dominates
(1-dt) times the two raw squared-rate terms. -/
theorem net_bound (u r : ℝ) :
    dt*(1-dt)*(u^2+r^2) ≤ dt*(u^2+r^2) - (dt*(u-r))^2/2 := by
  unfold dt
  linarith only [sq_nonneg (u+r)]

variable (k s f : ℕ → ℝ) (n : ℕ)

def lag (k s : ℕ → ℝ) (i : ℕ) := k i - s i
def live (k s f : ℕ → ℝ) (i : ℕ) := f i - lag k s i

/-- Work equals dissipation plus the change in storage and the signed
Euler correction, on any prefix starting at an arbitrary gap. -/
theorem work_sum
    (hk : ∀ i < n, k (i+1) = k i + dt*live k s f i)
    (hs : ∀ i < n, s (i+1) = s i + dt*lag k s i) :
    ∑ i ∈ range n, f i * (k (i+1)-k i) =
      (∑ i ∈ range n, (dt*((live k s f i)^2+(lag k s i)^2) -
        (dt*(live k s f i-lag k s i))^2/2)) + ((k n-s n)^2-(k 0-s 0)^2)/2 := by
  induction n with
  | zero => simp
  | succ n ih =>
    have prior := ih (fun i h => hk i (by omega)) (fun i h => hs i (by omega))
    have step := work_step (k n) (s n) (f n) _ _ (lag k s n) (live k s f n)
      rfl rfl (hk n (by omega)) (hs n (by omega))
    rw [sum_range_succ, sum_range_succ, prior, step]
    ring

/-- With both coordinates launched together, all final storage plus
at least half the integrated squared drive is covered by input work.
The bound concerns accumulated work, not the sign at a single step. -/
theorem passivity (init : k 0 = s 0)
    (hk : ∀ i < n, k (i+1) = k i + dt*live k s f i)
    (hs : ∀ i < n, s (i+1) = s i + dt*lag k s i) :
    (dt/2) * (∑ i ∈ range n, (f i)^2) + (k n-s n)^2/2 ≤
       ∑ i ∈ range n, f i * (k (i+1)-k i) := by
  rw [work_sum k s f n hk hs, init, sub_self, zero_pow (by decide : 2 ≠ 0), sub_zero,
      mul_sum]
  apply add_le_add_left
  apply sum_le_sum
  intro i _
  unfold live dt
  linarith only [sq_nonneg (f i-2*lag k s i)]

#print axioms work_step
#print axioms net_bound
#print axioms work_sum
#print axioms passivity

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_passivity : NodeMeta :=
  { decl := ``passivity,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: discrete elastic partner exchange; SCOPE: CB-003P passivity bound", "PROVENANCE: lock-introduced (CB-003P, sha256=4f29f3dca9cacb4c)"],
    title := "CB-003P [lock-introduced] — Unit elastic partner exchange passivity & lag-energy telescope",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ExchangeWork.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ExchangeWork
