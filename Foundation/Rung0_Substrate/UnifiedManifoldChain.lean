/-
Rung 0 (substrate) — UNIFIED MANIFOLD CAPSTONES (Integrative Synthesis across Rung-0 Pillars).

This module synthesizes Foundation's formalized Rung-0 geometric and analytic pillars across
four distinct sectors (NOTE: these four capstones are independent integrative syntheses built on
a shared library of substrate modules; later capstones do not deductively depend on earlier ones):

- `CoherenceLandscapeCurvature` (Family 5: 2D von Mises Fisher–Rao metric, Legendre–Fenchel
  duality, intrinsic Liouville/Brioschi Gaussian curvature, global negative curvature, CLR `V''`)
- `GramWarpedMetric` (Family 2: GRAM warped pullback metric, fixed-endpoint path repulsion,
  Procrustes frame invariance, radial shell Fréchet gradients, shell-retraction accounting)
- `FiberBundleBaseRouting` (Families 3, 6 & 7: orthogonal base vs. routing-fiber split,
  hub-transport commutation, multi-modal spoke consistency, choice-free zero fiber leakage)
- `PlatonicOscillatorBridge` + `OrthogonalHubFactorization` + `PlatonicSubspaceGeometry` +
  `BridgeLohe` + `NormalizedResidualRetraction` + `GeneralizedDirectedLoheField`
- `PlaquetteCurvature` + `GibbsMetric` + `ChannelCapacity` + `CLR` + `BesselTuran`

WHAT IS PROVEN (kernel-checked; zero `sorry`, standard axioms only):
1. **Sector 1 (`unified_base_warped_retraction_hub_law`, `.mathematics` + concrete witness):**
   Combines zero-holonomy hub factorization, base/routing-fiber confinement, directed Lohe
   retraction, and honest GRAM radial-warp/retraction accounting (zero warp on tangent step at
   `x i`, radial excess `(‖y‖-1)²‖y‖² > 0` at ambient step `y` for EVERY decoder `J`, zeroed on
   `y_ret = shellProj 1 y` with distance reduction `(‖y‖-1)² ≤ ‖y - b‖² - ‖y_ret - b‖²` relative
   to `y`, plus structural hub transport of both retraction and GRAM metric). Witnessed
   non-vacuously on `EuclideanSpace ℝ (Fin 2)`.
2. **Sector 2A — Flat Quaternion Hub (`unified_spine_quaternion_flat_hub_law`, `.rooted` + witness):**
   Choice-free via `transportedBase R j₀ B₀` (the base-step clause is non-vacuous whenever `B₀`
   contains two linearly independent vectors, i.e. `finrank ℝ B₀ ≥ 2`; explicitly witnessed on the
   proper 2D base `B₀ = span ℝ {1, qI}` with nontrivial routing fiber `qJ ∈ B₀ᗮ`, `qJ ≠ 0`,
   `z = 1, g = qI, h = 1`, recording Foundation's gradient-descent sign `⟪loheRHS 1 qI, qI⟫ = -1`
   from `BridgeLohe.lean`). Combines `quaternion_hub_base_fiber_loheRHS` and
   `loheRHS_radial_warp_and_retraction` with zero routing-fiber leakage in both `B j` and `B i`,
   general `loheRHS` equivariance, and both `R i j` and `U j` equivariance of retraction and GRAM warp.
3. **Sector 2B — Curved Quaternion Holonomy, Genuine Non-Abelian Commutator Loop & `𝔰𝔲(2) ≅ 𝔰𝔬(3)`:**
   - `curvedQuatTriangle_holonomy_obstruction` (`.mathematics`): explicit 3-model inverse-consistent
     `O(4)` transition family on `ℍ` with holonomy `L_{qK}`, exact defect `‖Hol v - v‖ = √2 ‖v‖`
     for ALL `v : ℍ`, `¬ IsExactIsometryHub`, and worst-edge `O(4)` hub error `≥ √2 ‖v‖ / 3`.
     (Note: a triangle loop alone does not require non-abelianity; non-abelianity is proved next.)
   - `loheRHS_curvedQuatTriangle_obstruction` (`.rooted`): proves every edge of `curvedQuatTriangle`
     intertwines spine-rooted `loheRHS` on all unit states, and instantiates the `√2 / 3` worst-edge
     `O(4)` hub-routing obstruction on `loheRHS 1 qI = -qI`.
   - `nonabelian_commutator_loop_obstruction` (`.rooted`): proves the genuine abelian vs.
     non-abelian dichotomy: for ANY commuting pair `A, B`, `commutatorLoop A B = refl` (defect `0`),
     whereas for `A = L_{qI}, B = L_{qJ}` on `ℍ` (both intertwining `loheRHS`), `commutatorLoop A B = -id`,
     forcing antipodal defect `2 ‖v‖` for all `v`, ruling out any 4-plaquette exact hub, forcing
     worst-edge 4-plaquette `O(4)` hub error `≥ ‖v‖ / 2`, and giving defect `2` on `loheRHS 1 qI`.
   - `imQuatToR3_bracket_eq_cross` (`.mathematics`): explicit ℝ-linear map `imQuatToR3 : ℍ → (Fin 3 → ℝ)`
     satisfying the exact `𝔰𝔲(2) ≅ 𝔰𝔬(3)` Lie-algebra homomorphism with `1/2` normalization:
     `imQuatToR3 ((1/2) • (p*q - q*p)) = imQuatToR3 p ⨯₃ imQuatToR3 q` for all pure-imaginary `p, q`,
     recovering `PlaquetteCurvature.plaquette_so3` directly as a corollary.
4. **Sector 3 — Supercritical CLR Equilibrium, Turán Stability, Negative Curvature & Finite-Grid Gibbs:**
   - `universal_vonMises_curvature_and_capacity_law` (`.mathematics`): cleanly isolates all
     universal `K > 0` Fisher–Rao, negative curvature (deduced from `F₁ > 0`, `F₂ > 0`), and
     global `StrictMonoOn channelCapacity (Set.Ici 0)` laws.
   - `clrDrift_pos_root_iff_supercritical` (`.rooted`): full supercritical equivalence
     `(∃ K, 0 < K ∧ clrDrift η r c K = 0) ↔ 4 < r * c`.
   - `unified_clr_equilibrium_curvature_law` (`.rooted`): from `η > 0, r > 0, 4 < r * c` alone
     (deriving `0 < c`), proves true equilibrium uniqueness `∃! K*, 0 < K* ∧ clrDrift η r c K* = 0`,
     and at `K*` anchors `HasDerivAt (vonMisesPotential η r c) 0 K*`, proves the headline
     equilibrium Hessian identity `V''(K*) = (η c / K*) · F₁(K*) > 0`, derives
     `vonMisesGaussianCurvature K* < 0` directly from `F₁(K*) > 0`, `F₂(K*) > 0`, and the factored
     formula, and establishes the general angular-metric identity `gMuMu K* = 2 K*² / (r c)`
     (plus the `c = 1` potential–capacity decomposition).
   - `finite_phaseGrid_cosine_fisher_response` (`.mathematics`): genuine `GibbsMetric` finite-grid
     cosine susceptibility (`d/dK ⟨cos θ⟩_K = Var_K(cos θ) ≥ 0`) and multi-bond tree diagonalization
     as the discrete finite-grid counterpart to continuum `CoherenceLandscapeCurvature` (continuum
     `N → ∞` convergence is explicitly outside scope).

HARD BOUNDARY (do not round up):
- Proves exact mathematical/geometric syntheses across Foundation's formalized Rung-0 substrate
  models. Does NOT claim empirical zero holonomy, exact isometric spokes, or exact von Mises
  statistics in arbitrary trained neural networks without measurement, nor continuum convergence
  of finite phase grids as `N → ∞`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.ChannelCapacity
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.CoherenceLandscapeCurvature
import Foundation.Rung0_Substrate.FiberBundleBaseRouting
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
import Foundation.Rung0_Substrate.GibbsMetric
import Foundation.Rung0_Substrate.GramWarpedMetric
import Foundation.Rung0_Substrate.NormalizedResidualRetraction
import Foundation.Rung0_Substrate.OrthogonalHubFactorization
import Foundation.Rung0_Substrate.PlaquetteCurvature
import Foundation.Rung0_Substrate.PlatonicOscillatorBridge
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry

namespace Foundation.Rung0.UnifiedManifold

open Foundation.Meta Foundation.Bessel Foundation.Rung0
open Foundation.Rung0.CoherenceLandscape
open Foundation.Rung0.GramWarped
open Foundation.Rung0.FiberBundle
open Foundation.Rung0.OrthogonalHub
open Foundation.Rung0.PlatonicSubspace
open Foundation.Rung0.PlatonicOscillatorBridge
open scoped BigOperators Matrix RealInnerProductSpace

local notation "ℍ" => Quaternion ℝ

/-! ## Helper: Linear Isometries Commute with `shellProj` and `radialShellGrad` -/

section IsometryShellHelpers

variable {E F : Type*}
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- Every linear isometry commutes with radial shell projection `shellProj r`. -/
theorem linearIsometryEquiv_shellProj (U : E ≃ₗᵢ[ℝ] F) (r : ℝ) (y : E) :
    U (shellProj r y) = shellProj r (U y) := by
  unfold shellProj
  rw [map_smul, U.norm_map]

/-- Every linear isometry commutes with the unit radial normal `radialUnitNormal`. -/
theorem linearIsometryEquiv_radialUnitNormal (U : E ≃ₗᵢ[ℝ] F) (y : E) :
    U (radialUnitNormal y) = radialUnitNormal (U y) := by
  unfold radialUnitNormal
  rw [map_smul, U.norm_map]

/-- Every linear isometry commutes with the radial shell score gradient `radialShellGrad r`. -/
theorem linearIsometryEquiv_radialShellGrad (U : E ≃ₗᵢ[ℝ] F) (r : ℝ) (y : E) :
    U (radialShellGrad r y) = radialShellGrad r (U y) := by
  unfold radialShellGrad
  rw [map_smul, linearIsometryEquiv_radialUnitNormal, U.norm_map]

/-- Every linear isometry commutes with `sphereRetraction`. -/
theorem linearIsometryEquiv_sphereRetraction (U : E ≃ₗᵢ[ℝ] F) (x v : E) :
    U (sphereRetraction x v) = sphereRetraction (U x) (U v) := by
  rw [sphereRetraction_eq_shellProj_one, sphereRetraction_eq_shellProj_one,
      linearIsometryEquiv_shellProj, map_add]

end IsometryShellHelpers

/-! ## 1. Sector 1: Unified Base-Confined GRAM-Warped Directed Lohe Retraction & Hub Law -/

section Capstone1

variable {ι τ E F : Type*} [Nonempty ι] [Fintype τ]
  [NormedAddCommGroup E] [InnerProductSpace ℝ E]
  [NormedAddCommGroup F] [InnerProductSpace ℝ F]

/-- **CAPSTONE 1 — Unified Base-Confined, GRAM-Warped Directed Lohe Retraction & Hub Law:**
Given inverse-consistent, zero-holonomy pairwise isometries `R : ι → ι → (E ≃ₗᵢ[ℝ] E)`, a
hub base subspace `B_H` (`[B_H.HasOrthogonalProjection]`), a hub decoder `J_hub : E →L[ℝ] F`,
and a hub directed Lohe field `(a_hub, B_hub)` preserving `B_H`:
there exist a hub `U : ι → (E ≃ₗᵢ[ℝ] E)` and pinned modality bases `B m := map (U m)⁻¹ B_H`
such that:
1. `R m n = (U n).trans (U m).symm`, `x ∈ B m ↔ U m x ∈ B_H`, and `R m n` preserves both
   base `B` and routing fiber `Bᗮ`.
