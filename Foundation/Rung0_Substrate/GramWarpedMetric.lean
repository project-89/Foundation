/-
Rung 0 (substrate) — GOLDEN MANIFOLD & GRAM WARPED PULLBACK QUADRATIC FORM,
FIXED-ENDPOINT PATH ENERGY COMPARISON, PROCRUSTES FRAME INVARIANCE & RADIAL SHELL GEOMETRY
(Family 2).

Formalizes the GRAM warped pullback symmetric positive-semidefinite bilinear form on any real
inner-product space `E`:
  `gramWarpedInner J gradS u v = ⟪J u, J v⟫ + ⟪gradS, u⟫ · ⟪gradS, v⟫`
  `gramWarpedForm  J gradS v   = ‖J v‖² + ⟪gradS, v⟫²`
connecting off-manifold penalty geometry directly to `PlatonicProcrustes` (Gram-rigidity frame
invariance), `PlatonicSubspaceGeometry` (`shellProj`), `NormalizedResidualRetraction`
(`normalizedResidualUpdate`), `PlatonicOscillatorBridge` (shell distance reduction), and
spine-rooted `BridgeLohe.loheRHS`.

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Symmetric Bilinear Form, Positive-Definiteness & Seminorm Structure:**
   - Full bilinearity (left & right additivity and scalar multiplication), symmetry, non-negativity.
   - Explicit positive-definiteness criterion when `ker J ∩ (gradS)⊥ = {0}`
     (`gramWarpedForm_pos_of_ker_inter_orth`) and when `J` is injective.
   - Cauchy–Schwarz (`gramWarpedInner_cauchy_schwarz`), Minkowski triangle inequality
     (`gramWarpedForm_sqrt_triangle`), absolute homogeneity (`gramWarpedForm_sqrt_smul`), and
     explicit Mathlib `Seminorm ℝ E` (`gramWarpedSeminorm`).
2. **Off-Manifold Stretch, Pullback Comparison & Fixed-Endpoint Orthogonal Competitor Law:**
   - `gramWarpedForm_strict_gt_offManifold`: `‖J v‖² < gramWarpedForm J gradS v ↔ ⟪gradS, v⟫ ≠ 0`.
   - `warpedPathEnergy_gt_pullback_of_offManifold_step`: under left-endpoint polyline discretization
     (without `1/Δt` factor), any step with `⟪gradS (γ k), γ(k+1) - γ(k)⟫ ≠ 0` strictly raises
     warped path energy above pure pullback energy on the same path.
   - `projected_path_strictly_beats_offSubspace_excursion`: fixed-endpoint competitor theorem
     for any subspace `B` (`[B.HasOrthogonalProjection]`), normal vector `u ∈ Bᗮ`, and discrete
     path `γ` with endpoints `γ 0, γ n ∈ B`: the orthogonally projected path `γ_B k := B.starProjection (γ k)`
     has the same endpoints, lies in `B`, and lowers energy (`J = id`, `gradS = u`) by the exact
     sum `∑ k, (‖d_k - B.starProjection d_k‖² + ⟪u, d_k⟫²)`, which is strictly positive whenever
     any step `d_k = γ(k+1) - γ(k) ∉ B` (equivalently, via `exists_step_not_mem_of_vertex_not_mem`,
     whenever any vertex leaves `B` or has `⟪u, γ k⟫ ≠ 0`). *Disclosure:* strictness already holds
     at `u = 0` from the Euclidean Pythagorean split `‖d_k⊥‖² > 0`; the normal warp `u ∈ Bᗮ` adds
     the further non-negative penalty `⟪u, d_k⟫²` on every step.
3. **Target Linear-Isometry Invariance, Domain Equivariance & PlatonicProcrustes Bridge:**
   - `gramWarpedInner_linearIsometry` & `gramWarpedForm_linearIsometry`: invariant under ANY
     (not necessarily surjective) linear isometry `R : F →ₗᵢ[ℝ] F'`.
   - `gramWarpedInner_domain_isometry` & `gramWarpedForm_domain_isometry`: equivariant under
     domain isometries `Q : E ≃ₗᵢ[ℝ] E'`.
   - `gramWarpedForm_invariant_of_equal_gram`: genuine bridge calling
     `PlatonicProcrustes.platonic_rotation_exists_on_span` and `platonic_rotation_unique_on_span` —
     equal Gram matrices on target clouds `a, b` yield a unique span linear isometry `R` whose
     post-composition with any continuous linear map `J` preserves `gramWarpedInner` and
     `gramWarpedForm` identically.
4. **Signed-Distance vs. Squared-Distance Radial Shell Scores & Honest Tangential-Step Accounting:**
   - **Non-vanishing signed-distance score** `signedShellDist r x := ‖x‖ - r` with exact Fréchet
     gradient `radialUnitNormal x := ‖x‖⁻¹ • x` (`hasFDerivAt_signedShellDist` for all `x ≠ 0`),
     which strictly penalizes every nonzero radial velocity (`⟪x, v⟫ ≠ 0`) **even at points on
     the shell `‖x‖ = r`**, while leaving every tangential velocity (`⟪x, v⟫ = 0`) unwarped!
   - **Squared-distance score** `radialShellScore r x := (1/2) (‖x‖ - r)²` with exact Fréchet
     gradient `radialShellGrad r x := (‖x‖ - r) • radialUnitNormal x` (`hasFDerivAt_radialShellScore`
     for `x ≠ 0`; `hasFDerivAt_radialShellScore_zero_of_r_eq_zero` at `x = 0, r = 0`; and
     `differentiableAt_radialShellScore_zero_iff` proving under `[Nontrivial E]` that
     `radialShellScore r` is differentiable at `0` iff `r = 0`).
   - Explicitly records **first-order blindness at the manifold** for `radialShellScore`: on the
     shell `‖x‖ = r`, `radialShellGrad r x = 0`, so `gramWarpedForm J (radialShellGrad r x) v = ‖J v‖²`
     in EVERY direction (including radial!).
   - `tangentStep_radial_warp_and_retraction` (with concrete non-vacuity witness on `ℝ²`!):
     for a unit point `x` and nonzero tangent step `v` (`⟪v, x⟫ = 0`, `v ≠ 0`):
     (i) at the base point `x`, the tangent step `v` incurs ZERO radial warp under BOTH
         `radialShellGrad 1 x` and `radialUnitNormal x`;
     (ii) at the landing point `y = x + v`, `1 < ‖y‖` and `0 < radialShellScore 1 y`, and the
          radial velocity `y` at the landing point carries exact excess penalty `(‖y‖ - 1)² ‖y‖² > 0`
          (explicitly a radial penalty at the landing point, NOT warp of the tangent step itself);
     (iii) retracting via `y_ret = shellProj 1 y` zeroes `radialShellScore 1 y_ret` and
           `radialShellGrad 1 y_ret`;
     (iv) for EVERY unit target `b` (`‖b‖ = 1`), retraction strictly reduces squared distance
          relative to the unretracted ambient point `y` by at least `(‖y‖ - 1)² > 0`:
          `(‖y‖ - 1)² ≤ ‖y - b‖² - ‖y_ret - b‖²`.
   - `loheRHS_eq_zero_iff_mem_span` & `loheRHS_radial_warp_and_retraction` (**spine-rooted**,
     `root := .rooted`): characterizes `loheRHS z g = 0 ↔ g ∈ ℝ ∙ z` for unit `z : ℍ` (with
     concrete witness `z = 1, g = ⟨0, 1, 0, 0⟩`), and instantiates the exact shell-warp and
     retraction accounting on spine-rooted `Foundation.Rung0.loheRHS`.

HARD BOUNDARY (do not round up):
- Formalizes a pointwise positive-semidefinite symmetric bilinear pullback form and finite
  discrete polyline energies — NOT a smooth Riemannian metric tensor on a manifold with global
  continuous geodesics.
- Explicitly proves that the squared-distance score `½(‖x‖ - r)²` is **first-order blind at the
  shell** (zero gradient on-shell, even radially); non-vanishing on-shell normal penalization
  requires `signedShellDist` / `radialUnitNormal`.
- The distance reduction `(‖y‖ - 1)² ≤ ‖y - b‖² - ‖shellProj 1 y - b‖²` compares the retracted
  point against the *unretracted ambient point `y`*, NOT against the previous iterate `x` (it is
  not a dynamical contraction or convergence theorem).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.NormalizedResidualRetraction
import Foundation.Rung0_Substrate.PlatonicProcrustes
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry
import Foundation.Rung0_Substrate.PlatonicOscillatorBridge

namespace Foundation.Rung0.GramWarped

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.PlatonicProcrustes
open Foundation.Rung0.PlatonicSubspace
open Foundation.Rung0.PlatonicOscillatorBridge
open scoped BigOperators RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ## 1. GRAM Warped Pullback Bilinear Form, Positive-Definiteness & Seminorm -/

section CoreMetric

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The GRAM warped pullback bilinear form:
  `gramWarpedInner J gradS u v = ⟪J u, J v⟫ + ⟪gradS, u⟫ · ⟪gradS, v⟫`. -/
noncomputable def gramWarpedInner (J : E →L[ℝ] F) (gradS : E) (u v : E) : ℝ :=
  inner ℝ (J u) (J v) + inner ℝ gradS u * inner ℝ gradS v

/-- The GRAM warped pullback quadratic form:
  `gramWarpedForm J gradS v = ‖J v‖² + ⟪gradS, v⟫²`. -/
noncomputable def gramWarpedForm (J : E →L[ℝ] F) (gradS : E) (v : E) : ℝ :=
  ‖J v‖ ^ 2 + (inner ℝ gradS v) ^ 2

