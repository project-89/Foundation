/-
Rung 0 (substrate) — HOURGLASS / CATENOID WAIST & MID-DEPTH NEMATIC PRESSURE GEOMETRY
(Module 12 — Unified Manifold & Zero-NN Nematic-Curvature Bridge, v3 Opus-remediated).

Connects Foundation's kernel-proven von Mises Fisher–Rao Brioschi curvature
(`CoherenceLandscapeCurvature.lean`, `CLR.lean`) and second-order spherical nematic
uniformity (`ZeroNNFrontierTheorems.lean`) to formalize how effective participation ratio
`PR(z) = (tr C_z)² / ‖C_z‖_F²`, spherical nematic crowding energy `E_nem(z) = (1/4) ‖C_z‖_F²`,
embedded minimal-surface catenoid curvature `K_cat(ℓ) = -r₀² / r(ℓ)⁴`, and variational
bottleneck free energy `V(p) = α p + γ / p` relate algebraically and analytically.

Under an assumed PR waist profile (Theorem 3b / `nematic_crowding_peaks_at_waist_ensemble`)
or the squared-radius modelling identification `PR(z) = r(ℓ)²` on a finite depth window
`[ℓ₀ - a, ℓ₀ + a]` (Theorem 3c / `catenoid_nematic_profile_window`, with exact finite-dimension
no-go `catenoid_profile_family_unsatisfiable` proving why finite ambient width `D` forbids an
unbounded `∀ ℓ : ℝ` catenoid match), nematic crowding energy and marginal restoring pressure
peak strictly at the waist `ℓ₀` and decay toward both rims.

Builds directly on `CoherenceLandscape.diagonalBrioschiCurvature`,
`CoherenceLandscape.hasDerivAt_liouville_diagonal`, `ZeroNNFrontier.nematicCov`,
`ZeroNNFrontier.frobSq`, `ZeroNNFrontier.tangProj`, `ZeroNNFrontier.uniformityEnergy`,
`ZeroNNFrontier.nematic_mean_uniformity_directional_deriv`, and `CLR.clrDrift` — zero
redefinition, zero `sorry`, standard axioms only.

WHAT IS PROVEN (19 registered headline theorems, kernel-checked; zero `sorry`, standard axioms only):
1. **Family 1 — Participation Ratio ↔ Nematic Crowding Energy, `[1, D]` Bounds, Subspace Cap, `O(D)` Invariance & Tangential Force:**
   - `participationRatio_unit_eq_inv_frobSq`: for `0 < N` and unit-sphere states
     (`∀ i, normSq (z i) = 1`), `0 < frobSq (nematicCov z)`,
     `participationRatio z = 1 / frobSq (nematicCov z)`,
     `nematicCrowdingEnergy z = 1 / (4 * participationRatio z) = uniformityEnergy 0 1 z`.
   - `participationRatio_unit_bounds_and_iff`: sharp universal bounds `1 ≤ PR(z) ≤ D`
     (upper bound attained for every `0 < D` by `ZeroNNFrontier.antipodal_basis_isotropic_equilibrium_witness`;
     lower bound attained by collinear states), with `PR(z) = D ↔ nematicCov z = (1 / D) • 1`
     and `PR(z) = 1 ↔ ∀ i j, (dot (z i) (z j)) ^ 2 = 1`.
   - `nematic_crowding_strictAnti_of_pr`: exact anti-monotonicity and rational gap identity
     `PR(z₂) < PR(z₁) ↔ E_nem(z₁) < E_nem(z₂)` with
     `E_nem(z₂) - E_nem(z₁) = (PR(z₁) - PR(z₂)) / (4 * PR(z₁) * PR(z₂))`.
   - `subspace_confined_pr_le_rank`: any unit ensemble confined to a `k`-dimensional subspace
     spanned by an orthonormal frame `Q : Matrix (Fin D) (Fin k) ℝ` (`Qᵀ * Q = 1`) satisfies
     `1 / k ≤ frobSq (nematicCov z)` and `PR(z) ≤ k`, with BOTH `PR(z) = k` and
     `frobSq (nematicCov z) = 1 / k` equivalent to `nematicCov c = (1 / k) • 1`.
   - `participationRatio_ortho_invariant`: for every `R ∈ Matrix.orthogonalGroup (Fin D) ℝ`,
     rotating `z i ↦ R.mulVec (z i)` preserves `normSq`, conjugates `nematicCov z ↦ R * C * Rᵀ`,
     and leaves `frobSq (nematicCov z)`, `nematicCrowdingEnergy z`, and `participationRatio z` invariant.
   - `nematic_tangential_force_identity_and_stationarity`: for `F_nem(z, i) := -tangProj (z i) (C z_i)`,
     proves tangency `⟨F_nem, z_i⟩ = 0`, exact norm `‖F_nem‖² = ‖C z_i‖² - ⟨z_i, C z_i⟩²`,
     repulsive descent inner product `⟨F_nem, C z_i⟩ = -‖F_nem‖²`, exact single-site directional
     derivative `HasDerivAt (ε ↦ uniformityEnergy 0 1 (update z i (z i + ε • F_nem))) (-(1/N) ‖F_nem‖²) 0`,
     and stationarity iff `z_i` is an eigenvector of `C` with unique eigenvalue `⟨C z_i, z_i⟩`.
   - `nematic_force_zero_of_isotropic_or_collinear`: general stationarity corollary proving that
     BOTH isotropic equilibria (`C = (1 / D) • 1`, global minimum of `E_nem` by Theorem 1b) and
     rank-1 collinear collapse (`∀ a b, ⟨z_a, z_b⟩² = 1`, global maximum of `E_nem` by Theorem 1b)
     satisfy `∀ i, F_nem(z, i) = 0`.

2. **Family 2 — Warped Depth Surface, Parametrisation Contrast & Embedded Catenoid Curvature:**
   - `warpedDepth_brioschi_eq_neg_rpp_div_r`: for any globally differentiable `r : ℝ → ℝ`
     (`∀ x, HasDerivAt r (r' x) x`, `HasDerivAt r' r'' ℓ`, `0 < r ℓ`), the arc-length warped metric
     `ds² = dℓ² + r(ℓ)² dθ²` yields `diagonalBrioschiCurvature = -r'' / r`, anchored via
     `hasDerivAt_liouville_diagonal`, with exact sign trichotomy (`r'' > 0 ↔ K < 0`,
     `r'' = 0 ↔ K = 0`, `r'' < 0 ↔ K > 0`).
   - `warped_cosh_profile_constant_curvature`: explicit parametrisation-contrast theorem proving
     that under arc-length depth `ds² = dℓ² + r(ℓ)² dθ²` with the same `cosh` profile
     `r(ℓ) = r₀ cosh((ℓ - ℓ₀) / r₀)`, `K_Gauss ≡ -(1 / r₀²)` is constant everywhere (no waist peak).
   - `catenoid_minimal_surface_exact_geometry`: for `r(ℓ) = r₀ cosh((ℓ - ℓ₀) / r₀)` (`r₀ > 0`) with
     the Euclidean revolution first fundamental form `E(ℓ) = 1 + r'(ℓ)² = cosh²((ℓ - ℓ₀) / r₀)`,
     `G(ℓ) = r(ℓ)²` (exercising the non-constant-`E` `-E' G G'` term of `diagonalBrioschiCurvature`):
     (a) certified `HasDerivAt` chain + `hasDerivAt_liouville_diagonal` at every `ℓ`;
     (b) unique strict global minimum waist `r(ℓ) ≥ r₀` (eq iff `ℓ = ℓ₀`, `r'(ℓ₀) = 0`);
     (c) classical surface-of-revolution ODE identity `r(ℓ) r''(ℓ) - (1 + r'(ℓ)²) = 0` and
         metric identities `E(ℓ) = 1 + r'(ℓ)²`, `G(ℓ) = r(ℓ)²`;
     (d) exact negative Gaussian curvature `K_cat(ℓ) = -1 / (r₀² cosh⁴((ℓ - ℓ₀)/r₀)) = -r₀² / r(ℓ)⁴ < 0`;
     (e) strict unique global maximum of `|K_cat(ℓ)|` at `ℓ = ℓ₀` (`1 / r₀²`), strictly decreasing in `|ℓ - ℓ₀|`.

3. **Family 3 — Variational Bottleneck–Nematic Equilibrium, Ensemble Waist Peak, Finite-Dimension No-Go & Windowed Catenoid–Nematic Identity:**
   - `bottleneck_freeEnergy_unique_min`: for `α > 0, γ > 0`, certifies `HasDerivAt V (α - γ/p²) p`
     for EVERY `p > 0`, `V'(p*) = 0`, `V''(p*) = 2γ / p*³ > 0` at `p* = √(γ / α)`, `V(p*) = 2√(αγ)`,
     and strict global minimality on `(0, ∞)`.
   - `equilibrium_nematic_tension_peaks_at_waist`: monotone-transform & variational equilibrium
     corollary proving: (a) both sufficiency AND necessity (`√(γ / α(ℓ)) = p_floor ↔ γ = α(ℓ) p_floor²`)
     plus unique strict global minimality (`V(q) ≥ V(p_floor)` with `V(q) = V(p_floor) ↔ q = p_floor`),
     with `γ*(ℓ)` peaking strictly where `α(ℓ)` peaks; (b) `HasDerivAt (x ↦ 1 / (4 x)) (-(1 / (4 x²))) x`
     for `x > 0`, so under an assumed positive waist profile `p(ℓ)` with strict minimum at `ℓ₀`,
     both `1 / (4 p(ℓ))` and `1 / (4 p(ℓ)²)` attain their strict unique maximum at `ℓ₀`.
   - `nematic_crowding_peaks_at_waist_ensemble`: ensemble-level waist theorem proving that for any
     depth family `zf : ℝ → Fin N → Fin D → ℝ` of unit ensembles whose `participationRatio` attains a
     strict unique global minimum at `ℓ₀`, `nematicCrowdingEnergy (zf ℓ)` attains its strict unique
     global maximum at `ℓ₀`.
   - `catenoid_curvature_eq_nematic_pressure_law`: proves the exact satisfiability iff
     `(∃ ℓ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ)²) ↔ r₀² ≤ participationRatio z`
     (witnessed via `Real.arsinh`), and under that squared-radius modelling hypothesis proves the
     four-way identity `|K_cat(r₀, ℓ₀, ℓ)| = r₀² / PR(z)² = r₀² ‖C_z‖_F⁴ = 4 r₀² (1 / (4 PR(z)²)) = 1 / (r₀² cosh⁴((ℓ - ℓ₀)/r₀))`.
   - `catenoid_profile_family_unsatisfiable`: finite-dimension no-go theorem proving that NO fixed-width
     family `zf : ℝ → Fin N → Fin D → ℝ` of unit ensembles can match `PR(zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²`
     for all `ℓ : ℝ` (because `PR ≤ D` while `r(ℓ)² → ∞` quadratically/exponentially).
   - `catenoid_nematic_profile_window`: finite-window depth-family theorem proving that if a family
     `zf(ℓ)` matches `PR(zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²` on `ℓ ∈ [ℓ₀ - a, ℓ₀ + a]` (`0 ≤ a`), then
     the two-sided finite-width feasibility bounds `1 ≤ r₀²` and `r₀² cosh²(a / r₀) ≤ D` hold and
     both `‖C_{zf(ℓ)}‖_F²` and `|K_cat(ℓ)|` peak strictly at `ℓ₀` across the window.
   - `catenoid_window_nonvacuity_witness`: explicit continuous non-vacuity witness in `D = N = 2`
     (`r₀ = 1`, `a = Real.arsinh 1`, `r₀² cosh²(a / r₀) = 2 = D`) realizing BOTH
     `catenoid_nematic_profile_window` on `[ℓ₀ - arsinh 1, ℓ₀ + arsinh 1]` AND
     `nematic_crowding_peaks_at_waist_ensemble` globally on `ℝ`.

4. **Family 4 — Non-Vacuity Witness & Curvature-Matched Spine-Rooted CLR–Catenoid Bridge:**
   - `hourglass_nonvacuity_witness`: concrete ensembles in `ℝ⁴` exhibiting a wide isotropic rim
     (`PR = 4`, `E_nem = 1/16`, `F_nem = 0`), an isotropic ensemble on a 2-dimensional coordinate
     subspace (`PR = 2`, `E_nem = 1/8`, `F_nem = 0`), and rank-1 collapse (`PR = 1`, `E_nem = 1/4`,
     `F_nem = 0`), paired with the matching `r₀ = √2, ℓ₀ = 5` catenoid (`PR(z_waist) = r(5)² = 2`,
     `|K_cat(√2, 5, 5)| = 1/2 = (√2)² (1/2)²`) and a `2a` arc-length warped instance (`K = -1/2`).
   - `unified_hourglass_clr_curvature_bridge` (`root := .rooted` on `CLR.clrDrift`): factors out the
     universal negative-curvature catenoid matching lemma `catenoid_waist_match_of_neg` and applies it
     at the unique supercritical CLR root `K* > 0` (`η ≠ 0`, `r > 0`, `4 < r * c`, where the universal
     `∀ K > 0` curvature theorem gives `vonMisesGaussianCurvature K* < 0`), matching
     `catenoidCurvature r₀ ℓ₀ ℓ₀ = vonMisesGaussianCurvature K*` at `r₀ = 1 / √(-K_vM(K*))`.

HARD BOUNDARY (do not round up):
- All theorems here are deterministic finite-dimensional mathematics and classical differential
  geometry (plus the spine-rooted CLR root construction in `unified_hourglass_clr_curvature_bridge`,
  noting that `vonMisesGaussianCurvature K < 0` holds universally for all `K > 0` and is not an
  equilibrium-specific sign).
- The waist peak of `|K_cat(ℓ)|` depends on the depth parametrisation: under arc-length depth
  `ds² = dℓ² + r(ℓ)² dθ²` with the same `cosh` profile, `K_Gauss ≡ -1 / r₀²` is constant
  (`warped_cosh_profile_constant_curvature`).
- The ODE `r r'' - (1 + r'²) = 0` is proved as an algebraic identity representing the classical
  zero-mean-curvature revolution condition; mean curvature and an explicit 3D Euclidean embedding
  `(r(ℓ) cos θ, r(ℓ) sin θ, ℓ)` are not formalized here, and `E(ℓ), G(ℓ)` are taken as the
  catenoid first fundamental form by definition via `CoherenceLandscape.diagonalBrioschiCurvature`
  (anchored by `hasDerivAt_liouville_diagonal`), not via a Mathlib Levi-Civita connection bundle.
- `participationRatio` uses `ZeroNNFrontier.nematicCov` (uncentered empirical second-moment tensor
  `(1/N) ∑ z_i z_iᵀ`, coinciding with centered covariance iff `meanVec z = 0`). Junk values outside
  the theorem domains: `participationRatio z = 0` when `nematicCov z = 0` (e.g., `N = 0` or `z ≡ 0`);
  `bottleneckFreeEnergy α γ 0 = 0`; `catenoid*` are intended for `r₀ > 0` only.
- Does NOT prove that arbitrary gradient-trained neural networks must converge to a catenoid
  profile `r(ℓ) = r₀ cosh((ℓ - ℓ₀)/r₀)`, nor that learned weights `γ_nem(ℓ)` equal `γ*(ℓ)`
  without empirical measurement.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.CoherenceLandscapeCurvature
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.HourglassWaist

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.CoherenceLandscape
open Foundation.Rung0.ZeroNNFrontier
open Finset Matrix Real
open scoped BigOperators

/-! ## 1. Family 1 — Participation Ratio, Nematic Crowding Energy, Subspace Cap & O(D) Invariance -/

section ParticipationRatioAndNematic

/-- Effective participation ratio `PR(z) := (tr C_z)² / ‖C_z‖_F²` of a finite ensemble
`z : Fin N → Fin D → ℝ`, built directly on `ZeroNNFrontier.nematicCov` and `frobSq`.
*(Division-by-zero junk value: equals `0` when `nematicCov z = 0`, e.g. `N = 0` or `z ≡ 0`.)* -/
noncomputable def participationRatio {N D : ℕ} (z : Fin N → Fin D → ℝ) : ℝ :=
  (∑ k : Fin D, nematicCov z k k) ^ 2 / frobSq (nematicCov z)

/-- Pure nematic crowding energy `E_nem(z) := (1 / 4) ‖C_z‖_F²` (`= uniformityEnergy 0 1 z`). -/
noncomputable def nematicCrowdingEnergy {N D : ℕ} (z : Fin N → Fin D → ℝ) : ℝ :=
  (1 / 4 : ℝ) * frobSq (nematicCov z)

/-- Spherical tangential nematic repulsive force at site `i`:
  `F_nem(z, i) := -tangProj (z i) ((nematicCov z).mulVec (z i))`.
Equals `N • (-∇_{S^{D-1}} E_nem)` (verified via `nematic_mean_uniformity_directional_deriv` in
`nematic_tangential_force_identity_and_stationarity`). -/
noncomputable def nematicTangentialForce {N D : ℕ} (z : Fin N → Fin D → ℝ) (i : Fin N) : Fin D → ℝ :=
  fun k => -(tangProj (z i) (Matrix.mulVec (nematicCov z) (z i)) k)

