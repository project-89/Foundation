/-
Kinematics of one internal angle. We assume an orthonormal input frame and
that its three vectors transform by the same ambient linear isometry when the
backbone moves. In dimension three this includes all proper rotations. This
does not assert a particular algorithm for constructing a frame, especially
at a degenerate backbone, or covariance of a handed construction under
reflections. The cone angle is supplied.
-/
import Mathlib.Analysis.InnerProductSpace.LinearMap
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.NormNum

set_option autoImplicit false
noncomputable section
namespace RotorCone
open scoped RealInnerProductSpace

structure Triad (E : Type*) [NormedAddCommGroup E] [InnerProductSpace ℝ E] where
  e : E
  a : E
  b : E
  he : ‖e‖ = 1
  ha : ‖a‖ = 1
  hb : ‖b‖ = 1
  ea : ⟪e, a⟫ = 0
  eb : ⟪e, b⟫ = 0
  ab : ⟪a, b⟫ = 0

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

def around (f : Triad E) (θ : ℝ) : E := Real.cos θ • f.a + Real.sin θ • f.b

def direction (f : Triad E) (θ : ℝ) : E :=
  (1 / 3 : ℝ) • f.e + (Real.sqrt 8 / 3) • around f θ

def site (x : E) (f : Triad E) (L θ : ℝ) : E := x + L • direction f θ

private theorem around_orthogonal (f : Triad E) (θ : ℝ) :
    ⟪f.e, around f θ⟫ = 0 := by
  simp [around, inner_add_right, real_inner_smul_right, f.ea, f.eb]

private theorem around_unit (f : Triad E) (θ : ℝ) : ‖around f θ‖ ^ 2 = 1 := by
  unfold around
  rw [norm_add_sq_real, real_inner_smul_left, real_inner_smul_right,
      f.ab, norm_smul, norm_smul, f.ha, f.hb, Real.norm_eq_abs, Real.norm_eq_abs]
  simp only [mul_one, mul_zero, add_zero, sq_abs]
  linarith [Real.sin_sq_add_cos_sq θ]

theorem axis_projection (f : Triad E) (θ : ℝ) : ⟪f.e, direction f θ⟫ = 1 / 3 := by
  simp [direction, inner_add_right, real_inner_smul_right,
    f.he, around_orthogonal]

theorem unit_direction (f : Triad E) (θ : ℝ) : ‖direction f θ‖ = 1 := by
  have h : ‖direction f θ‖ ^ 2 = 1 := by
    unfold direction
    rw [norm_add_sq_real, real_inner_smul_left, real_inner_smul_right,
        around_orthogonal, norm_smul, norm_smul, f.he, Real.norm_eq_abs, Real.norm_eq_abs]
    simp only [mul_one, mul_zero, add_zero, mul_pow, sq_abs, around_unit, div_pow,
      Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 8)]
    norm_num
  nlinarith [norm_nonneg (direction f θ)]

/-- Even a change of axial length or a sign reversal cannot realize this direction. -/
theorem off_axis (f : Triad E) (θ r : ℝ) : direction f θ ≠ r • f.e := by
  intro h
  have hdot := axis_projection f θ
  rw [h, real_inner_smul_right, real_inner_self_eq_norm_sq, f.he] at hdot
  have hlen := unit_direction f θ
  rw [h, norm_smul, f.he, Real.norm_eq_abs, mul_one, show r = 1 / 3 by linarith] at hlen
  norm_num at hlen

/-- At nonzero reach the internal angle gives genuinely different positions. -/
theorem distinct_sites (x : E) (f : Triad E) {L : ℝ} (hL : L ≠ 0) :
    site x f L 0 ≠ site x f L Real.pi := by
  intro h
  have hdir := smul_right_injective E hL (add_left_cancel h :
    L • direction f 0 = L • direction f Real.pi)
  have ht := congrArg (fun v => ⟪f.a, v⟫) hdir
  simp [direction, around, inner_add_right, real_inner_smul_right,
    f.ha, real_inner_comm f.e f.a, f.ea] at ht
  linarith [Real.sqrt_pos.2 (by norm_num : (0 : ℝ) < 8)]

/-- Frame transformation hypothesis, including both transverse vectors. -/
def rotate (R : E ≃ₗᵢ[ℝ] E) (f : Triad E) : Triad E where
  e := R f.e
  a := R f.a
  b := R f.b
  he := (R.norm_map _).trans f.he
  ha := (R.norm_map _).trans f.ha
  hb := (R.norm_map _).trans f.hb
  ea := (R.inner_map_map _ _).trans f.ea
  eb := (R.inner_map_map _ _).trans f.eb
  ab := (R.inner_map_map _ _).trans f.ab

theorem direction_covariant (R : E ≃ₗᵢ[ℝ] E) (f : Triad E) (θ : ℝ) :
    direction (rotate R f) θ = R (direction f θ) := by
  simp [direction, around, rotate]

theorem site_covariant (R : E ≃ₗᵢ[ℝ] E) (d x : E) (f : Triad E) (L θ : ℝ) :
    site (d + R x) (rotate R f) L θ = d + R (site x f L θ) := by
  simp [site, direction_covariant, add_assoc]

theorem pair_invariant (R : E ≃ₗᵢ[ℝ] E) (d x y : E) (f g : Triad E) (L M θ φ : ℝ) :
    dist (site (d + R x) (rotate R f) L θ) (site (d + R y) (rotate R g) M φ) =
      dist (site x f L θ) (site y g M φ) := by
  rw [site_covariant, site_covariant, dist_add_left, R.dist_map]

#print axioms axis_projection
#print axioms unit_direction
#print axioms off_axis
#print axioms distinct_sites
#print axioms direction_covariant
#print axioms site_covariant
#print axioms pair_invariant
end RotorCone
