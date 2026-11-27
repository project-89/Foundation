/-
Rung 0 (substrate) — Deterministic Orthogonal Subspace-Truncation Error Trade-Off,
Reverse-Triangle-Inequality Residual Perturbation Bound, and Radial Sphere-Projection
(`shellProj`) Geometry.

This module proves exact inner-product-space and spherical geometry identities motivated
by geometric diagnostics of subspace truncation, reference-centroid perturbation, and
radial sphere projection (no empirical experiment or modelling correspondence is imported
or claimed here):

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. **Deterministic Orthogonal Subspace-Truncation Error Trade-Off:**
   - `orthogonal_truncation_error_tradeoff` & `orthogonal_truncation_improves_iff`:
     Algebraic Pythagorean identity: whenever `⟪n_par, s_perp⟫ = 0` and `⟪n_par, n_perp⟫ = 0`,
       `‖(s_par + n_par) - (s_par + s_perp)‖² - ‖(s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp)‖² = ‖s_perp‖² - ‖n_perp‖²`,
     so the truncated term has strictly smaller squared error iff `‖s_perp‖² < ‖n_perp‖²`.
   - `starProjection_truncation_error_tradeoff` & `starProjection_truncation_improves_iff`:
     Submodule orthogonal-projection instantiation: for any subspace `W : Submodule ℝ E`
     with `[W.HasOrthogonalProjection]`, signal `s`, perturbation `n`, and observation
     `z = s + n`,
       `‖W.starProjection z - s‖² - ‖z - s‖² = ‖s - W.starProjection s‖² - ‖n - W.starProjection n‖²`,
     so projecting `z` onto `W` strictly lowers squared error to `s` IF AND ONLY IF
     `‖s - W.starProjection s‖² < ‖n - W.starProjection n‖²`.
2. **Unit-Sphere Chord Identity & Reverse-Triangle-Inequality Residual Perturbation Bound:**
   - `unit_sq_dist_eq_two_one_sub_inner`: For unit vectors `u, v ∈ S(E)` (`‖u‖ = ‖v‖ = 1`),
     `‖u - v‖² = 2 (1 - ⟪u, v⟫)`.
   - `centroid_residual_concentration`: Reverse triangle inequality in any normed additive
     group: `|‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖`. (Purely deterministic metric bound;
     not probabilistic concentration of measure and not restricted to spheres.)
3. **Radial Sphere-Projection (`shellProj`) Identity & Improvement Criteria:**
   - `norm_shellProj`, `norm_centroid_le_radius` (plus edge-case helpers
     `shellProj_zero_vec`, `shellProj_zero_radius`, `shellProj_eq_self_on_shell`,
     `shellProj_neg_radius`, unregistered):
     Basic norm, on-shell fixed-point, closed-ball convex-combination bound
     (`‖∑ w_i • x_i‖ ≤ r`), and edge-case properties of `shellProj r x = (r / ‖x‖) • x`.
   - `shellProj_error_identity`: For any target `b` with `‖b‖ = r > 0` and any `x ≠ 0`,
     letting `cosθ = ⟪x, b⟫ / (‖x‖ * r)`:
       `‖x - b‖² - ‖shellProj r x - b‖² = (‖x‖ - r)² + 2 * r * (‖x‖ - r) * (1 - cosθ)`.
   - `shellProj_strictly_improves_outside_shell`: Whenever `‖x‖ > r > 0`, radial sphere
     projection strictly reduces squared distance to `b` (`‖shellProj r x - b‖² < ‖x - b‖²`)
     for every target `b` with `‖b‖ = r`.
   - `shellProj_improves_inside_shell_iff`: Whenever `0 < ‖x‖ < r`, projecting outward to
     the `r`-sphere strictly reduces squared distance to `b` (`‖b‖ = r`) IF AND ONLY IF
     `cosθ > (1 + ‖x‖ / r) / 2`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic inner-product-space and normed-group identities (no
  `CompleteSpace` assumption on `E` is required; projection theorems take
  `[W.HasOrthogonalProjection]`).
- Section 1 proves a deterministic Pythagorean identity (NOT statistical bias–variance
  decomposition over random noise).
- Section 2 (`centroid_residual_concentration`) is the deterministic reverse triangle
  inequality in any normed additive group (NOT probabilistic concentration of measure, NOT
  spherical-only, and contains no dark-memory model; the legacy declaration name is kept
  for compatibility).
