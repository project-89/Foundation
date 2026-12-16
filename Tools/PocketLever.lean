/-
A length change and a rotation of the downstream part of a chain act on a
tracked point. For a hinge, q is the foot on the fixed axis and r is *the
perpendicular distance to that axis*, not arc length along the chain. The
two radii need not agree in the first identity. The finite-chain bound
uses the actual intermediate radii and permits different axes at each step.
No assumptions about experimental angles or the contact model are needed.
-/
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Bounds
import Mathlib.Tactic.Abel
import Mathlib.Tactic.Ring

set_option autoImplicit false
noncomputable section
namespace PocketLever
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Both increasing the radius and turning it, around a common pivot. -/
theorem placement_sq (q u v : E) (r s δ : ℝ)
    (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) (huv : ⟪u, v⟫ = Real.cos δ) :
    dist (q + r • u) (q + s • v) ^ 2 =
      (r - s) ^ 2 + 4 * r * s * Real.sin (δ / 2) ^ 2 := by
  rw [dist_add_left, dist_eq_norm, norm_sub_sq_real, real_inner_smul_left,
    real_inner_smul_right, huv, norm_smul, norm_smul, hu, hv, mul_one, mul_one,
    Real.norm_eq_abs, Real.norm_eq_abs, sq_abs, sq_abs, Real.sin_sq_eq_half_sub,
    show 2 * (δ / 2) = δ by ring]
  ring

/-- A pure bond-length edit translates the entire downstream segment. The
fixed offset of the tracked point is absorbed in q. -/
theorem length_change (q u : E) (r s : ℝ) (hu : ‖u‖ = 1) :
    dist (q + r • u) (q + s • u) = |r - s| := by
  rw [dist_add_left, dist_eq_norm, ← sub_smul, norm_smul, hu, mul_one, Real.norm_eq_abs]

/-- Plane transverse to a hinge, with initial ray u. For a spatial hinge
the axis passes through q perpendicular to this plane. -/
structure Plane (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  u : E
  v : E
  hu : ‖u‖ = 1
  hv : ‖v‖ = 1
  huv : ⟪u, v⟫ = 0

def ray (P : Plane E) (δ : ℝ) : E := Real.cos δ • P.u + Real.sin δ • P.v

theorem ray_spec (P : Plane E) (δ : ℝ) :
    ‖ray P δ‖ = 1 ∧ ⟪P.u, ray P δ⟫ = Real.cos δ := by
  constructor
  · apply (sq_eq_sq₀ (norm_nonneg _) zero_le_one).mp
    unfold ray
    rw [norm_add_sq_real, real_inner_smul_left, real_inner_smul_right, P.huv,
      norm_smul, norm_smul, P.hu, P.hv, Real.norm_eq_abs, Real.norm_eq_abs]
    simp only [mul_one, mul_zero, add_zero, sq_abs, one_pow]
    rw [add_comm, Real.sin_sq_add_cos_sq]
  · simp [ray, inner_add_right, real_inner_smul_right, P.huv, P.hu]

/-- Exact lever-arm (chord) law, including points on the hinge axis. -/
theorem hinge (q : E) (P : Plane E) {r : ℝ} (hr : 0 ≤ r) (δ : ℝ) :
    dist (q + r • P.u) (q + r • ray P δ) = 2 * r * |Real.sin (δ / 2)| := by
  obtain ⟨hunit, hangle⟩ := ray_spec P δ
  apply (sq_eq_sq₀ dist_nonneg (mul_nonneg (mul_nonneg zero_le_two hr) (abs_nonneg _))).mp
  rw [placement_sq q P.u (ray P δ) r r δ P.hu hunit hangle, mul_pow, sq_abs]
  ring

/-- Angles are in radians. No small-angle approximation is used. -/
theorem hinge_le (q : E) (P : Plane E) {r : ℝ} (hr : 0 ≤ r) (δ : ℝ) :
    dist (q + r • P.u) (q + r • ray P δ) ≤ r * |δ| := by
  rw [hinge q P hr]
  calc
    _ ≤ 2 * r * |δ / 2| :=
      mul_le_mul_of_nonneg_left Real.abs_sin_le_abs (mul_nonneg zero_le_two hr)
    _ = _ := by
      rw [abs_div, abs_of_pos (zero_lt_two : (0 : ℝ) < 2)]
      ring

/-- Allowed elementary edits with their individual displacement bounds.
A turn may use a fresh pivot and plane in the current chain coordinates. -/
inductive Edit : E → E → ℝ → Prop where
  | length (q u : E) (r s : ℝ) (hu : ‖u‖ = 1) :
      Edit (q + r • u) (q + s • u) |r - s|
  | turn (q : E) (P : Plane E) (r δ : ℝ) (hr : 0 ≤ r) :
      Edit (q + r • P.u) (q + r • ray P δ) (r * |δ|)

theorem Edit.bound {x y : E} {b : ℝ} (h : Edit x y b) : dist x y ≤ b := by
  cases h with
  | length q u r s hu => exact (length_change q u r s hu).le
  | turn q P r δ hr => exact hinge_le q P hr δ

/-- A finite sequence of edits need not rotate about commuting axes. -/
theorem chain_bound (x : ℕ → E) (b : ℕ → ℝ) (n : ℕ)
    (h : ∀ i < n, Edit (x i) (x (i+1)) (b i)) :
    dist (x 0) (x n) ≤ ∑ i ∈ Finset.range n, b i :=
  dist_le_range_sum_of_dist_le n fun {i} hi => (h i hi).bound

/-- In a common coordinate system the drift of a placed site has a cross
term between anchor motion and local displacement. They can cancel. -/
theorem local_split (x y a b : E) :
    dist (x + a) (y + b) ^ 2 =
      ‖x - y‖ ^ 2 + 2 * ⟪x - y, a - b⟫ + ‖a - b‖ ^ 2 := by
  rw [dist_eq_norm, show x + a - (y + b) = (x - y) + (a - b) by abel, norm_add_sq_real]

/-- A shared rigid motion does not change a pocket distance. -/
theorem rigid_pocket (R : E ≃ₗᵢ[ℝ] E) (d x y : E) :
    dist (d + R x) (d + R y) = dist x y := by
  rw [dist_add_left, R.dist_map]

omit [InnerProductSpace ℝ E] in
/-- The change in separation of two moving sites is bounded by their
relative displacement, which can be much smaller than either displacement. -/
theorem relative_drift (x y a b : E) :
    |dist x a - dist y b| ≤ ‖(x - y) - (a - b)‖ := by
  rw [dist_eq_norm, dist_eq_norm, show x - y - (a - b) = (x - a) - (y - b) by abel]
  exact abs_norm_sub_norm_le _ _

/-- Drift of the distance to a fixed pocket anchor z. In an anchor-fixed
frame only the edits relative to that anchor need be supplied. -/
theorem pocket_bound (x : ℕ → E) (b : ℕ → ℝ) (n : ℕ) (z : E)
    (h : ∀ i < n, Edit (x i) (x (i+1)) (b i)) :
    |dist (x 0) z - dist (x n) z| ≤ ∑ i ∈ Finset.range n, b i :=
  (abs_dist_sub_le _ _ _).trans (chain_bound x b n h)

#print axioms placement_sq
#print axioms length_change
#print axioms ray_spec
#print axioms hinge
#print axioms hinge_le
#print axioms Edit.bound
#print axioms chain_bound
#print axioms local_split
#print axioms rigid_pocket
#print axioms relative_drift
#print axioms pocket_bound

end PocketLever