/-- The diagonal of `gramWarpedInner` is `gramWarpedForm`. -/
theorem gramWarpedInner_self_eq_form (J : E →L[ℝ] F) (gradS v : E) :
    gramWarpedInner J gradS v v = gramWarpedForm J gradS v := by
  unfold gramWarpedInner gramWarpedForm
  rw [real_inner_self_eq_norm_sq]
  ring

/-- Symmetry of the GRAM warped inner product. -/
theorem gramWarpedInner_symm (J : E →L[ℝ] F) (gradS u v : E) :
    gramWarpedInner J gradS u v = gramWarpedInner J gradS v u := by
  unfold gramWarpedInner
  rw [real_inner_comm (J u) (J v), mul_comm]

/-- Left additivity of the GRAM warped inner product. -/
theorem gramWarpedInner_add_left (J : E →L[ℝ] F) (gradS u₁ u₂ v : E) :
    gramWarpedInner J gradS (u₁ + u₂) v =
      gramWarpedInner J gradS u₁ v + gramWarpedInner J gradS u₂ v := by
  unfold gramWarpedInner
  rw [map_add, inner_add_left, inner_add_right]
  ring

/-- Right additivity of the GRAM warped inner product. -/
theorem gramWarpedInner_add_right (J : E →L[ℝ] F) (gradS u v₁ v₂ : E) :
    gramWarpedInner J gradS u (v₁ + v₂) =
      gramWarpedInner J gradS u v₁ + gramWarpedInner J gradS u v₂ := by
  rw [gramWarpedInner_symm, gramWarpedInner_add_left,
      gramWarpedInner_symm J gradS v₁ u, gramWarpedInner_symm J gradS v₂ u]

/-- Left scalar linearity of the GRAM warped inner product. -/
theorem gramWarpedInner_smul_left (J : E →L[ℝ] F) (gradS : E) (c : ℝ) (u v : E) :
    gramWarpedInner J gradS (c • u) v = c * gramWarpedInner J gradS u v := by
  unfold gramWarpedInner
  rw [map_smul, real_inner_smul_left, real_inner_smul_right]
  ring

/-- Right scalar linearity of the GRAM warped inner product. -/
theorem gramWarpedInner_smul_right (J : E →L[ℝ] F) (gradS : E) (c : ℝ) (u v : E) :
    gramWarpedInner J gradS u (c • v) = c * gramWarpedInner J gradS u v := by
  rw [gramWarpedInner_symm, gramWarpedInner_smul_left, gramWarpedInner_symm]

/-- Bilinear expansion of `gramWarpedForm` on `u + t • v`. -/
theorem gramWarpedForm_add_smul (J : E →L[ℝ] F) (gradS u v : E) (t : ℝ) :
    gramWarpedForm J gradS (u + t • v) =
      gramWarpedForm J gradS u + 2 * t * gramWarpedInner J gradS u v +
        t ^ 2 * gramWarpedForm J gradS v := by
  unfold gramWarpedForm gramWarpedInner
  rw [map_add, map_smul, norm_add_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs,
      real_inner_smul_right, inner_add_right, real_inner_smul_right]
  ring

/-- Non-negativity of the GRAM warped quadratic form. -/
theorem gramWarpedForm_nonneg (J : E →L[ℝ] F) (gradS v : E) :
    0 ≤ gramWarpedForm J gradS v := by
  unfold gramWarpedForm
  positivity

/-- Quadratic homogeneity of `gramWarpedForm` in `v`: `q(c • v) = c² q(v)`. -/
theorem gramWarpedForm_smul (J : E →L[ℝ] F) (gradS : E) (c : ℝ) (v : E) :
    gramWarpedForm J gradS (c • v) = c ^ 2 * gramWarpedForm J gradS v := by
  unfold gramWarpedForm
  rw [map_smul, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs, real_inner_smul_right]
  ring

/-- Absolute homogeneity of the warped seminorm `√(gramWarpedForm J gradS (c • v)) = |c| √(gramWarpedForm J gradS v)`. -/
theorem gramWarpedForm_sqrt_smul (J : E →L[ℝ] F) (gradS : E) (c : ℝ) (v : E) :
    Real.sqrt (gramWarpedForm J gradS (c • v)) =
      |c| * Real.sqrt (gramWarpedForm J gradS v) := by
  rw [gramWarpedForm_smul, Real.sqrt_mul (sq_nonneg c), Real.sqrt_sq_eq_abs]

/-- Scaling the warp gradient `gradS ↦ c • gradS` scales the warp penalty by `c²`. -/
theorem gramWarpedForm_smul_gradS (J : E →L[ℝ] F) (gradS v : E) (c : ℝ) :
    gramWarpedForm J (c • gradS) v = ‖J v‖ ^ 2 + c ^ 2 * (inner ℝ gradS v) ^ 2 := by
  unfold gramWarpedForm
  rw [real_inner_smul_left]
  ring

/-- Positive-definiteness criterion: `gramWarpedForm J gradS v > 0` iff `J v ≠ 0 ∨ ⟪gradS, v⟫ ≠ 0`. -/
theorem gramWarpedForm_pos_iff (J : E →L[ℝ] F) (gradS v : E) :
    0 < gramWarpedForm J gradS v ↔ J v ≠ 0 ∨ inner ℝ gradS v ≠ 0 := by
  unfold gramWarpedForm
  constructor
  · intro hpos
    by_contra h
    push Not at h
    rw [h.1, h.2] at hpos
    simp at hpos
  · rintro (hJ | hS)
    · have h1 : 0 < ‖J v‖ ^ 2 := sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hJ)
      linarith [sq_nonneg (inner ℝ gradS v)]
    · have h2 : 0 < (inner ℝ gradS v) ^ 2 := sq_pos_of_ne_zero hS
      linarith [sq_nonneg ‖J v‖]

/-- **Positive-Definiteness under Trivial Joint Kernel `ker J ∩ (gradS)⊥ = {0}`:**
whenever no nonzero vector lies in both `ker J` and `(gradS)⊥`, `gramWarpedForm J gradS` is
strictly positive-definite on all nonzero `v`. -/
theorem gramWarpedForm_pos_of_ker_inter_orth (J : E →L[ℝ] F) (gradS : E)
    (hker : ∀ v : E, J v = 0 → inner ℝ gradS v = 0 → v = 0) {v : E} (hv : v ≠ 0) :
    0 < gramWarpedForm J gradS v := by
  rw [gramWarpedForm_pos_iff]
  by_contra h
  push Not at h
  exact hv (hker v h.1 h.2)

/-- Special case: if `J` is injective, `gramWarpedForm J gradS` is strictly positive-definite. -/
theorem gramWarpedForm_pos_of_injective (J : E →L[ℝ] F) (gradS : E)
    (hJ : Function.Injective J) {v : E} (hv : v ≠ 0) :
    0 < gramWarpedForm J gradS v :=
  gramWarpedForm_pos_of_ker_inter_orth J gradS
    (fun v hJv _ => hJ (by simpa using hJv)) hv

/-- **Cauchy–Schwarz Inequality for the GRAM Warped Pullback Bilinear Form:**
  `(gramWarpedInner J gradS u v)² ≤ gramWarpedForm J gradS u · gramWarpedForm J gradS v`. -/
theorem gramWarpedInner_cauchy_schwarz (J : E →L[ℝ] F) (gradS u v : E) :
    (gramWarpedInner J gradS u v) ^ 2 ≤
      gramWarpedForm J gradS u * gramWarpedForm J gradS v := by
  set a := gramWarpedForm J gradS v
  set b := gramWarpedInner J gradS u v
  set c := gramWarpedForm J gradS u
  have ha : 0 ≤ a := gramWarpedForm_nonneg J gradS v
  by_cases ha0 : a = 0
  · have hquad : ∀ t : ℝ, 0 ≤ c + 2 * t * b := by
      intro t
      have h := gramWarpedForm_nonneg J gradS (u + t • v)
      rw [gramWarpedForm_add_smul] at h
      change 0 ≤ c + 2 * t * b + t ^ 2 * a at h
      rw [ha0] at h
      linarith
    have hb0 : b = 0 := by
      by_contra hne
      have h := hquad (-(c + 1) / (2 * b))
      have hcancel : 2 * (-(c + 1) / (2 * b)) * b = -(c + 1) := by
        field_simp [hne]
      rw [hcancel] at h
      linarith
    rw [hb0, ha0]
    norm_num
  · have hapos : 0 < a := lt_of_le_of_ne ha (Ne.symm ha0)
    have h := gramWarpedForm_nonneg J gradS (u + (-b / a) • v)
    rw [gramWarpedForm_add_smul] at h
    change 0 ≤ c + 2 * (-b / a) * b + (-b / a) ^ 2 * a at h
    have hsimp : c + 2 * (-b / a) * b + (-b / a) ^ 2 * a = (c * a - b ^ 2) / a := by
      field_simp [ha0]
      ring
    rw [hsimp] at h
    have hnum : 0 ≤ c * a - b ^ 2 := by
      have hm := mul_nonneg h hapos.le
      rwa [div_mul_cancel₀ _ ha0] at hm
    linarith

/-- **Minkowski Triangle Inequality for the GRAM Warped Pullback Seminorm:**
  `√(gramWarpedForm J gradS (u + v)) ≤ √(gramWarpedForm J gradS u) + √(gramWarpedForm J gradS v)`. -/