- Section 3 (`shellProj r x := (r / ‖x‖) • x`) is pure radial scaling (RMSNorm-like), NOT
  LayerNorm (which subtracts the mean and applies affine gain/bias), and makes NO
  comparison against global Frobenius scaling.
- Lean total-function edge cases of `shellProj`:
  - `shellProj r 0 = 0` (`shellProj_zero_vec`; division-by-zero junk value `r / 0 = 0`,
    does NOT lie on the `r`-sphere when `r ≠ 0`);
  - `shellProj 0 x = 0` (`shellProj_zero_radius`);
  - For `r < 0` and `x ≠ 0`, `shellProj r x = -shellProj (-r) x` points antipodally to `x`
    with norm `-r = |r|` (`shellProj_neg_radius`).
  All geometric theorems below guard with `0 < r` and `x ≠ 0` (or `r < ‖x‖`).
- Does NOT claim that any empirical system occupies the `‖n_perp‖ > ‖s_perp‖` or
  high-cosine radial-projection regime.
- `NodeMeta.imports := []` follows `Foundation.Meta.NodeMeta.imports` (external carried
  results only; no empirical receipts are imported).
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.PlatonicSubspace

open Foundation.Meta
open scoped RealInnerProductSpace

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-! ## 1. Deterministic Orthogonal Subspace-Truncation Error Trade-Off -/

section SubspaceTruncation

/-- **Pythagorean Error Trade-Off of Orthogonal Subspace Truncation (Algebraic Form).**
Given vectors `s_par, s_perp, n_par, n_perp : E` with `⟪n_par, s_perp⟫ = 0` and
`⟪n_par, n_perp⟫ = 0`, comparing the truncated sum `s_par + n_par` against the full sum
`s_par + s_perp + (n_par + n_perp)` relative to `s_par + s_perp` gives:
  `‖(s_par + n_par) - (s_par + s_perp)‖² - ‖(s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp)‖² = ‖s_perp‖² - ‖n_perp‖²`.
(Only the two orthogonality hypotheses `h_np_sp` and `h_np_np` are used.) -/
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

/-- Algebraic strict-improvement characterization: under `⟪n_par, s_perp⟫ = 0` and
`⟪n_par, n_perp⟫ = 0`, the truncated sum has strictly smaller squared error than the full
sum IF AND ONLY IF `‖s_perp‖² < ‖n_perp‖²`. -/
theorem orthogonal_truncation_improves_iff
    (s_par s_perp n_par n_perp : E)
    (h_np_sp : inner ℝ n_par s_perp = 0)
    (h_np_np : inner ℝ n_par n_perp = 0) :
    ‖(s_par + n_par) - (s_par + s_perp)‖ ^ 2 <
      ‖(s_par + s_perp + (n_par + n_perp)) - (s_par + s_perp)‖ ^ 2 ↔
    ‖s_perp‖ ^ 2 < ‖n_perp‖ ^ 2 := by
  have h := orthogonal_truncation_error_tradeoff s_par s_perp n_par n_perp h_np_sp h_np_np
  constructor <;> intro hip <;> linarith

/-- **Orthogonal-Projection Subspace Truncation Error Trade-Off (`W.starProjection`).**
For any subspace `W : Submodule ℝ E` admitting orthogonal projection (`[W.HasOrthogonalProjection]`),
signal `s : E`, perturbation `n : E`, and observation `z = s + n`:
  `‖W.starProjection (s + n) - s‖² - ‖(s + n) - s‖² = ‖s - W.starProjection s‖² - ‖n - W.starProjection n‖²`. -/
theorem starProjection_truncation_error_tradeoff
    (W : Submodule ℝ E) [W.HasOrthogonalProjection] (s n : E) :
    ‖W.starProjection (s + n) - s‖ ^ 2 - ‖(s + n) - s‖ ^ 2 =
      ‖s - W.starProjection s‖ ^ 2 - ‖n - W.starProjection n‖ ^ 2 := by
  have hs_split : W.starProjection s + (s - W.starProjection s) = s := by abel
  have hn_split : W.starProjection n + (n - W.starProjection n) = n := by abel
  have h_np_mem : W.starProjection n ∈ W := Submodule.starProjection_apply_mem W n
  have h_sp_orth : s - W.starProjection s ∈ Wᗮ := Submodule.sub_starProjection_mem_orthogonal s
  have h_np_orth : n - W.starProjection n ∈ Wᗮ := Submodule.sub_starProjection_mem_orthogonal n
  have h_np_sp : inner ℝ (W.starProjection n) (s - W.starProjection s) = 0 :=
    Submodule.inner_right_of_mem_orthogonal h_np_mem h_sp_orth
  have h_np_np : inner ℝ (W.starProjection n) (n - W.starProjection n) = 0 :=
    Submodule.inner_right_of_mem_orthogonal h_np_mem h_np_orth
  have h := orthogonal_truncation_error_tradeoff
    (W.starProjection s) (s - W.starProjection s)
    (W.starProjection n) (n - W.starProjection n)
    h_np_sp h_np_np
  rw [map_add]
  have heq1 : (W.starProjection s + W.starProjection n) - s =
      (W.starProjection s + W.starProjection n) - (W.starProjection s + (s - W.starProjection s)) := by
    rw [hs_split]
  have heq2 : (s + n) - s =
      (W.starProjection s + (s - W.starProjection s) +
        (W.starProjection n + (n - W.starProjection n))) -
        (W.starProjection s + (s - W.starProjection s)) := by
    rw [hs_split, hn_split]
  rw [heq1, heq2]
  exact h

