/-
Foundation Rung 4 (`gravity/dyn-K`) Unified Port — `Foundation.Rung4_Gravity_DynK.CoherenceBridge.SlabControl.CorridorOccupancy`
- Milestone: `CB-003N` (Single-time vs pathwise corridor occupancy bounds)
- Track / Clearinghouse Tier: `SlabControl` (Keep-local slab/exploratory companion under Clearinghouse §3)
- Original Provenance: `lock-introduced` (`wayfaring` `experiments/physics/coherence_bridge/CorridorOccupancy.lean`, sha256 `5242ac8db42dd5d1d93bc5cbd840ec90c3db18309608198c8e4fa78b4468a823`)
- Declarations: `6` public + `0` private theorem/lemma declarations (`0 sorry`, standard axioms only)
-/
/-
CB-003N. Single-time occupancy and survival through a family of checks.

A centered scale family has one common absolute-error distribution up
to scale. The exact threshold below requires a specified quantile.
No such distribution is assumed for the living paths. The separate
finite weighted inequalities apply even to dependent observations.
-/
import Mathlib.Algebra.BigOperators.Ring.Finset
import Mathlib.Algebra.Order.BigOperators.Group.Finset
import Mathlib.Data.Real.Basic
import Foundation.Meta

namespace Foundation.Rung4.CoherenceBridge.SlabControl.CorridorOccupancy
open Finset
noncomputable section

/-- For centered error σZ, take F(u) = Pr(|Z| < u). Assume z is
the first nonnegative argument reaching the desired probability p.
This convention uses an open corridor, with the boundary a miss. -/
theorem centered_threshold (F : ℝ → ℝ) (hF : Monotone F) {p z R σ : ℝ}
    (hz : 0 ≤ z) (hit : p ≤ F z) (below : ∀ u, 0 ≤ u → u < z → F u < p)
    (hR : 0 < R) (hσ : 0 < σ) :
    p ≤ F (R / σ) ↔ z^2 ≤ R^2 / σ^2 := by
  have hu := div_nonneg hR.le hσ.le
  rw [← div_pow, sq_le_sq₀ hz hu]
  exact ⟨fun hp => le_of_not_gt fun hl => (below _ hu hl).not_ge hp,
         fun h => hit.trans (hF h)⟩

variable {ι τ : Type*} (s : Finset ι) (w : ι → ℝ) (R : ℝ)

/-- Weight of starts outside the open interval at a particular check. -/
def miss (x : ι → ℝ) : ℝ :=
  ∑ i ∈ s.filter (fun i => R ≤ |x i|), w i

/-- If μ is the mean and the weights sum to one, the numerator is
the variance. Off-centering consumes part of the available radius. -/
theorem displaced_bound (x : ι → ℝ) (μ : ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) (hμ : |μ| < R) :
    miss s w R x ≤ (∑ i ∈ s, w i * (x i - μ)^2) / (R - |μ|)^2 := by
  have gap := sub_pos.mpr hμ
  apply (le_div_iff₀ (pow_pos gap 2)).mpr
  unfold miss
  rw [sum_mul]
  apply le_trans _ (sum_le_sum_of_subset_of_nonneg (filter_subset (fun i => R ≤ |x i|) s)
      (fun i hi _ => mul_nonneg (hw i hi) (sq_nonneg (x i - μ))))
  apply sum_le_sum
  intro i hi
  obtain ⟨hs, hmiss⟩ := mem_filter.mp hi
  have htriangle : |x i| ≤ |x i - μ| + |μ| := by
    simpa using abs_add_le (x i - μ) μ
  apply mul_le_mul_of_nonneg_left _ (hw i hs)
  rw [← sq_abs (x i - μ), sq_le_sq₀ gap.le (abs_nonneg _)]
  exact sub_le_iff_le_add.mpr (hmiss.trans htriangle)

variable (T : Finset τ) (e : τ → ι → ℝ)

/-- A check label can encode a time, push direction and repeat.
A start that misses many checks is still counted only once. -/
def pathMiss : ℝ := by
  classical
  exact ∑ i ∈ s.filter (fun i => ∃ t ∈ T, R ≤ |e t i|), w i

def pathHeld : ℝ := by
  classical
  exact ∑ i ∈ s.filter (fun i => ∀ t ∈ T, |e t i| < R), w i

theorem survival_identity :
    pathHeld s w R T e = (∑ i ∈ s, w i) - pathMiss s w R T e := by
  classical
  rw [eq_sub_iff_add_eq, add_comm]
  unfold pathHeld pathMiss
  simpa only [not_exists, not_and, not_le] using
    sum_filter_add_sum_filter_not s (fun i => ∃ t ∈ T, R ≤ |e t i|) w

theorem marginal_le_path (hw : ∀ i ∈ s, 0 ≤ w i) {t : τ} (ht : t ∈ T) :
    miss s w R (e t) ≤ pathMiss s w R T e := by
  classical
  apply sum_le_sum_of_subset_of_nonneg _ (fun i hi _ => hw i (mem_filter.mp hi).1)
  intro i hi
  obtain ⟨hs, hm⟩ := mem_filter.mp hi
  exact mem_filter.mpr ⟨hs, t, ht, hm⟩

theorem path_le_sum (hw : ∀ i ∈ s, 0 ≤ w i) :
    pathMiss s w R T e ≤ ∑ t ∈ T, miss s w R (e t) := by
  classical
  unfold pathMiss miss
  simp only [sum_filter]
  rw [sum_comm (s := T)]
  apply sum_le_sum
  intro i hi
  have pos : ∀ t ∈ T, 0 ≤ (if R ≤ |e t i| then w i else 0) := by
    intro t _
    split
    · exact hw i hi
    · exact le_rfl
  split
  · rename_i hex
    obtain ⟨t, ht, hm⟩ := hex
    simpa [hm] using single_le_sum pos ht
  · exact sum_nonneg pos

/-- A lower bound on surviving mass for total weight one. The checks
need not be independent or identically distributed. -/
theorem survival_bound (hw : ∀ i ∈ s, 0 ≤ w i) (total : ∑ i ∈ s, w i = 1)
    (μ : τ → ℝ) (hμ : ∀ t ∈ T, |μ t| < R) :
    1 - ∑ t ∈ T, (∑ i ∈ s, w i * (e t i - μ t)^2) / (R - |μ t|)^2 ≤
    pathHeld s w R T e := by
  rw [survival_identity, total]
  exact sub_le_sub_left ((path_le_sum s w R T e hw).trans
    (sum_le_sum fun t ht => displaced_bound s w R (e t) (μ t) hw (hμ t ht))) 1

#print axioms centered_threshold
#print axioms displaced_bound
#print axioms survival_identity
#print axioms marginal_le_path
#print axioms path_le_sum
#print axioms survival_bound

end

/-! ### Registered Foundation Rung-4 `NodeMeta` Declarations -/
section RegisteredNodes
open Foundation.Meta

def node_survival_bound : NodeMeta :=
  { decl := ``survival_bound,
    rung := 4, kind := .proven, root := .controller,
    imports := ["MODEL: finite union bound on corridor exits; SCOPE: CB-003N occupancy bound", "PROVENANCE: lock-introduced (CB-003N, sha256=5242ac8db42dd5d1)"],
    title := "CB-003N [lock-introduced] — Pathwise corridor survival bound from single-time marginals",
    paper := "Paper 07H / Foundation:experiments/coherence_bridge/CorridorOccupancy.lean" }

end RegisteredNodes
end Foundation.Rung4.CoherenceBridge.SlabControl.CorridorOccupancy