theorem gramWarpedForm_sqrt_triangle (J : E →L[ℝ] F) (gradS u v : E) :
    Real.sqrt (gramWarpedForm J gradS (u + v)) ≤
      Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v) := by
  have hu := gramWarpedForm_nonneg J gradS u
  have hv := gramWarpedForm_nonneg J gradS v
  have hcs := gramWarpedInner_cauchy_schwarz J gradS u v
  have hsq_le : gramWarpedInner J gradS u v ≤
      Real.sqrt (gramWarpedForm J gradS u) * Real.sqrt (gramWarpedForm J gradS v) := by
    have hprod : (Real.sqrt (gramWarpedForm J gradS u) * Real.sqrt (gramWarpedForm J gradS v)) ^ 2
        = gramWarpedForm J gradS u * gramWarpedForm J gradS v := by
      rw [mul_pow, Real.sq_sqrt hu, Real.sq_sqrt hv]
    have hnn : 0 ≤ Real.sqrt (gramWarpedForm J gradS u) * Real.sqrt (gramWarpedForm J gradS v) :=
      mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
    nlinarith
  have hexp : gramWarpedForm J gradS (u + v) =
      gramWarpedForm J gradS u + 2 * gramWarpedInner J gradS u v + gramWarpedForm J gradS v := by
    have h := gramWarpedForm_add_smul J gradS u v 1
    simpa using h
  have hsq_rhs : (Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v)) ^ 2 =
      gramWarpedForm J gradS u +
        2 * (Real.sqrt (gramWarpedForm J gradS u) * Real.sqrt (gramWarpedForm J gradS v)) +
        gramWarpedForm J gradS v := by
    ring_nf
    rw [Real.sq_sqrt hu, Real.sq_sqrt hv]
  have hle_sq : gramWarpedForm J gradS (u + v) ≤
      (Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v)) ^ 2 := by
    linarith
  have hnn_rhs : 0 ≤ Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v) :=
    add_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
  calc Real.sqrt (gramWarpedForm J gradS (u + v))
      ≤ Real.sqrt ((Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v)) ^ 2) :=
        Real.sqrt_le_sqrt hle_sq
    _ = Real.sqrt (gramWarpedForm J gradS u) + Real.sqrt (gramWarpedForm J gradS v) :=
        Real.sqrt_sq hnn_rhs

/-- Explicit Mathlib `Seminorm ℝ E` induced by `√(gramWarpedForm J gradS v)`. -/
noncomputable def gramWarpedSeminorm (J : E →L[ℝ] F) (gradS : E) : Seminorm ℝ E where
  toFun v := Real.sqrt (gramWarpedForm J gradS v)
  map_zero' := by simp [gramWarpedForm]
  add_le' u v := gramWarpedForm_sqrt_triangle J gradS u v
  neg' v := by
    have h := gramWarpedForm_sqrt_smul J gradS (-1) v
    simpa using h
  smul' c v := by
    rw [Real.norm_eq_abs]
    exact gramWarpedForm_sqrt_smul J gradS c v

end CoreMetric

/-! ## 2. Off-Manifold Stretch, Pullback Comparison & Fixed-Endpoint Orthogonal Competitor Law -/

section OffManifoldComparison

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- The GRAM warped form always dominates the pure pullback form `‖J v‖²`. -/
theorem pullback_le_gramWarpedForm (J : E →L[ℝ] F) (gradS v : E) :
    ‖J v‖ ^ 2 ≤ gramWarpedForm J gradS v := by
  unfold gramWarpedForm
  linarith [sq_nonneg (inner ℝ gradS v)]

/-- Equality `gramWarpedForm J gradS v = ‖J v‖²` holds iff `⟪gradS, v⟫ = 0`. -/
theorem gramWarpedForm_eq_pullback_iff (J : E →L[ℝ] F) (gradS v : E) :
    gramWarpedForm J gradS v = ‖J v‖ ^ 2 ↔ inner ℝ gradS v = 0 := by
  unfold gramWarpedForm
  constructor
  · intro h
    have hsq : (inner ℝ gradS v) ^ 2 = 0 := by linarith
    exact sq_eq_zero_iff.mp hsq
  · intro h
    rw [h]
    ring

/-- **Strict Off-Manifold Stretch:**
`‖J v‖² < gramWarpedForm J gradS v` IF AND ONLY IF `⟪gradS, v⟫ ≠ 0`. -/
theorem gramWarpedForm_strict_gt_offManifold (J : E →L[ℝ] F) (gradS v : E) :
    ‖J v‖ ^ 2 < gramWarpedForm J gradS v ↔ inner ℝ gradS v ≠ 0 := by
  unfold gramWarpedForm
  constructor
  · intro h hzero
    rw [hzero] at h
    linarith
  · intro hne
    have hpos : 0 < (inner ℝ gradS v) ^ 2 := sq_pos_of_ne_zero hne
    linarith

/-- Discrete pullback polyline energy (left-endpoint quadrature, unnormalized by `1/Δt`). -/
noncomputable def pullbackPathEnergy {n : ℕ} (J : E → (E →L[ℝ] F)) (γ : Fin (n + 1) → E) : ℝ :=
  ∑ k : Fin n, ‖J (γ k.castSucc) (γ k.succ - γ k.castSucc)‖ ^ 2

/-- Discrete GRAM warped polyline energy (left-endpoint quadrature, unnormalized by `1/Δt`). -/
noncomputable def warpedPathEnergy {n : ℕ}
    (J : E → (E →L[ℝ] F)) (gradS : E → E) (γ : Fin (n + 1) → E) : ℝ :=
  ∑ k : Fin n, gramWarpedForm (J (γ k.castSucc)) (gradS (γ k.castSucc)) (γ k.succ - γ k.castSucc)

/-- Warped polyline energy always dominates pure pullback polyline energy on the same path. -/
theorem pullbackPathEnergy_le_warpedPathEnergy {n : ℕ}
    (J : E → (E →L[ℝ] F)) (gradS : E → E) (γ : Fin (n + 1) → E) :
    pullbackPathEnergy J γ ≤ warpedPathEnergy J gradS γ :=
  Finset.sum_le_sum fun k _ =>
    pullback_le_gramWarpedForm (J (γ k.castSucc)) (gradS (γ k.castSucc)) (γ k.succ - γ k.castSucc)

/-- **Same-Path Pullback vs. Warped Energy Strict Inequality:**
If any step `k₀` has `⟪gradS (γ k₀), γ(k₀+1) - γ(k₀)⟫ ≠ 0`, then `pullbackPathEnergy < warpedPathEnergy`
on that same polyline. (Note: this compares two energy functionals on one path, not two competing paths.) -/
theorem warpedPathEnergy_gt_pullback_of_offManifold_step {n : ℕ}
    (J : E → (E →L[ℝ] F)) (gradS : E → E) (γ : Fin (n + 1) → E)
    {k₀ : Fin n} (hoff : inner ℝ (gradS (γ k₀.castSucc)) (γ k₀.succ - γ k₀.castSucc) ≠ 0) :
    pullbackPathEnergy J γ < warpedPathEnergy J gradS γ := by
  unfold pullbackPathEnergy warpedPathEnergy
  refine Finset.sum_lt_sum (fun k _ =>
      pullback_le_gramWarpedForm (J (γ k.castSucc)) (gradS (γ k.castSucc)) (γ k.succ - γ k.castSucc))
    ⟨k₀, Finset.mem_univ k₀, (gramWarpedForm_strict_gt_offManifold _ _ _).mpr hoff⟩

/-- **Vertex-to-Step Escape Lemma:** If a discrete path starts in `B` (`γ 0 ∈ B`) and visits any
vertex outside `B` (`∃ k, γ k ∉ B`), then at least one step leaves `B`
(`∃ k₀ : Fin n, γ k₀.succ - γ k₀.castSucc ∉ B`). -/
theorem exists_step_not_mem_of_vertex_not_mem {n : ℕ}
    (B : Submodule ℝ E) (γ : Fin (n + 1) → E)
    (hstart : γ 0 ∈ B) (hout : ∃ k : Fin (n + 1), γ k ∉ B) :
    ∃ k₀ : Fin n, γ k₀.succ - γ k₀.castSucc ∉ B := by
  by_contra h
  push Not at h
  have hall : ∀ m : ℕ, (hm : m < n + 1) → γ ⟨m, hm⟩ ∈ B := by
    intro m
    induction m with
    | zero => intro _; exact hstart
    | succ m ih =>
      intro hm
      have hm_lt : m < n := Nat.lt_of_succ_lt_succ hm
      have hprev : γ ⟨m, Nat.lt_succ_of_lt hm_lt⟩ ∈ B := ih (Nat.lt_succ_of_lt hm_lt)
      have hstep : γ (⟨m, hm_lt⟩ : Fin n).succ - γ (⟨m, hm_lt⟩ : Fin n).castSucc ∈ B :=
        h ⟨m, hm_lt⟩
      have hadd := B.add_mem hstep hprev
      have heq : (γ (⟨m, hm_lt⟩ : Fin n).succ - γ (⟨m, hm_lt⟩ : Fin n).castSucc) +
          γ ⟨m, Nat.lt_succ_of_lt hm_lt⟩ = γ ⟨m + 1, hm⟩ := by
        change (γ ⟨m + 1, hm⟩ - γ ⟨m, Nat.lt_succ_of_lt hm_lt⟩) +
          γ ⟨m, Nat.lt_succ_of_lt hm_lt⟩ = γ ⟨m + 1, hm⟩
        abel
      rwa [heq] at hadd
  obtain ⟨⟨m, hm⟩, hk⟩ := hout
  exact hk (hall m hm)

