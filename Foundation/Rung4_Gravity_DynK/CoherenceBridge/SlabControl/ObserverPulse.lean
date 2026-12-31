/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ObserverPulse`
- Milestone: `CB-003U` (Equal-storage 1-write vs 3-write observer schedules)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/ObserverPulse.lean`, sha256 `d4053f65a9ff8e4775c6a185cc7cb78ebad2297031fc3fcce6b3aa25cfe22696`)
- Declarations: `6` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003U. Compare a single reset with three resets of equal total added
lag storage. Assess a correction to a deadline forecast using the outcome
of the same continuation. No forecast accuracy or control gain is assumed.
-/
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ObserverPulse
open Finset
set_option autoImplicit false
noncomputable section

/-- Signed S minus K on the nine writable interior coordinates. -/
abbrev Lag := Fin 9 → ℝ
def normSq (z : Lag) : ℝ := ∑ i, (z i)^2
def budget : ℝ := (1/25 : ℝ)^2 / 2

def reset (old direction : Lag) (fuel : ℝ) : Lag :=
  fun i => Real.sqrt (normSq old + 2*fuel) * direction i

def added (old direction : Lag) (fuel : ℝ) : ℝ :=
  (normSq (reset old direction fuel) - normSq old) / 2

/-- The radius accounts for whatever lag is present immediately before
this intervention. The write keeps K fixed, so only the lag changes. -/
theorem pulse_input (old direction : Lag) (fuel : ℝ)
    (nonneg : 0 ≤ fuel) (unit : normSq direction = 1) :
    added old direction fuel = fuel := by
  have ho : 0 ≤ normSq old := sum_nonneg fun _ _ => sq_nonneg _
  have hr : 0 ≤ normSq old + 2*fuel := by linarith
  have radius : normSq (reset old direction fuel) = normSq old + 2*fuel := by
    calc
      _ = (Real.sqrt (normSq old + 2*fuel))^2 * normSq direction := by
        unfold normSq reset
        rw [mul_sum]
        exact sum_congr rfl fun i _ => mul_pow _ _ _
      _ = _ := by rw [Real.sq_sqrt hr, unit, mul_one]
  rw [added, radius]
  ring

/-- Directions may adapt independently at 0, 4 and 8. Only storage added
at resets is matched. This says nothing about the work between resets. -/
theorem matched_schedules (x u : Lag) (old direction : Fin 3 → Lag)
    (hu : normSq u = 1) (h : ∀ i, normSq (direction i) = 1) :
    added x u budget = 1/1250 ∧
    (∑ i, added (old i) (direction i) (budget/3)) = added x u budget := by
  have hb : 0 ≤ budget := by unfold budget; norm_num
  have split (i : Fin 3) : added (old i) (direction i) (budget/3) = budget/3 :=
    pulse_input _ _ _ (div_nonneg hb (by norm_num)) (h i)
  rw [pulse_input x u budget hb hu, Fin.sum_univ_three, split, split, split]
  unfold budget
  constructor <;> norm_num

/-- Each innovation is observed minus predicted wall position over the
previous four updates. The initial average contains one zero observation. -/
def update (seen : ℕ) (prior innovation : ℝ) : ℝ :=
  (((seen : ℝ)+1)*prior + innovation)/((seen : ℝ)+2)

/-- With the deadline at 12, the first residual is projected over two
remaining blocks. After the second reading only one block remains. -/
theorem projected_updates (e₁ e₂ : ℝ) :
    2 * update 0 0 e₁ = e₁ ∧
    update 1 (update 0 0 e₁) e₂ = (e₁+e₂)/3 := by
  unfold update
  push_cast
  constructor <;> ring

/-- Averaging the two wall forecasts commutes with the observer update. -/
theorem midpoint_update (seen : ℕ) (l r el er : ℝ) :
    (update seen l el + update seen r er)/2 =
      update seen ((l+r)/2) ((el+er)/2) := by
  unfold update
  ring

/-- e is the actual deadline midpoint minus its fresh forecast, d is
the added forecast shift. Each realized improvement is exactly this
cross term less the penalty for the size of the shift. -/
theorem gain (e d : ℝ) : e^2 - (e-d)^2 = d*(2*e-d) := by ring

/-- Matching the direction alone is insufficient. A shift twice the
required correction ties the baseline, and larger overshoots hurt. -/
theorem improves_iff (e d : ℝ) :
    (e-d)^2 < e^2 ↔ (0 < d ∧ d < 2*e) ∨ (2*e < d ∧ d < 0) := by
  rw [← sub_pos, gain, mul_pos_iff, sub_pos, sub_neg]
  exact or_congr Iff.rfl and_comm

#print axioms pulse_input
#print axioms matched_schedules
#print axioms projected_updates
#print axioms midpoint_update
#print axioms gain
#print axioms improves_iff

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_improves_iff : NodeMeta :=
  { decl := ``improves_iff,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: fixed storage budget B; SCOPE: CB-003U observer schedule accounting", "PROVENANCE: lock-introduced (CB-003U, sha256=d4053f65a9ff8e47)"],
    title := "CB-003U [lock-introduced] — Equal-storage 1-write vs 3-write observer update improvement criterion",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ObserverPulse.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ObserverPulse
