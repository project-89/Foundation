/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.TimingWindow`
- Milestone: `CB-003T` (Common-deadline timing window & spread veto bounds)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/TimingWindow.lean`, sha256 `2fb6671067fcc8aa7db5ad6fb64f205a1df566564ec5fa0d8e7a4aa1af30d1c2`)
- Declarations: `5` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003T. Compare wall errors on a common clock after the same shock.
The earlier write can alter both the midpoint and the wall separation.
Neither change is assumed to have a particular sign. These identities
condition on the resulting paths and do not infer a gain from timing.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Data.Fintype.Prod
import Mathlib.Data.Real.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.Ring
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.TimingWindow
open Finset
set_option autoImplicit false
noncomputable section

/-- Repeat, shock direction and time offset from the first required check.
The check at offset i is 12 + i updates after the shock in both arms. -/
abbrev Check := Fin 2 × Fin 2 × Fin 9
abbrev Trace := Check → ℝ

/-- m is the mean signed wall error and g is the signed half-difference.
Averaging the two individual squared errors at each check accounts for
all 72 cells in the per-preparation score. -/
def mse (m g : Trace) : ℝ :=
  (∑ i, ((m i - g i)^2 + (m i + g i)^2)/2) / 36

/-- a and b are the delayed values minus the early values at the same
checks. Midpoint improvement can be offset by growth in separation. -/
theorem loss_gain (m g a b : Trace) :
    mse m g - mse (m-a) (g-b) =
      (∑ i, (a i * (2*m i - a i) + b i * (2*g i - b i))) / 36 := by
  unfold mse
  rw [← sub_div, ← sum_sub_distrib]
  congr 1
  apply sum_congr rfl
  intro i _
  simp only [Pi.sub_apply]
  ring

/-- At each check, residual half-separation subtracts from the available
tolerance. The lower and upper limits exclude both undershoot and
overshoot. A boundary touch is a miss. -/
theorem correction_interval (m g a b R : ℝ) :
    (|(m-a) - (g-b)| < R ∧ |(m-a) + (g-b)| < R) ↔
      m - (R - |g-b|) < a ∧ a < m + (R - |g-b|) := by
  rw [abs_lt, abs_lt]
  rcases le_total 0 (g-b) with h | h
  · rw [abs_of_nonneg h]
    constructor
    · rintro ⟨⟨p,_⟩,⟨_,q⟩⟩
      constructor <;> linarith
    · rintro ⟨p,q⟩
      refine ⟨⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith
  · rw [abs_of_nonpos h]
    constructor
    · rintro ⟨⟨_,p⟩,⟨q,_⟩⟩
      constructor <;> linarith
    · rintro ⟨p,q⟩
      refine ⟨⟨?_,?_⟩,⟨?_,?_⟩⟩ <;> linarith

def stayed (R : ℝ) (m g : Trace) : Prop :=
  ∀ i, |m i - g i| < R ∧ |m i + g i| < R

theorem fixed_window (R : ℝ) (m g a b : Trace) :
    stayed R (m-a) (g-b) ↔
      ∀ i, m i - (R - |g i-b i|) < a i ∧ a i < m i + (R - |g i-b i|) := by
  unfold stayed
  exact forall_congr' fun i => correction_interval (m i) (g i) (a i) (b i) R

/-- At even one required check a remaining half-gap at least R makes
the whole preparation fail, regardless of the midpoint correction. -/
theorem spread_veto (R : ℝ) (m g b : Trace) (i : Check)
    (h : R ≤ |g i - b i|) : ∀ a : Trace, ¬ stayed R (m-a) (g-b) := by
  intro a hs
  obtain ⟨lo,hi⟩ := (fixed_window R m g a b).mp hs i
  linarith only [lo, hi, h]

/-- Both writes end at norm .04 on the nine reset coordinates. Given
the storage formula of CB-003S, the difference in storage added is
determined solely by the discarded lags. This excludes ongoing work. -/
def added (old : Fin 9 → ℝ) : ℝ := ((1/25 : ℝ)^2 - ∑ i, (old i)^2)/2

theorem matched_radius (early late : Fin 9 → ℝ) :
    added early - added late = (∑ i, ((late i)^2 - (early i)^2))/2 := by
  unfold added
  rw [sum_sub_distrib]
  ring

#print axioms loss_gain
#print axioms correction_interval
#print axioms fixed_window
#print axioms spread_veto
#print axioms matched_radius

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_spread_veto : NodeMeta :=
  { decl := ``spread_veto,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: fixed-deadline single write; SCOPE: CB-003T timing window accounting", "PROVENANCE: lock-introduced (CB-003T, sha256=2fb6671067fcc8aa)"],
    title := "CB-003T [lock-introduced] — Common-deadline timing window & spread veto bound",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/TimingWindow.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.TimingWindow
