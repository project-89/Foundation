/-
Rung 0 (substrate) — ANALYTICAL LOCAL-BASIN GLU-FORM MLP GEOMETRY, MULTI-LAG TRANSPORT OPERATORS,
3-BODY VS. AFFINE XOR SEPARATION, MODULE 13 CONTRACTION BRIDGE, AND TRIADIC EQUILIBRIUM PROPAGATION
(Module 14 v2 — Unified Manifold & Living-Mind Analytical Transformer Stack Formalization).

Formalizes the four mathematical pillars bridging Zero-NN analytical geometry (`Z_math`, analytical
multi-lag attention transport, analytical local-basin GLU-form gated MLPs) with the Living Mind's
3-body triadic spine organ (`SpineTriad.triEnergy`, `SpineTriad.triForce`, Spine Law `A_T`),
finite-temperature Equilibrium Propagation (`SpineEP`, `FiniteTempEP.finiteTempEP`), and Module 13
prelude-anchored contraction (`PreludeMiddleLoop.prelude_anchored_banach_contraction`).
Zero `sorry`, standard axioms only (`[propext, Classical.choice, Quot.sound]`).

WHAT IS PROVEN (10 registered headline theorems, kernel-checked; zero `sorry`, standard axioms only):
1. **Family 1 — Analytical Spherical Local-Basin GLU-Form Gated MLP Geometry (`basinMLPField`):**
   *(Exact cone localization requires a hard-threshold gate vanishing for `s ≤ τ`, e.g. shifted ReLU;
   smooth SiLU/SwiGLU localization is approximate and is NOT formalized here.)*
   - `basinMLP_orthogonal_covariance`: for ANY real inner product space `E`, ANY gate `φ : ℝ → ℝ`,
     and ANY orthogonal isometry `R : E ≃ₗᵢ[ℝ] E`, rotating weights `(c, u, v)` and input `x`
     together commutes identically with `basinMLPField` (weight-and-input `O(D)` covariance).
   - `basinMLP_cone_localization`: when `∀ s ≤ τ, φ s = 0` and `x` lies outside every other basin's
     cone (`∀ j ≠ k, ⟪c j, x⟫ ≤ τ`), `basinMLPField φ c u v x` collapses identically to the single
     resonant neuron `(φ ⟪c k, x⟫ * ⟪u k, x⟫) • v k`.
   - `basinMLP_analytical_drift_optimality`: for any finite basin sample `ι` with `S := ∑ (a i)² > 0`:
     (a) exact Pythagorean identity `basinLoss a δ v = basinLoss a δ v* + S * ‖v - v*‖²`, proving
         `v* = analyticalBasinDrift a δ` is the unique global unconstrained minimizer;
     (b) for unit `c_k` (`‖c_k‖ = 1`), `v_tan := tangentProj c_k v*` satisfies `⟪v_tan, c_k⟫ = 0`
         and exact tangent Pythagorean optimality over all `v ⊥ c_k`;
     (c) **Joint `M`-basin optimality under disjoint hard-cone supports:** if every sample `x_i`
         activates at most one basin `assign i : Fin M` (with `φ = 0` on all other cones) and every
         basin has positive activation energy, the per-basin closed-form drifts `v_star` jointly and
         uniquely minimize the full `M`-basin MLP squared loss `∑ i, ‖basinMLPField φ c u v (x i) - δ i‖²`!
   - `basinMLP_tangent_projection_nonsingular`: for unit `x` (`‖x‖ = 1`), any `η : ℝ`, and
     `v_tan := tangentProj x (basinMLPField φ c u v x)`, proves `⟪v_tan, x⟫ = 0`,
     `‖x + η • v_tan‖² = 1 + η² ‖v_tan‖² ≥ 1 > 0`, `‖shellProj 1 (x + η • v_tan)‖ = 1`, and strict
     northern-hemisphere alignment `⟪shellProj 1 (x + η • v_tan), x⟫ = 1 / ‖x + η • v_tan‖ > 0`.
     *(Non-singularity & sphere landing; first-order retraction `DR_x(0) = id` is not claimed.)*

2. **Family 2 — 3-Body / Local-Basin vs. Affine 4-Corner XOR Separation & `SpineTriad` Weld:**
   - `affine_xor_impossibility_and_triadic_basin_exact` (`root := .rooted` on `SpineTriad`):
     On the SAME 4 unit corners `c4 k = (±e₀ ± e₁)/√2` of `E3 := EuclideanSpace ℝ (Fin 3)`:
     (a) **Full Affine 4-Corner XOR Impossibility:** NO affine map `x ↦ A x + b` (`A : E3 →ₗ[ℝ] E3`,
         `b : E3`) can send `c4 0, c4 1 ↦ +e₂` and `c4 2, c4 3 ↦ -e₂`;
     (b) **1-Neuron Bilinear GLU (`φ = id`):** `basinMLPField id ![e₀] ![e₁] ![(2 : ℝ) • e₂]`
         solves all 4 unit corners `c4 0..3` with exact zero residual;
     (c) **4-Basin Hard-Cone MLP (`coneGateHalf`, `τ = 1/2`):** solves all 4 SAME unit corners
         `c4 0..3` with exact zero residual AND explicitly exports single-neuron activation
         `∀ k j, j ≠ k → coneGateHalf ⟪c4 j, c4 k⟫ = 0`;
     (d) **Exact `SpineTriad` Target-Slot Identification (`root := .rooted`):** on single unit
         triad `(2, 0, 1)` (`T = 1`) and real-embedded `realOsc3 x` (which lies on the unit-modulus
         oscillator manifold iff `∀ i, |x i| = 1`), proves exact complex equality on target output
         coordinate 2: `SpineTriad.triForce ... (realOsc3 x) 2 = ((x 0 * x 1 : ℝ) : ℂ)` (both
         `.re = x 0 * x 1 = (basinMLPField id ![e₀] ![e₁] ![e₂] x) 2` AND `.im = 0`; input slots
         0 and 1 carry the reciprocal reaction terms that make `SpineTriad` a gradient system).

3. **Family 3 — Analytical Multi-Lag Directed Transport Operator & Module 13 Contraction Bridge:**
   - `multiLagTransport_covariance_rowAction_and_lipschitz`: for `L` lag matrices `P : Fin L → Matrix (Fin V) (Fin V) ℝ`,
     `multiLagTransportOp Z P x := ∑ ℓ, lagTransportOp Z (P ℓ) x` is `ℝ`-linear, `O(D)` weight-and-input
     covariant, recovers exact row action `∑ ℓ, ∑ j, P ℓ k j • Z j` on orthonormal `Z` (which equals
     the multi-lag conditional expectation whenever each `P ℓ` is row-stochastic), and satisfies the
     explicit triangle-inequality Frobenius Lipschitz bound `L_tot := ∑ ℓ, √(frobSq (P ℓ))`
     *(conservative upper bound; operator norm is sharper)*.
   - `multiLag_prelude_contraction_bridge`: directly invokes Module 13's
     `PreludeMiddleLoop.prelude_anchored_banach_contraction` on any complete Hilbert space `E`:
     whenever `Orthonormal ℝ Z`, `L_tot ≤ 1`, and `lam * L_tot < 1 - 2 * lam` (`0 ≤ lam`),
     `preludeLoopStep x_pre lam (multiLagTransportOp Z P)` has a unique fixed point
     `x* ∈ sphericalCap x_pre (1 - 2 * lam)` with explicit geometric rate `(lam * L_tot / (1 - 2 * lam))^S`!

4. **Family 4 — Exact Triadic & Combined Spine Equilibrium Propagation (`SpineTriad` + `SpineEP`):**
   - `ep_on_triadic_and_combined_spine_grid` (`root := .rooted` on `SpineTriad`, `Spine`, `SpineEP`,
     `FiniteTempEP`): defines `spineStateToComplex (s : Spine.State n)` directly from `Spine.State`
     (evaluating BOTH `Spine.energy` and `SpineTriad.triEnergy` on the exact same `SpineEP.gridState g`,
     with unit modulus `‖spineStateToComplex (SpineEP.gridState g) i‖ = 1`), proves:
     (a) exact native coupling identification `triGridUtility T0 tri κ g = -(triEnergy (κ • T0) tri ...)`
         via `triEnergy_real_smul`;
     (b) pure triadic organ `A_T` finite-temperature EP with BOTH the `κ`-side `HasDerivAt`, the
         explicit `λ`-side `HasDerivAt` (`gibbsTilt_hasDerivAt`), and the exact `β * gibbsCov` identity;
     (c) combined pairwise + triadic `A_H + A_T` finite-temperature EP along BOTH `κ_T` (fixing `κ_H`)
         and `κ_H` (fixing `κ_T`), with explicit `λ`-side `HasDerivAt` and `β * gibbsCov` receipts!

5. **Family 5 — Comprehensive Non-Vacuity Witness (`module14_nonvacuity_witness`, `.rooted`):**
   Simultaneously witnesses ALL 4 families with pinned nontrivial instances:
   - 1a (exact `O(3)` negation isometry on `basinMLPField`), 1b (2-basin hard-cone localization),
     1c (`v* = e₀ + e₁`, `v_tan = e₁`, losses `0` vs `2`, plus joint 2-basin disjoint-cone loss `0`),
     1d (actual `basinMLPField` non-singular tangent projection with `‖y‖² = 2`);
   - 2a–2d (affine 4-corner XOR impossibility, 1-neuron bilinear GLU, 4-basin cone MLP with explicit
     single-neuron activation, and `triForce ... 2 = (1 : ℂ)`);
   - 3a–3b (`L = 1` scaled `1/3` cyclic shift with `L_tot = √(1/3) = √3/3 ≤ 1`, exact row action
     `(1/3) • e₁`, explicit contraction factor `ρ = (1/4)*L_tot / (1 - 2*(1/4)) < 1`, AND live
     `PreludeMiddleLoop.prelude_anchored_banach_contraction` witness yielding `∃! x*` in
     `sphericalCap (e3 0) (1/2)`);
   - 4a–4d (`n = 3, m = 4`, zero-diagonal off-diagonal coupling `K0`, `‖spineStateToComplex ...‖ = 1`,
     `triEnergy = -1`, ALL 3 EP derivatives — pure triadic `4b`, combined `κ_T` `4c`, combined `κ_H` `4d` —
     AND strictly positive `0 < gibbsCov` witnessing a genuinely nonzero EP gradient!).

HARD BOUNDARY (do not round up):
- (i) Single-basin optimality (1c(a,b)) extends to joint `M`-basin optimality (1c(c)) ONLY under
      disjoint hard-cone supports (`φ = 0` off the assigned basin); overlapping soft cones are NOT
      covered by 1c(c).
- (ii) Exact cone localization (1b, 2c) holds ONLY for hard-threshold gates vanishing for `s ≤ τ`
       (e.g., shifted ReLU); smooth SiLU/SwiGLU localization is approximate and not formalized here.
- (iii) Theorem 2(a) rules out all affine maps `A x + b` on the 4-corner XOR task; it does not rule
        out multi-layer perceptrons or general nonlinear kernels.
- (iv) Finite-phase-grid exact Gibbs averages only (matching `SpineEP.lean`); does not claim
       continuum Langevin EP convergence, out-of-sample generalization bounds, or empirical superiority
       over SGD-trained SwiGLU MLPs (tested empirically in Gate 21).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Spine
import Foundation.Rung0_Substrate.SpineEP
import Foundation.Rung0_Substrate.SpineTriad
import Foundation.Rung0_Substrate.FiniteTempEP
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry
import Foundation.Rung0_Substrate.PreludeAnchoredMiddleLoop

namespace Foundation.Rung0.AnalyticalBasinMLP

open Foundation.Meta
open Foundation.Rung0
open Foundation.Rung0.PlatonicSubspace
open Foundation.Rung0.SpineTriad
open Foundation.Rung0.PreludeMiddleLoop
open scoped RealInnerProductSpace BigOperators

/-! ## Family 1: Analytical Spherical Local-Basin GLU-Form Gated MLP Geometry -/

section Family1BasinMLP

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Spherical local-basin GLU-form gated MLP vector field (`M` resonant basins with centers `c`,
    projections `u`, drifts `v`, and scalar gate `φ : ℝ → ℝ`). -/