2. For any modality `m` whose directed Lohe data `(a_m, B_m)` is intertwined with `(a_hub, B_hub)`
   via `U m`, any base-confined configuration `x : τ → E` (`∀ j, x j ∈ B m`) with unit site `i`
   (`inner ℝ (x i) (x i) = 1`), and any nonzero `h • v ≠ 0` (`v := generalizedDirectedLoheField a_m B_m x i`):
   letting `y := x i + h • v` and `y_ret := generalizedDirectedLoheRetractionStep a_m B_m h x i`:
   - **Base confinement / zero hub fiber leakage:** `v ∈ B m`, `y ∈ B m`, `y_ret ∈ B m`, and
     `fiberProj B_H (U m y_ret) = 0`.
   - **Honest GRAM radial-warp & retraction accounting (for EVERY decoder `J : E →L[ℝ] F`):**
     * at unit `x i`, the tangent step `h • v` has zero warp under both `radialShellGrad 1 (x i)`
       and `radialUnitNormal (x i)`;
     * at the ambient landing point `y`, `1 < ‖y‖`, `0 < radialShellScore 1 y`, and radial excess
       at `y` is `(‖y‖ - 1)² ‖y‖² > 0`;
     * `y_ret = shellProj 1 y` restores `‖y_ret‖ = 1`, `radialShellScore 1 y_ret = 0`,
       `radialShellGrad 1 y_ret = 0`, and reduces squared Euclidean distance to every unit `b`
       **relative to `y`** by at least `(‖y‖ - 1)² > 0` (`(‖y‖ - 1)² ≤ ‖y - b‖² - ‖y_ret - b‖²`).
   - **Simultaneous hub transport of retraction and GRAM warped form:**
     `U m y_ret = generalizedDirectedLoheRetractionStep a_hub B_hub h (fun j => U m (x j)) i`,
     and under `J_m := J_hub ∘ U m`, `gramWarpedForm J_hub (radialShellGrad 1 (U m y)) (U m w) =
     gramWarpedForm J_m (radialShellGrad 1 y) w` (structural transport via `U m`).
*(Non-vacuity is explicitly witnessed on `EuclideanSpace ℝ (Fin 2)` in `capstone1_nonvacuity_witness`.)* -/
theorem unified_base_warped_retraction_hub_law
    (R : ι → ι → (E ≃ₗᵢ[ℝ] E))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R)
    (B_H : Submodule ℝ E) [B_H.HasOrthogonalProjection]
    (J_hub : E →L[ℝ] F)
    (a_hub : (τ → E) → τ → τ → ℝ)
    (B_hub : τ → τ → E →L[ℝ] E)
    (hB_hub_pres : ∀ p q z, z ∈ B_H → B_hub p q z ∈ B_H) :
    ∃ (U : ι → (E ≃ₗᵢ[ℝ] E)) (B : ι → Submodule ℝ E),
      let J_m : ι → (E →L[ℝ] F) := fun m => J_hub.comp (U m).toContinuousLinearEquiv.toContinuousLinearMap
      (∀ m n, R m n = (U n).trans (U m).symm) ∧
      (∀ m x, x ∈ B m ↔ U m x ∈ B_H) ∧
      (∀ m n x, x ∈ B n ↔ R m n x ∈ B m) ∧
      (∀ m n x, x ∈ (B n)ᗮ ↔ R m n x ∈ (B m)ᗮ) ∧
      (∀ (m : ι) (a_m : (τ → E) → τ → τ → ℝ) (B_m : τ → τ → E →L[ℝ] E)
         (x : τ → E) (i : τ) (h : ℝ),
         (∀ p q, a_hub (fun j => U m (x j)) p q = a_m x p q) →
         (∀ p q z, B_hub p q (U m z) = U m (B_m p q z)) →
         (∀ j, x j ∈ B m) →
         inner ℝ (x i) (x i) = 1 →
         h • generalizedDirectedLoheField a_m B_m x i ≠ 0 →
         let v := generalizedDirectedLoheField a_m B_m x i
         let y := x i + h • v
         let y_ret := generalizedDirectedLoheRetractionStep a_m B_m h x i
         (v ∈ B m ∧ y ∈ B m ∧ y_ret ∈ B m ∧ fiberProj B_H (U m y_ret) = 0) ∧
         (∀ J : E →L[ℝ] F,
           (gramWarpedForm J (radialShellGrad 1 (x i)) (h • v) = ‖J (h • v)‖ ^ 2 ∧
            gramWarpedForm J (radialUnitNormal (x i)) (h • v) = ‖J (h • v)‖ ^ 2) ∧
           (1 < ‖y‖ ∧ 0 < radialShellScore 1 y ∧
            gramWarpedForm J (radialShellGrad 1 y) y = ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 ∧
            0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2)) ∧
         (y_ret = shellProj 1 y ∧ ‖y_ret‖ = 1 ∧ radialShellScore 1 y_ret = 0 ∧
           radialShellGrad 1 y_ret = 0 ∧
           ∀ b : E, ‖b‖ = 1 →
             (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖y_ret - b‖ ^ 2 ∧ ‖y_ret - b‖ ^ 2 < ‖y - b‖ ^ 2) ∧
         (U m y_ret = generalizedDirectedLoheRetractionStep a_hub B_hub h (fun j => U m (x j)) i ∧
           ∀ w : E, gramWarpedForm J_hub (radialShellGrad 1 (U m y)) (U m w) =
             gramWarpedForm (J_m m) (radialShellGrad 1 y) w)) := by
  obtain ⟨U, hU⟩ := (exactIsometryHub_iff_symm_and_triangle R).mpr ⟨hsymm, htri⟩
  let B : ι → Submodule ℝ E := fun m => Submodule.map (U m).symm.toLinearMap B_H
  have hB : ∀ m x, x ∈ B m ↔ U m x ∈ B_H := by
    intro m x
    have hmap := (map_eq_iff_mem_iff (U m).symm B_H (B m)).mp rfl
    simpa using (hmap (U m x)).symm
  have hBasePair : ∀ m n x, x ∈ B n ↔ R m n x ∈ B m := by
    intro m n x
    rw [hU m n, LinearIsometryEquiv.trans_apply, hB m, hB n, LinearIsometryEquiv.apply_symm_apply]
  have hFiberPair : ∀ m n x, x ∈ (B n)ᗮ ↔ R m n x ∈ (B m)ᗮ :=
    fun m n => linearIsometryEquiv_maps_routing_fiber (R m n) (B n) (B m) (hBasePair m n)
  refine ⟨U, B, hU, hB, hBasePair, hFiberPair, ?_⟩
  intro m a_m B_m x i h hw ht hxB hxi hh v y y_ret
  -- Velocity is intertwined with the hub field and stays in the base `B m`.
  have hv_eq : U m v = generalizedDirectedLoheField a_hub B_hub (fun j => U m (x j)) i :=
    generalizedDirectedLoheField_linearIsometryEquiv (U m) a_m a_hub B_m B_hub x i hw ht
  have hv_hub_mem : U m v ∈ B_H := by
    rw [hv_eq]
    unfold generalizedDirectedLoheField directedMatrixCoupling tangentProj
    have hsum : (∑ j, a_hub (fun k => U m (x k)) i j • B_hub i j (U m (x j))) ∈ B_H :=
      Submodule.sum_mem B_H fun j _ =>
        B_H.smul_mem _ (hB_hub_pres i j (U m (x j)) ((hB m (x j)).mp (hxB j)))
    exact B_H.sub_mem hsum (B_H.smul_mem _ ((hB m (x i)).mp (hxB i)))
  have hv_mem : v ∈ B m := (hB m v).mpr hv_hub_mem
  have hy_mem : y ∈ B m := (B m).add_mem (hxB i) ((B m).smul_mem h hv_mem)
  have hxi_norm : ‖x i‖ = 1 := by
    have hsq : ‖x i‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq, hxi]
    nlinarith [norm_nonneg (x i)]
  have hret_eq_norm : y_ret = normalizedResidualUpdate h (fun _ => v) (x i) := by
    dsimp only [y_ret, v]
    rw [generalizedDirectedLoheRetractionStep_eq, normalizedResidualUpdate]
  have htan : inner ℝ v (x i) = 0 := generalizedDirectedLoheField_tangent a_m B_m x i hxi
  -- Extract shell/retraction properties once using `J_hub ∘ U m` and generalize GRAM clause to `∀ J`.
  let Jm : E →L[ℝ] F := J_hub.comp (U m).toContinuousLinearEquiv.toContinuousLinearMap
  have hbase_ret := tangentLoheStep_warped_and_retracted Jm h (fun _ => v) (x i) hxi_norm htan hh
  dsimp only at hbase_ret
  rcases hbase_ret with ⟨_, _, ⟨hret_shell, hret_norm, hret_score, hret_grad⟩, hcontract⟩
  rw [← hret_eq_norm] at hret_shell hret_norm hret_score hret_grad hcontract
  have hyret_mem : y_ret ∈ B m := by
    rw [hret_shell]
    unfold shellProj
    exact (B m).smul_mem _ hy_mem
  have hzero_fiber : fiberProj B_H (U m y_ret) = 0 :=
    (fiberProj_eq_zero_iff B_H (U m y_ret)).mpr ((hB m y_ret).mp hyret_mem)
  have hhub_ret : U m y_ret =
      generalizedDirectedLoheRetractionStep a_hub B_hub h (fun j => U m (x j)) i := by
    dsimp only [y_ret]
    unfold generalizedDirectedLoheRetractionStep
    rw [linearIsometryEquiv_sphereRetraction, map_smul, hv_eq]
  have hhub_gram : ∀ w : E,
      gramWarpedForm J_hub (radialShellGrad 1 (U m y)) (U m w) =
        gramWarpedForm Jm (radialShellGrad 1 y) w := by
    intro w
    have hcomp : Jm.comp (U m).symm.toContinuousLinearEquiv.toContinuousLinearMap = J_hub := by
      ext z
      simp [Jm]
    rw [← linearIsometryEquiv_radialShellGrad (U m) 1 y, ← hcomp]
    exact gramWarpedForm_domain_isometry (U m) Jm (radialShellGrad 1 y) w
  refine ⟨⟨hv_mem, hy_mem, hyret_mem, hzero_fiber⟩, ?_,
    ⟨hret_shell, hret_norm, hret_score, hret_grad, hcontract⟩,
    ⟨hhub_ret, hhub_gram⟩⟩
  intro J
  obtain ⟨h0, h1, _, _⟩ := tangentLoheStep_warped_and_retracted J h (fun _ => v) (x i) hxi_norm htan hh
  exact ⟨h0, h1⟩

/-- **Concrete Non-Vacuity Witness for Capstone 1** on `EuclideanSpace ℝ (Fin 2)` (`τ = Fin 2`,
`B_H = ⊤`, `a_hub ≡ 1`, `B_hub ≡ id`, `x = ![e₀, e₁]`, `i = 0`, `h = 1`):
certifies that the hypotheses of Capstone 1 are simultaneously satisfiable with
`generalizedDirectedLoheField a_hub B_hub x 0 = e₁ ≠ 0`. -/
theorem capstone1_nonvacuity_witness :
    let E2 := EuclideanSpace ℝ (Fin 2)
    let a_hub : (Fin 2 → E2) → Fin 2 → Fin 2 → ℝ := fun _ _ _ => 1
    let B_hub : Fin 2 → Fin 2 → E2 →L[ℝ] E2 := fun _ _ => ContinuousLinearMap.id ℝ E2
    let x : Fin 2 → E2 := ![EuclideanSpace.single 0 1, EuclideanSpace.single 1 1]
    (∀ p q z, z ∈ (⊤ : Submodule ℝ E2) → B_hub p q z ∈ (⊤ : Submodule ℝ E2)) ∧
    (∀ j, x j ∈ (⊤ : Submodule ℝ E2)) ∧
    inner ℝ (x 0) (x 0) = 1 ∧
    (1 : ℝ) • generalizedDirectedLoheField a_hub B_hub x 0 ≠ 0 := by
  intro E2 a_hub B_hub x
  have hx0 : inner ℝ (x 0) (x 0) = 1 := by
    change inner ℝ (EuclideanSpace.single (0 : Fin 2) (1 : ℝ)) (EuclideanSpace.single 0 1) = 1
    rw [EuclideanSpace.inner_single_left]
    simp
  have hx01 : inner ℝ (x 1) (x 0) = 0 := by
    change inner ℝ (EuclideanSpace.single (1 : Fin 2) (1 : ℝ)) (EuclideanSpace.single 0 1) = 0
    rw [EuclideanSpace.inner_single_left]
    simp
  have hfield : generalizedDirectedLoheField a_hub B_hub x 0 = EuclideanSpace.single 1 1 := by
    unfold generalizedDirectedLoheField directedMatrixCoupling tangentProj
    simp only [a_hub, B_hub, one_smul, ContinuousLinearMap.id_apply, Fin.sum_univ_two]
    rw [inner_add_left, hx0, hx01, add_zero, one_smul]
    simp [x]
  refine ⟨fun _ _ _ _ => trivial, fun _ => trivial, hx0, ?_⟩
  rw [one_smul, hfield]
  intro h0
  have hc := congrArg (fun w : E2 => w 1) h0
  simp at hc

