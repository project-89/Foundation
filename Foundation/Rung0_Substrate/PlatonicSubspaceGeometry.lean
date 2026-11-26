/-
Rung 0 (substrate) — Subspace Truncation Bias–Variance Trade-Off, Spherical
Dark-Memory Residual Concentration, and Pre-LN Shell-Radius Projection Law.

This module proves three exact geometric identities explaining Experiments E2/H5
(intrinsic dimension `D*` truncation vs. full rank), E4a/H7 (hub-space angular
dark-memory detection), and E5a (shell-radius projection vs. global Frobenius scaling):

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. `orthogonal_truncation_error_tradeoff`: For any target decomposition
   `s = s_par + s_perp` (`s_par ∈ W, s_perp ∈ Wᗮ`) and observation
   `z = s_par + s_perp + n_par + n_perp` (`n_par ∈ W, n_perp ∈ Wᗮ`), comparing the
   subspace-truncated estimator `z_par = s_par + n_par` against the full estimator `z`
   gives the exact Pythagorean identity:
     `‖z_par - s‖² - ‖z - s‖² = ‖s_perp‖² - ‖n_perp‖²`.
   Thus subspace truncation to `D*` strictly reduces alignment error IF AND ONLY IF
   eliminated orthogonal noise energy exceeds lost tail signal energy (`‖n_perp‖² > ‖s_perp‖²`).
2. `unit_sq_dist_eq_two_one_sub_inner` & `centroid_residual_concentration`:
   For unit vectors on `S^(d-1)`, `‖u - v‖² = 2 (1 - ⟪u, v⟫)`, and the observable
   distance from recipient key `z_B` to an imperfect centroid `c_hat` differs from the
   true Platonic distance `‖z_B - c‖` by at most `‖c_hat - c‖`.
3. `shellProj_error_identity` & `shellProj_strictly_improves_outside_shell` &
   `shellProj_improves_inside_shell_iff`:
   For any target `b` on the `r`-shell (`‖b‖ = r > 0`) and nonzero mapped key `x` with
   radial shell projection `shellProj r x = (r / ‖x‖) • x`, proves the exact identity:
     `‖x - b‖² - ‖shellProj r x - b‖² = (‖x‖ - r)² + 2 r (‖x‖ - r) (1 - cos θ)`.
   Consequently:
   - Outside the shell (`‖x‖ > r`), radial shell projection ALWAYS strictly lowers error.
   - Inside the shell (`0 < ‖x‖ < r`, e.g. norm shrinkage from multi-model averaging),
     projecting back to the `r`-shell strictly lowers error IF AND ONLY IF
     `cos θ > (1 + ‖x‖ / r) / 2`.

HARD BOUNDARY (do not round up):
- Proves exact Hilbert-space and spherical geometry identities. Does NOT claim that any
  specific LLM layer occupies the `‖n_perp‖ > ‖s_perp‖` or high-cosine shell regime
  without empirical measurement.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PlatonicSubspace

open Foundation.Meta
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-! ## 1. Subspace Truncation Bias–Variance Trade-Off (Explaining D* vs. Full Rank) -/

section SubspaceTruncation

/-- **Pythagorean Error Trade-Off of Orthogonal Subspace Truncation.**
Let a clean target decompose orthogonally as `s = s_par + s_perp` (`⟪s_par, s_perp⟫ = 0`)
and an estimator error decompose as `n = n_par + n_perp` with every parallel vector
orthogonal to every perpendicular vector. Comparing the truncated estimator
`z_trunc = s_par + n_par` against the full estimator `z_full = s + n` gives:
  `‖z_trunc - s‖² - ‖z_full - s‖² = ‖s_perp‖² - ‖n_perp‖²`. -/
theorem orthogonal_truncation_error_tradeoff
    (s_par s_perp n_par n_perp : E)
    (h_np_sp : inner ℝ n_par s_perp = 0)
    (h_np_np : inner ℝ n_par n_perp = 0) :
    ‖(s_par + n_par) - (s_par + s_perp)‖ ^ 2 -
      ‖(s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp)‖ ^ 2 =
    ‖s_perp‖ ^ 2 - ‖n_perp‖ ^ 2 := by
  have h1 : (s_par + n_par) - (s_par + s_perp) = n_par - s_perp := by abel
  have h2 : (s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp) = n_par + n_perp := by abel
  rw [h1, h2, norm_sub_sq_real, norm_add_sq_real, h_np_sp, h_np_np]
  ring