noncomputable def basinMLPField {M : ℕ} (φ : ℝ → ℝ) (c u v : Fin M → E) (x : E) : E :=
  ∑ j : Fin M, (φ ⟪c j, x⟫ * ⟪u j, x⟫) • v j

/-- Orthogonal tangent projection of `w` onto `T_x S(E)` at unit `x`. -/
noncomputable def tangentProj (x w : E) : E :=
  w - ⟪w, x⟫ • x

/-- Exact squared transition residual for a single basin over finite sample `ι`. -/
noncomputable def basinLoss {ι : Type*} [Fintype ι] (a : ι → ℝ) (δ : ι → E) (v : E) : ℝ :=
  ∑ i : ι, ‖a i • v - δ i‖ ^ 2

/-- Full `M`-basin MLP squared transition residual over finite sample `ι`. -/
noncomputable def jointBasinMLPLoss {M : ℕ} {ι : Type*} [Fintype ι]
    (φ : ℝ → ℝ) (c u v : Fin M → E) (x δ : ι → E) : ℝ :=
  ∑ i : ι, ‖basinMLPField φ c u v (x i) - δ i‖ ^ 2

/-- Exact closed-form Zero-NN analytical drift minimizing `basinLoss a δ`. -/
noncomputable def analyticalBasinDrift {ι : Type*} [Fintype ι] (a : ι → ℝ) (δ : ι → E) : E :=
  (∑ i : ι, (a i) ^ 2)⁻¹ • ∑ i : ι, a i • δ i

/-- **Theorem 1a — Exact `O(D)` Weight-and-Input Covariance of the Analytical Basin MLP.**
    Rotating all basin triples `(c_j, u_j, v_j)` and input `x` together by any orthogonal isometry
    `R : E ≃ₗᵢ[ℝ] E` commutes identically with `basinMLPField` for EVERY gate `φ : ℝ → ℝ`. -/
theorem basinMLP_orthogonal_covariance {M : ℕ} (φ : ℝ → ℝ)
    (c u v : Fin M → E) (R : E ≃ₗᵢ[ℝ] E) (x : E) :
    basinMLPField φ (fun j => R (c j)) (fun j => R (u j)) (fun j => R (v j)) (R x) =
      R (basinMLPField φ c u v x) := by
  unfold basinMLPField
  rw [map_sum]
  refine Finset.sum_congr rfl (fun j _ => ?_)
  rw [R.inner_map_map, R.inner_map_map, map_smul]

/-- **Theorem 1b — Exact Hard-Cone Localization (Zero Cross-Basin Interference).**
    If `φ s = 0` for all `s ≤ τ` and `x` lies outside every other basin's cone (`j ≠ k`),
    then the entire `M`-neuron sum collapses identically to the single resonant basin `k`.
    *(Requires hard-threshold vanishing; smooth SiLU does not satisfy `hφ`.)* -/
theorem basinMLP_cone_localization {M : ℕ} (φ : ℝ → ℝ) (τ : ℝ)
    (hφ : ∀ s : ℝ, s ≤ τ → φ s = 0)
    (c u v : Fin M → E) (x : E) (k : Fin M)
    (hout : ∀ j : Fin M, j ≠ k → ⟪c j, x⟫ ≤ τ) :
    basinMLPField φ c u v x = (φ ⟪c k, x⟫ * ⟪u k, x⟫) • v k := by
  unfold basinMLPField
  rw [Finset.sum_eq_single k]
  · intro j _ hjk
    rw [hφ _ (hout j hjk), zero_mul, zero_smul]
  · intro hk
    exact absurd (Finset.mem_univ k) hk

lemma inner_tangentProj_eq_zero {x w : E} (hx : ‖x‖ = 1) :
    ⟪tangentProj x w, x⟫ = 0 := by
  unfold tangentProj
  rw [inner_sub_left, inner_smul_left, real_inner_self_eq_norm_sq, hx]
  simp

/-- **Theorem 1c — Exact Variational Optimality of Zero-NN Analytical Drift (Single-Basin
    Unconstrained, Single-Basin Tangent, and Joint `M`-Basin under Disjoint Hard Cones).** -/
