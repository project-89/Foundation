/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.ClockPulse`
- Milestone: `CB-003W` (Live threshold-crossing delivery clock consistency)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/ClockPulse.lean`, sha256 `5e205ff0ffca6605ac37955ab29183998da8fdf5f96c0a1b9cbf4607ef4c7721`)
- Declarations: `7` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003W. The final intervention uses the first threshold crossing
or the forced last date. The supplied forecasts are assumed to be
computed from the available state. These results do not establish
forecast accuracy or a recovery gain from changing the clock.
-/
import Mathlib.Algebra.BigOperators.Group.Finset.Piecewise
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.SplitIfs
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.ClockPulse
open Finset
set_option autoImplicit false
noncomputable section

/-- The reading at d is the larger predicted absolute wall error at
update 12 under no further interventions. -/
abbrev Forecast := ℕ → ℝ

/-- Only updates 5, 6 and 7 are tested. Equality triggers a write. -/
def threshold (d : ℕ) : ℝ :=
  if d = 5 then 16/1000 else if d = 6 then 15/1000 else 14/1000

def clock (e : Forecast) : ℕ :=
  if threshold 5 ≤ e 5 then 5
  else if threshold 6 ≤ e 6 then 6
  else if threshold 7 ≤ e 7 then 7
  else 8

theorem clock_range (e : Forecast) : 5 ≤ clock e ∧ clock e ≤ 8 := by
  unfold clock
  split_ifs <;> omega

theorem no_earlier (e : Forecast) (d : ℕ) (hd : 5 ≤ d) (hlt : d < clock e) :
    e d < threshold d := by
  have bound := (clock_range e).2
  rcases show d = 5 ∨ d = 6 ∨ d = 7 by omega with rfl | rfl | rfl
  all_goals
    apply lt_of_not_ge
    intro cross
    unfold clock at hlt
    rw [if_pos cross] at hlt
    first | omega | split_ifs at hlt <;> omega

theorem actual_crossing (e : Forecast) (h : clock e < 8) :
    threshold (clock e) ≤ e (clock e) := by
  unfold clock at *
  split_ifs at * <;> first | assumption | omega

/-- Matching readings through the chosen update force the same choice.
No matching reading at 8 is needed, since the last date is compulsory. -/
theorem same_prefix (e f : Forecast)
    (same : ∀ d, 5 ≤ d → d < 8 → d ≤ clock e → f d = e d) :
    clock f = clock e := by
  obtain ⟨elo,ehi⟩ := clock_range e
  obtain ⟨flo,fhi⟩ := clock_range f
  rcases lt_trichotomy (clock f) (clock e) with early | eq | late
  · have h := actual_crossing f (by omega)
    rw [same _ flo (by omega) early.le] at h
    exact absurd h (not_le.mpr (no_earlier e _ flo early))
  · exact eq
  · have h := actual_crossing e (by omega)
    rw [← same _ elo (by omega) le_rfl] at h
    exact absurd h (not_le.mpr (no_earlier f _ elo late))

/-- The branch chosen on the last-date history also selects its own
date if each fixed branch agrees through its pre-write observation. -/
theorem branch_consistent (branch : ℕ → Forecast)
    (agree : ∀ t, 5 ≤ t → t ≤ 8 → ∀ d, 5 ≤ d → d < 8 → d ≤ t →
      branch t d = branch 8 d) :
    clock (branch (clock (branch 8))) = clock (branch 8) := by
  obtain ⟨lo,hi⟩ := clock_range (branch 8)
  exact same_prefix _ _ (agree _ lo hi)

/-- Swapping the dates between two releases preserves the count at
every date. Neither the size nor the direction needs to be exchanged. -/
def countAt (d : ℕ) (e : Forecast) : ℕ := if d = clock e then 1 else 0

theorem exchange_dates (d : ℕ) (e f : Forecast) :
    countAt d f + countAt d e = countAt d e + countAt d f :=
  Nat.add_comm _ _

/-- Prescribed storage increments. The first two inputs x and y may
depend on the earlier shared observations in this release. -/
def input (B x y : ℝ) (e : Forecast) (d : ℕ) : ℝ :=
  (if d = 0 then x else 0) + (if d = 4 then y else 0) +
  (if d = clock e then B - x - y else 0)

/-- All three amounts have been issued by 8, for any trigger history.
This accounting does not imply equal work during evolution. -/
theorem total_input (B x y : ℝ) (e : Forecast) :
    ∑ d ∈ range 9, input B x y e d = B := by
  have hi : clock e < 9 := Nat.lt_succ_of_le (clock_range e).2
  simp [input, sum_add_distrib, sum_ite_eq', hi]

#print axioms clock_range
#print axioms no_earlier
#print axioms actual_crossing
#print axioms same_prefix
#print axioms branch_consistent
#print axioms exchange_dates
#print axioms total_input

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_branch_consistent : NodeMeta :=
  { decl := ``branch_consistent,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: adaptive stopping-time pulse trigger; SCOPE: CB-003W timing consistency", "PROVENANCE: lock-introduced (CB-003W, sha256=5e205ff0ffca6605)"],
    title := "CB-003W [lock-introduced] — Live threshold-crossing delivery clock branch consistency",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/ClockPulse.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.ClockPulse