/-- Subspace truncation strictly beats the full estimator iff eliminated tail noise
exceeds discarded tail signal (`‖s_perp‖² < ‖n_perp‖²`). -/
theorem orthogonal_truncation_improves_iff
    (s_par s_perp n_par n_perp : E)
    (h_np_sp : inner ℝ n_par s_perp = 0)
    (h_np_np : inner ℝ n_par n_perp = 0) :
    ‖(s_par + n_par) - (s_par + s_perp)‖ ^ 2 <
      ‖(s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp)‖ ^ 2 ↔
    ‖s_perp‖ ^ 2 < ‖n_perp‖ ^ 2 := by
  have h := orthogonal_truncation_error_tradeoff s_par s_perp n_par n_perp h_np_sp h_np_np
  constructor <;> intro hip <;> linarith

end SubspaceTruncation

/-! ## 2. Spherical Chord Distance & Centroid Residual Concentration (E4a / H7) -/

section SphericalResidual

/-- Exact chord-cosine identity on the unit sphere: `‖u - v‖² = 2 (1 - ⟪u, v⟫)`. -/
theorem unit_sq_dist_eq_two_one_sub_inner {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    ‖u - v‖ ^ 2 = 2 * (1 - inner ℝ u v) := by
  rw [norm_sub_sq_real, hu, hv]
  ring

omit [InnerProductSpace ℝ E] in
/-- **Observable Centroid Residual Concentration.**
The observable residual `‖z_B - c_hat‖` against an empirical centroid `c_hat` tracks the
unobservable true Platonic residual `‖z_B - c‖` up to the centroid estimation error
`‖c_hat - c‖`: `|‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖`. -/
theorem centroid_residual_concentration (z_B c c_hat : E) :
    |‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖ := by
  have h1 : ‖z_B - c_hat‖ - ‖z_B - c‖ ≤ ‖c_hat - c‖ := by
    have htri := norm_add_le (z_B - c) (c - c_hat)
    have heq : (z_B - c) + (c - c_hat) = z_B - c_hat := by abel
    rw [heq, norm_sub_rev c c_hat] at htri
    linarith
  have h2 : ‖z_B - c‖ - ‖z_B - c_hat‖ ≤ ‖c_hat - c‖ := by
    have htri := norm_add_le (z_B - c_hat) (c_hat - c)
    have heq : (z_B - c_hat) + (c_hat - c) = z_B - c := by abel
    rw [heq] at htri
    linarith
  exact abs_le.mpr ⟨by linarith, h1⟩

end SphericalResidual

/-! ## 3. Pre-LN Shell-Radius Projection Law (E5a) -/

section ShellProjection

/-- Radial projection of a vector `x` onto the sphere of radius `r`. -/
noncomputable def shellProj (r : ℝ) (x : E) : E :=
  (r / ‖x‖) • x

/-- For `r > 0` and `x ≠ 0`, `shellProj r x` has norm exactly `r`. -/
theorem norm_shellProj {r : ℝ} (hr : 0 < r) {x : E} (hx : x ≠ 0) :
    ‖shellProj r x‖ = r := by
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  rw [shellProj, norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos hr hnx),
      div_mul_cancel₀ _ (ne_of_gt hnx)]

/-- **Exact Shell-Radius Projection Error Identity.**
For any target `b` on the `r`-shell (`‖b‖ = r > 0`) and any nonzero mapped key `x`,
letting `cosθ = ⟪x, b⟫ / (‖x‖ * r)`:
  `‖x - b‖² - ‖shellProj r x - b‖² = (‖x‖ - r)² + 2 * r * (‖x‖ - r) * (1 - cosθ)`. -/
theorem shellProj_error_identity
    {r : ℝ} (hr : 0 < r) {x b : E} (hx : x ≠ 0) (hb : ‖b‖ = r) :
    let cosθ := inner ℝ x b / (‖x‖ * r)
    ‖x - b‖ ^ 2 - ‖shellProj r x - b‖ ^ 2 =
      (‖x‖ - r) ^ 2 + 2 * r * (‖x‖ - r) * (1 - cosθ) := by
  intro cosθ
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have hnx_ne : ‖x‖ ≠ 0 := ne_of_gt hnx
  have hr_ne : r ≠ 0 := ne_of_gt hr
  have hnorm_p : ‖shellProj r x‖ = r := norm_shellProj hr hx
  have hinner_p : inner ℝ (shellProj r x) b = (r / ‖x‖) * inner ℝ x b := by
    rw [shellProj, inner_smul_left]
    simp
  rw [norm_sub_sq_real, norm_sub_sq_real, hb, hnorm_p, hinner_p]
  dsimp only [cosθ]
  field_simp [hnx_ne, hr_ne]
  ring