end Capstone1

/-! ## 2. Sector 2: Spine-Rooted Quaternion Flat-Hub Law, Holonomy, Non-Abelian Commutator & `𝔰𝔲(2) ≅ 𝔰𝔬(3)` -/

section Capstone2

/-- **CAPSTONE 2A (Flat Sector — Choice-Free Spine-Rooted `loheRHS` Hub Law):**
On `ℍ ≅ ℝ⁴` (unit sphere `S³ ≅ SU(2)`, linear isometries `O(4)` including reflections, using
Foundation's gradient-descent convention `loheRHS z g = -tangentProj z g` from `BridgeLohe.lean`):
given inverse-consistent, zero-holonomy `R : ι → ι → (ℍ ≃ₗᵢ[ℝ] ℍ)`, a reference model `j₀ : ι`,
a reference base `B₀ : Submodule ℝ ℍ`, and a hub decoder `J_hub : ℍ →L[ℝ] F`, let
`B := transportedBase R j₀ B₀` (`B i = map (R i j₀) B₀`, choice-free and pinned by `B j₀ = B₀`;
the base-step clause is non-vacuous whenever `B₀` contains two linearly independent vectors,
since a 1D base forces `g ∈ span {z}` and hence `loheRHS z g = 0`).
Directly combines `FiberBundle.quaternion_hub_base_fiber_loheRHS` and
`GramWarped.loheRHS_radial_warp_and_retraction` to establish:
1. `B j₀ = B₀`, pairwise base/fiber invariance (`B j ↔ B i`, `(B j)ᗮ ↔ (B i)ᗮ`), and general
   `loheRHS` equivariance `R i j (loheRHS z g) = loheRHS (R i j z) (R i j g)` on ALL unit states.
2. Existence of a hub `U : ι → (ℍ ≃ₗᵢ[ℝ] ℍ)` factoring `R i j = (U j).trans (U i).symm`, mapping
   every `B i` onto `Submodule.map (U j₀).toLinearMap B₀`, and intertwining `loheRHS`.
3. For every unit `z ∈ B j`, `g ∈ B j` (`g ∉ ℝ ∙ z`), and `h ≠ 0`, setting `v = h • loheRHS z g`,
   `y = z + v`, `y_ret = shellProj 1 y`:
   - **Base confinement & ZERO routing-fiber leakage** in BOTH `B j` and `B i`:
     `loheRHS z g ∈ B j ∧ fiberProj (B j) (loheRHS z g) = 0 ∧ y ∈ B j ∧ y_ret ∈ B j ∧
     fiberProj (B j) y_ret = 0 ∧ R i j y_ret ∈ B i ∧ fiberProj (B i) (R i j y_ret) = 0`;
   - **Honest GRAM radial-warp & retraction accounting (for ALL `J : ℍ →L[ℝ] F`):**
     zero warp on `v` at `z`, off-shell radial excess `(‖y‖-1)²‖y‖² > 0` at `y`, `‖y_ret‖ = 1`
     with zero score/gradient, and `(‖y‖-1)² ≤ ‖y - b‖² - ‖y_ret - b‖²` relative to `y` for all unit `b`;
   - **Simultaneous equivariance** of retraction under BOTH `R i j` and `U j`, plus structural
     GRAM-metric transport under `U j`.
*(Non-vacuity is explicitly witnessed in `capstone2A_nonvacuity_witness`.)* -/
theorem unified_spine_quaternion_flat_hub_law
    {ι F : Type*}
    [NormedAddCommGroup F] [InnerProductSpace ℝ F]
    (R : ι → ι → (ℍ ≃ₗᵢ[ℝ] ℍ))
    (hsymm : IsSymmConsistent R)
    (htri : HasTrivialIsometryTriangles R)
    (j₀ : ι) (B₀ : Submodule ℝ ℍ)
    (J_hub : ℍ →L[ℝ] F) :
    (transportedBase R j₀ B₀ j₀ = B₀) ∧
    (∀ i j x,
      (x ∈ transportedBase R j₀ B₀ j ↔ R i j x ∈ transportedBase R j₀ B₀ i) ∧
      (x ∈ (transportedBase R j₀ B₀ j)ᗮ ↔ R i j x ∈ (transportedBase R j₀ B₀ i)ᗮ)) ∧
    (∀ i j (z g : ℍ), inner ℝ z z = 1 →
      R i j (loheRHS z g) = loheRHS (R i j z) (R i j g)) ∧
    (∃ U : ι → (ℍ ≃ₗᵢ[ℝ] ℍ),
      let J_i : ι → (ℍ →L[ℝ] F) := fun i => J_hub.comp (U i).toContinuousLinearEquiv.toContinuousLinearMap
      (∀ i j, R i j = (U j).trans (U i).symm) ∧
      (∀ i x, x ∈ transportedBase R j₀ B₀ i ↔ U i x ∈ Submodule.map (U j₀).toLinearMap B₀) ∧
      (∀ i (z g : ℍ), inner ℝ z z = 1 → U i (loheRHS z g) = loheRHS (U i z) (U i g)) ∧
      (∀ (i j : ι) (z g : ℍ) (h : ℝ),
        ‖z‖ = 1 → z ∈ transportedBase R j₀ B₀ j → g ∈ transportedBase R j₀ B₀ j →
        h ≠ 0 → g ∉ Submodule.span ℝ ({z} : Set ℍ) →
        let v := h • loheRHS z g
        let y := z + v
        let y_ret := shellProj 1 y
        (loheRHS z g ∈ transportedBase R j₀ B₀ j ∧
         fiberProj (transportedBase R j₀ B₀ j) (loheRHS z g) = 0 ∧
         y ∈ transportedBase R j₀ B₀ j ∧
         y_ret ∈ transportedBase R j₀ B₀ j ∧
         fiberProj (transportedBase R j₀ B₀ j) y_ret = 0 ∧
         R i j y_ret ∈ transportedBase R j₀ B₀ i ∧
         fiberProj (transportedBase R j₀ B₀ i) (R i j y_ret) = 0) ∧
        (∀ J : ℍ →L[ℝ] F,
          (gramWarpedForm J (radialShellGrad 1 z) v = ‖J v‖ ^ 2 ∧
           gramWarpedForm J (radialUnitNormal z) v = ‖J v‖ ^ 2) ∧
          (1 < ‖y‖ ∧ 0 < radialShellScore 1 y ∧
           gramWarpedForm J (radialShellGrad 1 y) y = ‖J y‖ ^ 2 + (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2 ∧
           0 < (‖y‖ - 1) ^ 2 * ‖y‖ ^ 2)) ∧
        (‖y_ret‖ = 1 ∧ radialShellScore 1 y_ret = 0 ∧ radialShellGrad 1 y_ret = 0 ∧
          ∀ b : ℍ, ‖b‖ = 1 →
            (‖y‖ - 1) ^ 2 ≤ ‖y - b‖ ^ 2 - ‖y_ret - b‖ ^ 2 ∧ ‖y_ret - b‖ ^ 2 < ‖y - b‖ ^ 2) ∧
        (R i j y_ret = shellProj 1 (R i j z + h • loheRHS (R i j z) (R i j g)) ∧
         U j y_ret = shellProj 1 (U j z + h • loheRHS (U j z) (U j g)) ∧
         ∀ w : ℍ, gramWarpedForm J_hub (radialShellGrad 1 (U j y)) (U j w) =
           gramWarpedForm (J_i j) (radialShellGrad 1 y) w))) := by
  obtain ⟨hself, hBaseFiber, hGenEquiv, hLoheBase, ⟨U, hU, hBU, hUlohe, _⟩⟩ :=
    quaternion_hub_base_fiber_loheRHS R hsymm htri j₀ B₀
  refine ⟨hself, fun i j x => ⟨(hBaseFiber i j x).1, (hBaseFiber i j x).2.1⟩, hGenEquiv,
    ⟨U, hU, hBU, hUlohe, ?_⟩⟩
  intro i j z g h hz hzB hgB hh hg v y y_ret
  have hzz : inner ℝ z z = 1 := by rw [real_inner_self_eq_norm_sq, hz]; norm_num
  obtain ⟨hloc, hloc0, _, _⟩ := hLoheBase i j z g hzz hzB hgB
  have hy_mem : y ∈ transportedBase R j₀ B₀ j :=
    (transportedBase R j₀ B₀ j).add_mem hzB ((transportedBase R j₀ B₀ j).smul_mem h hloc)
  have hyret_mem : y_ret ∈ transportedBase R j₀ B₀ j :=
    (transportedBase R j₀ B₀ j).smul_mem _ hy_mem
  have hyret_zero : fiberProj (transportedBase R j₀ B₀ j) y_ret = 0 :=
    (fiberProj_eq_zero_iff (transportedBase R j₀ B₀ j) y_ret).mpr hyret_mem
  have hR_mem : R i j y_ret ∈ transportedBase R j₀ B₀ i := (hBaseFiber i j y_ret).1.mp hyret_mem
  have hR_zero : fiberProj (transportedBase R j₀ B₀ i) (R i j y_ret) = 0 :=
    (fiberProj_eq_zero_iff (transportedBase R j₀ B₀ i) (R i j y_ret)).mpr hR_mem
  let Jj : ℍ →L[ℝ] F := J_hub.comp (U j).toContinuousLinearEquiv.toContinuousLinearMap
  obtain ⟨_, _, ⟨hret_norm, hret_score, hret_grad⟩, hcontract⟩ :=
    loheRHS_radial_warp_and_retraction Jj h z g hz hh hg
  have hR_ret : R i j y_ret = shellProj 1 (R i j z + h • loheRHS (R i j z) (R i j g)) := by
    dsimp only [y_ret, y, v]
    rw [linearIsometryEquiv_shellProj, map_add, map_smul, hGenEquiv i j z g hzz]
  have hU_ret : U j y_ret = shellProj 1 (U j z + h • loheRHS (U j z) (U j g)) := by
    dsimp only [y_ret, y, v]
    rw [linearIsometryEquiv_shellProj, map_add, map_smul, hUlohe j z g hzz]
  have hU_gram : ∀ w : ℍ,
      gramWarpedForm J_hub (radialShellGrad 1 (U j y)) (U j w) =
        gramWarpedForm Jj (radialShellGrad 1 y) w := by
    intro w
    have hcomp : Jj.comp (U j).symm.toContinuousLinearEquiv.toContinuousLinearMap = J_hub := by
      ext q; simp [Jj]
    rw [← linearIsometryEquiv_radialShellGrad (U j) 1 y, ← hcomp]
    exact gramWarpedForm_domain_isometry (U j) Jj (radialShellGrad 1 y) w
  refine ⟨⟨hloc, hloc0, hy_mem, hyret_mem, hyret_zero, hR_mem, hR_zero⟩, ?_,
    ⟨hret_norm, hret_score, hret_grad, hcontract⟩, ⟨hR_ret, hU_ret, hU_gram⟩⟩
  intro J
  obtain ⟨h0, h1, _, _⟩ := loheRHS_radial_warp_and_retraction J h z g hz hh hg
  exact ⟨h0, h1⟩

/-! ### Public Quaternion Basis, Left-Multiplication Isometries & Curved Holonomy Witnesses -/

/-- Standard imaginary quaternion unit `i = (0, 1, 0, 0)`. -/
def qI : ℍ := ⟨0, 1, 0, 0⟩
/-- Standard imaginary quaternion unit `j = (0, 0, 1, 0)`. -/
def qJ : ℍ := ⟨0, 0, 1, 0⟩
/-- Standard imaginary quaternion unit `k = (0, 0, 0, 1)`. -/
def qK : ℍ := ⟨0, 0, 0, 1⟩

/-- Helper: `Quaternion.normSq q = 1` whenever `‖q‖ = 1`. -/
theorem quat_normSq_eq_one_of_norm_eq_one {q : ℍ} (hq : ‖q‖ = 1) :
    Quaternion.normSq q = 1 := by
  have h : ‖q‖ ^ 2 = Quaternion.normSq q := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]
  rw [← h, hq]
  norm_num

theorem norm_qI : ‖qI‖ = 1 := by
  have hsq : ‖qI‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]
    simp [qI, Quaternion.normSq_def']
  nlinarith [norm_nonneg qI]

theorem norm_qJ : ‖qJ‖ = 1 := by
  have hsq : ‖qJ‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]
    simp [qJ, Quaternion.normSq_def']
  nlinarith [norm_nonneg qJ]

theorem norm_qK : ‖qK‖ = 1 := by
  have hsq : ‖qK‖ ^ 2 = 1 := by
    rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self]
    simp [qK, Quaternion.normSq_def']
  nlinarith [norm_nonneg qK]

/-- Exact evaluation `loheRHS 1 qI = -qI` (reflecting Foundation's gradient-descent convention
`loheRHS z g = -tangentProj z g` from `BridgeLohe.lean`, where `g = ∇_amb H_G`). -/
theorem loheRHS_one_qI : loheRHS (1 : ℍ) qI = -qI := by
  ext <;> simp [loheRHS, su2Proj, qI]

/-- Explicit descent-sign verification: `⟪loheRHS 1 qI, qI⟫ = -1`. -/
theorem inner_loheRHS_one_qI : inner ℝ (loheRHS (1 : ℍ) qI) qI = -1 := by
  rw [loheRHS_one_qI, inner_neg_left, Quaternion.inner_self]
  simp [qI, Quaternion.normSq_def']

/-- **Concrete Proper-Base Non-Vacuity Witness for Capstone 2A** on the 2D base
`B₀ = span ℝ {1, qI} ⊊ ℍ` (so the routing fiber `B₀ᗮ` is genuinely non-trivial, witnessed by
`qJ ∈ B₀ᗮ` with `qJ ≠ 0`), at `z = 1`, `g = qI`, `h = 1`:
certifies non-vacuity of `unified_spine_quaternion_flat_hub_law` with genuine zero fiber leakage
`fiberProj B₀ (loheRHS 1 qI) = 0`, together with the gradient-descent sign `⟪loheRHS 1 qI, qI⟫ = -1`. -/
theorem capstone2A_nonvacuity_witness :
    let B₀ : Submodule ℝ ℍ := Submodule.span ℝ ({(1 : ℍ), qI} : Set ℍ)
    qJ ∈ B₀ᗮ ∧ qJ ≠ 0 ∧
    ‖(1 : ℍ)‖ = 1 ∧ (1 : ℍ) ∈ B₀ ∧ qI ∈ B₀ ∧ (1 : ℝ) ≠ 0 ∧
    qI ∉ Submodule.span ℝ ({(1 : ℍ)} : Set ℍ) ∧
    loheRHS (1 : ℍ) qI = -qI ∧ inner ℝ (loheRHS (1 : ℍ) qI) qI = -1 ∧
    loheRHS (1 : ℍ) qI ∈ B₀ ∧ fiberProj B₀ (loheRHS (1 : ℍ) qI) = 0 := by
  intro B₀
  have hqJ_orth : qJ ∈ B₀ᗮ := by
    rw [Submodule.mem_orthogonal]
    intro u hu
    induction hu using Submodule.span_induction with
    | mem x hx =>
      rcases hx with rfl | rfl
      · rw [Quaternion.inner_def]; simp [qJ]
      · rw [Quaternion.inner_def]; simp [qI, qJ]
    | zero => simp
    | add x y _ _ hx hy => rw [inner_add_left, hx, hy, add_zero]
    | smul a x _ hx => rw [real_inner_smul_left, hx, mul_zero]
  have hqJ_ne : qJ ≠ 0 := by
    intro h0
    have hc := congrArg (fun q : ℍ => q.imJ) h0
    change (1 : ℝ) = 0 at hc
    norm_num at hc
  have h1 : ‖(1 : ℍ)‖ = 1 := by
    have hsq : ‖(1 : ℍ)‖ ^ 2 = 1 := by
      rw [← real_inner_self_eq_norm_sq, Quaternion.inner_self, map_one]
    nlinarith [norm_nonneg (1 : ℍ)]
  have h1_mem : (1 : ℍ) ∈ B₀ := Submodule.subset_span (by simp)
  have hqI_mem : qI ∈ B₀ := Submodule.subset_span (by simp)
  have hnotspan : qI ∉ Submodule.span ℝ ({(1 : ℍ)} : Set ℍ) := by
    intro hmem
    have h0 := (loheRHS_eq_zero_iff_mem_span h1).mpr hmem
    rw [loheRHS_one_qI] at h0
    have hc := congrArg (fun q : ℍ => q.imI) h0
    change (-1 : ℝ) = 0 at hc
    norm_num at hc
  have hz1 : inner ℝ (1 : ℍ) 1 = 1 := by rw [Quaternion.inner_self, map_one]
  obtain ⟨hmem, hzero⟩ := loheRHS_mem_base_and_zero_fiber_leakage B₀ hz1 h1_mem hqI_mem
  exact ⟨hqJ_orth, hqJ_ne, h1, h1_mem, hqI_mem, one_ne_zero, hnotspan,
    loheRHS_one_qI, inner_loheRHS_one_qI, hmem, hzero⟩

/-- Left multiplication by a unit quaternion `q` (`‖q‖ = 1`) as a linear isometry `ℍ ≃ₗᵢ[ℝ] ℍ`
(an element of `SU(2) ⊂ O(4)`). -/
noncomputable def quatLeftMulIsometry (q : ℍ) (hq : ‖q‖ = 1) : ℍ ≃ₗᵢ[ℝ] ℍ where
  toFun x := q * x
  invFun x := star q * x
  map_add' x y := mul_add q x y
  map_smul' r x := by simp [Algebra.mul_smul_comm]
  left_inv x := by
    dsimp only
    rw [← mul_assoc, Quaternion.star_mul_self, quat_normSq_eq_one_of_norm_eq_one hq,
        Quaternion.coe_one, one_mul]
  right_inv x := by
    dsimp only
    rw [← mul_assoc, Quaternion.self_mul_star, quat_normSq_eq_one_of_norm_eq_one hq,
        Quaternion.coe_one, one_mul]
  norm_map' x := by
    change ‖q * x‖ = ‖x‖
    rw [norm_mul, hq, one_mul]

/-- Explicit 3-model inverse-consistent `O(4)` transition family on `ℍ`:
`R 0 1 = L_{qI}`, `R 1 2 = L_{qJ}`, `R 2 0 = id` (and inverses on reversed edges).
Its triangle holonomy is `L_{qI} ∘ L_{qJ} = L_{qK}`. -/
noncomputable def curvedQuatTriangle : Fin 3 → Fin 3 → (ℍ ≃ₗᵢ[ℝ] ℍ)
  | 0, 1 => quatLeftMulIsometry qI norm_qI
  | 1, 0 => (quatLeftMulIsometry qI norm_qI).symm
  | 1, 2 => quatLeftMulIsometry qJ norm_qJ
  | 2, 1 => (quatLeftMulIsometry qJ norm_qJ).symm
  | _, _ => LinearIsometryEquiv.refl ℝ ℍ

theorem curvedQuatTriangle_symm : IsSymmConsistent curvedQuatTriangle := by
  intro i j
  fin_cases i <;> fin_cases j <;> simp [curvedQuatTriangle] <;> rfl

/-- Exact triangle holonomy around `(0, 1, 2)`: `R 0 1 ∘ R 1 2 ∘ R 2 0 = L_{qK}`. -/
theorem curvedQuatTriangle_holonomy :
    ((curvedQuatTriangle 2 0).trans (curvedQuatTriangle 1 2)).trans (curvedQuatTriangle 0 1) =
      quatLeftMulIsometry qK norm_qK := by
  apply LinearIsometryEquiv.ext
  intro v
  change qI * (qJ * v) = qK * v
  rw [← mul_assoc]
  have hijk : qI * qJ = qK := by ext <;> simp [qI, qJ, qK]
  rw [hijk]

/-- For EVERY quaternion `v : ℍ`, `qK * v` is orthogonal to `v`, so `‖qK * v - v‖ = √2 ‖v‖`. -/
theorem norm_qK_mul_sub_self (v : ℍ) : ‖qK * v - v‖ = Real.sqrt 2 * ‖v‖ := by
  have hsq : ‖qK * v - v‖ ^ 2 = 2 * ‖v‖ ^ 2 := by
    rw [← real_inner_self_eq_norm_sq, ← real_inner_self_eq_norm_sq,
        Quaternion.inner_self, Quaternion.inner_self]
    simp [qK, Quaternion.normSq_def']
    ring
  have hlhs : 0 ≤ ‖qK * v - v‖ := norm_nonneg _
  have hrhs : 0 ≤ Real.sqrt 2 * ‖v‖ := mul_nonneg (Real.sqrt_nonneg 2) (norm_nonneg v)
  have hsq' : (Real.sqrt 2 * ‖v‖) ^ 2 = 2 * ‖v‖ ^ 2 := by
    rw [mul_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
  nlinarith

/-- **CAPSTONE 2B-1 (General Geometry of `curvedQuatTriangle`, `.mathematics`):**
For the explicit inverse-consistent `O(4)` triangle family `curvedQuatTriangle` on `ℍ`:
1. `IsSymmConsistent curvedQuatTriangle` and `¬ IsExactIsometryHub curvedQuatTriangle`;
2. The triangle holonomy equals `L_{qK}`, producing exact defect `‖Hol v - v‖ = √2 ‖v‖` for
   EVERY `v : ℍ`;
3. For EVERY candidate `O(4)` hub `U : Fin 3 → (ℍ ≃ₗᵢ[ℝ] ℍ)` and EVERY `v : ℍ`, at least one
   of the three triangle edges suffers routing error `≥ √2 ‖v‖ / 3` along the `R`-orbit of `v`.
*(Note: a triangle holonomy obstruction does NOT by itself require non-abelianity; genuine
non-abelian commutator obstruction is proved in `nonabelian_commutator_loop_obstruction` below.)* -/
theorem curvedQuatTriangle_holonomy_obstruction :
    IsSymmConsistent curvedQuatTriangle ∧
    ¬ IsExactIsometryHub curvedQuatTriangle ∧
    ((curvedQuatTriangle 2 0).trans (curvedQuatTriangle 1 2)).trans (curvedQuatTriangle 0 1) =
      quatLeftMulIsometry qK norm_qK ∧
    (∀ v : ℍ,
      ‖curvedQuatTriangle 0 1 (curvedQuatTriangle 1 2 (curvedQuatTriangle 2 0 v)) - v‖ =
        Real.sqrt 2 * ‖v‖) ∧
    (∀ (U : Fin 3 → (ℍ ≃ₗᵢ[ℝ] ℍ)) (v : ℍ),
      let y₂ := curvedQuatTriangle 2 0 v
      let y₁ := curvedQuatTriangle 1 2 y₂
      Real.sqrt 2 * ‖v‖ / 3 ≤ ‖curvedQuatTriangle 0 1 y₁ - (U 0).symm (U 1 y₁)‖ ∨
      Real.sqrt 2 * ‖v‖ / 3 ≤ ‖curvedQuatTriangle 1 2 y₂ - (U 1).symm (U 2 y₂)‖ ∨
      Real.sqrt 2 * ‖v‖ / 3 ≤ ‖curvedQuatTriangle 2 0 v - (U 2).symm (U 0 v)‖) := by
  have hhol := curvedQuatTriangle_holonomy
  have hdef : ∀ v : ℍ,
      ‖curvedQuatTriangle 0 1 (curvedQuatTriangle 1 2 (curvedQuatTriangle 2 0 v)) - v‖ =
        Real.sqrt 2 * ‖v‖ := by
    intro v
    have heq : curvedQuatTriangle 0 1 (curvedQuatTriangle 1 2 (curvedQuatTriangle 2 0 v)) =
        qK * v := by
      have h := congrArg (fun f => f v) hhol
      simpa [LinearIsometryEquiv.trans_apply, quatLeftMulIsometry] using h
    rw [heq]
    exact norm_qK_mul_sub_self v
  have hnohub : ¬ IsExactIsometryHub curvedQuatTriangle := by
    intro hHub
    have htri : HasTrivialIsometryTriangles curvedQuatTriangle :=
      ((exactIsometryHub_iff_symm_and_triangle curvedQuatTriangle).mp hHub).2
    have h0 := congrArg (fun f => f (1 : ℍ)) (htri 0 1 2)
    have h1 : curvedQuatTriangle 0 1 (curvedQuatTriangle 1 2 (curvedQuatTriangle 2 0 (1 : ℍ))) =
        (1 : ℍ) := by
      simpa [LinearIsometryEquiv.trans_apply] using h0
    have hd := hdef (1 : ℍ)
    rw [h1, sub_self, norm_zero] at hd
    have hnorm1 : (0 : ℝ) < ‖(1 : ℍ)‖ := norm_pos_iff.mpr one_ne_zero
    have hsq2 : (0 : ℝ) < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
    linarith [mul_pos hsq2 hnorm1]
  refine ⟨curvedQuatTriangle_symm, hnohub, hhol, hdef, ?_⟩
  intro U v y₂ y₁
  have hbound := triangleHolonomy_le_sum_hub_errors curvedQuatTriangle U 0 1 2 v
  dsimp only at hbound
  rw [hdef v] at hbound
  by_contra h
  push Not at h
  linarith

/-- **CAPSTONE 2B-2 (Spine-Rooted `loheRHS` Instantiation on `curvedQuatTriangle`, `.rooted`):**
1. Explicitly certifies that EVERY transition edge `curvedQuatTriangle i j` intertwines
   spine-rooted `loheRHS` on ALL unit states `z ∈ S³`.
2. Instantiates `curvedQuatTriangle_holonomy_obstruction` on `loheRHS 1 qI = -qI` (`‖loheRHS 1 qI‖ = 1`),
   forcing exact triangle holonomy defect `√2` and worst-edge `O(4)` hub-routing error `≥ √2 / 3`
   for every candidate `O(4)` hub `U : Fin 3 → (ℍ ≃ₗᵢ[ℝ] ℍ)`. -/
theorem loheRHS_curvedQuatTriangle_obstruction :
    (∀ i j (z g : ℍ), inner ℝ z z = 1 →
      curvedQuatTriangle i j (loheRHS z g) =
        loheRHS (curvedQuatTriangle i j z) (curvedQuatTriangle i j g)) ∧
    inner ℝ (1 : ℍ) 1 = 1 ∧
    loheRHS (1 : ℍ) qI = -qI ∧
    ‖curvedQuatTriangle 0 1 (curvedQuatTriangle 1 2 (curvedQuatTriangle 2 0 (loheRHS (1 : ℍ) qI))) -
      loheRHS (1 : ℍ) qI‖ = Real.sqrt 2 ∧
    (∀ U : Fin 3 → (ℍ ≃ₗᵢ[ℝ] ℍ),
      let v := loheRHS (1 : ℍ) qI
      let y₂ := curvedQuatTriangle 2 0 v
      let y₁ := curvedQuatTriangle 1 2 y₂
      Real.sqrt 2 / 3 ≤ ‖curvedQuatTriangle 0 1 y₁ - (U 0).symm (U 1 y₁)‖ ∨
      Real.sqrt 2 / 3 ≤ ‖curvedQuatTriangle 1 2 y₂ - (U 1).symm (U 2 y₂)‖ ∨
      Real.sqrt 2 / 3 ≤ ‖curvedQuatTriangle 2 0 v - (U 2).symm (U 0 v)‖) := by
  have hequiv : ∀ i j (z g : ℍ), inner ℝ z z = 1 →
      curvedQuatTriangle i j (loheRHS z g) =
        loheRHS (curvedQuatTriangle i j z) (curvedQuatTriangle i j g) :=
    fun i j z g hz => loheRHS_equivariant_of_linearIsometryEquiv (curvedQuatTriangle i j) g hz
  have hz1 : inner ℝ (1 : ℍ) 1 = 1 := by rw [Quaternion.inner_self, map_one]
  have hvnorm : ‖loheRHS (1 : ℍ) qI‖ = 1 := by
    rw [loheRHS_one_qI, norm_neg, norm_qI]
  obtain ⟨_, _, _, hdef, hhub⟩ := curvedQuatTriangle_holonomy_obstruction
  refine ⟨hequiv, hz1, loheRHS_one_qI, ?_, ?_⟩
  · rw [hdef (loheRHS (1 : ℍ) qI), hvnorm, mul_one]
  · intro U
    have h := hhub U (loheRHS (1 : ℍ) qI)
    simpa [hvnorm] using h

/-- Group commutator loop `A ∘ B ∘ A⁻¹ ∘ B⁻¹` of two linear isometries `A, B : E ≃ₗᵢ[ℝ] E`. -/
noncomputable def commutatorLoop {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (A B : E ≃ₗᵢ[ℝ] E) : E ≃ₗᵢ[ℝ] E :=
  B.symm.trans (A.symm.trans (B.trans A))

/-- **Abelian Vanishing:** For ANY commuting pair of linear isometries (`A.trans B = B.trans A`),
the commutator loop `A ∘ B ∘ A⁻¹ ∘ B⁻¹` is identically `refl` (zero defect on every vector). -/
theorem commutatorLoop_eq_refl_of_commute
    {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (A B : E ≃ₗᵢ[ℝ] E) (hcomm : A.trans B = B.trans A) :
    commutatorLoop A B = LinearIsometryEquiv.refl ℝ E := by
  apply LinearIsometryEquiv.ext
  intro v
  change A (B (A.symm (B.symm v))) = v
  have hba : B (A (A.symm (B.symm v))) = A (B (A.symm (B.symm v))) := by
    have h := congrArg (fun f => f (A.symm (B.symm v))) hcomm
    simpa [LinearIsometryEquiv.trans_apply] using h
  rw [← hba, A.apply_symm_apply, B.apply_symm_apply]

/-- Explicit 4-model inverse-consistent `O(4)` commutator plaquette on `ℍ`:
edges `0←1: L_{qI}`, `1←2: L_{qJ}`, `2←3: L_{qI}⁻¹`, `3←0: L_{qJ}⁻¹` (and inverses on reversals).
Its 4-cycle holonomy is the exact group commutator `commutatorLoop L_{qI} L_{qJ} = -id`. -/
noncomputable def commutatorPlaquette : Fin 4 → Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ)
  | 0, 1 => quatLeftMulIsometry qI norm_qI
  | 1, 0 => (quatLeftMulIsometry qI norm_qI).symm
  | 1, 2 => quatLeftMulIsometry qJ norm_qJ
  | 2, 1 => (quatLeftMulIsometry qJ norm_qJ).symm
  | 2, 3 => (quatLeftMulIsometry qI norm_qI).symm
  | 3, 2 => quatLeftMulIsometry qI norm_qI
  | 3, 0 => (quatLeftMulIsometry qJ norm_qJ).symm
  | 0, 3 => quatLeftMulIsometry qJ norm_qJ
  | _, _ => LinearIsometryEquiv.refl ℝ ℍ

theorem commutatorPlaquette_symm : IsSymmConsistent commutatorPlaquette := by
  intro i j
  fin_cases i <;> fin_cases j <;> simp [commutatorPlaquette] <;> rfl

/-- **CAPSTONE 2B-3 (Genuine Non-Abelian Commutator Loop Obstruction, `.rooted`):**
Establishes the strict abelian vs. non-abelian holonomy dichotomy on `ℍ` and spine-rooted `loheRHS`:
1. **Abelian sector vanishes identically:** for ANY commuting pair `A, B`, `commutatorLoop A B = refl`.
2. **Non-abelian `SU(2) ⊂ O(4)` commutator loop equals `-id`:** for `A = L_{qI}` and `B = L_{qJ}`
   (which do NOT commute: `A (B 1) = qK ≠ -qK = B (A 1)`), both intertwine spine-rooted `loheRHS`
   on all unit states, and `commutatorLoop A B v = -v` for EVERY `v : ℍ`, giving antipodal defect
   `‖commutatorLoop A B v - v‖ = 2 ‖v‖` (strictly impossible for the commutator loop of any
   commuting pair of linear isometries).
3. **4-plaquette hub obstruction:** `commutatorPlaquette` is inverse-consistent, its 4-cycle
   holonomy equals `commutatorLoop A B` identically on every `v : ℍ`, every edge intertwines
   spine-rooted `loheRHS`, `¬ IsExactIsometryHub commutatorPlaquette`, EVERY candidate `O(4)` hub
   `U : Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ)` suffers worst-edge error `≥ ‖v‖ / 2` along the 4-plaquette orbit of
   `v`, and on `v = loheRHS 1 qI = -qI` the commutator defect is `2` with worst-edge `O(4)` hub
   error `≥ 1 / 2`. -/
theorem nonabelian_commutator_loop_obstruction :
    let A := quatLeftMulIsometry qI norm_qI
    let B := quatLeftMulIsometry qJ norm_qJ
    (∀ (C D : ℍ ≃ₗᵢ[ℝ] ℍ), C.trans D = D.trans C →
      commutatorLoop C D = LinearIsometryEquiv.refl ℝ ℍ) ∧
    (A.trans B ≠ B.trans A) ∧
    (∀ v : ℍ, commutatorLoop A B v = -v ∧ ‖commutatorLoop A B v - v‖ = 2 * ‖v‖) ∧
    (∀ v : ℍ,
      commutatorPlaquette 0 1 (commutatorPlaquette 1 2 (commutatorPlaquette 2 3
        (commutatorPlaquette 3 0 v))) = commutatorLoop A B v) ∧
    IsSymmConsistent commutatorPlaquette ∧
    (∀ i j (z g : ℍ), inner ℝ z z = 1 →
      commutatorPlaquette i j (loheRHS z g) =
        loheRHS (commutatorPlaquette i j z) (commutatorPlaquette i j g)) ∧
    ¬ IsExactIsometryHub commutatorPlaquette ∧
    (∀ (U : Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ)) (v : ℍ),
      let y₃ := commutatorPlaquette 3 0 v
      let y₂ := commutatorPlaquette 2 3 y₃
      let y₁ := commutatorPlaquette 1 2 y₂
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 0 1 y₁ - (U 0).symm (U 1 y₁)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 1 2 y₂ - (U 1).symm (U 2 y₂)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 2 3 y₃ - (U 2).symm (U 3 y₃)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 3 0 v - (U 3).symm (U 0 v)‖) ∧
    (‖commutatorLoop A B (loheRHS (1 : ℍ) qI) - loheRHS (1 : ℍ) qI‖ = 2 ∧
      ∀ U : Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ),
        let v := loheRHS (1 : ℍ) qI
        let y₃ := commutatorPlaquette 3 0 v
        let y₂ := commutatorPlaquette 2 3 y₃
        let y₁ := commutatorPlaquette 1 2 y₂
        (1 / 2 : ℝ) ≤ ‖commutatorPlaquette 0 1 y₁ - (U 0).symm (U 1 y₁)‖ ∨
        (1 / 2 : ℝ) ≤ ‖commutatorPlaquette 1 2 y₂ - (U 1).symm (U 2 y₂)‖ ∨
        (1 / 2 : ℝ) ≤ ‖commutatorPlaquette 2 3 y₃ - (U 2).symm (U 3 y₃)‖ ∨
        (1 / 2 : ℝ) ≤ ‖commutatorPlaquette 3 0 v - (U 3).symm (U 0 v)‖) := by
  intro A B
  have hnoncomm : A.trans B ≠ B.trans A := by
    intro h
    have h1 := congrArg (fun f => f (1 : ℍ)) h
    change qJ * (qI * (1 : ℍ)) = qI * (qJ * (1 : ℍ)) at h1
    have hc := congrArg (fun q : ℍ => q.imK) h1
    simp [qI, qJ] at hc
    norm_num at hc
  have hloop_neg : ∀ v : ℍ, commutatorLoop A B v = -v := by
    intro v
    change qI * (qJ * (star qI * (star qJ * v))) = -v
    have hprod : qI * (qJ * (star qI * star qJ)) = (-1 : ℍ) := by
      ext <;> simp [qI, qJ] <;> rfl
    calc qI * (qJ * (star qI * (star qJ * v)))
        = (qI * (qJ * (star qI * star qJ))) * v := by simp only [mul_assoc]
      _ = (-1 : ℍ) * v := by rw [hprod]
      _ = -v := by simp
  have hloop_norm : ∀ v : ℍ, ‖commutatorLoop A B v - v‖ = 2 * ‖v‖ := by
    intro v
    rw [hloop_neg v]
    have heq : -v - v = (-2 : ℝ) • v := by
      rw [neg_smul, two_smul]; abel
    rw [heq, norm_smul, Real.norm_eq_abs]
    norm_num
  have h4bound : ∀ (U : Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ)) (v : ℍ),
      let y₃ := commutatorPlaquette 3 0 v
      let y₂ := commutatorPlaquette 2 3 y₃
      let y₁ := commutatorPlaquette 1 2 y₂
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 0 1 y₁ - (U 0).symm (U 1 y₁)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 1 2 y₂ - (U 1).symm (U 2 y₂)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 2 3 y₃ - (U 2).symm (U 3 y₃)‖ ∨
      ‖v‖ / 2 ≤ ‖commutatorPlaquette 3 0 v - (U 3).symm (U 0 v)‖ := by
    intro U v y₃ y₂ y₁
    let T : Fin 4 → Fin 4 → (ℍ ≃ₗᵢ[ℝ] ℍ) := fun i j => (U j).trans (U i).symm
    have hTloop : T 0 1 (T 1 2 (T 2 3 (T 3 0 v))) = v := by
      simp [T]
    have hRloop : commutatorPlaquette 0 1 y₁ = commutatorLoop A B v := rfl
    have htel : commutatorPlaquette 0 1 y₁ - v =
        (commutatorPlaquette 0 1 y₁ - T 0 1 y₁) +
        T 0 1 (commutatorPlaquette 1 2 y₂ - T 1 2 y₂) +
        T 0 1 (T 1 2 (commutatorPlaquette 2 3 y₃ - T 2 3 y₃)) +
        T 0 1 (T 1 2 (T 2 3 (commutatorPlaquette 3 0 v - T 3 0 v))) := by
      simp only [map_sub]
      change commutatorPlaquette 0 1 y₁ - v =
        (commutatorPlaquette 0 1 y₁ - T 0 1 y₁) +
        (T 0 1 y₁ - T 0 1 (T 1 2 y₂)) +
        (T 0 1 (T 1 2 y₂) - T 0 1 (T 1 2 (T 2 3 y₃))) +
        (T 0 1 (T 1 2 (T 2 3 y₃)) - T 0 1 (T 1 2 (T 2 3 (T 3 0 v))))
      rw [hTloop]
      abel
    have htri : ‖commutatorPlaquette 0 1 y₁ - v‖ ≤
        ‖commutatorPlaquette 0 1 y₁ - T 0 1 y₁‖ +
        ‖commutatorPlaquette 1 2 y₂ - T 1 2 y₂‖ +
        ‖commutatorPlaquette 2 3 y₃ - T 2 3 y₃‖ +
        ‖commutatorPlaquette 3 0 v - T 3 0 v‖ := by
      rw [htel]
      have h1 := norm_add_le
        ((commutatorPlaquette 0 1 y₁ - T 0 1 y₁) +
          T 0 1 (commutatorPlaquette 1 2 y₂ - T 1 2 y₂) +
          T 0 1 (T 1 2 (commutatorPlaquette 2 3 y₃ - T 2 3 y₃)))
        (T 0 1 (T 1 2 (T 2 3 (commutatorPlaquette 3 0 v - T 3 0 v))))
      have h2 := norm_add_le
        ((commutatorPlaquette 0 1 y₁ - T 0 1 y₁) +
          T 0 1 (commutatorPlaquette 1 2 y₂ - T 1 2 y₂))
        (T 0 1 (T 1 2 (commutatorPlaquette 2 3 y₃ - T 2 3 y₃)))
      have h3 := norm_add_le
        (commutatorPlaquette 0 1 y₁ - T 0 1 y₁)
        (T 0 1 (commutatorPlaquette 1 2 y₂ - T 1 2 y₂))
      rw [(T 0 1).norm_map, (T 1 2).norm_map, (T 2 3).norm_map] at h1
      rw [(T 0 1).norm_map, (T 1 2).norm_map] at h2
      rw [(T 0 1).norm_map] at h3
      linarith
    have hnormR : ‖commutatorPlaquette 0 1 y₁ - v‖ = 2 * ‖v‖ := by
      rw [hRloop, hloop_norm v]
    rw [hnormR] at htri
    simp only [T, LinearIsometryEquiv.trans_apply] at htri
    by_contra h
    push Not at h
    linarith
  have hnohub : ¬ IsExactIsometryHub commutatorPlaquette := by
    rintro ⟨U, hU⟩
    have hb := h4bound U (1 : ℍ)
    have h01 : commutatorPlaquette 0 1 (commutatorPlaquette 1 2 (commutatorPlaquette 2 3
        (commutatorPlaquette 3 0 (1 : ℍ)))) -
        (U 0).symm (U 1 (commutatorPlaquette 1 2 (commutatorPlaquette 2 3
          (commutatorPlaquette 3 0 (1 : ℍ))))) = 0 := by
      rw [hU 0 1]; simp
    have h12 : commutatorPlaquette 1 2 (commutatorPlaquette 2 3 (commutatorPlaquette 3 0 (1 : ℍ))) -
        (U 1).symm (U 2 (commutatorPlaquette 2 3 (commutatorPlaquette 3 0 (1 : ℍ)))) = 0 := by
      rw [hU 1 2]; simp
    have h23 : commutatorPlaquette 2 3 (commutatorPlaquette 3 0 (1 : ℍ)) -
        (U 2).symm (U 3 (commutatorPlaquette 3 0 (1 : ℍ))) = 0 := by
      rw [hU 2 3]; simp
    have h30 : commutatorPlaquette 3 0 (1 : ℍ) - (U 3).symm (U 0 (1 : ℍ)) = 0 := by
      rw [hU 3 0]; simp
    dsimp only at hb
    rw [h01, h12, h23, h30, norm_zero] at hb
    have hpos : (0 : ℝ) < ‖(1 : ℍ)‖ / 2 := by
      have : (0 : ℝ) < ‖(1 : ℍ)‖ := norm_pos_iff.mpr one_ne_zero
      linarith
    rcases hb with h | h | h | h <;> linarith
  have hvnorm : ‖loheRHS (1 : ℍ) qI‖ = 1 := by rw [loheRHS_one_qI, norm_neg, norm_qI]
  refine ⟨fun C D hC => commutatorLoop_eq_refl_of_commute C D hC,
    hnoncomm, fun v => ⟨hloop_neg v, hloop_norm v⟩,
    fun _ => rfl,
    commutatorPlaquette_symm,
    fun i j z g hz => loheRHS_equivariant_of_linearIsometryEquiv (commutatorPlaquette i j) g hz,
    hnohub, h4bound, ?_⟩
  refine ⟨?_, ?_⟩
  · rw [hloop_norm (loheRHS (1 : ℍ) qI), hvnorm, mul_one]
  · intro U
    have h := h4bound U (loheRHS (1 : ℍ) qI)
    simpa [hvnorm] using h

/-- Explicit ℝ-linear projection `Im ℍ → ℝ³` identifying pure-imaginary quaternions with `Fin 3 → ℝ`. -/
def imQuatToR3 (q : ℍ) : Fin 3 → ℝ := ![q.imI, q.imJ, q.imK]

/-- Explicit inverse embedding `ℝ³ → Im ℍ` mapping `v = ![v₀, v₁, v₂]` to `⟨0, v₀, v₁, v₂⟩`. -/
def r3ToImQuat (v : Fin 3 → ℝ) : ℍ := ⟨0, v 0, v 1, v 2⟩

theorem r3ToImQuat_re (v : Fin 3 → ℝ) : (r3ToImQuat v).re = 0 := rfl

theorem imQuatToR3_r3ToImQuat (v : Fin 3 → ℝ) : imQuatToR3 (r3ToImQuat v) = v := by
  ext i; fin_cases i <;> rfl

theorem r3ToImQuat_imQuatToR3 {q : ℍ} (hq : q.re = 0) : r3ToImQuat (imQuatToR3 q) = q := by
  ext <;> simp [r3ToImQuat, imQuatToR3, hq]

theorem imQuatToR3_add (p q : ℍ) : imQuatToR3 (p + q) = imQuatToR3 p + imQuatToR3 q := by
  ext i; fin_cases i <;> simp [imQuatToR3]

theorem imQuatToR3_smul (a : ℝ) (q : ℍ) : imQuatToR3 (a • q) = a • imQuatToR3 q := by
  ext i; fin_cases i <;> simp [imQuatToR3]

theorem imQuatToR3_qI : imQuatToR3 qI = Jx := by
  ext i; fin_cases i <;> simp [imQuatToR3, qI, Jx]

theorem imQuatToR3_qJ : imQuatToR3 qJ = Jy := by
  ext i; fin_cases i <;> simp [imQuatToR3, qJ, Jy]

theorem imQuatToR3_qK : imQuatToR3 qK = Jz := by
  ext i; fin_cases i <;> simp [imQuatToR3, qK, Jz]

/-- **CAPSTONE 2B-4 (Exact `𝔰𝔲(2) ≅ 𝔰𝔬(3)` Lie-Algebra Bracket Identity with `1/2` Normalization):**
For ALL pure-imaginary quaternions `p, q : ℍ` (`p.re = 0`, `q.re = 0`), the rescaled quaternion
commutator `(1/2) • (p * q - q * p)` is again pure-imaginary AND `imQuatToR3` maps it EXACTLY
to the `𝔰𝔬(3)` cross-product bracket `imQuatToR3 p ⨯₃ imQuatToR3 q`. -/
theorem imQuatToR3_bracket_eq_cross (p q : ℍ) (hp : p.re = 0) (hq : q.re = 0) :
    ((1 / 2 : ℝ) • (p * q - q * p)).re = 0 ∧
    imQuatToR3 ((1 / 2 : ℝ) • (p * q - q * p)) = imQuatToR3 p ⨯₃ imQuatToR3 q := by
  refine ⟨?_, ?_⟩
  · simp [hp, hq]; ring
  · ext i
    fin_cases i <;> simp [imQuatToR3, cross_apply, hp, hq] <;> ring

/-- **Explicit Bijective ℝ-Linear Lie Isomorphism `(Im ℍ, ½[·,·]) ≅ (ℝ³, ⨯₃)`:**
Combines ℝ-linearity (`imQuatToR3_add`, `imQuatToR3_smul`), explicit two-sided bijectivity with
`r3ToImQuat` on `{q : ℍ | q.re = 0}`, exact bracket preservation `imQuatToR3_bracket_eq_cross`,
and recovery of `PlaquetteCurvature.plaquette_so3` on `(a • qI, b • qJ)`. -/
theorem imQuatToR3_lie_isomorphism :
    (∀ p q : ℍ, imQuatToR3 (p + q) = imQuatToR3 p + imQuatToR3 q) ∧
    (∀ (a : ℝ) (q : ℍ), imQuatToR3 (a • q) = a • imQuatToR3 q) ∧
    (∀ v : Fin 3 → ℝ, (r3ToImQuat v).re = 0 ∧ imQuatToR3 (r3ToImQuat v) = v) ∧
    (∀ q : ℍ, q.re = 0 → r3ToImQuat (imQuatToR3 q) = q) ∧
    (∀ p q : ℍ, p.re = 0 → q.re = 0 →
      ((1 / 2 : ℝ) • (p * q - q * p)).re = 0 ∧
      imQuatToR3 ((1 / 2 : ℝ) • (p * q - q * p)) = imQuatToR3 p ⨯₃ imQuatToR3 q) :=
  ⟨imQuatToR3_add, imQuatToR3_smul, fun v => ⟨r3ToImQuat_re v, imQuatToR3_r3ToImQuat v⟩,
   fun _ hq => r3ToImQuat_imQuatToR3 hq, fun p q hp hq => imQuatToR3_bracket_eq_cross p q hp hq⟩

/-- Direct `PlaquetteCurvature.plaquette_so3` instantiation through the `imQuatToR3` Lie homomorphism. -/
theorem imQuatToR3_plaquette_so3 (a b : ℝ) :
    imQuatToR3 ((1 / 2 : ℝ) • ((a • qI) * (b • qJ) - (b • qJ) * (a • qI))) =
      (a • Jx) ⨯₃ (b • Jy) ∧
    (a • Jx) ⨯₃ (b • Jy) = (a * b) • Jz ∧ Jz ≠ 0 := by
  have hp : (a • qI).re = 0 := by simp [qI]
  have hq : (b • qJ).re = 0 := by simp [qJ]
  have hhom := (imQuatToR3_bracket_eq_cross (a • qI) (b • qJ) hp hq).2
  have h1 : imQuatToR3 (a • qI) = a • Jx := by rw [imQuatToR3_smul, imQuatToR3_qI]
  have h2 : imQuatToR3 (b • qJ) = b • Jy := by rw [imQuatToR3_smul, imQuatToR3_qJ]
  rw [h1, h2] at hhom
  obtain ⟨hcross, hne⟩ := plaquette_so3 a b
  exact ⟨hhom, hcross, hne⟩

end Capstone2

/-! ## 3. Sector 3: Universal von Mises Curvature, Supercritical CLR Law & Finite-Grid Gibbs Counterpart -/

section Capstone3

/-- **Universal 2D von Mises Fisher–Rao Curvature & Legendre Capacity Law (`∀ K > 0`, `.mathematics`):**
Cleanly collects the equilibrium-independent laws holding for EVERY `K > 0` (separated from
the CLR equilibrium law below so universal geometry is not conflated with equilibrium identities):
1. Strict positive-definiteness of the Fisher–Rao metric (`0 < gKK K`, `0 < gMuMu K`);
2. Strict positivity of BOTH curvature numerator factors (`0 < F₁(K)` and `0 < curvatureFactor2 K`),
   directly driving `vonMisesGaussianCurvature K < 0` through `vonMisesGaussianCurvature_eq_factored`;
3. Exact Legendre identity `K * R₀(K) - logPartition K = channelCapacity K` and global strict
   monotonicity `StrictMonoOn channelCapacity (Set.Ici 0)`. -/
theorem universal_vonMises_curvature_and_capacity_law :
    StrictMonoOn channelCapacity (Set.Ici 0) ∧
    ∀ K : ℝ, 0 < K →
      let F1 := 2 * R0 K - K * (1 - R0 K ^ 2)
      0 < gKK K ∧ 0 < gMuMu K ∧
      0 < F1 ∧ 0 < curvatureFactor2 K ∧
      vonMisesGaussianCurvature K =
        -(F1 * curvatureFactor2 K) / (4 * (gKK K * gMuMu K) ^ 2) ∧
      vonMisesGaussianCurvature K < 0 ∧
      K * R0 K - logPartition K = channelCapacity K ∧
      HasDerivAt channelCapacity (K * gKK K) K := by
  refine ⟨channelCapacity_strictMonoOn, fun K hK => ?_⟩
  dsimp only
  have hF1 : 0 < 2 * R0 K - K * (1 - R0 K ^ 2) := by linarith [scha_sharp K hK]
  have hF2 : 0 < curvatureFactor2 K := curvatureFactor2_pos K hK
  have hfact : vonMisesGaussianCurvature K =
      -((2 * R0 K - K * (1 - R0 K ^ 2)) * curvatureFactor2 K) /
        (4 * (gKK K * gMuMu K) ^ 2) := vonMisesGaussianCurvature_eq_factored hK.ne'
  have hgKK : 0 < gKK K := gKK_pos hK
  have hgMu : 0 < gMuMu K := gMuMu_pos hK
  have hKneg : vonMisesGaussianCurvature K < 0 := by
    rw [hfact]
    have hnum : -((2 * R0 K - K * (1 - R0 K ^ 2)) * curvatureFactor2 K) < 0 :=
      neg_lt_zero.mpr (mul_pos hF1 hF2)
    have hden : 0 < 4 * (gKK K * gMuMu K) ^ 2 := by positivity
    exact div_neg_of_neg_of_pos hnum hden
  exact ⟨hgKK, hgMu, hF1, hF2, hfact, hKneg,
    (channelCapacity_eq_legendre_sup K).1,
    hasDerivAt_channelCapacity_eq_mul_gKK K hK.ne'⟩

/-- **Full Supercritical Threshold Equivalence (Spine-Rooted on `clrDrift`, `.rooted`):**
For any `η > 0, r > 0, c > 0`, a strictly positive CLR equilibrium `clrDrift η r c K = 0`
exists IF AND ONLY IF `4 < r * c`. -/
theorem clrDrift_pos_root_iff_supercritical
    {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) (hc : 0 < c) :
    (∃ K : ℝ, 0 < K ∧ clrDrift η r c K = 0) ↔ 4 < r * c :=
  (clrDrift_fixedPoint_iff_supercritical hη.ne' hr hc).1

/-- **CAPSTONE 3 — Supercritical CLR Equilibrium, Turán Hessian Stability & Negative Curvature Law
(Spine-Rooted on `clrDrift` and `vonMisesPotential`, `.rooted`):**
From `η > 0`, `r > 0`, and the supercritical threshold `4 < r * c` alone (`0 < c` is DERIVED!):
1. **Pure equilibrium uniqueness:** `∃! Kstar, 0 < Kstar ∧ clrDrift η r c Kstar = 0`
   (matching the necessary and sufficient threshold in `clrDrift_pos_root_iff_supercritical`).
2. **Equilibrium-specific laws at every positive CLR equilibrium `K*`:**
   - **Anchored `vonMisesPotential` first and second derivatives:**
     `HasDerivAt (vonMisesPotential η r c) (-(clrDrift η r c K*)) K*` (hence `= 0`),
     `HasDerivAt (deriv (vonMisesPotential η r c)) (η * (2 / r - c * gKK K*)) K*`, and the
     **headline equilibrium Hessian identity**:
     `deriv (deriv (vonMisesPotential η r c)) K* = (η * c / K*) * F₁(K*) > 0`
     where `F₁(K*) = 2 R₀(K*) - K*(1 - R₀(K*)²) > 0`.
   - **Negative Gaussian curvature directly deduced from `F₁(K*) > 0` and `F₂(K*) > 0`:**
     exports `0 < F₁(K*)`, `0 < curvatureFactor2 K*`, the factored identity
     `vonMisesGaussianCurvature K* = -(F₁(K*) * F₂(K*)) / (4 * (gKK K* * gMuMu K*)²)`, and
     deduces `vonMisesGaussianCurvature K* < 0` directly from those factors.
   - **General equilibrium angular-metric identity (ALL `c > 0`):**
     `gMuMu K* = 2 * K* ^ 2 / (r * c)` (and when `c = 1`,
     `vonMisesPotential η r 1 K* / η = channelCapacity K* - K* ^ 2 / r`). -/
theorem unified_clr_equilibrium_curvature_law
    {η r c : ℝ} (hη : 0 < η) (hr : 0 < r) (hsup : 4 < r * c) :
    0 < c ∧
    (∃! Kstar : ℝ, 0 < Kstar ∧ clrDrift η r c Kstar = 0) ∧
    (∀ Kstar : ℝ, 0 < Kstar → clrDrift η r c Kstar = 0 →
      let F1 := 2 * R0 Kstar - Kstar * (1 - R0 Kstar ^ 2)
      HasDerivAt (vonMisesPotential η r c) (-(clrDrift η r c Kstar)) Kstar ∧
      HasDerivAt (deriv (vonMisesPotential η r c)) (η * (2 / r - c * gKK Kstar)) Kstar ∧
      deriv (deriv (vonMisesPotential η r c)) Kstar = (η * c / Kstar) * F1 ∧
      0 < deriv (deriv (vonMisesPotential η r c)) Kstar ∧
      0 < F1 ∧ 0 < curvatureFactor2 Kstar ∧
      vonMisesGaussianCurvature Kstar =
        -(F1 * curvatureFactor2 Kstar) / (4 * (gKK Kstar * gMuMu Kstar) ^ 2) ∧
      vonMisesGaussianCurvature Kstar < 0 ∧
      gMuMu Kstar = 2 * Kstar ^ 2 / (r * c) ∧
      (c = 1 → vonMisesPotential η r 1 Kstar / η = channelCapacity Kstar - Kstar ^ 2 / r)) := by
  have hc : 0 < c := by nlinarith
  have hceff : 2 < r * c / 2 := by linarith
  obtain ⟨K0, ⟨hK0pos, hK0eq⟩, hK0uniq⟩ := scha_fixed_point_existsUnique_uncond hceff
  have hfp_iff : ∀ K : ℝ, clrDrift η r c K = 0 ↔ K = (r * c / 2) * R0 K := by
    intro K
    unfold clrDrift
    constructor
    · intro h
      have h0 : c * R0 K - 2 * K / r = 0 := (mul_eq_zero.mp h).resolve_left hη.ne'
      field_simp [hr.ne'] at h0 ⊢
      linarith
    · intro h
      have h0 : c * R0 K - 2 * K / r = 0 := by
        field_simp [hr.ne'] at h ⊢
        linarith
      rw [h0, mul_zero]
  have huniq : ∃! Kstar : ℝ, 0 < Kstar ∧ clrDrift η r c Kstar = 0 := by
    refine ⟨K0, ⟨hK0pos, (hfp_iff K0).mpr hK0eq⟩, ?_⟩
    intro K ⟨hKp, hKfp⟩
    exact hK0uniq K ⟨hKp, (hfp_iff K).mp hKfp⟩
  refine ⟨hc, huniq, ?_⟩
  intro Kstar hKpos hfp
  dsimp only
  have hF1 : 0 < 2 * R0 Kstar - Kstar * (1 - R0 Kstar ^ 2) := by
    linarith [scha_sharp Kstar hKpos]
  have hF2 : 0 < curvatureFactor2 Kstar := curvatureFactor2_pos Kstar hKpos
  have hfact : vonMisesGaussianCurvature Kstar =
      -((2 * R0 Kstar - Kstar * (1 - R0 Kstar ^ 2)) * curvatureFactor2 Kstar) /
        (4 * (gKK Kstar * gMuMu Kstar) ^ 2) := vonMisesGaussianCurvature_eq_factored hKpos.ne'
  have hKneg : vonMisesGaussianCurvature Kstar < 0 := by
    rw [hfact]
    have hnum : -((2 * R0 Kstar - Kstar * (1 - R0 Kstar ^ 2)) * curvatureFactor2 Kstar) < 0 :=
      neg_lt_zero.mpr (mul_pos hF1 hF2)
    have hden : 0 < 4 * (gKK Kstar * gMuMu Kstar) ^ 2 := by
      have hg1 : 0 < gKK Kstar := gKK_pos hKpos
      have hg2 : 0 < gMuMu Kstar := gMuMu_pos hKpos
      positivity
    exact div_neg_of_neg_of_pos hnum hden
  obtain ⟨_, hhess_eq, hhess_pos⟩ := clrPotential_hessian_pos_at_fixedPoint hη hc hKpos hfp
  obtain ⟨hgmu_eq, hcap_eq⟩ := clr_fixedPoint_metric_and_capacity hη.ne' hc.ne' hfp
  exact ⟨clrDrift_eq_neg_grad_vonMisesPotential η r c Kstar,
    clrPotential_second_deriv η r c Kstar hKpos.ne',
    hhess_eq, hhess_pos, hF1, hF2, hfact, hKneg, hgmu_eq, hcap_eq⟩

/-- **Finite Phase-Grid Cosine Fisher Response & Multi-Bond Tree Diagonalization (`GibbsMetric`):**
Finite-grid discrete counterpart to `CoherenceLandscapeCurvature`'s continuum susceptibility
`R₀'(K) = g_KK(K) = Var_{vM}(cos θ)`:
given ANY nonempty finite phase grid `θ : Fin N → ℝ` (`[NeZero N]`) with cosine observable
`A(i) = cos(θ i)` and coupling `K`:
1. The derivative of the finite-grid mean alignment `⟨cos θ⟩_K` with respect to coupling `K`
   equals the discrete thermal variance `Var_K(cos θ)` (`gibbsCov 1 (K • cos θ) (cos θ) (cos θ)`),
   which is always non-negative (`≥ 0`).
2. On a tree of `M` independent bonds `E_bond` with per-bond couplings `K_bond : E_bond → ℝ`
   over the same finite phase grid `θ`, the multi-bond Gibbs Fisher metric is strictly diagonal:
   cross-bond entries vanish identically (`e ≠ f ⇒ Cov = 0`), while each diagonal entry equals
   that bond's own cosine Fisher variance (`≥ 0`).
*(Scope boundary: finite-grid discrete counterpart only; continuum Riemann-sum convergence
as `N → ∞` to `CoherenceLandscapeCurvature.gKK` is explicitly outside scope here.)* -/
theorem finite_phaseGrid_cosine_fisher_response
    {N : ℕ} [NeZero N] {E_bond : Type*} [Fintype E_bond] [DecidableEq E_bond]
    (θ : Fin N → ℝ) (K : ℝ) (K_bond : E_bond → ℝ) :
    let cosObs : Fin N → ℝ := fun i => Real.cos (θ i)
    let uGrid : ℝ → Fin N → ℝ := fun k i => k * cosObs i
    let uTree : E_bond → Fin N → ℝ := fun e i => K_bond e * cosObs i
    HasDerivAt (fun k => gibbsMeanOf 1 (uGrid k) cosObs)
      (gibbsCov 1 (uGrid K) cosObs cosObs) K ∧
    0 ≤ gibbsCov 1 (uGrid K) cosObs cosObs ∧
    (∀ e f : E_bond, e ≠ f →
      gibbsCov 1 (bondEnergy uTree) (fun x => cosObs (x e)) (fun x => cosObs (x f)) = 0) ∧
    (∀ e : E_bond,
      gibbsCov 1 (bondEnergy uTree) (fun x => cosObs (x e)) (fun x => cosObs (x e)) =
        gibbsCov 1 (uGrid (K_bond e)) cosObs cosObs ∧
      0 ≤ gibbsCov 1 (uGrid (K_bond e)) cosObs cosObs) := by
  intro cosObs uGrid uTree
  refine ⟨?_, gibbsCov_self_nonneg 1 (uGrid K) cosObs, ?_, ?_⟩
  · have h := gibbsResponse_hasDerivAt (1 : ℝ) (fun _ : Fin N => (0 : ℝ)) cosObs cosObs K
    simpa [uGrid, cosObs] using h
  · intro e f hef
    exact tree_metric_offdiag 1 uTree hef cosObs cosObs
  · intro e
    exact ⟨tree_metric_diag 1 uTree e cosObs cosObs,
      gibbsCov_self_nonneg 1 (uGrid (K_bond e)) cosObs⟩

end Capstone3

/-! ## Registered Foundation Nodes (One Dedicated Decl per Claim) -/

section RegisteredNodes

-- `imports := []` denotes zero external/empirical imports per `Foundation/Meta.lean`;
-- Lean DAG dependencies and `.rooted` provenance are checked automatically by `Tools/GenViews.lean`.

def node_unified_base_warped_retraction_hub_law : NodeMeta :=
  { decl := ``unified_base_warped_retraction_hub_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CAPSTONE 1 (BASE + GRAM + DIRECTED LOHE HUB): zero-holonomy hub preserves base/fiber split with zero fiber leakage, gives exact tangent-step GRAM/retraction distance accounting for every J, and transports retraction & warped form",
    paper := "Coherence Lattice Manifold Unification (Families 2, 3, 6 & 7); synthesizes FiberBundleBaseRouting, GramWarpedMetric, OrthogonalHubFactorization, PlatonicOscillatorBridge" }

def node_unified_spine_quaternion_flat_hub_law : NodeMeta :=
  { decl := ``unified_spine_quaternion_flat_hub_law,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAPSTONE 2A (SPINE-ROOTED CHOICE-FREE FLAT QUATERNION HUB): choice-free transportedBase R j₀ B₀ preserves base/fiber split, intertwines loheRHS on all unit states, keeps base-driven steps fiber-leakage-free, and gives GRAM/shellProj 1 accounting",
    paper := "Coherence Lattice Manifold Unification (Families 2, 3, 6 & 7); rooted on Foundation.Rung0.loheRHS" }

def node_curvedQuatTriangle_holonomy_obstruction : NodeMeta :=
  { decl := ``curvedQuatTriangle_holonomy_obstruction,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CURVED QUATERNION TRIANGLE HOLONOMY: explicit inverse-consistent O(4) family on ℍ with holonomy L_k has defect √2‖v‖ for all v, ¬IsExactIsometryHub, and worst-edge O(4) hub error ≥ √2‖v‖/3",
    paper := "Coherence Lattice Manifold Unification (Families 3 & 7); uses OrthogonalHubFactorization" }

def node_loheRHS_curvedQuatTriangle_obstruction : NodeMeta :=
  { decl := ``loheRHS_curvedQuatTriangle_obstruction,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED CURVED TRIANGLE OBSTRUCTION ON loheRHS: every edge of curvedQuatTriangle intertwines loheRHS on unit states and forces worst-edge O(4) hub error ≥ √2/3 on loheRHS 1 qI = -qI",
    paper := "Coherence Lattice Manifold Unification (Families 3 & 7); rooted on Foundation.Rung0.loheRHS" }

def node_nonabelian_commutator_loop_obstruction : NodeMeta :=
  { decl := ``nonabelian_commutator_loop_obstruction,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED NON-ABELIAN COMMUTATOR LOOP OBSTRUCTION: commuting isometries have trivial commutator loop, while L_i, L_j on ℍ intertwine loheRHS and give 4-plaquette commutator loop -id, defect 2‖v‖, ¬IsExactIsometryHub, and worst-edge error ≥ 1/2 on loheRHS 1 qI",
    paper := "Coherence Lattice Manifold Unification (Families 3 & 7); rooted on Foundation.Rung0.loheRHS" }

def node_imQuatToR3_lie_isomorphism : NodeMeta :=
  { decl := ``imQuatToR3_lie_isomorphism,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT su(2) ≅ so(3) LIE ISOMORPHISM: imQuatToR3 and r3ToImQuat give an explicit bijective ℝ-linear isomorphism (Im ℍ, (1/2)[·,·]) ≅ (ℝ³, ⨯₃)",
    paper := "Coherence Lattice Manifold Unification (Family 7); bridges quaternion commutators to PlaquetteCurvature" }

def node_universal_vonMises_curvature_and_capacity_law : NodeMeta :=
  { decl := ``universal_vonMises_curvature_and_capacity_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIVERSAL 2D VON MISES CURVATURE & CAPACITY LAW (∀ K > 0): global StrictMonoOn channelCapacity on [0,∞), positive-definite Fisher metric, F₁>0 & F₂>0 directly driving K_Gauss(K) < 0",
    paper := "Coherence Lattice Manifold Unification (Family 5); summarizes CoherenceLandscapeCurvature" }

def node_clrDrift_pos_root_iff_supercritical : NodeMeta :=
  { decl := ``clrDrift_pos_root_iff_supercritical,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SPINE-ROOTED CLR SUPERCRITICAL THRESHOLD IFF: for η, r, c > 0, a positive CLR fixed point clrDrift η r c K = 0 exists iff 4 < r·c",
    paper := "Coherence Lattice Manifold Unification (Family 5); rooted on Foundation.Rung0.clrDrift" }

def node_unified_clr_equilibrium_curvature_law : NodeMeta :=
  { decl := ``unified_clr_equilibrium_curvature_law,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAPSTONE 3 (SPINE-ROOTED CLR EQUILIBRIUM HESSIAN & CURVATURE LAW): for η, r > 0 and 4 < r·c, unique K* > 0 has anchored V''(K*) = (η c / K*) F₁(K*) > 0, K_Gauss(K*) < 0 deduced from F₁, F₂ > 0, and gMuMu K* = 2 K*² / (r c)",
    paper := "Coherence Lattice Manifold Unification (Family 5); rooted on Foundation.Rung0.clrDrift & vonMisesPotential" }

def node_finite_phaseGrid_cosine_fisher_response : NodeMeta :=
  { decl := ``finite_phaseGrid_cosine_fisher_response,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FINITE PHASE-GRID COSINE FISHER RESPONSE: on any finite phase grid θ, d/dK ⟨cos θ⟩_K = Var_K(cos θ) ≥ 0 and multi-bond tree Fisher metric diagonalizes (discrete counterpart to CoherenceLandscapeCurvature)",
    paper := "Coherence Lattice Manifold Unification (Family 5); bridges GibbsMetric to finite-grid cosine coupling" }

end RegisteredNodes

end Foundation.Rung0.UnifiedManifold

#print axioms Foundation.Rung0.UnifiedManifold.linearIsometryEquiv_shellProj
#print axioms Foundation.Rung0.UnifiedManifold.linearIsometryEquiv_radialUnitNormal
#print axioms Foundation.Rung0.UnifiedManifold.linearIsometryEquiv_radialShellGrad
#print axioms Foundation.Rung0.UnifiedManifold.linearIsometryEquiv_sphereRetraction
#print axioms Foundation.Rung0.UnifiedManifold.unified_base_warped_retraction_hub_law
#print axioms Foundation.Rung0.UnifiedManifold.capstone1_nonvacuity_witness
#print axioms Foundation.Rung0.UnifiedManifold.unified_spine_quaternion_flat_hub_law
#print axioms Foundation.Rung0.UnifiedManifold.capstone2A_nonvacuity_witness
#print axioms Foundation.Rung0.UnifiedManifold.loheRHS_one_qI
#print axioms Foundation.Rung0.UnifiedManifold.inner_loheRHS_one_qI
#print axioms Foundation.Rung0.UnifiedManifold.curvedQuatTriangle_holonomy
#print axioms Foundation.Rung0.UnifiedManifold.norm_qK_mul_sub_self
#print axioms Foundation.Rung0.UnifiedManifold.curvedQuatTriangle_holonomy_obstruction
#print axioms Foundation.Rung0.UnifiedManifold.loheRHS_curvedQuatTriangle_obstruction
#print axioms Foundation.Rung0.UnifiedManifold.commutatorLoop_eq_refl_of_commute
#print axioms Foundation.Rung0.UnifiedManifold.nonabelian_commutator_loop_obstruction
#print axioms Foundation.Rung0.UnifiedManifold.imQuatToR3_bracket_eq_cross
#print axioms Foundation.Rung0.UnifiedManifold.imQuatToR3_lie_isomorphism
#print axioms Foundation.Rung0.UnifiedManifold.imQuatToR3_plaquette_so3
#print axioms Foundation.Rung0.UnifiedManifold.universal_vonMises_curvature_and_capacity_law
#print axioms Foundation.Rung0.UnifiedManifold.clrDrift_pos_root_iff_supercritical
#print axioms Foundation.Rung0.UnifiedManifold.unified_clr_equilibrium_curvature_law
#print axioms Foundation.Rung0.UnifiedManifold.finite_phaseGrid_cosine_fisher_response