/-- Exact double-sum representation of `frobSq (nematicCov z)` via pairwise squared inner products. -/
lemma frobSq_nematicCov_eq_avg_dot_sq {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ) :
    frobSq (nematicCov z) =
      (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2 := by
  have h1 := infonce_second_order_eq_mean_plus_nematic hN z 1
  have h2 := infonce_second_order_eq_mean_plus_nematic hN z (-1)
  have hsum :
      (1 / ((N : ℝ) ^ 2)) *
          ∑ i : Fin N, ∑ j : Fin N,
            (1 + 1 * dot (z i) (z j) + (1 ^ 2 / 2) * (dot (z i) (z j)) ^ 2) +
      (1 / ((N : ℝ) ^ 2)) *
          ∑ i : Fin N, ∑ j : Fin N,
            (1 + (-1) * dot (z i) (z j) + ((-1) ^ 2 / 2) * (dot (z i) (z j)) ^ 2) =
      (1 / ((N : ℝ) ^ 2)) *
          ∑ i : Fin N, ∑ j : Fin N, (2 + (dot (z i) (z j)) ^ 2) := by
    rw [← mul_add, ← Finset.sum_add_distrib]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_add_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hconst : (1 / ((N : ℝ) ^ 2)) * ∑ _i : Fin N, ∑ _j : Fin N, (2 : ℝ) = 2 := by
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hN0]
  have hsplit :
      (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (2 + (dot (z i) (z j)) ^ 2) =
        2 + (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2 := by
    simp_rw [Finset.sum_add_distrib, mul_add, hconst]
  linarith

/-- **Theorem 1a — Unit-Sphere Participation Ratio ↔ Inverse Nematic Crowding Identity.**
For any nonempty unit-sphere ensemble (`0 < N`, `∀ i, normSq (z i) = 1`):
1. `0 < frobSq (nematicCov z)` and `0 < participationRatio z`;
2. `participationRatio z = 1 / frobSq (nematicCov z)` and `frobSq (nematicCov z) = 1 / participationRatio z`;
3. `nematicCrowdingEnergy z = 1 / (4 * participationRatio z) = uniformityEnergy 0 1 z`. -/
theorem participationRatio_unit_eq_inv_frobSq
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1) :
    0 < frobSq (nematicCov z) ∧
    0 < participationRatio z ∧
    participationRatio z = 1 / frobSq (nematicCov z) ∧
    frobSq (nematicCov z) = 1 / participationRatio z ∧
    nematicCrowdingEnergy z = 1 / (4 * participationRatio z) ∧
    nematicCrowdingEnergy z = uniformityEnergy 0 1 z := by
  obtain ⟨hD, htr, _, hlb, _⟩ := unit_sphere_nematic_isotropy_bound hN z hz
  have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  have hfrob_pos : 0 < frobSq (nematicCov z) := lt_of_lt_of_le (div_pos one_pos hDpos) hlb
  have hfrob_ne : frobSq (nematicCov z) ≠ 0 := hfrob_pos.ne'
  have hpr_eq : participationRatio z = 1 / frobSq (nematicCov z) := by
    unfold participationRatio
    rw [htr, one_pow]
  have hpr_pos : 0 < participationRatio z := by
    rw [hpr_eq]
    exact div_pos one_pos hfrob_pos
  have hinv : frobSq (nematicCov z) = 1 / participationRatio z := by
    rw [hpr_eq]
    field_simp [hfrob_ne]
  have hE : nematicCrowdingEnergy z = 1 / (4 * participationRatio z) := by
    unfold nematicCrowdingEnergy
    rw [hinv]
    ring
  have hU : nematicCrowdingEnergy z = uniformityEnergy 0 1 z := by
    unfold nematicCrowdingEnergy uniformityEnergy
    ring
  exact ⟨hfrob_pos, hpr_pos, hpr_eq, hinv, hE, hU⟩

/-- **Theorem 1b — Sharp Universal `[1, D]` Participation Ratio Bounds & Exact Equality Characterizations.**
For any nonempty unit-sphere ensemble (`0 < N`, `∀ i, normSq (z i) = 1`):
1. `1 ≤ participationRatio z` and `participationRatio z ≤ D` (the upper bound is attained for
   every `0 < D` by `ZeroNNFrontier.antipodal_basis_isotropic_equilibrium_witness`; the lower
   bound is attained by any collinear ensemble `z_j = ±u`);
2. `participationRatio z = D ↔ nematicCov z = (1 / D) • 1` (isotropic equilibrium);
3. `participationRatio z = 1 ↔ ∀ i j : Fin N, (dot (z i) (z j)) ^ 2 = 1` (rank-1 collinear collapse). -/
theorem participationRatio_unit_bounds_and_iff
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1) :
    (1 : ℝ) ≤ participationRatio z ∧
    participationRatio z ≤ (D : ℝ) ∧
    (participationRatio z = (D : ℝ) ↔
      nematicCov z = (1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)) ∧
    (participationRatio z = 1 ↔ ∀ i j : Fin N, (dot (z i) (z j)) ^ 2 = 1) := by
  obtain ⟨hD, _, _, hlb, hiso_iff⟩ := unit_sphere_nematic_isotropy_bound hN z hz
  obtain ⟨hfrob_pos, _, hpr_eq, _, _, _⟩ := participationRatio_unit_eq_inv_frobSq hN z hz
  have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN0 : (N : ℝ) ≠ 0 := hNpos.ne'
  have hdot_le : ∀ i j : Fin N, (dot (z i) (z j)) ^ 2 ≤ 1 := by
    intro i j
    have hcs := dot_sq_le_normSq_mul_normSq (z i) (z j)
    rw [hz i, hz j, mul_one] at hcs
    exact hcs
  have hfrob_le_one : frobSq (nematicCov z) ≤ 1 := by
    rw [frobSq_nematicCov_eq_avg_dot_sq hN z]
    have hsum_le : (∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2) ≤ ((N : ℝ) ^ 2) := by
      calc
        ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2
            ≤ ∑ _i : Fin N, ∑ _j : Fin N, (1 : ℝ) :=
              Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hdot_le i j
        _ = (N : ℝ) ^ 2 := by
              simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
                mul_one]
              ring
    have hinv_nn : (0 : ℝ) ≤ 1 / ((N : ℝ) ^ 2) := by positivity
    calc
      (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2
          ≤ (1 / ((N : ℝ) ^ 2)) * ((N : ℝ) ^ 2) := mul_le_mul_of_nonneg_left hsum_le hinv_nn
      _ = 1 := by field_simp [hN0]
  have hpr_ge_one : (1 : ℝ) ≤ participationRatio z := by
    rw [hpr_eq, le_div_iff₀ hfrob_pos]
    linarith
  have hpr_le_D : participationRatio z ≤ (D : ℝ) := by
    rw [hpr_eq, div_le_iff₀ hfrob_pos]
    have hmul := mul_le_mul_of_nonneg_left hlb hDpos.le
    have hDne : (D : ℝ) ≠ 0 := hDpos.ne'
    have h1 : (D : ℝ) * (1 / (D : ℝ)) = 1 := by field_simp [hDne]
    linarith
  have htop_iff : participationRatio z = (D : ℝ) ↔
      nematicCov z = (1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [← hiso_iff, hpr_eq, div_eq_iff hfrob_pos.ne']
    have hDne : (D : ℝ) ≠ 0 := hDpos.ne'
    constructor
    · intro h
      field_simp [hDne]
      linarith
    · intro h
      rw [h]
      field_simp [hDne]
  have hbot_iff : participationRatio z = 1 ↔ ∀ i j : Fin N, (dot (z i) (z j)) ^ 2 = 1 := by
    rw [hpr_eq, div_eq_iff hfrob_pos.ne', one_mul, eq_comm]
    rw [frobSq_nematicCov_eq_avg_dot_sq hN z]
    constructor
    · intro heq i j
      have hsum_eq : ∑ a : Fin N, ∑ b : Fin N, (1 - (dot (z a) (z b)) ^ 2) = 0 := by
        have hconst : ∑ _a : Fin N, ∑ _b : Fin N, (1 : ℝ) = (N : ℝ) ^ 2 := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
          ring
        have hsum_val : (∑ a : Fin N, ∑ b : Fin N, (dot (z a) (z b)) ^ 2) = (N : ℝ) ^ 2 := by
          have hmul := congrArg (fun x => ((N : ℝ) ^ 2) * x) heq
          have hcancel : ((N : ℝ) ^ 2) * ((1 / ((N : ℝ) ^ 2)) *
              ∑ a : Fin N, ∑ b : Fin N, (dot (z a) (z b)) ^ 2) =
              ∑ a : Fin N, ∑ b : Fin N, (dot (z a) (z b)) ^ 2 := by
            field_simp [hN0]
          rw [hcancel, mul_one] at hmul
          exact hmul
        simp_rw [Finset.sum_sub_distrib, hconst, hsum_val, sub_self]
      have houter :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
          Finset.sum_nonneg fun b _ => sub_nonneg.mpr (hdot_le a b))).mp hsum_eq
      have hinner :=
        (Finset.sum_eq_zero_iff_of_nonneg (fun b _ =>
          sub_nonneg.mpr (hdot_le i b))).mp (houter i (Finset.mem_univ i)) j (Finset.mem_univ j)
      linarith
    · intro hall
      simp_rw [hall]
      simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
      field_simp [hN0]
  exact ⟨hpr_ge_one, hpr_le_D, htop_iff, hbot_iff⟩

/-- **Theorem 1c — Exact Anti-Monotonicity Between Participation Ratio and Nematic Crowding Energy.**
Pinching a representation to a narrower waist (`PR(z₂) < PR(z₁)`) strictly increases its
nematic crowding energy by the exact rational gap `(PR(z₁) - PR(z₂)) / (4 * PR(z₁) * PR(z₂))`. -/
theorem nematic_crowding_strictAnti_of_pr
    {N₁ N₂ D₁ D₂ : ℕ} (hN₁ : 0 < N₁) (hN₂ : 0 < N₂)
    (z₁ : Fin N₁ → Fin D₁ → ℝ) (z₂ : Fin N₂ → Fin D₂ → ℝ)
    (hz₁ : ∀ i, normSq (z₁ i) = 1) (hz₂ : ∀ i, normSq (z₂ i) = 1) :
    nematicCrowdingEnergy z₂ - nematicCrowdingEnergy z₁ =
      (participationRatio z₁ - participationRatio z₂) /
        (4 * participationRatio z₁ * participationRatio z₂) ∧
    (participationRatio z₂ < participationRatio z₁ ↔
      nematicCrowdingEnergy z₁ < nematicCrowdingEnergy z₂) := by
  obtain ⟨_, hp1_pos, _, _, hE1, _⟩ := participationRatio_unit_eq_inv_frobSq hN₁ z₁ hz₁
  obtain ⟨_, hp2_pos, _, _, hE2, _⟩ := participationRatio_unit_eq_inv_frobSq hN₂ z₂ hz₂
  have hp1_ne : participationRatio z₁ ≠ 0 := hp1_pos.ne'
  have hp2_ne : participationRatio z₂ ≠ 0 := hp2_pos.ne'
  have hgap :
      nematicCrowdingEnergy z₂ - nematicCrowdingEnergy z₁ =
        (participationRatio z₁ - participationRatio z₂) /
          (4 * participationRatio z₁ * participationRatio z₂) := by
    rw [hE1, hE2]
    field_simp [hp1_ne, hp2_ne]
  have hden_pos : 0 < 4 * participationRatio z₁ * participationRatio z₂ := by positivity
  refine ⟨hgap, ?_⟩
  constructor
  · intro hlt
    have hdiff_pos : 0 < nematicCrowdingEnergy z₂ - nematicCrowdingEnergy z₁ := by
      rw [hgap]
      exact div_pos (sub_pos.mpr hlt) hden_pos
    linarith
  · intro hlt
    have hdiff_pos : 0 < (participationRatio z₁ - participationRatio z₂) /
        (4 * participationRatio z₁ * participationRatio z₂) := by
      rw [← hgap]
      linarith
    have hnum_pos : 0 < participationRatio z₁ - participationRatio z₂ :=
      (div_pos_iff_of_pos_right hden_pos).mp hdiff_pos
    linarith

/-- Helper: an orthonormal-column frame `Q : Matrix (Fin D) (Fin k) ℝ` (`Qᵀ * Q = 1`)
isometrically embeds `ℝ^k` into `ℝ^D` (preserves inner products). -/
lemma orthonormalFrame_preserves_dot
    {D k : ℕ} (Q : Matrix (Fin D) (Fin k) ℝ) (hQ : Qᵀ * Q = 1) (u v : Fin k → ℝ) :
    dot (Q.mulVec u) (Q.mulVec v) = dot u v := by
  have hcol : ∀ a b : Fin k, ∑ d : Fin D, Q d a * Q d b = if a = b then 1 else 0 := by
    intro a b
    have hab := congrArg (fun M : Matrix (Fin k) (Fin k) ℝ => M a b) hQ
    simpa [Matrix.mul_apply, Matrix.transpose_apply, Matrix.one_apply] using hab
  unfold dot
  simp only [Matrix.mulVec, dotProduct]
  calc
    ∑ d : Fin D, (∑ a : Fin k, Q d a * u a) * (∑ b : Fin k, Q d b * v b)
        = ∑ d : Fin D, ∑ a : Fin k, ∑ b : Fin k, (Q d a * Q d b) * (u a * v b) := by
            refine Finset.sum_congr rfl fun d _ => ?_
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun a _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun b _ => by ring
    _ = ∑ a : Fin k, ∑ b : Fin k, (∑ d : Fin D, Q d a * Q d b) * (u a * v b) := by
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.sum_comm]
          refine Finset.sum_congr rfl fun b _ => ?_
          rw [Finset.sum_mul]
    _ = ∑ a : Fin k, ∑ b : Fin k, (if a = b then (1 : ℝ) else 0) * (u a * v b) := by
          refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
          rw [hcol a b]
    _ = ∑ a : Fin k, u a * v a := by
          refine Finset.sum_congr rfl fun a _ => ?_
          simp

/-- **Theorem 1d — Subspace Bottleneck Cap (`PR(z) ≤ k`, `‖C_z‖_F² ≥ 1/k`).**
Whenever a unit-sphere ensemble `z : Fin N → Fin D → ℝ` (`0 < N`) is confined to a `k`-dimensional
subspace spanned by an orthonormal frame `Q : Matrix (Fin D) (Fin k) ℝ` (`Qᵀ * Q = 1`, i.e.,
`∀ i, z i = Q.mulVec (c i)`):
1. `0 < k` and the intrinsic subspace coordinates `c i` lie on `S^{k-1}` (`∀ i, normSq (c i) = 1`);
2. `nematicCov z = Q * nematicCov c * Qᵀ`, `frobSq (nematicCov z) = frobSq (nematicCov c)`,
   and `participationRatio z = participationRatio c`;
3. `1 / k ≤ frobSq (nematicCov z)` and `participationRatio z ≤ k`, with BOTH
   `participationRatio z = k` AND `frobSq (nematicCov z) = 1 / k` equivalent to isotropy inside
   `ℝ^k` (`nematicCov c = (1 / k) • 1`). -/
theorem subspace_confined_pr_le_rank
    {N D k : ℕ} (hN : 0 < N)
    (Q : Matrix (Fin D) (Fin k) ℝ) (hQ : Qᵀ * Q = 1)
    (z : Fin N → Fin D → ℝ) (c : Fin N → Fin k → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1)
    (hconf : ∀ i : Fin N, z i = Q.mulVec (c i)) :
    0 < k ∧
    (∀ i : Fin N, normSq (c i) = 1) ∧
    nematicCov z = Q * nematicCov c * Qᵀ ∧
    frobSq (nematicCov z) = frobSq (nematicCov c) ∧
    participationRatio z = participationRatio c ∧
    1 / (k : ℝ) ≤ frobSq (nematicCov z) ∧
    participationRatio z ≤ (k : ℝ) ∧
    (participationRatio z = (k : ℝ) ↔
      nematicCov c = (1 / (k : ℝ)) • (1 : Matrix (Fin k) (Fin k) ℝ)) ∧
    (frobSq (nematicCov z) = 1 / (k : ℝ) ↔
      nematicCov c = (1 / (k : ℝ)) • (1 : Matrix (Fin k) (Fin k) ℝ)) := by
  have hc_unit : ∀ i : Fin N, normSq (c i) = 1 := by
    intro i
    have h1 := hz i
    rw [hconf i] at h1
    unfold normSq at h1 ⊢
    rwa [orthonormalFrame_preserves_dot Q hQ] at h1
  have hcov_eq : nematicCov z = Q * nematicCov c * Qᵀ := by
    ext d₁ d₂
    simp only [nematicCov, Matrix.mul_apply, Matrix.transpose_apply]
    have hrhs :
        (∑ b : Fin k, (∑ a : Fin k, Q d₁ a * ((∑ i : Fin N, c i a * c i b) / (N : ℝ))) * Q d₂ b) =
          (∑ i : Fin N, (∑ a : Fin k, Q d₁ a * c i a) * (∑ b : Fin k, Q d₂ b * c i b)) / (N : ℝ) := by
      have hnum :
          (∑ i : Fin N, (∑ a : Fin k, Q d₁ a * c i a) * (∑ b : Fin k, Q d₂ b * c i b)) =
            ∑ b : Fin k, ∑ a : Fin k, Q d₁ a * (∑ i : Fin N, c i a * c i b) * Q d₂ b := by
        calc
          ∑ i : Fin N, (∑ a : Fin k, Q d₁ a * c i a) * (∑ b : Fin k, Q d₂ b * c i b)
              = ∑ i : Fin N, ∑ b : Fin k, ∑ a : Fin k,
                  Q d₁ a * (c i a * c i b) * Q d₂ b := by
                  refine Finset.sum_congr rfl fun i _ => ?_
                  rw [Finset.sum_mul, Finset.sum_comm]
                  refine Finset.sum_congr rfl fun b _ => ?_
                  rw [Finset.mul_sum]
                  refine Finset.sum_congr rfl fun a _ => by ring
          _ = ∑ b : Fin k, ∑ a : Fin k, ∑ i : Fin N,
                Q d₁ a * (c i a * c i b) * Q d₂ b := by
                rw [Finset.sum_comm]
                refine Finset.sum_congr rfl fun b _ => Finset.sum_comm
          _ = ∑ b : Fin k, ∑ a : Fin k,
                Q d₁ a * (∑ i : Fin N, c i a * c i b) * Q d₂ b := by
                refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a _ => ?_
                rw [← Finset.sum_mul, ← Finset.mul_sum]
      rw [hnum, Finset.sum_div]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [Finset.sum_div, Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => by ring
    rw [hrhs]
    congr 1
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hconf i]
    simp [Matrix.mulVec, dotProduct]
  have hfrob_eq : frobSq (nematicCov z) = frobSq (nematicCov c) := by
    rw [frobSq_nematicCov_eq_avg_dot_sq hN z, frobSq_nematicCov_eq_avg_dot_sq hN c]
    congr 1
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    rw [hconf i, hconf j, orthonormalFrame_preserves_dot Q hQ]
  obtain ⟨_, _, hprz, _, _, _⟩ := participationRatio_unit_eq_inv_frobSq hN z hz
  obtain ⟨_, _, hprc, _, _, _⟩ := participationRatio_unit_eq_inv_frobSq hN c hc_unit
  have hpr_eq : participationRatio z = participationRatio c := by
    rw [hprz, hprc, hfrob_eq]
  obtain ⟨hk, _, _, hlb_c, hfrob_iff_c⟩ := unit_sphere_nematic_isotropy_bound hN c hc_unit
  obtain ⟨_, hpr_le_k, htop_iff_c, _⟩ := participationRatio_unit_bounds_and_iff hN c hc_unit
  refine ⟨hk, hc_unit, hcov_eq, hfrob_eq, hpr_eq, ?_, ?_, ?_, ?_⟩
  · rwa [hfrob_eq]
  · rwa [hpr_eq]
  · rwa [hpr_eq]
  · rwa [hfrob_eq]

/-- **Theorem 1e — Exact `O(D)` Gauge Invariance of Participation Ratio & Nematic Crowding.**
For ANY orthogonal transformation `R ∈ Matrix.orthogonalGroup (Fin D) ℝ` (full `O(D)`,
reflections included) and ANY ensemble `z : Fin N → Fin D → ℝ`, letting `zR i := R.mulVec (z i)`:
1. `∀ i, normSq (zR i) = normSq (z i)`;
2. `nematicCov zR = R * nematicCov z * Rᵀ`;
3. `frobSq (nematicCov zR) = frobSq (nematicCov z)` and `nematicCrowdingEnergy zR = nematicCrowdingEnergy z`;
4. `participationRatio zR = participationRatio z`. -/
theorem participationRatio_ortho_invariant
    {N D : ℕ} (z : Fin N → Fin D → ℝ)
    (R : Matrix (Fin D) (Fin D) ℝ) (hR : R ∈ Matrix.orthogonalGroup (Fin D) ℝ) :
    let zR : Fin N → Fin D → ℝ := fun i => R.mulVec (z i)
    (∀ i : Fin N, normSq (zR i) = normSq (z i)) ∧
    nematicCov zR = R * nematicCov z * Rᵀ ∧
    frobSq (nematicCov zR) = frobSq (nematicCov z) ∧
    nematicCrowdingEnergy zR = nematicCrowdingEnergy z ∧
    participationRatio zR = participationRatio z := by
  intro zR
  have hRtR : Rᵀ * R = 1 := (Matrix.mem_orthogonalGroup_iff' (Fin D) ℝ).mp hR
  have hnorm : ∀ i : Fin N, normSq (zR i) = normSq (z i) := fun i =>
    orthonormalFrame_preserves_dot R hRtR (z i) (z i)
  have hcov : nematicCov zR = R * nematicCov z * Rᵀ := by
    ext d₁ d₂
    simp only [nematicCov, zR, Matrix.mul_apply, Matrix.transpose_apply]
    by_cases hN0 : N = 0
    · subst hN0
      simp
    · have hnum :
          (∑ i : Fin N, (∑ a : Fin D, R d₁ a * z i a) * (∑ b : Fin D, R d₂ b * z i b)) =
            ∑ b : Fin D, ∑ a : Fin D, R d₁ a * (∑ i : Fin N, z i a * z i b) * R d₂ b := by
        calc
          ∑ i : Fin N, (∑ a : Fin D, R d₁ a * z i a) * (∑ b : Fin D, R d₂ b * z i b)
              = ∑ i : Fin N, ∑ b : Fin D, ∑ a : Fin D,
                  R d₁ a * (z i a * z i b) * R d₂ b := by
                  refine Finset.sum_congr rfl fun i _ => ?_
                  rw [Finset.sum_mul, Finset.sum_comm]
                  refine Finset.sum_congr rfl fun b _ => ?_
                  rw [Finset.mul_sum]
                  refine Finset.sum_congr rfl fun a _ => by ring
          _ = ∑ b : Fin D, ∑ a : Fin D, ∑ i : Fin N,
                R d₁ a * (z i a * z i b) * R d₂ b := by
                rw [Finset.sum_comm]
                refine Finset.sum_congr rfl fun b _ => Finset.sum_comm
          _ = ∑ b : Fin D, ∑ a : Fin D,
                R d₁ a * (∑ i : Fin N, z i a * z i b) * R d₂ b := by
                refine Finset.sum_congr rfl fun b _ => Finset.sum_congr rfl fun a _ => ?_
                rw [← Finset.sum_mul, ← Finset.mul_sum]
      have hlhs : (∑ i : Fin N, R.mulVec (z i) d₁ * R.mulVec (z i) d₂) / (N : ℝ) =
          (∑ b : Fin D, ∑ a : Fin D, R d₁ a * (∑ i : Fin N, z i a * z i b) * R d₂ b) / (N : ℝ) := by
        simp only [Matrix.mulVec, dotProduct]
        rw [hnum]
      rw [hlhs, Finset.sum_div]
      refine Finset.sum_congr rfl fun b _ => ?_
      rw [Finset.sum_div, Finset.sum_mul]
      refine Finset.sum_congr rfl fun a _ => by ring
  have hfrob : frobSq (nematicCov zR) = frobSq (nematicCov z) := by
    rw [hcov]
    have h1 := ((ortho_preserves_frobSq (R * nematicCov z) R).2 hR).2
    rw [h1, frobSq_eq_trace_transpose_mul, frobSq_eq_trace_transpose_mul]
    have hmul : (R * nematicCov z)ᵀ * (R * nematicCov z) =
        (nematicCov z)ᵀ * (Rᵀ * R) * nematicCov z := by
      simp [Matrix.transpose_mul, Matrix.mul_assoc]
    rw [hmul, hRtR, Matrix.mul_one]
  have htr : ∑ k : Fin D, nematicCov zR k k = ∑ k : Fin D, nematicCov z k k := by
    rw [trace_nematicCov_eq_mean_normSq, trace_nematicCov_eq_mean_normSq]
    simp_rw [hnorm]
  have hE : nematicCrowdingEnergy zR = nematicCrowdingEnergy z := by
    unfold nematicCrowdingEnergy
    rw [hfrob]
  have hpr : participationRatio zR = participationRatio z := by
    unfold participationRatio
    rw [htr, hfrob]
  exact ⟨hnorm, hcov, hfrob, hE, hpr⟩

/-- **Theorem 1f — Spherical Nematic Tangential Force Identity, Descent Sign & Stationarity.**
At any unit site `i` (`normSq (z i) = 1`), letting `g := (nematicCov z).mulVec (z i)` and
`f := nematicTangentialForce z i = -tangProj (z i) g`:
1. `dot f (z i) = 0` (tangent to `S^{D-1}`);
2. `normSq f = normSq g - (dot (z i) g) ^ 2` (Pythagorean residual norm);
3. `dot f g = -normSq f` (repulsive descent sign against `C z_i`);
4. `HasDerivAt (ε ↦ uniformityEnergy 0 1 (Function.update z i (z i + ε • f))) (-(1 / N) * normSq f) 0`
   (first-order descent of `E_nem = uniformityEnergy 0 1`, showing `f = N • (-∇_{S^{D-1}} E_nem)`);
5. `f = 0 ↔ ∃ lam : ℝ, g = lam • z i` (vanishes iff `z i` is an eigenvector of `nematicCov z`),
   with uniqueness `lam = dot g (z i)`. -/
theorem nematic_tangential_force_identity_and_stationarity
    {N D : ℕ} (z : Fin N → Fin D → ℝ) (i : Fin N) (hz : normSq (z i) = 1) :
    let g : Fin D → ℝ := Matrix.mulVec (nematicCov z) (z i)
    let f : Fin D → ℝ := nematicTangentialForce z i
    dot f (z i) = 0 ∧
    normSq f = normSq g - (dot (z i) g) ^ 2 ∧
    dot f g = -normSq f ∧
    HasDerivAt
      (fun ε : ℝ => uniformityEnergy 0 1 (Function.update z i (z i + ε • f)))
      (-(1 / (N : ℝ)) * normSq f) 0 ∧
    (f = 0 ↔ ∃ lam : ℝ, g = lam • z i) ∧
    (∀ lam : ℝ, g = lam • z i → lam = dot g (z i)) := by
  intro g f
  have hf_eq : f = (-1 : ℝ) • tangProj (z i) g := by
    funext k
    simp [f, nematicTangentialForce, g]
  have horth : dot (tangProj (z i) g) (z i) = 0 := tangProj_orthogonal (z i) g hz
  have hf_orth : dot f (z i) = 0 := by
    rw [hf_eq, dot_smul_left, horth, mul_zero]
  have hf_norm : normSq f = normSq (tangProj (z i) g) := by
    rw [hf_eq, normSq_smul]
    norm_num
  have htang_norm : normSq (tangProj (z i) g) = normSq g - (dot (z i) g) ^ 2 := by
    have hsub : tangProj (z i) g = g - (dot g (z i)) • z i := by
      funext k
      simp [tangProj]
    rw [hsub, normSq_sub, dot_smul_right, normSq_smul, hz, dot_comm g (z i)]
    ring
  obtain ⟨hdot_ascent, _, _, hstat, huniq⟩ := tangProj_ascent_nonneg (z i) g hz
  have hdesc_dot : dot f g = -normSq f := by
    calc
      dot f g = (-1 : ℝ) * dot (tangProj (z i) g) g := by rw [hf_eq, dot_smul_left]
      _ = (-1 : ℝ) * dot g (tangProj (z i) g) := by rw [dot_comm]
      _ = (-1 : ℝ) * normSq (tangProj (z i) g) := by rw [hdot_ascent]
      _ = -normSq f := by rw [← hf_norm]; ring
  have hderiv :
      HasDerivAt
        (fun ε : ℝ => uniformityEnergy 0 1 (Function.update z i (z i + ε • f)))
        (-(1 / (N : ℝ)) * normSq f) 0 := by
    have hd := nematic_mean_uniformity_directional_deriv (0 : ℝ) (1 : ℝ) z i f
    convert hd using 1
    have hvec : (0 : ℝ) • meanVec z + (1 : ℝ) • Matrix.mulVec (nematicCov z) (z i) = g := by
      simp [g]
    rw [hvec, dot_comm g f, hdesc_dot]
    ring
  have hf0_iff : f = 0 ↔ tangProj (z i) g = 0 := by
    rw [hf_eq]
    constructor
    · intro hf0
      funext k
      have hk := congrFun hf0 k
      simp at hk
      exact hk
    · intro ht0
      rw [ht0, smul_zero]
  exact ⟨hf_orth, hf_norm.trans htang_norm, hdesc_dot, hderiv, hf0_iff.trans hstat, huniq⟩

/-- **Theorem 1g — General Stationarity of Isotropic Equilibria and Rank-1 Collapse.**
For ANY nonempty unit-sphere ensemble `z : Fin N → Fin D → ℝ` (`0 < N`, `∀ i, normSq (z i) = 1`),
if either `nematicCov z = (1 / D) • 1` (isotropic global minimum of `E_nem` by Theorem 1b,
`participationRatio_unit_bounds_and_iff`) OR `∀ a b, (dot (z a) (z b)) ^ 2 = 1` (rank-1 collinear
global maximum of `E_nem` by Theorem 1b), then the tangential nematic force vanishes at every site:
`∀ i, nematicTangentialForce z i = 0`. -/
theorem nematic_force_zero_of_isotropic_or_collinear
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1)
    (hcase : nematicCov z = (1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ) ∨
      ∀ a b : Fin N, (dot (z a) (z b)) ^ 2 = 1) :
    ∀ i : Fin N, nematicTangentialForce z i = 0 := by
  intro i
  have hstat := (nematic_tangential_force_identity_and_stationarity z i (hz i)).2.2.2.2.1
  rcases hcase with hiso | hcol
  · refine hstat.mpr ⟨1 / (D : ℝ), ?_⟩
    rw [hiso]
    ext k
    simp [Matrix.mulVec, dotProduct, Matrix.smul_apply, Matrix.one_apply]
  · refine hstat.mpr ⟨1, ?_⟩
    have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
    -- For every pair `i, j`, `z j = dot (z i) (z j) • z i` since `‖z j - ⟨z i, z j⟩ z i‖² = 0`.
    have hpar : ∀ j : Fin N, z j = dot (z i) (z j) • z i := by
      intro j
      have h0 : normSq (z j - dot (z i) (z j) • z i) = 0 := by
        rw [normSq_sub, dot_smul_right, normSq_smul, hz j, hz i, dot_comm (z j) (z i)]
        nlinarith [hcol i j]
      exact sub_eq_zero.mp ((normSq_eq_zero_iff _).mp h0)
    funext k
    simp only [Matrix.mulVec, dotProduct, nematicCov, Pi.smul_apply, smul_eq_mul, one_mul]
    have hlhs :
        (∑ l : Fin D, ((∑ j : Fin N, z j k * z j l) / (N : ℝ)) * z i l) =
          (∑ j : Fin N, z j k * dot (z j) (z i)) / (N : ℝ) := by
      calc
        ∑ l : Fin D, ((∑ j : Fin N, z j k * z j l) / (N : ℝ)) * z i l
            = (∑ l : Fin D, ∑ j : Fin N, (z j k * z j l) * z i l) / (N : ℝ) := by
                rw [Finset.sum_div]
                refine Finset.sum_congr rfl fun l _ => ?_
                rw [div_mul_eq_mul_div, Finset.sum_mul]
        _ = (∑ j : Fin N, ∑ l : Fin D, z j k * (z j l * z i l)) / (N : ℝ) := by
              congr 1
              rw [Finset.sum_comm]
              refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun l _ => by ring
        _ = (∑ j : Fin N, z j k * dot (z j) (z i)) / (N : ℝ) := by
              congr 1
              refine Finset.sum_congr rfl fun j _ => by
                rw [← Finset.mul_sum]; rfl
    rw [hlhs]
    have hterm : ∀ j : Fin N, z j k * dot (z j) (z i) = z i k := by
      intro j
      have hjk : z j k = dot (z i) (z j) * z i k := by
        have := congrFun (hpar j) k
        simpa [Pi.smul_apply, smul_eq_mul] using this
      rw [hjk, dot_comm (z j) (z i)]
      calc
        dot (z i) (z j) * z i k * dot (z i) (z j)
            = z i k * (dot (z i) (z j)) ^ 2 := by ring
        _ = z i k := by rw [hcol i j, mul_one]
    simp_rw [hterm]
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
    field_simp [hN0]

end ParticipationRatioAndNematic

/-! ## 2. Family 2 — Warped Depth Surface, Parametrisation Contrast & Catenoid Curvature -/

section CatenoidHourglassGeometry

/-- **Theorem 2a — Universal Gaussian Curvature Law for Arc-Length Warped Depth Profiles `ds² = dℓ² + r(ℓ)² dθ²`.**
For any globally differentiable `r : ℝ → ℝ` (`∀ x, HasDerivAt r (r' x) x`) with `HasDerivAt r' r'' ℓ`
and `0 < r ℓ`:
1. `diagonalBrioschiCurvature 1 (r ℓ)² 0 (2 r ℓ r' ℓ) (2 (r' ℓ² + r ℓ r'')) = -(r'' / r ℓ)`;
2. Exact sign trichotomy: convex neck (`r'' > 0`) ↔ `K < 0`, cylinder (`r'' = 0`) ↔ `K = 0`,
   concave bulge (`r'' < 0`) ↔ `K > 0`;
3. Certifies the intrinsic Liouville derivative anchor via `CoherenceLandscape.hasDerivAt_liouville_diagonal`. -/
theorem warpedDepth_brioschi_eq_neg_rpp_div_r
    (r r' : ℝ → ℝ) (r'' ℓ : ℝ) (hr : 0 < r ℓ)
    (hdr_all : ∀ x : ℝ, HasDerivAt r (r' x) x) (hdr' : HasDerivAt r' r'' ℓ) :
    let K_val : ℝ :=
      diagonalBrioschiCurvature 1 ((r ℓ) ^ 2) 0 (2 * r ℓ * r' ℓ) (2 * ((r' ℓ) ^ 2 + r ℓ * r''))
    K_val = -(r'' / r ℓ) ∧
    (K_val < 0 ↔ 0 < r'') ∧
    (K_val = 0 ↔ r'' = 0) ∧
    (0 < K_val ↔ r'' < 0) ∧
    HasDerivAt (fun x => (2 * r x * r' x) / Real.sqrt (1 * (r x) ^ 2))
      (-2 * Real.sqrt (1 * (r ℓ) ^ 2) * K_val) ℓ := by
  intro K_val
  have hdr : HasDerivAt r (r' ℓ) ℓ := hdr_all ℓ
  have hr_ne : r ℓ ≠ 0 := hr.ne'
  have hK : K_val = -(r'' / r ℓ) := by
    dsimp only [K_val]
    unfold diagonalBrioschiCurvature
    field_simp [hr_ne]
    ring
  have hneg_iff : K_val < 0 ↔ 0 < r'' := by
    rw [hK, neg_lt_zero, div_pos_iff_of_pos_right hr]
  have hzero_iff : K_val = 0 ↔ r'' = 0 := by
    rw [hK, neg_eq_zero, div_eq_zero_iff]
    exact ⟨fun h => h.resolve_right hr_ne, fun h => Or.inl h⟩
  have hpos_iff : 0 < K_val ↔ r'' < 0 := by
    rw [hK, Left.neg_pos_iff, div_neg_iff]
    constructor
    · rintro (⟨_, hneg⟩ | ⟨hneg, _⟩)
      · linarith
      · exact hneg
    · intro hneg
      exact Or.inr ⟨hneg, hr⟩
  have hdE : HasDerivAt (fun _ : ℝ => (1 : ℝ)) 0 ℓ := hasDerivAt_const ℓ (1 : ℝ)
  have hdG : HasDerivAt (fun x => (r x) ^ 2) (2 * r ℓ * r' ℓ) ℓ := by
    have h := hdr.fun_pow 2
    convert h using 1
    ring
  have hdG' : HasDerivAt (fun x => 2 * r x * r' x) (2 * ((r' ℓ) ^ 2 + r ℓ * r'')) ℓ := by
    have h := (hdr.const_mul 2).mul hdr'
    convert h using 1
    ring
  have hliouv :=
    hasDerivAt_liouville_diagonal (E := fun _ => (1 : ℝ)) (G := fun x => (r x) ^ 2)
      (G_deriv := fun x => 2 * r x * r' x) (K := ℓ)
      one_pos (sq_pos_of_pos hr) hdE hdG hdG'
  exact ⟨hK, hneg_iff, hzero_iff, hpos_iff, hliouv⟩

/-- Canonical catenoid waist radius profile `r(ℓ) = r₀ * cosh((ℓ - ℓ₀) / r₀)` (intended for `r₀ > 0`). -/
noncomputable def catenoidRadius (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  r₀ * Real.cosh ((ℓ - ℓ₀) / r₀)

/-- First derivative of `catenoidRadius r₀ ℓ₀`: `r'(ℓ) = sinh((ℓ - ℓ₀) / r₀)`. -/
noncomputable def catenoidRadiusDeriv (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  Real.sinh ((ℓ - ℓ₀) / r₀)

/-- Second derivative of `catenoidRadius r₀ ℓ₀`: `r''(ℓ) = cosh((ℓ - ℓ₀) / r₀) / r₀`. -/
noncomputable def catenoidRadiusDeriv2 (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  Real.cosh ((ℓ - ℓ₀) / r₀) / r₀

/-- First fundamental form component `E(ℓ) = cosh²((ℓ - ℓ₀) / r₀) = 1 + r'(ℓ)²` of the catenoid. -/
noncomputable def catenoidMetricE (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 2

/-- First fundamental form component `G(ℓ) = r(ℓ)² = r₀² cosh²((ℓ - ℓ₀) / r₀)` of the catenoid. -/
noncomputable def catenoidMetricG (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  (catenoidRadius r₀ ℓ₀ ℓ) ^ 2

/-- Exact Gaussian curvature of the catenoid first fundamental form `(E, G)` via
`CoherenceLandscape.diagonalBrioschiCurvature` (exercising the non-constant-`E` `-E' G G'` term). -/
noncomputable def catenoidCurvature (r₀ ℓ₀ ℓ : ℝ) : ℝ :=
  let u := (ℓ - ℓ₀) / r₀
  diagonalBrioschiCurvature
    ((Real.cosh u) ^ 2)
    ((r₀ * Real.cosh u) ^ 2)
    (2 * Real.cosh u * Real.sinh u / r₀)
    (2 * r₀ * Real.cosh u * Real.sinh u)
    (2 * ((Real.sinh u) ^ 2 + (Real.cosh u) ^ 2))

lemma catenoidMetricE_eq_one_add_deriv_sq (r₀ ℓ₀ ℓ : ℝ) :
    catenoidMetricE r₀ ℓ₀ ℓ = 1 + (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ^ 2 := by
  unfold catenoidMetricE catenoidRadiusDeriv
  linarith [Real.cosh_sq_sub_sinh_sq ((ℓ - ℓ₀) / r₀)]

lemma catenoidMetricG_eq_radius_sq (r₀ ℓ₀ ℓ : ℝ) :
    catenoidMetricG r₀ ℓ₀ ℓ = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 := rfl

private lemma hasDerivAt_catenoidArg (r₀ ℓ₀ ℓ : ℝ) :
    HasDerivAt (fun x => (x - ℓ₀) / r₀) (1 / r₀) ℓ := by
  have h := ((hasDerivAt_id' ℓ).sub_const ℓ₀).div_const r₀
  simpa using h

private lemma hasDerivAt_catenoidRadius {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ ℓ : ℝ) :
    HasDerivAt (catenoidRadius r₀ ℓ₀) (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ℓ := by
  have hr₀_ne : r₀ ≠ 0 := hr₀.ne'
  have hdu := hasDerivAt_catenoidArg r₀ ℓ₀ ℓ
  have hd_cosh : HasDerivAt (fun x => Real.cosh ((x - ℓ₀) / r₀))
      (Real.sinh ((ℓ - ℓ₀) / r₀) / r₀) ℓ := by
    have h := (Real.hasDerivAt_cosh ((ℓ - ℓ₀) / r₀)).comp ℓ hdu
    convert h using 1
    ring
  change HasDerivAt (fun x => r₀ * Real.cosh ((x - ℓ₀) / r₀)) (Real.sinh ((ℓ - ℓ₀) / r₀)) ℓ
  have h := hd_cosh.const_mul r₀
  convert h using 1
  field_simp [hr₀_ne]

private lemma hasDerivAt_catenoidRadiusDeriv (r₀ ℓ₀ ℓ : ℝ) :
    HasDerivAt (catenoidRadiusDeriv r₀ ℓ₀) (catenoidRadiusDeriv2 r₀ ℓ₀ ℓ) ℓ := by
  have hdu := hasDerivAt_catenoidArg r₀ ℓ₀ ℓ
  have h := (Real.hasDerivAt_sinh ((ℓ - ℓ₀) / r₀)).comp ℓ hdu
  convert h using 1
  unfold catenoidRadiusDeriv2
  ring

/-- **Theorem 2b-contrast — Parametrisation Dependence (Arc-Length Depth `cosh` Profile Has Constant `K ≡ -1/r₀²`).**
Feeding `catenoidRadius r₀ ℓ₀` into the arc-length warped metric `ds² = dℓ² + r(ℓ)² dθ²` (Theorem 2a)
gives constant negative curvature `-(1 / r₀²)` everywhere (no waist peak), contrasting directly with
the embedded Euclidean height parametrisation `E = 1 + r'² = cosh²` in Theorem 2b. -/
theorem warped_cosh_profile_constant_curvature
    {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ ℓ : ℝ) :
    diagonalBrioschiCurvature 1 ((catenoidRadius r₀ ℓ₀ ℓ) ^ 2) 0
      (2 * catenoidRadius r₀ ℓ₀ ℓ * catenoidRadiusDeriv r₀ ℓ₀ ℓ)
      (2 * ((catenoidRadiusDeriv r₀ ℓ₀ ℓ) ^ 2 +
        catenoidRadius r₀ ℓ₀ ℓ * catenoidRadiusDeriv2 r₀ ℓ₀ ℓ)) = -(1 / r₀ ^ 2) := by
  have hcosh_pos : 0 < Real.cosh ((ℓ - ℓ₀) / r₀) := lt_of_lt_of_le one_pos (Real.one_le_cosh _)
  have hr_pos : 0 < catenoidRadius r₀ ℓ₀ ℓ := mul_pos hr₀ hcosh_pos
  have h2a := (warpedDepth_brioschi_eq_neg_rpp_div_r (catenoidRadius r₀ ℓ₀)
    (catenoidRadiusDeriv r₀ ℓ₀) (catenoidRadiusDeriv2 r₀ ℓ₀ ℓ) ℓ hr_pos
    (fun x => hasDerivAt_catenoidRadius hr₀ ℓ₀ x) (hasDerivAt_catenoidRadiusDeriv r₀ ℓ₀ ℓ)).1
  rw [h2a]
  unfold catenoidRadius catenoidRadiusDeriv2
  have hr₀_ne : r₀ ≠ 0 := hr₀.ne'
  have hc_ne : Real.cosh ((ℓ - ℓ₀) / r₀) ≠ 0 := hcosh_pos.ne'
  field_simp [hr₀_ne, hc_ne]

private lemma one_le_cosh_eq_iff (u : ℝ) : 1 ≤ Real.cosh u ∧ (Real.cosh u = 1 ↔ u = 0) := by
  have hge : 1 ≤ Real.cosh u := Real.one_le_cosh u
  refine ⟨hge, ?_⟩
  constructor
  · intro heq
    have hsh2 : Real.sinh u ^ 2 = 0 := by
      have hid := Real.cosh_sq_sub_sinh_sq u
      nlinarith
    have hsh0 : Real.sinh u = 0 := sq_eq_zero_iff.mp hsh2
    exact Real.sinh_eq_zero.mp hsh0
  · intro h0
    subst h0
    exact Real.cosh_zero

private lemma cosh_lt_cosh_of_abs_lt {u₁ u₂ : ℝ} (h : |u₁| < |u₂|) :
    Real.cosh u₁ < Real.cosh u₂ := by
  rw [← Real.cosh_abs u₁, ← Real.cosh_abs u₂]
  have hsm : StrictMonoOn Real.cosh (Set.Ici (0 : ℝ)) := by
    refine strictMonoOn_of_deriv_pos (convex_Ici 0) Real.continuous_cosh.continuousOn ?_
    intro x hx
    rw [interior_Ici] at hx
    rw [Real.deriv_cosh]
    exact Real.sinh_pos_iff.mpr hx
  exact hsm (abs_nonneg u₁) (abs_nonneg u₂) h

/-- **Theorem 2b — Complete Embedded-Catenoid Hourglass Curvature Theorem.**
For EVERY waist radius `r₀ > 0`, waist depth `ℓ₀ : ℝ`, and depth `ℓ : ℝ`:
1. Certified `HasDerivAt` chain for `r`, `r'` and Liouville anchor via `hasDerivAt_liouville_diagonal`;
2. Unique strict global minimum waist at `ℓ = ℓ₀`: `r₀ ≤ r(ℓ)` (eq iff `ℓ = ℓ₀`) and `r'(ℓ₀) = 0`;
3. First fundamental form & classical revolution minimal-surface ODE:
   `catenoidMetricE = 1 + r'²`, `catenoidMetricG = r²`, and `r(ℓ) r''(ℓ) - (1 + r'(ℓ)²) = 0`;
4. Exact negative Gaussian curvature:
   `catenoidCurvature r₀ ℓ₀ ℓ = -(1 / (r₀² cosh⁴((ℓ - ℓ₀)/r₀))) = -(r₀² / r(ℓ)⁴) < 0`;
5. Strict unique global maximum of `|K_cat(ℓ)|` at `ℓ = ℓ₀` (`1 / r₀²`), strictly decreasing
   as `|ℓ - ℓ₀|` increases toward both rims. -/
theorem catenoid_minimal_surface_exact_geometry
    {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ ℓ : ℝ) :
    HasDerivAt (catenoidRadius r₀ ℓ₀) (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ℓ ∧
    HasDerivAt (catenoidRadiusDeriv r₀ ℓ₀) (catenoidRadiusDeriv2 r₀ ℓ₀ ℓ) ℓ ∧
    (r₀ ≤ catenoidRadius r₀ ℓ₀ ℓ ∧ (catenoidRadius r₀ ℓ₀ ℓ = r₀ ↔ ℓ = ℓ₀)) ∧
    catenoidRadiusDeriv r₀ ℓ₀ ℓ₀ = 0 ∧
    (catenoidMetricE r₀ ℓ₀ ℓ = 1 + (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ^ 2 ∧
      catenoidRadius r₀ ℓ₀ ℓ * catenoidRadiusDeriv2 r₀ ℓ₀ ℓ -
        (1 + (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ^ 2) = 0) ∧
    catenoidCurvature r₀ ℓ₀ ℓ = -(1 / (r₀ ^ 2 * (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 4)) ∧
    catenoidCurvature r₀ ℓ₀ ℓ = -(r₀ ^ 2 / (catenoidRadius r₀ ℓ₀ ℓ) ^ 4) ∧
    catenoidCurvature r₀ ℓ₀ ℓ < 0 ∧
    (|catenoidCurvature r₀ ℓ₀ ℓ| ≤ 1 / r₀ ^ 2 ∧
      (|catenoidCurvature r₀ ℓ₀ ℓ| = 1 / r₀ ^ 2 ↔ ℓ = ℓ₀)) ∧
    (∀ ℓ₁ ℓ₂ : ℝ, |ℓ₁ - ℓ₀| < |ℓ₂ - ℓ₀| →
      |catenoidCurvature r₀ ℓ₀ ℓ₂| < |catenoidCurvature r₀ ℓ₀ ℓ₁|) ∧
    HasDerivAt
      (fun x => (2 * r₀ * Real.cosh ((x - ℓ₀) / r₀) * Real.sinh ((x - ℓ₀) / r₀)) /
        Real.sqrt (catenoidMetricE r₀ ℓ₀ x * catenoidMetricG r₀ ℓ₀ x))
      (-2 * Real.sqrt (catenoidMetricE r₀ ℓ₀ ℓ * catenoidMetricG r₀ ℓ₀ ℓ) *
        catenoidCurvature r₀ ℓ₀ ℓ) ℓ := by
  have hr₀_ne : r₀ ≠ 0 := hr₀.ne'
  set u : ℝ := (ℓ - ℓ₀) / r₀
  have hcosh_ge1 : 1 ≤ Real.cosh u := Real.one_le_cosh u
  have hcosh_pos : 0 < Real.cosh u := lt_of_lt_of_le one_pos hcosh_ge1
  have hcosh_ne : Real.cosh u ≠ 0 := hcosh_pos.ne'
  have hid : Real.cosh u ^ 2 - Real.sinh u ^ 2 = 1 := Real.cosh_sq_sub_sinh_sq u
  have hdu := hasDerivAt_catenoidArg r₀ ℓ₀ ℓ
  have hd_cosh : HasDerivAt (fun x => Real.cosh ((x - ℓ₀) / r₀)) (Real.sinh u / r₀) ℓ := by
    have h := (Real.hasDerivAt_cosh u).comp ℓ hdu
    convert h using 1
    ring
  have hd_sinh : HasDerivAt (fun x => Real.sinh ((x - ℓ₀) / r₀)) (Real.cosh u / r₀) ℓ := by
    have h := (Real.hasDerivAt_sinh u).comp ℓ hdu
    convert h using 1
    ring
  have hd_r : HasDerivAt (catenoidRadius r₀ ℓ₀) (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ℓ :=
    hasDerivAt_catenoidRadius hr₀ ℓ₀ ℓ
  have hd_r' : HasDerivAt (catenoidRadiusDeriv r₀ ℓ₀) (catenoidRadiusDeriv2 r₀ ℓ₀ ℓ) ℓ :=
    hasDerivAt_catenoidRadiusDeriv r₀ ℓ₀ ℓ
  have hmin : r₀ ≤ catenoidRadius r₀ ℓ₀ ℓ ∧ (catenoidRadius r₀ ℓ₀ ℓ = r₀ ↔ ℓ = ℓ₀) := by
    unfold catenoidRadius
    constructor
    · nlinarith
    · constructor
      · intro heq
        have hch1 : Real.cosh u = 1 := mul_left_cancel₀ hr₀_ne (heq.trans (mul_one r₀).symm)
        have hu0 : u = 0 := (one_le_cosh_eq_iff u).2.mp hch1
        have hsub0 : ℓ - ℓ₀ = 0 := (div_eq_zero_iff.mp hu0).resolve_right hr₀_ne
        linarith
      · intro hℓ
        subst hℓ
        simp
  have hderiv0 : catenoidRadiusDeriv r₀ ℓ₀ ℓ₀ = 0 := by
    unfold catenoidRadiusDeriv
    simp
  have hmin_ode :
      catenoidRadius r₀ ℓ₀ ℓ * catenoidRadiusDeriv2 r₀ ℓ₀ ℓ -
        (1 + (catenoidRadiusDeriv r₀ ℓ₀ ℓ) ^ 2) = 0 := by
    unfold catenoidRadius catenoidRadiusDeriv catenoidRadiusDeriv2
    have hcancel : r₀ * Real.cosh u * (Real.cosh u / r₀) = Real.cosh u ^ 2 := by
      field_simp [hr₀_ne]
    rw [hcancel]
    linarith [hid]
  have hK_cosh : ∀ x : ℝ,
      catenoidCurvature r₀ ℓ₀ x = -(1 / (r₀ ^ 2 * (Real.cosh ((x - ℓ₀) / r₀)) ^ 4)) := by
    intro x
    set ux := (x - ℓ₀) / r₀
    have hc_ne : Real.cosh ux ≠ 0 := (lt_of_lt_of_le one_pos (Real.one_le_cosh ux)).ne'
    have hsh2 : Real.sinh ux ^ 2 = Real.cosh ux ^ 2 - 1 := by
      linarith [Real.cosh_sq_sub_sinh_sq ux]
    change diagonalBrioschiCurvature
      ((Real.cosh ux) ^ 2)
      ((r₀ * Real.cosh ux) ^ 2)
      (2 * Real.cosh ux * Real.sinh ux / r₀)
      (2 * r₀ * Real.cosh ux * Real.sinh ux)
      (2 * ((Real.sinh ux) ^ 2 + (Real.cosh ux) ^ 2)) =
      -(1 / (r₀ ^ 2 * (Real.cosh ux) ^ 4))
    unfold diagonalBrioschiCurvature
    field_simp [hr₀_ne, hc_ne]
    nlinarith [hsh2]
  have hK_eq1 : catenoidCurvature r₀ ℓ₀ ℓ = -(1 / (r₀ ^ 2 * (Real.cosh u) ^ 4)) := hK_cosh ℓ
  have hK_eq2 : catenoidCurvature r₀ ℓ₀ ℓ = -(r₀ ^ 2 / (catenoidRadius r₀ ℓ₀ ℓ) ^ 4) := by
    rw [hK_eq1]
    change -(1 / (r₀ ^ 2 * (Real.cosh u) ^ 4)) = -(r₀ ^ 2 / (r₀ * Real.cosh u) ^ 4)
    field_simp [hr₀_ne, hcosh_ne]
  have hK_neg : catenoidCurvature r₀ ℓ₀ ℓ < 0 := by
    rw [hK_eq1]
    have hden : 0 < r₀ ^ 2 * (Real.cosh u) ^ 4 := by positivity
    exact neg_lt_zero.mpr (div_pos one_pos hden)
  have habs_val : ∀ x : ℝ,
      |catenoidCurvature r₀ ℓ₀ x| = 1 / (r₀ ^ 2 * (Real.cosh ((x - ℓ₀) / r₀)) ^ 4) := by
    intro x
    rw [hK_cosh x, abs_neg, abs_of_pos]
    exact div_pos one_pos (mul_pos (sq_pos_of_pos hr₀)
      (pow_pos (lt_of_lt_of_le one_pos (Real.one_le_cosh _)) 4))
  have hpeak : |catenoidCurvature r₀ ℓ₀ ℓ| ≤ 1 / r₀ ^ 2 ∧
      (|catenoidCurvature r₀ ℓ₀ ℓ| = 1 / r₀ ^ 2 ↔ ℓ = ℓ₀) := by
    rw [habs_val ℓ]
    have hch4_ge : (1 : ℝ) ≤ (Real.cosh u) ^ 4 := one_le_pow₀ hcosh_ge1
    have hden_ge : r₀ ^ 2 ≤ r₀ ^ 2 * (Real.cosh u) ^ 4 := by nlinarith [sq_pos_of_pos hr₀]
    have hle : 1 / (r₀ ^ 2 * (Real.cosh u) ^ 4) ≤ 1 / r₀ ^ 2 :=
      one_div_le_one_div_of_le (sq_pos_of_pos hr₀) hden_ge
    refine ⟨hle, ?_⟩
    constructor
    · intro heq
      have hden_eq : r₀ ^ 2 * (Real.cosh u) ^ 4 = r₀ ^ 2 := by
        have hinv := congrArg (fun t => t⁻¹) heq
        simpa [one_div] using hinv
      have hch4_eq : (Real.cosh u) ^ 4 = 1 :=
        mul_left_cancel₀ (sq_pos_of_pos hr₀).ne' (hden_eq.trans (mul_one _).symm)
      have hch1 : Real.cosh u = 1 := by
        nlinarith [hcosh_ge1, sq_nonneg (Real.cosh u - 1), sq_nonneg (Real.cosh u ^ 2 - 1)]
      have hu0 : u = 0 := (one_le_cosh_eq_iff u).2.mp hch1
      have hsub0 : ℓ - ℓ₀ = 0 := (div_eq_zero_iff.mp hu0).resolve_right hr₀_ne
      linarith
    · intro hℓ
      subst hℓ
      simp
  have hdecay : ∀ ℓ₁ ℓ₂ : ℝ, |ℓ₁ - ℓ₀| < |ℓ₂ - ℓ₀| →
      |catenoidCurvature r₀ ℓ₀ ℓ₂| < |catenoidCurvature r₀ ℓ₀ ℓ₁| := by
    intro ℓ₁ ℓ₂ hlt
    rw [habs_val ℓ₁, habs_val ℓ₂]
    have hu_lt : |(ℓ₁ - ℓ₀) / r₀| < |(ℓ₂ - ℓ₀) / r₀| := by
      rw [abs_div, abs_div, abs_of_pos hr₀]
      exact div_lt_div_of_pos_right hlt hr₀
    have hc_lt : Real.cosh ((ℓ₁ - ℓ₀) / r₀) < Real.cosh ((ℓ₂ - ℓ₀) / r₀) :=
      cosh_lt_cosh_of_abs_lt hu_lt
    have hc1_pos : 0 < Real.cosh ((ℓ₁ - ℓ₀) / r₀) := lt_of_lt_of_le one_pos (Real.one_le_cosh _)
    have hpow_lt : (Real.cosh ((ℓ₁ - ℓ₀) / r₀)) ^ 4 < (Real.cosh ((ℓ₂ - ℓ₀) / r₀)) ^ 4 :=
      pow_lt_pow_left₀ hc_lt hc1_pos.le (by norm_num)
    have hden_lt : r₀ ^ 2 * (Real.cosh ((ℓ₁ - ℓ₀) / r₀)) ^ 4 <
        r₀ ^ 2 * (Real.cosh ((ℓ₂ - ℓ₀) / r₀)) ^ 4 :=
      mul_lt_mul_of_pos_left hpow_lt (sq_pos_of_pos hr₀)
    have hden1_pos : 0 < r₀ ^ 2 * (Real.cosh ((ℓ₁ - ℓ₀) / r₀)) ^ 4 := by positivity
    exact one_div_lt_one_div_of_lt hden1_pos hden_lt
  have hdE : HasDerivAt (catenoidMetricE r₀ ℓ₀) (2 * Real.cosh u * Real.sinh u / r₀) ℓ := by
    unfold catenoidMetricE
    have h := hd_cosh.fun_pow 2
    convert h using 1
    ring
  have hdG : HasDerivAt (catenoidMetricG r₀ ℓ₀) (2 * r₀ * Real.cosh u * Real.sinh u) ℓ := by
    unfold catenoidMetricG
    have h := hd_r.fun_pow 2
    convert h using 1
    unfold catenoidRadius catenoidRadiusDeriv
    ring
  have hdG' :
      HasDerivAt (fun x => 2 * r₀ * Real.cosh ((x - ℓ₀) / r₀) * Real.sinh ((x - ℓ₀) / r₀))
        (2 * ((Real.sinh u) ^ 2 + (Real.cosh u) ^ 2)) ℓ := by
    have h := (hd_cosh.const_mul (2 * r₀)).mul hd_sinh
    convert h using 1
    field_simp [hr₀_ne]
    ring
  have hEpos : 0 < catenoidMetricE r₀ ℓ₀ ℓ := sq_pos_of_pos hcosh_pos
  have hGpos : 0 < catenoidMetricG r₀ ℓ₀ ℓ := sq_pos_of_pos (mul_pos hr₀ hcosh_pos)
  have hliouv := hasDerivAt_liouville_diagonal hEpos hGpos hdE hdG hdG'
  exact ⟨hd_r, hd_r', hmin, hderiv0, ⟨catenoidMetricE_eq_one_add_deriv_sq r₀ ℓ₀ ℓ, hmin_ode⟩,
    hK_eq1, hK_eq2, hK_neg, hpeak, hdecay, hliouv⟩

end CatenoidHourglassGeometry

/-! ## 3. Family 3 — Variational Bottleneck–Nematic Equilibrium, Ensemble Peak & Catenoid–Nematic Law -/

section VariationalNematicEquilibrium

/-- Effective-rank bottleneck free energy balancing attractive compression (`α * p`)
against nematic anti-collapse pressure (`γ / p`): `V(p) = α * p + γ / p`.
*(Domain: `p > 0`; division-by-zero junk value at `p = 0` gives `V(0) = 0`.)* -/
noncomputable def bottleneckFreeEnergy (α γ p : ℝ) : ℝ :=
  α * p + γ / p

/-- **Theorem 3a — Unique Strict Global Minimizer of the Bottleneck–Nematic Free Energy.**
For ANY `α > 0` and `γ > 0`, letting `p* := √(γ / α)`:
1. `0 < p*` and `bottleneckFreeEnergy α γ p* = 2 * √(α * γ)`;
2. Certified first derivative on all of `(0, ∞)`: `∀ p > 0, HasDerivAt V (α - γ / p²) p`,
   vanishing at `p*` (`HasDerivAt V 0 p*`), with second derivative
   `HasDerivAt (p ↦ α - γ / p²) (2 * γ / p*³) p*` strictly positive (`2 * γ / p*³ > 0`);
3. Strict global minimizer on `(0, ∞)`: `∀ p > 0, V(p*) ≤ V(p)` with equality iff `p = p*`. -/
theorem bottleneck_freeEnergy_unique_min
    {α γ : ℝ} (hα : 0 < α) (hγ : 0 < γ) :
    let p_star : ℝ := Real.sqrt (γ / α)
    0 < p_star ∧
    bottleneckFreeEnergy α γ p_star = 2 * Real.sqrt (α * γ) ∧
    (∀ p : ℝ, 0 < p → HasDerivAt (bottleneckFreeEnergy α γ) (α - γ / p ^ 2) p) ∧
    HasDerivAt (bottleneckFreeEnergy α γ) 0 p_star ∧
    HasDerivAt (fun p => α - γ / p ^ 2) (2 * γ / p_star ^ 3) p_star ∧
    0 < 2 * γ / p_star ^ 3 ∧
    (∀ p : ℝ, 0 < p →
      bottleneckFreeEnergy α γ p_star ≤ bottleneckFreeEnergy α γ p ∧
      (bottleneckFreeEnergy α γ p = bottleneckFreeEnergy α γ p_star ↔ p = p_star)) := by
  intro p_star
  have hp_pos : 0 < p_star := Real.sqrt_pos.mpr (div_pos hγ hα)
  have hp_ne : p_star ≠ 0 := hp_pos.ne'
  have hp_sq : p_star ^ 2 = γ / α := Real.sq_sqrt (div_pos hγ hα).le
  have hα_ne : α ≠ 0 := hα.ne'
  have hval : bottleneckFreeEnergy α γ p_star = 2 * Real.sqrt (α * γ) := by
    unfold bottleneckFreeEnergy
    have h1 : α * p_star = Real.sqrt (α * γ) := by
      have hsq : (α * p_star) ^ 2 = α * γ := by
        rw [mul_pow, hp_sq]
        field_simp [hα_ne]
      have hnn : 0 ≤ α * p_star := by positivity
      rw [← Real.sqrt_sq hnn, hsq]
    have h2 : γ / p_star = Real.sqrt (α * γ) := by
      have hsq : (γ / p_star) ^ 2 = α * γ := by
        rw [div_pow, hp_sq]
        field_simp [hα_ne, hγ.ne']
      have hnn : 0 ≤ γ / p_star := by positivity
      rw [← Real.sqrt_sq hnn, hsq]
    linarith
  have hd_all : ∀ p : ℝ, 0 < p → HasDerivAt (bottleneckFreeEnergy α γ) (α - γ / p ^ 2) p := by
    intro p hp
    unfold bottleneckFreeEnergy
    have ha : HasDerivAt (fun t => α * t) α p := by
      simpa using (hasDerivAt_id' p).const_mul α
    have hb : HasDerivAt (fun t => γ / t) (-(γ / p ^ 2)) p := by
      have h := (hasDerivAt_const p γ).div (hasDerivAt_id' p) hp.ne'
      convert h using 1
      ring
    have hsum := ha.add hb
    exact hsum.congr_deriv (by ring)
  have hd1 : HasDerivAt (bottleneckFreeEnergy α γ) 0 p_star := by
    have h := hd_all p_star hp_pos
    convert h using 1
    rw [hp_sq]
    field_simp [hα_ne]
    ring
  have hd2 : HasDerivAt (fun p => α - γ / p ^ 2) (2 * γ / p_star ^ 3) p_star := by
    have hpow : HasDerivAt (fun p : ℝ => p ^ 2) (2 * p_star) p_star := by
      simpa [pow_one] using hasDerivAt_pow 2 p_star
    have hdiv : HasDerivAt (fun p => γ / p ^ 2) (-(2 * γ / p_star ^ 3)) p_star := by
      have h := (hasDerivAt_const p_star γ).div hpow (pow_ne_zero 2 hp_ne)
      convert h using 1
      field_simp [hp_ne]
      ring
    have hsub := (hasDerivAt_const p_star α).sub hdiv
    convert hsub using 1
    ring
  have hcurv_pos : 0 < 2 * γ / p_star ^ 3 := by positivity
  have hglobal : ∀ p : ℝ, 0 < p →
      bottleneckFreeEnergy α γ p_star ≤ bottleneckFreeEnergy α γ p ∧
      (bottleneckFreeEnergy α γ p = bottleneckFreeEnergy α γ p_star ↔ p = p_star) := by
    intro p hp
    have hdiff : bottleneckFreeEnergy α γ p - bottleneckFreeEnergy α γ p_star =
        α * (p - p_star) ^ 2 / p := by
      unfold bottleneckFreeEnergy
      have hγ_eq : γ = α * p_star ^ 2 := by
        rw [hp_sq]
        field_simp [hα_ne]
      rw [hγ_eq]
      field_simp [hp.ne', hp_ne]
      ring
    have hnn : 0 ≤ α * (p - p_star) ^ 2 / p := by positivity
    refine ⟨by linarith, ?_⟩
    constructor
    · intro heq
      have h0 : α * (p - p_star) ^ 2 / p = 0 := by linarith
      have hnum0 : α * (p - p_star) ^ 2 = 0 := (div_eq_zero_iff.mp h0).resolve_right hp.ne'
      have hsq0 : (p - p_star) ^ 2 = 0 := (mul_eq_zero.mp hnum0).resolve_left hα_ne
      linarith [sq_eq_zero_iff.mp hsq0]
    · intro heq
      subst heq
      rfl
  exact ⟨hp_pos, hval, hd_all, hd1, hd2, hcurv_pos, hglobal⟩

/-- **Theorem 3b — Variational Anti-Collapse Tension & Monotone-Transform Waist-Peak Corollary.**
1. **Sufficiency, necessity & minimizer link (`γ*(ℓ) = α(ℓ) * p_floor²`):** For every `ℓ` and
   `γ > 0`, `Real.sqrt (γ / α ℓ) = p_floor ↔ γ = γ*(ℓ)`, `p_floor` is the unique global minimizer
   of `bottleneckFreeEnergy (α ℓ) (γ*(ℓ))` on `(0, ∞)`, and `γ*(ℓ)` attains its strict unique
   maximum at `ℓ₀` whenever `α(ℓ)` does.
2. **Monotone-transform corollary on an assumed scalar profile `p(ℓ)`:**
   `HasDerivAt (t ↦ 1 / (4 * t)) (-(1 / (4 * x²))) x` for all `x > 0`, so along any positive profile
   `p(ℓ)` attaining a strict minimum at `ℓ₀`, both `1 / (4 * p(ℓ))` and `1 / (4 * p(ℓ)²)` attain
   their strict unique maximum at `ℓ₀`. (See `nematic_crowding_peaks_at_waist_ensemble` for the
   ensemble-level statement.) -/
theorem equilibrium_nematic_tension_peaks_at_waist
    (α p : ℝ → ℝ) (ℓ₀ p_floor : ℝ) (hpf : 0 < p_floor)
    (hα_pos : ∀ ℓ, 0 < α ℓ)
    (hα_peak : ∀ ℓ, ℓ ≠ ℓ₀ → α ℓ < α ℓ₀)
    (hp_pos : ∀ ℓ, 0 < p ℓ)
    (hp_waist : ∀ ℓ, ℓ ≠ ℓ₀ → p ℓ₀ < p ℓ) :
    let γ_star : ℝ → ℝ := fun ℓ => α ℓ * p_floor ^ 2
    (∀ ℓ γ, 0 < γ → (Real.sqrt (γ / α ℓ) = p_floor ↔ γ = γ_star ℓ)) ∧
    (∀ ℓ q, 0 < q →
      bottleneckFreeEnergy (α ℓ) (γ_star ℓ) p_floor ≤ bottleneckFreeEnergy (α ℓ) (γ_star ℓ) q ∧
      (bottleneckFreeEnergy (α ℓ) (γ_star ℓ) q = bottleneckFreeEnergy (α ℓ) (γ_star ℓ) p_floor ↔
        q = p_floor)) ∧
    (∀ ℓ, ℓ ≠ ℓ₀ → γ_star ℓ < γ_star ℓ₀) ∧
    (∀ x : ℝ, 0 < x → HasDerivAt (fun t => 1 / (4 * t)) (-(1 / (4 * x ^ 2))) x) ∧
    (∀ ℓ, ℓ ≠ ℓ₀ → 1 / (4 * p ℓ) < 1 / (4 * p ℓ₀)) ∧
    (∀ ℓ, ℓ ≠ ℓ₀ → 1 / (4 * (p ℓ) ^ 2) < 1 / (4 * (p ℓ₀) ^ 2)) := by
  intro γ_star
  have hiff : ∀ ℓ γ, 0 < γ → (Real.sqrt (γ / α ℓ) = p_floor ↔ γ = γ_star ℓ) := by
    intro ℓ γ hγ
    dsimp only [γ_star]
    have hα_ne : α ℓ ≠ 0 := (hα_pos ℓ).ne'
    constructor
    · intro hsq
      have h1 : (Real.sqrt (γ / α ℓ)) ^ 2 = p_floor ^ 2 := by rw [hsq]
      rw [Real.sq_sqrt (div_pos hγ (hα_pos ℓ)).le] at h1
      have h2 := congrArg (fun t => α ℓ * t) h1
      field_simp [hα_ne] at h2 ⊢
      linarith
    · intro hγeq
      rw [hγeq]
      have hdiv : α ℓ * p_floor ^ 2 / α ℓ = p_floor ^ 2 := by field_simp [hα_ne]
      rw [hdiv, Real.sqrt_sq hpf.le]
  have hmin : ∀ ℓ q, 0 < q →
      bottleneckFreeEnergy (α ℓ) (γ_star ℓ) p_floor ≤ bottleneckFreeEnergy (α ℓ) (γ_star ℓ) q ∧
      (bottleneckFreeEnergy (α ℓ) (γ_star ℓ) q = bottleneckFreeEnergy (α ℓ) (γ_star ℓ) p_floor ↔
        q = p_floor) := by
    intro ℓ q hq
    have hγ_pos : 0 < γ_star ℓ := mul_pos (hα_pos ℓ) (sq_pos_of_pos hpf)
    have hpf_eq : Real.sqrt (γ_star ℓ / α ℓ) = p_floor := (hiff ℓ (γ_star ℓ) hγ_pos).mpr rfl
    have h3a := (bottleneck_freeEnergy_unique_min (hα_pos ℓ) hγ_pos).2.2.2.2.2.2 q hq
    rw [hpf_eq] at h3a
    exact h3a
  refine ⟨hiff, hmin, ?_, ?_, ?_, ?_⟩
  · intro ℓ hne
    dsimp only [γ_star]
    exact mul_lt_mul_of_pos_right (hα_peak ℓ hne) (sq_pos_of_pos hpf)
  · intro x hx
    have h4x : 4 * x ≠ 0 := by positivity
    have hd : HasDerivAt (fun t => 4 * t) 4 x := by
      simpa using (hasDerivAt_id' x).const_mul (4 : ℝ)
    have h := (hasDerivAt_const x (1 : ℝ)).div hd h4x
    convert h using 1
    field_simp [hx.ne']
    ring
  · intro ℓ hne
    exact one_div_lt_one_div_of_lt (by linarith [hp_pos ℓ₀]) (by linarith [hp_waist ℓ hne])
  · intro ℓ hne
    have hsq : (p ℓ₀) ^ 2 < (p ℓ) ^ 2 :=
      pow_lt_pow_left₀ (hp_waist ℓ hne) (hp_pos ℓ₀).le (by norm_num)
    have h4p0 : 0 < 4 * (p ℓ₀) ^ 2 := by
      have hp0 := hp_pos ℓ₀
      positivity
    exact one_div_lt_one_div_of_lt h4p0 (by linarith)

/-- **Theorem 3b-ensemble — Ensemble-Level Waist Peak of Nematic Crowding Energy.**
For any depth family `zf : ℝ → Fin N → Fin D → ℝ` (`0 < N`) of unit-sphere ensembles whose
participation ratio attains a strict unique global minimum at waist `ℓ₀`, the ensemble nematic
crowding energy `nematicCrowdingEnergy (zf ℓ)` attains its strict unique global maximum at `ℓ₀`. -/
theorem nematic_crowding_peaks_at_waist_ensemble
    {N D : ℕ} (hN : 0 < N) (zf : ℝ → Fin N → Fin D → ℝ)
    (hunit : ∀ ℓ i, normSq (zf ℓ i) = 1) (ℓ₀ : ℝ)
    (hwaist : ∀ ℓ, ℓ ≠ ℓ₀ → participationRatio (zf ℓ₀) < participationRatio (zf ℓ)) :
    ∀ ℓ, ℓ ≠ ℓ₀ → nematicCrowdingEnergy (zf ℓ) < nematicCrowdingEnergy (zf ℓ₀) := by
  intro ℓ hne
  exact (nematic_crowding_strictAnti_of_pr hN hN (zf ℓ) (zf ℓ₀) (hunit ℓ) (hunit ℓ₀)).2.mp
    (hwaist ℓ hne)

/-- **Theorem 3c — Four-Way Catenoid-Curvature ↔ Nematic-Pressure Identity & Exact Satisfiability Iff.**
1. **Exact satisfiability equivalence:** for any unit ensemble `z` and `r₀ > 0`,
   `(∃ ℓ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ)²) ↔ r₀² ≤ participationRatio z`
   (sufficiency witnessed explicitly by `ℓ = ℓ₀ + r₀ * Real.arsinh (√(PR(z)/r₀² - 1))`;
   necessity from `catenoidRadius r₀ ℓ₀ ℓ ≥ r₀`).
2. **Four-way algebraic identity:** whenever `participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ)²`,
     `|catenoidCurvature r₀ ℓ₀ ℓ| = r₀² / PR(z)² = r₀² * frobSq (nematicCov z)² = 4 * r₀² * (1 / (4 PR(z)²)) = 1 / (r₀² cosh⁴((ℓ - ℓ₀)/r₀))`. -/
theorem catenoid_curvature_eq_nematic_pressure_law
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1)
    {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ : ℝ) :
    ((∃ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2) ↔
      r₀ ^ 2 ≤ participationRatio z) ∧
    (∀ ℓ : ℝ, participationRatio z = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 →
      let press : ℝ := 1 / (4 * (participationRatio z) ^ 2)
      |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 / (participationRatio z) ^ 2 ∧
      |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 * (frobSq (nematicCov z)) ^ 2 ∧
      |catenoidCurvature r₀ ℓ₀ ℓ| = 4 * r₀ ^ 2 * press ∧
      |catenoidCurvature r₀ ℓ₀ ℓ| = 1 / (r₀ ^ 2 * (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 4)) := by
  obtain ⟨_, hpr_pos, _, hfrob_inv, _, _⟩ := participationRatio_unit_eq_inv_frobSq hN z hz
  constructor
  · constructor
    · rintro ⟨ℓ, hmatch⟩
      rw [hmatch]
      unfold catenoidRadius
      have hc : (1 : ℝ) ≤ Real.cosh ((ℓ - ℓ₀) / r₀) := Real.one_le_cosh _
      have hc2 : (1 : ℝ) ≤ (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 2 := one_le_pow₀ hc
      rw [mul_pow]
      nlinarith [sq_pos_of_pos hr₀]
    · intro hle
      set x : ℝ := Real.sqrt (participationRatio z / r₀ ^ 2 - 1)
      refine ⟨ℓ₀ + r₀ * Real.arsinh x, ?_⟩
      unfold catenoidRadius
      have harg : (ℓ₀ + r₀ * Real.arsinh x - ℓ₀) / r₀ = Real.arsinh x := by
        field_simp [hr₀.ne']
        ring
      rw [harg, Real.cosh_arsinh]
      have hratio : 1 ≤ participationRatio z / r₀ ^ 2 :=
        (one_le_div (sq_pos_of_pos hr₀)).mpr hle
      have hx_nonneg : 0 ≤ participationRatio z / r₀ ^ 2 - 1 := sub_nonneg.mpr hratio
      have hx2 : x ^ 2 = participationRatio z / r₀ ^ 2 - 1 := Real.sq_sqrt hx_nonneg
      have h1x : 1 + x ^ 2 = participationRatio z / r₀ ^ 2 := by linarith
      rw [h1x, mul_pow, Real.sq_sqrt (div_pos hpr_pos (sq_pos_of_pos hr₀)).le]
      field_simp [hr₀.ne']
  · intro ℓ hmatch press
    obtain ⟨_, _, _, _, _, hK1, hK2, hKneg, _, _, _⟩ :=
      catenoid_minimal_surface_exact_geometry hr₀ ℓ₀ ℓ
    have habs : |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 / (catenoidRadius r₀ ℓ₀ ℓ) ^ 4 := by
      rw [abs_of_neg hKneg, hK2, neg_neg]
    have habs_cosh : |catenoidCurvature r₀ ℓ₀ ℓ| =
        1 / (r₀ ^ 2 * (Real.cosh ((ℓ - ℓ₀) / r₀)) ^ 4) := by
      rw [abs_of_neg hKneg, hK1, neg_neg]
    have hpr4 : (participationRatio z) ^ 2 = (catenoidRadius r₀ ℓ₀ ℓ) ^ 4 := by
      rw [hmatch]
      ring
    have h1 : |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 / (participationRatio z) ^ 2 := by
      rw [habs, hpr4]
    have h2 : |catenoidCurvature r₀ ℓ₀ ℓ| = r₀ ^ 2 * (frobSq (nematicCov z)) ^ 2 := by
      rw [h1, hfrob_inv]
      field_simp [hpr_pos.ne']
    have h3 : |catenoidCurvature r₀ ℓ₀ ℓ| = 4 * r₀ ^ 2 * press := by
      rw [h1]
      dsimp only [press]
      field_simp [hpr_pos.ne']
    exact ⟨h1, h2, h3, habs_cosh⟩

/-- **Theorem 3c-nogo — Finite-Dimension Impossibility of an Unbounded Catenoid Match:**
For any fixed finite ambient dimension `D`, `0 < N`, `r₀ > 0`, and waist `ℓ₀`, NO unit-sphere
ensemble family `zf : ℝ → Fin N → Fin D → ℝ` can satisfy
`participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²` for all `ℓ : ℝ`, because
`participationRatio (zf ℓ) ≤ D` globally while `(catenoidRadius r₀ ℓ₀ ℓ)²` is unbounded.
Consequently, exact catenoid matching in finite dimension necessarily lives on a bounded depth
window `[ℓ₀ - a, ℓ₀ + a]` satisfying `r₀² cosh²(a / r₀) ≤ D` (`catenoid_nematic_profile_window`). -/
theorem catenoid_profile_family_unsatisfiable
    {N D : ℕ} (hN : 0 < N) (zf : ℝ → Fin N → Fin D → ℝ)
    (hunit : ∀ ℓ i, normSq (zf ℓ i) = 1)
    {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ : ℝ) :
    ¬ ∀ ℓ : ℝ, participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 := by
  intro hmatch
  let u : ℝ := 2 * ((D : ℝ) + 1) / r₀
  let ℓ : ℝ := ℓ₀ + r₀ * u
  have hle_D : participationRatio (zf ℓ) ≤ (D : ℝ) :=
    (participationRatio_unit_bounds_and_iff hN (zf ℓ) (hunit ℓ)).2.1
  have harg : (ℓ - ℓ₀) / r₀ = u := by
    dsimp only [ℓ]
    field_simp [hr₀.ne']
    ring
  have hcosh_gt : u / 2 < Real.cosh u := by
    rw [Real.cosh_eq]
    have hexp1 : u + 1 ≤ Real.exp u := Real.add_one_le_exp u
    have hexp2 : 0 < Real.exp (-u) := Real.exp_pos (-u)
    linarith
  have hrad_gt : (D : ℝ) + 1 < catenoidRadius r₀ ℓ₀ ℓ := by
    unfold catenoidRadius
    rw [harg]
    have hmul : r₀ * (u / 2) < r₀ * Real.cosh u := mul_lt_mul_of_pos_left hcosh_gt hr₀
    have hru : r₀ * (u / 2) = (D : ℝ) + 1 := by
      dsimp only [u]
      field_simp [hr₀.ne']
    linarith
  have hD_nonneg : (0 : ℝ) ≤ (D : ℝ) := Nat.cast_nonneg D
  have hrad_sq_gt : (D : ℝ) < (catenoidRadius r₀ ℓ₀ ℓ) ^ 2 := by
    nlinarith [hrad_gt, hD_nonneg]
  have heq := hmatch ℓ
  linarith

/-- **Theorem 3c-window — Finite-Window Catenoid–Nematic Profile Peak Theorem:**
If a depth family `zf : ℝ → Fin N → Fin D → ℝ` (`0 < N`) of unit-sphere ensembles satisfies the
squared-radius modelling identification `participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)²`
on a closed depth window `ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a)` (`0 ≤ a`), then:
1. the two-sided finite-width feasibility bounds `1 ≤ r₀²` (waist floor) and
   `r₀² * cosh²(a / r₀) ≤ D` (rim capacity) both hold;
2. for every `ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a)` with `ℓ ≠ ℓ₀`, BOTH `frobSq (nematicCov (zf ℓ))` and
   `|catenoidCurvature r₀ ℓ₀ ℓ|` are strictly smaller than their values at the waist `ℓ₀`.
(Non-vacuously witnessed on `D = N = 2, r₀ = 1, a = Real.arsinh 1` in `catenoid_window_nonvacuity_witness`.) -/
theorem catenoid_nematic_profile_window
    {N D : ℕ} (hN : 0 < N) (zf : ℝ → Fin N → Fin D → ℝ)
    (hunit : ∀ ℓ i, normSq (zf ℓ i) = 1)
    {r₀ : ℝ} (hr₀ : 0 < r₀) (ℓ₀ a : ℝ) (ha : 0 ≤ a)
    (hmatch : ∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      participationRatio (zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ) ^ 2) :
    (1 : ℝ) ≤ r₀ ^ 2 ∧
    r₀ ^ 2 * (Real.cosh (a / r₀)) ^ 2 ≤ (D : ℝ) ∧
    (∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a), ℓ ≠ ℓ₀ →
      frobSq (nematicCov (zf ℓ)) < frobSq (nematicCov (zf ℓ₀)) ∧
      |catenoidCurvature r₀ ℓ₀ ℓ| < |catenoidCurvature r₀ ℓ₀ ℓ₀|) := by
  have hmem_rim : ℓ₀ + a ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a) := ⟨by linarith, le_rfl⟩
  have hmem_waist : ℓ₀ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a) := ⟨by linarith, by linarith⟩
  have h1_le_r0 : (1 : ℝ) ≤ r₀ ^ 2 := by
    have hge1 := (participationRatio_unit_bounds_and_iff hN (zf ℓ₀) (hunit ℓ₀)).1
    have h0 := hmatch ℓ₀ hmem_waist
    unfold catenoidRadius at h0
    simp only [sub_self, zero_div, Real.cosh_zero, mul_one] at h0
    linarith
  have hrim_le_D : r₀ ^ 2 * (Real.cosh (a / r₀)) ^ 2 ≤ (D : ℝ) := by
    have hle := (participationRatio_unit_bounds_and_iff hN (zf (ℓ₀ + a)) (hunit (ℓ₀ + a))).2.1
    have h0 := hmatch (ℓ₀ + a) hmem_rim
    unfold catenoidRadius at h0
    have hsub : ℓ₀ + a - ℓ₀ = a := by ring
    rw [hsub, mul_pow] at h0
    linarith
  refine ⟨h1_le_r0, hrim_le_D, fun ℓ hmem hne => ?_⟩
  obtain ⟨_, _, _, _, _, _, _, _, _, hdecay, _⟩ :=
    catenoid_minimal_surface_exact_geometry hr₀ ℓ₀ ℓ
  have hKlt : |catenoidCurvature r₀ ℓ₀ ℓ| < |catenoidCurvature r₀ ℓ₀ ℓ₀| :=
    hdecay ℓ₀ ℓ (by simpa [sub_self] using abs_pos.mpr (sub_ne_zero.mpr hne))
  have hfl := (catenoid_curvature_eq_nematic_pressure_law hN (zf ℓ) (hunit ℓ) hr₀ ℓ₀).2 ℓ (hmatch ℓ hmem)
  have hf0 := (catenoid_curvature_eq_nematic_pressure_law hN (zf ℓ₀) (hunit ℓ₀) hr₀ ℓ₀).2 ℓ₀ (hmatch ℓ₀ hmem_waist)
  have hf_sq_lt : (frobSq (nematicCov (zf ℓ))) ^ 2 < (frobSq (nematicCov (zf ℓ₀))) ^ 2 := by
    have hr2_pos : 0 < r₀ ^ 2 := sq_pos_of_pos hr₀
    have hmul : r₀ ^ 2 * (frobSq (nematicCov (zf ℓ))) ^ 2 <
        r₀ ^ 2 * (frobSq (nematicCov (zf ℓ₀))) ^ 2 := by
      rw [← hfl.2.1, ← hf0.2.1]
      exact hKlt
    exact lt_of_mul_lt_mul_left hmul hr2_pos.le
  have hf_lt : frobSq (nematicCov (zf ℓ)) < frobSq (nematicCov (zf ℓ₀)) := by
    have hnn1 : 0 ≤ frobSq (nematicCov (zf ℓ)) := frobSq_nonneg _
    have hnn2 : 0 ≤ frobSq (nematicCov (zf ℓ₀)) := frobSq_nonneg _
    nlinarith
  exact ⟨hf_lt, hKlt⟩

/-- **Theorem 3c-witness — Explicit Continuous Non-Vacuity Witness for Windowed Catenoid Matching & Global Ensemble Waist Peak:**
For EVERY waist depth `ℓ₀ : ℝ`, constructs an explicit `D = N = 2` unit-sphere ensemble family
`zf : ℝ → Fin 2 → Fin 2 → ℝ` (`z₀ = (1, 0)`, `z₁(ℓ) = (√u(ℓ), √(1 - u(ℓ)))` with
`u(ℓ) = max 0 (min 1 (2 / cosh²(ℓ - ℓ₀) - 1))`) satisfying simultaneously:
1. **Exact windowed catenoid match (`r₀ = 1`, `a = Real.arsinh 1`, `r₀² cosh²(a/r₀) = 2 = D`):**
   `∀ ℓ ∈ [ℓ₀ - arsinh 1, ℓ₀ + arsinh 1], participationRatio (zf ℓ) = (catenoidRadius 1 ℓ₀ ℓ)²`,
   instantiating `catenoid_nematic_profile_window` non-vacuously with saturated capacity `2 = D`;
2. **Global strict waist minimum of `PR` and strict waist peak of `E_nem` on all of `ℝ`:**
   `∀ ℓ ≠ ℓ₀, participationRatio (zf ℓ₀) < participationRatio (zf ℓ)` and
   `nematicCrowdingEnergy (zf ℓ) < nematicCrowdingEnergy (zf ℓ₀)`,
   instantiating `nematic_crowding_peaks_at_waist_ensemble` non-vacuously. -/
theorem catenoid_window_nonvacuity_witness (ℓ₀ : ℝ) :
    ∃ (zf : ℝ → Fin 2 → Fin 2 → ℝ),
      let a : ℝ := Real.arsinh 1;
      0 < a ∧
      (1 : ℝ) ^ 2 * (Real.cosh (a / 1)) ^ 2 = 2 ∧
      (∀ ℓ i, normSq (zf ℓ i) = 1) ∧
      (∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
        participationRatio (zf ℓ) = (catenoidRadius 1 ℓ₀ ℓ) ^ 2) ∧
      (∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a), ℓ ≠ ℓ₀ →
        frobSq (nematicCov (zf ℓ)) < frobSq (nematicCov (zf ℓ₀)) ∧
        |catenoidCurvature 1 ℓ₀ ℓ| < |catenoidCurvature 1 ℓ₀ ℓ₀|) ∧
      (∀ ℓ : ℝ, ℓ ≠ ℓ₀ → participationRatio (zf ℓ₀) < participationRatio (zf ℓ)) ∧
      (∀ ℓ : ℝ, ℓ ≠ ℓ₀ → nematicCrowdingEnergy (zf ℓ) < nematicCrowdingEnergy (zf ℓ₀)) := by
  let a : ℝ := Real.arsinh 1
  have ha_pos : 0 < a := by
    by_contra hle
    have hle' : a ≤ 0 := not_lt.mp hle
    have hs : Real.sinh a ≤ Real.sinh 0 := Real.sinh_le_sinh.mpr hle'
    rw [Real.sinh_arsinh, Real.sinh_zero] at hs
    linarith
  have hcosh_a : Real.cosh a = Real.sqrt 2 := by
    dsimp only [a]
    rw [Real.cosh_arsinh]
    norm_num
  have hcosh_a_sq : (Real.cosh a) ^ 2 = 2 := by
    rw [hcosh_a, Real.sq_sqrt (by norm_num)]
  have hcap : (1 : ℝ) ^ 2 * (Real.cosh (a / 1)) ^ 2 = 2 := by
    simp [hcosh_a_sq]
  let u : ℝ → ℝ := fun ℓ => max 0 (min 1 (2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 - 1))
  have hu_ge0 : ∀ ℓ, 0 ≤ u ℓ := fun ℓ => le_max_left _ _
  have hu_le1 : ∀ ℓ, u ℓ ≤ 1 := fun ℓ => max_le (by norm_num) (min_le_left _ _)
  let zf : ℝ → Fin 2 → Fin 2 → ℝ :=
    fun ℓ => ![ ![1, 0], ![Real.sqrt (u ℓ), Real.sqrt (1 - u ℓ)] ]
  have hunit : ∀ ℓ i, normSq (zf ℓ i) = 1 := by
    intro ℓ i
    fin_cases i
    · simp [zf, normSq, dot]
    · simp only [zf, normSq, dot, Fin.sum_univ_two]
      change Real.sqrt (u ℓ) * Real.sqrt (u ℓ) + Real.sqrt (1 - u ℓ) * Real.sqrt (1 - u ℓ) = 1
      rw [Real.mul_self_sqrt (hu_ge0 ℓ), Real.mul_self_sqrt (sub_nonneg.mpr (hu_le1 ℓ))]
      ring
  have hfrob_u : ∀ ℓ, frobSq (nematicCov (zf ℓ)) = (1 + u ℓ) / 2 := by
    intro ℓ
    rw [frobSq_nematicCov_eq_avg_dot_sq (by norm_num : 0 < 2) (zf ℓ)]
    have hd00 : dot (zf ℓ 0) (zf ℓ 0) = 1 := hunit ℓ 0
    have hd11 : dot (zf ℓ 1) (zf ℓ 1) = 1 := hunit ℓ 1
    have hd01 : dot (zf ℓ 0) (zf ℓ 1) = Real.sqrt (u ℓ) := by
      simp [zf, dot, Fin.sum_univ_two]
    have hd10 : dot (zf ℓ 1) (zf ℓ 0) = Real.sqrt (u ℓ) := by
      simp [zf, dot, Fin.sum_univ_two]
    rw [Fin.sum_univ_two, Fin.sum_univ_two, Fin.sum_univ_two, hd00, hd01, hd10, hd11,
      Real.sq_sqrt (hu_ge0 ℓ)]
    norm_num
    ring
  have hpr_u : ∀ ℓ, participationRatio (zf ℓ) = 2 / (1 + u ℓ) := by
    intro ℓ
    have hinv := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 2) (zf ℓ) (hunit ℓ)).2.2.1
    rw [hinv, hfrob_u ℓ]
    have hpos : 0 < 1 + u ℓ := by linarith [hu_ge0 ℓ]
    field_simp [hpos.ne']
  have hmatch : ∀ ℓ ∈ Set.Icc (ℓ₀ - a) (ℓ₀ + a),
      participationRatio (zf ℓ) = (catenoidRadius 1 ℓ₀ ℓ) ^ 2 := by
    intro ℓ hmem
    have habs_le : |ℓ - ℓ₀| ≤ |a| := by
      rw [abs_of_pos ha_pos, abs_le]
      exact ⟨by linarith [hmem.1], by linarith [hmem.2]⟩
    have hc_le : Real.cosh (ℓ - ℓ₀) ≤ Real.cosh a := by
      rcases lt_or_eq_of_le habs_le with hlt | heq
      · exact (cosh_lt_cosh_of_abs_lt hlt).le
      · rw [← Real.cosh_abs (ℓ - ℓ₀), ← Real.cosh_abs a, heq]
    have hc_ge1 : (1 : ℝ) ≤ Real.cosh (ℓ - ℓ₀) := Real.one_le_cosh _
    have hc2_ge1 : (1 : ℝ) ≤ (Real.cosh (ℓ - ℓ₀)) ^ 2 := one_le_pow₀ hc_ge1
    have hc2_le2 : (Real.cosh (ℓ - ℓ₀)) ^ 2 ≤ 2 := by
      have hsq := pow_le_pow_left₀ (by linarith) hc_le 2
      linarith [hcosh_a_sq]
    have hc2_pos : 0 < (Real.cosh (ℓ - ℓ₀)) ^ 2 := by linarith
    have hraw_ge0 : 0 ≤ 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 - 1 := by
      have h1 : (1 : ℝ) ≤ 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 := (one_le_div hc2_pos).mpr hc2_le2
      linarith
    have hraw_le1 : 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 - 1 ≤ 1 := by
      have h2 : 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 ≤ 2 := by
        rw [div_le_iff₀ hc2_pos]
        linarith
      linarith
    have hu_eq : u ℓ = 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 - 1 := by
      dsimp only [u]
      rw [min_eq_right hraw_le1, max_eq_right hraw_ge0]
    rw [hpr_u ℓ, hu_eq]
    unfold catenoidRadius
    simp only [div_one, one_mul]
    field_simp [hc2_pos.ne']
    ring
  have hwin := (catenoid_nematic_profile_window (by norm_num : 0 < 2) zf hunit
    one_pos ℓ₀ a ha_pos.le hmatch).2.2
  have hu_waist : u ℓ₀ = 1 := by
    dsimp only [u]
    simp only [sub_self, Real.cosh_zero, one_pow, div_one]
    norm_num
  have hu_lt1 : ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → u ℓ < 1 := by
    intro ℓ hne
    have hsub_ne : ℓ - ℓ₀ ≠ 0 := sub_ne_zero.mpr hne
    have hc_gt1 : 1 < Real.cosh (ℓ - ℓ₀) :=
      lt_of_le_of_ne (Real.one_le_cosh _) (Ne.symm (mt (one_le_cosh_eq_iff _).2.mp hsub_ne))
    have hc2_gt1 : 1 < (Real.cosh (ℓ - ℓ₀)) ^ 2 := by nlinarith
    have hc2_pos : 0 < (Real.cosh (ℓ - ℓ₀)) ^ 2 := by linarith
    have hdiv_lt2 : 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 < 2 := by
      rw [div_lt_iff₀ hc2_pos]
      linarith
    have hraw_lt1 : 2 / (Real.cosh (ℓ - ℓ₀)) ^ 2 - 1 < 1 := by linarith
    dsimp only [u]
    exact max_lt (by norm_num) (lt_of_le_of_lt (min_le_right _ _) hraw_lt1)
  have hpr_waist_lt : ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → participationRatio (zf ℓ₀) < participationRatio (zf ℓ) := by
    intro ℓ hne
    rw [hpr_u ℓ₀, hpr_u ℓ, hu_waist]
    have hpos : 0 < 1 + u ℓ := by linarith [hu_ge0 ℓ]
    have hlt : 1 + u ℓ < 1 + 1 := by linarith [hu_lt1 ℓ hne]
    exact div_lt_div_of_pos_left (by norm_num) hpos hlt
  have hE_peak : ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → nematicCrowdingEnergy (zf ℓ) < nematicCrowdingEnergy (zf ℓ₀) :=
    nematic_crowding_peaks_at_waist_ensemble (by norm_num : 0 < 2) zf hunit ℓ₀ hpr_waist_lt
  exact ⟨zf, ha_pos, hcap, hunit, hmatch, hwin, hpr_waist_lt, hE_peak⟩

end VariationalNematicEquilibrium

/-! ## 4. Family 4 — Non-Vacuity Witness & Curvature-Matched CLR–Catenoid Bridge -/

section WitnessAndSpineBridge

/-- **Concrete Non-Vacuity Witness (ℝ⁴ Rim / 2D Coordinate-Subspace Ensemble / Rank-1 Collapse + `r₀ = √2` Matched Catenoid + Warped 2a Instance):**
Simultaneously exhibits in `ℝ⁴`:
1. Wide isotropic rim (`N = 8` antipodal basis): `PR = 4`, `E_nem = 1/16`, `F_nem = 0`;
2. Isotropic ensemble on a 2-dimensional coordinate subspace (`N = 4` antipodal basis in `ℝ⁴`):
   `PR = 2 < 4`, `E_nem = 1/8 > 1/16`, `F_nem = 0`, matching the `r₀ = √2, ℓ₀ = 5` catenoid
   exactly at the waist: `PR(z_waist) = (catenoidRadius (√2) 5 5)² = 2`,
   `|K_cat(√2, 5, 5)| = 1/2 = (√2)² (1/2)²`, and `|K_cat(√2, 5, ℓ)| < 1/2` for all `ℓ ≠ 5`;
3. Collinear rank-1 collapse (`N = 2` antipodal on `e₀`): `PR = 1`, `E_nem = 1/4`, `F_nem = 0`;
4. Arc-length warped contrast (Theorem 2a / 2b-contrast at `r₀ = √2, ℓ₀ = 5`): constant curvature `-(1/2)` at every `ℓ`. -/
theorem hourglass_nonvacuity_witness :
    (∃ z_rim : Fin 8 → Fin 4 → ℝ,
      (∀ i, normSq (z_rim i) = 1) ∧
      participationRatio z_rim = 4 ∧
      nematicCrowdingEnergy z_rim = 1 / 16 ∧
      ∀ i, nematicTangentialForce z_rim i = 0) ∧
    (∃ z_waist : Fin 4 → Fin 4 → ℝ,
      (∀ i, normSq (z_waist i) = 1) ∧
      participationRatio z_waist = 2 ∧
      nematicCrowdingEnergy z_waist = 1 / 8 ∧
      (∀ i, nematicTangentialForce z_waist i = 0) ∧
      participationRatio z_waist = (catenoidRadius (Real.sqrt 2) 5 5) ^ 2 ∧
      catenoidCurvature (Real.sqrt 2) 5 5 = -(1 / 2) ∧
      |catenoidCurvature (Real.sqrt 2) 5 5| =
        (Real.sqrt 2) ^ 2 * (frobSq (nematicCov z_waist)) ^ 2 ∧
      ∀ ℓ : ℝ, ℓ ≠ 5 → |catenoidCurvature (Real.sqrt 2) 5 ℓ| < 1 / 2) ∧
    (∃ z_col : Fin 2 → Fin 4 → ℝ,
      (∀ i, normSq (z_col i) = 1) ∧
      participationRatio z_col = 1 ∧
      nematicCrowdingEnergy z_col = 1 / 4 ∧
      ∀ i, nematicTangentialForce z_col i = 0) ∧
    (∀ ℓ : ℝ,
      diagonalBrioschiCurvature 1 ((catenoidRadius (Real.sqrt 2) 5 ℓ) ^ 2) 0
        (2 * catenoidRadius (Real.sqrt 2) 5 ℓ * catenoidRadiusDeriv (Real.sqrt 2) 5 ℓ)
        (2 * ((catenoidRadiusDeriv (Real.sqrt 2) 5 ℓ) ^ 2 +
          catenoidRadius (Real.sqrt 2) 5 ℓ * catenoidRadiusDeriv2 (Real.sqrt 2) 5 ℓ)) = -(1 / 2)) := by
  -- 1. Wide rim (`D = 4`, `N = 8`)
  obtain ⟨z_rim, hrim_unit, _, hrim_cov, hrim_frob, _⟩ :=
    antipodal_basis_isotropic_equilibrium_witness (D := 4) (by norm_num)
  have hrim_pr : participationRatio z_rim = 4 := by
    have h := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 8) z_rim hrim_unit).2.2.1
    rw [h, hrim_frob]
    norm_num
  have hrim_E : nematicCrowdingEnergy z_rim = 1 / 16 := by
    unfold nematicCrowdingEnergy
    rw [hrim_frob]
    norm_num
  have hrim_F : ∀ i : Fin 8, nematicTangentialForce z_rim i = 0 :=
    nematic_force_zero_of_isotropic_or_collinear (by norm_num : 0 < 8) z_rim hrim_unit
      (Or.inl hrim_cov)
  -- 2. Isotropic ensemble on a 2D coordinate subspace in `ℝ⁴`, matched to `r₀ = √2` catenoid at `ℓ₀ = 5`
  obtain ⟨c_w, hcw_unit, _, hcw_cov, _, _⟩ :=
    antipodal_basis_isotropic_equilibrium_witness (D := 2) (by norm_num)
  let Q : Matrix (Fin 4) (Fin 2) ℝ := fun d j => if d.val = j.val then 1 else 0
  have hQ : Qᵀ * Q = 1 := by
    ext a b
    fin_cases a <;> fin_cases b <;> simp [Q, Matrix.mul_apply, Fin.sum_univ_four]
  let z_waist : Fin 4 → Fin 4 → ℝ := fun i => Q.mulVec (c_w i)
  have hw_unit : ∀ i : Fin 4, normSq (z_waist i) = 1 := by
    intro i
    unfold normSq
    rw [orthonormalFrame_preserves_dot Q hQ]
    exact hcw_unit i
  have hsub := subspace_confined_pr_le_rank (by norm_num : 0 < 4) Q hQ z_waist c_w hw_unit (fun _ => rfl)
  have hw_pr : participationRatio z_waist = 2 := by
    have htop := hsub.2.2.2.2.2.2.2.1.mpr (by simpa using hcw_cov)
    norm_num at htop
    exact htop
  have hw_E : nematicCrowdingEnergy z_waist = 1 / 8 := by
    have hE := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 4) z_waist hw_unit).2.2.2.2.1
    rw [hE, hw_pr]
    norm_num
  have hw_F : ∀ i : Fin 4, nematicTangentialForce z_waist i = 0 := by
    intro i
    have hstat := (nematic_tangential_force_identity_and_stationarity z_waist i (hw_unit i)).2.2.2.2.1
    refine hstat.mpr ⟨1 / (2 : ℝ), ?_⟩
    rw [hsub.2.2.1, hcw_cov]
    ext d
    fin_cases d <;> simp [z_waist, Q, Matrix.mulVec, dotProduct, Matrix.mul_apply,
      Matrix.transpose_apply, Fin.sum_univ_two, Fin.sum_univ_four]
  have hsq2_pos : 0 < Real.sqrt 2 := Real.sqrt_pos.mpr (by norm_num)
  have hsq2_sq : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
  have hw_match : participationRatio z_waist = (catenoidRadius (Real.sqrt 2) 5 5) ^ 2 := by
    unfold catenoidRadius
    rw [hw_pr]
    simp [hsq2_sq]
  obtain ⟨_, _, _, _, _, hK1, _, _, _, hdecay, _⟩ :=
    catenoid_minimal_surface_exact_geometry hsq2_pos 5 5
  have hw_K5 : catenoidCurvature (Real.sqrt 2) 5 5 = -(1 / 2) := by
    rw [hK1]
    simp [hsq2_sq]
  have hw_fourway :
      |catenoidCurvature (Real.sqrt 2) 5 5| =
        (Real.sqrt 2) ^ 2 * (frobSq (nematicCov z_waist)) ^ 2 :=
    ((catenoid_curvature_eq_nematic_pressure_law (by norm_num : 0 < 4) z_waist hw_unit hsq2_pos 5).2
      5 hw_match).2.1
  have hw_lt5 : ∀ ℓ : ℝ, ℓ ≠ 5 → |catenoidCurvature (Real.sqrt 2) 5 ℓ| < 1 / 2 := by
    intro ℓ hne
    have hlt := hdecay 5 ℓ (by simpa [sub_self] using abs_pos.mpr (sub_ne_zero.mpr hne))
    have h5abs : |catenoidCurvature (Real.sqrt 2) 5 5| = 1 / 2 := by
      rw [hw_K5]; norm_num
    linarith
  -- 3. Collinear rank-1 collapse (`N = 2`, `±e₀` in `ℝ⁴`)
  let e0 : Fin 4 → ℝ := fun k => if k = 0 then 1 else 0
  let z_col : Fin 2 → Fin 4 → ℝ := fun i => if i = 0 then e0 else -e0
  have hcol_unit : ∀ i : Fin 2, normSq (z_col i) = 1 := by
    intro i; fin_cases i <;> simp [z_col, e0, normSq, dot]
  have hcol_all : ∀ a b : Fin 2, (dot (z_col a) (z_col b)) ^ 2 = 1 := by
    intro a b; fin_cases a <;> fin_cases b <;> simp [z_col, e0, dot]
  have hcol_pr : participationRatio z_col = 1 :=
    ((participationRatio_unit_bounds_and_iff (by norm_num : 0 < 2) z_col hcol_unit).2.2.2).mpr hcol_all
  have hcol_E : nematicCrowdingEnergy z_col = 1 / 4 := by
    have hE := (participationRatio_unit_eq_inv_frobSq (by norm_num : 0 < 2) z_col hcol_unit).2.2.2.2.1
    rw [hE, hcol_pr]; norm_num
  have hcol_F : ∀ i : Fin 2, nematicTangentialForce z_col i = 0 :=
    nematic_force_zero_of_isotropic_or_collinear (by norm_num : 0 < 2) z_col hcol_unit
      (Or.inr hcol_all)
  -- 4. Arc-length warped contrast at `r₀ = √2`
  have hwarp : ∀ ℓ : ℝ,
      diagonalBrioschiCurvature 1 ((catenoidRadius (Real.sqrt 2) 5 ℓ) ^ 2) 0
        (2 * catenoidRadius (Real.sqrt 2) 5 ℓ * catenoidRadiusDeriv (Real.sqrt 2) 5 ℓ)
        (2 * ((catenoidRadiusDeriv (Real.sqrt 2) 5 ℓ) ^ 2 +
          catenoidRadius (Real.sqrt 2) 5 ℓ * catenoidRadiusDeriv2 (Real.sqrt 2) 5 ℓ)) = -(1 / 2) := by
    intro ℓ
    rw [warped_cosh_profile_constant_curvature hsq2_pos 5 ℓ, hsq2_sq]
  exact ⟨⟨z_rim, hrim_unit, hrim_pr, hrim_E, hrim_F⟩,
         ⟨z_waist, hw_unit, hw_pr, hw_E, hw_F, hw_match, hw_K5, hw_fourway, hw_lt5⟩,
         ⟨z_col, hcol_unit, hcol_pr, hcol_E, hcol_F⟩,
         hwarp⟩

/-- **Universal Negative-Curvature Catenoid Waist-Match Lemma:**
For ANY negative target curvature `c < 0` and waist coordinate `ℓ₀ : ℝ`, choosing
`r₀ := 1 / √(-c) > 0` produces a catenoid whose waist Gaussian curvature equals `c` identically
(`catenoidCurvature r₀ ℓ₀ ℓ₀ = c`) with strict decay `|catenoidCurvature r₀ ℓ₀ ℓ| < |c|` for
every `ℓ ≠ ℓ₀`. -/
lemma catenoid_waist_match_of_neg {c : ℝ} (hc : c < 0) (ℓ₀ : ℝ) :
    let r₀ : ℝ := 1 / Real.sqrt (-c);
    0 < r₀ ∧
    catenoidCurvature r₀ ℓ₀ ℓ₀ = c ∧
    ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → |catenoidCurvature r₀ ℓ₀ ℓ| < |c| := by
  intro r₀
  have hneg_pos : 0 < -c := neg_pos.mpr hc
  have hr₀_pos : 0 < r₀ := div_pos one_pos (Real.sqrt_pos.mpr hneg_pos)
  have hr₀_sq : r₀ ^ 2 = 1 / (-c) := by
    dsimp only [r₀]
    rw [div_pow, one_pow, Real.sq_sqrt hneg_pos.le]
  obtain ⟨_, _, _, _, _, hK0, _, _, _, hdecay, _⟩ :=
    catenoid_minimal_surface_exact_geometry hr₀_pos ℓ₀ ℓ₀
  have hmatch_K : catenoidCurvature r₀ ℓ₀ ℓ₀ = c := by
    rw [hK0]
    simp only [sub_self, zero_div, Real.cosh_zero, one_pow, mul_one]
    rw [hr₀_sq]
    have hne : -c ≠ 0 := hneg_pos.ne'
    field_simp [hne]
  have hstrict : ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → |catenoidCurvature r₀ ℓ₀ ℓ| < |c| := by
    intro ℓ hne
    rw [← hmatch_K]
    exact hdecay ℓ₀ ℓ (by simpa [sub_self] using abs_pos.mpr (sub_ne_zero.mpr hne))
  exact ⟨hr₀_pos, hmatch_K, hstrict⟩

/-- **Curvature-Matched Spine-Rooted CLR–Catenoid Construction (`root := .rooted` on `CLR.clrDrift`):**
For ANY supercritical CLR parameters (`η ≠ 0`, `r > 0`, `4 < r * c`) and waist depth `ℓ₀ : ℝ`,
there exists a unique positive CLR equilibrium `K* > 0` (`clrDrift η r c K* = 0`), at which the
universal `∀ K > 0` negative-curvature theorem gives `vonMisesGaussianCurvature K* < 0`. Applying
`catenoid_waist_match_of_neg` at `c := vonMisesGaussianCurvature K*` constructs a catenoid with
waist radius `r₀ := 1 / √(-vonMisesGaussianCurvature K*) > 0` whose waist Gaussian curvature
matches the equilibrium Fisher–Rao curvature identically and strictly dominates all off-waist depths.
*(Honest scope: `r₀` is an explicit curvature-matching construction via `catenoid_waist_match_of_neg`;
`K_vM(K) < 0` holds universally for all `K > 0`, while the CLR spine contributes the unique positive
root `K*`.)* -/
theorem unified_hourglass_clr_curvature_bridge
    {η r c : ℝ} (hη : η ≠ 0) (hr : 0 < r) (hsup : 4 < r * c) (ℓ₀ : ℝ) :
    ∃! Kstar : ℝ, 0 < Kstar ∧ clrDrift η r c Kstar = 0 ∧
      (let r₀ : ℝ := 1 / Real.sqrt (-vonMisesGaussianCurvature Kstar);
       0 < r₀ ∧
       catenoidCurvature r₀ ℓ₀ ℓ₀ = vonMisesGaussianCurvature Kstar ∧
       ∀ ℓ : ℝ, ℓ ≠ ℓ₀ → |catenoidCurvature r₀ ℓ₀ ℓ| < |vonMisesGaussianCurvature Kstar|) := by
  have hc : 0 < c := by nlinarith
  obtain ⟨Kstar, ⟨hKpos, hfp⟩, huniq⟩ := (clrDrift_fixedPoint_iff_supercritical hη hr hc).2 hsup
  have hKvm_neg : vonMisesGaussianCurvature Kstar < 0 := vonMisesGaussianCurvature_neg Kstar hKpos
  obtain ⟨hr₀_pos, hmatch_K, hstrict⟩ := catenoid_waist_match_of_neg hKvm_neg ℓ₀
  refine ⟨Kstar, ⟨hKpos, hfp, hr₀_pos, hmatch_K, hstrict⟩, ?_⟩
  rintro K' ⟨hK'pos, hfp', _⟩
  exact huniq K' ⟨hK'pos, hfp'⟩

end WitnessAndSpineBridge

/-! ## Registered Foundation Nodes (All 19 Headline Theorems, 1-to-1 Parity) -/

section RegisteredNodes

def node_participationRatio_unit_eq_inv_frobSq : NodeMeta :=
  { decl := ``participationRatio_unit_eq_inv_frobSq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIT-SPHERE PARTICIPATION RATIO = 1 / ‖C_z‖_F²: exact identity linking PR(z), nematic crowding energy E_nem = 1/(4 PR), and ZeroNNFrontier.uniformityEnergy 0 1 z",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12); bridges ZeroNNFrontierTheorems" }

def node_participationRatio_unit_bounds_and_iff : NodeMeta :=
  { decl := ``participationRatio_unit_bounds_and_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SHARP [1, D] PARTICIPATION RATIO BOUNDS & EQUALITY IFFS: PR(z) = D iff C_z = (1/D)I (isotropy) and PR(z) = 1 iff ∀ i j, ⟨z_i, z_j⟩² = 1 (rank-1 collinear collapse)",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_nematic_crowding_strictAnti_of_pr : NodeMeta :=
  { decl := ``nematic_crowding_strictAnti_of_pr,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NEMATIC CROWDING STRICT ANTI-MONOTONICITY: pinching PR(z₂) < PR(z₁) strictly raises E_nem by (PR₁ - PR₂)/(4 PR₁ PR₂) > 0",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_subspace_confined_pr_le_rank : NodeMeta :=
  { decl := ``subspace_confined_pr_le_rank,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SUBSPACE BOTTLENECK CAP: unit states in a k-dim orthonormal frame Q satisfy PR(z) ≤ k and ‖C_z‖_F² ≥ 1/k, with both equalities iff isotropic on ℝ^k",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_participationRatio_ortho_invariant : NodeMeta :=
  { decl := ``participationRatio_ortho_invariant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "O(D) GAUGE INVARIANCE OF PARTICIPATION RATIO: every orthogonal R ∈ O(D) preserves normSq, conjugates C_z ↦ R C_z Rᵀ, and leaves E_nem(z) and PR(z) invariant",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_nematic_tangential_force_identity_and_stationarity : NodeMeta :=
  { decl := ``nematic_tangential_force_identity_and_stationarity,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "SPHERICAL NEMATIC TANGENTIAL FORCE IDENTITY, DESCENT & STATIONARITY: ‖F_nem‖² = ‖C z_i‖² - ⟨z_i, C z_i⟩², ⟨F_nem, C z_i⟩ = -‖F_nem‖², directional derivative -(1/N)‖F_nem‖² on E_nem, and zero iff eigenvector",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_nematic_force_zero_of_isotropic_or_collinear : NodeMeta :=
  { decl := ``nematic_force_zero_of_isotropic_or_collinear,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "GENERAL NEMATIC FORCE STATIONARITY: both isotropic equilibria (C = (1/D)I) and rank-1 collinear collapse (∀ a b, ⟨z_a, z_b⟩² = 1) have vanishing tangential nematic force at every site",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_warpedDepth_brioschi_eq_neg_rpp_div_r : NodeMeta :=
  { decl := ``warpedDepth_brioschi_eq_neg_rpp_div_r,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "WARPED DEPTH-PROFILE BRIOSCHI LAW: globally differentiable r(ℓ) > 0 under ds² = dℓ² + r(ℓ)² dθ² has K_Gauss(ℓ) = -r''(ℓ)/r(ℓ) (Liouville-anchored), with convex neck ↔ K < 0, cylinder ↔ K = 0, concave bulge ↔ K > 0",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12); bridges CoherenceLandscapeCurvature" }

def node_warped_cosh_profile_constant_curvature : NodeMeta :=
  { decl := ``warped_cosh_profile_constant_curvature,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "PARAMETRISATION CONTRAST (ARC-LENGTH COSH PROFILE): under arc-length depth ds² = dℓ² + r(ℓ)² dθ², r(ℓ) = r₀ cosh((ℓ-ℓ₀)/r₀) has constant Gaussian curvature K ≡ -1/r₀² (no waist peak)",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_catenoid_minimal_surface_exact_geometry : NodeMeta :=
  { decl := ``catenoid_minimal_surface_exact_geometry,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EMBEDDED CATENOID HOURGLASS CURVATURE THEOREM: r(ℓ) = r₀ cosh((ℓ-ℓ₀)/r₀) with E = 1+r'² = cosh², G = r² satisfies r r'' - (1+r'²) = 0, has unique waist r₀ at ℓ₀, Liouville-anchored K_cat(ℓ) = -r₀²/r(ℓ)⁴ < 0, and strict peak |K| = 1/r₀² at ℓ₀",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12); exercises non-constant-E Brioschi term" }

def node_bottleneck_freeEnergy_unique_min : NodeMeta :=
  { decl := ``bottleneck_freeEnergy_unique_min,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "BOTTLENECK–NEMATIC FREE ENERGY UNIQUE MINIMIZER: V(p) = α p + γ/p (α,γ > 0) has certified V'(p) = α - γ/p² on (0,∞), unique strict global minimizer p* = √(γ/α) with V'(p*) = 0, V''(p*) = 2γ/p*³ > 0, and V(p*) = 2√(αγ)",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_equilibrium_nematic_tension_peaks_at_waist : NodeMeta :=
  { decl := ``equilibrium_nematic_tension_peaks_at_waist,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ANTI-COLLAPSE DUAL TENSION & MONOTONE WAIST-PEAK COROLLARY: √(γ/α(ℓ)) = p_floor ↔ γ = α(ℓ) p_floor² (minimizing V at p_floor and peaking with α), and along any scalar waist profile p(ℓ) both 1/(4p) and 1/(4p²) peak strictly at ℓ₀",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_nematic_crowding_peaks_at_waist_ensemble : NodeMeta :=
  { decl := ``nematic_crowding_peaks_at_waist_ensemble,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "ENSEMBLE-LEVEL WAIST PEAK OF NEMATIC CROWDING: for any depth family of unit ensembles whose PR attains a strict global minimum at ℓ₀, nematicCrowdingEnergy attains its strict global maximum at ℓ₀",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_catenoid_curvature_eq_nematic_pressure_law : NodeMeta :=
  { decl := ``catenoid_curvature_eq_nematic_pressure_law,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CATENOID-CURVATURE ↔ NEMATIC-PRESSURE IDENTITY & EXACT SATISFIABILITY IFF: (∃ ℓ, PR(z) = r(ℓ)²) ↔ r₀² ≤ PR(z), and under that squared-radius identification |K_cat(ℓ)| = r₀²/PR(z)² = r₀² ‖C_z‖_F⁴ = 4 r₀² (1/(4 PR(z)²))",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_catenoid_profile_family_unsatisfiable : NodeMeta :=
  { decl := ``catenoid_profile_family_unsatisfiable,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FINITE-DIMENSION NO-GO FOR UNBOUNDED CATENOID MATCH: no fixed-width unit ensemble family zf : ℝ → Fin N → Fin D → ℝ can satisfy PR(zf ℓ) = (catenoidRadius r₀ ℓ₀ ℓ)² for all ℓ : ℝ",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_catenoid_nematic_profile_window : NodeMeta :=
  { decl := ``catenoid_nematic_profile_window,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "FINITE-WINDOW CATENOID–NEMATIC PROFILE THEOREM: if zf(ℓ) satisfies PR(zf(ℓ)) = r(ℓ)² on [ℓ₀-a, ℓ₀+a] (0 ≤ a), then 1 ≤ r₀² and r₀² cosh²(a/r₀) ≤ D and both ‖C_{zf(ℓ)}‖_F² and |K_cat(ℓ)| peak strictly at ℓ₀ on the window",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_catenoid_window_nonvacuity_witness : NodeMeta :=
  { decl := ``catenoid_window_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "CONTINUOUS WINDOWED CATENOID & GLOBAL WAIST-PEAK WITNESS (D=N=2, r₀=1, a=arsinh 1): explicit unit-sphere family simultaneously witnessing catenoid_nematic_profile_window (saturated r₀² cosh²a = 2 = D) and nematic_crowding_peaks_at_waist_ensemble globally on ℝ",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_hourglass_nonvacuity_witness : NodeMeta :=
  { decl := ``hourglass_nonvacuity_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "HOURGLASS NON-VACUITY WITNESS (ℝ⁴ + r₀=√2 MATCHED CATENOID + WARPED 2a): isotropic rim (PR=4, E=1/16, F=0), 2D coordinate-subspace ensemble (PR=2, E=1/8, F=0, matched to r₀=√2 catenoid with |K|=1/2), rank-1 collapse (PR=1, E=1/4, F=0), and constant-K=-1/2 warped contrast",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12)" }

def node_unified_hourglass_clr_curvature_bridge : NodeMeta :=
  { decl := ``unified_hourglass_clr_curvature_bridge,
    rung := 0, kind := .proven, root := .rooted,
    imports := [],
    title := "CURVATURE-MATCHED SPINE-ROOTED CLR–CATENOID CONSTRUCTION: for η ≠ 0, r > 0, 4 < r·c, unique supercritical CLR root K* > 0 matches catenoid waist radius r₀ = 1/√(-K_vM(K*)) via catenoid_waist_match_of_neg with strict off-waist decay",
    paper := "Coherence Lattice Hourglass & Nematic Waist Geometry (Module 12); rooted on Foundation.Rung0.clrDrift" }

end RegisteredNodes

end Foundation.Rung0.HourglassWaist

#print axioms Foundation.Rung0.HourglassWaist.frobSq_nematicCov_eq_avg_dot_sq
#print axioms Foundation.Rung0.HourglassWaist.orthonormalFrame_preserves_dot
#print axioms Foundation.Rung0.HourglassWaist.participationRatio_unit_eq_inv_frobSq
#print axioms Foundation.Rung0.HourglassWaist.participationRatio_unit_bounds_and_iff
#print axioms Foundation.Rung0.HourglassWaist.nematic_crowding_strictAnti_of_pr
#print axioms Foundation.Rung0.HourglassWaist.subspace_confined_pr_le_rank
#print axioms Foundation.Rung0.HourglassWaist.participationRatio_ortho_invariant
#print axioms Foundation.Rung0.HourglassWaist.nematic_tangential_force_identity_and_stationarity
#print axioms Foundation.Rung0.HourglassWaist.nematic_force_zero_of_isotropic_or_collinear
#print axioms Foundation.Rung0.HourglassWaist.warpedDepth_brioschi_eq_neg_rpp_div_r
#print axioms Foundation.Rung0.HourglassWaist.warped_cosh_profile_constant_curvature
#print axioms Foundation.Rung0.HourglassWaist.catenoid_minimal_surface_exact_geometry
#print axioms Foundation.Rung0.HourglassWaist.bottleneck_freeEnergy_unique_min
#print axioms Foundation.Rung0.HourglassWaist.equilibrium_nematic_tension_peaks_at_waist
#print axioms Foundation.Rung0.HourglassWaist.nematic_crowding_peaks_at_waist_ensemble
#print axioms Foundation.Rung0.HourglassWaist.catenoid_curvature_eq_nematic_pressure_law
#print axioms Foundation.Rung0.HourglassWaist.catenoid_profile_family_unsatisfiable
#print axioms Foundation.Rung0.HourglassWaist.catenoid_nematic_profile_window
#print axioms Foundation.Rung0.HourglassWaist.catenoid_window_nonvacuity_witness
#print axioms Foundation.Rung0.HourglassWaist.hourglass_nonvacuity_witness
#print axioms Foundation.Rung0.HourglassWaist.catenoid_waist_match_of_neg
#print axioms Foundation.Rung0.HourglassWaist.unified_hourglass_clr_curvature_bridge