/-- **Orthogonal-Projection Subspace Truncation Strict-Improvement Criterion.**
Projecting `s + n` onto `W` strictly reduces squared error relative to `s` IF AND ONLY IF
the discarded orthogonal perturbation energy exceeds the discarded orthogonal signal energy:
  `‖W.starProjection (s + n) - s‖² < ‖(s + n) - s‖² ↔ ‖s - W.starProjection s‖² < ‖n - W.starProjection n‖²`. -/
theorem starProjection_truncation_improves_iff
    (W : Submodule ℝ E) [W.HasOrthogonalProjection] (s n : E) :
    ‖W.starProjection (s + n) - s‖ ^ 2 < ‖(s + n) - s‖ ^ 2 ↔
      ‖s - W.starProjection s‖ ^ 2 < ‖n - W.starProjection n‖ ^ 2 := by
  have h := starProjection_truncation_error_tradeoff W s n
  constructor <;> intro hip <;> linarith

end SubspaceTruncation

/-! ## 2. Unit-Sphere Chord Identity & Reverse-Triangle Residual Bound -/

section SphericalResidual

/-- Exact chord-cosine identity on the unit sphere `S(E)`: `‖u - v‖² = 2 (1 - ⟪u, v⟫)`. -/
theorem unit_sq_dist_eq_two_one_sub_inner {u v : E} (hu : ‖u‖ = 1) (hv : ‖v‖ = 1) :
    ‖u - v‖ ^ 2 = 2 * (1 - inner ℝ u v) := by
  rw [norm_sub_sq_real, hu, hv]
  ring

omit [InnerProductSpace ℝ E] in
/-- **Reverse-Triangle-Inequality Residual Perturbation Bound.**
In any normed additive commutative group, replacing a reference vector `c` by an
approximation `c_hat` perturbs the distance to any `z_B` by at most `‖c_hat - c‖`:
  `|‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖`.
(Deterministic metric bound; not probabilistic concentration of measure and not restricted
to spheres; legacy name retained for API compatibility.) -/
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

/-! ## 3. Radial Sphere-Projection (`shellProj`) Geometry -/

section ShellProjection

/-- Radial scaling of a vector `x` to the sphere of radius `r`: `shellProj r x := (r / ‖x‖) • x`.
Edge cases (total Lean definition):
- `shellProj r 0 = 0` (division-by-zero junk value `r / 0 = 0`, NOT on the `r`-sphere if `r ≠ 0`);
- `shellProj 0 x = 0`;
- For `r < 0` and `x ≠ 0`, `shellProj r x` points antipodally to `x` with norm `-r = |r|`.
Note: pure radial scaling (RMSNorm-like), NOT LayerNorm. -/
noncomputable def shellProj (r : ℝ) (x : E) : E :=
  (r / ‖x‖) • x

/-- Edge case: `shellProj r 0 = 0` (Lean division-by-zero junk value). -/
@[simp] theorem shellProj_zero_vec (r : ℝ) : shellProj r (0 : E) = 0 := by
  simp [shellProj]

/-- Edge case: `shellProj 0 x = 0`. -/
@[simp] theorem shellProj_zero_radius (x : E) : shellProj 0 x = 0 := by
  simp [shellProj]

/-- For `r > 0` and `x ≠ 0`, `shellProj r x` has norm exactly `r`. -/
theorem norm_shellProj {r : ℝ} (hr : 0 < r) {x : E} (hx : x ≠ 0) :
    ‖shellProj r x‖ = r := by
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  rw [shellProj, norm_smul, Real.norm_eq_abs, abs_of_pos (div_pos hr hnx),
      div_mul_cancel₀ _ (ne_of_gt hnx)]