/-- **Fixed-Endpoint Projection Reduces (Warped) Polyline Energy (Subspace `B`, Normal `u ∈ Bᗮ`):**
Let `B : Submodule ℝ E` admit orthogonal projection (`[B.HasOrthogonalProjection]`), let `u ∈ Bᗮ`
be a constant normal warp vector, and let `γ : Fin (n + 1) → E` be ANY discrete path whose
endpoints lie in `B` (`γ 0 ∈ B`, `γ (Fin.last n) ∈ B`).
Then the orthogonally projected competitor path `γ_B k := B.starProjection (γ k)`:
1. Has the exact same endpoints as `γ` (`γ_B 0 = γ 0` and `γ_B (Fin.last n) = γ (Fin.last n)`)
   and lies entirely in `B` (`∀ k, γ_B k ∈ B`);
2. Satisfies the exact quantitative energy-drop identity
   `warpedPathEnergy id u γ - warpedPathEnergy id u γ_B = ∑ k, (‖d_k - B.starProjection d_k‖² + ⟪u, d_k⟫²) ≥ 0`;
3. Achieves strictly lower energy whenever any step leaves `B` (`∃ k₀, γ k₀.succ - γ k₀.castSucc ∉ B`),
   and hence (by `exists_step_not_mem_of_vertex_not_mem`) whenever any vertex leaves `B` or has
   `⟪u, γ k⟫ ≠ 0`.
*Disclosure:* strictness already holds at `u = 0` from the Euclidean Pythagorean split `‖d_k⊥‖² > 0`;
the warp `u ∈ Bᗮ` adds the further non-negative per-step penalty `⟪u, d_k⟫²`. -/
theorem projected_path_strictly_beats_offSubspace_excursion {n : ℕ}
    (B : Submodule ℝ E) [B.HasOrthogonalProjection]
    (u : E) (hu : u ∈ Bᗮ) (γ : Fin (n + 1) → E)
    (hstart : γ 0 ∈ B) (hend : γ (Fin.last n) ∈ B) :
    let γ_B : Fin (n + 1) → E := fun k => B.starProjection (γ k)
    (γ_B 0 = γ 0 ∧ γ_B (Fin.last n) = γ (Fin.last n) ∧ ∀ k, γ_B k ∈ B) ∧
    (warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ -
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B =
      ∑ k : Fin n,
        (‖(γ k.succ - γ k.castSucc) - B.starProjection (γ k.succ - γ k.castSucc)‖ ^ 2 +
          (inner ℝ u (γ k.succ - γ k.castSucc)) ^ 2)) ∧
    warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B ≤
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ ∧
    ((∃ k₀ : Fin n, γ k₀.succ - γ k₀.castSucc ∉ B) →
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B <
        warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ) ∧
    ((∃ k : Fin (n + 1), γ k ∉ B) →
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B <
        warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ) := by
  intro γ_B
  have hmem : ∀ k, γ_B k ∈ B := fun k => by
    dsimp only [γ_B]; rw [Submodule.starProjection_apply]; exact (B.orthogonalProjection (γ k)).2
  have hfix : ∀ x ∈ B, B.starProjection x = x := fun x hx =>
    Submodule.starProjection_eq_self_iff.mpr hx
  have hstep_split : ∀ k : Fin n,
      let d := γ k.succ - γ k.castSucc
      let d_B := γ_B k.succ - γ_B k.castSucc
      let d_perp := d - d_B
      d_B = B.starProjection d ∧
      d_B ∈ B ∧ d_perp ∈ Bᗮ ∧
      gramWarpedForm (ContinuousLinearMap.id ℝ E) u d_B = ‖d_B‖ ^ 2 ∧
      gramWarpedForm (ContinuousLinearMap.id ℝ E) u d =
        ‖d_B‖ ^ 2 + ‖d_perp‖ ^ 2 + (inner ℝ u d) ^ 2 := by
    intro k d d_B d_perp
    have hdB_eq : d_B = B.starProjection d := by
      dsimp only [d_B, γ_B, d]; rw [map_sub]
    have hdB_mem : d_B ∈ B := by
      rw [hdB_eq, Submodule.starProjection_apply]; exact (B.orthogonalProjection d).2
    have hdperp_mem : d_perp ∈ Bᗮ := by
      dsimp only [d_perp]; rw [hdB_eq]; exact Submodule.sub_starProjection_mem_orthogonal d
    have horth_u : inner ℝ u d_B = 0 := by
      rw [real_inner_comm]; exact Submodule.inner_right_of_mem_orthogonal hdB_mem hu
    have horth_d : inner ℝ d_B d_perp = 0 :=
      Submodule.inner_right_of_mem_orthogonal hdB_mem hdperp_mem
    have hpyth : ‖d‖ ^ 2 = ‖d_B‖ ^ 2 + ‖d_perp‖ ^ 2 := by
      have heq : d = d_B + d_perp := by dsimp only [d_perp]; abel
      conv_lhs => rw [heq]
      rw [norm_add_sq_real, horth_d]; ring
    refine ⟨hdB_eq, hdB_mem, hdperp_mem, ?_, ?_⟩
    · unfold gramWarpedForm; simp [horth_u]
    · unfold gramWarpedForm; simp [hpyth]
  have hdiff_eq :
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ -
        warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B =
      ∑ k : Fin n,
        (‖(γ k.succ - γ k.castSucc) - B.starProjection (γ k.succ - γ k.castSucc)‖ ^ 2 +
          (inner ℝ u (γ k.succ - γ k.castSucc)) ^ 2) := by
    unfold warpedPathEnergy
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun k _ => ?_
    obtain ⟨hdB_eq, _, _, h1, h2⟩ := hstep_split k
    rw [h1, h2, ← hdB_eq]
    ring
  have hle_term : ∀ k : Fin n,
      gramWarpedForm (ContinuousLinearMap.id ℝ E) u (γ_B k.succ - γ_B k.castSucc) ≤
        gramWarpedForm (ContinuousLinearMap.id ℝ E) u (γ k.succ - γ k.castSucc) := by
    intro k
    obtain ⟨_, _, _, h1, h2⟩ := hstep_split k
    rw [h1, h2]
    linarith [sq_nonneg ‖(γ k.succ - γ k.castSucc) - (γ_B k.succ - γ_B k.castSucc)‖,
              sq_nonneg (inner ℝ u (γ k.succ - γ k.castSucc))]
  have hstrict_step : (∃ k₀ : Fin n, γ k₀.succ - γ k₀.castSucc ∉ B) →
      warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ_B <
        warpedPathEnergy (fun _ => ContinuousLinearMap.id ℝ E) (fun _ => u) γ := by
    rintro ⟨k₀, hk₀⟩
    unfold warpedPathEnergy
    refine Finset.sum_lt_sum (fun k _ => hle_term k) ⟨k₀, Finset.mem_univ k₀, ?_⟩
    obtain ⟨_, hdB_mem, _, h1, h2⟩ := hstep_split k₀
    rw [h1, h2]
    have hne : (γ k₀.succ - γ k₀.castSucc) - (γ_B k₀.succ - γ_B k₀.castSucc) ≠ 0 := by
      intro h0
      have heq : γ k₀.succ - γ k₀.castSucc = γ_B k₀.succ - γ_B k₀.castSucc := sub_eq_zero.mp h0
      exact hk₀ (heq ▸ hdB_mem)
    have hpos : 0 < ‖(γ k₀.succ - γ k₀.castSucc) - (γ_B k₀.succ - γ_B k₀.castSucc)‖ ^ 2 :=
      sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hne)
    linarith [sq_nonneg (inner ℝ u (γ k₀.succ - γ k₀.castSucc))]
  refine ⟨⟨hfix _ hstart, hfix _ hend, hmem⟩, hdiff_eq,
    Finset.sum_le_sum fun k _ => hle_term k, hstrict_step,
    fun hout => hstrict_step (exists_step_not_mem_of_vertex_not_mem B γ hstart hout)⟩

end OffManifoldComparison

/-! ## 3. Linear-Isometry Frame Invariance, Domain Equivariance & PlatonicProcrustes Bridge -/

section FrameInvariance

variable {E F F' E' : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]
  [NormedAddCommGroup F'] [InnerProductSpace ℝ F']
  [NormedAddCommGroup E'] [InnerProductSpace ℝ E']

