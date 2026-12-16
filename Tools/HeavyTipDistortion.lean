/-
A geometric check on replacing an oriented group by a single ball.
Radii add for hard overlap. A designated donor is in contact when its
surface gap to the probe is strictly between zero and the window width.
These tests do not determine a smooth interaction energy or its gradient.
-/
import Mathlib.Analysis.Complex.Basic
import Mathlib.Analysis.InnerProductSpace.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum
import Mathlib.Tactic.FinCases

set_option autoImplicit false
noncomputable section
namespace HeavyTipDistortion

section Metric
variable {E ι : Type*} [MetricSpace E]

/-- Every site strictly clears the probe of radius a. -/
def clear (x : ι → E) (r : ι → ℝ) (p : E) (a : ℝ) : Prop :=
  ∀ i, r i + a < dist (x i) p

/-- Moving a site to the proxy center and changing its radius can each
shift the signed surface gap. The bound is independent of the probe. -/
theorem gap_error (x c p : E) (r R a : ℝ) :
    |(dist x p - (r + a)) - (dist c p - (R + a))| ≤ dist x c + |r - R| := by
  rw [show dist x p - (r + a) - (dist c p - (R + a)) =
    (dist x p - dist c p) - (r - R) by ring]
  exact (abs_sub _ _).trans (add_le_add_left (abs_dist_sub_le x c p) _)

/-- An enclosing proxy with the same window cannot miss a contact by
being too far away. An undersized radial reach is necessary for that miss. -/
theorem missed_reach {x c p : E} {r R a w : ℝ}
    (near : dist x p < r + a + w) (far : R + a + w < dist c p) :
    R < dist x c + r := by
  linarith only [near, far, dist_triangle c x p, dist_comm x c]

end Metric