/-- On-shell fixed-point property: if `‖x‖ = r > 0`, then `shellProj r x = x`. -/
theorem shellProj_eq_self_on_shell {r : ℝ} (hr : 0 < r) {x : E} (hx : ‖x‖ = r) :
    shellProj r x = x := by
  rw [shellProj, hx, div_self (ne_of_gt hr), one_smul]

/-- Edge case: for `r < 0` and `x ≠ 0`, `shellProj r x` points antipodally to `shellProj (-r) x`
and has norm `-r = |r|`. -/
theorem shellProj_neg_radius {r : ℝ} (hr : r < 0) {x : E} (hx : x ≠ 0) :
    shellProj r x = -shellProj (-r) x ∧ ‖shellProj r x‖ = -r := by
  have h1 : shellProj r x = -shellProj (-r) x := by
    simp [shellProj, neg_div]
  refine ⟨h1, ?_⟩
  rw [h1, norm_neg]
  exact norm_shellProj (neg_pos.mpr hr) hx

/-- **Convex-Combination Closed-Ball Bound.**
Any convex combination `c = ∑ i ∈ S, w i • x i` (`w_i ≥ 0`, `∑ w_i = 1`) of vectors in
the closed `r`-ball (`∀ i ∈ S, ‖x i‖ ≤ r`) remains in the closed `r`-ball: `‖c‖ ≤ r`.
Three mutually exclusive regimes arise for `c` when `r > 0`:
- (i) `0 < ‖c‖ < r` (strictly inside, nonzero): `shellProj_improves_inside_shell_iff` applies;
- (ii) `‖c‖ = r` (boundary, e.g. equal supported vectors): `shellProj r c = c`
  (`shellProj_eq_self_on_shell`), so the error difference is `0` and strict improvement cannot hold;
- (iii) `c = 0` (origin, e.g. a balanced antipodal pair): `shellProj r 0 = 0`
  (`shellProj_zero_vec`, junk value off the `r`-sphere), and no shell-improvement theorem applies. -/
theorem norm_centroid_le_radius {ι : Type*} (S : Finset ι) (w : ι → ℝ) (x : ι → E) (r : ℝ)
    (hw_nonneg : ∀ i ∈ S, 0 ≤ w i) (hw_sum : ∑ i ∈ S, w i = 1)
    (hx : ∀ i ∈ S, ‖x i‖ ≤ r) :
    ‖∑ i ∈ S, w i • x i‖ ≤ r := by
  calc ‖∑ i ∈ S, w i • x i‖
      ≤ ∑ i ∈ S, ‖w i • x i‖ := norm_sum_le S _
    _ = ∑ i ∈ S, w i * ‖x i‖ := by
        refine Finset.sum_congr rfl fun i hi => ?_
        rw [norm_smul, Real.norm_eq_abs, abs_of_nonneg (hw_nonneg i hi)]
    _ ≤ ∑ i ∈ S, w i * r := by
        refine Finset.sum_le_sum fun i hi => mul_le_mul_of_nonneg_left (hx i hi) (hw_nonneg i hi)
    _ = (∑ i ∈ S, w i) * r := (Finset.sum_mul S w r).symm
    _ = r := by rw [hw_sum, one_mul]

/-- **Exact Radial Sphere-Projection Error Identity.**
For any target `b` on the `r`-sphere (`‖b‖ = r > 0`) and any nonzero vector `x`,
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

/-- Outside the target sphere (`‖x‖ > r > 0`), radial sphere projection strictly reduces
squared Euclidean distance to every target `b` with `‖b‖ = r` (since `cosθ ≤ 1`). -/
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