/-- **Target Linear-Isometry Invariance (Bilinear Form, No Surjectivity Needed):**
Composing `J : E →L[ℝ] F` with ANY linear isometry `R : F →ₗᵢ[ℝ] F'` leaves `gramWarpedInner`
unchanged. -/
theorem gramWarpedInner_linearIsometry
    (R : F →ₗᵢ[ℝ] F') (J : E →L[ℝ] F) (gradS u v : E) :
    gramWarpedInner (R.toContinuousLinearMap.comp J) gradS u v =
      gramWarpedInner J gradS u v := by
  unfold gramWarpedInner
  change inner ℝ (R (J u)) (R (J v)) + inner ℝ gradS u * inner ℝ gradS v =
    inner ℝ (J u) (J v) + inner ℝ gradS u * inner ℝ gradS v
  rw [R.inner_map_map]

/-- **Target Linear-Isometry Invariance (Quadratic Form, No Surjectivity Needed):**
Composing `J` with ANY linear isometry `R : F →ₗᵢ[ℝ] F'` leaves `gramWarpedForm` unchanged. -/
theorem gramWarpedForm_linearIsometry
    (R : F →ₗᵢ[ℝ] F') (J : E →L[ℝ] F) (gradS v : E) :
    gramWarpedForm (R.toContinuousLinearMap.comp J) gradS v =
      gramWarpedForm J gradS v := by
  rw [← gramWarpedInner_self_eq_form, ← gramWarpedInner_self_eq_form]
  exact gramWarpedInner_linearIsometry R J gradS v v

/-- Specialization to linear isometry equivalences `R : F ≃ₗᵢ[ℝ] F'`. -/
theorem gramWarpedForm_linearIsometryEquiv
    (R : F ≃ₗᵢ[ℝ] F') (J : E →L[ℝ] F) (gradS v : E) :
    gramWarpedForm (R.toContinuousLinearEquiv.toContinuousLinearMap.comp J) gradS v =
      gramWarpedForm J gradS v :=
  gramWarpedForm_linearIsometry R.toLinearIsometry J gradS v

/-- **Domain Isometry Equivariance (Bilinear Form):**
Rotating the domain by `Q : E ≃ₗᵢ[ℝ] E'` while transporting `J ↦ J ∘ Q⁻¹` and `gradS ↦ Q gradS`
preserves `gramWarpedInner` identically. -/
theorem gramWarpedInner_domain_isometry
    (Q : E ≃ₗᵢ[ℝ] E') (J : E →L[ℝ] F) (gradS u v : E) :
    gramWarpedInner (J.comp Q.symm.toContinuousLinearEquiv.toContinuousLinearMap) (Q gradS) (Q u) (Q v) =
      gramWarpedInner J gradS u v := by
  unfold gramWarpedInner
  change inner ℝ (J (Q.symm (Q u))) (J (Q.symm (Q v))) + inner ℝ (Q gradS) (Q u) * inner ℝ (Q gradS) (Q v) =
    inner ℝ (J u) (J v) + inner ℝ gradS u * inner ℝ gradS v
  rw [Q.symm_apply_apply, Q.symm_apply_apply, Q.inner_map_map, Q.inner_map_map]

/-- **Domain Isometry Equivariance (Quadratic Form).** -/
theorem gramWarpedForm_domain_isometry
    (Q : E ≃ₗᵢ[ℝ] E') (J : E →L[ℝ] F) (gradS v : E) :
    gramWarpedForm (J.comp Q.symm.toContinuousLinearEquiv.toContinuousLinearMap) (Q gradS) (Q v) =
      gramWarpedForm J gradS v := by
  rw [← gramWarpedInner_self_eq_form, ← gramWarpedInner_self_eq_form]
  exact gramWarpedInner_domain_isometry Q J gradS v v

/-- **PlatonicProcrustes Gram-Rigidity Bridge:**
If two target representation clouds `a : ι → F` and `b : ι → F'` share identical pairwise Gram
matrices (`∀ i j, ⟪a i, a j⟫ = ⟪b i, b j⟫`), then there exists a **unique** linear isometry
equivalence `R : span(range a) ≃ₗᵢ[ℝ] span(range b)` mapping `a i ↦ b i`
(`platonic_rotation_exists_on_span` + `platonic_rotation_unique_on_span`), and post-composing
any continuous linear map `J : E →L[ℝ] span(range a)` with `R` leaves `gramWarpedInner` and
`gramWarpedForm` identical for every warp gradient `gradS : E`. -/
theorem gramWarpedForm_invariant_of_equal_gram
    {ι : Type*} (a : ι → F) (b : ι → F')
    (hgram : ∀ i j, inner ℝ (a i) (a j) = inner ℝ (b i) (b j)) :
    ∃! R : Submodule.span ℝ (Set.range a) ≃ₗᵢ[ℝ] Submodule.span ℝ (Set.range b),
      (∀ i, (R ⟨a i, Submodule.subset_span ⟨i, rfl⟩⟩).1 = b i) ∧
      (∀ (J : E →L[ℝ] Submodule.span ℝ (Set.range a)) (gradS u v : E),
        gramWarpedInner (R.toContinuousLinearEquiv.toContinuousLinearMap.comp J) gradS u v =
          gramWarpedInner J gradS u v ∧
        gramWarpedForm (R.toContinuousLinearEquiv.toContinuousLinearMap.comp J) gradS v =
          gramWarpedForm J gradS v) := by
  obtain ⟨R, hR⟩ := platonic_rotation_exists_on_span a b hgram
  refine ⟨R, ⟨hR, fun J gradS u v =>
    ⟨gramWarpedInner_linearIsometry R.toLinearIsometry J gradS u v,
     gramWarpedForm_linearIsometry R.toLinearIsometry J gradS v⟩⟩, ?_⟩
  rintro R' ⟨hR', _⟩
  exact platonic_rotation_unique_on_span a b R' R hR' hR

end FrameInvariance

/-! ## 4. Signed-Distance & Squared-Distance Radial Shell Scores, Exact Gradients & Retraction -/

section RadialShellBridge

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Unit radial normal vector `x / ‖x‖` (exact Fréchet gradient of `‖x‖ - r` away from `0`). -/
noncomputable def radialUnitNormal (x : E) : E := ‖x‖⁻¹ • x

/-- `radialUnitNormal x` has unit norm for every nonzero `x` (including on any shell `‖x‖ = r > 0`). -/
theorem norm_radialUnitNormal {x : E} (hx : x ≠ 0) : ‖radialUnitNormal x‖ = 1 := by
  unfold radialUnitNormal
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  rw [norm_smul, Real.norm_eq_abs, abs_of_pos (inv_pos.mpr hnx), inv_mul_cancel₀ hnx.ne']

/-- Signed radial distance to the `r`-shell: `d_r(x) = ‖x‖ - r`.
Unlike `½(‖x‖ - r)²`, its gradient `radialUnitNormal x` has unit norm everywhere away from `0`
(`norm_radialUnitNormal`), including on the shell `‖x‖ = r`. -/
noncomputable def signedShellDist (r : ℝ) (x : E) : ℝ := ‖x‖ - r

/-- Squared radial off-shell score `s_r(x) = (1/2) (‖x‖ - r)²`. -/
noncomputable def radialShellScore (r : ℝ) (x : E) : ℝ :=
  (1 / 2 : ℝ) * (‖x‖ - r) ^ 2

/-- Radial squared-score gradient `∇s_r(x) = (‖x‖ - r) • radialUnitNormal x`.
Note: vanishes identically on the shell `‖x‖ = r` (first-order blind at the manifold) and takes
the junk value `0` at `x = 0`. -/
noncomputable def radialShellGrad (r : ℝ) (x : E) : E :=
  (‖x‖ - r) • radialUnitNormal x

/-- Exact Fréchet derivative of `y ↦ ‖y‖` at any nonzero `x`: `D‖·‖(x) = innerSL ℝ (radialUnitNormal x)`. -/
theorem hasFDerivAt_norm_real {x : E} (hx : x ≠ 0) :
    HasFDerivAt (fun y : E => ‖y‖) (innerSL ℝ (radialUnitNormal x)) x := by
  have hnx : 0 < ‖x‖ := norm_pos_iff.mpr hx
  have hsq : HasFDerivAt (fun y : E => ‖y‖ ^ 2) (2 • innerSL ℝ x) x :=
    (hasStrictFDerivAt_norm_sq x).hasFDerivAt
  have hsqrt := Real.hasDerivAt_sqrt (pow_pos hnx 2).ne'
  have hcomp := hsqrt.comp_hasFDerivAt x hsq
  have hfun : (Real.sqrt ∘ fun y : E => ‖y‖ ^ 2) = fun y : E => ‖y‖ := by
    funext y
    exact Real.sqrt_sq (norm_nonneg y)
  rw [hfun] at hcomp
  convert hcomp using 1
  ext v
  unfold radialUnitNormal
  simp only [ContinuousLinearMap.smul_apply, innerSL_apply_apply, smul_eq_mul, nsmul_eq_mul,
    Nat.cast_ofNat, real_inner_smul_left, Real.sqrt_sq hnx.le]
  field_simp [hnx.ne']

/-- **Certified Fréchet Gradient of Signed Shell Distance `d_r(x) = ‖x‖ - r`:**
At every nonzero `x : E` (INCLUDING on the shell `‖x‖ = r` for `r > 0`), `radialUnitNormal x` is
the exact Fréchet gradient of `signedShellDist r`. -/
theorem hasFDerivAt_signedShellDist (r : ℝ) {x : E} (hx : x ≠ 0) :
    HasFDerivAt (signedShellDist r) (innerSL ℝ (radialUnitNormal x)) x := by
  unfold signedShellDist
  exact ((hasFDerivAt_norm_real hx).sub (hasFDerivAt_const r x)).congr_fderiv (by simp)

/-- **Non-Vanishing On-Shell Normal Warp (Signed-Distance Score):**
For ANY nonzero `x` (including on the shell `‖x‖ = r`!) and ANY velocity `v`:
- Tangential directions (`⟪x, v⟫ = 0`) experience ZERO warp;
- Any velocity with nonzero radial component (`⟪x, v⟫ ≠ 0`) incurs STRICT warp `(⟪x, v⟫ / ‖x‖)² > 0`! -/
theorem gramWarpedForm_signedShell_strict_iff (J : E →L[ℝ] F) {x : E} (hx : x ≠ 0) (v : E) :
    gramWarpedForm J (radialUnitNormal x) v = ‖J v‖ ^ 2 + (inner ℝ x v / ‖x‖) ^ 2 ∧
    (‖J v‖ ^ 2 < gramWarpedForm J (radialUnitNormal x) v ↔ inner ℝ x v ≠ 0) := by
  have hnx : ‖x‖ ≠ 0 := norm_ne_zero_iff.mpr hx
  have heq : gramWarpedForm J (radialUnitNormal x) v = ‖J v‖ ^ 2 + (inner ℝ x v / ‖x‖) ^ 2 := by
    unfold gramWarpedForm radialUnitNormal
    rw [real_inner_smul_left, inv_mul_eq_div]
  refine ⟨heq, ?_⟩
  rw [gramWarpedForm_strict_gt_offManifold]
  unfold radialUnitNormal
  rw [real_inner_smul_left]
  exact mul_ne_zero_iff.trans ⟨fun h => h.2, fun h => ⟨inv_ne_zero hnx, h⟩⟩

/-- **Certified Fréchet Gradient of the Squared Radial Shell Score `s_r(x) = (1/2)(‖x‖ - r)²`:**
At every nonzero `x : E`, `radialShellGrad r x` is the exact Fréchet gradient of `radialShellScore r`. -/
theorem hasFDerivAt_radialShellScore (r : ℝ) {x : E} (hx : x ≠ 0) :
    HasFDerivAt (radialShellScore r) (innerSL ℝ (radialShellGrad r x)) x := by
  have hsub := hasFDerivAt_signedShellDist r hx
  have hpow : HasDerivAt (fun t : ℝ => (1 / 2 : ℝ) * t ^ 2) (‖x‖ - r) (‖x‖ - r) := by
    have h := (hasDerivAt_pow 2 (‖x‖ - r)).const_mul (1 / 2 : ℝ)
    convert h using 1
    ring
  have hcomp := hpow.comp_hasFDerivAt x hsub
  convert hcomp using 1
  ext v
  unfold radialShellGrad
  simp only [ContinuousLinearMap.smul_apply, innerSL_apply_apply, smul_eq_mul, real_inner_smul_left]

/-- At `x = 0` and `r = 0`, `radialShellScore 0 x = (1/2) ‖x‖²` is differentiable with gradient `0`. -/
theorem hasFDerivAt_radialShellScore_zero_of_r_eq_zero :
    HasFDerivAt (radialShellScore (0 : ℝ)) (0 : E →L[ℝ] ℝ) (0 : E) := by
  have hfun : radialShellScore (0 : ℝ) = fun y : E => (1 / 2 : ℝ) * ‖y‖ ^ 2 := by
    funext y; unfold radialShellScore; ring
  rw [hfun]
  have h := ((hasStrictFDerivAt_norm_sq (0 : E)).hasFDerivAt).const_mul (1 / 2 : ℝ)
  convert h using 1
  ext v
  simp

/-- **Exact Origin Differentiability Dichotomy (`[Nontrivial E]`):**
`radialShellScore r` is Fréchet-differentiable at `0` IF AND ONLY IF `r = 0` (when `r ≠ 0`,
the `-r ‖x‖` cone term makes the squared-shell score non-differentiable at the origin). -/
theorem differentiableAt_radialShellScore_zero_iff [Nontrivial E] (r : ℝ) :
    DifferentiableAt ℝ (radialShellScore r) (0 : E) ↔ r = 0 := by
  constructor
  · intro hdiff
    by_contra hr
    obtain ⟨u, hu⟩ := exists_ne (0 : E)
    have hnu : 0 < ‖u‖ := norm_pos_iff.mpr hu
    have hd_line : DifferentiableAt ℝ (fun t : ℝ => radialShellScore r (t • u)) 0 := by
      have hline : DifferentiableAt ℝ (fun t : ℝ => t • u) 0 := by
        have h : HasDerivAt (fun t : ℝ => t • u) u 0 := by
          simpa using (hasDerivAt_id' (0 : ℝ)).smul_const u
        exact h.differentiableAt
      have h0 : (0 : ℝ) • u = 0 := zero_smul ℝ u
      exact DifferentiableAt.comp (g := radialShellScore r) (f := fun t : ℝ => t • u)
        (0 : ℝ) (h0.symm ▸ hdiff) hline
    have hnorm_line : DifferentiableAt ℝ (fun t : ℝ => |t|) 0 := by
      have hquad : DifferentiableAt ℝ (fun t : ℝ => (1 / 2 : ℝ) * (t ^ 2 * ‖u‖ ^ 2) + (1 / 2 : ℝ) * r ^ 2) 0 := by
        fun_prop
      have hdiff_abs : DifferentiableAt ℝ (fun t : ℝ => (-r * ‖u‖) * |t|) 0 := by
        have hsub := hd_line.fun_sub hquad
        have hfun : (fun t : ℝ => radialShellScore r (t • u) - ((1 / 2 : ℝ) * (t ^ 2 * ‖u‖ ^ 2) + (1 / 2 : ℝ) * r ^ 2)) =
            fun t : ℝ => (-r * ‖u‖) * |t| := by
          funext t
          unfold radialShellScore
          rw [norm_smul, Real.norm_eq_abs]
          have hsq : |t| ^ 2 = t ^ 2 := sq_abs t
          nlinarith
        rwa [hfun] at hsub
      have hcoeff : (-r * ‖u‖) ≠ 0 := mul_ne_zero (neg_ne_zero.mpr hr) hnu.ne'
      have hdiv := hdiff_abs.const_mul ((-r * ‖u‖)⁻¹)
      have hfun2 : (fun t : ℝ => (-r * ‖u‖)⁻¹ * ((-r * ‖u‖) * |t|)) = fun t : ℝ => |t| := by
        funext t; field_simp [hcoeff]
      rwa [hfun2] at hdiv
    exact not_differentiableAt_abs_zero hnorm_line
  · rintro rfl
    exact hasFDerivAt_radialShellScore_zero_of_r_eq_zero.differentiableAt

/-- **First-Order Blindness of Squared-Distance Score on the Shell:**
On the `r`-shell (`‖x‖ = r`, non-vacuous for `r ≥ 0`), BOTH `radialShellScore r x = 0` and
`radialShellGrad r x = 0`, so `gramWarpedForm J (radialShellGrad r x) v = ‖J v‖²` in EVERY
direction (including radial!). -/
theorem radialShellScore_eq_zero_of_norm_eq {r : ℝ} {x : E} (hx : ‖x‖ = r) :
    radialShellScore r x = 0 ∧ radialShellGrad r x = 0 := by
  unfold radialShellScore radialShellGrad
  rw [hx, sub_self]
  simp

/-- On the `r`-shell (`‖x‖ = r`), the squared-score GRAM metric equals `‖J v‖²` in all directions. -/
theorem gramWarpedForm_radialShell_on_shell (J : E →L[ℝ] F) {r : ℝ} {x : E} (v : E)
    (hx : ‖x‖ = r) :
    gramWarpedForm J (radialShellGrad r x) v = ‖J v‖ ^ 2 := by
  rw [(radialShellScore_eq_zero_of_norm_eq hx).2]
  simp [gramWarpedForm]

/-- **Zero Warp for Tangential Motion (Away from the Origin):**
For any nonzero `x` and any direction `v` tangent to the sphere through `x` (`⟪x, v⟫ = 0`),
the squared-score radial warp vanishes identically. -/
theorem gramWarpedForm_radialShell_tangent (J : E →L[ℝ] F) (r : ℝ) {x v : E}
    (_hx : x ≠ 0) (htan : inner ℝ x v = 0) :
    gramWarpedForm J (radialShellGrad r x) v = ‖J v‖ ^ 2 := by
  rw [gramWarpedForm_eq_pullback_iff]
  unfold radialShellGrad radialUnitNormal
  rw [real_inner_smul_left, real_inner_smul_left, htan]
  ring

/-- **Exact Radial Excess Penalty:**
For any nonzero `x` and purely radial velocity `v = t • x`, the squared-score GRAM form adds
exact excess penalty `(‖x‖ - r)² · ‖v‖²` over `‖J v‖²` (strictly positive iff `‖x‖ ≠ r ∧ t ≠ 0`). -/
theorem gramWarpedForm_radialShell_radial (J : E →L[ℝ] F) (r : ℝ) {x : E} (hx : x ≠ 0) (t : ℝ) :
    gramWarpedForm J (radialShellGrad r x) (t • x) =
      ‖J (t • x)‖ ^ 2 + (‖x‖ - r) ^ 2 * ‖t • x‖ ^ 2 := by
  have hnx : ‖x‖ ≠ 0 := norm_ne_zero_iff.mpr hx
  have hntx : ‖t • x‖ ^ 2 = t ^ 2 * ‖x‖ ^ 2 := by
    rw [norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
  rw [hntx]
  unfold gramWarpedForm radialShellGrad radialUnitNormal
  rw [real_inner_smul_left, real_inner_smul_left, real_inner_smul_right,
      real_inner_self_eq_norm_sq]
  field_simp [hnx]

/-- **Quantitative Unit-Shell Distance Reduction over Unretracted Point:**
For any `y` outside the unit sphere (`1 < ‖y‖`) and any unit target `b` (`‖b‖ = 1`),
retracting `y` to `shellProj 1 y` reduces squared distance to `b` by AT LEAST `(‖y‖ - 1)² > 0`:
  `(‖y‖ - 1)² ≤ ‖y - b‖² - ‖shellProj 1 y - b‖²`.
(Note: compares `shellProj 1 y` against the unretracted point `y`, not against a prior iterate `x`.) -/
theorem shellProj_one_distance_reduction_ge {y b : E} (hb : ‖b‖ = 1) (hgt : 1 < ‖y‖) :
    (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖shellProj 1 y - b‖ ^ 2 := by
  have hny : 0 < ‖y‖ := by linarith
  have hy : y ≠ 0 := norm_pos_iff.mp hny
  have hid := shellProj_error_identity one_pos hy hb
  dsimp only at hid
  have hcs : inner ℝ y b ≤ ‖y‖ * 1 := by
    calc inner ℝ y b ≤ |inner ℝ y b| := le_abs_self _
      _ ≤ ‖y‖ * ‖b‖ := abs_real_inner_le_norm y b
      _ = ‖y‖ * 1 := by rw [hb]
  have hcos_le : inner ℝ y b / (‖y‖ * 1) ≤ 1 :=
    (div_le_one (mul_pos hny one_pos)).mpr hcs
  have hterm2 : 0 ≤ 2 * 1 * (‖y‖ - 1) * (1 - inner ℝ y b / (‖y‖ * 1)) := by
    have h1 : 0 ≤ 2 * 1 * (‖y‖ - 1) := by linarith
    have h2 : 0 ≤ 1 - inner ℝ y b / (‖y‖ * 1) := by linarith
    exact mul_nonneg h1 h2
  linarith

/-- **Honest Tangential-Step Radial Warp & Shell-Retraction Accounting:**
For any unit point `x` (`‖x‖ = 1`), any nonzero tangent displacement `v` (`⟪v, x⟫ = 0`, `v ≠ 0`),
and any bounded linear map `J : E →L[ℝ] F`, let `y := x + v` and `y_ret := shellProj 1 y`:
1. **Zero warp on the tangent step at `x`:** under BOTH `radialShellGrad 1 x` and
   `radialUnitNormal x`, the tangent step `v` incurs ZERO excess warp (`gramWarpedForm = ‖J v‖²`).
2. **Off-shell landing & radial penalty at `y`:** `1 < ‖y‖` (`‖y‖² = 1 + ‖v‖²`),
   `0 < radialShellScore 1 y`, and a hypothetical radial velocity `y` at the landing point `y`
   carries exact excess penalty `(‖y‖ - 1)² ‖y‖² > 0` (NOT warp of the step `v` at `x`!).
3. **Retraction zeroes off-shell score & gradient:** `‖y_ret‖ = 1`, `radialShellScore 1 y_ret = 0`,
   and `radialShellGrad 1 y_ret = 0`.
4. **Quantitative distance reduction relative to `y`:** for every unit `b` (`‖b‖ = 1`),
   `(‖y‖ - 1)² ≤ ‖y - b‖² - ‖y_ret - b‖²` (hence `‖y_ret - b‖² < ‖y - b‖²`). -/
theorem tangentStep_radial_warp_and_retraction
    (J : E →L[ℝ] F) {x v : E}
    (hx : ‖x‖ = 1) (htan : inner ℝ v x = 0) (hv : v ≠ 0) :
    let y := x + v
    let y_ret := shellProj 1 y
    (gramWarpedForm J (radialShellGrad 1 x) v = ‖J v‖ ^ 2 ∧
     gramWarpedForm J (radialUnitNormal x) v = ‖J v‖ ^ 2) ∧
    (1 < ‖y‖ ∧ 0 < radialShellScore 1 y ∧
     gramWarpedForm J (radialShellGrad 1 y) y = ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 ∧
     0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2) ∧
    (‖y_ret‖ = 1 ∧ radialShellScore 1 y_ret = 0 ∧ radialShellGrad 1 y_ret = 0) ∧
    (∀ b : E, ‖b‖ = 1 →
      (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖y_ret - b‖ ^ 2 ∧ ‖y_ret - b‖ ^ 2 < ‖y - b‖ ^ 2) := by
  intro y y_ret
  have hxne : x ≠ 0 := norm_pos_iff.mp (by linarith)
  have hxx : inner ℝ x x = 1 := by rw [real_inner_self_eq_norm_sq, hx]; norm_num
  have hxv : inner ℝ x v = 0 := by rw [real_inner_comm]; exact htan
  have hstep0 : gramWarpedForm J (radialShellGrad 1 x) v = ‖J v‖ ^ 2 :=
    gramWarpedForm_radialShell_on_shell J v hx
  have hstep0_signed : gramWarpedForm J (radialUnitNormal x) v = ‖J v‖ ^ 2 := by
    have h := (gramWarpedForm_signedShell_strict_iff J hxne v).1
    rw [h, hxv]; simp
  have hsq : ‖y‖ ^ 2 = 1 + ‖v‖ ^ 2 := by
    have h := norm_sq_add_smul_of_unit_tangent x v 1 hxx htan
    simpa [y] using h
  have hvpos : 0 < ‖v‖ ^ 2 := sq_pos_of_ne_zero (norm_ne_zero_iff.mpr hv)
  have hgt : 1 < ‖y‖ := by nlinarith [norm_nonneg y]
  have hyne : y ≠ 0 := norm_pos_iff.mp (by linarith)
  have hscore : 0 < radialShellScore 1 y := by
    unfold radialShellScore
    have : 0 < ‖y‖ - 1 := by linarith
    positivity
  have hrad_y : gramWarpedForm J (radialShellGrad 1 y) y =
      ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 := by
    simpa using gramWarpedForm_radialShell_radial J 1 hyne 1
  have hpen_pos : 0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 :=
    mul_pos (sq_pos_of_pos (by linarith)) (sq_pos_of_pos (by linarith))
  have hnorm_ret : ‖y_ret‖ = 1 := norm_shellProj one_pos hyne
  have hret_zero := radialShellScore_eq_zero_of_norm_eq hnorm_ret
  refine ⟨⟨hstep0, hstep0_signed⟩, ⟨hgt, hscore, hrad_y, hpen_pos⟩,
    ⟨hnorm_ret, hret_zero.1, hret_zero.2⟩, fun b hb => ?_⟩
  have hgap := shellProj_one_distance_reduction_ge hb hgt
  have hgap_pos : 0 < (‖y‖ - 1) ^ 2 := sq_pos_of_pos (by linarith)
  exact ⟨hgap, by linarith⟩

/-- Corollary for `normalizedResidualUpdate h G x` (`= shellProj 1 (x + h • G x)`). -/
theorem tangentLoheStep_warped_and_retracted
    (J : E →L[ℝ] F) (h : ℝ) (G : E → E) (x : E)
    (hx : ‖x‖ = 1) (hG : inner ℝ (G x) x = 0) (hhG : h • G x ≠ 0) :
    let y := x + h • G x
    let y_ret := normalizedResidualUpdate h G x
    (gramWarpedForm J (radialShellGrad 1 x) (h • G x) = ‖J (h • G x)‖ ^ 2 ∧
     gramWarpedForm J (radialUnitNormal x) (h • G x) = ‖J (h • G x)‖ ^ 2) ∧
    (1 < ‖y‖ ∧ 0 < radialShellScore 1 y ∧
     gramWarpedForm J (radialShellGrad 1 y) y = ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 ∧
     0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2) ∧
    (y_ret = shellProj 1 y ∧ ‖y_ret‖ = 1 ∧ radialShellScore 1 y_ret = 0 ∧ radialShellGrad 1 y_ret = 0) ∧
    (∀ b : E, ‖b‖ = 1 →
      (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖y_ret - b‖ ^ 2 ∧ ‖y_ret - b‖ ^ 2 < ‖y - b‖ ^ 2) := by
  intro y y_ret
  have htan : inner ℝ (h • G x) x = 0 := by rw [real_inner_smul_left, hG, mul_zero]
  have hret : y_ret = shellProj 1 y := by
    dsimp only [y_ret, y]
    rw [normalizedResidualUpdate_eq_retractionEuler, sphereRetraction_eq_shellProj_one]
  obtain ⟨h1, h2, ⟨h3a, h3b, h3c⟩, h4⟩ := tangentStep_radial_warp_and_retraction J hx htan hhG
  refine ⟨h1, h2, ?_, ?_⟩
  · rw [hret]; exact ⟨rfl, h3a, h3b, h3c⟩
  · intro b hb; rw [hret]; exact h4 b hb

/-- Concrete non-vacuity witness on `ℝ²` (`EuclideanSpace ℝ (Fin 2)`): `x = e₀`, `v = e₁`. -/
theorem tangentStep_nonvacuity_witness :
    ∃ (x v : EuclideanSpace ℝ (Fin 2)), ‖x‖ = 1 ∧ inner ℝ v x = 0 ∧ v ≠ 0 := by
  let x : EuclideanSpace ℝ (Fin 2) := EuclideanSpace.single 0 1
  let v : EuclideanSpace ℝ (Fin 2) := EuclideanSpace.single 1 1
  refine ⟨x, v, ?_, ?_, ?_⟩
  · simp [x]
  · simp [x, v, EuclideanSpace.inner_single_left]
  · intro h
    have h1 := congrArg (fun w : EuclideanSpace ℝ (Fin 2) => w 1) h
    simp [v] at h1

/-- **Geometric Characterization of Nonzero Spine-Rooted `loheRHS`:**
For any unit quaternion `z` (`‖z‖ = 1`), `loheRHS z g = 0` IF AND ONLY IF `g ∈ ℝ ∙ z`
(equivalently `loheRHS z g ≠ 0 ↔ g ∉ ℝ ∙ z`). -/
theorem loheRHS_eq_zero_iff_mem_span {z g : ℍ} (hz : ‖z‖ = 1) :
    loheRHS z g = 0 ↔ g ∈ Submodule.span ℝ ({z} : Set ℍ) := by
  have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  rw [loheRHS_eq_neg_tangentProj hzz, neg_eq_zero]
  unfold tangentProj
  rw [Submodule.mem_span_singleton]
  constructor
  · intro h
    refine ⟨inner ℝ g z, (sub_eq_zero.mp h).symm⟩
  · rintro ⟨a, rfl⟩
    rw [real_inner_smul_left, hzz, mul_one, sub_self]

/-- Concrete non-vacuity witness on `ℍ`: `z = 1`, `g = ⟨0, 1, 0, 0⟩` satisfies `‖z‖ = 1` and `loheRHS z g ≠ 0`. -/
theorem loheRHS_nonvacuity_witness :
    let z : ℍ := 1
    let g : ℍ := ⟨0, 1, 0, 0⟩
    ‖z‖ = 1 ∧ loheRHS z g ≠ 0 := by
  intro z g
  refine ⟨?_, ?_⟩
  · have hsq : ‖z‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]
      simp [z]
    nlinarith [norm_nonneg z]
  · intro h
    have hval : loheRHS z g = -g := by
      ext <;> simp [loheRHS, su2Proj, z, g]
    rw [hval] at h
    have hcomp := congrArg (fun q : ℍ => q.imI) h
    change (-1 : ℝ) = 0 at hcomp
    norm_num at hcomp

/-- **Spine-Rooted Quaternion `loheRHS` Radial Warp & Shell-Retraction Accounting:**
For any unit quaternion `z` (`‖z‖ = 1`), any drive `g ∉ ℝ ∙ z` (non-vacuously witnessed by
`loheRHS_nonvacuity_witness`), and any `h ≠ 0`, instantiates `tangentStep_radial_warp_and_retraction`
directly on `v = h • loheRHS z g`. -/
theorem loheRHS_radial_warp_and_retraction
    (J : ℍ →L[ℝ] F) (h : ℝ) (z g : ℍ)
    (hz : ‖z‖ = 1) (hh : h ≠ 0) (hg : g ∉ Submodule.span ℝ ({z} : Set ℍ)) :
    let v := h • loheRHS z g
    let y := z + v
    let y_ret := shellProj 1 y
    (gramWarpedForm J (radialShellGrad 1 z) v = ‖J v‖ ^ 2 ∧
     gramWarpedForm J (radialUnitNormal z) v = ‖J v‖ ^ 2) ∧
    (1 < ‖y‖ ∧ 0 < radialShellScore 1 y ∧
     gramWarpedForm J (radialShellGrad 1 y) y = ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 ∧
     0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2) ∧
    (‖y_ret‖ = 1 ∧ radialShellScore 1 y_ret = 0 ∧ radialShellGrad 1 y_ret = 0) ∧
    (∀ b : ℍ, ‖b‖ = 1 →
      (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖y_ret - b‖ ^ 2 ∧ ‖y_ret - b‖ ^ 2 < ‖y - b‖ ^ 2) := by
  have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  have htan : inner ℝ (h • loheRHS z g) z = 0 := by
    rw [real_inner_smul_left, loheRHS_eq_neg_tangentProj hzz, inner_neg_left,
        tangentProj_tangent z g hzz, neg_zero, mul_zero]
  have hv_ne : h • loheRHS z g ≠ 0 := by
    intro h0
    rcases smul_eq_zero.mp h0 with rfl | hlohe0
    · exact hh rfl
    · exact hg ((loheRHS_eq_zero_iff_mem_span hz).mp hlohe0)
  exact tangentStep_radial_warp_and_retraction J hz htan hv_ne

end RadialShellBridge

/-! ## Registered Foundation Nodes (One Dedicated Decl per Claim) -/

section RegisteredNodes

-- `imports := []` denotes zero external/carried empirical imports; Lean DAG dependencies and
-- `.rooted` provenance are checked automatically by `Tools/GenViews.lean` via `foundationDeps`.

def node_gramWarpedInner_cauchy_schwarz : NodeMeta :=
  { decl := ``gramWarpedInner_cauchy_schwarz,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GRAM WARPED FORM CAUCHY–SCHWARZ: (gramWarpedInner J gradS u v)² ≤ gramWarpedForm J gradS u · gramWarpedForm J gradS v",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_gramWarpedForm_sqrt_triangle : NodeMeta :=
  { decl := ``gramWarpedForm_sqrt_triangle,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GRAM WARPED SEMINORM TRIANGLE INEQUALITY: √(gramWarpedForm J gradS (u + v)) ≤ √(gramWarpedForm J gradS u) + √(gramWarpedForm J gradS v)",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_gramWarpedForm_strict_gt_offManifold : NodeMeta :=
  { decl := ``gramWarpedForm_strict_gt_offManifold,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GRAM STRICT OFF-MANIFOLD STRETCH IFF: ‖J v‖² < gramWarpedForm J gradS v iff ⟪gradS, v⟫ ≠ 0",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_projected_path_strictly_beats_offSubspace_excursion : NodeMeta :=
  { decl := ``projected_path_strictly_beats_offSubspace_excursion,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FIXED-ENDPOINT PROJECTION REDUCES (WARPED) POLYLINE ENERGY: projecting a path with endpoints in B onto B lowers energy by ∑(‖d⊥‖² + ⟪u, d⟫²), strictly whenever any step or vertex leaves B (strictness holds at u = 0; warp adds ⟪u, d⟫²)",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_gramWarpedForm_invariant_of_equal_gram : NodeMeta :=
  { decl := ``gramWarpedForm_invariant_of_equal_gram,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PLATONIC PROCRUSTES INVARIANCE OF GRAM FORM: equal target Gram matrices yield a unique span linear isometry leaving gramWarpedInner and gramWarpedForm identical",
    paper := "Golden Manifold & GRAM Unification (Family 2); bridges GRAM to PlatonicProcrustes" }

def node_hasFDerivAt_signedShellDist : NodeMeta :=
  { decl := ``hasFDerivAt_signedShellDist,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SIGNED SHELL DISTANCE GRADIENT: radialUnitNormal x = ‖x‖⁻¹ • x is the exact Fréchet gradient of ‖x‖ - r for all x ≠ 0",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_hasFDerivAt_radialShellScore : NodeMeta :=
  { decl := ``hasFDerivAt_radialShellScore,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SQUARED SHELL SCORE GRADIENT: radialShellGrad r x = (‖x‖ - r)(‖x‖⁻¹ • x) is the exact Fréchet gradient of (1/2)(‖x‖ - r)² for all x ≠ 0",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_differentiableAt_radialShellScore_zero_iff : NodeMeta :=
  { decl := ``differentiableAt_radialShellScore_zero_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ORIGIN DIFFERENTIABILITY DICHOTOMY FOR SQUARED SHELL SCORE: on any nontrivial inner-product space, radialShellScore r is differentiable at 0 iff r = 0",
    paper := "Golden Manifold & GRAM Unification (Family 2)" }

def node_tangentStep_radial_warp_and_retraction : NodeMeta :=
  { decl := ``tangentStep_radial_warp_and_retraction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TANGENTIAL STEP SHELL RETRACTION ACCOUNTING: tangent step v at unit x has zero warp at x, lands outside unit sphere with radial excess (‖y‖-1)²‖y‖² at y, and shellProj 1 reduces squared distance to every unit b relative to y by ≥ (‖y‖-1)²",
    paper := "Golden Manifold & GRAM Unification (Family 2); bridges GRAM to PlatonicSubspaceGeometry" }

def node_loheRHS_radial_warp_and_retraction : NodeMeta :=
  { decl := ``loheRHS_radial_warp_and_retraction,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED QUATERNION loheRHS SHELL RETRACTION ACCOUNTING: for unit z : ℍ and g ∉ ℝ∙z (witnessed at z=1, g=i), h•loheRHS z g has zero warp at z, off-shell radial excess at y, and shellProj 1 reduces distance to every unit b relative to y by ≥ (‖y‖-1)²",
    paper := "Golden Manifold & GRAM Unification (Family 2); rooted on Foundation.Rung0.loheRHS" }

end RegisteredNodes

end Foundation.Rung0.GramWarped

#print axioms Foundation.Rung0.GramWarped.gramWarpedInner_add_right
#print axioms Foundation.Rung0.GramWarped.gramWarpedInner_smul_right
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_pos_of_ker_inter_orth
#print axioms Foundation.Rung0.GramWarped.gramWarpedInner_cauchy_schwarz
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_sqrt_triangle
#print axioms Foundation.Rung0.GramWarped.gramWarpedSeminorm
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_strict_gt_offManifold
#print axioms Foundation.Rung0.GramWarped.warpedPathEnergy_gt_pullback_of_offManifold_step
#print axioms Foundation.Rung0.GramWarped.exists_step_not_mem_of_vertex_not_mem
#print axioms Foundation.Rung0.GramWarped.projected_path_strictly_beats_offSubspace_excursion
#print axioms Foundation.Rung0.GramWarped.gramWarpedInner_linearIsometry
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_linearIsometry
#print axioms Foundation.Rung0.GramWarped.gramWarpedInner_domain_isometry
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_invariant_of_equal_gram
#print axioms Foundation.Rung0.GramWarped.norm_radialUnitNormal
#print axioms Foundation.Rung0.GramWarped.hasFDerivAt_signedShellDist
#print axioms Foundation.Rung0.GramWarped.gramWarpedForm_signedShell_strict_iff
#print axioms Foundation.Rung0.GramWarped.hasFDerivAt_radialShellScore
#print axioms Foundation.Rung0.GramWarped.differentiableAt_radialShellScore_zero_iff
#print axioms Foundation.Rung0.GramWarped.tangentStep_radial_warp_and_retraction
#print axioms Foundation.Rung0.GramWarped.tangentStep_nonvacuity_witness
#print axioms Foundation.Rung0.GramWarped.loheRHS_eq_zero_iff_mem_span
#print axioms Foundation.Rung0.GramWarped.loheRHS_nonvacuity_witness
#print axioms Foundation.Rung0.GramWarped.loheRHS_radial_warp_and_retraction
