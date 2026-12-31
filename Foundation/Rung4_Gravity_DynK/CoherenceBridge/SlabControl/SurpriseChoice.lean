/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.SurpriseChoice`
- Milestone: `CB-003S` (Paired shock sensing vs blind interior reset MSE)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/SurpriseChoice.lean`, sha256 `74339b76290bd5a74cc880f3d0e4e25b455725c30a3774c3f7aa3db25998b6a8`)
- Declarations: `6` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003S. One paired surprise and one choice of interior reset.
"Right" means opposing the shock. It need not minimize a later error.
The loss calculation below concerns one scalar observation per shock.
It says nothing by itself about either wall staying inside the corridor.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.SurpriseChoice
open Finset
noncomputable section

/-- The shock moves the live wall and its partner by the same amount. -/
theorem shock_lag (k s : ℝ) :
    (k - 1/50) - (s - 1/50) = k - s ∧
    (k + 1/50) - (s + 1/50) = k - s := by
  constructor <;> ring

abbrev Profile := Fin 9 → ℝ
def reset (k u : Profile) (a : ℝ) : Profile := fun i => k i + a*u i
def lagSq (k s : Profile) : ℝ := ∑ i, (k i - s i)^2
def jump (k s u : Profile) (a : ℝ) := (lagSq k (reset k u a) - lagSq k s)/2

/-- The radius replaces the old lag norm. Both polarities have the
same signed change in lag storage, which can be negative. -/
theorem storage_jump (k s u : Profile) (a : ℝ) (unit : (∑ i, (u i)^2) = 1) :
    jump k s u a = (a^2 - lagSq k s)/2 ∧
    jump k s u (-a) = (a^2 - lagSq k s)/2 := by
  have value (b : ℝ) : lagSq k (reset k u b) = b^2 := by
    calc
      _ = b^2 * ∑ i, (u i)^2 := by
        rw [lagSq, mul_sum]
        apply sum_congr rfl
        intro i _
        unfold reset
        ring
      _ = b^2 := by rw [unit, mul_one]
  unfold jump
  rw [value, value, neg_sq]
  exact ⟨rfl, rfl⟩

/-- True chooses the positive reset. The first argument is the decision
after the negative shock, the second after the positive shock. -/
def correct (minus plus : Bool) : ℕ :=
  (if minus then 1 else 0) + (if plus then 0 else 1)

def sense (e : ℝ) : Bool := decide (e < 0)

/-- Every precommitted binary choice opposes one of the paired shocks.
The prehistory may influence the choice arbitrarily. -/
theorem blind_score (choice : Bool) : correct choice choice = 1 := by
  cases choice <;> rfl

/-- e is the common settled wall-mean error, dm and dp the separate
drifts from immediately after the shocks to the reading. -/
theorem sensed_score (e dm dp : ℝ)
    (hm : |e + dm| < 1/50) (hp : |e + dp| < 1/50) :
    sense (e - 1/50 + dm) = true ∧ sense (e + 1/50 + dp) = false ∧
    correct (sense (e - 1/50 + dm)) (sense (e + 1/50 + dp)) = 2 := by
  have m : e - 1/50 + dm < 0 := by linarith only [(abs_lt.mp hm).2]
  have p : ¬ e + 1/50 + dp < 0 := by linarith only [(abs_lt.mp hp).1]
  unfold sense
  rw [decide_eq_true m, decide_eq_false p]
  exact ⟨rfl, rfl, rfl⟩

/-- Pair-average squared error at a chosen later observation.
m and p are the errors for the negative and positive shock, respectively,
centered between the two polarities. d is the assumed common half split. -/
def loss (m p d : ℝ) (minus plus : Bool) : ℝ :=
  ((m + (if minus then d else -d))^2 + (p + (if plus then d else -d))^2)/2

/-- Given a positive linear response of equal size in both branches,
choosing against each shock beats either common sign if the later
center errors retain their respective signs. This is conditional on
the response and errors at that observation, not just the earlier reading. -/
theorem paired_gain (m p d : ℝ) (choice : Bool)
    (hm : m < 0) (hp : 0 < p) (hd : 0 < d) :
    loss m p d choice choice - loss m p d true false =
      2*d*(if choice then p else -m) ∧
    loss m p d true false < loss m p d choice choice := by
  have gain : loss m p d choice choice - loss m p d true false =
      2*d*(if choice then p else -m) := by
    cases choice <;> simp [loss] <;> ring
  refine ⟨gain, sub_pos.mp ?_⟩
  rw [gain]
  apply mul_pos (mul_pos (by norm_num) hd)
  cases choice
  · exact neg_pos.mpr hm
  · exact hp

/-- If the unwritten errors also equal the two polarity centers, the
advantage over no write is positive only below this response threshold. -/
theorem unwritten_gain (m p d : ℝ) (hd : 0 < d) :
    (m^2 + p^2)/2 - loss m p d true false = d*(p - m - d) ∧
    (loss m p d true false < (m^2 + p^2)/2 ↔ d < p - m) := by
  have gain : (m^2 + p^2)/2 - loss m p d true false = d*(p - m - d) := by
    simp [loss]
    ring
  refine ⟨gain, ?_⟩
  rw [← sub_pos, gain, mul_pos_iff_of_pos_left hd, sub_pos]

#print axioms shock_lag
#print axioms storage_jump
#print axioms blind_score
#print axioms sensed_score
#print axioms paired_gain
#print axioms unwritten_gain

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_paired_gain : NodeMeta :=
  { decl := ``paired_gain,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: paired opposite-surprise forks; SCOPE: CB-003S sensing MSE algebra", "PROVENANCE: lock-introduced (CB-003S, sha256=74339b76290bd5a7)"],
    title := "CB-003S [lock-introduced] — Paired shock-sensing vs blind interior reset MSE identity",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/SurpriseChoice.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.SurpriseChoice
