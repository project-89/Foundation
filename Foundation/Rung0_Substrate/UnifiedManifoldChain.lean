/-
Rung 0 (substrate) — UNIFIED MANIFOLD CAPSTONES (Integrative Synthesis across Rung-0 Pillars).

This module synthesizes Foundation's formalized Rung-0 geometric and analytic pillars across
five sectors (NOTE: Sectors 1–3 are independent integrative syntheses built on a shared substrate
library; Sector 4 welds the MotherSpine `SU(2)` trunk directly to `CouplingLaplacianPlatonic`,
`UniversalCouplingManifold`, `ZeroNNFrontierTheorems`, `HourglassNematicWaist`, and Wave 6):

- `CoherenceLandscapeCurvature` (Family 5: 2D von Mises Fisher–Rao metric, Legendre–Fenchel
  duality, intrinsic Liouville/Brioschi Gaussian curvature, global negative curvature, CLR `V''`)
- `GramWarpedMetric` (Family 2: GRAM warped pullback metric, fixed-endpoint path repulsion,
  Procrustes frame invariance, radial shell Fréchet gradients, shell-retraction accounting)
- `FiberBundleBaseRouting` (Families 3, 6 & 7: orthogonal base vs. routing-fiber split,
  hub-transport commutation, multi-modal spoke consistency, choice-free zero fiber leakage)
- `PlatonicOscillatorBridge` + `OrthogonalHubFactorization` + `PlatonicSubspaceGeometry` +
  `BridgeLohe` + `NormalizedResidualRetraction` + `GeneralizedDirectedLoheField`
- `PlaquetteCurvature` + `GibbsMetric` + `ChannelCapacity` + `CLR` + `BesselTuran`
- `MotherSpine` + `SpineSU2` + `CouplingLaplacianPlatonic` + `UniversalCouplingManifold` +
  `ZeroNNFrontierTheorems` + `HourglassNematicWaist` + `MultiHopCompositionObstruction` +
  `WorkingContextDelayedCredit` (Sector 4 trunk welds)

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
   - `imQuatToR3_lie_isomorphism` & `imQuatToR3_plaquette_so3` (`.mathematics`): explicit
     bijective ℝ-linear Lie-algebra isomorphism `(Im ℍ, (1/2)[·,·]) ≅ (ℝ³, ⨯₃)` (with helper
     `imQuatToR3_bracket_eq_cross`), recovering `PlaquetteCurvature.plaquette_so3` directly as a corollary.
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
5. **Sector 4 — Mother-Spine Trunk Unification (`.rooted` across `MotherSpine`, `SpineSU2`, `BridgeLohe`, `CouplingLaplacianPlatonic`, `UniversalCouplingManifold`, `ZeroNNFrontierTheorems`, `HourglassNematicWaist`, & Wave 6):**
   - `quat_nematic_force_eq_loheRHS`: proves on `S³ ⊂ ℍ` (for arbitrary `N : ℕ`, `‖q i‖ = 1`) that
     `quatNematicField q i = (1/N) ∑_j ⟪q_i, q_j⟫ q_j` equals `(nematicCov z).mulVec (z i)`, that
     `loheRHS` evaluated at `quatNematicField q i` equals `HourglassWaist.nematicTangentialForce z i`
     (both being `-P⊥(C_z z_i)`), exports the repulsive descent sign `⟪loheRHS, quatNematicField⟫ = -‖loheRHS‖²`,
     and proves `O(4)` equivariance and exact `participationRatio` invariance.
   - `motherSpine_su2_hourglass_nematic_trunk_law`: couples `MotherSpine`, `SpineSU2`,
     `CouplingLaplacianPlatonic`, `UniversalCouplingManifold`, `ZeroNNFrontierTheorems`, and
     `HourglassNematicWaist` through ONE unit-quaternion state `q` and its quenched Gram coupling
     `K_gram i j = (1/n) ⟪q_i, q_j⟫` (alongside the arbitrary-`K` spine baseline on `q`): proves
     `coupledLoheGradRHS (quatGramCoupling q) q k = loheRHS (q k) (quatNematicField q k)`,
     `couplingLoheHamiltonian (quatGramCoupling q) q = n * ‖C_z‖_F² = n / PR(z) = 4 n E_nem(z)`,
     the direct nonnegative-Gram `MotherSpine` / `SpineSU2` quenched snapshot
     (`motherEnergy = su2Energy = -2 n / PR(z)`, minimized at rank-1 collapse `PR = 1`, and
     `su2Flow = toMatrixℂ (-2 • loheRHS)` with `quatToR4` image `-2 • F_nem` and crowding-ascent
     inner product `+2 ‖loheRHS‖² ≥ 0`, explicitly opposing repulsive nematic anti-collapse `+F_nem`),
     the PR-fitted waist radius `r₀' = √(PR(z))` (`|K_cat(r₀', ℓ₀, ℓ₀)| = ‖C_z‖_F²`), and exact
     general satisfiability `(∃ ℓ, PR(z) = (catenoidRadius r₀ ℓ₀ ℓ)²) ↔ r₀² ≤ PR(z)`.
   - `motherSpine_wave6_transport_and_eligibility_bridge`: couples ONE `DihedralGroup m →* SU2`
     homomorphism (`3 ≤ m`), a **site-local** word assignment `wd : Fin n → List (DihedralGroup m)`,
     and ONE `MotherSpine` `SU(2)` state `s` (`tr ws i := ⟨φ (ws i).prod * (s i).frame, (s i).amp⟩`):
     exports explicitly that every dihedral `SU(2)` hom factors through the central `ℤ/2 = {1, -I₂}`
     subgroup (`∀ g, φ g = 1 ∨ φ g = negOneSU2`), and proves that single-site kernel edits
     (`Function.update wd i w'` for `r 2 :: wd i`, `(wd i).reverse`, or `perturbAt (r 2) (wd i) h_idx`)
     preserve `tr wd' = tr wd`, `SpineSU2.su2Energy`, `MotherSpine.motherEnergy`, `bondSig`, and
     `WorkingContextDelayedCredit.forwardElig = Foundation.Rung0.eligibility`, whereas non-kernel
     dihedral edits inside the same `DihedralGroup 3 →* SU(2)` transport family can change all three
     (witnessed strictly in-family in Part 3 below).
   - `capstone4_nonvacuity_witness`: concrete non-vacuity witnesses (`N = 8` antipodal quaternion basis
     with `PR = 4, r₀ = 2, F_nem = 0, |K_cat| = 1/4`; `n = 2` nonnegative-Gram pair `(1, qI)` with
     `MotherSpine.motherEnergy = SpineSU2.su2Energy = -2`; plus explicit in-family `DihedralGroup 3 →* SU(2)`
     sign-character witness `φ_sgn` showing a single-site kernel edit `update wd 1 [r 2]` preserves
     `tr wd_ker = tr wd` and `su2Energy = -8` (hence `motherEnergy = -8, bondSig 0 1 = 2` via
     `tr wd_ker = tr wd`), while a single-site non-kernel dihedral edit `update wd 1 [sr 0]` shifts
     `su2Energy = motherEnergy = 0` and `bondSig 0 1 = -2`).

HARD BOUNDARY (do not round up):
- Proves exact mathematical/geometric syntheses across Foundation's formalized Rung-0 substrate
  models. Does NOT claim empirical zero holonomy, exact isometric spokes, or exact von Mises
  statistics in arbitrary trained neural networks without measurement, nor continuum convergence
  of finite phase grids as `N → ∞`.
- Every homomorphism `φ : DihedralGroup m →* SU(2)` lands in the central subgroup `{1, -I₂}`
  (`DicyclicDihedralObstruction.dihedral_hom_su2_image_subset_pm_one`), so site-local dihedral
  `φ`-transport in Capstone 4C acts as a site-wise `ℤ/2` sign `±1` rather than a non-abelian `SU(2)`
  rotation; the contrast in `capstone4_nonvacuity_witness` Part 3 compares kernel vs. non-kernel
  edits strictly inside `DihedralGroup 3 →* SU(2)`.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.ChannelCapacity
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.CoherenceLandscapeCurvature
import Foundation.Rung0_Substrate.CouplingLaplacianPlatonic
import Foundation.Rung0_Substrate.DicyclicDihedralObstruction
import Foundation.Rung0_Substrate.FiberBundleBaseRouting
import Foundation.Rung0_Substrate.GeneralizedDirectedLoheField
import Foundation.Rung0_Substrate.GibbsMetric
import Foundation.Rung0_Substrate.GramWarpedMetric
import Foundation.Rung0_Substrate.HourglassNematicWaist
import Foundation.Rung0_Substrate.MotherSpine
import Foundation.Rung0_Substrate.MultiHopCompositionObstruction
import Foundation.Rung0_Substrate.NormalizedResidualRetraction
import Foundation.Rung0_Substrate.OrthogonalHubFactorization
import Foundation.Rung0_Substrate.PlaquetteCurvature
import Foundation.Rung0_Substrate.PlatonicOscillatorBridge
import Foundation.Rung0_Substrate.PlatonicSubspaceGeometry
import Foundation.Rung0_Substrate.UniversalCouplingManifold
import Foundation.Rung0_Substrate.WorkingContextDelayedCredit
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems

namespace Foundation.Rung0.UnifiedManifold

open Foundation.Meta Foundation.Bessel Foundation.Rung0
open Foundation.Rung0.CoherenceLandscape
open Foundation.Rung0.GramWarped
open Foundation.Rung0.FiberBundle
open Foundation.Rung0.OrthogonalHub
open Foundation.Rung0.PlatonicSubspace
open Foundation.Rung0.PlatonicOscillatorBridge
open Foundation.Rung0.CouplingLaplacianPlatonic
open Foundation.Rung0.UniversalCouplingManifold
open Foundation.Rung0.ZeroNNFrontier
open Foundation.Rung0.HourglassWaist
open Foundation.Rung0.MotherSpine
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

variable {ι τ E F : Type*} [Fintype τ]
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

/-! ## 4. Sector 4: Mother-Spine Trunk Unification (Quenched Gram-Coupling Spine Weld, Hourglass Waist & Wave 6) -/

section Capstone4
set_option linter.unusedVariables.analyzeTactics true

/-- Explicit coordinate map `ℍ → (Fin 4 → ℝ)` sending a quaternion to its four real components. -/
def quatToR4 (q : ℍ) : Fin 4 → ℝ := ![q.re, q.imI, q.imJ, q.imK]

/-- Quenched (frozen-state) real Gram coupling `K_gram(q)_{ij} := (1 / N) ⟪q_i, q_j⟫_ℝ`. -/
noncomputable def quatGramCoupling {N : ℕ} (q : Fin N → ℍ) (i j : Fin N) : ℝ :=
  (1 / (N : ℝ)) * inner ℝ (q i) (q j)

/-- Nonnegative lift of `quatGramCoupling` into `Spine.Coupling (Fin N)` when all pairwise inner
products are nonnegative (`∀ i j, 0 ≤ ⟪q_i, q_j⟫_ℝ`). -/
noncomputable def quatGramCouplingNN {N : ℕ} (q : Fin N → ℍ)
    (hnn : ∀ i j : Fin N, 0 ≤ inner ℝ (q i) (q j)) : Coupling (Fin N) :=
  fun i j => ⟨quatGramCoupling q i j, mul_nonneg (by positivity) (hnn i j)⟩

/-- Self-consistent pairwise quaternion nematic mean field `(1 / N) ∑_j ⟪q_i, q_j⟫ q_j` in `ℍ`. -/
noncomputable def quatNematicField {N : ℕ} (q : Fin N → ℍ) (i : Fin N) : ℍ :=
  ((1 / (N : ℝ)) : ℝ) • ∑ j : Fin N, inner ℝ (q i) (q j) • q j

lemma quatNematicField_eq_gramSum {N : ℕ} (q : Fin N → ℍ) (i : Fin N) :
    quatNematicField q i = ∑ j : Fin N, quatGramCoupling q i j • q j := by
  unfold quatNematicField quatGramCoupling
  rw [Finset.smul_sum]
  refine Finset.sum_congr rfl fun j _ => ?_
  rw [smul_smul]

lemma inner_quat_eq_dot_quatToR4 (p q : ℍ) :
    inner ℝ p q = ZeroNNFrontier.dot (quatToR4 p) (quatToR4 q) := by
  rw [Quaternion.inner_def]
  simp only [Quaternion.re_mul, Quaternion.re_star, Quaternion.imI_star, Quaternion.imJ_star,
    Quaternion.imK_star, ZeroNNFrontier.dot, Fin.sum_univ_four, quatToR4,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val]
  ring

lemma quatToR4_zero : quatToR4 (0 : ℍ) = 0 := by
  funext k; fin_cases k <;> rfl

lemma quatToR4_add (p q : ℍ) : quatToR4 (p + q) = quatToR4 p + quatToR4 q := by
  funext k; fin_cases k <;> simp [quatToR4]

lemma quatToR4_sub (p q : ℍ) : quatToR4 (p - q) = quatToR4 p - quatToR4 q := by
  funext k; fin_cases k <;> simp [quatToR4]

lemma quatToR4_neg (p : ℍ) : quatToR4 (-p) = -quatToR4 p := by
  funext k; fin_cases k <;> simp [quatToR4]

lemma quatToR4_smul (a : ℝ) (p : ℍ) : quatToR4 (a • p) = a • quatToR4 p := by
  funext k; fin_cases k <;> simp [quatToR4]

lemma quatToR4_sum {ι : Type*} (s : Finset ι) (f : ι → ℍ) :
    quatToR4 (∑ j ∈ s, f j) = ∑ j ∈ s, quatToR4 (f j) := by
  classical
  induction s using Finset.induction_on with
  | empty => simp [quatToR4_zero]
  | @insert a s ha ih =>
    rw [Finset.sum_insert ha, Finset.sum_insert ha, quatToR4_add, ih]

lemma quatToR4_injective : Function.Injective quatToR4 := by
  intro p q h
  have h0 := congrFun h 0
  have h1 := congrFun h 1
  have h2 := congrFun h 2
  have h3 := congrFun h 3
  simp [quatToR4] at h0 h1 h2 h3
  ext <;> assumption