/-- Outside the target shell (`‖x‖ > r`), radial shell projection ALWAYS strictly reduces
squared Euclidean error (for every alignment angle, since `cosθ ≤ 1`). -/
theorem shellProj_strictly_improves_outside_shell
    {r : ℝ} (hr : 0 < r) {x b : E} (hb : ‖b‖ = r) (hgt : r < ‖x‖) :
    ‖shellProj r x - b‖ ^ 2 < ‖x - b‖ ^ 2 := by
  have hnx : 0 < ‖x‖ := lt_trans hr hgt
  have hx : x ≠ 0 := norm_pos_iff.mp hnx
  have hid := shellProj_error_identity hr hx hb
  dsimp only at hid
  have hcs : inner ℝ x b ≤ ‖x‖ * r := by
    calc inner ℝ x b ≤ |inner ℝ x b| := le_abs_self _
      _ ≤ ‖x‖ * ‖b‖ := abs_real_inner_le_norm x b
      _ = ‖x‖ * r := by rw [hb]
  have hcos_le : inner ℝ x b / (‖x‖ * r) ≤ 1 :=
    (div_le_one (mul_pos hnx hr)).mpr hcs
  have hterm2 : 0 ≤ 2 * r * (‖x‖ - r) * (1 - inner ℝ x b / (‖x‖ * r)) := by
    have h1 : 0 ≤ 2 * r * (‖x‖ - r) := by nlinarith
    have h2 : 0 ≤ 1 - inner ℝ x b / (‖x‖ * r) := by linarith
    exact mul_nonneg h1 h2
  have hterm1 : 0 < (‖x‖ - r) ^ 2 := sq_pos_of_pos (by linarith)
  linarith

/-- Inside the target shell (`0 < ‖x‖ < r`, e.g. norm contraction from centroid averaging),
projecting outward to the `r`-shell strictly reduces squared error IF AND ONLY IF
the cosine alignment exceeds `(1 + ‖x‖ / r) / 2`. -/
theorem shellProj_improves_inside_shell_iff
    {r : ℝ} (hr : 0 < r) {x b : E} (hx : x ≠ 0) (hb : ‖b‖ = r) (hlt : ‖x‖ < r) :
    ‖shellProj r x - b‖ ^ 2 < ‖x - b‖ ^ 2 ↔
      (1 + ‖x‖ / r) / 2 < inner ℝ x b / (‖x‖ * r) := by
  have hid := shellProj_error_identity hr hx hb
  dsimp only at hid
  have hr_ne : r ≠ 0 := ne_of_gt hr
  have hdiff_pos : 0 < r - ‖x‖ := by linarith
  have hfactor :
      (‖x‖ - r) ^ 2 + 2 * r * (‖x‖ - r) * (1 - inner ℝ x b / (‖x‖ * r)) =
        2 * r * (r - ‖x‖) * (inner ℝ x b / (‖x‖ * r) - (1 + ‖x‖ / r) / 2) := by
    field_simp [hr_ne]
    ring
  rw [hfactor] at hid
  have hcoeff : 0 < 2 * r * (r - ‖x‖) := by positivity
  constructor
  · intro hlt_err
    have hpos : 0 < 2 * r * (r - ‖x‖) * (inner ℝ x b / (‖x‖ * r) - (1 + ‖x‖ / r) / 2) := by
      linarith
    have hsub : 0 < inner ℝ x b / (‖x‖ * r) - (1 + ‖x‖ / r) / 2 :=
      pos_of_mul_pos_right hpos (le_of_lt hcoeff)
    linarith
  · intro hcos
    have hpos : 0 < 2 * r * (r - ‖x‖) * (inner ℝ x b / (‖x‖ * r) - (1 + ‖x‖ / r) / 2) :=
      mul_pos hcoeff (by linarith)
    linarith

end ShellProjection

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_orthogonal_truncation_error_tradeoff : Foundation.Meta.NodeMeta :=
  { decl := ``orthogonal_truncation_error_tradeoff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE TRUNCATION TRADE-OFF: projecting onto D* reduces squared error iff eliminated orthogonal noise energy exceeds lost tail signal energy (‖n_perp‖² > ‖s_perp‖²)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_centroid_residual_concentration : Foundation.Meta.NodeMeta :=
  { decl := ``centroid_residual_concentration,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CENTROID RESIDUAL CONCENTRATION: observable hub residual |‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖ tracks true Platonic alignment up to centroid error",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_shellProj_error_identity : Foundation.Meta.NodeMeta :=
  { decl := ``shellProj_error_identity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PRE-LN SHELL PROJECTION LAW: ‖x - b‖² - ‖shellProj_r(x) - b‖² = (‖x‖ - r)² + 2r(‖x‖ - r)(1 - cos θ); always improves outside shell, improves inside iff cos θ > (1 + ‖x‖/r)/2",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

end RegisteredNodes

end Foundation.Rung0.PlatonicSubspace

#print axioms Foundation.Rung0.PlatonicSubspace.orthogonal_truncation_error_tradeoff
#print axioms Foundation.Rung0.PlatonicSubspace.centroid_residual_concentration
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_error_identity
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_strictly_improves_outside_shell
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_improves_inside_shell_iff