section Direction
open scoped RealInnerProductSpace
variable {E ι : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- In coordinates relative to the proxy center, the projection of
each site onto the probe direction decides whether the pose clears it. -/
theorem clear_iff (x : ι → E) (r : ι → ℝ) (p : E) (a : ℝ)
    (hr : ∀ i, 0 ≤ r i + a) :
    clear x r p a ↔
      ∀ i, 2 * ⟪x i, p⟫ < ‖x i‖ ^ 2 + ‖p‖ ^ 2 - (r i + a) ^ 2 := by
  apply forall_congr'
  intro i
  rw [← sq_lt_sq₀ (hr i) dist_nonneg, dist_eq_norm, norm_sub_sq_real]
  constructor <;> intro h <;> linarith only [h]

/-- On a clear pose the donor reaches the open contact window exactly
when its projection exceeds a second, lower bound. -/
theorem contact_iff {x : ι → E} {r : ι → ℝ} {p : E} {a w : ℝ}
    (h : clear x r p a) (d : ι) (hw : 0 ≤ r d + a + w) :
    (r d + a < dist (x d) p ∧ dist (x d) p < r d + a + w) ↔
      ‖x d‖ ^ 2 + ‖p‖ ^ 2 - (r d + a + w) ^ 2 < 2 * ⟪x d, p⟫ := by
  rw [and_iff_right (h d), ← sq_lt_sq₀ dist_nonneg hw, dist_eq_norm, norm_sub_sq_real]
  constructor <;> intro hh <;> linarith only [hh]

end Direction

/- A planar section of Euclidean space, using complex numbers as coordinates.
All sites and probes have radius 1. The proxy has radius 3, window width 2.
Site 0 is the donor. A turn moves every site and fixes the centroid. -/
namespace Witness
open Complex

def sites : Fin 3 → ℂ := ![4, -2 + 2 * I, -2 - 2 * I]
def turn (z : ℂ) : ℂ := I * z
def side : ℂ := 3 * I
def front : ℂ := 7

theorem rigid : Isometry turn ∧ turn 0 = 0 := by
  refine ⟨Isometry.of_dist_eq ?_, by simp [turn]⟩
  intro x y
  rw [dist_eq_norm, dist_eq_norm, turn, turn, ← mul_sub, norm_mul, norm_I, one_mul]

private theorem lower {x y : ℂ} {a : ℝ} (ha : 0 ≤ a) :
    a < dist x y ↔ a ^ 2 < normSq (x - y) := by
  rw [← sq_lt_sq₀ ha dist_nonneg, dist_eq_norm, Complex.sq_norm]

private theorem upper {x y : ℂ} {a : ℝ} (ha : 0 ≤ a) :
    dist x y < a ↔ normSq (x - y) < a ^ 2 := by
  rw [← sq_lt_sq₀ dist_nonneg ha, dist_eq_norm, Complex.sq_norm]

/-- The triangle has nonzero area, zero centroid in both poses and
pairwise disjoint site balls. The donor protrudes beyond the proxy. -/
theorem shape :
    ((star (sites 1 - sites 0)) * (sites 2 - sites 0)).im ≠ 0 ∧
    (∑ i, sites i) = 0 ∧ (∑ i, turn (sites i)) = 0 ∧
    (∀ i j, i ≠ j → 1 + 1 < dist (sites i) (sites j)) ∧
    3 < dist (sites 0) 0 := by
  have h₂ : sites 2 = -2 - 2 * I := rfl
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · rw [h₂]
    norm_num [sites, Complex.star_def]
  · rw [Fin.sum_univ_three, h₂]
    apply Complex.ext <;> norm_num [sites]
  · rw [Fin.sum_univ_three, h₂]
    apply Complex.ext <;> norm_num [sites, turn]
  · intro i j
    rw [lower (by norm_num)]
    fin_cases i <;> fin_cases j <;> norm_num [sites, normSq_apply]
  · rw [lower (by norm_num)]
    norm_num [sites, normSq_apply]

/-- The proxy strictly overlaps the side probe in both orientations.
Only after turning does an actual site overlap it. -/
theorem false_overlap :
    dist 0 side < 3 + 1 ∧ clear sites (fun _ => 1) side 1 ∧
    dist (turn (sites 0)) side < 1 + 1 := by
  refine ⟨?_, ?_, ?_⟩
  · rw [upper (by norm_num)]
    norm_num [side, normSq_apply]
  · intro i
    rw [lower (by norm_num)]
    fin_cases i <;> norm_num [sites, side, normSq_apply]
  · rw [upper (by norm_num)]
    norm_num [turn, sites, side, normSq_apply]

/-- The front probe is beyond the proxy's entire contact window.
The donor is strictly inside its own window before the turn. Both
poses are clear, and after turning the donor is out of range. -/
theorem missed_contact :
    3 + 1 + 2 < dist 0 front ∧ clear sites (fun _ => 1) front 1 ∧
    (1 + 1 < dist (sites 0) front ∧ dist (sites 0) front < 1 + 1 + 2) ∧
    clear (turn ∘ sites) (fun _ => 1) front 1 ∧
    1 + 1 + 2 < dist (turn (sites 0)) front := by
  refine ⟨?_, ?_, ⟨?_, ?_⟩, ?_, ?_⟩
  · rw [lower (by norm_num)]
    norm_num [front, normSq_apply]
  · intro i
    rw [lower (by norm_num)]
    fin_cases i <;> norm_num [sites, front, normSq_apply]
  · rw [lower (by norm_num)]
    norm_num [sites, front, normSq_apply]
  · rw [upper (by norm_num)]
    norm_num [sites, front, normSq_apply]
  · intro i
    rw [lower (by norm_num)]
    fin_cases i <;> norm_num [Function.comp, turn, sites, front, normSq_apply]
  · rw [lower (by norm_num)]
    norm_num [turn, sites, front, normSq_apply]

/-- Both probes fit together. Even with the radius freely chosen, the
unchanged centroid and window force a false overlap or a missed contact
on the original pose certified above. -/
theorem no_joint_radius :
    1 + 1 < dist side front ∧
    ∀ R : ℝ, dist 0 side < R + 1 ∨ R + 1 + 2 < dist 0 front := by
  constructor
  · rw [lower (by norm_num)]
    norm_num [side, front, normSq_apply]
  · intro R
    rcases le_total 3 R with h | h
    · left
      linarith only [h, false_overlap.1]
    · right
      linarith only [h, missed_contact.1]

end Witness

#print axioms gap_error
#print axioms missed_reach
#print axioms clear_iff
#print axioms contact_iff
#print axioms Witness.rigid
#print axioms Witness.shape
#print axioms Witness.false_overlap
#print axioms Witness.missed_contact
#print axioms Witness.no_joint_radius

end HeavyTipDistortion