theorem basinMLP_analytical_drift_optimality {ι : Type*} [Fintype ι]
    (a : ι → ℝ) (δ : ι → E) (hS : 0 < ∑ i : ι, (a i) ^ 2)
    (c_k : E) (hc : ‖c_k‖ = 1) :
    let S := ∑ i : ι, (a i) ^ 2
    let v_star := analyticalBasinDrift a δ
    let v_tan := tangentProj c_k v_star
    -- (a) Single-basin unconstrained exact Pythagorean optimality
    (∀ v : E, basinLoss a δ v = basinLoss a δ v_star + S * ‖v - v_star‖ ^ 2) ∧
    (∀ v : E, basinLoss a δ v_star ≤ basinLoss a δ v ∧
      (basinLoss a δ v = basinLoss a δ v_star ↔ v = v_star)) ∧
    -- (b) Single-basin tangent-constrained exact Pythagorean optimality on T_{c_k} S(E)
    ⟪v_tan, c_k⟫ = 0 ∧
    (∀ v : E, ⟪v, c_k⟫ = 0 →
      basinLoss a δ v = basinLoss a δ v_tan + S * ‖v - v_tan‖ ^ 2) ∧
    (∀ v : E, ⟪v, c_k⟫ = 0 →
      basinLoss a δ v_tan ≤ basinLoss a δ v ∧
      (basinLoss a δ v = basinLoss a δ v_tan ↔ v = v_tan)) := by
  intro S v_star v_tan
  have hS_ne : S ≠ 0 := ne_of_gt hS
  have hcross : ∀ w : E, ∑ i : ι, ⟪a i • v_star - δ i, a i • w⟫ = 0 := by
    intro w
    have h1 : ∀ i : ι, ⟪a i • v_star - δ i, a i • w⟫ =
        (a i) ^ 2 * ⟪v_star, w⟫ - ⟪a i • δ i, w⟫ := by
      intro i
      rw [inner_sub_left, inner_smul_left, inner_smul_right, inner_smul_right, inner_smul_left]
      simp only [conj_trivial]
      ring
    simp_rw [h1, Finset.sum_sub_distrib, ← Finset.sum_mul, ← sum_inner]
    have hvs : ⟪v_star, w⟫ = S⁻¹ * ⟪∑ i : ι, a i • δ i, w⟫ := by
      change ⟪S⁻¹ • ∑ i : ι, a i • δ i, w⟫ = _
      rw [inner_smul_left]
      simp
    rw [hvs]
    have : S * (S⁻¹ * ⟪∑ i : ι, a i • δ i, w⟫) = ⟪∑ i : ι, a i • δ i, w⟫ := by
      rw [← mul_assoc, mul_inv_cancel₀ hS_ne, one_mul]
    linarith
  have hpyth : ∀ v : E, basinLoss a δ v = basinLoss a δ v_star + S * ‖v - v_star‖ ^ 2 := by
    intro v
    unfold basinLoss
    have hterm : ∀ i : ι, ‖a i • v - δ i‖ ^ 2 =
        ‖a i • v_star - δ i‖ ^ 2 + 2 * ⟪a i • v_star - δ i, a i • (v - v_star)⟫ +
        (a i) ^ 2 * ‖v - v_star‖ ^ 2 := by
      intro i
      have hsplit : a i • v - δ i = (a i • v_star - δ i) + a i • (v - v_star) := by
        rw [smul_sub]; abel
      rw [hsplit, norm_add_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    simp_rw [hterm, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
    rw [hcross (v - v_star), mul_zero, add_zero]
  have hmin : ∀ v : E, basinLoss a δ v_star ≤ basinLoss a δ v ∧
      (basinLoss a δ v = basinLoss a δ v_star ↔ v = v_star) := by
    intro v
    rw [hpyth v]
    constructor
    · linarith [mul_nonneg (le_of_lt hS) (sq_nonneg ‖v - v_star‖)]
    · constructor
      · intro heq
        have hzero : S * ‖v - v_star‖ ^ 2 = 0 := by linarith
        have hnorm0 : ‖v - v_star‖ ^ 2 = 0 := (mul_eq_zero.mp hzero).resolve_left hS_ne
        have hsub0 : v - v_star = 0 := norm_eq_zero.mp (sq_eq_zero_iff.mp hnorm0)
        exact sub_eq_zero.mp hsub0
      · intro hv; subst hv; simp
  have htan_orth : ⟪v_tan, c_k⟫ = 0 := inner_tangentProj_eq_zero hc
  have htan_pyth : ∀ v : E, ⟪v, c_k⟫ = 0 →
      basinLoss a δ v = basinLoss a δ v_tan + S * ‖v - v_tan‖ ^ 2 := by
    intro v hv_orth
    have hdiff_split : v - v_star = (v - v_tan) + (-⟪v_star, c_k⟫) • c_k := by
      change v - v_star = (v - (v_star - ⟪v_star, c_k⟫ • c_k)) + (-⟪v_star, c_k⟫) • c_k
      rw [neg_smul]; abel
    have horth_inner : ⟪v - v_tan, (-⟪v_star, c_k⟫) • c_k⟫ = 0 := by
      rw [inner_smul_right, inner_sub_left, hv_orth, htan_orth, sub_self, mul_zero]
    have hnorm_split : ‖v - v_star‖ ^ 2 = ‖v - v_tan‖ ^ 2 + ‖(-⟪v_star, c_k⟫) • c_k‖ ^ 2 := by
      rw [hdiff_split, norm_add_sq_real, horth_inner]; ring
    have hvtan_diff : v_tan - v_star = (-⟪v_star, c_k⟫) • c_k := by
      change (v_star - ⟪v_star, c_k⟫ • c_k) - v_star = (-⟪v_star, c_k⟫) • c_k
      rw [neg_smul]; abel
    rw [hpyth v, hpyth v_tan, hvtan_diff, hnorm_split]
    ring
  have htan_min : ∀ v : E, ⟪v, c_k⟫ = 0 →
      basinLoss a δ v_tan ≤ basinLoss a δ v ∧
      (basinLoss a δ v = basinLoss a δ v_tan ↔ v = v_tan) := by
    intro v hv_orth
    rw [htan_pyth v hv_orth]
    constructor
    · linarith [mul_nonneg (le_of_lt hS) (sq_nonneg ‖v - v_tan‖)]
    · constructor
      · intro heq
        have hzero : S * ‖v - v_tan‖ ^ 2 = 0 := by linarith
        have hnorm0 : ‖v - v_tan‖ ^ 2 = 0 := (mul_eq_zero.mp hzero).resolve_left hS_ne
        have hsub0 : v - v_tan = 0 := norm_eq_zero.mp (sq_eq_zero_iff.mp hnorm0)
        exact sub_eq_zero.mp hsub0
      · intro hv; subst hv; simp
  exact ⟨hpyth, hmin, htan_orth, htan_pyth, htan_min⟩

/-- **Corollary 1c' — Joint `M`-Basin Optimality under Disjoint Hard-Cone Supports.**
    When every sample `i` activates at most its assigned basin `assign i : Fin M` (with `φ = 0` on
    all `j ≠ assign i`) and every basin has positive activation energy, the per-basin analytical
    drifts jointly and uniquely minimize the full `M`-basin MLP squared loss `jointBasinMLPLoss`. -/
theorem joint_disjoint_cone_basinMLP_optimality {M : ℕ} {ι : Type*} [Fintype ι] [DecidableEq ι]
    (φ : ℝ → ℝ) (τ : ℝ) (hφ : ∀ s : ℝ, s ≤ τ → φ s = 0)
    (c u : Fin M → E) (x δ : ι → E) (assign : ι → Fin M)
    (hdisj : ∀ i : ι, ∀ j : Fin M, j ≠ assign i → ⟪c j, x i⟫ ≤ τ)
    (hS : ∀ k : Fin M, 0 < ∑ i : {i : ι // assign i = k}, (φ ⟪c k, x i.1⟫ * ⟪u k, x i.1⟫) ^ 2) :
    let a_k : (k : Fin M) → {i : ι // assign i = k} → ℝ :=
      fun k i => φ ⟪c k, x i.1⟫ * ⟪u k, x i.1⟫
    let v_star : Fin M → E := fun k => analyticalBasinDrift (a_k k) (fun i => δ i.1)
    ∀ v : Fin M → E,
      jointBasinMLPLoss φ c u v x δ =
        jointBasinMLPLoss φ c u v_star x δ +
          ∑ k : Fin M, (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) * ‖v k - v_star k‖ ^ 2 ∧
      (jointBasinMLPLoss φ c u v_star x δ ≤ jointBasinMLPLoss φ c u v x δ ∧
        (jointBasinMLPLoss φ c u v x δ = jointBasinMLPLoss φ c u v_star x δ ↔ v = v_star)) := by
  intro a_k v_star v
  have hdecomp : ∀ w : Fin M → E,
      jointBasinMLPLoss φ c u w x δ =
        ∑ k : Fin M, basinLoss (a_k k) (fun i => δ i.1) (w k) := by
    intro w
    unfold jointBasinMLPLoss basinLoss
    rw [← Finset.sum_fiberwise_of_maps_to (g := assign) (fun i _ => Finset.mem_univ (assign i))]
    refine Finset.sum_congr rfl (fun k _ => ?_)
    have h1 : ∀ i : {i : ι // assign i = k},
        ‖basinMLPField φ c u w (x i.1) - δ i.1‖ ^ 2 = ‖a_k k i • w k - δ i.1‖ ^ 2 := by
      intro i
      have hloc := basinMLP_cone_localization φ τ hφ c u w (x i.1) k
        (fun j hjk => hdisj i.1 j (by rw [i.2]; exact hjk))
      rw [hloc]
    rw [Finset.sum_subtype (Finset.univ.filter (fun i => assign i = k))
          (p := fun i => assign i = k) (fun _ => by simp)
          (fun i => ‖basinMLPField φ c u w (x i) - δ i‖ ^ 2)]
    exact Finset.sum_congr rfl (fun i _ => h1 i)
  have hper : ∀ k : Fin M,
      basinLoss (a_k k) (fun i => δ i.1) (v k) =
        basinLoss (a_k k) (fun i => δ i.1) (v_star k) +
          (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) * ‖v k - v_star k‖ ^ 2 := by
    intro k
    -- Reuse Theorem 1c's exact Pythagorean identity (supplying arbitrary dummy unit vector? No: prove directly via 1c on a_k, δ_k)
    have hS_ne : (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) ≠ 0 := ne_of_gt (hS k)
    have hcross : ∀ w : E, ∑ i : {i : ι // assign i = k},
        ⟪a_k k i • v_star k - δ i.1, a_k k i • w⟫ = 0 := by
      intro w
      have h1 : ∀ i : {i : ι // assign i = k},
          ⟪a_k k i • v_star k - δ i.1, a_k k i • w⟫ =
            (a_k k i) ^ 2 * ⟪v_star k, w⟫ - ⟪a_k k i • δ i.1, w⟫ := by
        intro i
        rw [inner_sub_left, inner_smul_left, inner_smul_right, inner_smul_right, inner_smul_left]
        simp only [conj_trivial]; ring
      simp_rw [h1, Finset.sum_sub_distrib, ← Finset.sum_mul, ← sum_inner]
      have hvs : ⟪v_star k, w⟫ =
          (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2)⁻¹ *
            ⟪∑ i : {i : ι // assign i = k}, a_k k i • δ i.1, w⟫ := by
        change ⟪(∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2)⁻¹ •
          ∑ i : {i : ι // assign i = k}, a_k k i • δ i.1, w⟫ = _
        rw [inner_smul_left]; simp
      rw [hvs, ← mul_assoc, mul_inv_cancel₀ hS_ne, one_mul, sub_self]
    unfold basinLoss
    have hterm : ∀ i : {i : ι // assign i = k},
        ‖a_k k i • v k - δ i.1‖ ^ 2 =
          ‖a_k k i • v_star k - δ i.1‖ ^ 2 +
            2 * ⟪a_k k i • v_star k - δ i.1, a_k k i • (v k - v_star k)⟫ +
            (a_k k i) ^ 2 * ‖v k - v_star k‖ ^ 2 := by
      intro i
      have hsplit : a_k k i • v k - δ i.1 =
          (a_k k i • v_star k - δ i.1) + a_k k i • (v k - v_star k) := by
        rw [smul_sub]; abel
      rw [hsplit, norm_add_sq_real, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    simp_rw [hterm, Finset.sum_add_distrib, ← Finset.mul_sum, ← Finset.sum_mul]
    rw [hcross (v k - v_star k), mul_zero, add_zero]
  have hsum_eq :
      jointBasinMLPLoss φ c u v x δ =
        jointBasinMLPLoss φ c u v_star x δ +
          ∑ k : Fin M, (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) * ‖v k - v_star k‖ ^ 2 := by
    rw [hdecomp v, hdecomp v_star, ← Finset.sum_add_distrib]
    exact Finset.sum_congr rfl (fun k _ => hper k)
  refine ⟨hsum_eq, ?_, ?_⟩
  · rw [hsum_eq]
    have hnn : 0 ≤ ∑ k : Fin M,
        (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) * ‖v k - v_star k‖ ^ 2 :=
      Finset.sum_nonneg (fun k _ => mul_nonneg (le_of_lt (hS k)) (sq_nonneg _))
    linarith
  · constructor
    · intro heq
      rw [hsum_eq] at heq
      have hsum0 : ∑ k : Fin M,
          (∑ i : {i : ι // assign i = k}, (a_k k i) ^ 2) * ‖v k - v_star k‖ ^ 2 = 0 := by linarith
      have hall0 := (Finset.sum_eq_zero_iff_of_nonneg (fun k _ =>
        mul_nonneg (le_of_lt (hS k)) (sq_nonneg ‖v k - v_star k‖))).mp hsum0
      funext k
      have hk0 := hall0 k (Finset.mem_univ k)
      have hnorm0 : ‖v k - v_star k‖ ^ 2 = 0 := (mul_eq_zero.mp hk0).resolve_left (ne_of_gt (hS k))
      exact sub_eq_zero.mp (norm_eq_zero.mp (sq_eq_zero_iff.mp hnorm0))
    · intro hv; subst hv; rfl

/-- **Theorem 1d — Unconditional Non-Singularity & Sphere Landing of Tangent-Projected Basin MLP.**
    For unit `x` (`‖x‖ = 1`), any `η : ℝ`, and `v_tan := tangentProj x (basinMLPField φ c u v x)`:
    `‖x + η v_tan‖² = 1 + η²‖v_tan‖² ≥ 1 > 0`, `‖shellProj 1 (x + η v_tan)‖ = 1`, and strict
    northern-hemisphere alignment `⟪shellProj 1 (x + η v_tan), x⟫ = 1 / ‖x + η v_tan‖ > 0`.
    *(Holds for any tangent-projected vector; first-order retraction `DR_x(0) = id` is not claimed.)* -/
theorem basinMLP_tangent_projection_nonsingular {M : ℕ} (φ : ℝ → ℝ)
    (c u v : Fin M → E) (x : E) (hx : ‖x‖ = 1) (η : ℝ) :
    let F := basinMLPField φ c u v x
    let v_tan := tangentProj x F
    let y := x + η • v_tan
    ⟪v_tan, x⟫ = 0 ∧
    ‖y‖ ^ 2 = 1 + η ^ 2 * ‖v_tan‖ ^ 2 ∧
    1 ≤ ‖y‖ ∧
    ‖shellProj 1 y‖ = 1 ∧
    ⟪shellProj 1 y, x⟫ = 1 / ‖y‖ ∧
    0 < ⟪shellProj 1 y, x⟫ := by
  intro F v_tan y
  have horth : ⟪v_tan, x⟫ = 0 := inner_tangentProj_eq_zero hx
  have horth_rev : ⟪x, η • v_tan⟫ = 0 := by
    rw [inner_smul_right, real_inner_comm, horth, mul_zero]
  have hsq : ‖y‖ ^ 2 = 1 + η ^ 2 * ‖v_tan‖ ^ 2 := by
    change ‖x + η • v_tan‖ ^ 2 = _
    rw [norm_add_sq_real, hx, horth_rev, norm_smul, Real.norm_eq_abs, mul_pow, sq_abs]
    ring
  have h1le_sq : (1 : ℝ) ^ 2 ≤ ‖y‖ ^ 2 := by
    rw [hsq]; nlinarith [sq_nonneg η, sq_nonneg ‖v_tan‖]
  have h1le : 1 ≤ ‖y‖ := by nlinarith [norm_nonneg y]
  have hy_ne : y ≠ 0 := by
    intro h0; rw [h0, norm_zero] at h1le; linarith
  have hproj_norm : ‖shellProj 1 y‖ = 1 := norm_shellProj one_pos hy_ne
  have hy_pos : 0 < ‖y‖ := lt_of_lt_of_le one_pos h1le
  have hinner_yx : ⟪y, x⟫ = 1 := by
    change ⟪x + η • v_tan, x⟫ = 1
    rw [inner_add_left, inner_smul_left, real_inner_self_eq_norm_sq, hx, horth]; simp
  have hproj_inner : ⟪shellProj 1 y, x⟫ = 1 / ‖y‖ := by
    unfold shellProj; rw [inner_smul_left, hinner_yx]; simp
  exact ⟨horth, hsq, h1le, hproj_norm, hproj_inner, by rw [hproj_inner]; exact div_pos one_pos hy_pos⟩

end Family1BasinMLP

/-! ## Family 2: 3-Body / Local-Basin vs. Affine 4-Corner XOR Separation & `SpineTriad` Weld -/

section Family2SeparationAndTriadWeld

abbrev E3 := EuclideanSpace ℝ (Fin 3)

noncomputable def e3 (i : Fin 3) : E3 := EuclideanSpace.single i (1 : ℝ)

lemma inner_e3 (i : Fin 3) (x : E3) : ⟪e3 i, x⟫ = x i := by
  unfold e3; rw [EuclideanSpace.inner_single_left]; simp

lemma e3_apply (i j : Fin 3) : (e3 i) j = if j = i then (1 : ℝ) else 0 := by
  unfold e3
  by_cases h : j = i
  · subst h; simp
  · simp [h]

/-- Hard-threshold cone ReLU gate with threshold `τ = 1/2`. -/
noncomputable def coneGateHalf (s : ℝ) : ℝ := max 0 (s - 1 / 2)

lemma coneGateHalf_zero_of_le {s : ℝ} (hs : s ≤ 1 / 2) : coneGateHalf s = 0 := by
  unfold coneGateHalf; exact max_eq_left (by linarith)

/-- Four normalized unit-sphere XOR corners `(±e₀ ± e₁) / √2` in `E3`. -/
noncomputable def xorCornersUnit : Fin 4 → E3 :=
  let s2 : ℝ := (Real.sqrt 2)⁻¹
  ![s2 • (e3 0 + e3 1), s2 • (-(e3 0) - e3 1), s2 • (e3 0 - e3 1), s2 • (-(e3 0) + e3 1)]

/-- Real-embedded complex oscillator state (`realOsc3 x` lies on the unit-modulus oscillator
    manifold iff `∀ i, |x i| = 1`, e.g. binary spin states `x ∈ {±1}³`). -/
def realOsc3 (x : E3) : Fin 3 → ℂ := fun i => (x i : ℂ)

/-- Single unit triad `(2, 0, 1)` implementing `w₀ * w₁ → w₂` in `SpineTriad`. -/
def singleUnitTriad : Unit → Fin 3 × Fin 3 × Fin 3 := fun _ => (2, 0, 1)

/-- **Theorem 2 — Full Affine 4-Corner XOR Impossibility, Matched-Scale 1-Neuron Bilinear GLU &
    4-Basin Hard-Cone Solutions, and Exact `SpineTriad` Target-Slot Weld (`root := .rooted`).**
    Evaluates ALL three models (a, b, c) on the EXACT SAME 4 unit corners `xorCornersUnit 0..3`:
    (a) NO affine map `x ↦ A x + b` (`A : E3 →ₗ[ℝ] E3`, `b : E3`) solves the 4-corner XOR task;
    (b) 1-neuron bilinear GLU `basinMLPField id ![e₀] ![e₁] ![(2 : ℝ) • e₂]` solves all 4 unit corners;
    (c) 4-basin hard-cone MLP solves all 4 unit corners AND activates strictly one neuron per corner;
    (d) Exact complex equality on target output slot 2 with `SpineTriad.triForce` (`Spine Law A_T`):
        `triForce ... (realOsc3 x) 2 = ((x 0 * x 1 : ℝ) : ℂ)` (zero imaginary part; input slots 0, 1
        carry reciprocal reaction terms per `SpineTriad`). -/
theorem affine_xor_impossibility_and_triadic_basin_exact :
    let c4 := xorCornersUnit
    -- (a) Full affine 4-corner XOR impossibility on unit corners c4 0..3
    (¬ ∃ (A : E3 →ₗ[ℝ] E3) (b : E3),
      A (c4 0) + b = e3 2 ∧ A (c4 1) + b = e3 2 ∧
      A (c4 2) + b = -(e3 2) ∧ A (c4 3) + b = -(e3 2)) ∧
    -- (b) Exact 1-neuron bilinear GLU on the SAME unit corners c4 0..3
    (let F_bilin := basinMLPField id ![e3 0] ![e3 1] ![(2 : ℝ) • e3 2]
     F_bilin (c4 0) = e3 2 ∧ F_bilin (c4 1) = e3 2 ∧
     F_bilin (c4 2) = -(e3 2) ∧ F_bilin (c4 3) = -(e3 2)) ∧
    -- (c) Exact 4-basin hard-cone MLP on the SAME unit corners c4 0..3 + single-neuron activation
    (let v4 : Fin 4 → E3 := ![(2 : ℝ) • e3 2, (2 : ℝ) • e3 2, (-2 : ℝ) • e3 2, (-2 : ℝ) • e3 2]
     let F_loc := basinMLPField coneGateHalf c4 c4 v4
     (F_loc (c4 0) = e3 2 ∧ F_loc (c4 1) = e3 2 ∧
      F_loc (c4 2) = -(e3 2) ∧ F_loc (c4 3) = -(e3 2)) ∧
     (∀ k j : Fin 4, j ≠ k → coneGateHalf ⟪c4 j, c4 k⟫ = 0)) ∧
    -- (d) Exact complex equality on target output slot 2 with Living Mind `SpineTriad.triForce`
    --     and direct Spine Law `A_T` energy `SpineTriad.triEnergy` (roots node in `spineRootedObjects`)
    (∀ x : E3,
      SpineTriad.triForce (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 x) 2 =
        (((basinMLPField id ![e3 0] ![e3 1] ![e3 2] x) 2 : ℝ) : ℂ) ∧
      SpineTriad.triForce (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 x) 2 =
        ((x 0 * x 1 : ℝ) : ℂ) ∧
      SpineTriad.triEnergy (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 x) =
        -(x 2 * (x 0 * x 1))) := by
  intro c4
  set s2 : ℝ := (Real.sqrt 2)⁻¹
  have hs2_sq : s2 ^ 2 = 1 / 2 := by
    dsimp [s2]; rw [inv_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]; norm_num
  have hc_val : ∀ k : Fin 4, ∀ i : Fin 3, (c4 k) i =
      match k, i with
      | 0, 0 => s2 | 0, 1 => s2 | 0, 2 => 0
      | 1, 0 => -s2 | 1, 1 => -s2 | 1, 2 => 0
      | 2, 0 => s2 | 2, 1 => -s2 | 2, 2 => 0
      | 3, 0 => -s2 | 3, 1 => s2 | 3, 2 => 0 := by
    intro k i
    fin_cases k <;> fin_cases i <;> simp [c4, xorCornersUnit, e3_apply, s2]
  have hc01 : c4 0 + c4 1 = 0 := by
    ext i; change (c4 0) i + (c4 1) i = 0; fin_cases i <;> simp [hc_val]
  have hc23 : c4 2 + c4 3 = 0 := by
    ext i; change (c4 2) i + (c4 3) i = 0; fin_cases i <;> simp [hc_val]
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- (a) Affine 4-corner XOR impossibility: 2b = 2e₂ and 2b = -2e₂ => 4e₂ = 0!
    rintro ⟨A, b, h0, h1, h2, h3⟩
    have hpos : b + b = e3 2 + e3 2 := by
      have := congrArg₂ (· + ·) h0 h1
      have hA : A (c4 0) + A (c4 1) = 0 := by rw [← map_add, hc01, map_zero]
      calc b + b = (A (c4 0) + A (c4 1)) + (b + b) := by rw [hA, zero_add]
        _ = (A (c4 0) + b) + (A (c4 1) + b) := by abel
        _ = e3 2 + e3 2 := this
    have hneg : b + b = -(e3 2) + -(e3 2) := by
      have := congrArg₂ (· + ·) h2 h3
      have hA : A (c4 2) + A (c4 3) = 0 := by rw [← map_add, hc23, map_zero]
      calc b + b = (A (c4 2) + A (c4 3)) + (b + b) := by rw [hA, zero_add]
        _ = (A (c4 2) + b) + (A (c4 3) + b) := by abel
        _ = -(e3 2) + -(e3 2) := this
    have heq : e3 2 + e3 2 = -(e3 2) + -(e3 2) := hpos.symm.trans hneg
    have hcoord := congrArg (fun v : E3 => v 2) heq
    change (e3 2) 2 + (e3 2) 2 = -((e3 2) 2) + -((e3 2) 2) at hcoord
    rw [e3_apply 2 2] at hcoord
    simp at hcoord
    linarith
  · -- (b) 1-neuron bilinear GLU on c4 0..3
    intro F_bilin
    have hF : ∀ x : E3, F_bilin x = (2 * (x 0 * x 1)) • e3 2 := by
      intro x
      change ∑ j : Fin 1, (id ⟪![e3 0] j, x⟫ * ⟪![e3 1] j, x⟫) • ![(2 : ℝ) • e3 2] j = _
      simp [inner_e3, smul_smul, mul_comm]
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [hF, hc_val 0 0, hc_val 0 1]; dsimp only; have h1 : 2 * (s2 * s2) = 1 := by nlinarith [hs2_sq]
      rw [h1, one_smul]
    · rw [hF, hc_val 1 0, hc_val 1 1]; dsimp only; have h1 : 2 * (-s2 * -s2) = 1 := by nlinarith [hs2_sq]
      rw [h1, one_smul]
    · rw [hF, hc_val 2 0, hc_val 2 1]; dsimp only; have h1 : 2 * (s2 * -s2) = -1 := by nlinarith [hs2_sq]
      rw [h1, neg_one_smul]
    · rw [hF, hc_val 3 0, hc_val 3 1]; dsimp only; have h1 : 2 * (-s2 * s2) = -1 := by nlinarith [hs2_sq]
      rw [h1, neg_one_smul]
  · -- (c) 4-basin hard-cone MLP on c4 0..3 + single-neuron activation conjunct
    intro v4 F_loc
    have hin : ∀ a b : E3, ⟪a, b⟫ = a 0 * b 0 + a 1 * b 1 + a 2 * b 2 := by
      intro a b; rw [PiLp.inner_apply, Fin.sum_univ_three]; simp [mul_comm]
    have hdiag : ∀ k : Fin 4, ⟪c4 k, c4 k⟫ = 1 := by
      intro k; rw [hin]; fin_cases k <;> simp [hc_val] <;> nlinarith [hs2_sq]
    have hoff : ∀ j k : Fin 4, j ≠ k → ⟪c4 j, c4 k⟫ ≤ 1 / 2 := by
      intro j k hjk; rw [hin]
      fin_cases j <;> fin_cases k <;>
        first | exact absurd rfl hjk | (simp [hc_val]; try nlinarith [hs2_sq])
    have hgate1 : coneGateHalf 1 = 1 / 2 := by unfold coneGateHalf; norm_num
    have hloc_at : ∀ k : Fin 4, F_loc (c4 k) = (1 / 2 : ℝ) • v4 k := by
      intro k
      have h := basinMLP_cone_localization coneGateHalf (1 / 2)
        (fun s hs => coneGateHalf_zero_of_le hs) c4 c4 v4 (c4 k) k (fun j hjk => hoff j k hjk)
      change basinMLPField coneGateHalf c4 c4 v4 (c4 k) = _
      rw [h, hdiag k, hgate1, mul_one]
    refine ⟨⟨?_, ?_, ?_, ?_⟩, fun k j hjk => coneGateHalf_zero_of_le (hoff j k hjk)⟩ <;>
    · rw [hloc_at]; simp [v4, smul_smul]
  · -- (d) Exact complex target-slot equality with `SpineTriad.triForce` & `SpineTriad.triEnergy`
    intro x
    have htri : SpineTriad.triForce (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 x) 2 =
        ((x 0 * x 1 : ℝ) : ℂ) := by
      unfold SpineTriad.triForce singleUnitTriad realOsc3
      simp [Complex.ofReal_mul]
    have hbilin : (basinMLPField id ![e3 0] ![e3 1] ![e3 2] x) 2 = x 0 * x 1 := by
      change (∑ j : Fin 1, (id ⟪![e3 0] j, x⟫ * ⟪![e3 1] j, x⟫) • ![e3 2] j) 2 = _
      simp [inner_e3, e3_apply]
    have henergy : SpineTriad.triEnergy (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 x) =
        -(x 2 * (x 0 * x 1)) := by
      unfold SpineTriad.triEnergy SpineTriad.triTerm singleUnitTriad realOsc3
      simp; ring
    exact ⟨by rw [htri, hbilin], htri, henergy⟩

end Family2SeparationAndTriadWeld

/-! ## Family 3: Analytical Multi-Lag Transport Operator & Module 13 Contraction Bridge -/

section Family3MultiLagTransport

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- Single-lag analytical transport operator `T_P(x) = ∑_{i,j} P_{ij} ⟨Z_i, x⟩ Z_j`. -/
noncomputable def lagTransportOp {V : ℕ} (Z : Fin V → E) (P : Matrix (Fin V) (Fin V) ℝ) : E →ₗ[ℝ] E where
  toFun x := ∑ i : Fin V, ∑ j : Fin V, (P i j * ⟪Z i, x⟫) • Z j
  map_add' x y := by
    simp only [inner_add_right, mul_add, add_smul, Finset.sum_add_distrib]
  map_smul' r x := by
    simp only [inner_smul_right, RingHom.id_apply, Finset.smul_sum, smul_smul]
    refine Finset.sum_congr rfl (fun i _ => Finset.sum_congr rfl (fun j _ => ?_))
    ring_nf

/-- Genuine multi-lag sum operator `T(x) = ∑_{ℓ : Fin L} lagTransportOp Z (P ℓ) x`. -/
noncomputable def multiLagTransportOp {L V : ℕ} (Z : Fin V → E)
    (P : Fin L → Matrix (Fin V) (Fin V) ℝ) : E →ₗ[ℝ] E :=
  ∑ ℓ : Fin L, lagTransportOp Z (P ℓ)

/-- Squared Frobenius norm of a real matrix `P`. -/
def frobSq {V : ℕ} (P : Matrix (Fin V) (Fin V) ℝ) : ℝ :=
  ∑ i : Fin V, ∑ j : Fin V, (P i j) ^ 2

/-- Sum of per-lag Frobenius bounds `L_tot = ∑_ℓ √(frobSq (P ℓ))`. -/
noncomputable def multiLagFrobBound {L V : ℕ} (P : Fin L → Matrix (Fin V) (Fin V) ℝ) : ℝ :=
  ∑ ℓ : Fin L, Real.sqrt (frobSq (P ℓ))

lemma single_lag_frob_bound {V : ℕ} {Z : Fin V → E} (hZ : Orthonormal ℝ Z)
    (P : Matrix (Fin V) (Fin V) ℝ) (x : E) :
    ‖lagTransportOp Z P x‖ ≤ Real.sqrt (frobSq P) * ‖x‖ := by
  set c : Fin V → ℝ := fun j => ∑ i : Fin V, P i j * ⟪Z i, x⟫
  have hcoeff : lagTransportOp Z P x = ∑ j : Fin V, c j • Z j := by
    change ∑ i, ∑ j, (P i j * ⟪Z i, x⟫) • Z j = _
    rw [Finset.sum_comm]
    exact Finset.sum_congr rfl (fun j _ => Finset.sum_smul.symm)
  have hnorm_sq : ‖lagTransportOp Z P x‖ ^ 2 = ∑ j : Fin V, (c j) ^ 2 := by
    rw [hcoeff, ← real_inner_self_eq_norm_sq, sum_inner]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [inner_sum, Finset.sum_eq_single j]
    · rw [inner_smul_left, inner_smul_right, real_inner_self_eq_norm_sq, hZ.1 j]; simp [sq]
    · intro l _ hlj; rw [inner_smul_left, inner_smul_right, hZ.2 (Ne.symm hlj)]; simp
    · intro hj; exact absurd (Finset.mem_univ j) hj
  have hcs_j : ∀ j : Fin V, (c j) ^ 2 ≤
      (∑ i : Fin V, (P i j) ^ 2) * (∑ i : Fin V, ⟪Z i, x⟫ ^ 2) := fun j =>
    Finset.sum_mul_sq_le_sq_mul_sq Finset.univ (fun i => P i j) (fun i => ⟪Z i, x⟫)
  have hbessel : ∑ i : Fin V, ⟪Z i, x⟫ ^ 2 ≤ ‖x‖ ^ 2 := by
    simpa [Real.norm_eq_abs, sq_abs] using hZ.sum_inner_products_le x
  have hfrob_nn : 0 ≤ frobSq P :=
    Finset.sum_nonneg (fun i _ => Finset.sum_nonneg (fun j _ => sq_nonneg _))
  have hsq_le : ‖lagTransportOp Z P x‖ ^ 2 ≤ (Real.sqrt (frobSq P) * ‖x‖) ^ 2 := by
    rw [mul_pow, Real.sq_sqrt hfrob_nn, hnorm_sq]
    calc ∑ j : Fin V, (c j) ^ 2
        ≤ ∑ j : Fin V, (∑ i : Fin V, (P i j) ^ 2) * (∑ i : Fin V, ⟪Z i, x⟫ ^ 2) :=
          Finset.sum_le_sum (fun j _ => hcs_j j)
      _ = (∑ j : Fin V, ∑ i : Fin V, (P i j) ^ 2) * (∑ i : Fin V, ⟪Z i, x⟫ ^ 2) :=
          (Finset.sum_mul _ _ _).symm
      _ = frobSq P * (∑ i : Fin V, ⟪Z i, x⟫ ^ 2) := by unfold frobSq; rw [Finset.sum_comm]
      _ ≤ frobSq P * ‖x‖ ^ 2 := mul_le_mul_of_nonneg_left hbessel hfrob_nn
  nlinarith [norm_nonneg (lagTransportOp Z P x),
             mul_nonneg (Real.sqrt_nonneg (frobSq P)) (norm_nonneg x)]

/-- **Theorem 3a — Analytical Multi-Lag Transport: `O(D)` Covariance, Exact Row Action, and
    Triangle-Inequality Frobenius Lipschitz Bound.**
    *(Row action equals multi-lag conditional expectation whenever each `P ℓ` is row-stochastic;
    Frobenius bound is conservative relative to operator norm.)* -/
theorem multiLagTransport_covariance_rowAction_and_lipschitz {L V : ℕ}
    (Z : Fin V → E) (P : Fin L → Matrix (Fin V) (Fin V) ℝ) :
    -- (a) Exact O(D) weight-and-input covariance
    (∀ (R : E ≃ₗᵢ[ℝ] E) (x : E),
      multiLagTransportOp (fun i => R (Z i)) P (R x) = R (multiLagTransportOp Z P x)) ∧
    -- (b) Exact row action on orthonormal basis Z
    (Orthonormal ℝ Z → ∀ k : Fin V,
      multiLagTransportOp Z P (Z k) = ∑ ℓ : Fin L, ∑ j : Fin V, P ℓ k j • Z j) ∧
    -- (c) Explicit triangle-inequality Frobenius Lipschitz bound
    (Orthonormal ℝ Z → ∀ x y : E,
      ‖multiLagTransportOp Z P x - multiLagTransportOp Z P y‖ ≤
        multiLagFrobBound P * ‖x - y‖) := by
  refine ⟨?_, ?_, ?_⟩
  · intro R x
    unfold multiLagTransportOp
    simp only [LinearMap.sum_apply, map_sum]
    refine Finset.sum_congr rfl (fun ℓ _ => ?_)
    change ∑ i, ∑ j, (P ℓ i j * ⟪R (Z i), R x⟫) • R (Z j) =
      R (∑ i, ∑ j, (P ℓ i j * ⟪Z i, x⟫) • Z j)
    rw [map_sum]
    refine Finset.sum_congr rfl (fun i _ => ?_)
    rw [map_sum]
    refine Finset.sum_congr rfl (fun j _ => ?_)
    rw [R.inner_map_map, map_smul]
  · intro hZ k
    unfold multiLagTransportOp
    simp only [LinearMap.sum_apply]
    refine Finset.sum_congr rfl (fun ℓ _ => ?_)
    change ∑ i : Fin V, ∑ j : Fin V, (P ℓ i j * ⟪Z i, Z k⟫) • Z j = _
    rw [Finset.sum_eq_single k]
    · refine Finset.sum_congr rfl (fun j _ => ?_)
      rw [real_inner_self_eq_norm_sq, hZ.1 k]; simp
    · intro i _ hik
      refine Finset.sum_eq_zero (fun j _ => ?_)
      rw [hZ.2 hik, mul_zero, zero_smul]
    · intro hk; exact absurd (Finset.mem_univ k) hk
  · intro hZ x y
    rw [← map_sub]
    unfold multiLagTransportOp multiLagFrobBound
    simp only [LinearMap.sum_apply]
    calc ‖∑ ℓ : Fin L, lagTransportOp Z (P ℓ) (x - y)‖
        ≤ ∑ ℓ : Fin L, ‖lagTransportOp Z (P ℓ) (x - y)‖ := norm_sum_le _ _
      _ ≤ ∑ ℓ : Fin L, Real.sqrt (frobSq (P ℓ)) * ‖x - y‖ :=
          Finset.sum_le_sum (fun ℓ _ => single_lag_frob_bound hZ (P ℓ) (x - y))
      _ = (∑ ℓ : Fin L, Real.sqrt (frobSq (P ℓ))) * ‖x - y‖ := (Finset.sum_mul _ _ _).symm

/-- **Theorem 3b — Explicit Bridge to Module 13 (`prelude_anchored_banach_contraction`).**
    Whenever `Orthonormal ℝ Z`, `L_tot := multiLagFrobBound P ≤ 1`, and `lam * L_tot < 1 - 2 * lam`
    (`0 ≤ lam`), the prelude-anchored middle loop driven by `multiLagTransportOp Z P` has a UNIQUE
    fixed point `x* ∈ sphericalCap x_pre (1 - 2 * lam)` with geometric rate `(lam * L_tot / (1 - 2 * lam))^S`! -/
theorem multiLag_prelude_contraction_bridge [CompleteSpace E] {L V : ℕ}
    (Z : Fin V → E) (hZ : Orthonormal ℝ Z) (P : Fin L → Matrix (Fin V) (Fin V) ℝ)
    (x_pre : E) (hx_pre : ‖x_pre‖ = 1) (lam : ℝ) (hlam : 0 ≤ lam)
    (hL_le1 : multiLagFrobBound P ≤ 1)
    (hcontr : lam * multiLagFrobBound P < 1 - 2 * lam) :
    let L_tot := multiLagFrobBound P
    let ρ := lam * L_tot / (1 - 2 * lam)
    let cap := sphericalCap x_pre (1 - 2 * lam)
    let T := preludeLoopStep x_pre lam (multiLagTransportOp Z P)
    (0 ≤ ρ ∧ ρ < 1) ∧
    (∃! x_star : E, x_star ∈ cap ∧ T x_star = x_star) ∧
    (∃ x_star ∈ cap, T x_star = x_star ∧
      ∀ x ∈ cap, ∀ S : ℕ, ‖T^[S] x - x_star‖ ≤ ρ ^ S * ‖x - x_star‖) := by
  intro L_tot ρ cap T
  have hL_nn : 0 ≤ L_tot :=
    Finset.sum_nonneg (fun ℓ _ => Real.sqrt_nonneg _)
  have hball : ∀ x ∈ cap, ‖multiLagTransportOp Z P x‖ ≤ 1 := by
    intro x hx
    have hnorm1 : ‖x‖ = 1 := hx.1
    have hlip := (multiLagTransport_covariance_rowAction_and_lipschitz Z P).2.2 hZ x 0
    simp only [map_zero, sub_zero, hnorm1, mul_one] at hlip
    exact le_trans hlip hL_le1
  have hlip_cap : ∀ x ∈ cap, ∀ y ∈ cap,
      ‖multiLagTransportOp Z P x - multiLagTransportOp Z P y‖ ≤ L_tot * ‖x - y‖ :=
    fun x _ y _ => (multiLagTransport_covariance_rowAction_and_lipschitz Z P).2.2 hZ x y
  have hM13 := prelude_anchored_banach_contraction x_pre hx_pre hlam hL_nn hcontr
    (multiLagTransportOp Z P) hball hlip_cap
  dsimp only at hM13
  have hρ0 : 0 ≤ ρ := hM13.1.2.1
  have hρ1 : ρ < 1 := hM13.1.2.2
  have huniq : ∃! x_star : E, x_star ∈ cap ∧ T x_star = x_star := hM13.2.2.1
  obtain ⟨x_star, ⟨hxs_mem, hxs_fp⟩, _⟩ := huniq
  exact ⟨⟨hρ0, hρ1⟩, hM13.2.2.1, ⟨x_star, hxs_mem, hxs_fp,
    fun x hx S => (hM13.2.2.2 x_star hxs_mem hxs_fp x hx).2.1 S⟩⟩

end Family3MultiLagTransport

/-! ## Family 4: Exact Triadic & Combined Spine Equilibrium Propagation (`SpineTriad` + `SpineEP`) -/

section Family4TriadicEP

variable {n m : ℕ} {ι : Type*} [Fintype ι]

/-- Canonical complex representation of ANY upstream `Spine.State n` (`amp * e^{i·phase}`),
    defined directly from `Spine.State` with ZERO redefinition of the phase grid. -/
noncomputable def spineStateToComplex (s : Spine.State n) : Fin n → ℂ :=
  fun i => ((s i).amp : ℝ) * (⟨Real.Angle.cos (s i).phase, Real.Angle.sin (s i).phase⟩ : ℂ)

/-- Every site of `spineStateToComplex (SpineEP.gridState g)` has exact unit modulus `1`. -/
theorem norm_spineStateToComplex_gridState (g : Fin n → Fin m) (i : Fin n) :
    ‖spineStateToComplex (SpineEP.gridState g) i‖ = 1 := by
  unfold spineStateToComplex SpineEP.gridState
  simp only [NNReal.coe_one, Complex.ofReal_one, one_mul]
  rw [Complex.norm_def, Complex.normSq_mk]
  have hcs : Real.Angle.cos (((2 * Real.pi * ((g i : ℕ) : ℝ) / m : ℝ) : Real.Angle)) ^ 2 +
      Real.Angle.sin (((2 * Real.pi * ((g i : ℕ) : ℝ) / m : ℝ) : Real.Angle)) ^ 2 = 1 := by
    rw [Real.Angle.cos_coe, Real.Angle.sin_coe]
    exact Real.cos_sq_add_sin_sq _
  rw [← sq, ← sq, hcs, Real.sqrt_one]

/-- Triadic spine coherence utility on the exact upstream `SpineEP.gridState`:
    `u_T(κ_T, g) = -κ_T · H_T(T0, tri)(spineStateToComplex (gridState g))`. -/
noncomputable def triGridUtility (T0 : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n)
    (κ_T : ℝ) (g : Fin n → Fin m) : ℝ :=
  -(κ_T * SpineTriad.triEnergy T0 tri (spineStateToComplex (SpineEP.gridState g)))

/-- Combined pairwise (`A_H`) + triadic (`A_T`) spine utility evaluated on the EXACT SAME
    upstream `SpineEP.gridState g`. -/
noncomputable def combinedSpineGridUtility (K0 : Coupling (Fin n)) (κ_H : ℝ)
    (T0 : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (κ_T : ℝ) (g : Fin n → Fin m) : ℝ :=
  SpineEP.gridUtility K0 κ_H g + triGridUtility T0 tri κ_T g

/-- Real coupling scaling of `SpineTriad.triEnergy`. -/
theorem triEnergy_real_smul (c : ℝ) (T0 : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n)
    (w : Fin n → ℂ) :
    SpineTriad.triEnergy (fun τ => (c : ℂ) * T0 τ) tri w =
      c * SpineTriad.triEnergy T0 tri w := by
  unfold SpineTriad.triEnergy SpineTriad.triTerm
  have hterm : ∀ τ : ι,
      (c : ℂ) * T0 τ * (starRingEnd ℂ) (w (tri τ).1) * w (tri τ).2.1 * w (tri τ).2.2 =
      (c : ℂ) * (T0 τ * (starRingEnd ℂ) (w (tri τ).1) * w (tri τ).2.1 * w (tri τ).2.2) := by
    intro τ; ring
  simp_rw [hterm, ← Finset.mul_sum, Complex.re_ofReal_mul]
  ring

/-- **Theorem 4 — Exact Triadic & Combined Spine Equilibrium Propagation (`root := .rooted`).**
    Evaluates BOTH `Spine.energy` (`A_H`) and `SpineTriad.triEnergy` (`A_T`) on the exact same
    upstream `SpineEP.gridState`, proving:
    (a) `triGridUtility T0 tri κ g = -(triEnergy (κ • T0) tri (spineStateToComplex (gridState g)))`
        (native coupling identification via `triEnergy_real_smul`);
    (b) Pure triadic organ `A_T` finite-temperature EP: BOTH `κ`-side `HasDerivAt`, explicit
        `λ`-side `HasDerivAt` (`gibbsTilt_hasDerivAt`), AND exact `β * gibbsCov` equality;
    (c) Combined `A_H + A_T` finite-temperature EP along BOTH `κ_T` (fixing `κ_H`) AND `κ_H`
        (fixing `κ_T`), with explicit `λ`-side `HasDerivAt` and `β * gibbsCov` receipts! -/
theorem ep_on_triadic_and_combined_spine_grid [NeZero m] (β : ℝ)
    (K0 : Coupling (Fin n)) (κ_H0 : ℝ)
    (T0 : ι → ℂ) (tri : ι → Fin n × Fin n × Fin n) (κ_T0 : ℝ)
    (L : (Fin n → Fin m) → ℝ) :
    let E_T : (Fin n → Fin m) → ℝ :=
      fun g => -(SpineTriad.triEnergy T0 tri (spineStateToComplex (SpineEP.gridState g)))
    let E_H : (Fin n → Fin m) → ℝ :=
      fun g => -(Spine.energy K0 (SpineEP.gridState g))
    -- (a) Exact native coupling identification via triEnergy_real_smul
    (∀ (κ : ℝ) (g : Fin n → Fin m), triGridUtility T0 tri κ g =
      -(SpineTriad.triEnergy (fun τ => (κ : ℂ) * T0 τ) tri
        (spineStateToComplex (SpineEP.gridState g)))) ∧
    -- (b) Pure triadic organ EP (κ-side, explicit λ-side HasDerivAt, and β·Cov equality)
    (HasDerivAt (fun κ => gibbsMeanOf β (triGridUtility T0 tri κ) L)
        (β * gibbsCov β (triGridUtility T0 tri κ_T0) L E_T) κ_T0 ∧
     HasDerivAt (fun lam => gibbsMeanOf β (fun g => triGridUtility T0 tri κ_T0 g - lam * L g) E_T)
        (-(β * gibbsCov β (triGridUtility T0 tri κ_T0) L E_T)) 0 ∧
     HasDerivAt (fun κ => gibbsMeanOf β (triGridUtility T0 tri κ) L)
        (-(deriv (fun lam => gibbsMeanOf β
          (fun g => triGridUtility T0 tri κ_T0 g - lam * L g) E_T) 0)) κ_T0) ∧
    -- (c) Combined A_H + A_T spine EP along κ_T (holding κ_H0 fixed)
    (HasDerivAt (fun κ_T => gibbsMeanOf β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T) L)
        (β * gibbsCov β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_T) κ_T0 ∧
     HasDerivAt (fun lam => gibbsMeanOf β
        (fun g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0 g - lam * L g) E_T)
        (-(β * gibbsCov β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_T)) 0 ∧
     HasDerivAt (fun κ_T => gibbsMeanOf β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T) L)
        (-(deriv (fun lam => gibbsMeanOf β
          (fun g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0 g - lam * L g) E_T) 0)) κ_T0) ∧
    -- (d) Combined A_H + A_T spine EP along κ_H (holding κ_T0 fixed)
    (HasDerivAt (fun κ_H => gibbsMeanOf β (combinedSpineGridUtility K0 κ_H T0 tri κ_T0) L)
        (β * gibbsCov β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_H) κ_H0 ∧
     HasDerivAt (fun lam => gibbsMeanOf β
        (fun g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0 g - lam * L g) E_H)
        (-(β * gibbsCov β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_H)) 0 ∧
     HasDerivAt (fun κ_H => gibbsMeanOf β (combinedSpineGridUtility K0 κ_H T0 tri κ_T0) L)
        (-(deriv (fun lam => gibbsMeanOf β
          (fun g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0 g - lam * L g) E_H) 0)) κ_H0) := by
  intro E_T E_H
  have hdu_T : ∀ g, HasDerivAt (fun κ => triGridUtility T0 tri κ g) (E_T g) κ_T0 := by
    intro g; unfold triGridUtility
    have h := ((hasDerivAt_id κ_T0).mul_const
      (SpineTriad.triEnergy T0 tri (spineStateToComplex (SpineEP.gridState g)))).neg
    convert h using 1; simp [E_T]
  have hdu_combT : ∀ g,
      HasDerivAt (fun κ_T => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T g) (E_T g) κ_T0 := by
    intro g; unfold combinedSpineGridUtility triGridUtility
    have h1 := hasDerivAt_const κ_T0 (SpineEP.gridUtility K0 κ_H0 g)
    have h2 := ((hasDerivAt_id κ_T0).mul_const
      (SpineTriad.triEnergy T0 tri (spineStateToComplex (SpineEP.gridState g)))).neg
    convert h1.add h2 using 1; simp [E_T]
  have hdu_combH : ∀ g,
      HasDerivAt (fun κ_H => combinedSpineGridUtility K0 κ_H T0 tri κ_T0 g) (E_H g) κ_H0 := by
    intro g; unfold combinedSpineGridUtility SpineEP.gridUtility
    have h1 := ((hasDerivAt_id κ_H0).mul_const (Spine.energy K0 (SpineEP.gridState g))).neg
    have h2 := hasDerivAt_const κ_H0 (triGridUtility T0 tri κ_T0 g)
    convert h1.add h2 using 1; simp [E_H]
  refine ⟨fun κ g => by unfold triGridUtility; rw [triEnergy_real_smul], ?_, ?_, ?_⟩
  · refine ⟨gibbsLossGrad_hasDerivAt β (triGridUtility T0 tri) E_T L κ_T0 hdu_T, ?_,
            finiteTempEP β (triGridUtility T0 tri) E_T L κ_T0 hdu_T⟩
    simpa [gibbsCov_symm] using gibbsTilt_hasDerivAt β (triGridUtility T0 tri κ_T0) L E_T
  · refine ⟨gibbsLossGrad_hasDerivAt β
              (fun κ_T g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T g) E_T L κ_T0 hdu_combT,
            ?_,
            finiteTempEP β
              (fun κ_T g => combinedSpineGridUtility K0 κ_H0 T0 tri κ_T g) E_T L κ_T0 hdu_combT⟩
    simpa [gibbsCov_symm] using
      gibbsTilt_hasDerivAt β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_T
  · refine ⟨gibbsLossGrad_hasDerivAt β
              (fun κ_H g => combinedSpineGridUtility K0 κ_H T0 tri κ_T0 g) E_H L κ_H0 hdu_combH,
            ?_,
            finiteTempEP β
              (fun κ_H g => combinedSpineGridUtility K0 κ_H T0 tri κ_T0 g) E_H L κ_H0 hdu_combH⟩
    simpa [gibbsCov_symm] using
      gibbsTilt_hasDerivAt β (combinedSpineGridUtility K0 κ_H0 T0 tri κ_T0) L E_H

end Family4TriadicEP

/-! ## Family 5: Comprehensive Non-Vacuity Witness (ALL Families 1–4 & Nonzero EP Gradient) -/

section NonVacuityWitness

/-- **Theorem 5 — Module 14 Comprehensive Non-Vacuity Witness (`root := .rooted`).**
    Simultaneously witnesses EVERY family and sub-claim with concrete nontrivial instances:
    1. Family 1: 1a (`O(3)` negation isometry on `basinMLPField`), 1b (exact cone localization),
       1c (`v* = e₀ + e₁`, `v_tan = e₁`, losses `0` vs `2`, plus joint 2-basin disjoint-cone fit),
       1d (actual `basinMLPField` non-singular tangent projection `‖y‖² = 2`);
    2. Family 2: 2a–2d (affine 4-corner XOR impossibility, matched-scale bilinear GLU & 4-basin
       cone MLP with single-neuron activation, and `triForce ... 2 = (1 : ℂ)`);
    3. Family 3: scaled `1/3` cyclic shift `L = 1` (`L_tot = √3 / 3 < 1`, exact row action
       `(1/3) • e₁`) invoking Module 13's `multiLag_prelude_contraction_bridge` to produce a
       genuine unique fixed point `∃! x* ∈ sphericalCap (e3 0) (1/2)` with `ρ = (√3 / 3) / 2 < 1`;
    4. Family 4: `n = 3, m = 4` zero-diagonal coupling `K0`, unit-modulus `spineStateToComplex`,
       `triEnergy = -1`, ALL 3 EP parts (4b, 4c, 4d), AND a concrete **strictly positive**
       `0 < gibbsCov` (on `L = E_T` with two distinct values `1` vs `-1`) witnessing a genuinely
       **nonzero** EP gradient! -/
theorem module14_nonvacuity_witness :
    -- Family 1 (1a, 1b direct 2-basin localization, 1c single + joint 2-basin, 1d actual basinMLPField)
    (let Rneg : E3 ≃ₗᵢ[ℝ] E3 := LinearIsometryEquiv.neg ℝ
     let c1 : Fin 1 → E3 := ![e3 0]
     let u1 : Fin 1 → E3 := ![e3 0]
     let v1 : Fin 1 → E3 := ![e3 1]
     let a : Fin 2 → ℝ := ![1, 1]
     let δ : Fin 2 → E3 := ![e3 0 + e3 1, e3 0 + e3 1]
     let v_s := analyticalBasinDrift a δ
     let v_t := tangentProj (e3 0) v_s
     basinMLPField id (fun j => Rneg (c1 j)) (fun j => Rneg (u1 j)) (fun j => Rneg (v1 j)) (Rneg (e3 0)) =
       Rneg (basinMLPField id c1 u1 v1 (e3 0)) ∧
     basinMLPField coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1] ![e3 2, -(e3 2)] (e3 0) = (1 / 2 : ℝ) • e3 2 ∧
     v_s = e3 0 + e3 1 ∧ v_t = e3 1 ∧ ⟪v_t, e3 0⟫ = 0 ∧
     basinLoss a δ v_s = 0 ∧ basinLoss a δ v_t = 2 ∧
     jointBasinMLPLoss coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1]
       ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] ![e3 0, e3 1] ![e3 2, -(e3 2)] = 0 ∧
     ‖e3 0 + (1 : ℝ) • tangentProj (e3 0) (basinMLPField id c1 u1 v1 (e3 0))‖ ^ 2 = 2) ∧
    -- Family 2 (2a, 2b, 2c, 2d concrete nonzero triForce = 1)
    (let c4 := xorCornersUnit
     (¬ ∃ (A : E3 →ₗ[ℝ] E3) (b : E3),
       A (c4 0) + b = e3 2 ∧ A (c4 1) + b = e3 2 ∧
       A (c4 2) + b = -(e3 2) ∧ A (c4 3) + b = -(e3 2)) ∧
     basinMLPField id ![e3 0] ![e3 1] ![(2 : ℝ) • e3 2] (c4 0) = e3 2 ∧
     (∀ j : Fin 4, j ≠ 0 → coneGateHalf ⟪c4 j, c4 0⟫ = 0) ∧
     SpineTriad.triForce (fun _ : Unit => (1 : ℂ)) singleUnitTriad (realOsc3 (e3 0 + e3 1)) 2 = (1 : ℂ)) ∧
    -- Family 3 (3a + 3b live Module 13 contraction bridge with L_tot = √(1/3) <= 1 & ρ < 1!)
    (let P1 : Fin 1 → Matrix (Fin 3) (Fin 3) ℝ :=
       fun _ => Matrix.of (fun i j => if j = i + 1 then (1 / 3 : ℝ) else 0)
     let L_tot := multiLagFrobBound P1
     Orthonormal ℝ e3 ∧ L_tot = Real.sqrt (1 / 3) ∧ L_tot ≤ 1 ∧
     (1 / 4 : ℝ) * L_tot / (1 - 2 * (1 / 4 : ℝ)) < 1 ∧
     multiLagTransportOp e3 P1 (e3 0) = (1 / 3 : ℝ) • e3 1 ∧
     (∃! x_star : E3, x_star ∈ sphericalCap (e3 0) (1 - 2 * (1 / 4 : ℝ)) ∧
       preludeLoopStep (e3 0) (1 / 4 : ℝ) (multiLagTransportOp e3 P1) x_star = x_star)) ∧
    -- Family 4 (unit modulus, triEnergy = -1, ALL 3 EP parts 4b/4c/4d, AND strictly nonzero EP derivative!)
    (let K0 : Coupling (Fin 3) := fun i j => if i = j then 0 else 1
     let T0 : Unit → ℂ := fun _ => 1
     let g0 : Fin 3 → Fin 4 := fun _ => 0
     let E_T : (Fin 3 → Fin 4) → ℝ :=
       fun g => -(SpineTriad.triEnergy T0 singleUnitTriad (spineStateToComplex (SpineEP.gridState g)))
     let E_H : (Fin 3 → Fin 4) → ℝ :=
       fun g => -(Spine.energy K0 (SpineEP.gridState g))
     (∀ i : Fin 3, ‖spineStateToComplex (SpineEP.gridState g0) i‖ = 1) ∧
     SpineTriad.triEnergy T0 singleUnitTriad (spineStateToComplex (SpineEP.gridState g0)) = -1 ∧
     0 < gibbsCov (1 : ℝ) (combinedSpineGridUtility K0 1 T0 singleUnitTriad 1) E_T E_T ∧
     HasDerivAt (fun κ => gibbsMeanOf (1 : ℝ) (triGridUtility T0 singleUnitTriad κ) E_T)
       (1 * gibbsCov (1 : ℝ) (triGridUtility T0 singleUnitTriad 1) E_T E_T) 1 ∧
     HasDerivAt (fun κ_T => gibbsMeanOf (1 : ℝ) (combinedSpineGridUtility K0 1 T0 singleUnitTriad κ_T) E_T)
       (1 * gibbsCov (1 : ℝ) (combinedSpineGridUtility K0 1 T0 singleUnitTriad 1) E_T E_T) 1 ∧
     HasDerivAt (fun κ_H => gibbsMeanOf (1 : ℝ) (combinedSpineGridUtility K0 κ_H T0 singleUnitTriad 1) E_T)
       (1 * gibbsCov (1 : ℝ) (combinedSpineGridUtility K0 1 T0 singleUnitTriad 1) E_T E_H) 1) := by
  have he_norm : ∀ i : Fin 3, ‖e3 i‖ = 1 := by intro i; unfold e3; simp
  have he_orth : Orthonormal ℝ e3 := by
    rw [orthonormal_iff_ite]
    intro i j; rw [inner_e3]; unfold e3
    by_cases h : j = i
    · subst h; simp
    · simp [Ne.symm h]
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Family 1 witness
    intro Rneg c1 u1 v1 a δ v_s v_t
    have hcov := basinMLP_orthogonal_covariance id c1 u1 v1 Rneg (e3 0)
    have hgate1 : coneGateHalf 1 = 1 / 2 := by unfold coneGateHalf; norm_num
    have h00 : ⟪e3 0, e3 0⟫ = 1 := by rw [real_inner_self_eq_norm_sq, he_norm 0]; norm_num
    have h11 : ⟪e3 1, e3 1⟫ = 1 := by rw [real_inner_self_eq_norm_sq, he_norm 1]; norm_num
    have h1b : basinMLPField coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1] ![e3 2, -(e3 2)] (e3 0) =
        (1 / 2 : ℝ) • e3 2 := by
      have hloc := basinMLP_cone_localization coneGateHalf (1 / 2)
        (fun s hs => coneGateHalf_zero_of_le hs) ![e3 0, e3 1] ![e3 0, e3 1] ![e3 2, -(e3 2)]
        (e3 0) 0 (by
          intro j hj; fin_cases j
          · exact absurd rfl hj
          · change ⟪e3 1, e3 0⟫ ≤ 1 / 2; rw [he_orth.2 (by decide : (1 : Fin 3) ≠ 0)]; norm_num)
      rw [hloc, Matrix.cons_val_zero, Matrix.cons_val_zero, h00, hgate1, mul_one]
    have h1b_alt : basinMLPField coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1]
        ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] (e3 0) = e3 2 := by
      have hloc := basinMLP_cone_localization coneGateHalf (1 / 2)
        (fun s hs => coneGateHalf_zero_of_le hs) ![e3 0, e3 1] ![e3 0, e3 1]
        ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] (e3 0) 0 (by
          intro j hj; fin_cases j
          · exact absurd rfl hj
          · change ⟪e3 1, e3 0⟫ ≤ 1 / 2; rw [he_orth.2 (by decide : (1 : Fin 3) ≠ 0)]; norm_num)
      rw [hloc, Matrix.cons_val_zero, Matrix.cons_val_zero, h00, hgate1, mul_one, smul_smul]; norm_num
    have h1b_alt2 : basinMLPField coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1]
        ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] (e3 1) = -(e3 2) := by
      have hloc := basinMLP_cone_localization coneGateHalf (1 / 2)
        (fun s hs => coneGateHalf_zero_of_le hs) ![e3 0, e3 1] ![e3 0, e3 1]
        ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] (e3 1) 1 (by
          intro j hj; fin_cases j
          · change ⟪e3 0, e3 1⟫ ≤ 1 / 2; rw [he_orth.2 (by decide : (0 : Fin 3) ≠ 1)]; norm_num
          · exact absurd rfl hj)
      rw [hloc, Matrix.cons_val_one, Matrix.cons_val_zero,
          Matrix.cons_val_one, Matrix.cons_val_zero, h11, hgate1, mul_one, smul_smul]; norm_num
    have hjoint : jointBasinMLPLoss coneGateHalf ![e3 0, e3 1] ![e3 0, e3 1]
        ![(2 : ℝ) • e3 2, (-2 : ℝ) • e3 2] ![e3 0, e3 1] ![e3 2, -(e3 2)] = 0 := by
      unfold jointBasinMLPLoss
      rw [Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_zero,
          Matrix.cons_val_one, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_zero,
          h1b_alt, h1b_alt2, sub_self, sub_self]
      simp
    have hS : ∑ i : Fin 2, (a i) ^ 2 = 2 := by simp [a, Fin.sum_univ_two]; norm_num
    have hvs : v_s = e3 0 + e3 1 := by
      change (∑ i : Fin 2, (a i) ^ 2)⁻¹ • ∑ i : Fin 2, a i • δ i = e3 0 + e3 1
      rw [hS]
      simp only [a, δ, Fin.sum_univ_two, Matrix.cons_val_zero, Matrix.cons_val_one, one_smul]
      module
    have hinner01 : ⟪e3 0 + e3 1, e3 0⟫ = 1 := by
      rw [inner_add_left, real_inner_self_eq_norm_sq, he_norm 0,
          he_orth.2 (by decide : (1 : Fin 3) ≠ 0)]
      norm_num
    have hvt : v_t = e3 1 := by
      change tangentProj (e3 0) v_s = e3 1
      rw [hvs]; unfold tangentProj; rw [hinner01, one_smul]; abel
    have hloss_s : basinLoss a δ v_s = 0 := by
      unfold basinLoss; rw [hvs]; simp [a, δ, Fin.sum_univ_two]
    have hloss_t : basinLoss a δ v_t = 2 := by
      unfold basinLoss; rw [hvt]; simp [a, δ, Fin.sum_univ_two, he_norm 0]; norm_num
    have hF_eval : basinMLPField id c1 u1 v1 (e3 0) = e3 1 := by
      unfold basinMLPField; simp [c1, u1, v1, he_norm 0]
    have hretract : ‖e3 0 + (1 : ℝ) • tangentProj (e3 0) (basinMLPField id c1 u1 v1 (e3 0))‖ ^ 2 = 2 := by
      rw [hF_eval]
      have htp : tangentProj (e3 0) (e3 1) = e3 1 := by
        unfold tangentProj; rw [he_orth.2 (by decide : (1 : Fin 3) ≠ 0)]; simp
      have hns := (basinMLP_tangent_projection_nonsingular id c1 u1 v1 (e3 0) (he_norm 0) 1).2.1
      rw [hF_eval, htp, he_norm 1] at hns
      rw [htp, hns]; norm_num
    exact ⟨hcov, h1b, hvs, hvt, inner_tangentProj_eq_zero (he_norm 0), hloss_s, hloss_t, hjoint, hretract⟩
  · -- Family 2 witness
    intro c4
    have h2 := affine_xor_impossibility_and_triadic_basin_exact
    have htri := (h2.2.2.2 (e3 0 + e3 1)).2.1
    have h0 : (e3 0 + e3 1) 0 = 1 := by change (e3 0) 0 + (e3 1) 0 = 1; rw [e3_apply, e3_apply]; simp
    have h1 : (e3 0 + e3 1) 1 = 1 := by change (e3 0) 1 + (e3 1) 1 = 1; rw [e3_apply, e3_apply]; simp
    rw [h0, h1, mul_one] at htri
    exact ⟨h2.1, h2.2.1.1, fun j hj => h2.2.2.1.2 0 j hj, htri⟩
  · -- Family 3 witness + live Module 13 Banach contraction bridge!
    intro P1 L_tot
    have hfrob : frobSq (P1 0) = 1 / 3 := by
      unfold frobSq P1; simp; norm_num
    have hL : L_tot = Real.sqrt (1 / 3) := by
      change ∑ ℓ : Fin 1, Real.sqrt (frobSq (P1 ℓ)) = _
      simp [hfrob]
    have hL_le1 : L_tot ≤ 1 := by
      rw [hL]; exact Real.sqrt_le_one.mpr (by norm_num)
    have hcontr : (1 / 4 : ℝ) * L_tot < 1 - 2 * (1 / 4 : ℝ) := by linarith
    have hshift : multiLagTransportOp e3 P1 (e3 0) = (1 / 3 : ℝ) • e3 1 := by
      rw [(multiLagTransport_covariance_rowAction_and_lipschitz e3 P1).2.1 he_orth 0]
      simp [P1]
    have hbridge := multiLag_prelude_contraction_bridge e3 he_orth P1 (e3 0) (he_norm 0)
      (1 / 4 : ℝ) (by norm_num) hL_le1 hcontr
    exact ⟨he_orth, hL, hL_le1, hbridge.1.2, hshift, hbridge.2.1⟩
  · -- Family 4 witness + ALL 3 EP parts (4b, 4c, 4d) + STRICTLY POSITIVE EP covariance!
    intro K0 T0 g0 E_T E_H
    have hunit : ∀ i : Fin 3, ‖spineStateToComplex (SpineEP.gridState g0) i‖ = 1 :=
      norm_spineStateToComplex_gridState g0
    have htri_val : SpineTriad.triEnergy T0 singleUnitTriad
        (spineStateToComplex (SpineEP.gridState g0)) = -1 := by
      unfold SpineTriad.triEnergy SpineTriad.triTerm singleUnitTriad spineStateToComplex
        SpineEP.gridState T0 g0
      simp
    -- Second grid point g1 where site 2 has phase π (Fin 4 index 2 => 2π*2/4 = π, cos π = -1, sin π = 0)
    -- giving triEnergy(g1) = +1 ≠ -1, hence E_T(g0) = 1 ≠ -1 = E_T(g1), so Var(E_T) = gibbsCov E_T E_T > 0!
    let g1 : Fin 3 → Fin 4 := fun i => if i = 2 then 2 else 0
    have hET0 : E_T g0 = 1 := by dsimp [E_T]; rw [htri_val]; norm_num
    have hET1 : E_T g1 = -1 := by
      dsimp [E_T]
      unfold SpineTriad.triEnergy SpineTriad.triTerm singleUnitTriad spineStateToComplex
        SpineEP.gridState T0 g1
      have hpi : (2 * Real.pi * 2 / 4 : ℝ) = Real.pi := by ring
      simp [Real.Angle.cos_coe, Real.Angle.sin_coe, hpi]
    have hcov_pos :
        0 < gibbsCov (1 : ℝ) (combinedSpineGridUtility K0 1 T0 singleUnitTriad 1) E_T E_T := by
      set u := combinedSpineGridUtility K0 1 T0 singleUnitTriad 1
      set μ := gibbsMeanOf (1 : ℝ) u E_T
      unfold gibbsCov gibbsMeanOf
      set Z := ∑ g : Fin 3 → Fin 4, Real.exp (1 * u g)
      have hZ_pos : 0 < Z :=
        Finset.sum_pos (fun g _ => Real.exp_pos _) Finset.univ_nonempty
      have hμ_def : μ = (∑ i : Fin 3 → Fin 4, E_T i * Real.exp (1 * u i)) / Z := rfl
      have hμZ : ∑ i : Fin 3 → Fin 4, E_T i * Real.exp (1 * u i) = μ * Z := by
        rw [hμ_def, div_mul_cancel₀ _ (ne_of_gt hZ_pos)]
      have hnum_eq :
          (∑ g : Fin 3 → Fin 4, ((E_T g - μ) * (E_T g - μ)) * Real.exp (1 * u g)) / Z =
          (∑ i : Fin 3 → Fin 4, (E_T i * E_T i) * Real.exp (1 * u i)) / Z - μ * μ := by
        have hsum : ∑ g : Fin 3 → Fin 4, ((E_T g - μ) * (E_T g - μ)) * Real.exp (1 * u g) =
            (∑ g : Fin 3 → Fin 4, (E_T g * E_T g) * Real.exp (1 * u g)) -
              2 * μ * (∑ g : Fin 3 → Fin 4, E_T g * Real.exp (1 * u g)) +
              μ * μ * Z := by
          have hexp : ∀ g : Fin 3 → Fin 4,
              ((E_T g - μ) * (E_T g - μ)) * Real.exp (1 * u g) =
                (E_T g * E_T g) * Real.exp (1 * u g) -
                  2 * μ * (E_T g * Real.exp (1 * u g)) +
                  μ * μ * Real.exp (1 * u g) := fun g => by ring
          simp_rw [hexp, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]; rfl
        rw [hsum, hμZ, add_div, sub_div, mul_div_cancel_right₀ _ (ne_of_gt hZ_pos)]
        have hmid : 2 * μ * (μ * Z) / Z = 2 * (μ * μ) := by
          have hfac : 2 * μ * (μ * Z) = (2 * (μ * μ)) * Z := by ring
          rw [hfac, mul_div_cancel_right₀ _ (ne_of_gt hZ_pos)]
        rw [hmid]; ring
      change 0 < (∑ i : Fin 3 → Fin 4, (E_T i * E_T i) * Real.exp (1 * u i)) / Z - μ * μ
      rw [← hnum_eq]
      apply div_pos _ hZ_pos
      have hne_or : (E_T g0 - μ) ≠ 0 ∨ (E_T g1 - μ) ≠ 0 := by
        by_contra hall
        push Not at hall
        linarith [hall.1, hall.2, hET0, hET1]
      rcases hne_or with hne0 | hne1
      · refine Finset.sum_pos' (fun g _ => mul_nonneg (mul_self_nonneg _) (le_of_lt (Real.exp_pos _)))
          ⟨g0, Finset.mem_univ g0, mul_pos (mul_self_pos.mpr hne0) (Real.exp_pos _)⟩
      · refine Finset.sum_pos' (fun g _ => mul_nonneg (mul_self_nonneg _) (le_of_lt (Real.exp_pos _)))
          ⟨g1, Finset.mem_univ g1, mul_pos (mul_self_pos.mpr hne1) (Real.exp_pos _)⟩
    have hep_all := ep_on_triadic_and_combined_spine_grid (m := 4) (1 : ℝ) K0 1 T0 singleUnitTriad 1 E_T
    exact ⟨hunit, htri_val, hcov_pos, hep_all.2.1.1, hep_all.2.2.1.1, hep_all.2.2.2.1⟩

end NonVacuityWitness

/-! ## Registered Foundation Nodes (All 10 Headline Theorems, 1-to-1 Parity) -/

section RegisteredNodes

def node_basinMLP_orthogonal_covariance : NodeMeta :=
  { decl := ``basinMLP_orthogonal_covariance,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ANALYTICAL LOCAL-BASIN GLU MLP O(D) WEIGHT-AND-INPUT COVARIANCE: for any orthogonal isometry R and any gate φ, rotating basin weights (c_j, u_j, v_j) and input x together commutes identically with basinMLPField",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); extends PlatonicProcrustes" }

def node_basinMLP_cone_localization : NodeMeta :=
  { decl := ``basinMLP_cone_localization,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HARD-CONE SPHERICAL LOCALIZATION (ZERO CROSS-BASIN INTERFERENCE): for hard-threshold gates vanishing for s ≤ τ (e.g. shifted ReLU; SiLU is approximate and not covered), basinMLPField collapses to the single resonant neuron k",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14)" }

def node_basinMLP_analytical_drift_optimality : NodeMeta :=
  { decl := ``basinMLP_analytical_drift_optimality,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ZERO-NN ANALYTICAL BASIN DRIFT VARIATIONAL OPTIMALITY (UNCONSTRAINED & TANGENT): exact Pythagorean identities prove v* = (∑ a_i²)⁻¹ ∑ a_i δ_i uniquely minimizes single-basin loss over E, and tangentProj c_k v* uniquely minimizes it over T_{c_k} S(E)",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14)" }

def node_joint_disjoint_cone_basinMLP_optimality : NodeMeta :=
  { decl := ``joint_disjoint_cone_basinMLP_optimality,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "JOINT M-BASIN ANALYTICAL MLP OPTIMALITY UNDER DISJOINT HARD-CONE SUPPORTS: when every sample activates at most one hard-cone basin, per-basin closed-form drifts v* jointly and uniquely minimize the full M-basin squared loss",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14)" }

def node_basinMLP_tangent_projection_nonsingular : NodeMeta :=
  { decl := ``basinMLP_tangent_projection_nonsingular,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNCONDITIONAL NON-SINGULARITY & SPHERE LANDING OF TANGENT-PROJECTED BASIN MLP: ‖x + η v_tan‖² = 1 + η²‖v_tan‖² ≥ 1 > 0 for all η, landing on S(E) in the strict northern hemisphere ⟪shellProj 1 y, x⟫ = 1/‖y‖ > 0",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); builds on PlatonicSubspaceGeometry.shellProj" }

def node_affine_xor_impossibility_and_triadic_basin_exact : NodeMeta :=
  { decl := ``affine_xor_impossibility_and_triadic_basin_exact,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "3-BODY / LOCAL-BASIN VS. AFFINE 4-CORNER XOR SEPARATION & SPINETRIAD TARGET-SLOT WELD: proves no affine map A x + b solves 4-corner unit XOR while matched-scale 1-neuron bilinear GLU and 4-basin hard-cone MLP (single active neuron) solve it exactly, and proves exact complex equality on target output slot 2 with SpineTriad.triForce AND SpineTriad.triEnergy = -(x 2 * (x 0 * x 1)) (Spine Law A_T; slots 0,1 carry reciprocal reaction terms)",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); rooted on SpineTriad" }

def node_multiLagTransport_covariance_rowAction_and_lipschitz : NodeMeta :=
  { decl := ``multiLagTransport_covariance_rowAction_and_lipschitz,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ANALYTICAL MULTI-LAG DIRECTED TRANSPORT OPERATOR: exact O(D) weight-and-input covariance, exact row action on orthonormal Z (conditional expectation when row-stochastic), and explicit triangle-inequality Frobenius Lipschitz bound",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14)" }

def node_multiLag_prelude_contraction_bridge : NodeMeta :=
  { decl := ``multiLag_prelude_contraction_bridge,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "MULTI-LAG TRANSPORT BRIDGE TO MODULE 13 PRELUDE-ANCHORED BANACH CONTRACTION: when orthonormal Z and multiLagFrobBound P ≤ 1 satisfy λ L_tot < 1 - 2λ, preludeLoopStep driven by multiLagTransportOp has a unique fixed point in sphericalCap with geometric rate (λ L_tot / (1-2λ))^S",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); invokes PreludeAnchoredMiddleLoop.prelude_anchored_banach_contraction" }

def node_ep_on_triadic_and_combined_spine_grid : NodeMeta :=
  { decl := ``ep_on_triadic_and_combined_spine_grid,
    rung := 0, kind := .proven, root := .rooted,
    imports := ["SCOPE: finite m-angle phase grid and exact Gibbs averages (matching SpineEP.lean); does not claim continuum Langevin convergence"],
    title := "TRIADIC & COMBINED SPINE EQUILIBRIUM PROPAGATION (A_H + A_T): defines spineStateToComplex directly from Spine.State (exact unit modulus on SpineEP.gridState), proves native κ-scaling via triEnergy_real_smul, and proves exact finite-temperature EP (κ-side, explicit λ-side HasDerivAt, and β·Cov) for pure A_T and combined A_H + A_T along both κ_T and κ_H",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); rooted on SpineTriad, Spine, SpineEP & FiniteTempEP" }

def node_module14_nonvacuity_witness : NodeMeta :=
  { decl := ``module14_nonvacuity_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "MODULE 14 COMPREHENSIVE NON-VACUITY WITNESS (ALL FAMILIES 1–4 + ALL 3 EP PARTS + NONZERO EP GRADIENT): concrete O(3) negation covariance, 2-basin hard-cone localization, v*=(1,1,0) vs v_tan=(0,1,0) losses 0 vs 2, joint 2-basin loss 0, actual basinMLPField retract ‖y‖²=2, affine XOR + single-neuron cone + triForce=1, L_tot=√(1/3)≤1 with ρ<1 live Module 13 unique fixed-point witness, and zero-diag Fin 3 → Fin 4 triEnergy=-1 with all 3 EP derivatives (4b, 4c, 4d) and strictly positive gibbsCov > 0",
    paper := "Coherence Lattice Gate 21 Analytical Transformer Stack (Module 14); rooted on SpineTriad, Spine, SpineEP, FiniteTempEP & PreludeAnchoredMiddleLoop" }

end RegisteredNodes

end Foundation.Rung0.AnalyticalBasinMLP

#print axioms Foundation.Rung0.AnalyticalBasinMLP.basinMLP_orthogonal_covariance
#print axioms Foundation.Rung0.AnalyticalBasinMLP.basinMLP_cone_localization
#print axioms Foundation.Rung0.AnalyticalBasinMLP.basinMLP_analytical_drift_optimality
#print axioms Foundation.Rung0.AnalyticalBasinMLP.joint_disjoint_cone_basinMLP_optimality
#print axioms Foundation.Rung0.AnalyticalBasinMLP.basinMLP_tangent_projection_nonsingular
#print axioms Foundation.Rung0.AnalyticalBasinMLP.affine_xor_impossibility_and_triadic_basin_exact
#print axioms Foundation.Rung0.AnalyticalBasinMLP.multiLagTransport_covariance_rowAction_and_lipschitz
#print axioms Foundation.Rung0.AnalyticalBasinMLP.multiLag_prelude_contraction_bridge
#print axioms Foundation.Rung0.AnalyticalBasinMLP.ep_on_triadic_and_combined_spine_grid
#print axioms Foundation.Rung0.AnalyticalBasinMLP.module14_nonvacuity_witness
