/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.StrengthPulse`
- Milestone: `CB-003V` (Fixed-budget 3-pulse adaptive strength allocation)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/StrengthPulse.lean`, sha256 `5ea4f4dbfd35eebb9a4fcbec00454601e336f77a89218a1b1a98f75f8b2fc4b5`)
- Declarations: `7` public + `2` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003V. Allocate a fixed lag-storage input between three interventions.
The offset is the worst absolute predicted wall error at the first
required check. Only the accounting and allocation rule are proved here.
-/
import Mathlib.Algebra.BigOperators.Fin
import Mathlib.Analysis.Real.Sqrt
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.StrengthPulse
open Finset
set_option autoImplicit false
noncomputable section

def h : ℝ := 1/100
def budget : ℝ := (1/25 : ℝ)^2 / 2

/-- With n later opportunities, assign the current one weight e² + h²
and each future opportunity the weight it would have at e = h. -/
def spend (b e : ℝ) (n : ℕ) : ℝ :=
  b * (e^2 + h^2) / (e^2 + h^2 + (n : ℝ)*2*h^2)

private theorem offset_pos (e : ℝ) : 0 < e^2 + h^2 :=
  add_pos_of_nonneg_of_pos (sq_nonneg _) (by unfold h; norm_num)

private theorem reserve_pos {n : ℕ} (hn : 0 < n) : 0 < (n : ℝ)*2*h^2 :=
  mul_pos (mul_pos (Nat.cast_pos.mpr hn) (by norm_num)) (by unfold h; norm_num)

/-- Even a forecast at the target receives a positive amount. Every
non-final intervention leaves a strictly positive remainder. -/
theorem interior {b : ℝ} (hb : 0 < b) (e : ℝ) {n : ℕ} (hn : 0 < n) :
    0 < spend b e n ∧ spend b e n < b := by
  have hp := reserve_pos hn
  have hd := add_pos (offset_pos e) hp
  unfold spend
  refine ⟨div_pos (mul_pos hb (offset_pos e)) hd, (div_lt_iff₀ hd).mpr ?_⟩
  exact mul_lt_mul_of_pos_left (lt_add_of_pos_right _ hp) hb

/-- Compare at the same remaining balance and number of future writes. -/
theorem stronger {b e f : ℝ} {n : ℕ} (hb : 0 < b) (hn : 0 < n)
    (he : 0 ≤ e) (hef : e < f) : spend b e n < spend b f n := by
  have hp := reserve_pos hn
  unfold spend
  apply (div_lt_div_iff₀ (add_pos (offset_pos e) hp) (add_pos (offset_pos f) hp)).mpr
  have positive := mul_pos (mul_pos hb hp)
    (mul_pos (sub_pos.mpr hef) (add_pos_of_pos_of_nonneg (lt_of_le_of_lt he hef) he))
  linarith only [positive]

theorem equal_at_threshold (b : ℝ) {n : ℕ} (hn : 0 < n) :
    spend b h n = b / ((n : ℝ) + 1) := by
  unfold spend
  apply (div_eq_div_iff (add_pos (offset_pos h) (reserve_pos hn)).ne'
    (add_pos (Nat.cast_pos.mpr hn) (by norm_num : (0 : ℝ) < 1)).ne').mpr
  ring

theorem above_equal_iff {b e : ℝ} {n : ℕ} (hb : 0 < b) (hn : 0 < n) (he : 0 ≤ e) :
    b / ((n : ℝ) + 1) < spend b e n ↔ h < e := by
  rw [← equal_at_threshold b hn]
  constructor
  · intro gain
    rcases lt_trichotomy h e with lt | eq | gt
    · exact lt
    · exact False.elim (gain.ne (congrArg (fun t => spend b t n) eq))
    · exact False.elim (not_lt_of_ge (stronger hb hn he gt).le gain)
  · exact stronger hb hn (by unfold h; norm_num)

/-- e₄ may depend on the outcome of the first write. The final write
uses all of the amount remaining after the second. -/
def first (e₀ : ℝ) : ℝ := spend budget e₀ 2
def second (e₀ e₄ : ℝ) : ℝ := spend (budget - first e₀) e₄ 1
def last (e₀ e₄ : ℝ) : ℝ := budget - first e₀ - second e₀ e₄

theorem three_positive (e₀ e₄ : ℝ) :
    0 < first e₀ ∧ 0 < second e₀ e₄ ∧ 0 < last e₀ e₄ := by
  have one := interior (b := budget) (by unfold budget; norm_num) e₀ (by decide : 0 < 2)
  have two := interior (sub_pos.mpr one.2) e₄ (by decide : 0 < 1)
  exact ⟨one.1, two.1, sub_pos.mpr two.2⟩

/-- Signed slow minus live values on the nine writable coordinates. -/
abbrev Lag := Fin 9 → ℝ
def normSq (z : Lag) : ℝ := ∑ i, (z i)^2
def reset (old direction : Lag) (fuel : ℝ) : Lag :=
  fun i => Real.sqrt (normSq old + 2*fuel) * direction i
def added (old direction : Lag) (fuel : ℝ) : ℝ :=
  (normSq (reset old direction fuel) - normSq old) / 2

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

/-- The storage added at the three resets equals that of a single
full-budget reset even with distinct lags and unit directions.
Work during subsequent evolution can differ. -/
theorem matched_input (e₀ e₄ : ℝ) (x u : Lag) (old dir : Fin 3 → Lag)
    (hu : normSq u = 1) (hd : ∀ i, normSq (dir i) = 1) :
    added x u budget = 1/1250 ∧
    added (old 0) (dir 0) (first e₀) +
    added (old 1) (dir 1) (second e₀ e₄) +
    added (old 2) (dir 2) (last e₀ e₄) = added x u budget := by
  obtain ⟨a,b,c⟩ := three_positive e₀ e₄
  rw [pulse_input x u budget (by unfold budget; norm_num) hu,
      pulse_input _ _ _ a.le (hd 0), pulse_input _ _ _ b.le (hd 1),
      pulse_input _ _ _ c.le (hd 2)]
  constructor
  · unfold budget
    norm_num
  · unfold last
    ring

#print axioms interior
#print axioms stronger
#print axioms equal_at_threshold
#print axioms above_equal_iff
#print axioms three_positive
#print axioms pulse_input
#print axioms matched_input

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_matched_input : NodeMeta :=
  { decl := ``matched_input,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: 3-opportunity strength allocation; SCOPE: CB-003V budget accounting", "PROVENANCE: lock-introduced (CB-003V, sha256=5ea4f4dbfd35eebb)"],
    title := "CB-003V [lock-introduced] — Fixed-budget 3-pulse adaptive strength budget conservation",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/StrengthPulse.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.StrengthPulse