/-- Inside the target sphere (`0 < ‖x‖ < r`), radial projection outward to the `r`-sphere
strictly reduces squared distance to `b` (`‖b‖ = r`) IF AND ONLY IF the cosine alignment
exceeds `(1 + ‖x‖ / r) / 2`. -/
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
    title := "PYTHAGOREAN TRUNCATION IDENTITY: under ⟪n_par, s_perp⟫ = ⟪n_par, n_perp⟫ = 0, ‖(s_par + n_par) - (s_par + s_perp)‖² - ‖n_par + n_perp‖² = ‖s_perp‖² - ‖n_perp‖²",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_orthogonal_truncation_improves_iff : Foundation.Meta.NodeMeta :=
  { decl := ``orthogonal_truncation_improves_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ALGEBRAIC TRUNCATION IMPROVEMENT IFF: under ⟪n_par, s_perp⟫ = ⟪n_par, n_perp⟫ = 0, truncated squared error is strictly smaller iff ‖s_perp‖² < ‖n_perp‖²",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_starProjection_truncation_error_tradeoff : Foundation.Meta.NodeMeta :=
  { decl := ``starProjection_truncation_error_tradeoff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE ORTHOGONAL-PROJECTION ERROR TRADE-OFF: ‖P_W(s + n) - s‖² - ‖(s + n) - s‖² = ‖s - P_W s‖² - ‖n - P_W n‖²",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_starProjection_truncation_improves_iff : Foundation.Meta.NodeMeta :=
  { decl := ``starProjection_truncation_improves_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE ORTHOGONAL-PROJECTION IMPROVEMENT IFF: ‖P_W(s + n) - s‖² < ‖(s + n) - s‖² iff ‖s - P_W s‖² < ‖n - P_W n‖²",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_unit_sq_dist_eq_two_one_sub_inner : Foundation.Meta.NodeMeta :=
  { decl := ``unit_sq_dist_eq_two_one_sub_inner,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIT-SPHERE CHORD IDENTITY: for ‖u‖ = ‖v‖ = 1, ‖u - v‖² = 2 (1 - ⟪u, v⟫)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_centroid_residual_concentration : Foundation.Meta.NodeMeta :=
  { decl := ``centroid_residual_concentration,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "REVERSE-TRIANGLE RESIDUAL PERTURBATION BOUND: in any normed group, |‖z_B - c_hat‖ - ‖z_B - c‖| ≤ ‖c_hat - c‖",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_norm_shellProj : Foundation.Meta.NodeMeta :=
  { decl := ``norm_shellProj,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RADIAL SPHERE-PROJECTION NORM: for r > 0 and x ≠ 0, ‖shellProj r x‖ = r",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_norm_centroid_le_radius : Foundation.Meta.NodeMeta :=
  { decl := ``norm_centroid_le_radius,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONVEX-COMBINATION CLOSED-BALL BOUND: any convex combination of vectors with ‖x_i‖ ≤ r lies in the closed ball ‖∑ w_i • x_i‖ ≤ r",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_shellProj_error_identity : Foundation.Meta.NodeMeta :=
  { decl := ``shellProj_error_identity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RADIAL SPHERE-PROJECTION ERROR IDENTITY: for ‖b‖ = r > 0 and x ≠ 0, ‖x - b‖² - ‖shellProj r x - b‖² = (‖x‖ - r)² + 2r(‖x‖ - r)(1 - cos θ)",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_shellProj_strictly_improves_outside_shell : Foundation.Meta.NodeMeta :=
  { decl := ``shellProj_strictly_improves_outside_shell,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "OUTSIDE-SPHERE RADIAL PROJECTION IMPROVEMENT: whenever ‖x‖ > r > 0 and ‖b‖ = r, ‖shellProj r x - b‖² < ‖x - b‖²",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

def node_shellProj_improves_inside_shell_iff : Foundation.Meta.NodeMeta :=
  { decl := ``shellProj_improves_inside_shell_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "INSIDE-SPHERE RADIAL PROJECTION IMPROVEMENT IFF: for 0 < ‖x‖ < r and ‖b‖ = r, ‖shellProj r x - b‖² < ‖x - b‖² iff cos θ > (1 + ‖x‖/r)/2",
    paper := "Platonic Centroid Lean Formalization 2026-11-26" }

end RegisteredNodes

end Foundation.Rung0.PlatonicSubspace

#print axioms Foundation.Rung0.PlatonicSubspace.orthogonal_truncation_error_tradeoff
#print axioms Foundation.Rung0.PlatonicSubspace.orthogonal_truncation_improves_iff
#print axioms Foundation.Rung0.PlatonicSubspace.starProjection_truncation_error_tradeoff
#print axioms Foundation.Rung0.PlatonicSubspace.starProjection_truncation_improves_iff
#print axioms Foundation.Rung0.PlatonicSubspace.unit_sq_dist_eq_two_one_sub_inner
#print axioms Foundation.Rung0.PlatonicSubspace.centroid_residual_concentration
#print axioms Foundation.Rung0.PlatonicSubspace.norm_shellProj
#print axioms Foundation.Rung0.PlatonicSubspace.norm_centroid_le_radius
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_error_identity
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_strictly_improves_outside_shell
#print axioms Foundation.Rung0.PlatonicSubspace.shellProj_improves_inside_shell_iff