/-- Every linear isometry `R : ℍ ≃ₗᵢ[ℝ] ℍ` acts on `quatToR4` by an orthogonal matrix `M ∈ O(4)`. -/
private lemma linearIsometryEquiv_quat_matrix (R : ℍ ≃ₗᵢ[ℝ] ℍ) :
    ∃ M : Matrix (Fin 4) (Fin 4) ℝ,
      M ∈ Matrix.orthogonalGroup (Fin 4) ℝ ∧
      ∀ p : ℍ, quatToR4 (R p) = M.mulVec (quatToR4 p) := by
  let b : Fin 4 → ℍ := ![⟨1, 0, 0, 0⟩, ⟨0, 1, 0, 0⟩, ⟨0, 0, 1, 0⟩, ⟨0, 0, 0, 1⟩]
  let M : Matrix (Fin 4) (Fin 4) ℝ := fun k l => quatToR4 (R (b l)) k
  have hdecomp : ∀ p : ℍ, p = ∑ l : Fin 4, quatToR4 p l • b l := by
    intro p
    ext <;> simp [Fin.sum_univ_four, b, quatToR4]
  have hmul : ∀ p : ℍ, quatToR4 (R p) = M.mulVec (quatToR4 p) := by
    intro p
    conv_lhs => rw [hdecomp p]
    rw [map_sum]
    simp_rw [map_smul, quatToR4_sum, quatToR4_smul]
    funext k
    simp [Matrix.mulVec, dotProduct, M, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, mul_comm]
  have hb_orth : ∀ i j : Fin 4, inner ℝ (b i) (b j) = if i = j then 1 else 0 := by
    intro i j
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i <;> fin_cases j <;>
      simp [b, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
  have hM : M ∈ Matrix.orthogonalGroup (Fin 4) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    ext i j
    simp only [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply, M]
    have hdot : (∑ k : Fin 4, quatToR4 (R (b i)) k * quatToR4 (R (b j)) k) =
        inner ℝ (R (b i)) (R (b j)) := (inner_quat_eq_dot_quatToR4 (R (b i)) (R (b j))).symm
    rw [hdot, R.inner_map_map, hb_orth i j]
  exact ⟨M, hM, hmul⟩

/-- **CAPSTONE 4A (SPINE-ROOTED ZERO-NN NEMATIC ↔ `BridgeLohe.loheRHS` BRIDGE, `.rooted`):**
Welds `ZeroNNFrontierTheorems` and `HourglassNematicWaist` onto Foundation's spine-rooted
`BridgeLohe.loheRHS` on `S³ ⊂ ℍ` (for arbitrary `N : ℕ`, unified `‖q i‖ = 1` unit-sphere API):
1. Field identity: `quatToR4 (quatNematicField q i) = (nematicCov z).mulVec (z i)`, identifying
   the uncentered nematic tensor action `C_z z_i` with the pairwise mean field `(1/N) ∑_j ⟪q_i, q_j⟫ q_j`;
2. Force identity: `loheRHS` evaluated at `quatNematicField q i` equals `nematicTangentialForce z i`
   through `quatToR4` (both being `-P⊥(C_z z_i)`), and equals `coupledLoheGradRHS (quatGramCoupling q) q i`;
3. Tangency `⟪loheRHS (q i) (quatNematicField q i), q i⟫ = 0`, repulsive descent sign
   `⟪loheRHS (q i) (quatNematicField q i), quatNematicField q i⟫ = -‖loheRHS (q i) (quatNematicField q i)‖²`,
   and stationarity iff `∃ lam, quatNematicField q i = lam • q i`;
4. Full `O(4)` equivariance of `loheRHS` at the nematic field and `O(4)` invariance of `participationRatio z`. -/
theorem quat_nematic_force_eq_loheRHS
    {N : ℕ} (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1) :
    let z : Fin N → Fin 4 → ℝ := fun i => quatToR4 (q i)
    (∀ i : Fin N, ZeroNNFrontier.normSq (z i) = 1) ∧
    (∀ i : Fin N, quatToR4 (quatNematicField q i) = Matrix.mulVec (nematicCov z) (z i)) ∧
    (∀ i : Fin N, coupledLoheGradRHS (quatGramCoupling q) q i =
      loheRHS (q i) (quatNematicField q i)) ∧
    (∀ i : Fin N, quatToR4 (loheRHS (q i) (quatNematicField q i)) = nematicTangentialForce z i) ∧
    (∀ i : Fin N, inner ℝ (loheRHS (q i) (quatNematicField q i)) (q i) = 0) ∧
    (∀ i : Fin N, inner ℝ (loheRHS (q i) (quatNematicField q i)) (quatNematicField q i) =
      -‖loheRHS (q i) (quatNematicField q i)‖ ^ 2) ∧
    (∀ i : Fin N, loheRHS (q i) (quatNematicField q i) = 0 ↔
      ∃ lam : ℝ, quatNematicField q i = lam • q i) ∧
    (∀ (R : ℍ ≃ₗᵢ[ℝ] ℍ),
      (∀ i : Fin N, R (loheRHS (q i) (quatNematicField q i)) =
        loheRHS (R (q i)) (quatNematicField (fun j => R (q j)) i)) ∧
      participationRatio (fun j => quatToR4 (R (q j))) = participationRatio z) := by
  intro z
  have hq_inner : ∀ i : Fin N, inner ℝ (q i) (q i) = 1 := by
    intro i
    rw [real_inner_self_eq_norm_sq, hq i]
    norm_num
  have hz_unit : ∀ i : Fin N, ZeroNNFrontier.normSq (z i) = 1 := by
    intro i
    change ZeroNNFrontier.dot (quatToR4 (q i)) (quatToR4 (q i)) = 1
    rw [← inner_quat_eq_dot_quatToR4, hq_inner i]
  have hfield : ∀ i : Fin N,
      quatToR4 (quatNematicField q i) = Matrix.mulVec (nematicCov z) (z i) := by
    intro i
    unfold quatNematicField
    rw [quatToR4_smul, quatToR4_sum]
    funext k
    simp only [Pi.smul_apply, smul_eq_mul, Finset.sum_apply, quatToR4_smul,
      Matrix.mulVec, dotProduct, nematicCov, z]
    simp_rw [inner_quat_eq_dot_quatToR4]
    have hrhs :
        (∑ l : Fin 4, ((∑ j : Fin N, quatToR4 (q j) k * quatToR4 (q j) l) / (N : ℝ)) *
            quatToR4 (q i) l) =
          (1 / (N : ℝ)) * ∑ j : Fin N,
            ZeroNNFrontier.dot (quatToR4 (q i)) (quatToR4 (q j)) * quatToR4 (q j) k := by
      unfold ZeroNNFrontier.dot
      calc
        ∑ l : Fin 4, ((∑ j : Fin N, quatToR4 (q j) k * quatToR4 (q j) l) / (N : ℝ)) *
            quatToR4 (q i) l
            = (1 / (N : ℝ)) * ∑ l : Fin 4, ∑ j : Fin N,
                (quatToR4 (q i) l * quatToR4 (q j) l) * quatToR4 (q j) k := by
                rw [Finset.mul_sum]
                refine Finset.sum_congr rfl fun l _ => ?_
                rw [div_eq_mul_inv, mul_assoc, ← mul_assoc _ (N : ℝ)⁻¹, mul_comm _ (N : ℝ)⁻¹,
                  one_div, mul_assoc, Finset.sum_mul]
                congr 1
                refine Finset.sum_congr rfl fun j _ => by ring
        _ = (1 / (N : ℝ)) * ∑ j : Fin N,
              (∑ l : Fin 4, quatToR4 (q i) l * quatToR4 (q j) l) * quatToR4 (q j) k := by
              congr 1
              rw [Finset.sum_comm]
              refine Finset.sum_congr rfl fun j _ => (Finset.sum_mul _ _ _).symm
    exact hrhs.symm
  have hgram : ∀ i : Fin N,
      coupledLoheGradRHS (quatGramCoupling q) q i = loheRHS (q i) (quatNematicField q i) := by
    intro i
    unfold coupledLoheGradRHS
    rw [quatNematicField_eq_gramSum]
  have hlohe : ∀ i : Fin N,
      quatToR4 (loheRHS (q i) (quatNematicField q i)) = nematicTangentialForce z i := by
    intro i
    rw [loheRHS_eq_loheVelocity (hq_inner i)]
    unfold loheVelocity tangentProj nematicTangentialForce tangProj
    rw [quatToR4_neg, quatToR4_sub, quatToR4_smul, inner_quat_eq_dot_quatToR4, hfield i]
    funext k
    simp [z]
  have htan : ∀ i : Fin N, inner ℝ (loheRHS (q i) (quatNematicField q i)) (q i) = 0 := by
    intro i
    rw [inner_quat_eq_dot_quatToR4, hlohe i]
    exact (nematic_tangential_force_identity_and_stationarity z i (hz_unit i)).1
  have hdesc : ∀ i : Fin N,
      inner ℝ (loheRHS (q i) (quatNematicField q i)) (quatNematicField q i) =
        -‖loheRHS (q i) (quatNematicField q i)‖ ^ 2 := by
    intro i
    rw [inner_quat_eq_dot_quatToR4, hlohe i, hfield i,
      (nematic_tangential_force_identity_and_stationarity z i (hz_unit i)).2.2.1,
      ← real_inner_self_eq_norm_sq, inner_quat_eq_dot_quatToR4, hlohe i]
    rfl
  have hstat : ∀ i : Fin N, loheRHS (q i) (quatNematicField q i) = 0 ↔
      ∃ lam : ℝ, quatNematicField q i = lam • q i := by
    intro i
    have h0 : loheRHS (q i) (quatNematicField q i) = 0 ↔ nematicTangentialForce z i = 0 := by
      rw [← hlohe i]
      constructor
      · intro h; rw [h, quatToR4_zero]
      · intro h
        apply quatToR4_injective
        rw [h, quatToR4_zero]
    rw [h0, (nematic_tangential_force_identity_and_stationarity z i (hz_unit i)).2.2.2.2.1]
    constructor
    · rintro ⟨lam, hlam⟩
      refine ⟨lam, quatToR4_injective ?_⟩
      rw [hfield i, quatToR4_smul]
      exact hlam
    · rintro ⟨lam, hlam⟩
      refine ⟨lam, ?_⟩
      rw [← hfield i, hlam, quatToR4_smul]
  have hO4 : ∀ (R : ℍ ≃ₗᵢ[ℝ] ℍ),
      (∀ i : Fin N, R (loheRHS (q i) (quatNematicField q i)) =
        loheRHS (R (q i)) (quatNematicField (fun j => R (q j)) i)) ∧
      participationRatio (fun j => quatToR4 (R (q j))) = participationRatio z := by
    intro R
    constructor
    · intro i
      have hRfield : R (quatNematicField q i) = quatNematicField (fun j => R (q j)) i := by
        unfold quatNematicField
        rw [map_smul, map_sum]
        congr 1
        refine Finset.sum_congr rfl fun j _ => ?_
        rw [map_smul, R.inner_map_map]
      rw [← hRfield]
      exact loheRHS_equivariant_of_linearIsometryEquiv R (quatNematicField q i) (hq_inner i)
    · obtain ⟨M, hM, hMmul⟩ := linearIsometryEquiv_quat_matrix R
      have hfun : (fun j : Fin N => quatToR4 (R (q j))) = fun j => M.mulVec (z j) := by
        funext j; exact hMmul (q j)
      rw [hfun]
      exact (participationRatio_ortho_invariant z M hM).2.2.2.2
  exact ⟨hz_unit, hfield, hgram, hlohe, htan, hdesc, hstat, hO4⟩

/-- **CAPSTONE 4B (QUENCHED GRAM-COUPLING MOTHER-SPINE ↔ NEMATIC ↔ HOURGLASS TRUNK LAW, `.rooted`):**
Couples `MotherSpine`, `SpineSU2`, `CouplingLaplacianPlatonic`, `UniversalCouplingManifold`,
`ZeroNNFrontierTheorems`, and `HourglassNematicWaist` through ONE unit-quaternion state
`q : Fin n → ℍ` (`0 < n`, `∀ i, ‖q i‖ = 1`, `s := SpineSU2.ofQuat q hq 1`, `z := quatToR4 ∘ q`)
and its quenched (frozen-state) Gram coupling `K_gram i j := (1 / n) ⟪q_i, q_j⟫`:
1. **Baseline arbitrary symmetric `K : Coupling (Fin n)` upstream restatement on `q`:**
   `MotherSpine.motherEnergy = SpineSU2.su2Energy K s` and
   `SpineSU2.su2Flow K s k = toMatrixℂ ((-2) • coupledLoheGradRHS (Kr K) q k)`;
2. **Exact quenched Gram-coupling weld (`CouplingLaplacianPlatonic` + `UniversalCouplingManifold` + `ZeroNNFrontier` + `HourglassWaist`):**
   - `coupledLoheGradRHS (quatGramCoupling q) q k = loheRHS (q k) (quatNematicField q k)` with
     `quatToR4` image `nematicTangentialForce z k`;
   - `couplingLoheHamiltonian (quatGramCoupling q) q = n * ‖C_z‖_F² = n / PR(z) = 4 n E_nem(z)`;
   - `1 ≤ PR(z) ≤ 4`, `PR(z) = 1 / ‖C_z‖_F²`, `E_nem(z) = 1 / (4 PR(z)) = uniformityEnergy 0 1 z`;
3. **Direct nonnegative-Gram `MotherSpine` / `SpineSU2` quenched snapshot & exact sign opposition:**
   whenever `hnn : ∀ i j, 0 ≤ ⟪q_i, q_j⟫` (lifting `quatGramCoupling` to `Kg : Coupling (Fin n)`),
   `MotherSpine.motherEnergy (Kr Kg) 1 (su2Matrix ∘ s) = SpineSU2.su2Energy Kg s = -2 n ‖C_z‖_F² = -2 n / PR(z)`
   (minimized at rank-1 collapse `PR = 1`), and
   `SpineSU2.su2Flow Kg s k = toMatrixℂ ((-2) • loheRHS (q k) (quatNematicField q k))` with
   `quatToR4 ((-2) • loheRHS ...) = (-2) • nematicTangentialForce z k` and
   `⟪(-2) • loheRHS ..., quatNematicField q k⟫ = 2 ‖loheRHS ...‖² ≥ 0`.
   Thus under the quenched Gram coupling, the attractive `MotherSpine` / `SpineSU2` flow is
   **collapse-promoting (crowding-ascent)**, exactly anti-aligned (`-2 ×`) with the repulsive
   nematic anti-collapse force `+F_nem`;
4. **PR-fitted catenoid waist radius + exact general satisfiability iff:**
   setting `r₀' := √(PR(z))` (a PR-fitted waist radius), `PR(z) = (catenoidRadius r₀' ℓ₀ ℓ₀)²` and
   `|catenoidCurvature r₀' ℓ₀ ℓ₀| = ‖C_z‖_F² = 1 / PR(z)`; for any `r₀ > 0`,
   `(∃ ℓ, PR(z) = (catenoidRadius r₀ ℓ₀ ℓ)²) ↔ r₀² ≤ PR(z)`, and at any such `ℓ`,
   `|catenoidCurvature r₀ ℓ₀ ℓ| = r₀² ‖C_z‖_F⁴ = 4 r₀² (1 / (4 PR(z)²))`.
*(Note: the quenched Gram snapshot freezes `K = K_gram(q)` at `q`; for `H(K_gram(q), q) = (1/n) ∑⟪q_i,q_j⟫²`,
the self-consistent gradient `∇_{q_i} H = 4 • quatNematicField` is exactly `2×` the frozen-`K` gradient
`2 • quatNematicField`, so the collapse-promoting direction is preserved up to a factor of 2. Under
`hnn` (`∀ i j, 0 ≤ ⟪q_i, q_j⟫`), rank-1 collapse (`⟪q_i, q_j⟫² = 1`) forces `⟪q_i, q_j⟫ = 1`
(all `q_i` equal), so the `PR = 1` minimum is attained inside the `hnn` regime. For the
curvature-matched CLR root construction, see `HourglassWaist.unified_hourglass_clr_curvature_bridge`.)* -/
theorem motherSpine_su2_hourglass_nematic_trunk_law
    {n : ℕ} (hn : 0 < n) (K : Coupling (Fin n)) (hKsym : ∀ i j : Fin n, K i j = K j i)
    (q : Fin n → ℍ) (hq : ∀ i : Fin n, ‖q i‖ = 1) (ℓ₀ : ℝ) :
    let s : SpineSU2.SU2State n := SpineSU2.ofQuat q hq (fun _ => 1)
    let z : Fin n → Fin 4 → ℝ := fun i => quatToR4 (q i)
    (motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i)) = SpineSU2.su2Energy K s) ∧
    (∀ k : Fin n, SpineSU2.su2Flow K s k =
      Quaternion.toMatrixℂ ((-2 : ℝ) • coupledLoheGradRHS (Spine.Kr K) q k)) ∧
    (∀ k : Fin n,
      coupledLoheGradRHS (quatGramCoupling q) q k = loheRHS (q k) (quatNematicField q k) ∧
      quatToR4 (coupledLoheGradRHS (quatGramCoupling q) q k) = nematicTangentialForce z k) ∧
    (couplingLoheHamiltonian (quatGramCoupling q) q = (n : ℝ) * frobSq (nematicCov z) ∧
      couplingLoheHamiltonian (quatGramCoupling q) q = (n : ℝ) / participationRatio z ∧
      couplingLoheHamiltonian (quatGramCoupling q) q = 4 * (n : ℝ) * nematicCrowdingEnergy z) ∧
    ((1 : ℝ) ≤ participationRatio z ∧ participationRatio z ≤ 4 ∧
      participationRatio z = 1 / frobSq (nematicCov z) ∧
      nematicCrowdingEnergy z = 1 / (4 * participationRatio z) ∧
      nematicCrowdingEnergy z = uniformityEnergy 0 1 z) ∧
    (∀ hnn : ∀ i j : Fin n, 0 ≤ inner ℝ (q i) (q j),
      let Kg : Coupling (Fin n) := quatGramCouplingNN q hnn;
      motherEnergy (Spine.Kr Kg) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) = -(2 * (n : ℝ)) * frobSq (nematicCov z) ∧
      SpineSU2.su2Energy Kg s = -(2 * (n : ℝ)) / participationRatio z ∧
      (∀ k : Fin n, SpineSU2.su2Flow Kg s k =
        Quaternion.toMatrixℂ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k))) ∧
      (∀ k : Fin n,
        quatToR4 ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) =
          (-2 : ℝ) • nematicTangentialForce z k) ∧
      (∀ k : Fin n,
        inner ℝ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) (quatNematicField q k) =
          2 * ‖loheRHS (q k) (quatNematicField q k)‖ ^ 2)) ∧
    (let r₀' : ℝ := Real.sqrt (participationRatio z);
      0 < r₀' ∧
      participationRatio z = (catenoidRadius r₀' ℓ₀ ℓ₀) ^ 2 ∧
      |catenoidCurvature r₀' ℓ₀ ℓ₀| = frobSq (nematicCov z)) ∧
    (∀ {r₀ : ℝ}, 0 < r₀ →
      ((∃ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2) ↔
        r₀ ^ 2 ≤ participationRatio z) ∧
      (∀ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 →
        |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 * (frobSq (nematicCov z)) ^ 2 ∧
        |catenoidCurvature r₀ ℓ₀ ℓ| = 4 * r₀ ^ 2 * (1 / (4 * (participationRatio z) ^ 2)))) := by
  intro s z
  have h1 : motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
      (fun i => su2Matrix (s i)) = SpineSU2.su2Energy K s :=
    (motherEnergy_su2_eq_su2TwistedEnergy K (fun _ _ => (1 : SpineSU2.SU2)) s).trans
      (su2TwistedEnergy_one_eq_su2Energy K s)
  have h2 : ∀ k : Fin n, SpineSU2.su2Flow K s k =
      Quaternion.toMatrixℂ ((-2 : ℝ) • coupledLoheGradRHS (Spine.Kr K) q k) :=
    fun k => su2Flow_ofQuat_unit_eq_coupledLoheRHS K k (hKsym k) q hq
  obtain ⟨hz_unit, _, hgram, hlohe, _, hdesc, _, _⟩ := quat_nematic_force_eq_loheRHS q hq
  obtain ⟨_, hpr_pos, hpr_inv, hfrob_inv, hE_pr, hE_u⟩ :=
    participationRatio_unit_eq_inv_frobSq hn z hz_unit
  obtain ⟨hpr_ge1, hpr_le4, _, _⟩ := participationRatio_unit_bounds_and_iff hn z hz_unit
  have hpr_le4' : participationRatio z ≤ 4 := by simpa using hpr_le4
  have hn_ne : (n : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hn)
  -- Exact quenched Gram Hamiltonian identity: `H_Lohe(K_gram, q) = n * frobSq (nematicCov z)`
  have hham_frob : couplingLoheHamiltonian (quatGramCoupling q) q = (n : ℝ) * frobSq (nematicCov z) := by
    unfold couplingLoheHamiltonian quatGramCoupling
    rw [frobSq_nematicCov_eq_avg_dot_sq hn z]
    have hsum : (∑ i : Fin n, ∑ j : Fin n, (1 / (n : ℝ)) * inner ℝ (q i) (q j) * inner ℝ (q i) (q j)) =
        (1 / (n : ℝ)) * ∑ i : Fin n, ∑ j : Fin n, (ZeroNNFrontier.dot (z i) (z j)) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => ?_
      rw [inner_quat_eq_dot_quatToR4]
      change (1 / (n : ℝ)) * ZeroNNFrontier.dot (z i) (z j) * ZeroNNFrontier.dot (z i) (z j) =
        (1 / (n : ℝ)) * (ZeroNNFrontier.dot (z i) (z j)) ^ 2
      ring
    rw [hsum]
    field_simp [hn_ne]
  have hham_pr : couplingLoheHamiltonian (quatGramCoupling q) q = (n : ℝ) / participationRatio z := by
    rw [hham_frob, hfrob_inv]
    ring
  have hham_E : couplingLoheHamiltonian (quatGramCoupling q) q = 4 * (n : ℝ) * nematicCrowdingEnergy z := by
    rw [hham_frob]
    unfold nematicCrowdingEnergy
    ring
  -- Direct nonnegative-Gram `MotherSpine` / `SpineSU2` quenched snapshot & exact sign opposition
  have hnn_snap : ∀ hnn : ∀ i j : Fin n, 0 ≤ inner ℝ (q i) (q j),
      let Kg : Coupling (Fin n) := quatGramCouplingNN q hnn;
      motherEnergy (Spine.Kr Kg) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) = -(2 * (n : ℝ)) * frobSq (nematicCov z) ∧
      SpineSU2.su2Energy Kg s = -(2 * (n : ℝ)) / participationRatio z ∧
      (∀ k : Fin n, SpineSU2.su2Flow Kg s k =
        Quaternion.toMatrixℂ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k))) ∧
      (∀ k : Fin n,
        quatToR4 ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) =
          (-2 : ℝ) • nematicTangentialForce z k) ∧
      (∀ k : Fin n,
        inner ℝ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) (quatNematicField q k) =
          2 * ‖loheRHS (q k) (quatNematicField q k)‖ ^ 2) := by
    intro hnn Kg
    have hKr_eq : Spine.Kr Kg = quatGramCoupling q := by
      funext i j; rfl
    have hKg_sym : ∀ i j : Fin n, Kg i j = Kg j i := by
      intro i j
      ext
      change quatGramCoupling q i j = quatGramCoupling q j i
      unfold quatGramCoupling
      rw [real_inner_comm]
    have hms_Kg : motherEnergy (Spine.Kr Kg) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
        (fun i => su2Matrix (s i)) = SpineSU2.su2Energy Kg s :=
      (motherEnergy_su2_eq_su2TwistedEnergy Kg (fun _ _ => (1 : SpineSU2.SU2)) s).trans
        (su2TwistedEnergy_one_eq_su2Energy Kg s)
    have hsu2_eq : SpineSU2.su2Energy Kg s = -(2 * (n : ℝ)) * frobSq (nematicCov z) := by
      unfold SpineSU2.su2Energy
      have hterm : ∀ i j : Fin n,
          Spine.Kr Kg i j * ((s i).amp : ℝ) * ((s j).amp : ℝ) *
            (Matrix.trace ((s i).U * ((s j).U)ᴴ)).re =
            2 * (quatGramCoupling q i j * inner ℝ (q i) (q j)) := by
        intro i j
        have htr : (Matrix.trace ((s i).U * ((s j).U)ᴴ)).re = 2 * inner ℝ (q i) (q j) := by
          have hsU : ∀ a : Fin n, (s a).U = Quaternion.toMatrixℂ (q a) := fun _ => rfl
          rw [hsU i, hsU j, Quaternion.toMatrixℂ_conjTranspose, ← map_mul,
            Quaternion.toMatrixℂ_trace, Complex.ofReal_re, Quaternion.inner_def]
        have hamp : ∀ a : Fin n, ((s a).amp : ℝ) = 1 := fun _ => rfl
        rw [hKr_eq, htr, hamp i, hamp j]
        ring
      simp_rw [hterm, ← Finset.mul_sum]
      change -(2 * couplingLoheHamiltonian (quatGramCoupling q) q) = _
      rw [hham_frob]
      ring
    have hsu2_pr : SpineSU2.su2Energy Kg s = -(2 * (n : ℝ)) / participationRatio z := by
      rw [hsu2_eq, hfrob_inv]
      ring
    have hflow : ∀ k : Fin n, SpineSU2.su2Flow Kg s k =
        Quaternion.toMatrixℂ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) := by
      intro k
      rw [su2Flow_ofQuat_unit_eq_coupledLoheRHS Kg k (hKg_sym k) q hq, hKr_eq, hgram k]
    have hanti_r4 : ∀ k : Fin n,
        quatToR4 ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) =
          (-2 : ℝ) • nematicTangentialForce z k := by
      intro k
      rw [← hlohe k]
      ext d
      fin_cases d <;> simp [quatToR4, Pi.smul_apply, smul_eq_mul]
    have hascent : ∀ k : Fin n,
        inner ℝ ((-2 : ℝ) • loheRHS (q k) (quatNematicField q k)) (quatNematicField q k) =
          2 * ‖loheRHS (q k) (quatNematicField q k)‖ ^ 2 := by
      intro k
      rw [real_inner_smul_left, hdesc k]
      ring
    exact ⟨hms_Kg.trans hsu2_eq, hsu2_pr, hflow, hanti_r4, hascent⟩
  -- PR-fitted catenoid waist radius `r₀' = √(PR(z))`
  have hwaist_match :
      let r₀' : ℝ := Real.sqrt (participationRatio z);
      0 < r₀' ∧
      participationRatio z = (catenoidRadius r₀' ℓ₀ ℓ₀) ^ 2 ∧
      |catenoidCurvature r₀' ℓ₀ ℓ₀| = frobSq (nematicCov z) := by
    intro r₀'
    have hr0'_pos : 0 < r₀' := Real.sqrt_pos.mpr hpr_pos
    have hr0'_sq : r₀' ^ 2 = participationRatio z := Real.sq_sqrt hpr_pos.le
    have hmatch' : participationRatio z = (catenoidRadius r₀' ℓ₀ ℓ₀) ^ 2 := by
      unfold catenoidRadius
      simp only [sub_self, zero_div, Real.cosh_zero, mul_one, hr0'_sq]
    have hK' : |catenoidCurvature r₀' ℓ₀ ℓ₀| = frobSq (nematicCov z) := by
      have hpeak := ((catenoid_minimal_surface_exact_geometry hr0'_pos ℓ₀ ℓ₀).2.2.2.2.2.2.2.2.1.2).mpr rfl
      rw [hpeak, hr0'_sq, hfrob_inv]
    exact ⟨hr0'_pos, hmatch', hK'⟩
  -- General exact satisfiability iff & four-way identity for any `r₀ > 0`
  have hgen : ∀ {r₀ : ℝ}, 0 < r₀ →
      ((∃ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2) ↔
        r₀ ^ 2 ≤ participationRatio z) ∧
      (∀ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 →
        |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 * (frobSq (nematicCov z)) ^ 2 ∧
        |catenoidCurvature r₀ ℓ₀ ℓ| = 4 * r₀ ^ 2 * (1 / (4 * (participationRatio z) ^ 2))) := by
    intro r₀ hr₀
    have h3c := catenoid_curvature_eq_nematic_pressure_law hn z hz_unit hr₀ ℓ₀
    exact ⟨h3c.1, fun ℓ hm => ⟨(h3c.2 ℓ hm).2.1, (h3c.2 ℓ hm).2.2.1⟩⟩
  exact ⟨h1, h2, fun k => ⟨hgram k, by rw [hgram k]; exact hlohe k⟩,
    ⟨hham_frob, hham_pr, hham_E⟩, ⟨hpr_ge1, hpr_le4', hpr_inv, hE_pr, hE_u⟩,
    hnn_snap, hwaist_match, hgen⟩

/-- **CAPSTONE 4C (SITE-LOCAL MOTHER-SPINE ↔ WAVE-6 DIHEDRAL `SU(2)` TRANSPORT & ELIGIBILITY BRIDGE, `.rooted`):**
Couples ONE `DihedralGroup m →* SpineSU2.SU2` (`3 ≤ m`), a **site-local** multi-hop word
assignment `wd : Fin n → List (DihedralGroup m)`, and ONE `MotherSpine` `SU(2)` state `s : SU2State n`
through site-local transport `tr ws i := ⟨φ (ws i).prod * (s i).frame, (s i).amp⟩` and the `SU(2)`
bond signal `bondSig st _ i j := (K i j : ℝ) * Re Tr((st i).U * (st j).Uᴴ)`:
- **Central `ℤ/2` factorization disclosure:** exports `∀ g, φ g = 1 ∨ φ g = negOneSU2`
  (`DicyclicDihedralObstruction.dihedral_hom_su2_image_subset_pm_one`), making explicit that
  every dihedral `SU(2)` transport acts as a site-wise `±1` sign on frames.
- **In-family non-invariance vs. kernel blindness:** a non-kernel single-site dihedral edit
  (e.g. `update wd 1 [sr 0]` under the sign character `φ_sgn`, witnessed strictly in-family in
  `capstone4_nonvacuity_witness` Part 3) flips a site's sign and changes `SpineSU2.su2Energy`,
  `MotherSpine.motherEnergy`, and `bondSig`. Nevertheless, under ANY single-site Wave-6 dihedral
  kernel edit `wd' := Function.update wd i w'` where `w'` is `r 2 :: wd i`, `(wd i).reverse`, or
  `perturbAt (r 2) (wd i) h_idx` (`r 2 ≠ 1`), Wave-6 kernel blindness
  (`dihedral_multihop_su2_obstruction`) forces `tr wd' = tr wd`, preserving:
  1. `SpineSU2.su2Energy K (tr wd') = SpineSU2.su2Energy K (tr wd)`,
  2. `MotherSpine.motherEnergy (Kr K) 1 (su2Matrix ∘ tr wd') = MotherSpine.motherEnergy (Kr K) 1 (su2Matrix ∘ tr wd)`,
  3. `bondSig (tr wd') = bondSig (tr wd)`, and
  4. `WorkingContextDelayedCredit.forwardElig κ (fun t => (-η) • bondSig (tr wd') t) L = Foundation.Rung0.eligibility κ η (bondSig (tr wd)) L`. -/
theorem motherSpine_wave6_transport_and_eligibility_bridge
    {n m : ℕ} (hm : 3 ≤ m) (K : Coupling (Fin n)) (s : SpineSU2.SU2State n)
    (φ : DihedralGroup m →* SpineSU2.SU2)
    (wd : Fin n → List (DihedralGroup m))
    (κ η : ℝ) (L : ℕ) :
    let k : DihedralGroup m := DihedralGroup.r (2 : ZMod m);
    let tr : (Fin n → List (DihedralGroup m)) → SpineSU2.SU2State n :=
      fun ws i => ⟨φ (ws i).prod * (s i).frame, (s i).amp⟩;
    let bondSig : SpineSU2.SU2State n → ℕ → Fin n → Fin n → ℝ :=
      fun st _ i j => (K i j : ℝ) * (Matrix.trace ((st i).U * ((st j).U)ᴴ)).re;
    (∀ g : DihedralGroup m, φ g = 1 ∨ φ g = DicyclicDihedralObstruction.negOneSU2) ∧
    k ≠ 1 ∧
    (∀ i : Fin n, (tr wd i).frame = ((wd i).foldr (fun g acc => φ g * acc) 1) * (s i).frame) ∧
    (∀ (i : Fin n) (w' : List (DihedralGroup m)),
      (w' = k :: wd i ∨ w' = (wd i).reverse ∨
        ∃ h_idx < (wd i).length, w' = MultiHopCompositionObstruction.perturbAt k (wd i) h_idx) →
      let wd' := Function.update wd i w';
      tr wd' = tr wd ∧
      SpineSU2.su2Energy K (tr wd') = SpineSU2.su2Energy K (tr wd) ∧
      motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun j => su2Matrix (tr wd' j)) =
        motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun j => su2Matrix (tr wd j)) ∧
      bondSig (tr wd') = bondSig (tr wd) ∧
      WorkingContextDelayedCredit.forwardElig κ (fun t => (-η) • bondSig (tr wd') t) L =
        Foundation.Rung0.eligibility κ η (bondSig (tr wd)) L) := by
  intro k tr bondSig
  have hpm : ∀ g : DihedralGroup m, φ g = 1 ∨ φ g = DicyclicDihedralObstruction.negOneSU2 :=
    DicyclicDihedralObstruction.dihedral_hom_su2_image_subset_pm_one φ
  have hk_ne : k ≠ 1 :=
    (MultiHopCompositionObstruction.dihedral_multihop_su2_obstruction hm φ []).1
  have hfold : ∀ i : Fin n,
      (tr wd i).frame = ((wd i).foldr (fun g acc => φ g * acc) 1) * (s i).frame := by
    intro i
    dsimp only [tr]
    rw [MultiHopCompositionObstruction.hom_foldr_leftMul φ (wd i)]
  refine ⟨hpm, hk_ne, hfold, fun i w' hw' => ?_⟩
  intro wd'
  have htr_eq : tr wd' = tr wd := by
    funext j
    dsimp only [tr, wd']
    by_cases hj : j = i
    · subst hj
      rw [Function.update_self]
      have hφ_eq : φ w'.prod = φ (wd j).prod := by
        obtain ⟨_, _, _, hφkw, hφrev, hpert⟩ :=
          MultiHopCompositionObstruction.dihedral_multihop_su2_obstruction hm φ (wd j)
        rcases hw' with rfl | rfl | ⟨h_idx, hi, rfl⟩
        · rw [List.prod_cons, hφkw]
        · exact hφrev.symm
        · exact (hpert h_idx hi).2.2.2.1
      rw [hφ_eq]
    · rw [Function.update_of_ne hj]
  have hsu2_eq : SpineSU2.su2Energy K (tr wd') = SpineSU2.su2Energy K (tr wd) := by
    rw [htr_eq]
  have hmother_eq :
      motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun j => su2Matrix (tr wd' j)) =
        motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun j => su2Matrix (tr wd j)) := by
    rw [htr_eq]
  have hsig_eq : bondSig (tr wd') = bondSig (tr wd) := by
    rw [htr_eq]
  have helig :
      WorkingContextDelayedCredit.forwardElig κ (fun t => (-η) • bondSig (tr wd') t) L =
        Foundation.Rung0.eligibility κ η (bondSig (tr wd)) L := by
    rw [hsig_eq]
    exact WorkingContextDelayedCredit.forwardElig_eq_nullBroadcast_eligibility κ η (bondSig (tr wd)) L
  exact ⟨htr_eq, hsu2_eq, hmother_eq, hsig_eq, helig⟩

/-- **Sector 4 Non-Vacuity Witness & In-Family Dihedral Non-Invariance Contrast (`.rooted`):**
Simultaneously witnesses:
1. Full-sphere antipodal quaternion ensemble `q : Fin 8 → ℍ` (`±1, ±qI, ±qJ, ±qK`, `‖q i‖ = 1`):
   `PR(z) = 4`, `frobSq (nematicCov z) = 1/4`, `loheRHS (q i) (quatNematicField q i) = 0`,
   `couplingLoheHamiltonian (quatGramCoupling q) q = 2`, `PR(z) = (catenoidRadius 2 5 5)²`, and
   `|catenoidCurvature 2 5 5| = 1/4 = frobSq (nematicCov z)`;
2. Nonnegative-Gram quenched `MotherSpine` snapshot `q_pos : Fin 2 → ℍ` (`1` and `qI`, `∀ i j, 0 ≤ ⟪q_pos i, q_pos j⟫`):
   `PR = 2`, `MotherSpine.motherEnergy (Kr Kg) 1 (su2Matrix ∘ s) = SpineSU2.su2Energy Kg s = -2`;
3. **In-family `DihedralGroup 3 →* SU(2)` site-local contrast for Capstone 4C:**
   using the explicit sign character `φ_sgn : DihedralGroup 3 →* SU(2)` (`r _ ↦ 1`, `sr _ ↦ -I₂`),
   `K ≡ 1`, `n = 2`, `s₀ = (1, 1)`, and `wd ≡ []`:
   - the single-site kernel edit `wd_ker := update wd 1 [r 2]` leaves `tr wd_ker = tr wd` unchanged
     (exporting `tr wd_ker = tr wd`, `su2Energy (tr wd_ker) = -8`, and `wd`-side `su2Energy = motherEnergy = -8`,
     `bondSig 0 1 = 2`, so kernel-side `motherEnergy` and `bondSig` match immediately via `tr wd_ker = tr wd`);
   - the single-site non-kernel dihedral edit `wd_nonker := update wd 1 [sr 0]` strictly inside the
     same `φ_sgn`-transport family shifts `su2Energy` and `motherEnergy` from `-8` to `0` and
     off-diagonal `bondSig 0 1` from `2` to `-2`, proving invariance in Capstone 4C comes from the
     dihedral kernel rather than from the transport family itself. -/
theorem capstone4_nonvacuity_witness :
    (∃ (q : Fin 8 → ℍ),
      (∀ i, ‖q i‖ = 1) ∧
      let z := fun i => quatToR4 (q i);
      participationRatio z = 4 ∧
      frobSq (nematicCov z) = 1 / 4 ∧
      (∀ i, loheRHS (q i) (quatNematicField q i) = 0) ∧
      couplingLoheHamiltonian (quatGramCoupling q) q = 2 ∧
      participationRatio z = (catenoidRadius 2 5 5) ^ 2 ∧
      |catenoidCurvature 2 5 5| = frobSq (nematicCov z)) ∧
    (∃ (q_pos : Fin 2 → ℍ) (hq : ∀ i, ‖q_pos i‖ = 1)
       (hnn : ∀ i j, 0 ≤ inner ℝ (q_pos i) (q_pos j)),
      let s := SpineSU2.ofQuat q_pos hq (fun _ => 1);
      let Kg := quatGramCouplingNN q_pos hnn;
      participationRatio (fun i => quatToR4 (q_pos i)) = 2 ∧
      motherEnergy (Spine.Kr Kg) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (s i)) = -2 ∧
      SpineSU2.su2Energy Kg s = -2) ∧
    (∃ (K : Coupling (Fin 2)) (s₀ : SpineSU2.SU2State 2)
       (φ : DihedralGroup 3 →* SpineSU2.SU2)
       (wd : Fin 2 → List (DihedralGroup 3)),
      let tr : (Fin 2 → List (DihedralGroup 3)) → SpineSU2.SU2State 2 :=
        fun ws i => ⟨φ (ws i).prod * (s₀ i).frame, (s₀ i).amp⟩;
      let wd_ker := Function.update wd 1 [DihedralGroup.r (2 : ZMod 3)];
      let wd_nonker := Function.update wd 1 [DihedralGroup.sr (0 : ZMod 3)];
      tr wd_ker = tr wd ∧
      SpineSU2.su2Energy K (tr wd) = -8 ∧
      SpineSU2.su2Energy K (tr wd_ker) = -8 ∧
      SpineSU2.su2Energy K (tr wd_nonker) = 0 ∧
      motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (tr wd i)) = -8 ∧
      motherEnergy (Spine.Kr K) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
          (fun i => su2Matrix (tr wd_nonker i)) = 0 ∧
      (K 0 1 : ℝ) * (Matrix.trace ((tr wd 0).U * ((tr wd 1).U)ᴴ)).re = 2 ∧
      (K 0 1 : ℝ) * (Matrix.trace ((tr wd_nonker 0).U * ((tr wd_nonker 1).U)ᴴ)).re = -2) := by
  -- Part 1: 8-point antipodal unit quaternion basis `±1, ±qI, ±qJ, ±qK`
  let q : Fin 8 → ℍ :=
    ![⟨1, 0, 0, 0⟩, ⟨0, 1, 0, 0⟩, ⟨0, 0, 1, 0⟩, ⟨0, 0, 0, 1⟩,
      ⟨-1, 0, 0, 0⟩, ⟨0, -1, 0, 0⟩, ⟨0, 0, -1, 0⟩, ⟨0, 0, 0, -1⟩]
  have hq_in : ∀ i : Fin 8, inner ℝ (q i) (q i) = 1 := by
    intro i
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i <;> simp [q, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
  have hq : ∀ i : Fin 8, ‖q i‖ = 1 := by
    intro i
    have h1 : ‖q i‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq, hq_in i]
    nlinarith [norm_nonneg (q i)]
  let z : Fin 8 → Fin 4 → ℝ := fun i => quatToR4 (q i)
  have hz_cov : nematicCov z = (1 / (4 : ℝ)) • (1 : Matrix (Fin 4) (Fin 4) ℝ) := by
    ext a b
    fin_cases a <;> fin_cases b <;>
      simp [nematicCov, z, q, quatToR4, Fin.sum_univ_eight, Matrix.smul_apply] <;>
      norm_num
  have h4A := quat_nematic_force_eq_loheRHS q hq
  have hz_unit : ∀ i : Fin 8, ZeroNNFrontier.normSq (z i) = 1 := h4A.1
  have hz_frob : frobSq (nematicCov z) = 1 / 4 := by
    have hiff := (unit_sphere_nematic_isotropy_bound (by norm_num : 0 < 8) z hz_unit).2.2.2.2
    have := hiff.mpr (by simpa using hz_cov)
    norm_num at this
    exact this
  have hz_pr : participationRatio z = 4 := by
    have hinv := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 8) z hz_unit).2.2.1
    rw [hinv, hz_frob]
    norm_num
  have hlohe0 : ∀ i : Fin 8, loheRHS (q i) (quatNematicField q i) = 0 := by
    intro i
    have hF0 : nematicTangentialForce z i = 0 :=
      nematic_force_zero_of_isotropic_or_collinear (by norm_num : 0 < 8) z hz_unit (Or.inl hz_cov) i
    apply quatToR4_injective
    rw [h4A.2.2.2.1 i, hF0, quatToR4_zero]
  have h4B := motherSpine_su2_hourglass_nematic_trunk_law (by norm_num : 0 < 8)
    (fun _ _ => (0 : NNReal)) (fun _ _ => rfl) q hq 5
  have hham2 : couplingLoheHamiltonian (quatGramCoupling q) q = 2 := by
    rw [h4B.2.2.2.1.1, hz_frob]
    norm_num
  have hmatch2 : participationRatio z = (catenoidRadius 2 5 5) ^ 2 := by
    unfold catenoidRadius
    rw [hz_pr]
    norm_num
  have hK2 : |catenoidCurvature 2 5 5| = frobSq (nematicCov z) := by
    have hsq4 : Real.sqrt (participationRatio z) = 2 := by
      rw [hz_pr]
      have h4 : (4 : ℝ) = 2 ^ 2 := by norm_num
      rw [h4, Real.sqrt_sq (by norm_num)]
    have hw := h4B.2.2.2.2.2.2.1.2.2
    rw [hsq4] at hw
    exact hw
  -- Part 2: Nonnegative-Gram `n = 2` pair `(1, qI)`
  let q_pos : Fin 2 → ℍ := ![⟨1, 0, 0, 0⟩, ⟨0, 1, 0, 0⟩]
  have hqp_in : ∀ i : Fin 2, inner ℝ (q_pos i) (q_pos i) = 1 := by
    intro i
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i <;> simp [q_pos, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
  have hqp : ∀ i : Fin 2, ‖q_pos i‖ = 1 := by
    intro i
    have h1 : ‖q_pos i‖ ^ 2 = 1 := by rw [← real_inner_self_eq_norm_sq, hqp_in i]
    nlinarith [norm_nonneg (q_pos i)]
  have hqp_nn : ∀ i j : Fin 2, 0 ≤ inner ℝ (q_pos i) (q_pos j) := by
    intro i j
    rw [inner_quat_eq_dot_quatToR4]
    fin_cases i <;> fin_cases j <;> simp [q_pos, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
  let zp : Fin 2 → Fin 4 → ℝ := fun i => quatToR4 (q_pos i)
  have hzp_unit : ∀ i : Fin 2, ZeroNNFrontier.normSq (zp i) = 1 :=
    (quat_nematic_force_eq_loheRHS q_pos hqp).1
  have hzp_frob : frobSq (nematicCov zp) = 1 / 2 := by
    rw [frobSq_nematicCov_eq_avg_dot_sq (by norm_num : 0 < 2) zp]
    simp [Fin.sum_univ_two, zp, q_pos, quatToR4, ZeroNNFrontier.dot, Fin.sum_univ_four]
    norm_num
  have hzp_pr : participationRatio zp = 2 := by
    have hinv := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 2) zp hzp_unit).2.2.1
    rw [hinv, hzp_frob]
    norm_num
  have h4Bp := motherSpine_su2_hourglass_nematic_trunk_law (by norm_num : 0 < 2)
    (fun _ _ => (0 : NNReal)) (fun _ _ => rfl) q_pos hqp 5
  have hsnap := h4Bp.2.2.2.2.2.1 hqp_nn
  have hm_neg2 : motherEnergy (Spine.Kr (quatGramCouplingNN q_pos hqp_nn))
      (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
      (fun i => su2Matrix (SpineSU2.ofQuat q_pos hqp (fun _ => 1) i)) = -2 := by
    rw [hsnap.1, hzp_frob]
    norm_num
  have hs_neg2 : SpineSU2.su2Energy (quatGramCouplingNN q_pos hqp_nn)
      (SpineSU2.ofQuat q_pos hqp (fun _ => 1)) = -2 := by
    rw [hsnap.2.1, hzp_pr]
    norm_num
  -- Part 3: In-family `DihedralGroup 3 →* SU(2)` sign-character contrast (`[r 2]` vs `[sr 0]` under `K ≡ 1`)
  let K_all1 : Coupling (Fin 2) := fun _ _ => (1 : NNReal)
  let s₀ : SpineSU2.SU2State 2 := fun _ => ⟨(1 : SpineSU2.SU2), 1⟩
  let φ_sgn : DihedralGroup 3 →* SpineSU2.SU2 :=
    { toFun := fun g => match g with
        | DihedralGroup.r _ => (1 : SpineSU2.SU2)
        | DihedralGroup.sr _ => DicyclicDihedralObstruction.negOneSU2
      map_one' := rfl
      map_mul' := by
        intro a b
        cases a <;> cases b <;> ext i j <;>
          simp [DicyclicDihedralObstruction.negOneSU2] }
  let wd : Fin 2 → List (DihedralGroup 3) := fun _ => []
  let tr : (Fin 2 → List (DihedralGroup 3)) → SpineSU2.SU2State 2 :=
    fun ws i => ⟨φ_sgn (ws i).prod * (s₀ i).frame, (s₀ i).amp⟩
  let wd_ker : Fin 2 → List (DihedralGroup 3) :=
    Function.update wd 1 [DihedralGroup.r (2 : ZMod 3)]
  let wd_nonker : Fin 2 → List (DihedralGroup 3) :=
    Function.update wd 1 [DihedralGroup.sr (0 : ZMod 3)]
  have htr_ker : tr wd_ker = tr wd := by
    have h4C := motherSpine_wave6_transport_and_eligibility_bridge
      (by norm_num : 3 ≤ 3) K_all1 s₀ φ_sgn wd 0 0 0
    exact (h4C.2.2.2 1 [DihedralGroup.r (2 : ZMod 3)] (Or.inl rfl)).1
  have htr_wd_U : ∀ a : Fin 2, (tr wd a).U = (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    intro a; fin_cases a <;> simp [tr, wd, s₀, SpineSU2.SU2Oscillator.U]
  have htr_nk_U0 : (tr wd_nonker 0).U = (1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    simp [tr, wd_nonker, wd, s₀, SpineSU2.SU2Oscillator.U]
  have htr_nk_U1 : (tr wd_nonker 1).U = -(1 : Matrix (Fin 2) (Fin 2) ℂ) := by
    simp [tr, wd_nonker, s₀, φ_sgn, SpineSU2.SU2Oscillator.U, DicyclicDihedralObstruction.negOneSU2]
  have htr1 : (Matrix.trace (1 : Matrix (Fin 2) (Fin 2) ℂ)).re = 2 := by
    simp [Matrix.trace]
  have hs_wd_E : SpineSU2.su2Energy K_all1 (tr wd) = -8 := by
    unfold SpineSU2.su2Energy
    have hamp : ∀ a : Fin 2, ((tr wd a).amp : ℝ) = 1 := fun _ => rfl
    simp_rw [hamp, htr_wd_U, Matrix.conjTranspose_one, Matrix.mul_one, htr1]
    simp [K_all1, Spine.Kr]
    norm_num
  have hs_ker_E : SpineSU2.su2Energy K_all1 (tr wd_ker) = -8 := by
    rw [htr_ker, hs_wd_E]
  have hs_nk_E : SpineSU2.su2Energy K_all1 (tr wd_nonker) = 0 := by
    unfold SpineSU2.su2Energy
    have hamp : ∀ a : Fin 2, ((tr wd_nonker a).amp : ℝ) = 1 := fun _ => rfl
    simp_rw [hamp, Fin.sum_univ_two, htr_nk_U0, htr_nk_U1]
    simp [K_all1, Spine.Kr]
  have hm_wd_E : motherEnergy (Spine.Kr K_all1) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
      (fun i => su2Matrix (tr wd i)) = -8 :=
    ((motherEnergy_su2_eq_su2TwistedEnergy K_all1 (fun _ _ => (1 : SpineSU2.SU2)) (tr wd)).trans
      (su2TwistedEnergy_one_eq_su2Energy K_all1 (tr wd))).trans hs_wd_E
  have hm_nk_E : motherEnergy (Spine.Kr K_all1) (fun _ _ => (1 : Matrix (Fin 2) (Fin 2) ℂ))
      (fun i => su2Matrix (tr wd_nonker i)) = 0 :=
    ((motherEnergy_su2_eq_su2TwistedEnergy K_all1 (fun _ _ => (1 : SpineSU2.SU2)) (tr wd_nonker)).trans
      (su2TwistedEnergy_one_eq_su2Energy K_all1 (tr wd_nonker))).trans hs_nk_E
  have hsig_wd : (K_all1 0 1 : ℝ) * (Matrix.trace ((tr wd 0).U * ((tr wd 1).U)ᴴ)).re = 2 := by
    simp [htr_wd_U, K_all1]
  have hsig_nk : (K_all1 0 1 : ℝ) * (Matrix.trace ((tr wd_nonker 0).U * ((tr wd_nonker 1).U)ᴴ)).re = -2 := by
    rw [htr_nk_U0, htr_nk_U1]
    simp [K_all1]
  exact ⟨⟨q, hq, hz_pr, hz_frob, hlohe0, hham2, hmatch2, hK2⟩,
         ⟨q_pos, hqp, hqp_nn, hzp_pr, hm_neg2, hs_neg2⟩,
         ⟨K_all1, s₀, φ_sgn, wd, htr_ker, hs_wd_E, hs_ker_E, hs_nk_E,
          hm_wd_E, hm_nk_E, hsig_wd, hsig_nk⟩⟩

end Capstone4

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

def node_quat_nematic_force_eq_loheRHS : NodeMeta :=
  { decl := ``quat_nematic_force_eq_loheRHS,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAPSTONE 4A (SPINE-ROOTED ZERO-NN NEMATIC ↔ loheRHS BRIDGE): on S³ ⊂ ℍ, quatNematicField equals C_z z_i, loheRHS evaluated at quatNematicField equals nematicTangentialForce (both -P⊥(C_z z_i)) and coupledLoheGradRHS at quatGramCoupling, with descent sign -‖loheRHS‖² and O(4) equivariance/PR invariance",
    paper := "Coherence Lattice Mother-Spine Trunk Unification (Sector 4); welds ZeroNNFrontierTheorems, HourglassNematicWaist, and UniversalCouplingManifold to BridgeLohe.loheRHS" }

def node_motherSpine_su2_hourglass_nematic_trunk_law : NodeMeta :=
  { decl := ``motherSpine_su2_hourglass_nematic_trunk_law,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAPSTONE 4B (QUENCHED GRAM-COUPLING MOTHER-SPINE ↔ NEMATIC ↔ HOURGLASS TRUNK LAW): couples MotherSpine, SpineSU2, CouplingLaplacianPlatonic, UniversalCouplingManifold, ZeroNNFrontierTheorems & HourglassNematicWaist through K_gram (H_Lohe = n/PR; nonnegative-Gram motherEnergy = su2Energy = -2n/PR, collapse-promoting su2Flow = toMatrixℂ(-2•loheRHS) opposing F_nem with ascent +2‖loheRHS‖²), PR-fitted waist r₀'=√PR, and exact satisfiability iff",
    paper := "Coherence Lattice Mother-Spine Trunk Unification (Sector 4); integrates MotherSpine, SpineSU2, CouplingLaplacianPlatonic, UniversalCouplingManifold, ZeroNNFrontierTheorems, HourglassNematicWaist" }

def node_motherSpine_wave6_transport_and_eligibility_bridge : NodeMeta :=
  { decl := ``motherSpine_wave6_transport_and_eligibility_bridge,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CAPSTONE 4C (SITE-LOCAL MOTHER-SPINE ↔ WAVE-6 DIHEDRAL TRANSPORT & ELIGIBILITY BRIDGE): discloses central {1,-I₂} image of φ : DihedralGroup m →* SU(2) and proves single-site Wave-6 kernel edits preserve tr(wd), su2Energy, motherEnergy, bondSig, and forwardElig = Foundation.Rung0.eligibility",
    paper := "Coherence Lattice Mother-Spine Trunk Unification (Sector 4); welds DicyclicDihedralObstruction, MultiHopCompositionObstruction & WorkingContextDelayedCredit onto MotherSpine & SpineSU2" }

def node_capstone4_nonvacuity_witness : NodeMeta :=
  { decl := ``capstone4_nonvacuity_witness,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "SECTOR 4 NON-VACUITY WITNESS & IN-FAMILY DIHEDRAL CONTRAST: 8-point antipodal S³ basis (PR=4, loheRHS=0, H_Lohe=2, r₀=2 catenoid |K|=1/4), 2-point nonnegative-Gram pair (motherEnergy=su2Energy=-2), and in-family DihedralGroup 3 →* SU(2) sign character showing [r 2] preserves tr(wd) (-8, 2) while [sr 0] shifts su2Energy/motherEnergy (-8→0) and bondSig (2→-2)",
    paper := "Coherence Lattice Mother-Spine Trunk Unification (Sector 4); non-vacuity witness & in-family dihedral contrast for Capstones 4A–4C" }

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
#print axioms Foundation.Rung0.UnifiedManifold.imQuatToR3_lie_isomorphism
#print axioms Foundation.Rung0.UnifiedManifold.imQuatToR3_plaquette_so3
#print axioms Foundation.Rung0.UnifiedManifold.universal_vonMises_curvature_and_capacity_law
#print axioms Foundation.Rung0.UnifiedManifold.clrDrift_pos_root_iff_supercritical
#print axioms Foundation.Rung0.UnifiedManifold.unified_clr_equilibrium_curvature_law
#print axioms Foundation.Rung0.UnifiedManifold.finite_phaseGrid_cosine_fisher_response
#print axioms Foundation.Rung0.UnifiedManifold.quatToR4_injective
#print axioms Foundation.Rung0.UnifiedManifold.inner_quat_eq_dot_quatToR4
#print axioms Foundation.Rung0.UnifiedManifold.quatNematicField_eq_gramSum
#print axioms Foundation.Rung0.UnifiedManifold.quat_nematic_force_eq_loheRHS
#print axioms Foundation.Rung0.UnifiedManifold.motherSpine_su2_hourglass_nematic_trunk_law
#print axioms Foundation.Rung0.UnifiedManifold.motherSpine_wave6_transport_and_eligibility_bridge
#print axioms Foundation.Rung0.UnifiedManifold.capstone4_nonvacuity_witness
