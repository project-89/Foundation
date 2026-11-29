/-
Rung 0 (substrate) — SPECTRAL LOHE–NYSTRÖM DUALITY, FIEDLER PHASE TRANSITION,
SCHATTEN-p GENERALIZATION, FULL-RANK CURES (VON NEUMANN HEAT KERNEL, BURG RESOLVENT),
AND DIRECTED BIPARTITE JORDAN–WIELANDT PRODUCT-SPHERE GEOMETRY.

This module formalizes five interconnected Rung-0 theorem families bridging Nematic Lohe
energies and vector fields, InfoNCE second-order spherical uniformity, Diffusion Nyström
positive-spectral embeddings, Graph Laplacian eigenmodes and the Fiedler value, Schatten-`p`
power-law generalization plus two exact full-rank cures for the γ rank-saturation ceiling,
and directed bipartite product-sphere duality — directly connected to Foundation's main spine
(`SpineSU2`, `BridgeLohe`, `CouplingLaplacianPlatonic`, `UniversalCouplingManifold`, `Fiedler`,
`FiedlerEdgeIntegrity`, `ZeroNNFrontierTheorems`).

WHAT IS PROVEN (38 registered headline theorems; kernel-checked; standard axioms only):
1. **Family 1 — Exact Gram–Covariance–Participation-Ratio Duality, Square Completion, & Spine Bridges (10 nodes; 8 `.mathematics`, 2 `.rooted`):**
   - `gramMatrix_posSemidef`, `gram_frobSq_eq_sq_card_mul_nematicCov_frobSq`,
     `participationRatio_gram_eq_nematicCov`: exact `tr(G) = N tr(C)`, `‖G‖_F² = N² ‖C‖_F²`,
     and `PR(G) = PR(nematicCov z)` duality.
   - `unit_sphere_participationRatio_bounds`: on unit-sphere ensembles (`∀ i, normSq (z i) = 1`),
     `PR(G) = 1 / ‖C‖_F² = N² / ‖G‖_F²`, `1 ≤ PR(G) ≤ min(D, N)`, attaining `1` iff nematic
     collinear (`∀ i j, z_i = ±z_j`), `D` iff isotropic (`C = (1/D) I`), and `N` iff mutually
     orthogonal.
   - `matrixNematicLoheEnergy_complete_square` & `nematicLoheEnergy_complete_square`:
     exact square completion `E_NL(K, γ; G) = (γ / (4 N)) ‖G - (N / γ) K‖_F² - (N / (4 γ)) ‖K‖_F²`.
   - `nematicLoheEnergy_eq_dirichlet_and_infonce`: exact bridge to `couplingDirichletEnergy`,
     `couplingDegreeSum`, and `ZeroNNFrontier.infonce_second_order_eq_mean_plus_nematic` (both
     general explicit `meanVec` residual and centered `meanVec = 0` specialization).
   - `nematicLohe_sitewise_directional_deriv`: exact `HasDerivAt` sitewise directional derivative.
   - **Spine-Rooted Bridges (`root := .rooted`):**
     - `nematicLoheEnergy_su2Energy_bridge`: connects quaternion Nematic Lohe energy directly to
       `SpineSU2.su2Energy K (ofQuat q hq 1) / 4 + (γ N / 4) ‖nematicCov (quatCoords ∘ q)‖_F²`.
     - `nematicLohe_quat_descent_eq_loheRHS_sub_nematic`: proves ambient `HasGradientAt`, existence
       and uniqueness of the constrained spherical gradient `IsConstrainedGradientFor` on `S³ ⊂ ℍ`,
       decomposition of `-t` into `coupledLoheDescentField` minus projected nematic repulsion, and
       `Quaternion.toMatrixℂ (2 • (-t))` correspondence to `SpineSU2.su2Flow` + `loheRHS` inside
       the tangent space `T_{U_{i₀}} SU(2) ⊂ M₂(ℂ)`.
2. **Family 2 — Spectral Water-Filling Global Optimality, Exact Lohe ≡ Positive-Spectral Diffusion Nyström (`t = 1/2`), Fiedler Phase Transition (`γ_crit = μ_F`), & Rank-Saturation Ceiling (9 nodes; `.mathematics`):**
   - `spectral_waterfilling_threshold_exists_unique` & `spectral_waterfilling_global_minimizer`:
     unique threshold `τ` (satisfying `τ < max λ`) for every `γ > 0`, and exact matrix gap identity
     (nonnegative on PSD matrices) certifying `waterfillGram hK γ τ` as the UNIQUE global minimizer
     of `matrixNematicLoheEnergy K γ` over the trace-`N` PSD spectrahedron `{G | G.PosSemidef ∧ G.trace = N}`.
   - `nematicLohe_eq_diffusionNystrom_half_at_trace_gamma`: at `γ_Nys = ∑ max(λ_m, 0) > 0`, `τ = 0`
     and the unique Nematic Lohe minimizer is identically `(N / γ_Nys) • diffusionNystromHalfGram hK`,
     factoring as `Φ Φᵀ` (`t = 1/2` positive-spectral Nyström features).
   - `exists_antitone_eigenvalue_perm`, `waterfilling_mode_activation_iff`, &
     `nematicLohe_rank_saturation_ceiling`: unconditional descending sorting, sharp mode-activation
     threshold `0 < max (λ_{π k} - τ) 0 ↔ γ_crit(k) < γ` (and `0 < waterfillSpectrum hK γ τ (π k) ↔ γ_crit(k) < γ`),
     and dimension-independent hard cap `PR(G*(γ)) ≤ k` whenever `γ ≤ γ_crit(k)`.
   - `regular_graph_fiedler_spectrum_characterization`,
     `fiedler_bifurcation_threshold_and_rank1_collapse`, &
     `fiedler_centered_subspace_breaks_collapse`: on any connected `d`-regular graph with
     `IsSimpleFiedlerEigenpair w μ_F v_F`, proves `γ_crit(2) = μ_F`, rank-1 consensus collapse
     (`waterfillGram = 1 ⊗ 1, PR = 1`, unique minimizer by Theorem 2.2) for `0 < γ ≤ μ_F`, strict
     Fiedler symmetry breaking (`PR > 1`) for `γ > μ_F`, and elimination of the `γ ≤ μ_F` Fiedler
     activation barrier on the zero-mean subspace via `Fiedler.fiedlerCentered`.
3. **Family 3 — Schatten-`p` Power-Law Generalization & Two Full-Rank Cures for the γ Rank-Saturation Wall (8 nodes; `.mathematics`):**
   - Schatten-`p` Generalization (`schatten_waterfilling_threshold_exists_unique`,
     `schatten_p_lohe_global_minimizer`, `schatten_p_lohe_eq_diffusionNystrom_t`): Bregman global
     optimality for Schatten-`p` (`p > 1`), recovering general-`t` positive-spectral power-law
     Nyström spectra `σ*_m ∝ (λ_m^+)^(2 t)` at `p = 1 + 1/(2 t)` for all `t > 0` (retaining the
     hard ReLU threshold `σ*_m = 0` when `λ_m ≤ τ`).
   - Full-Rank Cure 1 — Von Neumann Entropic Lohe (`entropicLohe_eq_graphHeatKernel_full_rank`,
     `entropicLohe_heatKernel_matrix_posDef_and_no_collapse`): KL-divergence global optimality of
     the Graph Heat Kernel `σ*_m(β) ∝ exp(β λ_m) ∝ exp(-β μ_m)` with strict full-rank `PosDef`
     and `1 < PR` for every `β > 0` (`2 ≤ N`).
   - Full-Rank Cure 2 — Burg Log-Det Lohe (`burg_resolvent_threshold_exists_unique`,
     `burgLogDetLohe_eq_laplacianResolvent_full_rank`, `burg_logDet_sitewise_directional_deriv`):
     unique shift `τ > max λ`, Burg-divergence global optimality of the Graph Laplacian Resolvent
     `σ*_m(α) = α / (τ - λ_m) > 0`, exact matrix identity `(τ I - K) G_res = α I` (`PosDef`, `1 < PR`),
     and elementary Jacobi-formula `HasDerivAt` of both `-(α / 2) log det(nematicCov)` (downhill
     force `+(α / N) C⁻¹ z_{i₀}`, matching Theorem 3.7's `α I` normalization at `D = N`) and
     `-(α N / 2) log det(nematicCov)` (downhill force `+α C⁻¹ z_{i₀}`, matching `(α N) I`),
     together with the `D = N` determinant bridge `det(gramMatrix z) = N^N det(nematicCov z)`.
4. **Family 4 — Directed Bipartite Duality: Jordan–Wielandt Dilation & Product Sphere (6 nodes; `.mathematics`):**
   - `jordanWielandt_isHermitian`, `jordanWielandt_eigenpair_iff_svd`,
     `jordanWielandt_sq_eq_blockDiag`, `jordanWielandt_loheHamiltonian_eq_two_directed_coupling`:
     symmetric traceless dilation `H(M) = [[0, M], [Mᵀ, 0]]`, exact SVD eigenpair equivalence and
     `±σ` mirror spectrum, block-diagonal square `M Mᵀ ⊕ Mᵀ M`, and exact `2 ×` directed Lohe coupling.
   - `bipartite_productSphere_norm_and_inner` & `bipartite_productSphere_frobSq_identity`:
     exact `S^{D-1} × S^{D-1} ⊂ S^{2D-1}` unit product-sphere concatenation, Gram averaging
     `G(e) = (1/2) G(zL) + (1/2) G(zR)`, exact Frobenius convexity drop `-(1/4) ‖G(zL) - G(zR)‖_F²`,
     and unit-sphere harmonic-mean Participation-Ratio lower bound
     `2 / (1 / PR(G(zL)) + 1 / PR(G(zR))) ≤ PR(G(e))` (strict whenever `G(zL) ≠ G(zR)`).
5. **Family 5 — Concrete Finite-Matrix Non-Vacuity Witnesses (5 nodes; `.mathematics`):**
   - `witness_K2_simpleFiedler_and_connected`, `witness_K2_waterfilling_phase_transition`,
     `witness_K2_cures_strict_full_rank`, `witness_directed_shift_jordanWielandt_and_productSphere`,
     & `witness_C4_alternating_higher_modes` (`N = 4` alternating 4-cycle `C₄(2, 1)` exercising
     higher modes `1 < m.val` in Theorem 2.7 and the `k = 2` rank-saturation ceiling in Theorem 2.6).

HARD BOUNDARY (do not round up):
- Family 2 solves the exact **trace-`N` PSD spectrahedron** relaxation `{G | G.PosSemidef ∧ G.trace = N}`,
  NOT the stricter unit-diagonal elliptope `{G | G.PosSemidef ∧ ∀ i, G i i = 1}`.
  (Informal remarks, not formalized here: the trace-`N` PSD spectrahedron corresponds to `G = Z Zᵀ`
  with `∑ ‖z_i‖² = N` in ambient dimension `D ≥ rank(G*)`, and the unit-diagonal elliptope coincides
  with the spectrahedron optimum on vertex-transitive graphs and whenever `G*` has constant diagonal `1`
  — e.g. rank-1 consensus `1 ⊗ 1` or `!![1, 1/2; 1/2, 1]` on `K₂` — but can differ on non-vertex-transitive graphs.)
- `diffusionNystromHalfGram`, `diffusionNystromTrace`, and `diffusionNystromHalfFeatures` formalize
  the positive-spectral-part (`t = 1/2`) Gram matrix and feature factors of a symmetric kernel `K`.
  No Markov row-normalization or out-of-sample Nyström extension map is formalized in this module
  (out-of-sample Nyström operator Lipschitz stability is proved separately in `ZeroNNFrontier.nystrom_operator_lipschitz`).
- Schatten-`p` regularization (`p > 1`, Theorems 3.1–3.3) generalizes the `p = 2` (`t = 1/2`)
  positive-spectral Nyström correspondence to arbitrary diffusion time `t > 0`, but it is NOT a
  full-rank cure: it retains the hard ReLU threshold (`σ*_m = 0` whenever `λ_m ≤ τ`; e.g., on `K₂`
  with spectrum `(1, -1)`, the `τ = 0` Theorem 3.3 optimum is `(2, 0)` for every `t > 0`). Only
  the Von Neumann Entropic (Theorems 3.4–3.5) and Burg Log-Det (Theorems 3.6–3.7) regularizers
  eliminate rank collapse (`∀ m, 0 < σ*_m` and `PosDef`).
- Family 3's Schatten-`p`, Von Neumann Entropic, and Burg Log-Det optimality theorems are proved
  on the spectral simplex `{σ | σ ≥ 0 (resp. σ > 0) ∧ ∑ σ_m = N}` (co-diagonalizable with `K`),
  accompanied by explicit matrix-level `PosDef`, trace-`N`, `1 < PR`, and `(τ I - K) G_res = α I`
  certificates for `heatKernelGram` and `resolventGram`; matrix-level non-commutative von Neumann
  trace / Klein inequalities across non-commuting PSD matrices are NOT claimed here.
- Burg Log-Det normalization and `D = N` domain split (Theorems 3.7 vs. 3.8): Theorem 3.7 minimizes
  `-(1/2) ∑ λ_m σ_m - (α / 2) ∑ log σ_m` over strictly positive `N`-element Gram spectra (`σ > 0`,
  yielding `(τ I - K) G_res = α I`). Theorem 3.8 differentiates `log det(nematicCov z)` on `D × D`
  covariance matrices assuming `0 < det(nematicCov z)`. The two determinants meet strictly at
  `D = N` (where `det(gramMatrix z) = N^N det(nematicCov z)`, proved in Theorem 3.8 item 4): for
  `D < N`, `gramMatrix z` is singular (outside Theorem 3.7's `σ > 0` domain), whereas for `D > N`,
  `det(nematicCov z) = 0` (outside Theorem 3.8's `0 < det C` hypothesis). Under `D = N`,
  `burgLogDetLoheEnergy ... α` (`(τ I - K) G_res = α I`) matches Theorem 3.8's unscaled barrier
  `-(α / 2) log det C` (downhill force `+(α / N) C⁻¹ z_{i₀}`), while Theorem 3.8's trace-scaled
  barrier `-(α N / 2) log det C` (downhill force `+α C⁻¹ z_{i₀}`) matches `burgLogDetLoheEnergy ... (α * N)`
  (`(τ I - K) G_res = (α N) I`).
- `nematicLohe_sitewise_directional_deriv`, `nematicLohe_quat_descent_eq_loheRHS_sub_nematic`,
  and `burg_logDet_sitewise_directional_deriv` certify exact STATIC single-site derivatives and
  constrained gradients (holding all other sites fixed); no continuous-time ODE flow existence or
  convergence of gradient dynamics to global minima is claimed here.
- In `nematicLoheEnergy_eq_dirichlet_and_infonce`, `P₂(z, β)` is the exact quadratic moment
  truncation from `ZeroNNFrontier.infonce_second_order_eq_mean_plus_nematic` (NOT full log-sum-exp
  InfoNCE; informal remark, not formalized here: full log-sum-exp InfoNCE agrees to second order
  in `β` when `meanVec z = 0`).
- Every internal helper lemma is `private`; all 38 public `theorem` declarations are registered
  1-to-1 with `NodeMeta` (`rung := 0, kind := .proven, imports := []`), with `root := .rooted`
  used strictly on the two `SpineSU2` / `loheRHS` bridge theorems.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.Fiedler
import Foundation.Rung0_Substrate.FiedlerEdgeIntegrity
import Foundation.Rung0_Substrate.BridgeLohe
import Foundation.Rung0_Substrate.SpineSU2
import Foundation.Rung0_Substrate.CouplingLaplacianPlatonic
import Foundation.Rung0_Substrate.UniversalCouplingManifold
import Foundation.Rung0_Substrate.ZeroNNFrontierTheorems

namespace Foundation.Rung0.SpectralLoheNystrom

open Foundation.Meta Foundation.Rung0
open Foundation.Rung0.CouplingLaplacianPlatonic
open Foundation.Rung0.UniversalCouplingManifold
open Foundation.Rung0.ZeroNNFrontier
open Finset Matrix
open scoped BigOperators RealInnerProductSpace Quaternion

/-! ## 0. Core Definitions & Private Helper Infrastructure -/

section CoreDefinitions

/-- Finite-dimensional Gram matrix of an ensemble `z : Fin N → Fin D → ℝ`:
  `G_{ij} = ⟨z_i, z_j⟩`. -/
def gramMatrix {N D : ℕ} (z : Fin N → Fin D → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j => dot (z i) (z j)

/-- Inner-product-space Gram matrix of an ensemble `z : Fin N → E`:
  `G_{ij} = ⟪z_i, z_j⟫_ℝ`. -/
noncomputable def innerGram {N : ℕ} {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : Fin N → E) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j => inner ℝ (z i) (z j)

/-- Uncentered empirical covariance operator on a real inner-product space `E`:
  `C_z(x) = (1 / N) ∑_j ⟪z_j, x⟫_ℝ • z_j`. -/
noncomputable def innerCovApply {N : ℕ} {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (z : Fin N → E) (x : E) : E :=
  ((1 : ℝ) / (N : ℝ)) • ∑ j : Fin N, inner ℝ (z j) x • z j

/-- Effective dimensionality / Participation Ratio of a square matrix `M`:
  `PR(M) = (tr M)² / ‖M‖_F²`. -/
noncomputable def participationRatio {m : ℕ} (M : Matrix (Fin m) (Fin m) ℝ) : ℝ :=
  (Matrix.trace M) ^ 2 / frobSq M

/-- Matrix-level Nematic Lohe energy on symmetric/arbitrary `N × N` Gram matrices `G`:
  `E_{NL}(K, γ; G) = -(1/2) ⟨K, G⟩_F + (γ / (4 N)) ‖G‖_F²`. -/
noncomputable def matrixNematicLoheEnergy {N : ℕ}
    (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ) (G : Matrix (Fin N) (Fin N) ℝ) : ℝ :=
  -(1 / 2 : ℝ) * frobInner K G + (γ / (4 * (N : ℝ))) * frobSq G

/-- Embedding-level Nematic Lohe energy on `z : Fin N → Fin D → ℝ`:
  `E_{NL}(K, γ; z) = matrixNematicLoheEnergy K γ (gramMatrix z)`. -/
noncomputable def nematicLoheEnergy {N D : ℕ}
    (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ) (z : Fin N → Fin D → ℝ) : ℝ :=
  matrixNematicLoheEnergy K γ (gramMatrix z)

/-- Inner-product-space Nematic Lohe energy on `z : Fin N → E`:
  `E_{NL}(K, γ; z) = matrixNematicLoheEnergy K γ (innerGram z)`. -/
noncomputable def innerNematicLoheEnergy {N : ℕ} {E : Type*}
    [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ) (z : Fin N → E) : ℝ :=
  matrixNematicLoheEnergy K γ (innerGram z)

/-- Coordinate tuple `Fin 4 → ℝ` of a quaternion `q : ℍ` via the isometric identification
`Quaternion.linearIsometryEquivTuple : ℍ ≃ₗᵢ[ℝ] EuclideanSpace ℝ (Fin 4)`. -/
noncomputable def quatCoords (q : ℍ) : Fin 4 → ℝ :=
  fun k => (Quaternion.linearIsometryEquivTuple q) k

/-- Spectral water-filling mass function `∑_m max(λ_m - τ, 0)`. -/
noncomputable def waterfillMass {N : ℕ} (lam : Fin N → ℝ) (τ : ℝ) : ℝ :=
  ∑ m : Fin N, max (lam m - τ) 0

/-- Eigenbasis matrix `U * diag(σ) * Uᵀ` reconstructed in `hK.eigenvectorUnitary`. -/
noncomputable def spectralMatrix {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) *
    Matrix.diagonal σ *
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ

/-- `m`-th normalized eigenvector column of `hK.eigenvectorUnitary`. -/
noncomputable def eigenCol {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (m : Fin N) : Fin N → ℝ :=
  fun i => (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) i m

/-- Spectral water-filling eigenvalue vector `σ*_m = (N / γ) max(λ_m - τ, 0)`. -/
noncomputable def waterfillSpectrum {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (γ τ : ℝ) (m : Fin N) : ℝ :=
  ((N : ℝ) / γ) * max (hK.eigenvalues m - τ) 0

/-- Spectral water-filling Gram minimizer `G* = U diag(σ*) Uᵀ`. -/
noncomputable def waterfillGram {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (γ τ : ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  spectralMatrix hK (waterfillSpectrum hK γ τ)

/-- Positive-spectral-part (`t = 1/2` Diffusion Nyström) Gram matrix `∑_m max(λ_m, 0) u_m u_mᵀ`
of a symmetric kernel `K` (spectral positive part only; no Markov row-normalization or
out-of-sample extension map is included here). -/
noncomputable def diffusionNystromHalfGram {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) : Matrix (Fin N) (Fin N) ℝ :=
  spectralMatrix hK (fun m => max (hK.eigenvalues m) 0)

/-- Trace of the positive spectral part `γ_Nys = ∑_m max(λ_m, 0)` of a symmetric kernel `K`. -/
noncomputable def diffusionNystromTrace {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) : ℝ :=
  ∑ m : Fin N, max (hK.eigenvalues m) 0

/-- Positive-spectral-part (`t = 1/2` Diffusion Nyström) feature matrix
`Φ_{im} = √(max(λ_m, 0)) u_m(i)` factoring `diffusionNystromHalfGram hK = Φ Φᵀ`
(in-sample spectral factor of `K`; no Markov normalization or out-of-sample map). -/
noncomputable def diffusionNystromHalfFeatures {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i m => Real.sqrt (max (hK.eigenvalues m) 0) * eigenCol hK m i

/-- Critical repulsion threshold `γ_crit(k) = ∑_{m < k} (λ_m - λ_k)` for descending eigenvalues. -/
def gammaCrit {N : ℕ} (lam : Fin N → ℝ) (k : Fin N) : ℝ :=
  ∑ m : Fin N, if m < k then lam m - lam k else 0

end CoreDefinitions

section PrivateHelpers

private lemma frobInner_comm {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = frobInner B A := by
  unfold frobInner
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => mul_comm _ _

private lemma frobInner_self {m n : ℕ} (A : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A A = frobSq A := by
  unfold frobInner frobSq
  refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => (sq (A i j)).symm

private lemma frobInner_sub_right {m n : ℕ} (A B C : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (B - C) = frobInner A B - frobInner A C := by
  unfold frobInner
  simp only [Matrix.sub_apply, mul_sub, Finset.sum_sub_distrib]

private lemma frobInner_smul_right {m n : ℕ} (c : ℝ) (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A (c • B) = c * frobInner A B := by
  unfold frobInner
  simp only [Matrix.smul_apply, smul_eq_mul]
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.mul_sum]
  refine Finset.sum_congr rfl fun j _ => by ring

private lemma frobSq_sub {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (A - B) = frobSq A - 2 * frobInner A B + frobSq B := by
  unfold frobSq frobInner
  have hpt : ∀ i j, (A i j - B i j) ^ 2 = (A i j) ^ 2 - 2 * (A i j * B i j) + (B i j) ^ 2 :=
    fun i j => by ring
  simp_rw [Matrix.sub_apply, hpt, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]

private lemma frobSq_smul {m n : ℕ} (c : ℝ) (A : Matrix (Fin m) (Fin n) ℝ) :
    frobSq (c • A) = c ^ 2 * frobSq A := by
  unfold frobSq
  simp only [Matrix.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]

private lemma frobInner_eq_trace_transpose_mul {m n : ℕ} (A B : Matrix (Fin m) (Fin n) ℝ) :
    frobInner A B = Matrix.trace (Aᵀ * B) := by
  simp only [frobInner, Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, Matrix.transpose_apply]
  rw [Finset.sum_comm]

private lemma dot_toLp_inner {D : ℕ} (u v : Fin D → ℝ) :
    inner ℝ (WithLp.toLp 2 u) (WithLp.toLp 2 v) = dot u v := by
  rw [PiLp.inner_apply]
  unfold dot
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [RCLike.inner_apply, mul_comm]

private lemma norm_toLp_sq {D : ℕ} (u : Fin D → ℝ) :
    ‖WithLp.toLp 2 u‖ ^ 2 = normSq u := by
  rw [← real_inner_self_eq_norm_sq, dot_toLp_inner, normSq]

private lemma norm_toLp_eq_one_iff {D : ℕ} (u : Fin D → ℝ) :
    ‖WithLp.toLp 2 u‖ = 1 ↔ normSq u = 1 := by
  constructor
  · intro h
    rw [← norm_toLp_sq, h]
    norm_num
  · intro h
    have hsq : ‖WithLp.toLp 2 u‖ ^ 2 = 1 ^ 2 := by rw [norm_toLp_sq, h]; norm_num
    nlinarith [norm_nonneg (WithLp.toLp 2 u)]

private lemma quatCoords_dot (p q : ℍ) :
    dot (quatCoords p) (quatCoords q) = inner ℝ p q := by
  have h1 := Quaternion.linearIsometryEquivTuple.inner_map_map p q
  rw [← h1, PiLp.inner_apply]
  unfold dot quatCoords
  refine Finset.sum_congr rfl fun k _ => ?_
  simp [RCLike.inner_apply, mul_comm]

private lemma quatCoords_normSq (p : ℍ) :
    normSq (quatCoords p) = ‖p‖ ^ 2 := by
  unfold normSq
  rw [quatCoords_dot, real_inner_self_eq_norm_sq]

private lemma innerGram_quat_eq_gramMatrix {N : ℕ} (q : Fin N → ℍ) :
    innerGram q = gramMatrix (fun i => quatCoords (q i)) := by
  ext i j
  simp [innerGram, gramMatrix, quatCoords_dot]

private lemma innerGram_toLp_eq_gramMatrix {N D : ℕ} (z : Fin N → Fin D → ℝ) :
    innerGram (fun i => WithLp.toLp 2 (z i)) = gramMatrix z := by
  ext i j
  simp [innerGram, gramMatrix, dot_toLp_inner]

private lemma quatCoords_innerCovApply {N : ℕ} (q : Fin N → ℍ) (x : ℍ) :
    quatCoords (innerCovApply q x) =
      Matrix.mulVec (nematicCov (fun i => quatCoords (q i))) (quatCoords x) := by
  funext k
  unfold quatCoords innerCovApply nematicCov
  rw [map_smul, map_sum]
  have hsum_apply :
      ((∑ j : Fin N, Quaternion.linearIsometryEquivTuple (inner ℝ (q j) x • q j)) :
        EuclideanSpace ℝ (Fin 4)) k =
      ∑ j : Fin N, inner ℝ (q j) x * (Quaternion.linearIsometryEquivTuple (q j)) k := by
    rw [WithLp.ofLp_sum, Finset.sum_apply]
    refine Finset.sum_congr rfl fun j _ => ?_
    rw [map_smul]
    rfl
  simp only [PiLp.smul_apply, smul_eq_mul, hsum_apply, Matrix.mulVec, dotProduct]
  have hterm : ∀ j : Fin N,
      inner ℝ (q j) x * (Quaternion.linearIsometryEquivTuple (q j)) k =
        ∑ l : Fin 4, (Quaternion.linearIsometryEquivTuple (q j)) k *
          (Quaternion.linearIsometryEquivTuple (q j)) l *
          (Quaternion.linearIsometryEquivTuple x) l := by
    intro j
    rw [← quatCoords_dot]
    unfold dot quatCoords
    rw [Finset.sum_mul]
    refine Finset.sum_congr rfl fun l _ => by ring
  simp_rw [hterm]
  rw [Finset.sum_comm, Finset.mul_sum]
  refine Finset.sum_congr rfl fun l _ => ?_
  rw [Finset.mul_sum, Finset.sum_div, Finset.sum_mul]
  refine Finset.sum_congr rfl fun j _ => by ring

private lemma unitary_mul_transpose {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian) :
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ = 1 := by
  have h := Matrix.mem_unitaryGroup_iff.mp hK.eigenvectorUnitary.2
  simpa [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using h

private lemma unitary_transpose_mul {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian) :
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) = 1 := by
  have h := Matrix.mem_unitaryGroup_iff'.mp hK.eigenvectorUnitary.2
  simpa [Matrix.star_eq_conjTranspose, Matrix.conjTranspose_eq_transpose_of_trivial] using h

private lemma spectral_eq_spectralMatrix {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) :
    K = spectralMatrix hK hK.eigenvalues := by
  have hspec := hK.spectral_theorem
  simpa only [spectralMatrix, Unitary.conjStarAlgAut_apply, RCLike.ofReal_real_eq_id,
    Function.id_comp, Matrix.star_eq_conjTranspose,
    Matrix.conjTranspose_eq_transpose_of_trivial] using hspec

private lemma ortho_conj_frobInner {N : ℕ} {U : Matrix (Fin N) (Fin N) ℝ}
    (hUU : U * Uᵀ = 1) (A B : Matrix (Fin N) (Fin N) ℝ) :
    frobInner (Uᵀ * A * U) (Uᵀ * B * U) = frobInner A B := by
  rw [frobInner_eq_trace_transpose_mul, frobInner_eq_trace_transpose_mul]
  have htr : (Uᵀ * A * U)ᵀ = Uᵀ * Aᵀ * U := by
    simp [Matrix.transpose_mul, Matrix.mul_assoc]
  rw [htr]
  calc
    Matrix.trace (Uᵀ * Aᵀ * U * (Uᵀ * B * U))
        = Matrix.trace (Uᵀ * Aᵀ * (U * Uᵀ) * B * U) := by simp only [Matrix.mul_assoc]
    _ = Matrix.trace (Uᵀ * Aᵀ * B * U) := by rw [hUU, Matrix.mul_one]
    _ = Matrix.trace (U * (Uᵀ * Aᵀ * B)) := Matrix.trace_mul_comm _ U
    _ = Matrix.trace ((U * Uᵀ) * (Aᵀ * B)) := by simp only [Matrix.mul_assoc]
    _ = Matrix.trace (Aᵀ * B) := by rw [hUU, Matrix.one_mul]

private lemma ortho_conj_frobSq {N : ℕ} {U : Matrix (Fin N) (Fin N) ℝ}
    (hUU : U * Uᵀ = 1) (A : Matrix (Fin N) (Fin N) ℝ) :
    frobSq (Uᵀ * A * U) = frobSq A := by
  rw [← frobInner_self, ← frobInner_self]
  exact ortho_conj_frobInner hUU A A

private lemma ortho_conj_trace {N : ℕ} {U : Matrix (Fin N) (Fin N) ℝ}
    (hUU : U * Uᵀ = 1) (A : Matrix (Fin N) (Fin N) ℝ) :
    Matrix.trace (Uᵀ * A * U) = Matrix.trace A := by
  calc
    Matrix.trace (Uᵀ * A * U) = Matrix.trace (U * (Uᵀ * A)) := Matrix.trace_mul_comm _ U
    _ = Matrix.trace ((U * Uᵀ) * A) := by simp only [Matrix.mul_assoc]
    _ = Matrix.trace A := by rw [hUU, Matrix.one_mul]

private lemma spectralMatrix_conj {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) :
    (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ *
      spectralMatrix hK σ *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ) = Matrix.diagonal σ := by
  unfold spectralMatrix
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hUtU : Uᵀ * U = 1 := unitary_transpose_mul hK
  calc
    Uᵀ * (U * Matrix.diagonal σ * Uᵀ) * U
        = (Uᵀ * U) * Matrix.diagonal σ * (Uᵀ * U) := by simp only [Matrix.mul_assoc]
    _ = Matrix.diagonal σ := by rw [hUtU, Matrix.one_mul, Matrix.mul_one]

private lemma spectralMatrix_isHermitian {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) :
    (spectralMatrix hK σ).IsHermitian := by
  rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
  unfold spectralMatrix
  simp [Matrix.transpose_mul, Matrix.mul_assoc]

private lemma spectralMatrix_posSemidef {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) {σ : Fin N → ℝ} (hσ : ∀ m, 0 ≤ σ m) :
    (spectralMatrix hK σ).PosSemidef := by
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg (spectralMatrix_isHermitian hK σ) ?_
  intro x
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hquad : star x ⬝ᵥ (spectralMatrix hK σ *ᵥ x) =
      ∑ m : Fin N, σ m * ((Uᵀ *ᵥ x) m) ^ 2 := by
    unfold spectralMatrix
    simp only [star_trivial]
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
    have hvec : x ᵥ* U = Uᵀ *ᵥ x := by
      ext m
      simp [vecMul, mulVec, dotProduct, Matrix.transpose_apply, mul_comm]
    rw [hvec]
    simp only [dotProduct, Matrix.mulVec_diagonal]
    refine Finset.sum_congr rfl fun m _ => by ring
  rw [hquad]
  exact Finset.sum_nonneg fun m _ => mul_nonneg (hσ m) (sq_nonneg _)

private lemma spectralMatrix_posDef {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) {σ : Fin N → ℝ} (hσ : ∀ m, 0 < σ m) :
    (spectralMatrix hK σ).PosDef := by
  refine Matrix.PosDef.of_dotProduct_mulVec_pos (spectralMatrix_isHermitian hK σ) ?_
  intro x hx
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hquad : star x ⬝ᵥ (spectralMatrix hK σ *ᵥ x) =
      ∑ m : Fin N, σ m * ((Uᵀ *ᵥ x) m) ^ 2 := by
    unfold spectralMatrix
    simp only [star_trivial]
    rw [← Matrix.mulVec_mulVec, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec]
    have hvec : x ᵥ* U = Uᵀ *ᵥ x := by
      ext m
      simp [vecMul, mulVec, dotProduct, Matrix.transpose_apply, mul_comm]
    rw [hvec]
    simp only [dotProduct, Matrix.mulVec_diagonal]
    refine Finset.sum_congr rfl fun m _ => by ring
  rw [hquad]
  have hy_ne : Uᵀ *ᵥ x ≠ 0 := by
    intro hzero
    apply hx
    calc
      x = (1 : Matrix (Fin N) (Fin N) ℝ) *ᵥ x := (Matrix.one_mulVec x).symm
      _ = (U * Uᵀ) *ᵥ x := by rw [unitary_mul_transpose hK]
      _ = U *ᵥ (Uᵀ *ᵥ x) := (Matrix.mulVec_mulVec x U Uᵀ).symm
      _ = 0 := by rw [hzero, Matrix.mulVec_zero]
  have hex : ∃ m : Fin N, (Uᵀ *ᵥ x) m ≠ 0 := Function.ne_iff.mp hy_ne
  obtain ⟨m₀, hm₀⟩ := hex
  refine Finset.sum_pos' (fun m _ => mul_nonneg (le_of_lt (hσ m)) (sq_nonneg _)) ?_
  exact ⟨m₀, Finset.mem_univ m₀, mul_pos (hσ m₀) (sq_pos_of_ne_zero hm₀)⟩

private lemma spectralMatrix_trace {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) :
    Matrix.trace (spectralMatrix hK σ) = ∑ m : Fin N, σ m := by
  rw [← ortho_conj_trace (unitary_mul_transpose hK) (spectralMatrix hK σ),
    spectralMatrix_conj hK σ, Matrix.trace_diagonal]

private lemma spectralMatrix_frobSq {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) :
    frobSq (spectralMatrix hK σ) = ∑ m : Fin N, (σ m) ^ 2 := by
  rw [← ortho_conj_frobSq (unitary_mul_transpose hK),
    spectralMatrix_conj hK σ]
  unfold frobSq
  refine Finset.sum_congr rfl fun m _ => ?_
  have hpt : ∀ j : Fin N, (Matrix.diagonal σ m j) ^ 2 = if m = j then (σ m) ^ 2 else 0 := by
    intro j
    by_cases hmj : m = j
    · subst hmj; simp
    · simp only [Matrix.diagonal_apply_ne σ hmj, hmj, ↓reduceIte, ne_eq, OfNat.ofNat_ne_zero,
        not_false_eq_true, zero_pow]
  simp_rw [hpt]
  simp

private lemma spectralMatrix_entry {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (σ : Fin N → ℝ) (i j : Fin N) :
    spectralMatrix hK σ i j = ∑ m : Fin N, σ m * (eigenCol hK m i * eigenCol hK m j) := by
  unfold spectralMatrix eigenCol
  simp only [Matrix.mul_apply, Matrix.diagonal_apply, Matrix.transpose_apply]
  refine Finset.sum_congr rfl fun m _ => ?_
  simp only [mul_ite, mul_zero, Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
  ring

private lemma frobInner_diagonal_left {N : ℕ} (d : Fin N → ℝ) (M : Matrix (Fin N) (Fin N) ℝ) :
    frobInner (Matrix.diagonal d) M = ∑ m : Fin N, d m * M m m := by
  unfold frobInner
  refine Finset.sum_congr rfl fun m _ => ?_
  have hpt : ∀ j : Fin N, Matrix.diagonal d m j * M m j = if m = j then d m * M m m else 0 := by
    intro j
    by_cases hmj : m = j
    · subst hmj; simp
    · simp only [Matrix.diagonal_apply_ne d hmj, hmj, ↓reduceIte, zero_mul]
  simp_rw [hpt]
  simp

private lemma ortho_diag_entry_eq_quad {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (G : Matrix (Fin N) (Fin N) ℝ) (m : Fin N) :
    ((hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ * G *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)) m m =
      dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m) := by
  unfold eigenCol
  simp only [Matrix.mul_apply, Matrix.transpose_apply, dotProduct, mulVec, Finset.mul_sum]
  rw [Finset.sum_comm]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [Finset.sum_mul]
  refine Finset.sum_congr rfl fun j _ => by ring

private lemma eigenCol_mulVec {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (m : Fin N) :
    K *ᵥ eigenCol hK m = hK.eigenvalues m • eigenCol hK m := by
  set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
  have hcol : eigenCol hK m = U *ᵥ Pi.single m (1 : ℝ) := by
    ext i
    simp only [eigenCol, Matrix.mulVec, dotProduct, Pi.single_apply, mul_ite, mul_one, mul_zero,
      Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte, U]
  rw [hcol]
  calc
    K *ᵥ (U *ᵥ Pi.single m (1 : ℝ))
        = (U * Matrix.diagonal hK.eigenvalues * Uᵀ) *ᵥ (U *ᵥ Pi.single m (1 : ℝ)) := by
          conv_lhs => rw [spectral_eq_spectralMatrix hK]
          rfl
    _ = (U * Matrix.diagonal hK.eigenvalues * (Uᵀ * U)) *ᵥ Pi.single m (1 : ℝ) := by
          simp only [Matrix.mulVec_mulVec, Matrix.mul_assoc]
    _ = (U * Matrix.diagonal hK.eigenvalues) *ᵥ Pi.single m (1 : ℝ) := by
          rw [unitary_transpose_mul hK, Matrix.mul_one]
    _ = U *ᵥ (Matrix.diagonal hK.eigenvalues *ᵥ Pi.single m (1 : ℝ)) :=
          (Matrix.mulVec_mulVec _ _ _).symm
    _ = U *ᵥ (hK.eigenvalues m • Pi.single m (1 : ℝ)) := by
          congr 1
          ext k
          by_cases hkm : k = m
          · subst hkm; simp [Matrix.mulVec_diagonal]
          · simp [Matrix.mulVec_diagonal, Pi.single_eq_of_ne hkm]
    _ = hK.eigenvalues m • (U *ᵥ Pi.single m (1 : ℝ)) := Matrix.mulVec_smul _ _ _

private lemma eigenCol_dot_eigenCol {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (m k : Fin N) :
    dotProduct (eigenCol hK m) (eigenCol hK k) = if m = k then 1 else 0 := by
  have h := congrFun (congrFun (unitary_transpose_mul hK) m) k
  simpa [eigenCol, Matrix.mul_apply, Matrix.transpose_apply, dotProduct, Matrix.one_apply] using h

private lemma eigenCol_ne_zero {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (m : Fin N) :
    eigenCol hK m ≠ 0 := by
  intro h0
  have h1 := eigenCol_dot_eigenCol hK m m
  rw [h0] at h1
  simp at h1

private lemma waterfillMass_antitone {N : ℕ} (lam : Fin N → ℝ) :
    Antitone (waterfillMass lam) := by
  intro a b hab
  unfold waterfillMass
  refine Finset.sum_le_sum fun m _ => ?_
  exact max_le_max_right 0 (by linarith)

private lemma waterfillMass_continuous {N : ℕ} (lam : Fin N → ℝ) :
    Continuous (waterfillMass lam) := by
  unfold waterfillMass
  refine continuous_finsetSum Finset.univ fun m _ => ?_
  exact (continuous_const.sub continuous_id).max continuous_const

private lemma waterfillMass_strictAnti_of_pos {N : ℕ} (lam : Fin N → ℝ) {τ₁ τ₂ : ℝ}
    (hlt : τ₁ < τ₂) (hpos : 0 < waterfillMass lam τ₂) :
    waterfillMass lam τ₂ < waterfillMass lam τ₁ := by
  have hex : ∃ m : Fin N, 0 < max (lam m - τ₂) 0 := by
    by_contra hall
    push Not at hall
    have hle : waterfillMass lam τ₂ ≤ 0 :=
      Finset.sum_nonpos fun m _ => hall m
    linarith
  obtain ⟨m₀, hm₀⟩ := hex
  have hsub : 0 < lam m₀ - τ₂ := by
    rcases le_or_gt (lam m₀ - τ₂) 0 with h | h
    · rw [max_eq_right h] at hm₀; linarith
    · exact h
  unfold waterfillMass
  refine Finset.sum_lt_sum (fun m _ => max_le_max_right 0 (by linarith)) ?_
  refine ⟨m₀, Finset.mem_univ m₀, ?_⟩
  rw [max_eq_left (le_of_lt hsub), max_eq_left (by linarith : 0 ≤ lam m₀ - τ₁)]
  linarith

end PrivateHelpers

/-! ## 1. Family 1 — Gram–Covariance–Participation-Ratio Duality, Square Completion & Spine Bridges -/

section Family1

/-- **Theorem 1.1 — Gram Matrix Positivity, Symmetry, and Trace.**
For any finite ensemble `z : Fin N → Fin D → ℝ`, `gramMatrix z` is symmetric (`IsHermitian`),
positive semidefinite (`PosSemidef`), and has trace `∑_i ‖z_i‖²`. -/
theorem gramMatrix_posSemidef {N D : ℕ} (z : Fin N → Fin D → ℝ) :
    (gramMatrix z).IsHermitian ∧
    (gramMatrix z).PosSemidef ∧
    Matrix.trace (gramMatrix z) = ∑ i : Fin N, normSq (z i) := by
  have hHerm : (gramMatrix z).IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, gramMatrix, dot_comm]
  have hPSD : (gramMatrix z).PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
    intro x
    have hquad : star x ⬝ᵥ (gramMatrix z *ᵥ x) =
        ∑ k : Fin D, (∑ i : Fin N, x i * z i k) ^ 2 := by
      simp only [star_trivial, dotProduct, mulVec, gramMatrix, Matrix.of_apply, dot,
        Finset.mul_sum]
      calc
        ∑ i : Fin N, ∑ j : Fin N, x i * ((∑ k : Fin D, z i k * z j k) * x j)
            = ∑ i : Fin N, ∑ j : Fin N, ∑ k : Fin D, (x i * z i k) * (x j * z j k) := by
              refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_mul, Finset.mul_sum]
              refine Finset.sum_congr rfl fun k _ => by ring
        _ = ∑ i : Fin N, ∑ k : Fin D, ∑ j : Fin N, (x i * z i k) * (x j * z j k) :=
              Finset.sum_congr rfl fun i _ => Finset.sum_comm
        _ = ∑ k : Fin D, ∑ i : Fin N, ∑ j : Fin N, (x i * z i k) * (x j * z j k) :=
              Finset.sum_comm
        _ = ∑ k : Fin D, (∑ i : Fin N, x i * z i k) ^ 2 := by
              refine Finset.sum_congr rfl fun k _ => ?_
              rw [sq, Finset.sum_mul]
              refine Finset.sum_congr rfl fun i _ => (Finset.mul_sum _ _ _).symm
    rw [hquad]
    exact Finset.sum_nonneg fun k _ => sq_nonneg _
  have htr : Matrix.trace (gramMatrix z) = ∑ i : Fin N, normSq (z i) := by
    simp [Matrix.trace, Matrix.diag_apply, gramMatrix, normSq]
  exact ⟨hHerm, hPSD, htr⟩

/-- **Theorem 1.2 — Exact Gram–Covariance Trace and Frobenius Duality.**
For `0 < N` and any `z : Fin N → Fin D → ℝ`:
  `tr(G(z)) = N · tr(nematicCov z)` and `‖G(z)‖_F² = N² · ‖nematicCov z‖_F²`. -/
theorem gram_frobSq_eq_sq_card_mul_nematicCov_frobSq
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ) :
    Matrix.trace (gramMatrix z) = (N : ℝ) * Matrix.trace (nematicCov z) ∧
    frobSq (gramMatrix z) = ((N : ℝ) ^ 2) * frobSq (nematicCov z) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have htr : Matrix.trace (gramMatrix z) = (N : ℝ) * Matrix.trace (nematicCov z) := by
    have hcov := (nematic_cov_frobSq_lower_bound z).1
    have hG : Matrix.trace (gramMatrix z) = ∑ i : Fin N, normSq (z i) :=
      (gramMatrix_posSemidef z).2.2
    have hC : Matrix.trace (nematicCov z) = ∑ k : Fin D, nematicCov z k k := rfl
    rw [hG, hC, hcov]
    field_simp [hN0]
  have hfrob : frobSq (gramMatrix z) = ((N : ℝ) ^ 2) * frobSq (nematicCov z) := by
    have h1 := infonce_second_order_eq_mean_plus_nematic hN z 1
    have h2 := infonce_second_order_eq_mean_plus_nematic hN z (-1)
    have hadd :
        (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2 =
          frobSq (nematicCov z) := by
      have hcomb :
          ((1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N,
              (1 + 1 * dot (z i) (z j) + (1 ^ 2 / 2) * (dot (z i) (z j)) ^ 2)) +
          ((1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N,
              (1 + (-1) * dot (z i) (z j) + ((-1) ^ 2 / 2) * (dot (z i) (z j)) ^ 2)) =
          2 + frobSq (nematicCov z) := by
        rw [h1, h2]
        ring
      have hsum_add :
          ((1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N,
              (1 + 1 * dot (z i) (z j) + (1 ^ 2 / 2) * (dot (z i) (z j)) ^ 2)) +
          ((1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N,
              (1 + (-1) * dot (z i) (z j) + ((-1) ^ 2 / 2) * (dot (z i) (z j)) ^ 2)) =
          (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (2 + (dot (z i) (z j)) ^ 2) := by
        rw [← mul_add, ← Finset.sum_add_distrib]
        congr 1
        refine Finset.sum_congr rfl fun i _ => ?_
        rw [← Finset.sum_add_distrib]
        refine Finset.sum_congr rfl fun j _ => by ring
      have hconst : (1 / ((N : ℝ) ^ 2)) * ∑ _i : Fin N, ∑ _j : Fin N, (2 : ℝ) = 2 := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
        field_simp [hN0]
      rw [hsum_add] at hcomb
      have hsplit :
          (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (2 + (dot (z i) (z j)) ^ 2) =
            ((1 / ((N : ℝ) ^ 2)) * ∑ _i : Fin N, ∑ _j : Fin N, (2 : ℝ)) +
            ((1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2) := by
        simp_rw [Finset.sum_add_distrib]
        ring
      rw [hsplit, hconst] at hcomb
      linarith
    have hG : frobSq (gramMatrix z) = ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2 := rfl
    rw [hG]
    field_simp [hN0] at hadd ⊢
    linarith
  exact ⟨htr, hfrob⟩

/-- **Theorem 1.3 — Exact Participation-Ratio Duality between Gram Matrix and Covariance Tensor.**
For `0 < N` and any `z : Fin N → Fin D → ℝ`, the effective dimensionality (participation ratio)
of the `N × N` Gram matrix equals identically the participation ratio of the `D × D` second-moment
tensor `nematicCov z`. -/
theorem participationRatio_gram_eq_nematicCov
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ) :
    participationRatio (gramMatrix z) = participationRatio (nematicCov z) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hN2 : (N : ℝ) ^ 2 ≠ 0 := pow_ne_zero 2 hN0
  obtain ⟨htr, hfrob⟩ := gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hN z
  unfold participationRatio
  rw [htr, hfrob, mul_pow, mul_div_mul_left _ _ hN2]

/-- **Theorem 1.4 — Unit-Sphere Participation-Ratio Bounds and Exact Extremality Characterizations.**
For `0 < N` and unit-sphere states `z : Fin N → Fin D → ℝ` (`∀ i, normSq (z i) = 1`):
1. `0 < D`, `0 < frobSq (nematicCov z)`, and `0 < frobSq (gramMatrix z)`;
2. `PR(G(z)) = 1 / ‖nematicCov z‖_F² = N² / ‖G(z)‖_F²`;
3. `1 ≤ PR(G(z))`, `PR(G(z)) ≤ D`, and `PR(G(z)) ≤ N`;
4. `PR(G(z)) = 1 ↔ ∀ i j, z i = z j ∨ z i = -z j` (exact rank-1 nematic collinearity);
5. `PR(G(z)) = D ↔ nematicCov z = (1 / D) • 1` (exact spherical isotropy);
6. `PR(G(z)) = N ↔ ∀ i j, i ≠ j → dot (z i) (z j) = 0` (exact mutual orthogonality). -/
theorem unit_sphere_participationRatio_bounds
    {N D : ℕ} (hN : 0 < N) (z : Fin N → Fin D → ℝ)
    (hz : ∀ i : Fin N, normSq (z i) = 1) :
    0 < D ∧
    0 < frobSq (nematicCov z) ∧
    0 < frobSq (gramMatrix z) ∧
    participationRatio (gramMatrix z) = 1 / frobSq (nematicCov z) ∧
    participationRatio (gramMatrix z) = ((N : ℝ) ^ 2) / frobSq (gramMatrix z) ∧
    1 ≤ participationRatio (gramMatrix z) ∧
    participationRatio (gramMatrix z) ≤ (D : ℝ) ∧
    participationRatio (gramMatrix z) ≤ (N : ℝ) ∧
    (participationRatio (gramMatrix z) = 1 ↔ ∀ i j : Fin N, z i = z j ∨ z i = -z j) ∧
    (participationRatio (gramMatrix z) = (D : ℝ) ↔
      nematicCov z = (1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ)) ∧
    (participationRatio (gramMatrix z) = (N : ℝ) ↔
      ∀ i j : Fin N, i ≠ j → dot (z i) (z j) = 0) := by
  obtain ⟨hD, htrC, _, hlbC, hiffC⟩ := unit_sphere_nematic_isotropy_bound hN z hz
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hDpos : (0 : ℝ) < (D : ℝ) := Nat.cast_pos.mpr hD
  have hCpos : 0 < frobSq (nematicCov z) := lt_of_lt_of_le (by positivity) hlbC
  obtain ⟨htrG_rel, hfrobG_rel⟩ := gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hN z
  have hGpos : 0 < frobSq (gramMatrix z) := by
    rw [hfrobG_rel]
    positivity
  have htrG : Matrix.trace (gramMatrix z) = (N : ℝ) := by
    rw [htrG_rel]
    have htrC' : Matrix.trace (nematicCov z) = 1 := htrC
    rw [htrC', mul_one]
  have hPR_G : participationRatio (gramMatrix z) = ((N : ℝ) ^ 2) / frobSq (gramMatrix z) := by
    unfold participationRatio
    rw [htrG]
  have hPR_C : participationRatio (gramMatrix z) = 1 / frobSq (nematicCov z) := by
    rw [participationRatio_gram_eq_nematicCov hN z]
    unfold participationRatio
    have htrC' : Matrix.trace (nematicCov z) = 1 := htrC
    rw [htrC', one_pow]
  -- Upper bound on `frobSq (gramMatrix z) ≤ N²`, giving `1 ≤ PR`
  have hdot_sq_le : ∀ i j : Fin N, (dot (z i) (z j)) ^ 2 ≤ 1 := by
    intro i j
    have hcs := dot_sq_le_normSq_mul_normSq (z i) (z j)
    rw [hz i, hz j, mul_one] at hcs
    exact hcs
  have hfrobG_le : frobSq (gramMatrix z) ≤ (N : ℝ) ^ 2 := by
    unfold frobSq gramMatrix
    calc
      ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2
          ≤ ∑ _i : Fin N, ∑ _j : Fin N, (1 : ℝ) :=
            Finset.sum_le_sum fun i _ => Finset.sum_le_sum fun j _ => hdot_sq_le i j
      _ = (N : ℝ) ^ 2 := by
            simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
            ring
  have hPR_ge_one : 1 ≤ participationRatio (gramMatrix z) := by
    rw [hPR_G, one_le_div hGpos]
    exact hfrobG_le
  -- Lower bound `N ≤ frobSq (gramMatrix z)` from unit diagonal, giving `PR ≤ N`
  have hfrobG_ge_N : (N : ℝ) ≤ frobSq (gramMatrix z) := by
    unfold frobSq gramMatrix
    calc
      (N : ℝ) = ∑ _i : Fin N, (1 : ℝ) := by
          simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
      _ = ∑ i : Fin N, (dot (z i) (z i)) ^ 2 := by
          refine Finset.sum_congr rfl fun i _ => ?_
          have hi : dot (z i) (z i) = 1 := hz i
          rw [hi, one_pow]
      _ ≤ ∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2 :=
          Finset.sum_le_sum fun i _ =>
            Finset.single_le_sum (f := fun j => (dot (z i) (z j)) ^ 2)
              (fun j _ => sq_nonneg _) (Finset.mem_univ i)
  have hPR_le_N : participationRatio (gramMatrix z) ≤ (N : ℝ) := by
    rw [hPR_G, div_le_iff₀ hGpos]
    nlinarith
  have hPR_le_D : participationRatio (gramMatrix z) ≤ (D : ℝ) := by
    rw [hPR_C, div_le_iff₀ hCpos]
    have hD_mul : 1 ≤ (D : ℝ) * frobSq (nematicCov z) := by
      have := mul_le_mul_of_nonneg_left hlbC (le_of_lt hDpos)
      rwa [mul_one_div_cancel (ne_of_gt hDpos)] at this
    linarith
  -- Characterization of `PR = 1`
  have hiff1 : participationRatio (gramMatrix z) = 1 ↔ ∀ i j : Fin N, z i = z j ∨ z i = -z j := by
    rw [hPR_G, div_eq_one_iff_eq (ne_of_gt hGpos), eq_comm]
    have hsum_diff :
        (N : ℝ) ^ 2 - frobSq (gramMatrix z) =
          ∑ i : Fin N, ∑ j : Fin N, (1 - (dot (z i) (z j)) ^ 2) := by
      unfold frobSq gramMatrix
      simp only [Matrix.of_apply]
      simp_rw [Finset.sum_sub_distrib]
      have h1 : (∑ _i : Fin N, ∑ _j : Fin N, (1 : ℝ)) = (N : ℝ) ^ 2 := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
        ring
      rw [h1]
    constructor
    · intro heq i j
      have hzero : (∑ a : Fin N, ∑ b : Fin N, (1 - (dot (z a) (z b)) ^ 2)) = 0 := by
        linarith
      have houter := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
        Finset.sum_nonneg fun b _ => sub_nonneg.mpr (hdot_sq_le a b))).mp hzero i (Finset.mem_univ i)
      have hinner := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ =>
        sub_nonneg.mpr (hdot_sq_le i b))).mp houter j (Finset.mem_univ j)
      have hsq : (dot (z i) (z j)) ^ 2 = 1 := by linarith
      rcases sq_eq_one_iff.mp hsq with hpos1 | hneg1
      · left
        have hns : normSq (z i - z j) = 0 := by
          rw [normSq_sub, hz i, hz j, hpos1]; ring
        exact sub_eq_zero.mp ((normSq_eq_zero_iff _).mp hns)
      · right
        have hns : normSq (z i + z j) = 0 := by
          rw [normSq_add, hz i, hz j, hneg1]; ring
        exact eq_neg_of_add_eq_zero_left ((normSq_eq_zero_iff _).mp hns)
    · intro hcol
      have hzero : (∑ a : Fin N, ∑ b : Fin N, (1 - (dot (z a) (z b)) ^ 2)) = 0 := by
        refine Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => ?_
        rcases hcol a b with hab | hab
        · rw [hab]
          have ha : dot (z b) (z b) = 1 := hz b
          rw [ha]; ring
        · rw [hab]
          have hneg : dot (-z b) (z b) = -dot (z b) (z b) := by
            have := dot_smul_left (-1 : ℝ) (z b) (z b)
            simpa using this
          have hb : dot (z b) (z b) = 1 := hz b
          rw [hneg, hb]; ring
      linarith
  -- Characterization of `PR = D`
  have hiffD : participationRatio (gramMatrix z) = (D : ℝ) ↔
      nematicCov z = (1 / (D : ℝ)) • (1 : Matrix (Fin D) (Fin D) ℝ) := by
    rw [hPR_C, ← hiffC]
    constructor
    · intro heq
      have hmul : 1 = (D : ℝ) * frobSq (nematicCov z) := by
        have := (div_eq_iff (ne_of_gt hCpos)).mp heq
        linarith
      field_simp [ne_of_gt hDpos]
      linarith
    · intro heq
      rw [heq]
      field_simp [ne_of_gt hDpos]
  -- Characterization of `PR = N`
  have hiffN : participationRatio (gramMatrix z) = (N : ℝ) ↔
      ∀ i j : Fin N, i ≠ j → dot (z i) (z j) = 0 := by
    rw [hPR_G, div_eq_iff (ne_of_gt hGpos)]
    have hsplit :
        frobSq (gramMatrix z) =
          (N : ℝ) + ∑ i : Fin N, ∑ j : Fin N, if i = j then (0 : ℝ) else (dot (z i) (z j)) ^ 2 := by
      unfold frobSq gramMatrix
      simp only [Matrix.of_apply]
      have hpt : ∀ i j : Fin N,
          (dot (z i) (z j)) ^ 2 =
            (if i = j then (1 : ℝ) else 0) + (if i = j then 0 else (dot (z i) (z j)) ^ 2) := by
        intro i j
        by_cases hij : i = j
        · subst hij
          have hi : dot (z i) (z i) = 1 := hz i
          simp [hi]
        · simp [hij]
      have hstep :
          (∑ i : Fin N, ∑ j : Fin N, (dot (z i) (z j)) ^ 2) =
            ∑ i : Fin N, ∑ j : Fin N,
              ((if i = j then (1 : ℝ) else 0) + (if i = j then 0 else (dot (z i) (z j)) ^ 2)) :=
        Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => hpt i j
      rw [hstep]
      simp_rw [Finset.sum_add_distrib]
      congr 1
      simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte, Finset.sum_const,
        Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
    constructor
    · intro heq i j hij
      have hG_eq_N : frobSq (gramMatrix z) = (N : ℝ) := by
        have hsq : (N : ℝ) * (N : ℝ) = (N : ℝ) * frobSq (gramMatrix z) := by nlinarith
        exact (mul_left_cancel₀ (ne_of_gt hNpos) hsq).symm
      have hzero : (∑ a : Fin N, ∑ b : Fin N, if a = b then (0 : ℝ) else (dot (z a) (z b)) ^ 2) = 0 := by
        linarith
      have hnonneg : ∀ a b : Fin N, 0 ≤ if a = b then (0 : ℝ) else (dot (z a) (z b)) ^ 2 := by
        intro a b; split_ifs <;> positivity
      have houter := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ =>
        Finset.sum_nonneg fun b _ => hnonneg a b)).mp hzero i (Finset.mem_univ i)
      have hinner := (Finset.sum_eq_zero_iff_of_nonneg (fun b _ => hnonneg i b)).mp houter j
        (Finset.mem_univ j)
      simp only [hij, ↓reduceIte] at hinner
      exact sq_eq_zero_iff.mp hinner
    · intro horth
      have hzero : (∑ a : Fin N, ∑ b : Fin N, if a = b then (0 : ℝ) else (dot (z a) (z b)) ^ 2) = 0 := by
        refine Finset.sum_eq_zero fun a _ => Finset.sum_eq_zero fun b _ => ?_
        by_cases hab : a = b
        · simp [hab]
        · simp [hab, horth a b hab]
      rw [hsplit, hzero, add_zero]
      ring
  exact ⟨hD, hCpos, hGpos, hPR_C, hPR_G, hPR_ge_one, hPR_le_D, hPR_le_N, hiff1, hiffD, hiffN⟩

/-- **Theorem 1.5 — Matrix Nematic Lohe Exact Square Completion (Nearest-Gram Projection).**
For `0 < N`, `γ ≠ 0`, and any `K, G : Matrix (Fin N) (Fin N) ℝ`:
  `E_{NL}(K, γ; G) = (γ / (4 N)) ‖G - (N / γ) K‖_F² - (N / (4 γ)) ‖K‖_F²`.
When `0 < γ`, this yields the unconditional lower bound `-(N / (4 γ)) ‖K‖_F² ≤ E_{NL}(K, γ; G)`,
attained if and only if `G = (N / γ) • K`. -/
theorem matrixNematicLoheEnergy_complete_square
    {N : ℕ} (hN : 0 < N) (K G : Matrix (Fin N) (Fin N) ℝ) {γ : ℝ} (hγ : γ ≠ 0) :
    matrixNematicLoheEnergy K γ G =
      (γ / (4 * (N : ℝ))) * frobSq (G - ((N : ℝ) / γ) • K) -
        ((N : ℝ) / (4 * γ)) * frobSq K ∧
    (0 < γ →
      -((N : ℝ) / (4 * γ)) * frobSq K ≤ matrixNematicLoheEnergy K γ G ∧
      (matrixNematicLoheEnergy K γ G = -((N : ℝ) / (4 * γ)) * frobSq K ↔
        G = ((N : ℝ) / γ) • K)) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hsq :
      matrixNematicLoheEnergy K γ G =
        (γ / (4 * (N : ℝ))) * frobSq (G - ((N : ℝ) / γ) • K) -
          ((N : ℝ) / (4 * γ)) * frobSq K := by
    unfold matrixNematicLoheEnergy
    rw [frobSq_sub, frobInner_smul_right, frobInner_comm G K, frobSq_smul]
    field_simp [hN0, hγ]
    ring
  refine ⟨hsq, fun hγpos => ?_⟩
  have hcoef : 0 < γ / (4 * (N : ℝ)) := by
    have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
    positivity
  have hnn : 0 ≤ frobSq (G - ((N : ℝ) / γ) • K) := frobSq_nonneg _
  refine ⟨by rw [hsq]; nlinarith, ?_⟩
  rw [hsq]
  constructor
  · intro heq
    have hzero : frobSq (G - ((N : ℝ) / γ) • K) = 0 := by nlinarith
    exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hzero)
  · intro hG
    rw [hG, sub_self, (frobSq_eq_zero_iff (0 : Matrix (Fin N) (Fin N) ℝ)).mpr rfl]
    ring

/-- **Theorem 1.6 — Embedding-Level Nematic Lohe Square Completion.**
Specializing Theorem 1.5 to `G = gramMatrix z`: minimizing `nematicLoheEnergy K γ z` is
algebraically identical to Frobenius-norm Gram approximation of `(N / γ) • K`. -/
theorem nematicLoheEnergy_complete_square
    {N D : ℕ} (hN : 0 < N) (K : Matrix (Fin N) (Fin N) ℝ)
    (z : Fin N → Fin D → ℝ) {γ : ℝ} (hγ : γ ≠ 0) :
    nematicLoheEnergy K γ z =
      (γ / (4 * (N : ℝ))) * frobSq (gramMatrix z - ((N : ℝ) / γ) • K) -
        ((N : ℝ) / (4 * γ)) * frobSq K :=
  (matrixNematicLoheEnergy_complete_square hN K (gramMatrix z) hγ).1

/-- **Theorem 1.7 — Exact Nematic Lohe = Dirichlet Energy + InfoNCE Second-Order Uniformity.**
For `0 < N` and unit-sphere states `z : Fin N → Fin D → ℝ` (`∀ i, normSq (z i) = 1`), letting
`zE := fun i => WithLp.toLp 2 (z i)`:
1. `nematicLoheEnergy K γ z = (1/2) (couplingDirichletEnergy K zE - couplingDegreeSum K) + (γ N / 4) ‖nematicCov z‖_F²`;
2. For EVERY `β ≠ 0`, expressing `‖nematicCov z‖_F²` via the exact InfoNCE quadratic moment
   polynomial `P₂(z, β)` (`ZeroNNFrontier.infonce_second_order_eq_mean_plus_nematic`):
     `nematicLoheEnergy K γ z = (1/2) (E_Dir - D(K)) + (γ N / (2 β²)) (P₂(z, β) - 1 - β ‖meanVec z‖²)`;
3. When `meanVec z = 0`, the polar-mean residual vanishes identically:
     `nematicLoheEnergy K γ z = (1/2) (E_Dir - D(K)) + (γ N / (2 β²)) (P₂(z, β) - 1)`. -/
theorem nematicLoheEnergy_eq_dirichlet_and_infonce
    {N D : ℕ} (hN : 0 < N) (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ)
    (z : Fin N → Fin D → ℝ) (hz : ∀ i : Fin N, normSq (z i) = 1) :
    let zE : Fin N → EuclideanSpace ℝ (Fin D) := fun i => WithLp.toLp 2 (z i)
    (nematicLoheEnergy K γ z =
      (1 / 2 : ℝ) * (couplingDirichletEnergy (fun i j => K i j) zE -
          couplingDegreeSum (fun i j => K i j)) +
        (γ * (N : ℝ) / 4) * frobSq (nematicCov z)) ∧
    (∀ β : ℝ, β ≠ 0 →
      let P₂ : ℝ := (1 / ((N : ℝ) ^ 2)) * ∑ i : Fin N, ∑ j : Fin N,
        (1 + β * dot (z i) (z j) + (β ^ 2 / 2) * (dot (z i) (z j)) ^ 2)
      nematicLoheEnergy K γ z =
        (1 / 2 : ℝ) * (couplingDirichletEnergy (fun i j => K i j) zE -
            couplingDegreeSum (fun i j => K i j)) +
          (γ * (N : ℝ) / (2 * β ^ 2)) * (P₂ - 1 - β * normSq (meanVec z)) ∧
      (meanVec z = 0 →
        nematicLoheEnergy K γ z =
          (1 / 2 : ℝ) * (couplingDirichletEnergy (fun i j => K i j) zE -
              couplingDegreeSum (fun i j => K i j)) +
            (γ * (N : ℝ) / (2 * β ^ 2)) * (P₂ - 1))) := by
  intro zE
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hzE : ∀ i : Fin N, ‖zE i‖ = 1 := fun i => (norm_toLp_eq_one_iff (z i)).mpr (hz i)
  have hdir := couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian
    (fun i j => K i j) zE hzE
  have hlohe : couplingLoheHamiltonian (fun i j => K i j) zE = frobInner K (gramMatrix z) := by
    unfold couplingLoheHamiltonian frobInner gramMatrix
    refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
    simp [zE, dot_toLp_inner]
  have hfrob := (gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hN z).2
  have h1 :
      nematicLoheEnergy K γ z =
        (1 / 2 : ℝ) * (couplingDirichletEnergy (fun i j => K i j) zE -
            couplingDegreeSum (fun i j => K i j)) +
          (γ * (N : ℝ) / 4) * frobSq (nematicCov z) := by
    unfold nematicLoheEnergy matrixNematicLoheEnergy
    rw [hdir, hlohe, hfrob]
    field_simp [hN0]
    ring
  refine ⟨h1, fun β hβ => ?_⟩
  intro P₂
  have hP2 : P₂ = 1 + β * normSq (meanVec z) + (β ^ 2 / 2) * frobSq (nematicCov z) :=
    infonce_second_order_eq_mean_plus_nematic hN z β
  have hcov_eq :
      (γ * (N : ℝ) / 4) * frobSq (nematicCov z) =
        (γ * (N : ℝ) / (2 * β ^ 2)) * (P₂ - 1 - β * normSq (meanVec z)) := by
    rw [hP2]
    field_simp [hβ]
    ring
  refine ⟨by rw [h1, hcov_eq], fun hmean => ?_⟩
  rw [h1, hcov_eq, hmean, (normSq_eq_zero_iff (0 : Fin D → ℝ)).mpr rfl]
  ring

/-- **Theorem 1.8 — Exact Single-Site Directional Derivative of `nematicLoheEnergy`.**
For row-`i₀`-symmetric coupling `K` (`∀ j, K i₀ j = K j i₀`), perturbing site `i₀` along
`ε ↦ z i₀ + ε • δ` has exact derivative at `ε = 0` equal to:
  `⟨-(∑_j K_{i₀ j} z_j) + γ (nematicCov z) z_{i₀}, δ⟩`. -/
theorem nematicLohe_sitewise_directional_deriv
    {N D : ℕ} (K : Matrix (Fin N) (Fin N) ℝ) (γ : ℝ)
    (z : Fin N → Fin D → ℝ) (i₀ : Fin N) (hK : ∀ j : Fin N, K i₀ j = K j i₀)
    (δ : Fin D → ℝ) :
    HasDerivAt
      (fun ε : ℝ => nematicLoheEnergy K γ (Function.update z i₀ (z i₀ + ε • δ)))
      (dot (-(∑ j : Fin N, K i₀ j • z j) + γ • Matrix.mulVec (nematicCov z) (z i₀)) δ)
      0 := by
  have hN : 0 < N := lt_of_le_of_lt (Nat.zero_le _) i₀.isLt
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  -- Split `nematicLoheEnergy` into linear coupling term + scaled `uniformityEnergy 0 γ`
  have hrewrite :
      (fun ε : ℝ => nematicLoheEnergy K γ (Function.update z i₀ (z i₀ + ε • δ))) =
        fun ε : ℝ =>
          (-(1 / 2 : ℝ) * frobInner K (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))) +
          ((N : ℝ) * uniformityEnergy 0 γ (Function.update z i₀ (z i₀ + ε • δ))) := by
    funext ε
    unfold nematicLoheEnergy matrixNematicLoheEnergy uniformityEnergy
    rw [(gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hN _).2]
    field_simp [hN0]
    ring
  rw [hrewrite]
  -- Part 1: exact quadratic polynomial for `frobInner K (gramMatrix (update z i₀ (z i₀ + ε • δ)))`
  have hquad : ∀ ε : ℝ,
      frobInner K (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))) =
        frobInner K (gramMatrix z) +
          (2 * ∑ j : Fin N, K i₀ j * dot (z j) δ) * ε +
          (K i₀ i₀ * normSq δ) * ε ^ 2 := by
    intro ε
    have hdiff :
        frobInner K (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))) -
          frobInner K (gramMatrix z) =
          (2 * ∑ j : Fin N, K i₀ j * dot (z j) δ) * ε + (K i₀ i₀ * normSq δ) * ε ^ 2 := by
      unfold frobInner gramMatrix
      simp only [Matrix.of_apply]
      simp_rw [← Finset.sum_sub_distrib]
      have hpt : ∀ i j : Fin N,
          K i j * dot (Function.update z i₀ (z i₀ + ε • δ) i)
              (Function.update z i₀ (z i₀ + ε • δ) j) -
            K i j * dot (z i) (z j) =
          (if i = i₀ then K i₀ j * dot (z j) δ * ε else 0) +
          (if j = i₀ then K i i₀ * dot (z i) δ * ε else 0) +
          (if i = i₀ ∧ j = i₀ then K i₀ i₀ * normSq δ * ε ^ 2 else 0) := by
        intro i j
        by_cases hi : i = i₀ <;> by_cases hj : j = i₀
        · rw [hi, hj]
          simp only [Function.update_self, ↓reduceIte, and_self]
          rw [dot_add_left, dot_add_right, dot_add_right, dot_smul_left, dot_smul_right,
            dot_smul_left, dot_smul_right, dot_comm δ (z i₀)]
          unfold normSq
          ring
        · subst hi
          simp only [Function.update_self, Function.update_of_ne hj, ↓reduceIte, hj, and_false]
          rw [dot_add_left, dot_smul_left, dot_comm δ (z j)]
          ring
        · subst hj
          simp only [Function.update_self, Function.update_of_ne hi, ↓reduceIte, hi, false_and]
          rw [dot_add_right, dot_smul_right]
          ring
        · simp only [Function.update_of_ne hi, Function.update_of_ne hj, hi, hj, ↓reduceIte,
            and_false, add_zero, sub_self]
      simp_rw [hpt, Finset.sum_add_distrib]
      have hs1 : (∑ i : Fin N, ∑ j : Fin N, if i = i₀ then K i₀ j * dot (z j) δ * ε else 0) =
          (∑ j : Fin N, K i₀ j * dot (z j) δ) * ε := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, if i = i₀ then K i₀ j * dot (z j) δ * ε else 0) =
              if i = i₀ then ∑ j : Fin N, K i₀ j * dot (z j) δ * ε else 0 := by
          intro i; by_cases hi : i = i₀ <;> simp [hi]
        simp_rw [hrow]
        simp [Finset.sum_mul]
      have hs2 : (∑ i : Fin N, ∑ j : Fin N, if j = i₀ then K i i₀ * dot (z i) δ * ε else 0) =
          (∑ j : Fin N, K i₀ j * dot (z j) δ) * ε := by
        simp only [Finset.sum_ite_eq', Finset.mem_univ, ↓reduceIte]
        rw [Finset.sum_mul]
        refine Finset.sum_congr rfl fun j _ => by rw [hK j]
      have hs3 : (∑ i : Fin N, ∑ j : Fin N,
            if i = i₀ ∧ j = i₀ then K i₀ i₀ * normSq δ * ε ^ 2 else 0) =
          K i₀ i₀ * normSq δ * ε ^ 2 := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, if i = i₀ ∧ j = i₀ then K i₀ i₀ * normSq δ * ε ^ 2 else 0) =
              if i = i₀ then K i₀ i₀ * normSq δ * ε ^ 2 else 0 := by
          intro i; by_cases hi : i = i₀ <;> simp [hi]
        simp_rw [hrow]
        simp
      rw [hs1, hs2, hs3]
      ring
    linarith
  have hd1 : HasDerivAt
      (fun ε : ℝ => -(1 / 2 : ℝ) * frobInner K (gramMatrix (Function.update z i₀ (z i₀ + ε • δ))))
      (-(∑ j : Fin N, K i₀ j * dot (z j) δ)) 0 := by
    have hfun :
        (fun ε : ℝ => -(1 / 2 : ℝ) *
            frobInner K (gramMatrix (Function.update z i₀ (z i₀ + ε • δ)))) =
          fun ε : ℝ =>
            (-(1 / 2 : ℝ) * frobInner K (gramMatrix z)) +
            (-(∑ j : Fin N, K i₀ j * dot (z j) δ)) * ε +
            (-(1 / 2 : ℝ) * (K i₀ i₀ * normSq δ)) * ε ^ 2 := by
      funext ε
      rw [hquad ε]
      ring
    rw [hfun]
    have ha := hasDerivAt_const (0 : ℝ) (-(1 / 2 : ℝ) * frobInner K (gramMatrix z))
    have hb := (hasDerivAt_id (0 : ℝ)).const_mul (-(∑ j : Fin N, K i₀ j * dot (z j) δ))
    have hc := (hasDerivAt_pow 2 (0 : ℝ)).const_mul (-(1 / 2 : ℝ) * (K i₀ i₀ * normSq δ))
    convert (ha.add hb).add hc using 1
    norm_num
  have hd2 : HasDerivAt
      (fun ε : ℝ => (N : ℝ) * uniformityEnergy 0 γ (Function.update z i₀ (z i₀ + ε • δ)))
      (dot (γ • Matrix.mulVec (nematicCov z) (z i₀)) δ) 0 := by
    have hraw := (nematic_mean_uniformity_directional_deriv 0 γ z i₀ δ).const_mul (N : ℝ)
    convert hraw using 1
    simp only [zero_smul, zero_add]
    field_simp [hN0]
  have hdot_sum :
      dot (-(∑ j : Fin N, K i₀ j • z j) + γ • Matrix.mulVec (nematicCov z) (z i₀)) δ =
        -(∑ j : Fin N, K i₀ j * dot (z j) δ) +
          dot (γ • Matrix.mulVec (nematicCov z) (z i₀)) δ := by
    rw [dot_add_left]
    congr 1
    unfold dot
    simp only [Pi.neg_apply, Finset.sum_apply, Pi.smul_apply, smul_eq_mul, neg_mul,
      Finset.sum_neg_distrib]
    congr 1
    simp_rw [Finset.sum_mul, Finset.mul_sum]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun j _ => Finset.sum_congr rfl fun k _ => by ring
  rw [hdot_sum]
  exact hd1.add hd2

/-- **Theorem 1.9 — Spine-Rooted `SpineSU2.su2Energy` Bridge for Nematic Lohe (`root := .rooted`).**
On unit-amplitude quaternion `SU(2)` states `SpineSU2.ofQuat q hq 1` (`D = 4`), the quaternion
Nematic Lohe energy equals identically `SpineSU2.su2Energy K (ofQuat q hq 1) / 4` plus the
exact nematic uniformity penalty `(γ N / 4) ‖nematicCov (quatCoords ∘ q)‖_F²`, and coincides
with `nematicLoheEnergy` in `ℝ⁴` coordinates. -/
theorem nematicLoheEnergy_su2Energy_bridge
    {N : ℕ} (hN : 0 < N) (K : Coupling (Fin N)) (γ : ℝ)
    (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1) :
    innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) γ q =
      SpineSU2.su2Energy K (SpineSU2.ofQuat q hq (fun _ => 1)) / 4 +
        (γ * (N : ℝ) / 4) * frobSq (nematicCov (fun i => quatCoords (q i))) ∧
    innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) γ q =
      nematicLoheEnergy (Matrix.of (Spine.Kr K)) γ (fun i => quatCoords (q i)) := by
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hcoord :
      innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) γ q =
        nematicLoheEnergy (Matrix.of (Spine.Kr K)) γ (fun i => quatCoords (q i)) := by
    unfold innerNematicLoheEnergy nematicLoheEnergy
    rw [innerGram_quat_eq_gramMatrix]
  have hsu2 := su2Energy_ofQuat_unit_eq_neg_two_loheHamiltonian K q hq
  have hlohe :
      frobInner (Matrix.of (Spine.Kr K)) (innerGram q) =
        couplingLoheHamiltonian (Spine.Kr K) q := rfl
  have hfrob :
      frobSq (innerGram q) = ((N : ℝ) ^ 2) * frobSq (nematicCov (fun i => quatCoords (q i))) := by
    rw [innerGram_quat_eq_gramMatrix]
    exact (gram_frobSq_eq_sq_card_mul_nematicCov_frobSq hN (fun i => quatCoords (q i))).2
  refine ⟨?_, hcoord⟩
  unfold innerNematicLoheEnergy matrixNematicLoheEnergy
  rw [hlohe, hfrob, hsu2]
  field_simp [hN0]
  ring

/-- **Theorem 1.10 — Spine-Rooted Unit-Quaternion Constrained Gradient & `SpineSU2.su2Flow` Bridge
(`root := .rooted`).**
For row-`i₀`-symmetric coupling `K : Coupling (Fin N)`, unit-amplitude quaternion states
`q : Fin N → ℍ` (`∀ i, ‖q i‖ = 1`), and arbitrary `γ : ℝ`:
1. The sitewise ambient Fréchet gradient of
   `x ↦ innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) γ (Function.update q i₀ x)` at `q i₀` is
   `g := -(∑ j, Spine.Kr K i₀ j • q j) + γ • innerCovApply q (q i₀)`;
2. `InnerProductSpace.projTangent (q i₀) g` realizes the constrained spherical gradient
   `IsConstrainedGradientFor f (q i₀) (projTangent (q i₀) g)` on `S³ ⊂ ℍ`, and for any `t : ℍ`
   satisfying `IsConstrainedGradientFor f (q i₀) t`, its descent vector `-t` decomposes identically as
     `-t = coupledLoheDescentField (Spine.Kr K) q i₀ - tangentProj (q i₀) (γ • innerCovApply q (q i₀))`
        `= -coupledLoheGradRHS (Spine.Kr K) q i₀ + loheRHS (q i₀) (γ • innerCovApply q (q i₀))`;
3. Mapped via `Quaternion.toMatrixℂ (2 • (-t))` into the tangent space `T_{U_{i₀}} SU(2) ⊂ M₂(ℂ)`,
   it equals
   `SpineSU2.su2Flow K (SpineSU2.ofQuat q hq 1) i₀ + toMatrixℂ (2 • loheRHS (q i₀) (γ • innerCovApply q (q i₀)))`. -/
theorem nematicLohe_quat_descent_eq_loheRHS_sub_nematic
    {N : ℕ} (K : Coupling (Fin N)) (γ : ℝ)
    (q : Fin N → ℍ) (hq : ∀ i : Fin N, ‖q i‖ = 1)
    (i₀ : Fin N) (hK : ∀ j : Fin N, K i₀ j = K j i₀) :
    let f : ℍ → ℝ :=
      fun x => innerNematicLoheEnergy (Matrix.of (Spine.Kr K)) γ (Function.update q i₀ x)
    let g : ℍ := -(∑ j : Fin N, Spine.Kr K i₀ j • q j) + γ • innerCovApply q (q i₀)
    HasGradientAt f g (q i₀) ∧
    InnerProductSpace.IsConstrainedGradientFor f (q i₀) (InnerProductSpace.projTangent (q i₀) g) ∧
    (∀ t : ℍ, InnerProductSpace.IsConstrainedGradientFor f (q i₀) t →
      -t = coupledLoheDescentField (Spine.Kr K) q i₀ -
            tangentProj (q i₀) (γ • innerCovApply q (q i₀)) ∧
      -t = -coupledLoheGradRHS (Spine.Kr K) q i₀ +
            loheRHS (q i₀) (γ • innerCovApply q (q i₀)) ∧
      Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
        SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
          Quaternion.toMatrixℂ ((2 : ℝ) • loheRHS (q i₀) (γ • innerCovApply q (q i₀)))) := by
  intro f g
  have hN : 0 < N := lt_of_le_of_lt (Nat.zero_le _) i₀.isLt
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hKr_symm : ∀ j : Fin N, Spine.Kr K i₀ j = Spine.Kr K j i₀ := fun j => by
    unfold Spine.Kr; rw [hK j]
  -- Prove `HasGradientAt f g (q i₀)` via `HasFDerivAt` on the finite sums of inner products
  have hgrad : HasGradientAt f g (q i₀) := by
    rw [hasGradientAt_iff_hasFDerivAt]
    -- Helper derivatives of `x ↦ inner ℝ x c`, `x ↦ inner ℝ c x`, and `x ↦ inner ℝ x x`
    have hd_right : ∀ c : ℍ,
        HasFDerivAt (fun x : ℍ => inner ℝ x c) (InnerProductSpace.toDual ℝ ℍ c) (q i₀) := by
      intro c
      have hlin : (fun x : ℍ => inner ℝ x c) = fun x => (InnerProductSpace.toDual ℝ ℍ c) x := by
        funext x; simp [real_inner_comm]
      rw [hlin]
      exact (InnerProductSpace.toDual ℝ ℍ c).hasFDerivAt
    have hd_left : ∀ c : ℍ,
        HasFDerivAt (fun x : ℍ => inner ℝ c x) (InnerProductSpace.toDual ℝ ℍ c) (q i₀) := by
      intro c
      exact (InnerProductSpace.toDual ℝ ℍ c).hasFDerivAt
    have hd_self :
        HasFDerivAt (fun x : ℍ => inner ℝ x x)
          ((2 : ℝ) • InnerProductSpace.toDual ℝ ℍ (q i₀)) (q i₀) := by
      have h1 := (hasFDerivAt_id (q i₀)).inner ℝ (hasFDerivAt_id (q i₀))
      refine h1.congr_fderiv ?_
      ext v
      simp [real_inner_comm v (q i₀)]
      ring
    -- Term 1: derivative of `x ↦ frobInner (Matrix.of (Spine.Kr K)) (innerGram (update q i₀ x))`
    have hd_lin :
        HasFDerivAt
          (fun x : ℍ => frobInner (Matrix.of (Spine.Kr K)) (innerGram (Function.update q i₀ x)))
          (InnerProductSpace.toDual ℝ ℍ ((2 : ℝ) • ∑ j : Fin N, Spine.Kr K i₀ j • q j))
          (q i₀) := by
      unfold frobInner innerGram
      have hpair : ∀ i j : Fin N,
          HasFDerivAt
            (fun x : ℍ => Spine.Kr K i j *
              inner ℝ (Function.update q i₀ x i) (Function.update q i₀ x j))
            (InnerProductSpace.toDual ℝ ℍ
              ((if i = i₀ then Spine.Kr K i₀ j • q j else 0) +
               (if j = i₀ then Spine.Kr K i i₀ • q i else 0)))
            (q i₀) := by
        intro i j
        by_cases hi : i = i₀ <;> by_cases hj : j = i₀
        · rw [hi, hj]
          simp only [Function.update_self, ↓reduceIte]
          convert (hd_self.const_mul (Spine.Kr K i₀ i₀)) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            inner_add_left, real_inner_smul_left, smul_eq_mul]
          ring
        · subst hi
          simp only [Function.update_self, Function.update_of_ne hj, ↓reduceIte, hj, add_zero]
          convert ((hd_right (q j)).const_mul (Spine.Kr K i j)) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            real_inner_smul_left, smul_eq_mul]
        · subst hj
          simp only [Function.update_self, Function.update_of_ne hi, ↓reduceIte, hi, zero_add]
          convert ((hd_left (q i)).const_mul (Spine.Kr K i j)) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            real_inner_smul_left, smul_eq_mul]
        · simp only [Function.update_of_ne hi, Function.update_of_ne hj, hi, hj, ↓reduceIte,
            add_zero, map_zero]
          exact hasFDerivAt_const _ _
      have hsum := HasFDerivAt.fun_sum (u := (Finset.univ : Finset (Fin N)))
        fun i _ => HasFDerivAt.fun_sum (u := (Finset.univ : Finset (Fin N)))
          fun j _ => hpair i j
      convert hsum using 1
      ext v
      simp only [ContinuousLinearMap.sum_apply, InnerProductSpace.toDual_apply_apply,
        real_inner_smul_left, sum_inner, inner_add_left]
      simp_rw [Finset.sum_add_distrib]
      have hs1 : (∑ i : Fin N, ∑ j : Fin N,
            inner ℝ (if i = i₀ then Spine.Kr K i₀ j • q j else 0) v) =
          ∑ j : Fin N, Spine.Kr K i₀ j * inner ℝ (q j) v := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, inner ℝ (if i = i₀ then Spine.Kr K i₀ j • q j else 0) v) =
              if i = i₀ then ∑ j : Fin N, Spine.Kr K i₀ j * inner ℝ (q j) v else 0 := by
          intro i
          by_cases hi : i = i₀
          · subst hi; simp [real_inner_smul_left]
          · simp [hi]
        simp_rw [hrow]
        simp
      have hs2 : (∑ i : Fin N, ∑ j : Fin N,
            inner ℝ (if j = i₀ then Spine.Kr K i i₀ • q i else 0) v) =
          ∑ j : Fin N, Spine.Kr K i₀ j * inner ℝ (q j) v := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, inner ℝ (if j = i₀ then Spine.Kr K i i₀ • q i else 0) v) =
              Spine.Kr K i i₀ * inner ℝ (q i) v := by
          intro i
          have hpt : ∀ j : Fin N,
              inner ℝ (if j = i₀ then Spine.Kr K i i₀ • q i else 0) v =
                if j = i₀ then Spine.Kr K i i₀ * inner ℝ (q i) v else 0 := by
            intro j; by_cases hj : j = i₀ <;> simp [hj, real_inner_smul_left]
          simp_rw [hpt]
          simp
        simp_rw [hrow]
        refine Finset.sum_congr rfl fun j _ => by rw [hKr_symm j]
      rw [hs1, hs2]
      ring
    -- Term 2: derivative of `x ↦ frobSq (innerGram (update q i₀ x))`
    have hd_frob :
        HasFDerivAt
          (fun x : ℍ => frobSq (innerGram (Function.update q i₀ x)))
          (InnerProductSpace.toDual ℝ ℍ ((4 * (N : ℝ)) • innerCovApply q (q i₀)))
          (q i₀) := by
      unfold frobSq innerGram
      have hpair : ∀ i j : Fin N,
          HasFDerivAt
            (fun x : ℍ => (inner ℝ (Function.update q i₀ x i) (Function.update q i₀ x j)) ^ 2)
            (InnerProductSpace.toDual ℝ ℍ
              ((if i = i₀ then (2 * inner ℝ (q j) (q i₀)) • q j else 0) +
               (if j = i₀ then (2 * inner ℝ (q i) (q i₀)) • q i else 0)))
            (q i₀) := by
        intro i j
        by_cases hi : i = i₀ <;> by_cases hj : j = i₀
        · subst hi; subst hj
          simp only [Function.update_self, ↓reduceIte]
          convert (hd_self.pow 2) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            inner_add_left, real_inner_smul_left, smul_eq_mul]
          ring
        · subst hi
          simp only [Function.update_self, Function.update_of_ne hj, ↓reduceIte, hj, add_zero]
          convert ((hd_right (q j)).pow 2) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            real_inner_smul_left, smul_eq_mul, real_inner_comm (q i) (q j)]
          ring
        · subst hj
          simp only [Function.update_self, Function.update_of_ne hi, ↓reduceIte, hi, zero_add]
          convert ((hd_left (q i)).pow 2) using 1
          ext v
          simp only [ContinuousLinearMap.smul_apply, InnerProductSpace.toDual_apply_apply,
            real_inner_smul_left, smul_eq_mul]
          ring
        · simp only [Function.update_of_ne hi, Function.update_of_ne hj, hi, hj, ↓reduceIte,
            add_zero, map_zero]
          exact hasFDerivAt_const _ _
      have hsum := HasFDerivAt.fun_sum (u := (Finset.univ : Finset (Fin N)))
        fun i _ => HasFDerivAt.fun_sum (u := (Finset.univ : Finset (Fin N)))
          fun j _ => hpair i j
      convert hsum using 1
      ext v
      unfold innerCovApply
      simp only [ContinuousLinearMap.sum_apply, InnerProductSpace.toDual_apply_apply,
        real_inner_smul_left, sum_inner, inner_add_left]
      simp_rw [Finset.sum_add_distrib]
      have hs1 : (∑ i : Fin N, ∑ j : Fin N,
            inner ℝ (if i = i₀ then (2 * inner ℝ (q j) (q i₀)) • q j else 0) v) =
          2 * ∑ j : Fin N, inner ℝ (q j) (q i₀) * inner ℝ (q j) v := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, inner ℝ (if i = i₀ then (2 * inner ℝ (q j) (q i₀)) • q j else 0) v) =
              if i = i₀ then 2 * ∑ j : Fin N, inner ℝ (q j) (q i₀) * inner ℝ (q j) v else 0 := by
          intro i
          by_cases hi : i = i₀
          · subst hi
            simp only [↓reduceIte, real_inner_smul_left, Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => by ring
          · simp [hi]
        simp_rw [hrow]
        simp
      have hs2 : (∑ i : Fin N, ∑ j : Fin N,
            inner ℝ (if j = i₀ then (2 * inner ℝ (q i) (q i₀)) • q i else 0) v) =
          2 * ∑ j : Fin N, inner ℝ (q j) (q i₀) * inner ℝ (q j) v := by
        have hrow : ∀ i : Fin N,
            (∑ j : Fin N, inner ℝ (if j = i₀ then (2 * inner ℝ (q i) (q i₀)) • q i else 0) v) =
              2 * (inner ℝ (q i) (q i₀) * inner ℝ (q i) v) := by
          intro i
          have hpt : ∀ j : Fin N,
              inner ℝ (if j = i₀ then (2 * inner ℝ (q i) (q i₀)) • q i else 0) v =
                if j = i₀ then 2 * (inner ℝ (q i) (q i₀) * inner ℝ (q i) v) else 0 := by
            intro j; by_cases hj : j = i₀
            · subst hj; simp [real_inner_smul_left, mul_assoc]
            · simp [hj]
          simp_rw [hpt]
          simp
        simp_rw [hrow, ← Finset.mul_sum]
      rw [hs1, hs2]
      field_simp [hN0]
      ring
    -- Combine Term 1 and Term 2
    have hcomb := (hd_lin.const_mul (-(1 / 2 : ℝ))).add (hd_frob.const_mul (γ / (4 * (N : ℝ))))
    convert hcomb using 1
    ext v
    simp only [g, ContinuousLinearMap.add_apply, ContinuousLinearMap.smul_apply,
      InnerProductSpace.toDual_apply_apply, inner_add_left, inner_neg_left,
      real_inner_smul_left, smul_eq_mul]
    field_simp [hN0]
  have hproj_grad := InnerProductSpace.HasGradientAt.isConstrainedGradient_sphere (hq i₀) hgrad
  refine ⟨hgrad, hproj_grad, fun t ht => ?_⟩
  have ht_eq : t = InnerProductSpace.projTangent (q i₀) g :=
    isConstrainedGradientFor_unique ht hproj_grad
  have hzz : inner ℝ (q i₀) (q i₀) = 1 := by
    rw [real_inner_self_eq_norm_sq, hq i₀]; norm_num
  have ht_expand :
      -t = tangentProj (q i₀) (∑ j : Fin N, Spine.Kr K i₀ j • q j) -
            tangentProj (q i₀) (γ • innerCovApply q (q i₀)) := by
    rw [ht_eq, ← tangentProj_eq_projTangent]
    unfold tangentProj
    simp only [g, inner_add_left, inner_neg_left, neg_smul, add_smul]
    abel
  have h1 :
      -t = coupledLoheDescentField (Spine.Kr K) q i₀ -
            tangentProj (q i₀) (γ • innerCovApply q (q i₀)) := by
    rw [ht_expand]
    unfold coupledLoheDescentField coupledLoheGradField loheVelocity
    simp
  have h2 :
      -t = -coupledLoheGradRHS (Spine.Kr K) q i₀ +
            loheRHS (q i₀) (γ • innerCovApply q (q i₀)) := by
    rw [h1, coupledLoheGradRHS_eq_coupledLoheGradField (Spine.Kr K) q i₀ hzz,
      loheRHS_eq_neg_tangentProj hzz]
    unfold coupledLoheDescentField
    abel
  have h3 :
      Quaternion.toMatrixℂ ((2 : ℝ) • (-t)) =
        SpineSU2.su2Flow K (SpineSU2.ofQuat q hq (fun _ => 1)) i₀ +
          Quaternion.toMatrixℂ ((2 : ℝ) • loheRHS (q i₀) (γ • innerCovApply q (q i₀))) := by
    rw [h2, smul_add, map_add,
      su2Flow_ofQuat_unit_eq_coupledLoheRHS K i₀ hK q hq]
    congr 2
    rw [smul_neg, neg_smul]
  exact ⟨h1, h2, h3⟩

end Family1

/-! ## 2. Family 2 — Spectral Water-Filling, Diffusion Nyström (`t = 1/2`), Fiedler Phase Transition & Rank Ceiling -/

section Family2

/-- **Theorem 2.1 — Existence and Uniqueness of the Spectral Water-Filling Threshold.**
For `0 < N`, any real spectrum `lam : Fin N → ℝ`, and ANY `γ > 0`, there exists a UNIQUE
water-filling threshold `τ : ℝ` solving `∑_m max(λ_m - τ, 0) = γ`, and any solution satisfies
`τ < max_m λ_m`. -/
theorem spectral_waterfilling_threshold_exists_unique
    {N : ℕ} (hN : 0 < N) (lam : Fin N → ℝ) {γ : ℝ} (hγ : 0 < γ) :
    (∃! τ : ℝ, waterfillMass lam τ = γ) ∧
    (∀ τ : ℝ, waterfillMass lam τ = γ →
      ∀ hne : (Finset.univ : Finset (Fin N)).Nonempty, τ < Finset.univ.sup' hne lam) := by
  have hne : (Finset.univ : Finset (Fin N)).Nonempty :=
    ⟨⟨0, hN⟩, Finset.mem_univ _⟩
  set M : ℝ := Finset.univ.sup' hne lam
  obtain ⟨m₀, _, hm₀⟩ := Finset.exists_mem_eq_sup' hne lam
  have hf_M : waterfillMass lam M = 0 := by
    unfold waterfillMass
    refine Finset.sum_eq_zero fun m _ => ?_
    have hle : lam m ≤ M := Finset.le_sup' lam (Finset.mem_univ m)
    exact max_eq_right (by linarith)
  have hf_lo : γ ≤ waterfillMass lam (M - γ) := by
    unfold waterfillMass
    have hsingle := Finset.single_le_sum
      (f := fun m : Fin N => max (lam m - (M - γ)) 0)
      (fun m _ => le_max_right _ _) (Finset.mem_univ m₀)
    have hval : max (lam m₀ - (M - γ)) 0 = γ := by
      rw [← hm₀]
      have : M - (M - γ) = γ := by ring
      rw [this, max_eq_left (le_of_lt hγ)]
    linarith
  have hcont : ContinuousOn (waterfillMass lam) (Set.Icc (M - γ) M) :=
    (waterfillMass_continuous lam).continuousOn
  have hmem : γ ∈ Set.Icc (waterfillMass lam M) (waterfillMass lam (M - γ)) :=
    ⟨by linarith, hf_lo⟩
  obtain ⟨τ, _, hτ_eq⟩ := intermediate_value_Icc' (by linarith : M - γ ≤ M) hcont hmem
  have huniq : ∀ τ' : ℝ, waterfillMass lam τ' = γ → τ' = τ := by
    intro τ' hτ'_eq
    rcases lt_trichotomy τ' τ with hlt | heq | hgt
    · have := waterfillMass_strictAnti_of_pos lam hlt (by linarith)
      linarith
    · exact heq
    · have := waterfillMass_strictAnti_of_pos lam hgt (by linarith)
      linarith
  refine ⟨⟨τ, hτ_eq, huniq⟩, fun τ' hτ'_eq _ => ?_⟩
  by_contra hge
  push Not at hge
  have hle : waterfillMass lam τ' ≤ waterfillMass lam M := waterfillMass_antitone lam hge
  linarith

/-- **Theorem 2.2 — Exact Spectral Water-Filling Global Minimality & Uniqueness on the Spectrahedron.**
For `0 < N`, symmetric `K` (`hK : K.IsHermitian`), `0 < γ`, and water-filling threshold `τ` with
`waterfillMass hK.eigenvalues τ = γ`, let `G* := waterfillGram hK γ τ`. Then:
1. `G*.PosSemidef` and `G*.trace = N`;
2. **Exact Gap Identity** for EVERY matrix `G` with `G.trace = N` (nonnegative when `G.PosSemidef`):
     `E_{NL}(K, γ; G) - E_{NL}(K, γ; G*) = (γ / (4 N)) ‖G - G*‖_F² + (1/2) ∑_m max(τ - λ_m, 0) (u_mᵀ G u_m)`;
3. **Global Optimality & Uniqueness**: for EVERY `G` with `G.PosSemidef` and `G.trace = N`,
     `E_{NL}(K, γ; G*) ≤ E_{NL}(K, γ; G)`,
   with equality IF AND ONLY IF `G = G*`. -/
theorem spectral_waterfilling_global_minimizer
    {N : ℕ} (hN : 0 < N) {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    {γ τ : ℝ} (hγ : 0 < γ) (hτ : waterfillMass hK.eigenvalues τ = γ) :
    let Gstar := waterfillGram hK γ τ
    Gstar.PosSemidef ∧
    Gstar.trace = (N : ℝ) ∧
    (∀ G : Matrix (Fin N) (Fin N) ℝ, G.trace = (N : ℝ) →
      matrixNematicLoheEnergy K γ G - matrixNematicLoheEnergy K γ Gstar =
        (γ / (4 * (N : ℝ))) * frobSq (G - Gstar) +
          (1 / 2 : ℝ) * ∑ m : Fin N,
            max (τ - hK.eigenvalues m) 0 * dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m)) ∧
    (∀ G : Matrix (Fin N) (Fin N) ℝ, G.PosSemidef → G.trace = (N : ℝ) →
      matrixNematicLoheEnergy K γ Gstar ≤ matrixNematicLoheEnergy K γ G ∧
      (matrixNematicLoheEnergy K γ G = matrixNematicLoheEnergy K γ Gstar ↔ G = Gstar)) := by
  intro Gstar
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN0 : (N : ℝ) ≠ 0 := ne_of_gt hNpos
  have hγ0 : γ ≠ 0 := ne_of_gt hγ
  have hσ_nonneg : ∀ m : Fin N, 0 ≤ waterfillSpectrum hK γ τ m := fun m => by
    unfold waterfillSpectrum
    exact mul_nonneg (div_nonneg (le_of_lt hNpos) (le_of_lt hγ)) (le_max_right _ _)
  have hPSD : Gstar.PosSemidef := spectralMatrix_posSemidef hK hσ_nonneg
  have htr_star : Gstar.trace = (N : ℝ) := by
    change Matrix.trace (spectralMatrix hK (waterfillSpectrum hK γ τ)) = (N : ℝ)
    rw [spectralMatrix_trace hK]
    unfold waterfillSpectrum
    rw [← Finset.mul_sum]
    change ((N : ℝ) / γ) * waterfillMass hK.eigenvalues τ = (N : ℝ)
    rw [hτ]
    field_simp [hγ0]
  -- Exact gap identity for arbitrary `G` with `G.trace = N`
  have hgap : ∀ G : Matrix (Fin N) (Fin N) ℝ, G.trace = (N : ℝ) →
      matrixNematicLoheEnergy K γ G - matrixNematicLoheEnergy K γ Gstar =
        (γ / (4 * (N : ℝ))) * frobSq (G - Gstar) +
          (1 / 2 : ℝ) * ∑ m : Fin N,
            max (τ - hK.eigenvalues m) 0 * dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m) := by
    intro G htrG
    set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
    set Gtilde : Matrix (Fin N) (Fin N) ℝ := Uᵀ * G * U
    set σ : Fin N → ℝ := waterfillSpectrum hK γ τ
    have hUU : U * Uᵀ = 1 := unitary_mul_transpose hK
    have hK_conj : Uᵀ * K * U = Matrix.diagonal hK.eigenvalues := by
      conv_lhs => rw [spectral_eq_spectralMatrix hK]
      exact spectralMatrix_conj hK hK.eigenvalues
    have hGs_conj : Uᵀ * Gstar * U = Matrix.diagonal σ :=
      spectralMatrix_conj hK σ
    have htr_tilde : ∑ m : Fin N, Gtilde m m = (N : ℝ) := by
      have h1 : Matrix.trace Gtilde = Matrix.trace G := ortho_conj_trace hUU G
      rw [htrG] at h1
      exact h1
    have hsum_σ : ∑ m : Fin N, σ m = (N : ℝ) := by
      rw [← spectralMatrix_trace hK σ]
      exact htr_star
    -- Complementarity identity for each mode `m`
    have hlam_decomp : ∀ m : Fin N,
        hK.eigenvalues m = τ + (γ / (N : ℝ)) * σ m - max (τ - hK.eigenvalues m) 0 := by
      intro m
      have hmax : (γ / (N : ℝ)) * σ m = max (hK.eigenvalues m - τ) 0 := by
        dsimp only [σ, waterfillSpectrum]
        field_simp [hN0, hγ0]
      rw [hmax]
      rcases le_or_gt (hK.eigenvalues m) τ with hle | hgt
      · rw [max_eq_right (by linarith : hK.eigenvalues m - τ ≤ 0),
          max_eq_left (by linarith : 0 ≤ τ - hK.eigenvalues m)]
        ring
      · rw [max_eq_left (by linarith : 0 ≤ hK.eigenvalues m - τ),
          max_eq_right (by linarith : τ - hK.eigenvalues m ≤ 0)]
        ring
    have hcomp : ∀ m : Fin N, max (τ - hK.eigenvalues m) 0 * σ m = 0 := by
      intro m
      dsimp only [σ, waterfillSpectrum]
      rcases le_or_gt (hK.eigenvalues m) τ with hle | hgt
      · rw [max_eq_right (by linarith : hK.eigenvalues m - τ ≤ 0)]; ring
      · rw [max_eq_right (by linarith : τ - hK.eigenvalues m ≤ 0)]; ring
    -- Compute `frobInner K (G - Gstar)` in the eigenbasis
    have hlin_diff :
        frobInner K G - frobInner K Gstar =
          (γ / (N : ℝ)) * frobInner Gstar (G - Gstar) -
            ∑ m : Fin N, max (τ - hK.eigenvalues m) 0 * Gtilde m m := by
      have h1 : frobInner K G - frobInner K Gstar = frobInner K (G - Gstar) :=
        (frobInner_sub_right K G Gstar).symm
      rw [h1, ← ortho_conj_frobInner hUU K (G - Gstar)]
      have hsub_conj : Uᵀ * (G - Gstar) * U = Gtilde - Matrix.diagonal σ := by
        rw [Matrix.mul_sub, Matrix.sub_mul, hGs_conj]
      rw [hK_conj, hsub_conj, frobInner_diagonal_left]
      have hGs_inner :
          frobInner Gstar (G - Gstar) = ∑ m : Fin N, σ m * (Gtilde m m - σ m) := by
        rw [← ortho_conj_frobInner hUU Gstar (G - Gstar), hGs_conj, hsub_conj,
          frobInner_diagonal_left]
        refine Finset.sum_congr rfl fun m _ => by simp [Matrix.sub_apply]
      rw [hGs_inner]
      have hpt : ∀ m : Fin N,
          hK.eigenvalues m * (Gtilde - Matrix.diagonal σ) m m =
            τ * (Gtilde m m - σ m) +
            (γ / (N : ℝ)) * (σ m * (Gtilde m m - σ m)) -
            max (τ - hK.eigenvalues m) 0 * Gtilde m m := by
        intro m
        simp only [Matrix.sub_apply, Matrix.diagonal_apply_eq]
        conv_lhs => rw [hlam_decomp m]
        have hc := hcomp m
        nlinarith
      simp_rw [hpt, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
      have htr_diff : ∑ m : Fin N, (Gtilde m m - σ m) = 0 := by
        rw [Finset.sum_sub_distrib, htr_tilde, hsum_σ, sub_self]
      rw [htr_diff, mul_zero, zero_add]
    -- Quadratic difference: `frobSq G - frobSq Gstar = frobSq (G - Gstar) + 2 * frobInner Gstar (G - Gstar)`
    have hfrob_diff :
        frobSq G - frobSq Gstar = frobSq (G - Gstar) + 2 * frobInner Gstar (G - Gstar) := by
      have hG : G = Gstar + (G - Gstar) := by abel
      conv_lhs => rw [hG]
      rw [frobSq_add]
      ring
    -- Match `Gtilde m m` to `dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m)`
    have hdiag_match :
        (∑ m : Fin N, max (τ - hK.eigenvalues m) 0 * Gtilde m m) =
          ∑ m : Fin N, max (τ - hK.eigenvalues m) 0 *
            dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m) := by
      refine Finset.sum_congr rfl fun m _ => ?_
      dsimp only [Gtilde, U]
      rw [ortho_diag_entry_eq_quad hK G m]
    unfold matrixNematicLoheEnergy
    have hdiff_E :
        (-(1 / 2 : ℝ) * frobInner K G + (γ / (4 * (N : ℝ))) * frobSq G) -
        (-(1 / 2 : ℝ) * frobInner K Gstar + (γ / (4 * (N : ℝ))) * frobSq Gstar) =
        -(1 / 2 : ℝ) * (frobInner K G - frobInner K Gstar) +
          (γ / (4 * (N : ℝ))) * (frobSq G - frobSq Gstar) := by ring
    rw [hdiff_E, hlin_diff, hfrob_diff, hdiag_match]
    field_simp [hN0]
    ring
  refine ⟨hPSD, htr_star, hgap, fun G hGPSD htrG => ?_⟩
  have hcoef : 0 < γ / (4 * (N : ℝ)) := by positivity
  have hquad_nonneg : ∀ m : Fin N,
      0 ≤ max (τ - hK.eigenvalues m) 0 * dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m) := by
    intro m
    refine mul_nonneg (le_max_right _ _) ?_
    simpa [star_trivial] using hGPSD.dotProduct_mulVec_nonneg (eigenCol hK m)
  have hsum_nonneg :
      0 ≤ ∑ m : Fin N, max (τ - hK.eigenvalues m) 0 *
        dotProduct (eigenCol hK m) (G *ᵥ eigenCol hK m) :=
    Finset.sum_nonneg fun m _ => hquad_nonneg m
  have hg := hgap G htrG
  have hle : matrixNematicLoheEnergy K γ Gstar ≤ matrixNematicLoheEnergy K γ G := by
    have hfrob_nn : 0 ≤ frobSq (G - Gstar) := frobSq_nonneg _
    nlinarith
  refine ⟨hle, ?_⟩
  constructor
  · intro heq
    have hfrob_zero : frobSq (G - Gstar) = 0 := by
      have hfrob_nn : 0 ≤ frobSq (G - Gstar) := frobSq_nonneg _
      nlinarith
    exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hfrob_zero)
  · intro hEq
    rw [hEq]

/-- **Theorem 2.3 — Exact Coincidence: Nematic Lohe ≡ Diffusion Nyström (`t = 1/2`) at `γ = γ_Nys`.**
When `0 < N` and the positive-spectral trace `γ_Nys = ∑_m max(λ_m, 0)` is strictly positive:
1. `τ = 0` solves the water-filling equation `waterfillMass hK.eigenvalues 0 = γ_Nys`;
2. `waterfillGram hK γ_Nys 0 = (N / γ_Nys) • diffusionNystromHalfGram hK`;
3. `(N / γ_Nys) • diffusionNystromHalfGram hK` is the UNIQUE global minimizer of
   `matrixNematicLoheEnergy K γ_Nys` over the trace-`N` PSD spectrahedron;
4. Exact `t = 1/2` Diffusion Nyström feature factorization:
   `diffusionNystromHalfGram hK = Φ * Φᵀ` where `Φ_{im} = √(max(λ_m, 0)) u_m(i)`. -/
theorem nematicLohe_eq_diffusionNystrom_half_at_trace_gamma
    {N : ℕ} (hN : 0 < N) {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    (hpos : 0 < diffusionNystromTrace hK) :
    let γ_Nys := diffusionNystromTrace hK
    let G_Nys := ((N : ℝ) / γ_Nys) • diffusionNystromHalfGram hK
    waterfillMass hK.eigenvalues 0 = γ_Nys ∧
    waterfillGram hK γ_Nys 0 = G_Nys ∧
    G_Nys.PosSemidef ∧
    G_Nys.trace = (N : ℝ) ∧
    (∀ G : Matrix (Fin N) (Fin N) ℝ, G.PosSemidef → G.trace = (N : ℝ) →
      matrixNematicLoheEnergy K γ_Nys G_Nys ≤ matrixNematicLoheEnergy K γ_Nys G ∧
      (matrixNematicLoheEnergy K γ_Nys G = matrixNematicLoheEnergy K γ_Nys G_Nys ↔ G = G_Nys)) ∧
    diffusionNystromHalfGram hK =
      diffusionNystromHalfFeatures hK * (diffusionNystromHalfFeatures hK)ᵀ := by
  intro γ_Nys G_Nys
  have hτ : waterfillMass hK.eigenvalues 0 = γ_Nys := by
    dsimp only [γ_Nys]
    unfold waterfillMass diffusionNystromTrace
    simp only [sub_zero]
  have hGeq : waterfillGram hK γ_Nys 0 = G_Nys := by
    ext i j
    change spectralMatrix hK (waterfillSpectrum hK γ_Nys 0) i j =
      (((N : ℝ) / γ_Nys) • spectralMatrix hK (fun m => max (hK.eigenvalues m) 0)) i j
    rw [spectralMatrix_entry, Matrix.smul_apply, smul_eq_mul, spectralMatrix_entry, Finset.mul_sum]
    refine Finset.sum_congr rfl fun m _ => ?_
    unfold waterfillSpectrum
    simp only [sub_zero]
    ring
  obtain ⟨hPSD, htr, _, hmin⟩ := spectral_waterfilling_global_minimizer hN hK hpos hτ
  rw [hGeq] at hPSD htr hmin
  have hfact : diffusionNystromHalfGram hK =
      diffusionNystromHalfFeatures hK * (diffusionNystromHalfFeatures hK)ᵀ := by
    ext i j
    unfold diffusionNystromHalfGram diffusionNystromHalfFeatures
    rw [spectralMatrix_entry, Matrix.mul_apply]
    refine Finset.sum_congr rfl fun m _ => ?_
    simp only [Matrix.of_apply, Matrix.transpose_apply]
    have hsq : Real.sqrt (max (hK.eigenvalues m) 0) * Real.sqrt (max (hK.eigenvalues m) 0) =
        max (hK.eigenvalues m) 0 := Real.mul_self_sqrt (le_max_right _ _)
    calc
      max (hK.eigenvalues m) 0 * (eigenCol hK m i * eigenCol hK m j)
          = (Real.sqrt (max (hK.eigenvalues m) 0) * Real.sqrt (max (hK.eigenvalues m) 0)) *
              (eigenCol hK m i * eigenCol hK m j) := by rw [hsq]
      _ = Real.sqrt (max (hK.eigenvalues m) 0) * eigenCol hK m i *
            (Real.sqrt (max (hK.eigenvalues m) 0) * eigenCol hK m j) := by ring
  exact ⟨hτ, hGeq, hPSD, htr, hmin, hfact⟩

/-- **Theorem 2.4 — Unconditional Descending Eigenvalue Sorting Permutation.**
Every real spectrum `lam : Fin N → ℝ` admits a permutation `π : Equiv.Perm (Fin N)` such that
`lam ∘ π` is descending (`Antitone (lam ∘ π)`), preserving `waterfillMass` identically. -/
theorem exists_antitone_eigenvalue_perm {N : ℕ} (lam : Fin N → ℝ) :
    ∃ π : Equiv.Perm (Fin N),
      Antitone (lam ∘ π) ∧ ∀ τ : ℝ, waterfillMass (lam ∘ π) τ = waterfillMass lam τ := by
  let π : Equiv.Perm (Fin N) := Fin.revPerm.trans (Tuple.sort lam)
  refine ⟨π, ?_, ?_⟩
  · intro i j hij
    have hrev : Fin.rev j ≤ Fin.rev i := Fin.rev_le_rev.mpr hij
    exact Tuple.monotone_sort lam hrev
  · intro τ
    unfold waterfillMass
    exact Equiv.sum_comp π (fun m => max (lam m - τ) 0)

/-- **Theorem 2.5 — Sharp Spectral Water-Filling Mode Activation Threshold (`γ > γ_crit(k)`).**
For any real spectrum `lam : Fin N → ℝ`, sorting permutation `π` with `Antitone (lam ∘ π)`,
and water-filling threshold `τ` solving `waterfillMass lam τ = γ`:
1. `waterfillMass lam (lam (π k)) = gammaCrit (lam ∘ π) k`;
2. Mode `π k` is strictly active (`0 < max (lam (π k) - τ) 0`) IF AND ONLY IF
   `gammaCrit (lam ∘ π) k < γ`;
3. For `0 < N`, `0 < γ`, and any symmetric matrix `K` (`hK : K.IsHermitian`) with
   `hK.eigenvalues = lam`,
   `0 < waterfillSpectrum hK γ τ (π k) ↔ gammaCrit (hK.eigenvalues ∘ π) k < γ`. -/
theorem waterfilling_mode_activation_iff
    {N : ℕ} (lam : Fin N → ℝ) (π : Equiv.Perm (Fin N)) (hanti : Antitone (lam ∘ π))
    {γ τ : ℝ} (hτ : waterfillMass lam τ = γ) (k : Fin N) :
    waterfillMass lam (lam (π k)) = gammaCrit (lam ∘ π) k ∧
    (0 < max (lam (π k) - τ) 0 ↔ gammaCrit (lam ∘ π) k < γ) ∧
    (0 < N → 0 < γ → ∀ (K : Matrix (Fin N) (Fin N) ℝ) (hK : K.IsHermitian),
      hK.eigenvalues = lam →
      (0 < waterfillSpectrum hK γ τ (π k) ↔ gammaCrit (hK.eigenvalues ∘ π) k < γ)) := by
  have hmass_eq : waterfillMass lam (lam (π k)) = gammaCrit (lam ∘ π) k := by
    unfold waterfillMass gammaCrit
    rw [← Equiv.sum_comp π (fun m => max (lam m - lam (π k)) 0)]
    refine Finset.sum_congr rfl fun m _ => ?_
    by_cases hmk : m < k
    · simp only [hmk, ↓reduceIte, Function.comp_apply]
      have hge : lam (π k) ≤ lam (π m) := hanti (le_of_lt hmk)
      exact max_eq_left (by linarith)
    · simp only [hmk, ↓reduceIte]
      have hle : lam (π m) ≤ lam (π k) := hanti (not_lt.mp hmk)
      exact max_eq_right (by linarith)
  have hiff : 0 < max (lam (π k) - τ) 0 ↔ gammaCrit (lam ∘ π) k < γ := by
    constructor
    · intro hpos
      have hlt : τ < lam (π k) := by
        rcases le_or_gt (lam (π k)) τ with hle | hgt
        · rw [max_eq_right (by linarith)] at hpos; linarith
        · exact hgt
      rw [← hmass_eq, ← hτ]
      unfold waterfillMass
      refine Finset.sum_lt_sum (fun m _ => max_le_max_right 0 (by linarith)) ?_
      refine ⟨π k, Finset.mem_univ (π k), ?_⟩
      rw [sub_self, max_self, max_eq_left (by linarith)]
      linarith
    · intro hgt
      have hlt : τ < lam (π k) := by
        by_contra hge
        push Not at hge
        have := waterfillMass_antitone lam hge
        linarith
      rw [max_eq_left (by linarith)]
      linarith
  refine ⟨hmass_eq, hiff, fun hN hγ K hK hlam => ?_⟩
  unfold waterfillSpectrum
  rw [hlam]
  have hfac : 0 < (N : ℝ) / γ := div_pos (Nat.cast_pos.mpr hN) hγ
  constructor
  · intro hpos
    exact hiff.mp (pos_of_mul_pos_right hpos (le_of_lt hfac))
  · intro hgt
    exact mul_pos hfac (hiff.mpr hgt)

/-- **Theorem 2.6 — Exact γ Rank-Saturation Ceiling (Dimension-Independent PR Hard Cap).**
For `0 < N`, symmetric `K` (`hK : K.IsHermitian`), sorting permutation `π` with
`Antitone (hK.eigenvalues ∘ π)`, `0 < γ`, water-filling threshold `τ`, and any mode index
`k : Fin N` with `0 < k.val` and `γ ≤ gammaCrit (hK.eigenvalues ∘ π) k`:
1. Every mode `π m` with `k ≤ m` is **strictly annihilated**: `waterfillSpectrum hK γ τ (π m) = 0`;
2. The active support `{m : Fin N | 0 < waterfillSpectrum hK γ τ m}` has cardinality `≤ k.val`;
3. The Participation Ratio of the global minimizer `G* = waterfillGram hK γ τ` is hard-capped:
     `participationRatio (waterfillGram hK γ τ) ≤ (k.val : ℝ)`
   (regardless of ambient embedding dimension `D`). -/
theorem nematicLohe_rank_saturation_ceiling
    {N : ℕ} (hN : 0 < N) {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    (π : Equiv.Perm (Fin N)) (hanti : Antitone (hK.eigenvalues ∘ π))
    {γ τ : ℝ} (hγ : 0 < γ) (hτ : waterfillMass hK.eigenvalues τ = γ)
    (k : Fin N) (hk : 0 < k.val) (hγ_le : γ ≤ gammaCrit (hK.eigenvalues ∘ π) k) :
    (∀ m : Fin N, k ≤ m → waterfillSpectrum hK γ τ (π m) = 0) ∧
    (Finset.univ.filter (fun m : Fin N => 0 < waterfillSpectrum hK γ τ m)).card ≤ k.val ∧
    participationRatio (waterfillGram hK γ τ) ≤ (k.val : ℝ) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hτ_ge : hK.eigenvalues (π k) ≤ τ := by
    by_contra hlt
    push Not at hlt
    have hact := (waterfilling_mode_activation_iff hK.eigenvalues π hanti hτ k).2.1
    have hpos : 0 < max (hK.eigenvalues (π k) - τ) 0 := by
      rw [max_eq_left (by linarith)]; linarith
    have := hact.mp hpos
    linarith
  have hzero_tail : ∀ m : Fin N, k ≤ m → waterfillSpectrum hK γ τ (π m) = 0 := by
    intro m hkm
    unfold waterfillSpectrum
    have hle : hK.eigenvalues (π m) ≤ hK.eigenvalues (π k) := hanti hkm
    rw [max_eq_right (by linarith), mul_zero]
  -- Support cardinality `≤ k.val`
  let S : Finset (Fin N) :=
    Finset.univ.filter (fun m : Fin N => 0 < waterfillSpectrum hK γ τ m)
  let S' : Finset (Fin N) :=
    Finset.univ.filter (fun m : Fin N => 0 < waterfillSpectrum hK γ τ (π m))
  let LT : Finset (Fin N) := Finset.univ.filter (fun m : Fin N => m < k)
  have hcard_eq : S.card = S'.card := by
    refine Finset.card_bij (fun m _ => π.symm m) ?_ ?_ ?_
    · intro m hm
      simp only [S, S', Finset.mem_filter, Finset.mem_univ, true_and] at hm ⊢
      simpa using hm
    · intro a _ b _ h; exact π.symm.injective h
    · intro b hb
      refine ⟨π b, ?_, π.symm_apply_apply b⟩
      simp only [S, S', Finset.mem_filter, Finset.mem_univ, true_and] at hb ⊢
      exact hb
  have hsub : S' ⊆ LT := by
    intro m hm
    simp only [S', LT, Finset.mem_filter, Finset.mem_univ, true_and] at hm ⊢
    by_contra hge
    have h0 := hzero_tail m (not_lt.mp hge)
    linarith
  have hcard_LT : LT.card = k.val := by
    have hbij : LT.card = (Finset.range k.val).card := by
      refine Finset.card_bij (fun m _ => m.val) ?_ ?_ ?_
      · intro m hm
        simp only [LT, Finset.mem_filter, Finset.mem_univ, true_and] at hm
        exact Finset.mem_range.mpr hm
      · intro a _ b _ h; exact Fin.ext h
      · intro r hr
        have hrk : r < k.val := Finset.mem_range.mp hr
        refine ⟨⟨r, lt_trans hrk k.isLt⟩, ?_, rfl⟩
        simp only [LT, Finset.mem_filter, Finset.mem_univ, true_and]
        exact hrk
    rw [hbij, Finset.card_range]
  have hcard_le : S.card ≤ k.val := by
    rw [hcard_eq, ← hcard_LT]
    exact Finset.card_le_card hsub
  -- Participation Ratio bound via Cauchy-Schwarz on the `LT` modes
  have hsum_LT : (∑ m ∈ LT, waterfillSpectrum hK γ τ (π m)) = (N : ℝ) := by
    have hfull : (∑ m : Fin N, waterfillSpectrum hK γ τ (π m)) = (N : ℝ) := by
      rw [Equiv.sum_comp π (waterfillSpectrum hK γ τ)]
      have htr := (spectral_waterfilling_global_minimizer hN hK hγ hτ).2.1
      change Matrix.trace (spectralMatrix hK (waterfillSpectrum hK γ τ)) = (N : ℝ) at htr
      rwa [spectralMatrix_trace hK] at htr
    rw [← hfull]
    refine Finset.sum_subset (Finset.subset_univ LT) ?_
    intro m _ hm
    simp only [LT, Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hm
    exact hzero_tail m hm
  have hfrob_ge : (∑ m ∈ LT, (waterfillSpectrum hK γ τ (π m)) ^ 2) =
      frobSq (waterfillGram hK γ τ) := by
    change _ = frobSq (spectralMatrix hK (waterfillSpectrum hK γ τ))
    rw [spectralMatrix_frobSq hK, ← Equiv.sum_comp π (fun m => (waterfillSpectrum hK γ τ m) ^ 2)]
    refine Finset.sum_subset (Finset.subset_univ LT) ?_
    intro m _ hm
    simp only [LT, Finset.mem_filter, Finset.mem_univ, true_and, not_lt] at hm
    rw [hzero_tail m hm]; norm_num
  have hcs := Finset.sum_mul_sq_le_sq_mul_sq LT
    (fun _ => (1 : ℝ)) (fun m => waterfillSpectrum hK γ τ (π m))
  simp only [one_mul, one_pow, Finset.sum_const, nsmul_eq_mul, mul_one, hcard_LT,
    hsum_LT, hfrob_ge] at hcs
  have hfrob_pos : 0 < frobSq (waterfillGram hK γ τ) := by
    have hk_pos : (0 : ℝ) < (k.val : ℝ) := Nat.cast_pos.mpr hk
    nlinarith [sq_pos_of_pos hNpos]
  have htr_eq : (waterfillGram hK γ τ).trace = (N : ℝ) :=
    (spectral_waterfilling_global_minimizer hN hK hγ hτ).2.1
  have hPR : participationRatio (waterfillGram hK γ τ) ≤ (k.val : ℝ) := by
    unfold participationRatio
    rw [htr_eq, div_le_iff₀ hfrob_pos]
    linarith
  exact ⟨hzero_tail, hcard_le, hPR⟩

/-- **Theorem 2.7 — Spectral Characterization of a Connected `d`-Regular Graph with Simple Fiedler Eigenpair.**
For `0 < N`, a `d`-regular weighted graph `w : Fin N → Fin N → ℝ` (`∀ i, ∑ j, w i j = d`) that is
positively connected (`∀ i j, ReflTransGen (0 < w · ·) i j`) and carries a simple Fiedler
eigenpair `IsSimpleFiedlerEigenpair w μ_F v_F`, let `K := Matrix.of w`. Then:
1. `2 ≤ N` and `K.IsHermitian`;
2. Under ANY descending sorting permutation `π` (`Antitone (hK.eigenvalues ∘ π)`):
   - Top eigenvalue `hK.eigenvalues (π ⟨0, hN⟩) = d`, with eigenvector proportional to `1`
     (`∀ i j, eigenCol hK (π 0) i = eigenCol hK (π 0) j`);
   - Second eigenvalue `hK.eigenvalues (π ⟨1, hN2⟩) = d - μ_F`, with eigenvector proportional to `v_F`;
   - Every strictly higher mode `m` (`1 < m.val`) satisfies `hK.eigenvalues (π m) < d - μ_F`;
   - The critical repulsion threshold for mode 2 IS LITERALLY THE FIEDLER VALUE:
     `gammaCrit (hK.eigenvalues ∘ π) ⟨1, hN2⟩ = μ_F`. -/
theorem regular_graph_fiedler_spectrum_characterization
    {N : ℕ} (hN : 0 < N) (w : Fin N → Fin N → ℝ) (d μ_F : ℝ) (v_F : Fin N → ℝ)
    (hreg : ∀ i : Fin N, (∑ j : Fin N, w i j) = d)
    (hconn : ∀ i j : Fin N, Relation.ReflTransGen (fun a b => 0 < w a b) i j)
    (hFiedler : IsSimpleFiedlerEigenpair w μ_F v_F) :
    ∃ (hN2 : 2 ≤ N) (hK : (Matrix.of w).IsHermitian),
      ∀ π : Equiv.Perm (Fin N), Antitone (hK.eigenvalues ∘ π) →
        hK.eigenvalues (π ⟨0, hN⟩) = d ∧
        (∀ i j : Fin N, eigenCol hK (π ⟨0, hN⟩) i = eigenCol hK (π ⟨0, hN⟩) j) ∧
        hK.eigenvalues (π ⟨1, hN2⟩) = d - μ_F ∧
        (∃ c : ℝ, eigenCol hK (π ⟨1, hN2⟩) = c • v_F ∧ c ^ 2 = 1) ∧
        (∀ m : Fin N, 1 < m.val → hK.eigenvalues (π m) < d - μ_F) ∧
        gammaCrit (hK.eigenvalues ∘ π) ⟨1, hN2⟩ = μ_F := by
  rcases hFiedler with
    ⟨hw_symm, hw_nonneg, hvF_eig, hμF_pos, hvF_zero, hvF_norm, hμF_min, hvF_simple⟩
  -- `2 ≤ N` follows because `v_F` sums to `0` and has squared norm `1`
  have hN2 : 2 ≤ N := by
    by_contra hlt
    have hN1 : N = 1 := by omega
    subst hN1
    have h0 : v_F 0 = 0 := by simpa using hvF_zero
    have h1 : (v_F 0) ^ 2 = 1 := by simpa using hvF_norm
    rw [h0] at h1
    norm_num at h1
  let K : Matrix (Fin N) (Fin N) ℝ := Matrix.of w
  have hK : K.IsHermitian := by
    ext i j
    simp [Matrix.conjTranspose_apply, K, hw_symm]
  -- Equivalence: `IsLaplacianEigenpair w μ u ↔ K *ᵥ u = (d - μ) • u`
  have heig_iff : ∀ (μ : ℝ) (u : Fin N → ℝ),
      IsLaplacianEigenpair w μ u ↔ K *ᵥ u = (d - μ) • u := by
    intro μ u
    constructor
    · intro h
      ext i
      have hi := h i
      unfold weightedLaplacianApply at hi
      have hexp : ∑ j : Fin N, w i j * (u i - u j) =
          (∑ j : Fin N, w i j) * u i - ∑ j : Fin N, w i j * u j := by
        simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
      rw [hexp, hreg i] at hi
      simp only [K, mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul]
      linarith
    · intro h i
      have hi := congrFun h i
      simp only [K, mulVec, dotProduct, Matrix.of_apply, Pi.smul_apply, smul_eq_mul] at hi
      unfold weightedLaplacianApply
      have hexp : ∑ j : Fin N, w i j * (u i - u j) =
          (∑ j : Fin N, w i j) * u i - ∑ j : Fin N, w i j * u j := by
        simp_rw [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul]
      rw [hexp, hreg i]
      linarith
  -- Every eigenpair `eigenCol hK m` has Laplacian eigenvalue `μ_m = d - λ_m ≥ 0`
  have hlap_col : ∀ m : Fin N,
      IsLaplacianEigenpair w (d - hK.eigenvalues m) (eigenCol hK m) := by
    intro m
    rw [heig_iff]
    simpa [sub_sub_cancel] using eigenCol_mulVec hK m
  have hμ_nonneg : ∀ m : Fin N, 0 ≤ d - hK.eigenvalues m := by
    intro m
    have hdir_nn : 0 ≤ couplingDirichletEnergy w (eigenCol hK m) :=
      couplingDirichletEnergy_nonneg w (eigenCol hK m) hw_nonneg
    have hdir_eq :
        couplingDirichletEnergy w (eigenCol hK m) =
          ∑ i : Fin N, eigenCol hK m i * weightedLaplacianApply w (eigenCol hK m) i := by
      have h1 := couplingDirichletEnergy_eq_inner_vectorLaplacian w hw_symm (eigenCol hK m)
      rw [h1]
      refine Finset.sum_congr rfl fun i _ => ?_
      unfold vectorLaplacianApply weightedLaplacianApply
      simp only [RCLike.inner_apply, conj_trivial, smul_eq_mul, mul_comm (eigenCol hK m i)]
    have hquad :
        ∑ i : Fin N, eigenCol hK m i * weightedLaplacianApply w (eigenCol hK m) i =
          (d - hK.eigenvalues m) * ∑ i : Fin N, (eigenCol hK m i) ^ 2 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      rw [hlap_col m i]
      ring
    have hnorm : ∑ i : Fin N, (eigenCol hK m i) ^ 2 = 1 := by
      have h1 := eigenCol_dot_eigenCol hK m m
      simpa [dotProduct, sq] using h1
    rw [hnorm, mul_one] at hquad
    linarith
  have hcol_const_of_eq_d : ∀ m : Fin N, hK.eigenvalues m = d →
      ∀ i j : Fin N, eigenCol hK m i = eigenCol hK m j := by
    intro m hmd
    have hdir_zero : couplingDirichletEnergy w (eigenCol hK m) = 0 := by
      have h1 := couplingDirichletEnergy_eq_inner_vectorLaplacian w hw_symm (eigenCol hK m)
      rw [h1]
      refine Finset.sum_eq_zero fun i _ => ?_
      have hlap := hlap_col m i
      rw [hmd, sub_self, zero_mul] at hlap
      unfold vectorLaplacianApply
      have hsum0 : ∑ j : Fin N, w i j * (eigenCol hK m i - eigenCol hK m j) = 0 := hlap
      simp only [RCLike.inner_apply, conj_trivial, smul_eq_mul, hsum0, zero_mul]
    exact couplingDirichletEnergy_eq_zero_consensus_of_connected w (eigenCol hK m)
      hw_nonneg hdir_zero hconn
  -- Every `m` with `λ_m < d` satisfies `λ_m ≤ d - μ_F`
  have hle_second : ∀ m : Fin N, hK.eigenvalues m < d → hK.eigenvalues m ≤ d - μ_F := by
    intro m hlt
    have hpos : 0 < d - hK.eigenvalues m := by linarith
    have hge := hμF_min (d - hK.eigenvalues m) (eigenCol hK m) (hlap_col m) (eigenCol_ne_zero hK m) hpos
    linarith
  -- Existence of an index `m₀` with `hK.eigenvalues m₀ = d` (because `K *ᵥ 1 = d • 1`)
  have hex_d : ∃ m₀ : Fin N, hK.eigenvalues m₀ = d := by
    by_contra hno
    push Not at hno
    have hlt_all : ∀ m : Fin N, hK.eigenvalues m < d := fun m =>
      lt_of_le_of_ne (by linarith [hμ_nonneg m]) (hno m)
    -- `1` is a nonzero eigenvector with eigenvalue `d`, contradicting `λ_m < d`
    have hone_eig : K *ᵥ (fun _ : Fin N => (1 : ℝ)) = d • (fun _ : Fin N => (1 : ℝ)) := by
      have h0 : K *ᵥ (fun _ : Fin N => (1 : ℝ)) = (d - 0) • (fun _ : Fin N => (1 : ℝ)) := by
        rw [← heig_iff 0]
        intro i; unfold weightedLaplacianApply; simp
      simpa using h0
    have hzero : ∀ m : Fin N, dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) = 0 := by
      intro m
      have h1 : dotProduct (eigenCol hK m) (K *ᵥ (fun _ : Fin N => (1 : ℝ))) =
          d * dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) := by
        rw [hone_eig, dotProduct_smul, smul_eq_mul]
      have h2 : dotProduct (eigenCol hK m) (K *ᵥ (fun _ : Fin N => (1 : ℝ))) =
          hK.eigenvalues m * dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) := by
        have hKtr : Kᵀ = K := by ext i j; simp [K, hw_symm]
        have hsym : (fun _ : Fin N => (1 : ℝ)) ⬝ᵥ (K *ᵥ eigenCol hK m) =
            (eigenCol hK m ᵥ* K) ⬝ᵥ (fun _ : Fin N => (1 : ℝ)) := by
          rw [dotProduct_comm]
          congr 1
          calc
            K *ᵥ eigenCol hK m = Kᵀ *ᵥ eigenCol hK m := by rw [hKtr]
            _ = eigenCol hK m ᵥ* K := Matrix.mulVec_transpose K (eigenCol hK m)
        rw [Matrix.dotProduct_mulVec, ← hsym, eigenCol_mulVec hK m, dotProduct_smul,
          smul_eq_mul, dotProduct_comm]
      have hne : d - hK.eigenvalues m ≠ 0 := ne_of_gt (by linarith [hlt_all m])
      have hmul : (d - hK.eigenvalues m) * dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) = 0 := by
        linarith
      exact (mul_eq_zero.mp hmul).resolve_left hne
    -- Contradiction: `Uᵀ *ᵥ 1 = 0`, hence `1 = U *ᵥ (Uᵀ *ᵥ 1) = 0`
    set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
    have hUt1 : Uᵀ *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 := by
      ext m
      simpa [mulVec, dotProduct, Matrix.transpose_apply, eigenCol, U] using hzero m
    have h1eq0 : (fun _ : Fin N => (1 : ℝ)) = 0 := by
      calc
        (fun _ : Fin N => (1 : ℝ)) = (1 : Matrix (Fin N) (Fin N) ℝ) *ᵥ (fun _ => 1) :=
            (Matrix.one_mulVec _).symm
        _ = (U * Uᵀ) *ᵥ (fun _ => 1) := by rw [unitary_mul_transpose hK]
        _ = U *ᵥ (Uᵀ *ᵥ (fun _ => 1)) := (Matrix.mulVec_mulVec _ _ _).symm
        _ = 0 := by rw [hUt1, Matrix.mulVec_zero]
    have := congrFun h1eq0 ⟨0, hN⟩
    norm_num at this
  -- Uniqueness of the `d`-eigenvalue index `m₀` (two orthogonal constant unit vectors are impossible)
  have huniq_d : ∀ m₁ m₂ : Fin N, hK.eigenvalues m₁ = d → hK.eigenvalues m₂ = d → m₁ = m₂ := by
    intro m₁ m₂ hm₁ hm₂
    by_contra hne
    have horth := eigenCol_dot_eigenCol hK m₁ m₂
    simp only [hne, ↓reduceIte] at horth
    have hc1 := hcol_const_of_eq_d m₁ hm₁
    have hc2 := hcol_const_of_eq_d m₂ hm₂
    have hprod : dotProduct (eigenCol hK m₁) (eigenCol hK m₂) =
        (N : ℝ) * (eigenCol hK m₁ ⟨0, hN⟩ * eigenCol hK m₂ ⟨0, hN⟩) := by
      unfold dotProduct
      have hpt : ∀ i : Fin N, eigenCol hK m₁ i * eigenCol hK m₂ i =
          eigenCol hK m₁ ⟨0, hN⟩ * eigenCol hK m₂ ⟨0, hN⟩ := fun i => by
        rw [hc1 i ⟨0, hN⟩, hc2 i ⟨0, hN⟩]
      simp_rw [hpt]
      simp
    rw [hprod] at horth
    have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
    rcases mul_eq_zero.mp ((mul_eq_zero.mp horth).resolve_left hN0) with hz1 | hz2
    · apply eigenCol_ne_zero hK m₁
      ext i; rw [hc1 i ⟨0, hN⟩, hz1]; rfl
    · apply eigenCol_ne_zero hK m₂
      ext i; rw [hc2 i ⟨0, hN⟩, hz2]; rfl
  -- Existence of an index `mF` with `hK.eigenvalues mF = d - μ_F`
  have hex_F : ∃ mF : Fin N, hK.eigenvalues mF = d - μ_F := by
    by_contra hno
    push Not at hno
    have hvF_K : K *ᵥ v_F = (d - μ_F) • v_F := (heig_iff μ_F v_F).mp hvF_eig
    have hzero : ∀ m : Fin N, dotProduct (eigenCol hK m) v_F = 0 := by
      intro m
      have h1 : dotProduct (eigenCol hK m) (K *ᵥ v_F) =
          (d - μ_F) * dotProduct (eigenCol hK m) v_F := by
        rw [hvF_K, dotProduct_smul, smul_eq_mul]
      have h2 : dotProduct (eigenCol hK m) (K *ᵥ v_F) =
          hK.eigenvalues m * dotProduct (eigenCol hK m) v_F := by
        have hKtr : Kᵀ = K := by ext i j; simp [K, hw_symm]
        have hsym : v_F ⬝ᵥ (K *ᵥ eigenCol hK m) = (eigenCol hK m ᵥ* K) ⬝ᵥ v_F := by
          rw [dotProduct_comm]
          congr 1
          calc
            K *ᵥ eigenCol hK m = Kᵀ *ᵥ eigenCol hK m := by rw [hKtr]
            _ = eigenCol hK m ᵥ* K := Matrix.mulVec_transpose K (eigenCol hK m)
        rw [Matrix.dotProduct_mulVec, ← hsym, eigenCol_mulVec hK m, dotProduct_smul,
          smul_eq_mul, dotProduct_comm]
      have hne : (d - μ_F) - hK.eigenvalues m ≠ 0 := sub_ne_zero.mpr (Ne.symm (hno m))
      have hmul : ((d - μ_F) - hK.eigenvalues m) * dotProduct (eigenCol hK m) v_F = 0 := by
        linarith
      exact (mul_eq_zero.mp hmul).resolve_left hne
    set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
    have hUtv : Uᵀ *ᵥ v_F = 0 := by
      ext m
      simpa [mulVec, dotProduct, Matrix.transpose_apply, eigenCol, U] using hzero m
    have hv0 : v_F = 0 := by
      calc
        v_F = (1 : Matrix (Fin N) (Fin N) ℝ) *ᵥ v_F := (Matrix.one_mulVec _).symm
        _ = (U * Uᵀ) *ᵥ v_F := by rw [unitary_mul_transpose hK]
        _ = U *ᵥ (Uᵀ *ᵥ v_F) := (Matrix.mulVec_mulVec _ _ _).symm
        _ = 0 := by rw [hUtv, Matrix.mulVec_zero]
    rw [hv0] at hvF_norm
    simp at hvF_norm
  -- Uniqueness of the `(d - μ_F)`-eigenvalue index (by simplicity of `v_F`)
  have huniq_F : ∀ m₁ m₂ : Fin N,
      hK.eigenvalues m₁ = d - μ_F → hK.eigenvalues m₂ = d - μ_F → m₁ = m₂ := by
    intro m₁ m₂ hm₁ hm₂
    by_contra hne
    have horth := eigenCol_dot_eigenCol hK m₁ m₂
    simp only [hne, ↓reduceIte] at horth
    obtain ⟨c₁, hc₁⟩ := hvF_simple (eigenCol hK m₁) (by simpa [hm₁] using hlap_col m₁)
    obtain ⟨c₂, hc₂⟩ := hvF_simple (eigenCol hK m₂) (by simpa [hm₂] using hlap_col m₂)
    have hprod : dotProduct (eigenCol hK m₁) (eigenCol hK m₂) = c₁ * c₂ := by
      rw [hc₁, hc₂, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul]
      have hvv : dotProduct v_F v_F = 1 := by simpa [dotProduct, sq] using hvF_norm
      rw [hvv]; ring
    rw [hprod] at horth
    rcases mul_eq_zero.mp horth with hz1 | hz2
    · apply eigenCol_ne_zero hK m₁; rw [hc₁, hz1, zero_smul]
    · apply eigenCol_ne_zero hK m₂; rw [hc₂, hz2, zero_smul]
  -- Assemble all conclusions for ANY descending sorting permutation `π`
  refine ⟨hN2, hK, fun π hanti => ?_⟩
  obtain ⟨m₀, hm₀⟩ := hex_d
  obtain ⟨mF, hmF⟩ := hex_F
  have htop : hK.eigenvalues (π ⟨0, hN⟩) = d := by
    have hle : hK.eigenvalues (π ⟨0, hN⟩) ≤ d := by linarith [hμ_nonneg (π ⟨0, hN⟩)]
    have hge : d ≤ hK.eigenvalues (π ⟨0, hN⟩) := by
      rw [← hm₀]
      have h0le : (⟨0, hN⟩ : Fin N) ≤ π.symm m₀ := Nat.zero_le _
      simpa using hanti h0le
    linarith
  have h0_eq_m0 : π ⟨0, hN⟩ = m₀ := huniq_d _ _ htop hm₀
  have hF_ne_0 : π.symm mF ≠ ⟨0, hN⟩ := by
    intro heq
    have : mF = m₀ := by
      have := congrArg π heq
      simpa [h0_eq_m0] using this
    rw [this] at hmF
    linarith
  have h1_le_F : (⟨1, hN2⟩ : Fin N) ≤ π.symm mF := by
    change 1 ≤ (π.symm mF).val
    have hne0 : (π.symm mF).val ≠ 0 := fun h0 => hF_ne_0 (Fin.ext h0)
    omega
  have hsec_lt_d : hK.eigenvalues (π ⟨1, hN2⟩) < d := by
    have hne : π ⟨1, hN2⟩ ≠ π ⟨0, hN⟩ := fun h => by
      have := π.injective h
      have := congrArg Fin.val this
      simp at this
    have hne_d : hK.eigenvalues (π ⟨1, hN2⟩) ≠ d := fun heq =>
      hne (huniq_d _ _ heq htop)
    exact lt_of_le_of_ne (by linarith [hμ_nonneg (π ⟨1, hN2⟩)]) hne_d
  have hsec : hK.eigenvalues (π ⟨1, hN2⟩) = d - μ_F := by
    have hle := hle_second (π ⟨1, hN2⟩) hsec_lt_d
    have hge : d - μ_F ≤ hK.eigenvalues (π ⟨1, hN2⟩) := by
      rw [← hmF]
      simpa using hanti h1_le_F
    linarith
  have hvF_col : ∃ c : ℝ, eigenCol hK (π ⟨1, hN2⟩) = c • v_F ∧ c ^ 2 = 1 := by
    obtain ⟨c, hc⟩ := hvF_simple (eigenCol hK (π ⟨1, hN2⟩)) (by simpa [hsec] using hlap_col (π ⟨1, hN2⟩))
    have hnorm : dotProduct (eigenCol hK (π ⟨1, hN2⟩)) (eigenCol hK (π ⟨1, hN2⟩)) = 1 := by
      simpa using eigenCol_dot_eigenCol hK (π ⟨1, hN2⟩) (π ⟨1, hN2⟩)
    rw [hc, smul_dotProduct, dotProduct_smul, smul_eq_mul, smul_eq_mul] at hnorm
    have hvv : dotProduct v_F v_F = 1 := by simpa [dotProduct, sq] using hvF_norm
    rw [hvv] at hnorm
    exact ⟨c, hc, by nlinarith⟩
  have hrest : ∀ m : Fin N, 1 < m.val → hK.eigenvalues (π m) < d - μ_F := by
    intro m hm
    have hle : hK.eigenvalues (π m) ≤ d - μ_F := by
      rw [← hsec]
      exact hanti (show (⟨1, hN2⟩ : Fin N) ≤ m from Nat.le_of_lt hm)
    have hne : hK.eigenvalues (π m) ≠ d - μ_F := by
      intro heq
      have hmeq : π m = π ⟨1, hN2⟩ := huniq_F _ _ heq hsec
      have := congrArg Fin.val (π.injective hmeq)
      simp at this
      omega
    exact lt_of_le_of_ne hle hne
  have hcrit : gammaCrit (hK.eigenvalues ∘ π) ⟨1, hN2⟩ = μ_F := by
    unfold gammaCrit
    have hpt : ∀ m : Fin N,
        (if m < (⟨1, hN2⟩ : Fin N) then (hK.eigenvalues ∘ π) m - (hK.eigenvalues ∘ π) ⟨1, hN2⟩ else 0) =
          if m = ⟨0, hN⟩ then μ_F else 0 := by
      intro m
      by_cases hm : m = ⟨0, hN⟩
      · subst hm
        have hlt : (⟨0, hN⟩ : Fin N) < ⟨1, hN2⟩ := by change 0 < 1; omega
        simp only [hlt, ↓reduceIte, Function.comp_apply, htop, hsec]
        ring
      · have hnotlt : ¬ (m < (⟨1, hN2⟩ : Fin N)) := by
          intro hlt
          apply hm
          apply Fin.ext
          change m.val < 1 at hlt
          dsimp
          omega
        simp [hm, hnotlt]
    simp_rw [hpt]
    simp
  exact ⟨htop, hcol_const_of_eq_d (π ⟨0, hN⟩) htop, hsec, hvF_col, hrest, hcrit⟩

/-- **Theorem 2.8 — Fiedler Phase Transition (`γ_crit = μ_F`) and Rank-1 Synchronization Collapse.**
On any connected `d`-regular graph `w` with simple Fiedler eigenpair `IsSimpleFiedlerEigenpair w μ_F v_F`
and coupling `K = Matrix.of w` (`hK : K.IsHermitian`):
1. **Rank-1 Collapse Regime (`0 < γ ≤ μ_F`)**: `τ = d - γ` solves the water-filling equation, and
   `waterfillGram hK γ (d - γ)` equals the rank-1 consensus Gram matrix
   `Matrix.of (fun _ _ => (1 : ℝ))` with `participationRatio = 1` (hence by Theorem 2.2,
   `spectral_waterfilling_global_minimizer`, rank-1 consensus is the unique spectrahedron global
   minimizer of `matrixNematicLoheEnergy K γ`);
2. **Fiedler Symmetry-Breaking Regime (`γ > μ_F`)**: for the water-filling threshold `τ`,
   BOTH the constant mode and the Fiedler mode are strictly active (`0 < σ*_0`, `0 < σ*_Fiedler`),
   `1 < participationRatio (waterfillGram hK γ τ)`, and `waterfillGram hK γ τ` achieves strictly
   lower Nematic Lohe energy than rank-1 consensus `Matrix.of (fun _ _ => 1)`. -/
theorem fiedler_bifurcation_threshold_and_rank1_collapse
    {N : ℕ} (hN : 0 < N) (w : Fin N → Fin N → ℝ) (d μ_F : ℝ) (v_F : Fin N → ℝ)
    (hreg : ∀ i : Fin N, (∑ j : Fin N, w i j) = d)
    (hconn : ∀ i j : Fin N, Relation.ReflTransGen (fun a b => 0 < w a b) i j)
    (hFiedler : IsSimpleFiedlerEigenpair w μ_F v_F)
    (hK : (Matrix.of w).IsHermitian) :
    (∀ γ : ℝ, 0 < γ → γ ≤ μ_F →
      waterfillMass hK.eigenvalues (d - γ) = γ ∧
      waterfillGram hK γ (d - γ) = Matrix.of (fun _ _ => (1 : ℝ)) ∧
      participationRatio (waterfillGram hK γ (d - γ)) = 1) ∧
    (∀ γ τ : ℝ, μ_F < γ → waterfillMass hK.eigenvalues τ = γ →
      ∃ m₀ mF : Fin N,
        m₀ ≠ mF ∧
        hK.eigenvalues m₀ = d ∧
        hK.eigenvalues mF = d - μ_F ∧
        0 < waterfillSpectrum hK γ τ m₀ ∧
        0 < waterfillSpectrum hK γ τ mF ∧
        1 < participationRatio (waterfillGram hK γ τ) ∧
        matrixNematicLoheEnergy (Matrix.of w) γ (waterfillGram hK γ τ) <
          matrixNematicLoheEnergy (Matrix.of w) γ (Matrix.of (fun _ _ => (1 : ℝ)))) := by
  obtain ⟨hN2, hK', hspec⟩ :=
    regular_graph_fiedler_spectrum_characterization hN w d μ_F v_F hreg hconn hFiedler
  cases Subsingleton.elim hK' hK
  obtain ⟨π, hanti, _⟩ := exists_antitone_eigenvalue_perm hK.eigenvalues
  obtain ⟨htop, hconst0, hsec, _, hrest, hcrit⟩ := hspec π hanti
  have hμF_pos : 0 < μ_F := hFiedler.2.2.2.1
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN0 : (N : ℝ) ≠ 0 := ne_of_gt hNpos
  -- Norm squared of the constant eigenvector entry equals `1 / N`
  have hc0_sq : (eigenCol hK (π ⟨0, hN⟩) ⟨0, hN⟩) ^ 2 = 1 / (N : ℝ) := by
    have hnorm := eigenCol_dot_eigenCol hK (π ⟨0, hN⟩) (π ⟨0, hN⟩)
    simp only [↓reduceIte, dotProduct] at hnorm
    have hpt : ∀ i : Fin N,
        eigenCol hK (π ⟨0, hN⟩) i * eigenCol hK (π ⟨0, hN⟩) i =
          (eigenCol hK (π ⟨0, hN⟩) ⟨0, hN⟩) ^ 2 := fun i => by
      rw [hconst0 i ⟨0, hN⟩, sq]
    simp_rw [hpt] at hnorm
    simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul] at hnorm
    field_simp [hN0]
    linarith
  -- Every mode `m ≠ ⟨0, hN⟩` has `λ(π m) ≤ d - μ_F`
  have hle_tail : ∀ m : Fin N, m ≠ ⟨0, hN⟩ → hK.eigenvalues (π m) ≤ d - μ_F := by
    intro m hm
    have hm1 : (⟨1, hN2⟩ : Fin N) ≤ m := by
      change 1 ≤ m.val
      have : m.val ≠ 0 := fun h0 => hm (Fin.ext h0)
      omega
    rw [← hsec]
    exact hanti hm1
  constructor
  · -- Regime 1: `0 < γ ≤ μ_F`
    intro γ hγ hγ_le
    have hmass : waterfillMass hK.eigenvalues (d - γ) = γ := by
      unfold waterfillMass
      rw [← Equiv.sum_comp π (fun m => max (hK.eigenvalues m - (d - γ)) 0)]
      have hpt : ∀ m : Fin N,
          max (hK.eigenvalues (π m) - (d - γ)) 0 = if m = ⟨0, hN⟩ then γ else 0 := by
        intro m
        by_cases hm : m = ⟨0, hN⟩
        · subst hm
          rw [htop]
          simp only [↓reduceIte]
          have : d - (d - γ) = γ := by ring
          rw [this, max_eq_left (le_of_lt hγ)]
        · simp only [hm, ↓reduceIte]
          have := hle_tail m hm
          exact max_eq_right (by linarith)
      simp_rw [hpt]
      simp
    have hGram : waterfillGram hK γ (d - γ) = Matrix.of (fun _ _ => (1 : ℝ)) := by
      ext i j
      unfold waterfillGram
      rw [spectralMatrix_entry, ← Equiv.sum_comp π]
      have hpt : ∀ m : Fin N,
          waterfillSpectrum hK γ (d - γ) (π m) *
              (eigenCol hK (π m) i * eigenCol hK (π m) j) =
            if m = ⟨0, hN⟩ then (1 : ℝ) else 0 := by
        intro m
        by_cases hm : m = ⟨0, hN⟩
        · subst hm
          simp only [↓reduceIte]
          unfold waterfillSpectrum
          rw [htop]
          have hsub : d - (d - γ) = γ := by ring
          rw [hsub, max_eq_left (le_of_lt hγ), hconst0 i ⟨0, hN⟩, hconst0 j ⟨0, hN⟩, ← sq, hc0_sq]
          field_simp [hN0, ne_of_gt hγ]
        · simp only [hm, ↓reduceIte]
          unfold waterfillSpectrum
          have := hle_tail m hm
          rw [max_eq_right (by linarith), mul_zero, zero_mul]
      simp_rw [hpt]
      simp
    have hPR : participationRatio (waterfillGram hK γ (d - γ)) = 1 := by
      rw [hGram]
      unfold participationRatio frobSq
      have htr : Matrix.trace (Matrix.of (fun _ _ : Fin N => (1 : ℝ))) = (N : ℝ) := by
        simp [Matrix.trace]
      have hfr : (∑ _i : Fin N, ∑ _j : Fin N, ((1 : ℝ) ^ 2)) = (N : ℝ) ^ 2 := by
        simp only [one_pow, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
          mul_one]
        ring
      rw [htr]
      change (N : ℝ) ^ 2 / (∑ _i : Fin N, ∑ _j : Fin N, ((1 : ℝ) ^ 2)) = 1
      rw [hfr, div_self (pow_ne_zero 2 hN0)]
    exact ⟨hmass, hGram, hPR⟩
  · -- Regime 2: `γ > μ_F`
    intro γ τ hγ_gt hτ
    have hγ_pos : 0 < γ := lt_trans hμF_pos hγ_gt
    have hact1 := (waterfilling_mode_activation_iff hK.eigenvalues π hanti hτ ⟨1, hN2⟩).2.1
    have hmax1 : 0 < max (hK.eigenvalues (π ⟨1, hN2⟩) - τ) 0 := hact1.mpr (by rw [hcrit]; exact hγ_gt)
    have hτ_lt_sec : τ < d - μ_F := by
      rw [hsec] at hmax1
      rcases le_or_gt (d - μ_F) τ with hle | hgt
      · rw [max_eq_right (by linarith)] at hmax1; linarith
      · exact hgt
    have hσ0_pos : 0 < waterfillSpectrum hK γ τ (π ⟨0, hN⟩) := by
      unfold waterfillSpectrum
      rw [htop, max_eq_left (by linarith)]
      have : 0 < d - τ := by linarith
      positivity
    have hσ1_pos : 0 < waterfillSpectrum hK γ τ (π ⟨1, hN2⟩) := by
      unfold waterfillSpectrum
      exact mul_pos (div_pos hNpos hγ_pos) hmax1
    have hne01 : π ⟨0, hN⟩ ≠ π ⟨1, hN2⟩ := fun h => by
      have := congrArg Fin.val (π.injective h)
      simp at this
    -- Since two distinct modes are strictly positive and all modes are `≥ 0`, `PR > 1`
    have hσ_nn : ∀ m : Fin N, 0 ≤ waterfillSpectrum hK γ τ m := fun m => by
      unfold waterfillSpectrum
      exact mul_nonneg (div_nonneg (le_of_lt hNpos) (le_of_lt hγ_pos)) (le_max_right _ _)
    have hsum_σ : ∑ m : Fin N, waterfillSpectrum hK γ τ m = (N : ℝ) := by
      have htr := (spectral_waterfilling_global_minimizer hN hK hγ_pos hτ).2.1
      change Matrix.trace (spectralMatrix hK (waterfillSpectrum hK γ τ)) = (N : ℝ) at htr
      rwa [spectralMatrix_trace hK] at htr
    have hsq_lt : (∑ m : Fin N, (waterfillSpectrum hK γ τ m) ^ 2) < (N : ℝ) ^ 2 := by
      rw [← hsum_σ, sq]
      have hexp :
          (∑ m : Fin N, waterfillSpectrum hK γ τ m) * (∑ k : Fin N, waterfillSpectrum hK γ τ k) =
            (∑ m : Fin N, (waterfillSpectrum hK γ τ m) ^ 2) +
            ∑ m : Fin N, ∑ k : Fin N,
              if m = k then (0 : ℝ) else waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k := by
        rw [Finset.sum_mul]
        simp_rw [Finset.mul_sum]
        have hpt : ∀ m k : Fin N,
            waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k =
              (if m = k then (waterfillSpectrum hK γ τ m) ^ 2 else 0) +
              (if m = k then 0 else waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k) := by
          intro m k
          by_cases hmk : m = k
          · subst hmk; simp only [↓reduceIte, add_zero, sq]
          · simp only [hmk, ↓reduceIte, zero_add]
        have hstep :
            (∑ m : Fin N, ∑ k : Fin N, waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k) =
              ∑ m : Fin N, ∑ k : Fin N,
                ((if m = k then (waterfillSpectrum hK γ τ m) ^ 2 else 0) +
                 (if m = k then 0 else waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k)) :=
          Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun k _ => hpt m k
        rw [hstep]
        simp_rw [Finset.sum_add_distrib]
        congr 1
        refine Finset.sum_congr rfl fun m _ => by
          simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
      rw [hexp]
      have hcross_pos :
          0 < ∑ m : Fin N, ∑ k : Fin N,
            if m = k then (0 : ℝ) else waterfillSpectrum hK γ τ m * waterfillSpectrum hK γ τ k := by
        refine Finset.sum_pos' (fun m _ => Finset.sum_nonneg fun k _ => ?_) ?_
        · split_ifs
          · exact le_rfl
          · exact mul_nonneg (hσ_nn m) (hσ_nn k)
        · refine ⟨π ⟨0, hN⟩, Finset.mem_univ _, ?_⟩
          refine Finset.sum_pos' (fun k _ => ?_) ?_
          · split_ifs
            · exact le_rfl
            · exact mul_nonneg (hσ_nn _) (hσ_nn k)
          · refine ⟨π ⟨1, hN2⟩, Finset.mem_univ _, ?_⟩
            simp only [hne01, ↓reduceIte]
            exact mul_pos hσ0_pos hσ1_pos
      linarith
    have hfrob_eq : frobSq (waterfillGram hK γ τ) =
        ∑ m : Fin N, (waterfillSpectrum hK γ τ m) ^ 2 :=
      spectralMatrix_frobSq hK (waterfillSpectrum hK γ τ)
    have hfrob_pos : 0 < frobSq (waterfillGram hK γ τ) := by
      rw [hfrob_eq]
      refine Finset.sum_pos' (fun m _ => sq_nonneg _) ⟨π ⟨0, hN⟩, Finset.mem_univ _, sq_pos_of_pos hσ0_pos⟩
    have hPR_gt : 1 < participationRatio (waterfillGram hK γ τ) := by
      unfold participationRatio
      have htr := (spectral_waterfilling_global_minimizer hN hK hγ_pos hτ).2.1
      rw [htr, one_lt_div hfrob_pos, hfrob_eq]
      exact hsq_lt
    -- Strict energy improvement over rank-1 consensus `J = Matrix.of (fun _ _ => 1)`
    have hJ_PSD : (Matrix.of (fun _ _ : Fin N => (1 : ℝ))).PosSemidef := by
      have h1 : Matrix.of (fun _ _ : Fin N => (1 : ℝ)) =
          gramMatrix (fun _ : Fin N => (fun _ : Fin 1 => (1 : ℝ))) := by
        ext i j; simp [gramMatrix, dot]
      rw [h1]
      exact (gramMatrix_posSemidef _).2.1
    have hJ_tr : (Matrix.of (fun _ _ : Fin N => (1 : ℝ))).trace = (N : ℝ) := by
      simp [Matrix.trace]
    have hne_J : waterfillGram hK γ τ ≠ Matrix.of (fun _ _ => (1 : ℝ)) := by
      intro heq
      have hPR1 : participationRatio (Matrix.of (fun _ _ : Fin N => (1 : ℝ))) = 1 := by
        unfold participationRatio frobSq
        have hfr : (∑ _i : Fin N, ∑ _j : Fin N, ((1 : ℝ) ^ 2)) = (N : ℝ) ^ 2 := by
          simp only [one_pow, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul,
            mul_one]
          ring
        rw [hJ_tr]
        change (N : ℝ) ^ 2 / (∑ _i : Fin N, ∑ _j : Fin N, ((1 : ℝ) ^ 2)) = 1
        rw [hfr, div_self (pow_ne_zero 2 hN0)]
      rw [heq, hPR1] at hPR_gt
      linarith
    have hmin := (spectral_waterfilling_global_minimizer hN hK hγ_pos hτ).2.2.2
      (Matrix.of (fun _ _ => (1 : ℝ))) hJ_PSD hJ_tr
    have hstrict :
        matrixNematicLoheEnergy (Matrix.of w) γ (waterfillGram hK γ τ) <
          matrixNematicLoheEnergy (Matrix.of w) γ (Matrix.of (fun _ _ => (1 : ℝ))) :=
      lt_of_le_of_ne hmin.1 (fun heq => hne_J (hmin.2.mp heq.symm).symm)
    exact ⟨π ⟨0, hN⟩, π ⟨1, hN2⟩, hne01, htop, hsec, hσ0_pos, hσ1_pos, hPR_gt, hstrict⟩

/-- **Theorem 2.9 — Mean-Centering / Fiedler-Subspace Corollary (Eliminating the `γ ≤ μ_F` Barrier).**
Connecting directly to `Fiedler.fiedlerCentered` / `Fiedler.fiedler_sum_zero`:
1. Centering each coordinate of any ensemble `z` via `Fiedler.fiedlerCentered` produces a
   zero-mean configuration `z_c` whose Gram matrix annihilates the constant mode:
   `gramMatrix z_c *ᵥ (fun _ => 1) = 0`;
2. On a connected `d`-regular graph `w` with simple Fiedler eigenpair `IsSimpleFiedlerEigenpair w μ_F v_F`
   (`K = Matrix.of w`, `hK : K.IsHermitian`), restricting `matrixNematicLoheEnergy K γ` to the
   zero-mean spectrahedron `{G | G.PosSemidef ∧ G.trace = N ∧ G *ᵥ (fun _ => 1) = 0}` removes the
   trivial constant eigenvalue `d` and eliminates the `γ ≤ μ_F` Fiedler activation barrier:
   for EVERY `γ > 0`, there exist a projected threshold `τ_c < d - μ_F` solving
   `∑_{m ≠ m₀} max(λ_m - τ_c, 0) = γ` and a Gram matrix `Gc` that is the UNIQUE global minimizer
   on the zero-mean spectrahedron with the Fiedler mode strictly active (`0 < u_Fᵀ Gc u_F`)
   (note: when `N = 2`, the zero-mean subspace is 1-dimensional so `Gc` is rank 1 supported on the
   Fiedler mode). -/
theorem fiedler_centered_subspace_breaks_collapse
    {N D : ℕ} (hN : 0 < N) (w : Fin N → Fin N → ℝ) (d μ_F : ℝ) (v_F : Fin N → ℝ)
    (hreg : ∀ i : Fin N, (∑ j : Fin N, w i j) = d)
    (hconn : ∀ i j : Fin N, Relation.ReflTransGen (fun a b => 0 < w a b) i j)
    (hFiedler : IsSimpleFiedlerEigenpair w μ_F v_F)
    (hK : (Matrix.of w).IsHermitian) :
    (∀ z : Fin N → Fin D → ℝ,
      let z_c : Fin N → Fin D → ℝ := fun i k => fiedlerCentered (fun j => z j k) i
      meanVec z_c = 0 ∧
      gramMatrix z_c *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0) ∧
    (∀ γ : ℝ, 0 < γ →
      ∃ (m₀ mF : Fin N) (τ_c : ℝ) (Gc : Matrix (Fin N) (Fin N) ℝ),
        m₀ ≠ mF ∧
        hK.eigenvalues m₀ = d ∧
        hK.eigenvalues mF = d - μ_F ∧
        τ_c < d - μ_F ∧
        (∑ m ∈ Finset.univ.erase m₀, max (hK.eigenvalues m - τ_c) 0) = γ ∧
        Gc.PosSemidef ∧
        Gc.trace = (N : ℝ) ∧
        Gc *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 ∧
        0 < dotProduct (eigenCol hK mF) (Gc *ᵥ eigenCol hK mF) ∧
        (∀ G : Matrix (Fin N) (Fin N) ℝ,
          G.PosSemidef → G.trace = (N : ℝ) → G *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 →
          matrixNematicLoheEnergy (Matrix.of w) γ Gc ≤ matrixNematicLoheEnergy (Matrix.of w) γ G ∧
          (matrixNematicLoheEnergy (Matrix.of w) γ G = matrixNematicLoheEnergy (Matrix.of w) γ Gc ↔
            G = Gc))) := by
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN0 : (N : ℝ) ≠ 0 := ne_of_gt hNpos
  -- Part 1: `fiedlerCentered` enforces zero mean and `G *ᵥ 1 = 0`
  have hpart1 : ∀ z : Fin N → Fin D → ℝ,
      let z_c : Fin N → Fin D → ℝ := fun i k => fiedlerCentered (fun j => z j k) i
      meanVec z_c = 0 ∧
      gramMatrix z_c *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 := by
    intro z z_c
    have hmean : meanVec z_c = 0 := by
      funext k
      unfold meanVec
      simp only [z_c, fiedler_sum_zero hN (fun j => z j k), zero_div, Pi.zero_apply]
    have hG1 : gramMatrix z_c *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 := by
      ext i
      simp only [gramMatrix, mulVec, dotProduct, Matrix.of_apply, mul_one, Pi.zero_apply, dot]
      rw [Finset.sum_comm]
      refine Finset.sum_eq_zero fun k _ => ?_
      rw [← Finset.mul_sum, fiedler_sum_zero hN (fun j => z j k), mul_zero]
    exact ⟨hmean, hG1⟩
  refine ⟨hpart1, fun γ hγ => ?_⟩
  obtain ⟨hN2, hK', hspec⟩ :=
    regular_graph_fiedler_spectrum_characterization hN w d μ_F v_F hreg hconn hFiedler
  cases Subsingleton.elim hK' hK
  obtain ⟨π, hanti, _⟩ := exists_antitone_eigenvalue_perm hK.eigenvalues
  obtain ⟨htop, hconst0, hsec, _, _, _⟩ := hspec π hanti
  set m₀ : Fin N := π ⟨0, hN⟩
  set mF : Fin N := π ⟨1, hN2⟩
  have hne01 : m₀ ≠ mF := fun h => by
    have := congrArg Fin.val (π.injective h)
    simp at this
  have hmF_mem : mF ∈ Finset.univ.erase m₀ :=
    Finset.mem_erase.mpr ⟨hne01.symm, Finset.mem_univ mF⟩
  -- Every `m ∈ univ.erase m₀` satisfies `hK.eigenvalues m ≤ d - μ_F`
  have hle_sec : ∀ m ∈ Finset.univ.erase m₀, hK.eigenvalues m ≤ d - μ_F := by
    intro m hm
    have hm_ne : π.symm m ≠ ⟨0, hN⟩ := fun h => by
      have hm_eq : m = m₀ := by simpa [m₀] using congrArg π h
      exact (Finset.mem_erase.mp hm).1 hm_eq
    have h1le : (⟨1, hN2⟩ : Fin N) ≤ π.symm m := by
      change 1 ≤ (π.symm m).val
      have : (π.symm m).val ≠ 0 := fun h0 => hm_ne (Fin.ext h0)
      omega
    have := hanti h1le
    simpa [mF, hsec] using this
  -- Find `τ_c < d - μ_F` solving `∑_{m ≠ m₀} max(λ_m - τ_c, 0) = γ` via IVT
  let fproj : ℝ → ℝ := fun τ => ∑ m ∈ Finset.univ.erase m₀, max (hK.eigenvalues m - τ) 0
  have hfproj_cont : ContinuousOn fproj (Set.Icc (d - μ_F - γ) (d - μ_F)) := by
    refine (continuous_finsetSum _ fun m _ => ?_).continuousOn
    exact (continuous_const.sub continuous_id).max continuous_const
  have hfproj_hi : fproj (d - μ_F) = 0 := by
    refine Finset.sum_eq_zero fun m hm => max_eq_right (by linarith [hle_sec m hm])
  have hfproj_lo : γ ≤ fproj (d - μ_F - γ) := by
    have hsingle := Finset.single_le_sum
      (f := fun m : Fin N => max (hK.eigenvalues m - (d - μ_F - γ)) 0)
      (fun m _ => le_max_right _ _) hmF_mem
    have hval : max (hK.eigenvalues mF - (d - μ_F - γ)) 0 = γ := by
      rw [hsec]
      have : (d - μ_F) - (d - μ_F - γ) = γ := by ring
      rw [this, max_eq_left (le_of_lt hγ)]
    linarith
  obtain ⟨τ_c, _, hτ_eq⟩ := intermediate_value_Icc' (by linarith : d - μ_F - γ ≤ d - μ_F)
    hfproj_cont ⟨by linarith, hfproj_lo⟩
  have hτ_lt : τ_c < d - μ_F := by
    by_contra hge
    push Not at hge
    have hzero : fproj τ_c = 0 := Finset.sum_eq_zero fun m hm =>
      max_eq_right (by linarith [hle_sec m hm])
    linarith
  -- Construct projected water-filling spectrum `σc` (zero at `m₀`) and `Gc = spectralMatrix hK σc`
  let σc : Fin N → ℝ := fun m => if m = m₀ then 0 else ((N : ℝ) / γ) * max (hK.eigenvalues m - τ_c) 0
  let Gc : Matrix (Fin N) (Fin N) ℝ := spectralMatrix hK σc
  have hσc_nn : ∀ m : Fin N, 0 ≤ σc m := fun m => by
    dsimp only [σc]
    split_ifs
    · exact le_rfl
    · exact mul_nonneg (div_nonneg (le_of_lt hNpos) (le_of_lt hγ)) (le_max_right _ _)
  have hGc_PSD : Gc.PosSemidef := spectralMatrix_posSemidef hK hσc_nn
  have hsum_σc : ∑ m : Fin N, σc m = (N : ℝ) := by
    rw [← Finset.add_sum_erase _ _ (Finset.mem_univ m₀)]
    have h0 : σc m₀ = 0 := by simp [σc]
    rw [h0, zero_add]
    have hrest_eq : ∑ m ∈ Finset.univ.erase m₀, σc m = ((N : ℝ) / γ) * fproj τ_c := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun m hm => ?_
      have hne := (Finset.mem_erase.mp hm).1
      simp [σc, hne]
    rw [hrest_eq, hτ_eq]
    field_simp [ne_of_gt hγ]
  have hGc_tr : Gc.trace = (N : ℝ) := by
    rw [spectralMatrix_trace hK σc, hsum_σc]
  -- `Gc *ᵥ 1 = 0` because every `m ≠ m₀` has `eigenCol hK m ⬝ᵥ 1 = 0`
  have hcol_orth_1 : ∀ m : Fin N, m ≠ m₀ → dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) = 0 := by
    intro m hm
    have horth := eigenCol_dot_eigenCol hK m m₀
    simp only [hm, ↓reduceIte] at horth
    have hc0_ne : eigenCol hK m₀ ⟨0, hN⟩ ≠ 0 := by
      intro h0
      apply eigenCol_ne_zero hK m₀
      ext i; rw [hconst0 i ⟨0, hN⟩, h0]; rfl
    have hrel : dotProduct (eigenCol hK m) (eigenCol hK m₀) =
        eigenCol hK m₀ ⟨0, hN⟩ * dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) := by
      unfold dotProduct
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => by rw [hconst0 i ⟨0, hN⟩]; ring
    rw [hrel] at horth
    exact (mul_eq_zero.mp horth).resolve_left hc0_ne
  have hGc_1 : Gc *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 := by
    ext i
    simp only [mulVec, dotProduct, mul_one, Pi.zero_apply]
    have hsum : (∑ j : Fin N, Gc i j) =
        ∑ m : Fin N, σc m * eigenCol hK m i * dotProduct (eigenCol hK m) (fun _ : Fin N => (1 : ℝ)) := by
      have hpt : ∀ j : Fin N, Gc i j = ∑ m : Fin N, σc m * (eigenCol hK m i * eigenCol hK m j) :=
        fun j => spectralMatrix_entry hK σc i j
      simp_rw [hpt]
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun m _ => ?_
      unfold dotProduct
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun j _ => by ring
    rw [hsum]
    refine Finset.sum_eq_zero fun m _ => ?_
    by_cases hm : m = m₀
    · subst hm; simp [σc]
    · rw [hcol_orth_1 m hm, mul_zero]
  -- Fiedler mode strictly active in `Gc`
  have hGc_F_pos : 0 < dotProduct (eigenCol hK mF) (Gc *ᵥ eigenCol hK mF) := by
    rw [← ortho_diag_entry_eq_quad hK Gc mF]
    change ((hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)ᵀ *
      spectralMatrix hK σc *
      (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)) mF mF > 0
    rw [spectralMatrix_conj hK σc, Matrix.diagonal_apply_eq]
    simp only [σc, hne01.symm, ↓reduceIte, hsec]
    rw [max_eq_left (by linarith)]
    have : 0 < d - μ_F - τ_c := by linarith
    positivity
  -- Exact optimality and uniqueness over `{G | G.PosSemidef ∧ G.trace = N ∧ G *ᵥ 1 = 0}`
  have hopt : ∀ G : Matrix (Fin N) (Fin N) ℝ,
      G.PosSemidef → G.trace = (N : ℝ) → G *ᵥ (fun _ : Fin N => (1 : ℝ)) = 0 →
      matrixNematicLoheEnergy (Matrix.of w) γ Gc ≤ matrixNematicLoheEnergy (Matrix.of w) γ G ∧
      (matrixNematicLoheEnergy (Matrix.of w) γ G = matrixNematicLoheEnergy (Matrix.of w) γ Gc ↔
        G = Gc) := by
    intro G hGPSD htrG hG1
    set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
    set Gtilde : Matrix (Fin N) (Fin N) ℝ := Uᵀ * G * U
    have hUU : U * Uᵀ = 1 := unitary_mul_transpose hK
    have hK_conj : Uᵀ * Matrix.of w * U = Matrix.diagonal hK.eigenvalues := by
      conv_lhs => rw [spectral_eq_spectralMatrix hK]
      exact spectralMatrix_conj hK hK.eigenvalues
    have hGc_conj : Uᵀ * Gc * U = Matrix.diagonal σc := spectralMatrix_conj hK σc
    have hGtilde_m0 : Gtilde m₀ m₀ = 0 := by
      dsimp only [Gtilde, U]
      rw [ortho_diag_entry_eq_quad hK G m₀]
      have hcol0 : eigenCol hK m₀ = eigenCol hK m₀ ⟨0, hN⟩ • (fun _ : Fin N => (1 : ℝ)) := by
        ext i; simp [hconst0 i ⟨0, hN⟩]
      rw [hcol0, Matrix.mulVec_smul, hG1, smul_zero, dotProduct_zero]
    have htr_tilde : ∑ m : Fin N, Gtilde m m = (N : ℝ) := by
      have h1 : Matrix.trace Gtilde = Matrix.trace G := ortho_conj_trace hUU G
      rwa [htrG] at h1
    have hgap :
        matrixNematicLoheEnergy (Matrix.of w) γ G - matrixNematicLoheEnergy (Matrix.of w) γ Gc =
          (γ / (4 * (N : ℝ))) * frobSq (G - Gc) +
            (1 / 2 : ℝ) * ∑ m ∈ Finset.univ.erase m₀,
              max (τ_c - hK.eigenvalues m) 0 * Gtilde m m := by
      have hlin :
          frobInner (Matrix.of w) G - frobInner (Matrix.of w) Gc =
            (γ / (N : ℝ)) * frobInner Gc (G - Gc) -
              ∑ m ∈ Finset.univ.erase m₀, max (τ_c - hK.eigenvalues m) 0 * Gtilde m m := by
        rw [← frobInner_sub_right, ← ortho_conj_frobInner hUU (Matrix.of w) (G - Gc)]
        have hsub_conj : Uᵀ * (G - Gc) * U = Gtilde - Matrix.diagonal σc := by
          rw [Matrix.mul_sub, Matrix.sub_mul, hGc_conj]
        rw [hK_conj, hsub_conj, frobInner_diagonal_left]
        have hGc_in : frobInner Gc (G - Gc) = ∑ m : Fin N, σc m * (Gtilde m m - σc m) := by
          rw [← ortho_conj_frobInner hUU Gc (G - Gc), hGc_conj, hsub_conj,
            frobInner_diagonal_left]
          refine Finset.sum_congr rfl fun m _ => by simp [Matrix.sub_apply]
        rw [hGc_in]
        -- Compare sums by erasing `m₀` (where both `Gtilde m₀ m₀ = 0` and `σc m₀ = 0`)
        rw [← Finset.add_sum_erase _ _ (Finset.mem_univ m₀)]
        have hm0_zero : hK.eigenvalues m₀ * (Gtilde - Matrix.diagonal σc) m₀ m₀ = 0 := by
          simp [Matrix.sub_apply, hGtilde_m0, σc]
        rw [hm0_zero, zero_add]
        have hGc_erase :
            ∑ m : Fin N, σc m * (Gtilde m m - σc m) =
              ∑ m ∈ Finset.univ.erase m₀, σc m * (Gtilde m m - σc m) := by
          rw [← Finset.add_sum_erase _ _ (Finset.mem_univ m₀)]
          simp [σc]
        rw [hGc_erase]
        have hpt : ∀ m ∈ Finset.univ.erase m₀,
            hK.eigenvalues m * (Gtilde - Matrix.diagonal σc) m m =
              τ_c * (Gtilde m m - σc m) +
              (γ / (N : ℝ)) * (σc m * (Gtilde m m - σc m)) -
              max (τ_c - hK.eigenvalues m) 0 * Gtilde m m := by
          intro m hm
          have hne := (Finset.mem_erase.mp hm).1
          simp only [Matrix.sub_apply, Matrix.diagonal_apply_eq]
          have hmax : (γ / (N : ℝ)) * σc m = max (hK.eigenvalues m - τ_c) 0 := by
            simp only [σc, hne, ↓reduceIte]
            field_simp [hN0, ne_of_gt hγ]
          have hcomp : max (τ_c - hK.eigenvalues m) 0 * σc m = 0 := by
            simp only [σc, hne, ↓reduceIte]
            rcases le_or_gt (hK.eigenvalues m) τ_c with hle | hgt
            · rw [max_eq_right (by linarith : hK.eigenvalues m - τ_c ≤ 0)]; ring
            · rw [max_eq_right (by linarith : τ_c - hK.eigenvalues m ≤ 0)]; ring
          have hlam : hK.eigenvalues m = τ_c + (γ / (N : ℝ)) * σc m - max (τ_c - hK.eigenvalues m) 0 := by
            rw [hmax]
            rcases le_or_gt (hK.eigenvalues m) τ_c with hle | hgt
            · rw [max_eq_right (by linarith : hK.eigenvalues m - τ_c ≤ 0),
                max_eq_left (by linarith : 0 ≤ τ_c - hK.eigenvalues m)]; ring
            · rw [max_eq_left (by linarith : 0 ≤ hK.eigenvalues m - τ_c),
                max_eq_right (by linarith : τ_c - hK.eigenvalues m ≤ 0)]; ring
          conv_lhs => rw [hlam]
          nlinarith
        rw [Finset.sum_congr rfl hpt, Finset.sum_sub_distrib, Finset.sum_add_distrib,
          ← Finset.mul_sum, ← Finset.mul_sum]
        have htr_erase : ∑ m ∈ Finset.univ.erase m₀, (Gtilde m m - σc m) = 0 := by
          have h1 : ∑ m : Fin N, (Gtilde m m - σc m) = 0 := by
            rw [Finset.sum_sub_distrib, htr_tilde, hsum_σc, sub_self]
          rw [← Finset.add_sum_erase _ _ (Finset.mem_univ m₀)] at h1
          simp only [hGtilde_m0, σc, ↓reduceIte, sub_self, zero_add] at h1
          exact h1
        rw [htr_erase, mul_zero, zero_add]
      have hfrob_diff : frobSq G - frobSq Gc = frobSq (G - Gc) + 2 * frobInner Gc (G - Gc) := by
        have hG : G = Gc + (G - Gc) := by abel
        conv_lhs => rw [hG]
        rw [frobSq_add]
        ring
      unfold matrixNematicLoheEnergy
      have hdiff_E :
          (-(1 / 2 : ℝ) * frobInner (Matrix.of w) G + (γ / (4 * (N : ℝ))) * frobSq G) -
          (-(1 / 2 : ℝ) * frobInner (Matrix.of w) Gc + (γ / (4 * (N : ℝ))) * frobSq Gc) =
          -(1 / 2 : ℝ) * (frobInner (Matrix.of w) G - frobInner (Matrix.of w) Gc) +
            (γ / (4 * (N : ℝ))) * (frobSq G - frobSq Gc) := by ring
      rw [hdiff_E, hlin, hfrob_diff]
      field_simp [hN0]
      ring
    have hsum_nn : 0 ≤ ∑ m ∈ Finset.univ.erase m₀, max (τ_c - hK.eigenvalues m) 0 * Gtilde m m := by
      refine Finset.sum_nonneg fun m _ => mul_nonneg (le_max_right _ _) ?_
      dsimp only [Gtilde, U]
      rw [ortho_diag_entry_eq_quad hK G m]
      simpa [star_trivial] using hGPSD.dotProduct_mulVec_nonneg (eigenCol hK m)
    have hcoef : 0 < γ / (4 * (N : ℝ)) := by positivity
    have hfrob_nn : 0 ≤ frobSq (G - Gc) := frobSq_nonneg _
    refine ⟨by nlinarith, ?_⟩
    constructor
    · intro heq
      have hzero : frobSq (G - Gc) = 0 := by nlinarith
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hzero)
    · intro hEq; rw [hEq]
  exact ⟨m₀, mF, τ_c, Gc, hne01, htop, hsec, hτ_lt, hτ_eq, hGc_PSD, hGc_tr, hGc_1, hGc_F_pos, hopt⟩

end Family2

/-! ## 3. Family 3 — Schatten-p Power-Law Generalization & Two Full-Rank Cures -/

section Family3Definitions

/-- Spectral Schatten-`p` water-filling mass `∑_m (max(λ_m - τ, 0) / γ)^(1 / (p - 1))`. -/
noncomputable def schattenMass {N : ℕ} (lam : Fin N → ℝ) (γ p τ : ℝ) : ℝ :=
  ∑ m : Fin N, (max (lam m - τ) 0 / γ) ^ (1 / (p - 1))

/-- Spectral Schatten-`p` water-filling optimizer `σ*_m = (max(λ_m - τ, 0) / γ)^(1 / (p - 1))`. -/
noncomputable def schattenSpectrum {N : ℕ} (lam : Fin N → ℝ) (γ p τ : ℝ) (m : Fin N) : ℝ :=
  (max (lam m - τ) 0 / γ) ^ (1 / (p - 1))

/-- Spectral Schatten-`p` Nematic Lohe objective on eigenvalue vectors `σ : Fin N → ℝ`:
  `E_p(λ, γ; σ) = -(1/2) ∑_m λ_m σ_m + (γ / (2 p)) ∑_m σ_m^p`.
  Note on normalization: at `p = 2`, `schattenLoheEnergy lam γ 2 σ` equals
  `matrixNematicLoheEnergy K (N * γ) (spectralMatrix hK σ)` under `γ_mat = N * γ`
  (matching `γ_t(1/2) = γ_Nys / N` in Theorem 3.3). -/
noncomputable def schattenLoheEnergy {N : ℕ} (lam : Fin N → ℝ) (γ p : ℝ) (σ : Fin N → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (∑ m : Fin N, lam m * σ m) + (γ / (2 * p)) * (∑ m : Fin N, (σ m) ^ p)

/-- Spectral Von Neumann Entropic Lohe free energy (`0 * log 0 = 0` in Lean's `Real.log`):
  `F_β(λ; σ) = -(1/2) ∑_m λ_m σ_m + (1 / (2 β)) ∑_m σ_m log(σ_m)`. -/
noncomputable def entropicLoheEnergy {N : ℕ} (lam : Fin N → ℝ) (β : ℝ) (σ : Fin N → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (∑ m : Fin N, lam m * σ m) +
    (1 / (2 * β)) * (∑ m : Fin N, σ m * Real.log (σ m))

/-- Exact Graph Heat Kernel (Gibbs–Boltzmann) eigenvalue distribution:
  `σ*_m(β) = N exp(β λ_m) / ∑_k exp(β λ_k)`. -/
noncomputable def heatKernelSpectrum {N : ℕ} (lam : Fin N → ℝ) (β : ℝ) (m : Fin N) : ℝ :=
  (N : ℝ) * Real.exp (β * lam m) / (∑ k : Fin N, Real.exp (β * lam k))

/-- Matrix-level Graph Heat Kernel Gram minimizer `U diag(σ*(β)) Uᵀ`. -/
noncomputable def heatKernelGram {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (β : ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  spectralMatrix hK (heatKernelSpectrum hK.eigenvalues β)

/-- Spectral Burg Log-Det Lohe free energy on strictly positive spectra `σ > 0`:
  `B_α(λ; σ) = -(1/2) ∑_m λ_m σ_m - (α / 2) ∑_m log(σ_m)`. -/
noncomputable def burgLogDetLoheEnergy {N : ℕ} (lam : Fin N → ℝ) (α : ℝ) (σ : Fin N → ℝ) : ℝ :=
  -(1 / 2 : ℝ) * (∑ m : Fin N, lam m * σ m) - (α / 2) * (∑ m : Fin N, Real.log (σ m))

/-- Graph Laplacian resolvent trace mass `∑_m α / (τ - λ_m)`. -/
noncomputable def resolventMass {N : ℕ} (lam : Fin N → ℝ) (α τ : ℝ) : ℝ :=
  ∑ m : Fin N, α / (τ - lam m)

/-- Graph Laplacian resolvent (Green's function) eigenvalue spectrum `σ*_m(α) = α / (τ - λ_m)`. -/
noncomputable def resolventSpectrum {N : ℕ} (lam : Fin N → ℝ) (α τ : ℝ) (m : Fin N) : ℝ :=
  α / (τ - lam m)

/-- Matrix-level Graph Laplacian resolvent Gram minimizer `U diag(α / (τ - λ)) Uᵀ = α (τ I - K)⁻¹`. -/
noncomputable def resolventGram {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.IsHermitian) (α τ : ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  spectralMatrix hK (resolventSpectrum hK.eigenvalues α τ)

end Family3Definitions

section Family3Helpers

/-- Strict scalar Bregman convexity for `t ↦ t^p` (`p > 1`) on `[0, ∞)`:
  `0 ≤ x^p - y^p - p y^(p - 1) (x - y)` with equality iff `x = y`. -/
private lemma rpow_bregman_nonneg_and_eq_iff {p x y : ℝ}
    (hp : 1 < p) (hx : 0 ≤ x) (hy : 0 ≤ y) :
    0 ≤ x ^ p - y ^ p - p * y ^ (p - 1) * (x - y) ∧
    (x ^ p - y ^ p - p * y ^ (p - 1) * (x - y) = 0 ↔ x = y) := by
  have hp0 : 0 < p := by linarith
  have hp1 : 0 < p - 1 := by linarith
  -- Auxiliary strict inequality for `r > 0, r ≠ 1`: `0 < r^p - 1 - p (r - 1)`
  have hunit : ∀ r : ℝ, 0 < r → r ≠ 1 → 0 < r ^ p - 1 - p * (r - 1) := by
    intro r hr hne
    let g : ℝ → ℝ := fun t => t ^ p - p * t
    let g' : ℝ → ℝ := fun t => p * t ^ (p - 1) - p
    have hg_deriv : ∀ t : ℝ, 0 < t → HasDerivAt g (g' t) t := by
      intro t ht
      have h1 : HasDerivAt (fun s : ℝ => s ^ p) (p * t ^ (p - 1)) t :=
        Real.hasDerivAt_rpow_const (Or.inl (ne_of_gt ht))
      have h2 : HasDerivAt (fun s : ℝ => p * s) (p * 1) t := (hasDerivAt_id t).const_mul p
      convert h1.sub h2 using 1
      dsimp only [g']
      ring
    have hg_cont : Continuous g :=
      (Real.continuous_rpow_const (le_of_lt hp0)).sub (continuous_const.mul continuous_id)
    have hval : g r - g 1 = r ^ p - 1 - p * (r - 1) := by
      simp only [g, Real.one_rpow]
      ring
    rw [← hval]
    rcases lt_or_gt_of_ne hne with hlt | hgt
    · obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope g g' hlt hg_cont.continuousOn
        (fun t ht => hg_deriv t (lt_trans hr ht.1))
      have hc_lt1 : c ^ (p - 1) < 1 := by
        simpa [Real.one_rpow] using Real.rpow_lt_rpow (le_of_lt (lt_trans hr hc.1)) hc.2 hp1
      have hg'_neg : g' c < 0 := by dsimp only [g']; nlinarith
      have hden : 0 < 1 - r := by linarith
      have hnum : g 1 - g r < 0 := by
        have hmul := (div_lt_iff₀ hden).mp (by linarith : (g 1 - g r) / (1 - r) < 0)
        linarith
      linarith
    · obtain ⟨c, hc, hslope⟩ := exists_hasDerivAt_eq_slope g g' hgt hg_cont.continuousOn
        (fun t ht => hg_deriv t (lt_trans zero_lt_one ht.1))
      have hc_gt1 : 1 < c ^ (p - 1) := by
        simpa [Real.one_rpow] using Real.rpow_lt_rpow zero_le_one hc.1 hp1
      have hg'_pos : 0 < g' c := by dsimp only [g']; nlinarith
      have hden : 0 < r - 1 := by linarith
      have hnum : 0 < g r - g 1 := by
        have hmul := (lt_div_iff₀ hden).mp (by linarith : 0 < (g r - g 1) / (r - 1))
        linarith
      exact hnum
  rcases eq_or_lt_of_le hy with rfl | hy_pos
  · rw [Real.zero_rpow (ne_of_gt hp0), Real.zero_rpow (ne_of_gt hp1)]
    simp only [mul_zero, zero_mul, sub_zero]
    refine ⟨Real.rpow_nonneg hx p, ?_⟩
    constructor
    · intro h0
      rcases eq_or_lt_of_le hx with rfl | hx_pos
      · rfl
      · exfalso; linarith [Real.rpow_pos_of_pos hx_pos p]
    · intro h0; rw [h0, Real.zero_rpow (ne_of_gt hp0)]
  · rcases eq_or_lt_of_le hx with rfl | hx_pos
    · rw [Real.zero_rpow (ne_of_gt hp0)]
      have hmul : y ^ (p - 1) * y = y ^ p := by
        rw [← Real.rpow_add_one (ne_of_gt hy_pos), sub_add_cancel]
      have hpos : 0 < (p - 1) * y ^ p := mul_pos hp1 (Real.rpow_pos_of_pos hy_pos p)
      have heq : 0 - y ^ p - p * y ^ (p - 1) * (0 - y) = (p - 1) * y ^ p := by
        calc
          0 - y ^ p - p * y ^ (p - 1) * (0 - y) = p * (y ^ (p - 1) * y) - y ^ p := by ring
          _ = p * y ^ p - y ^ p := by rw [hmul]
          _ = (p - 1) * y ^ p := by ring
      rw [heq]
      exact ⟨le_of_lt hpos, ⟨fun h => absurd h (ne_of_gt hpos), fun h => absurd h.symm (ne_of_gt hy_pos)⟩⟩
    · by_cases hxy : x = y
      · subst hxy
        simp
      · have hr_pos : 0 < x / y := div_pos hx_pos hy_pos
        have hr_ne : x / y ≠ 1 := by
          intro h1
          exact hxy ((div_eq_one_iff_eq (ne_of_gt hy_pos)).mp h1)
        have hlt := hunit (x / y) hr_pos hr_ne
        have hyp : 0 < y ^ p := Real.rpow_pos_of_pos hy_pos p
        have hscale :
            x ^ p - y ^ p - p * y ^ (p - 1) * (x - y) =
              y ^ p * ((x / y) ^ p - 1 - p * (x / y - 1)) := by
          rw [Real.div_rpow (le_of_lt hx_pos) (le_of_lt hy_pos)]
          have hy_split : y ^ p = y ^ (p - 1) * y := by
            rw [← Real.rpow_add_one (ne_of_gt hy_pos), sub_add_cancel]
          have h1 : y ^ p * (x ^ p / y ^ p) = x ^ p := mul_div_cancel₀ _ (ne_of_gt hyp)
          have h2 : y ^ p * (x / y - 1) = y ^ (p - 1) * (x - y) := by
            rw [hy_split]
            field_simp [ne_of_gt hy_pos]
          calc
            x ^ p - y ^ p - p * y ^ (p - 1) * (x - y)
                = y ^ p * (x ^ p / y ^ p) - y ^ p - p * (y ^ p * (x / y - 1)) := by
                  rw [h1, h2]; ring
            _ = y ^ p * (x ^ p / y ^ p - 1 - p * (x / y - 1)) := by ring
        have hpos : 0 < x ^ p - y ^ p - p * y ^ (p - 1) * (x - y) := by
          rw [hscale]
          exact mul_pos hyp hlt
        exact ⟨le_of_lt hpos, ⟨fun h => absurd h (ne_of_gt hpos), fun h => absurd h hxy⟩⟩

/-- Strict scalar KL / Gibbs divergence inequality for `x ≥ 0, y > 0`:
  `0 ≤ x log(x / y) - x + y`, with equality iff `x = y`. -/
private lemma kl_scalar_nonneg_and_eq_iff {x y : ℝ} (hx : 0 ≤ x) (hy : 0 < y) :
    0 ≤ x * Real.log (x / y) - x + y ∧
    (x * Real.log (x / y) - x + y = 0 ↔ x = y) := by
  rcases eq_or_lt_of_le hx with rfl | hx_pos
  · simp only [zero_div, Real.log_zero, mul_zero, sub_zero, zero_add]
    exact ⟨le_of_lt hy, ⟨fun h => absurd h (ne_of_gt hy), fun h => absurd h.symm (ne_of_gt hy)⟩⟩
  · by_cases hxy : x = y
    · subst hxy
      simp [div_self (ne_of_gt hx_pos)]
    · have hratio_pos : 0 < y / x := div_pos hy hx_pos
      have hratio_ne : y / x ≠ 1 := fun h1 =>
        hxy ((div_eq_one_iff_eq (ne_of_gt hx_pos)).mp h1).symm
      have hlog_ne : Real.log (y / x) ≠ 0 := by
        intro h0
        have h1 : Real.exp (Real.log (y / x)) = Real.exp 0 := congrArg Real.exp h0
        rw [Real.exp_log hratio_pos, Real.exp_zero] at h1
        exact hratio_ne h1
      have hstrict : Real.log (y / x) + 1 < y / x := by
        have h := Real.add_one_lt_exp hlog_ne
        rwa [Real.exp_log hratio_pos] at h
      have hlog_inv : Real.log (y / x) = -Real.log (x / y) := by
        rw [Real.log_div (ne_of_gt hy) (ne_of_gt hx_pos),
          Real.log_div (ne_of_gt hx_pos) (ne_of_gt hy)]
        ring
      have hpos : 0 < x * Real.log (x / y) - x + y := by
        have hmul := mul_lt_mul_of_pos_left hstrict hx_pos
        rw [hlog_inv, mul_div_cancel₀ _ (ne_of_gt hx_pos)] at hmul
        linarith
      exact ⟨le_of_lt hpos, ⟨fun h => absurd h (ne_of_gt hpos), fun h => absurd h hxy⟩⟩

/-- Strict scalar Burg / Itakura–Saito divergence inequality for `x > 0, y > 0`:
  `0 ≤ x / y - 1 - log(x / y)`, with equality iff `x = y`. -/
private lemma burg_scalar_nonneg_and_eq_iff {x y : ℝ} (hx : 0 < x) (hy : 0 < y) :
    0 ≤ x / y - 1 - Real.log (x / y) ∧
    (x / y - 1 - Real.log (x / y) = 0 ↔ x = y) := by
  by_cases hxy : x = y
  · subst hxy
    simp [div_self (ne_of_gt hx)]
  · have hr_pos : 0 < x / y := div_pos hx hy
    have hr_ne : x / y ≠ 1 := fun h1 => hxy ((div_eq_one_iff_eq (ne_of_gt hy)).mp h1)
    have hlog_ne : Real.log (x / y) ≠ 0 := by
      intro h0
      have h1 : Real.exp (Real.log (x / y)) = Real.exp 0 := congrArg Real.exp h0
      rw [Real.exp_log hr_pos, Real.exp_zero] at h1
      exact hr_ne h1
    have hstrict : Real.log (x / y) + 1 < x / y := by
      have h := Real.add_one_lt_exp hlog_ne
      rwa [Real.exp_log hr_pos] at h
    have hpos : 0 < x / y - 1 - Real.log (x / y) := by linarith
    exact ⟨le_of_lt hpos, ⟨fun h => absurd h (ne_of_gt hpos), fun h => absurd h hxy⟩⟩

/-- Strict participation-ratio inequality `1 < PR(spectralMatrix hK σ)` whenever `2 ≤ N` and
every eigenvalue `σ m > 0` (full-rank spectra strictly preclude rank-1 collapse). -/
private lemma spectralMatrix_pos_PR_gt_one
    {N : ℕ} (hN2 : 2 ≤ N) {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    {σ : Fin N → ℝ} (hσ : ∀ m : Fin N, 0 < σ m) :
    1 < participationRatio (spectralMatrix hK σ) := by
  have hN0 : (0 : ℕ) < N := by omega
  have htr : Matrix.trace (spectralMatrix hK σ) = ∑ m : Fin N, σ m :=
    spectralMatrix_trace hK σ
  have hfrob : frobSq (spectralMatrix hK σ) = ∑ m : Fin N, (σ m) ^ 2 :=
    spectralMatrix_frobSq hK σ
  have hfrob_pos : 0 < frobSq (spectralMatrix hK σ) := by
    rw [hfrob]
    exact Finset.sum_pos (fun m _ => sq_pos_of_pos (hσ m)) ⟨⟨0, hN0⟩, Finset.mem_univ _⟩
  have hsq_lt : (∑ m : Fin N, (σ m) ^ 2) < (∑ m : Fin N, σ m) ^ 2 := by
    rw [sq, Finset.sum_mul]
    simp_rw [Finset.mul_sum]
    have hpt : ∀ m k : Fin N,
        σ m * σ k = (if m = k then (σ m) ^ 2 else 0) + (if m = k then 0 else σ m * σ k) := by
      intro m k
      by_cases hmk : m = k
      · subst hmk; simp only [↓reduceIte, add_zero, sq]
      · simp only [hmk, ↓reduceIte, zero_add]
    have hstep :
        (∑ m : Fin N, ∑ k : Fin N, σ m * σ k) =
          ∑ m : Fin N, ∑ k : Fin N,
            ((if m = k then (σ m) ^ 2 else 0) + (if m = k then 0 else σ m * σ k)) :=
      Finset.sum_congr rfl fun m _ => Finset.sum_congr rfl fun k _ => hpt m k
    rw [hstep]
    simp_rw [Finset.sum_add_distrib]
    have hdiag : (∑ m : Fin N, ∑ k : Fin N, if m = k then (σ m) ^ 2 else 0) =
        ∑ m : Fin N, (σ m) ^ 2 := by
      refine Finset.sum_congr rfl fun m _ => by
        simp only [Finset.sum_ite_eq, Finset.mem_univ, ↓reduceIte]
    rw [hdiag]
    have hcross : 0 < ∑ m : Fin N, ∑ k : Fin N, if m = k then (0 : ℝ) else σ m * σ k := by
      refine Finset.sum_pos' (fun m _ => Finset.sum_nonneg fun k _ => ?_) ?_
      · split_ifs
        · exact le_rfl
        · exact le_of_lt (mul_pos (hσ m) (hσ k))
      · refine ⟨⟨0, hN0⟩, Finset.mem_univ _, ?_⟩
        refine Finset.sum_pos' (fun k _ => ?_) ?_
        · split_ifs
          · exact le_rfl
          · exact le_of_lt (mul_pos (hσ _) (hσ k))
        · refine ⟨⟨1, hN2⟩, Finset.mem_univ _, ?_⟩
          have h01 : (⟨0, hN0⟩ : Fin N) ≠ ⟨1, hN2⟩ := fun h => by
            have := congrArg Fin.val h; simp at this
          simp only [h01, ↓reduceIte]
          exact mul_pos (hσ _) (hσ _)
    linarith
  unfold participationRatio
  rw [htr, one_lt_div hfrob_pos, hfrob]
  exact hsq_lt

/-- Elementary Jacobi derivative of `ε ↦ det(1 + ε M₁ + ε² M₂)` at `ε = 0` equals `tr(M₁)`.
Key permutation argument: any non-identity permutation `σ ≠ 1` moves at least two elements, so
every `(D - 1)`-fold product of Kronecker deltas vanishes for `σ ≠ 1`. -/
private lemma hasDerivAt_det_one_add_quad {D : ℕ}
    (M₁ M₂ : Matrix (Fin D) (Fin D) ℝ) :
    HasDerivAt
      (fun ε : ℝ => Matrix.det (1 + ε • M₁ + ε ^ 2 • M₂))
      (Matrix.trace M₁) 0 := by
  have hfun :
      (fun ε : ℝ => Matrix.det (1 + ε • M₁ + ε ^ 2 • M₂)) =
        fun ε : ℝ => ∑ σ : Equiv.Perm (Fin D),
          ((Equiv.Perm.sign σ : ℤ) : ℝ) *
            ∏ k : Fin D, ((1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
              ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k) := by
    funext ε
    rw [Matrix.det_apply]
    refine Finset.sum_congr rfl fun σ _ => ?_
    simp only [Units.smul_def, zsmul_eq_mul, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul]
  rw [hfun]
  have hterm : ∀ σ : Equiv.Perm (Fin D),
      HasDerivAt
        (fun ε : ℝ => ((Equiv.Perm.sign σ : ℤ) : ℝ) *
          ∏ k : Fin D, ((1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
            ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k))
        (((Equiv.Perm.sign σ : ℤ) : ℝ) *
          ∑ k : Fin D, (∏ j ∈ Finset.univ.erase k, (1 : Matrix (Fin D) (Fin D) ℝ) (σ j) j) *
            M₁ (σ k) k) 0 := by
    intro σ
    have hfac : ∀ k ∈ (Finset.univ : Finset (Fin D)),
        HasDerivAt
          (fun ε : ℝ => (1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
            ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k)
          (M₁ (σ k) k) 0 := by
      intro k _
      have ha := hasDerivAt_const (0 : ℝ) ((1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k)
      have hb := (hasDerivAt_id (0 : ℝ)).mul_const (M₁ (σ k) k)
      have hc := (hasDerivAt_pow 2 (0 : ℝ)).mul_const (M₂ (σ k) k)
      convert (ha.add hb).add hc using 1
      norm_num
    have hprod := HasDerivAt.finsetProd hfac
    have hprod' :
        HasDerivAt
          (fun ε : ℝ => ∏ k : Fin D, ((1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
            ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k))
          (∑ k : Fin D, (∏ j ∈ Finset.univ.erase k, (1 : Matrix (Fin D) (Fin D) ℝ) (σ j) j) *
            M₁ (σ k) k) 0 := by
      have hfn : (∏ k ∈ (Finset.univ : Finset (Fin D)),
            fun ε : ℝ => (1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
              ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k) =
          fun ε : ℝ => ∏ k : Fin D, ((1 : Matrix (Fin D) (Fin D) ℝ) (σ k) k +
            ε * M₁ (σ k) k + ε ^ 2 * M₂ (σ k) k) := by
        funext ε; simp [Finset.prod_apply]
      rw [hfn] at hprod
      convert hprod using 1
      refine Finset.sum_congr rfl fun k _ => ?_
      simp only [smul_eq_mul]
      congr 1
      refine Finset.prod_congr rfl fun j _ => by simp
    exact hprod'.const_mul ((Equiv.Perm.sign σ : ℤ) : ℝ)
  have hsum := HasDerivAt.fun_sum (u := (Finset.univ : Finset (Equiv.Perm (Fin D))))
    fun σ _ => hterm σ
  convert hsum using 1
  -- Only `σ = 1` survives: any `σ ≠ 1` moves at least two indices
  have hperm_val : ∀ σ : Equiv.Perm (Fin D),
      ((Equiv.Perm.sign σ : ℤ) : ℝ) *
        (∑ k : Fin D, (∏ j ∈ Finset.univ.erase k, (1 : Matrix (Fin D) (Fin D) ℝ) (σ j) j) *
          M₁ (σ k) k) =
      if σ = 1 then Matrix.trace M₁ else 0 := by
    intro σ
    by_cases hσ : σ = 1
    · subst hσ
      simp only [↓reduceIte, map_one, Units.val_one, Int.cast_one, one_mul]
      have h1 : ∀ k : Fin D,
          (∏ j ∈ Finset.univ.erase k,
            (1 : Matrix (Fin D) (Fin D) ℝ) ((1 : Equiv.Perm (Fin D)) j) j) *
              M₁ ((1 : Equiv.Perm (Fin D)) k) k = M₁ k k := by
        intro k
        have hp : (∏ j ∈ Finset.univ.erase k,
            (1 : Matrix (Fin D) (Fin D) ℝ) ((1 : Equiv.Perm (Fin D)) j) j) = 1 :=
          Finset.prod_eq_one fun j _ => by rw [Equiv.Perm.one_apply, Matrix.one_apply_eq]
        rw [hp, one_mul, Equiv.Perm.one_apply]
      exact Finset.sum_congr rfl fun k _ => h1 k
    · simp only [hσ, ↓reduceIte]
      have hzero_sum :
          (∑ k : Fin D, (∏ j ∈ Finset.univ.erase k, (1 : Matrix (Fin D) (Fin D) ℝ) (σ j) j) *
            M₁ (σ k) k) = 0 := by
        refine Finset.sum_eq_zero fun k _ => ?_
        -- There exists `j ≠ k` with `σ j ≠ j` (otherwise `σ` fixes all `j ≠ k` hence fixes `k`)
        have hex : ∃ j : Fin D, j ≠ k ∧ σ j ≠ j := by
          by_contra hall
          push Not at hall
          apply hσ
          refine Equiv.ext fun x => ?_
          simp only [Equiv.Perm.one_apply]
          by_cases hxk : x = k
          · rw [hxk]
            by_contra hne
            have hfix := hall (σ k) hne
            exact hne (σ.injective hfix)
          · exact hall x hxk
        obtain ⟨j, hjk, hσj⟩ := hex
        have hmem : j ∈ Finset.univ.erase k := Finset.mem_erase.mpr ⟨hjk, Finset.mem_univ j⟩
        have h0 : (1 : Matrix (Fin D) (Fin D) ℝ) (σ j) j = 0 := Matrix.one_apply_ne hσj
        have hprod0 : (∏ i ∈ Finset.univ.erase k, (1 : Matrix (Fin D) (Fin D) ℝ) (σ i) i) = 0 :=
          Finset.prod_eq_zero hmem h0
        rw [hprod0, zero_mul]
      rw [hzero_sum, mul_zero]
  simp_rw [hperm_val]
  simp

end Family3Helpers

section Family3

/-- **Theorem 3.1 — Existence & Uniqueness of the Schatten-`p` Water-Filling Threshold (`p > 1`).**
For `0 < N`, any spectrum `lam : Fin N → ℝ`, `p > 1`, and `γ > 0`, there exists a UNIQUE
threshold `τ : ℝ` solving `∑_m (max(λ_m - τ, 0) / γ)^(1 / (p - 1)) = N`, and any solution
satisfies `τ < max_m λ_m`. -/
theorem schatten_waterfilling_threshold_exists_unique
    {N : ℕ} (hN : 0 < N) (lam : Fin N → ℝ) {γ p : ℝ} (hγ : 0 < γ) (hp : 1 < p) :
    (∃! τ : ℝ, schattenMass lam γ p τ = (N : ℝ)) ∧
    (∀ τ : ℝ, schattenMass lam γ p τ = (N : ℝ) →
      ∀ hne : (Finset.univ : Finset (Fin N)).Nonempty, τ < Finset.univ.sup' hne lam) := by
  have hne : (Finset.univ : Finset (Fin N)).Nonempty := ⟨⟨0, hN⟩, Finset.mem_univ _⟩
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hp1 : 0 < p - 1 := by linarith
  have hq : 0 < 1 / (p - 1) := by positivity
  set M : ℝ := Finset.univ.sup' hne lam
  obtain ⟨m₀, _, hm₀⟩ := Finset.exists_mem_eq_sup' hne lam
  have hcont : Continuous (schattenMass lam γ p) := by
    unfold schattenMass
    refine continuous_finsetSum Finset.univ fun m _ => ?_
    exact (((continuous_const.sub continuous_id).max continuous_const).div_const γ).rpow_const
      (fun _ => Or.inr (le_of_lt hq))
  have hanti : Antitone (schattenMass lam γ p) := by
    intro a b hab
    unfold schattenMass
    refine Finset.sum_le_sum fun m _ => ?_
    exact Real.rpow_le_rpow
      (div_nonneg (le_max_right _ _) (le_of_lt hγ))
      (div_le_div_of_nonneg_right (max_le_max_right 0 (by linarith)) (le_of_lt hγ))
      (le_of_lt hq)
  have hf_M : schattenMass lam γ p M = 0 := by
    unfold schattenMass
    refine Finset.sum_eq_zero fun m _ => ?_
    have hle : lam m ≤ M := Finset.le_sup' lam (Finset.mem_univ m)
    rw [max_eq_right (by linarith), zero_div, Real.zero_rpow (ne_of_gt hq)]
  set step : ℝ := γ * (N : ℝ) ^ (p - 1)
  have hstep_pos : 0 < step := mul_pos hγ (Real.rpow_pos_of_pos hNpos (p - 1))
  have hf_lo : (N : ℝ) ≤ schattenMass lam γ p (M - step) := by
    unfold schattenMass
    have hsingle := Finset.single_le_sum
      (f := fun m : Fin N => (max (lam m - (M - step)) 0 / γ) ^ (1 / (p - 1)))
      (fun m _ => Real.rpow_nonneg (div_nonneg (le_max_right _ _) (le_of_lt hγ)) _)
      (Finset.mem_univ m₀)
    have hval : (max (lam m₀ - (M - step)) 0 / γ) ^ (1 / (p - 1)) = (N : ℝ) := by
      rw [← hm₀]
      have hsub : M - (M - step) = step := by ring
      rw [hsub, max_eq_left (le_of_lt hstep_pos)]
      have hdiv : step / γ = (N : ℝ) ^ (p - 1) := by
        dsimp only [step]
        field_simp [ne_of_gt hγ]
      rw [hdiv, ← Real.rpow_mul (le_of_lt hNpos), mul_one_div_cancel (ne_of_gt hp1), Real.rpow_one]
    linarith
  obtain ⟨τ, _, hτ_eq⟩ := intermediate_value_Icc' (by linarith : M - step ≤ M) hcont.continuousOn
    ⟨by linarith, hf_lo⟩
  have hstrict : ∀ a b : ℝ, a < b → 0 < schattenMass lam γ p b →
      schattenMass lam γ p b < schattenMass lam γ p a := by
    intro a b hab hpos
    have hex : ∃ m : Fin N, 0 < (max (lam m - b) 0 / γ) ^ (1 / (p - 1)) := by
      by_contra hall
      push Not at hall
      have hle : schattenMass lam γ p b ≤ 0 := Finset.sum_nonpos fun m _ => hall m
      linarith
    obtain ⟨m₁, hm₁⟩ := hex
    have hsub : 0 < lam m₁ - b := by
      rcases le_or_gt (lam m₁ - b) 0 with hle | hgt
      · rw [max_eq_right hle, zero_div, Real.zero_rpow (ne_of_gt hq)] at hm₁; linarith
      · exact hgt
    unfold schattenMass
    refine Finset.sum_lt_sum (fun m _ => Real.rpow_le_rpow
        (div_nonneg (le_max_right _ _) (le_of_lt hγ))
        (div_le_div_of_nonneg_right (max_le_max_right 0 (by linarith)) (le_of_lt hγ))
        (le_of_lt hq)) ?_
    refine ⟨m₁, Finset.mem_univ m₁, ?_⟩
    refine Real.rpow_lt_rpow (div_nonneg (le_max_right _ _) (le_of_lt hγ)) ?_ hq
    rw [max_eq_left (le_of_lt hsub), max_eq_left (by linarith : 0 ≤ lam m₁ - a)]
    exact div_lt_div_of_pos_right (by linarith) hγ
  have huniq : ∀ τ' : ℝ, schattenMass lam γ p τ' = (N : ℝ) → τ' = τ := by
    intro τ' hτ'_eq
    rcases lt_trichotomy τ' τ with hlt | heq | hgt
    · linarith [hstrict τ' τ hlt (by linarith)]
    · exact heq
    · linarith [hstrict τ τ' hgt (by linarith)]
  refine ⟨⟨τ, hτ_eq, huniq⟩, fun τ' hτ'_eq _ => ?_⟩
  by_contra hge
  push Not at hge
  have := hanti hge
  linarith

/-- **Theorem 3.2 — Schatten-`p` Nematic Lohe Global Optimality & Exact Bregman Gap Identity (`p > 1`).**
For `0 < N`, `p > 1`, `γ > 0`, and threshold `τ` solving `schattenMass lam γ p τ = N`, let
`σ* := schattenSpectrum lam γ p τ`. Then:
1. `∀ m, 0 ≤ σ* m` and `∑_m σ* m = N`;
2. **Exact Bregman Gap Identity** for every `σ : Fin N → ℝ` with `∑_m σ m = N` (nonnegative when `∀ m, 0 ≤ σ m`):
     `E_p(λ, γ; σ) - E_p(λ, γ; σ*) = (γ / (2 p)) ∑_m ((σ m)^p - (σ* m)^p - p (σ* m)^(p-1) (σ m - σ* m)) + (1/2) ∑_m max(τ - λ_m, 0) σ m`;
3. For every nonnegative spectrum `σ ≥ 0` with `∑_m σ m = N`,
     `E_p(λ, γ; σ*) ≤ E_p(λ, γ; σ)`, with equality IF AND ONLY IF `σ = σ*`. -/
theorem schatten_p_lohe_global_minimizer
    {N : ℕ} (lam : Fin N → ℝ) {γ p τ : ℝ}
    (hγ : 0 < γ) (hp : 1 < p) (hτ : schattenMass lam γ p τ = (N : ℝ)) :
    let σstar := schattenSpectrum lam γ p τ
    (∀ m : Fin N, 0 ≤ σstar m) ∧
    (∑ m : Fin N, σstar m) = (N : ℝ) ∧
    (∀ σ : Fin N → ℝ, (∑ m : Fin N, σ m) = (N : ℝ) →
      schattenLoheEnergy lam γ p σ - schattenLoheEnergy lam γ p σstar =
        (γ / (2 * p)) * ∑ m : Fin N,
          ((σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m)) +
        (1 / 2 : ℝ) * ∑ m : Fin N, max (τ - lam m) 0 * σ m) ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 ≤ σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      schattenLoheEnergy lam γ p σstar ≤ schattenLoheEnergy lam γ p σ ∧
      (schattenLoheEnergy lam γ p σ = schattenLoheEnergy lam γ p σstar ↔ σ = σstar)) := by
  intro σstar
  have hp0 : 0 < p := by linarith
  have hp1 : 0 < p - 1 := by linarith
  have hσ_nn : ∀ m : Fin N, 0 ≤ σstar m := fun m =>
    Real.rpow_nonneg (div_nonneg (le_max_right _ _) (le_of_lt hγ)) _
  have hσ_sum : ∑ m : Fin N, σstar m = (N : ℝ) := hτ
  have hpow : ∀ m : Fin N, γ * (σstar m) ^ (p - 1) = max (lam m - τ) 0 := by
    intro m
    dsimp only [σstar, schattenSpectrum]
    rw [← Real.rpow_mul (div_nonneg (le_max_right _ _) (le_of_lt hγ)),
      one_div_mul_cancel (ne_of_gt hp1), Real.rpow_one]
    exact mul_div_cancel₀ _ (ne_of_gt hγ)
  have hcomp : ∀ m : Fin N, max (τ - lam m) 0 * σstar m = 0 := by
    intro m
    dsimp only [σstar, schattenSpectrum]
    rcases le_or_gt (lam m) τ with hle | hgt
    · rw [max_eq_right (by linarith : lam m - τ ≤ 0), zero_div,
        Real.zero_rpow (ne_of_gt (by positivity : 0 < 1 / (p - 1))), mul_zero]
    · rw [max_eq_right (by linarith : τ - lam m ≤ 0), zero_mul]
  have hlam_decomp : ∀ m : Fin N,
      lam m = τ + γ * (σstar m) ^ (p - 1) - max (τ - lam m) 0 := by
    intro m
    rw [hpow m]
    rcases le_or_gt (lam m) τ with hle | hgt
    · rw [max_eq_right (by linarith : lam m - τ ≤ 0),
        max_eq_left (by linarith : 0 ≤ τ - lam m)]; ring
    · rw [max_eq_left (by linarith : 0 ≤ lam m - τ),
        max_eq_right (by linarith : τ - lam m ≤ 0)]; ring
  have hgap : ∀ σ : Fin N → ℝ, (∑ m : Fin N, σ m) = (N : ℝ) →
      schattenLoheEnergy lam γ p σ - schattenLoheEnergy lam γ p σstar =
        (γ / (2 * p)) * ∑ m : Fin N,
          ((σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m)) +
        (1 / 2 : ℝ) * ∑ m : Fin N, max (τ - lam m) 0 * σ m := by
    intro σ hsum
    have htr0 : ∑ m : Fin N, (σ m - σstar m) = 0 := by
      rw [Finset.sum_sub_distrib, hsum, hσ_sum, sub_self]
    have hlin :
        ∑ m : Fin N, lam m * (σ m - σstar m) =
          γ * (∑ m : Fin N, (σstar m) ^ (p - 1) * (σ m - σstar m)) -
            ∑ m : Fin N, max (τ - lam m) 0 * σ m := by
      have hpt : ∀ m : Fin N,
          lam m * (σ m - σstar m) =
            τ * (σ m - σstar m) + γ * ((σstar m) ^ (p - 1) * (σ m - σstar m)) -
              max (τ - lam m) 0 * σ m := by
        intro m
        conv_lhs => rw [hlam_decomp m]
        have hc := hcomp m
        nlinarith
      rw [Finset.sum_congr rfl fun m _ => hpt m, Finset.sum_sub_distrib, Finset.sum_add_distrib,
        ← Finset.mul_sum, ← Finset.mul_sum, htr0, mul_zero, zero_add]
    unfold schattenLoheEnergy
    have h1 :
        (-(1 / 2 : ℝ) * ∑ m : Fin N, lam m * σ m + (γ / (2 * p)) * ∑ m : Fin N, (σ m) ^ p) -
        (-(1 / 2 : ℝ) * ∑ m : Fin N, lam m * σstar m + (γ / (2 * p)) * ∑ m : Fin N, (σstar m) ^ p) =
        -(1 / 2 : ℝ) * (∑ m : Fin N, lam m * (σ m - σstar m)) +
          (γ / (2 * p)) * ∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p) := by
      have ha : (∑ m : Fin N, lam m * σ m) - (∑ m : Fin N, lam m * σstar m) =
          ∑ m : Fin N, lam m * (σ m - σstar m) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun m _ => by ring
      have hb : (∑ m : Fin N, (σ m) ^ p) - (∑ m : Fin N, (σstar m) ^ p) =
          ∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p) := (Finset.sum_sub_distrib _ _).symm
      rw [← ha, ← hb]
      ring
    rw [h1, hlin]
    have hsplit :
        (∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m))) =
          (∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p)) -
          p * (∑ m : Fin N, (σstar m) ^ (p - 1) * (σ m - σstar m)) := by
      rw [Finset.sum_sub_distrib, Finset.mul_sum]
      congr 1
      refine Finset.sum_congr rfl fun m _ => by ring
    rw [hsplit]
    field_simp [ne_of_gt hp0]
    ring
  refine ⟨hσ_nn, hσ_sum, hgap, fun σ hσ_nonneg hsum => ?_⟩
  have hcoef : 0 < γ / (2 * p) := by positivity
  have hbreg_nn : ∀ m : Fin N,
      0 ≤ (σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m) :=
    fun m => (rpow_bregman_nonneg_and_eq_iff hp (hσ_nonneg m) (hσ_nn m)).1
  have hsum_breg :
      0 ≤ ∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m)) :=
    Finset.sum_nonneg fun m _ => hbreg_nn m
  have hsum_comp : 0 ≤ ∑ m : Fin N, max (τ - lam m) 0 * σ m :=
    Finset.sum_nonneg fun m _ => mul_nonneg (le_max_right _ _) (hσ_nonneg m)
  have hg := hgap σ hsum
  refine ⟨by nlinarith, ?_⟩
  constructor
  · intro heq
    have hb0 :
        ∑ m : Fin N, ((σ m) ^ p - (σstar m) ^ p - p * (σstar m) ^ (p - 1) * (σ m - σstar m)) = 0 := by
      nlinarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun m _ => hbreg_nn m)).mp hb0
    funext m
    exact ((rpow_bregman_nonneg_and_eq_iff hp (hσ_nonneg m) (hσ_nn m)).2).mp
      (hall m (Finset.mem_univ m))
  · intro hEq; rw [hEq]

/-- **Theorem 3.3 — Schatten-`p` Generalization: Recovers General-`t` Positive-Spectral Diffusion Nyström (`∀ t > 0`).**
For ANY diffusion time `t > 0`, setting `p := 1 + 1 / (2 t) > 1` (so `1 / (p - 1) = 2 t`) and
`γ_Nys(t) := (∑_m (max(λ_m, 0))^(2 t) / N)^(1 / (2 t)) > 0` (when `0 < ∑_m (max(λ_m, 0))^(2 t)`):
1. `τ = 0` solves the Schatten-`p` water-filling equation `schattenMass lam (γ_Nys t) p 0 = N`;
2. The UNIQUE global minimizer of `schattenLoheEnergy lam (γ_Nys t) p` over `{σ ≥ 0 | ∑ σ = N}`
   is the exact power-law positive-spectral Nyström spectrum:
     `σ*_m = N · (max(λ_m, 0))^(2 t) / ∑_k (max(λ_k, 0))^(2 t)`.
   (Note: Schatten-`p` retains the hard threshold `σ*_m = 0` whenever `λ_m ≤ τ`; full-rank
   cures are provided by Theorems 3.4–3.7 below.) -/
theorem schatten_p_lohe_eq_diffusionNystrom_t
    {N : ℕ} (hN : 0 < N) (lam : Fin N → ℝ) {t : ℝ} (ht : 0 < t)
    (hZ : 0 < ∑ m : Fin N, (max (lam m) 0) ^ (2 * t)) :
    let p : ℝ := 1 + 1 / (2 * t)
    let Z : ℝ := ∑ m : Fin N, (max (lam m) 0) ^ (2 * t)
    let γ_t : ℝ := (Z / (N : ℝ)) ^ (1 / (2 * t))
    let σ_Nys : Fin N → ℝ := fun m => (N : ℝ) * (max (lam m) 0) ^ (2 * t) / Z
    1 < p ∧
    0 < γ_t ∧
    schattenMass lam γ_t p 0 = (N : ℝ) ∧
    schattenSpectrum lam γ_t p 0 = σ_Nys ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 ≤ σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      schattenLoheEnergy lam γ_t p σ_Nys ≤ schattenLoheEnergy lam γ_t p σ ∧
      (schattenLoheEnergy lam γ_t p σ = schattenLoheEnergy lam γ_t p σ_Nys ↔ σ = σ_Nys)) := by
  intro p Z γ_t σ_Nys
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have h2t : 0 < 2 * t := by linarith
  have hp : 1 < p := by dsimp only [p]; linarith [div_pos zero_lt_one h2t]
  have hexp : 1 / (p - 1) = 2 * t := by
    dsimp only [p]
    field_simp [ne_of_gt h2t]
    ring
  have hγ_pos : 0 < γ_t := Real.rpow_pos_of_pos (div_pos hZ hNpos) _
  have hγ_pow : γ_t ^ (2 * t) = Z / (N : ℝ) := by
    dsimp only [γ_t]
    rw [← Real.rpow_mul (le_of_lt (div_pos hZ hNpos)), one_div_mul_cancel (ne_of_gt h2t),
      Real.rpow_one]
  have hspec_eq : schattenSpectrum lam γ_t p 0 = σ_Nys := by
    funext m
    dsimp only [schattenSpectrum, σ_Nys]
    rw [sub_zero, hexp, Real.div_rpow (le_max_right _ _) (le_of_lt hγ_pos), hγ_pow]
    field_simp [ne_of_gt hNpos, ne_of_gt hZ]
  have hmass : schattenMass lam γ_t p 0 = (N : ℝ) := by
    change ∑ m : Fin N, schattenSpectrum lam γ_t p 0 m = (N : ℝ)
    rw [hspec_eq]
    dsimp only [σ_Nys]
    rw [← Finset.sum_div, ← Finset.mul_sum]
    change (N : ℝ) * Z / Z = (N : ℝ)
    exact mul_div_cancel_right₀ (N : ℝ) (ne_of_gt hZ)
  have hmin := (schatten_p_lohe_global_minimizer lam hγ_pos hp hmass).2.2.2
  rw [hspec_eq] at hmin
  exact ⟨hp, hγ_pos, hmass, hspec_eq, hmin⟩

/-- **Theorem 3.4 — Full-Rank Cure 1: Von Neumann Entropic Lohe ≡ Exact Graph Heat Kernel (Zero Rank Collapse).**
For `0 < N`, any spectrum `lam : Fin N → ℝ`, and EVERY inverse temperature `β > 0`, let
`σ* := heatKernelSpectrum lam β`. Then:
1. **Strict Full-Rank**: `∀ m, 0 < σ* m` (ZERO eigenmode ever vanishes for any `β > 0`) and
   `∑_m σ* m = N`;
2. **Laplacian Heat-Kernel Form**: for any shift `d : ℝ` (e.g., `d`-regular graph with `μ_m = d - λ_m`),
     `σ* m = N exp(-β (d - λ_m)) / ∑_k exp(-β (d - λ_k))`;
3. **Exact KL-Divergence Gap Identity** for every `σ ≥ 0` with `∑_m σ m = N`:
     `F_β(λ; σ) - F_β(λ; σ*) = (1 / (2 β)) ∑_m (σ m log(σ m / σ* m) - σ m + σ* m)`;
4. **Global Optimality & Uniqueness**: `F_β(λ; σ*) ≤ F_β(λ; σ)`, with equality iff `σ = σ*`. -/
theorem entropicLohe_eq_graphHeatKernel_full_rank
    {N : ℕ} (hN : 0 < N) (lam : Fin N → ℝ) {β : ℝ} (hβ : 0 < β) :
    let σstar := heatKernelSpectrum lam β
    (∀ m : Fin N, 0 < σstar m) ∧
    (∑ m : Fin N, σstar m) = (N : ℝ) ∧
    (∀ d : ℝ, ∀ m : Fin N,
      σstar m = (N : ℝ) * Real.exp (-β * (d - lam m)) /
        (∑ k : Fin N, Real.exp (-β * (d - lam k)))) ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 ≤ σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      entropicLoheEnergy lam β σ - entropicLoheEnergy lam β σstar =
        (1 / (2 * β)) * ∑ m : Fin N, (σ m * Real.log (σ m / σstar m) - σ m + σstar m)) ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 ≤ σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      entropicLoheEnergy lam β σstar ≤ entropicLoheEnergy lam β σ ∧
      (entropicLoheEnergy lam β σ = entropicLoheEnergy lam β σstar ↔ σ = σstar)) := by
  intro σstar
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  set Z : ℝ := ∑ k : Fin N, Real.exp (β * lam k)
  have hZpos : 0 < Z := Finset.sum_pos (fun k _ => Real.exp_pos _) ⟨⟨0, hN⟩, Finset.mem_univ _⟩
  have hσ_pos : ∀ m : Fin N, 0 < σstar m := fun m =>
    div_pos (mul_pos hNpos (Real.exp_pos _)) hZpos
  have hσ_sum : ∑ m : Fin N, σstar m = (N : ℝ) := by
    dsimp only [σstar, heatKernelSpectrum]
    rw [← Finset.sum_div, ← Finset.mul_sum]
    exact mul_div_cancel_right₀ (N : ℝ) (ne_of_gt hZpos)
  have hshift : ∀ d : ℝ, ∀ m : Fin N,
      σstar m = (N : ℝ) * Real.exp (-β * (d - lam m)) /
        (∑ k : Fin N, Real.exp (-β * (d - lam k))) := by
    intro d m
    dsimp only [σstar, heatKernelSpectrum]
    have hfac : ∀ x : ℝ, Real.exp (-β * (d - x)) = Real.exp (-β * d) * Real.exp (β * x) := by
      intro x; rw [← Real.exp_add]; congr 1; ring
    simp_rw [hfac, ← Finset.mul_sum]
    have hexp_ne : Real.exp (-β * d) ≠ 0 := ne_of_gt (Real.exp_pos _)
    field_simp [hexp_ne, ne_of_gt hZpos]
  have hlog_star : ∀ m : Fin N,
      Real.log (σstar m) = Real.log ((N : ℝ) / Z) + β * lam m := by
    intro m
    have hrew : σstar m = ((N : ℝ) / Z) * Real.exp (β * lam m) := by
      dsimp only [σstar, heatKernelSpectrum]; ring
    rw [hrew, Real.log_mul (ne_of_gt (div_pos hNpos hZpos)) (ne_of_gt (Real.exp_pos _)),
      Real.log_exp]
  have hgap : ∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 ≤ σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      entropicLoheEnergy lam β σ - entropicLoheEnergy lam β σstar =
        (1 / (2 * β)) * ∑ m : Fin N, (σ m * Real.log (σ m / σstar m) - σ m + σstar m) := by
    intro σ hσ_nn hsum
    have htr0 : ∑ m : Fin N, (σ m - σstar m) = 0 := by
      rw [Finset.sum_sub_distrib, hsum, hσ_sum, sub_self]
    have hpt : ∀ m : Fin N,
        σ m * Real.log (σ m) - σstar m * Real.log (σstar m) -
          β * lam m * (σ m - σstar m) =
        (σ m * Real.log (σ m / σstar m) - σ m + σstar m) +
          (Real.log ((N : ℝ) / Z) + 1) * (σ m - σstar m) := by
      intro m
      have hlam_eq : β * lam m = Real.log (σstar m) - Real.log ((N : ℝ) / Z) := by
        linarith [hlog_star m]
      rw [hlam_eq]
      rcases eq_or_lt_of_le (hσ_nn m) with hm0 | hm_pos
      · rw [← hm0]
        simp only [zero_div, Real.log_zero, mul_zero, zero_sub, sub_zero]
        ring
      · rw [Real.log_div (ne_of_gt hm_pos) (ne_of_gt (hσ_pos m))]
        ring
    have hsum_id :
        ∑ m : Fin N, (σ m * Real.log (σ m) - σstar m * Real.log (σstar m) -
            β * lam m * (σ m - σstar m)) =
          ∑ m : Fin N, (σ m * Real.log (σ m / σstar m) - σ m + σstar m) := by
      rw [Finset.sum_congr rfl fun m _ => hpt m, Finset.sum_add_distrib, ← Finset.mul_sum,
        htr0, mul_zero, add_zero]
    unfold entropicLoheEnergy
    have hdiff :
        (-(1 / 2 : ℝ) * ∑ m : Fin N, lam m * σ m +
          (1 / (2 * β)) * ∑ m : Fin N, σ m * Real.log (σ m)) -
        (-(1 / 2 : ℝ) * ∑ m : Fin N, lam m * σstar m +
          (1 / (2 * β)) * ∑ m : Fin N, σstar m * Real.log (σstar m)) =
        (1 / (2 * β)) * ∑ m : Fin N, (σ m * Real.log (σ m) - σstar m * Real.log (σstar m) -
          β * lam m * (σ m - σstar m)) := by
      simp_rw [Finset.sum_sub_distrib]
      have hlin :
          ∑ m : Fin N, β * lam m * (σ m - σstar m) =
            β * ((∑ m : Fin N, lam m * σ m) - (∑ m : Fin N, lam m * σstar m)) := by
        rw [← Finset.sum_sub_distrib, Finset.mul_sum]
        refine Finset.sum_congr rfl fun m _ => by ring
      rw [hlin]
      field_simp [ne_of_gt hβ]
      ring
    rw [hdiff, hsum_id]
  refine ⟨hσ_pos, hσ_sum, hshift, hgap, fun σ hσ_nn hsum => ?_⟩
  have hcoef : 0 < 1 / (2 * β) := by positivity
  have hkl_nn : ∀ m : Fin N, 0 ≤ σ m * Real.log (σ m / σstar m) - σ m + σstar m :=
    fun m => (kl_scalar_nonneg_and_eq_iff (hσ_nn m) (hσ_pos m)).1
  have hsum_nn : 0 ≤ ∑ m : Fin N, (σ m * Real.log (σ m / σstar m) - σ m + σstar m) :=
    Finset.sum_nonneg fun m _ => hkl_nn m
  have hg := hgap σ hσ_nn hsum
  refine ⟨by nlinarith, ?_⟩
  constructor
  · intro heq
    have h0 : ∑ m : Fin N, (σ m * Real.log (σ m / σstar m) - σ m + σstar m) = 0 := by nlinarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun m _ => hkl_nn m)).mp h0
    funext m
    exact ((kl_scalar_nonneg_and_eq_iff (hσ_nn m) (hσ_pos m)).2).mp (hall m (Finset.mem_univ m))
  · intro hEq; rw [hEq]

/-- **Theorem 3.5 — Matrix-Level Graph Heat Kernel Positivity & Unconditional No-Collapse (`2 ≤ N`).**
For any symmetric matrix `K` (`hK : K.IsHermitian`) with `2 ≤ N` and ANY `β > 0`, the heat-kernel
Gram matrix `heatKernelGram hK β` is strictly positive definite (`PosDef`), has trace `N`, and
satisfies `1 < participationRatio (heatKernelGram hK β)` (rank-1 collapse is strictly impossible). -/
theorem entropicLohe_heatKernel_matrix_posDef_and_no_collapse
    {N : ℕ} (hN2 : 2 ≤ N) {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    {β : ℝ} (hβ : 0 < β) :
    (heatKernelGram hK β).PosDef ∧
    (heatKernelGram hK β).trace = (N : ℝ) ∧
    1 < participationRatio (heatKernelGram hK β) := by
  have hN : 0 < N := by omega
  obtain ⟨hpos, hsum, _, _, _⟩ := entropicLohe_eq_graphHeatKernel_full_rank hN hK.eigenvalues hβ
  exact ⟨spectralMatrix_posDef hK hpos,
    by rw [heatKernelGram, spectralMatrix_trace hK, hsum],
    spectralMatrix_pos_PR_gt_one hN2 hK hpos⟩

/-- **Theorem 3.6 — Existence & Uniqueness of the Burg Resolvent Threshold (`τ > max_m λ_m`).**
For `0 < N`, any real spectrum `lam : Fin N → ℝ`, and ANY `α > 0`, there exists a UNIQUE
shift `τ : ℝ` strictly above the entire spectrum (`∀ m, lam m < τ`) solving
`∑_m α / (τ - λ_m) = N`. -/
theorem burg_resolvent_threshold_exists_unique
    {N : ℕ} (hN : 0 < N) (lam : Fin N → ℝ) {α : ℝ} (hα : 0 < α) :
    ∃! τ : ℝ, (∀ m : Fin N, lam m < τ) ∧ resolventMass lam α τ = (N : ℝ) := by
  have hne : (Finset.univ : Finset (Fin N)).Nonempty := ⟨⟨0, hN⟩, Finset.mem_univ _⟩
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  set M : ℝ := Finset.univ.sup' hne lam
  obtain ⟨m₀, _, hm₀⟩ := Finset.exists_mem_eq_sup' hne lam
  set τ_lo : ℝ := M + α / (2 * (N : ℝ))
  set τ_hi : ℝ := M + α + 1
  have hlo_gt : M < τ_lo := by dsimp only [τ_lo]; linarith [div_pos hα (by linarith : (0 : ℝ) < 2 * (N : ℝ))]
  have hlo_le_hi : τ_lo ≤ τ_hi := by
    dsimp only [τ_lo, τ_hi]
    have h1 : α / (2 * (N : ℝ)) ≤ α := by
      rw [div_le_iff₀ (by linarith : (0 : ℝ) < 2 * (N : ℝ))]
      have hN1 : (1 : ℝ) ≤ (N : ℝ) := Nat.one_le_cast.mpr hN
      nlinarith
    linarith
  have hcont : ContinuousOn (resolventMass lam α) (Set.Icc τ_lo τ_hi) := by
    unfold resolventMass
    refine continuousOn_finsetSum Finset.univ fun m _ => ?_
    refine ContinuousOn.div continuousOn_const (continuousOn_id.sub continuousOn_const) ?_
    intro x hx
    have hle : lam m ≤ M := Finset.le_sup' lam (Finset.mem_univ m)
    exact ne_of_gt (by linarith [hx.1])
  have hf_lo : (N : ℝ) ≤ resolventMass lam α τ_lo := by
    unfold resolventMass
    have hsingle := Finset.single_le_sum
      (f := fun m : Fin N => α / (τ_lo - lam m))
      (fun m _ => div_nonneg (le_of_lt hα) (by linarith [Finset.le_sup' lam (Finset.mem_univ m)]))
      (Finset.mem_univ m₀)
    have hval : α / (τ_lo - lam m₀) = 2 * (N : ℝ) := by
      rw [← hm₀]
      dsimp only [τ_lo]
      have hsub : M + α / (2 * (N : ℝ)) - M = α / (2 * (N : ℝ)) := by ring
      rw [hsub]
      field_simp [ne_of_gt hα, ne_of_gt hNpos]
    linarith
  have hf_hi : resolventMass lam α τ_hi ≤ (N : ℝ) := by
    unfold resolventMass
    calc
      ∑ m : Fin N, α / (τ_hi - lam m) ≤ ∑ _m : Fin N, (1 : ℝ) := by
        refine Finset.sum_le_sum fun m _ => ?_
        have hle : lam m ≤ M := Finset.le_sup' lam (Finset.mem_univ m)
        have hden : 0 < τ_hi - lam m := by dsimp only [τ_hi]; linarith
        rw [div_le_one hden]
        dsimp only [τ_hi]; linarith
      _ = (N : ℝ) := by
        simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul, mul_one]
  obtain ⟨τ, hτ_mem, hτ_eq⟩ := intermediate_value_Icc' hlo_le_hi hcont ⟨hf_hi, hf_lo⟩
  have hτ_gt : ∀ m : Fin N, lam m < τ := fun m => by
    have hle : lam m ≤ M := Finset.le_sup' lam (Finset.mem_univ m)
    linarith [hτ_mem.1]
  refine ⟨τ, ⟨hτ_gt, hτ_eq⟩, ?_⟩
  intro τ' ⟨hτ'_gt, hτ'_eq⟩
  have hstrict : ∀ a b : ℝ, (∀ m, lam m < a) → a < b →
      resolventMass lam α b < resolventMass lam α a := by
    intro a b ha hab
    unfold resolventMass
    refine Finset.sum_lt_sum_of_nonempty hne fun m _ => ?_
    exact div_lt_div_of_pos_left hα (by linarith [ha m]) (by linarith)
  rcases lt_trichotomy τ' τ with hlt | heq | hgt
  · linarith [hstrict τ' τ hτ'_gt hlt]
  · exact heq
  · linarith [hstrict τ τ' hτ_gt hgt]

/-- **Theorem 3.7 — Full-Rank Cure 2: Burg Log-Det Lohe ≡ Exact Graph Laplacian Resolvent (Zero Rank Collapse).**
For `0 < N`, `K.IsHermitian`, `α > 0`, and `τ` with `∀ m, hK.eigenvalues m < τ` and
`resolventMass hK.eigenvalues α τ = N`, let `σ* := resolventSpectrum hK.eigenvalues α τ` and
`G_res := resolventGram hK α τ`. Then:
1. **Strict Full-Rank**: `∀ m, 0 < σ* m`, `∑_m σ* m = N`, and for any `d : ℝ`,
   `σ* m = α / ((τ - d) + (d - λ_m))`;
2. **Exact Burg-Divergence Gap Identity** for every `σ > 0` with `∑_m σ m = N`:
     `B_α(λ; σ) - B_α(λ; σ*) = (α / 2) ∑_m (σ m / σ* m - 1 - log(σ m / σ* m))`;
3. **Global Optimality & Uniqueness**: `B_α(λ; σ*) ≤ B_α(λ; σ)`, with equality iff `σ = σ*`;
4. **Exact Matrix Resolvent Identity**: `G_res.PosDef`, `G_res.trace = N`,
   `(τ • 1 - K) * G_res = α • 1` (literally `G_res = α (τ I - K)⁻¹`), and whenever `2 ≤ N`,
   `1 < participationRatio G_res` (rank-1 collapse is strictly impossible). -/
theorem burgLogDetLohe_eq_laplacianResolvent_full_rank
    {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.IsHermitian)
    {α τ : ℝ} (hα : 0 < α) (hτ_gt : ∀ m : Fin N, hK.eigenvalues m < τ)
    (hτ_eq : resolventMass hK.eigenvalues α τ = (N : ℝ)) :
    let σstar := resolventSpectrum hK.eigenvalues α τ
    let Gres := resolventGram hK α τ
    (∀ m : Fin N, 0 < σstar m) ∧
    (∑ m : Fin N, σstar m) = (N : ℝ) ∧
    (∀ d : ℝ, ∀ m : Fin N, σstar m = α / ((τ - d) + (d - hK.eigenvalues m))) ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 < σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      burgLogDetLoheEnergy hK.eigenvalues α σ - burgLogDetLoheEnergy hK.eigenvalues α σstar =
        (α / 2) * ∑ m : Fin N, (σ m / σstar m - 1 - Real.log (σ m / σstar m))) ∧
    (∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 < σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      burgLogDetLoheEnergy hK.eigenvalues α σstar ≤ burgLogDetLoheEnergy hK.eigenvalues α σ ∧
      (burgLogDetLoheEnergy hK.eigenvalues α σ = burgLogDetLoheEnergy hK.eigenvalues α σstar ↔
        σ = σstar)) ∧
    Gres.PosDef ∧
    Gres.trace = (N : ℝ) ∧
    (τ • (1 : Matrix (Fin N) (Fin N) ℝ) - K) * Gres = α • (1 : Matrix (Fin N) (Fin N) ℝ) ∧
    (2 ≤ N → 1 < participationRatio Gres) := by
  intro σstar Gres
  have hσ_pos : ∀ m : Fin N, 0 < σstar m := fun m => div_pos hα (by linarith [hτ_gt m])
  have hσ_sum : ∑ m : Fin N, σstar m = (N : ℝ) := hτ_eq
  have hshift : ∀ d : ℝ, ∀ m : Fin N, σstar m = α / ((τ - d) + (d - hK.eigenvalues m)) := by
    intro d m; dsimp only [σstar, resolventSpectrum]; congr 1; ring
  have hgap : ∀ σ : Fin N → ℝ, (∀ m : Fin N, 0 < σ m) → (∑ m : Fin N, σ m) = (N : ℝ) →
      burgLogDetLoheEnergy hK.eigenvalues α σ - burgLogDetLoheEnergy hK.eigenvalues α σstar =
        (α / 2) * ∑ m : Fin N, (σ m / σstar m - 1 - Real.log (σ m / σstar m)) := by
    intro σ hσ_p hsum
    have htr0 : ∑ m : Fin N, (σ m - σstar m) = 0 := by
      rw [Finset.sum_sub_distrib, hsum, hσ_sum, sub_self]
    have hlam : ∀ m : Fin N, hK.eigenvalues m = τ - α / σstar m := by
      intro m
      dsimp only [σstar, resolventSpectrum]
      have hden : τ - hK.eigenvalues m ≠ 0 := ne_of_gt (by linarith [hτ_gt m])
      field_simp [ne_of_gt hα, hden]
      ring
    have hlin :
        ∑ m : Fin N, hK.eigenvalues m * (σ m - σstar m) =
          -α * ∑ m : Fin N, (σ m / σstar m - 1) := by
      have hpt : ∀ m : Fin N,
          hK.eigenvalues m * (σ m - σstar m) =
            τ * (σ m - σstar m) - α * (σ m / σstar m - 1) := by
        intro m
        rw [hlam m]
        field_simp [ne_of_gt (hσ_pos m)]
      rw [Finset.sum_congr rfl fun m _ => hpt m, Finset.sum_sub_distrib, ← Finset.mul_sum,
        ← Finset.mul_sum, htr0, mul_zero, zero_sub, neg_mul]
    have hlog :
        (∑ m : Fin N, Real.log (σ m)) - (∑ m : Fin N, Real.log (σstar m)) =
          ∑ m : Fin N, Real.log (σ m / σstar m) := by
      rw [← Finset.sum_sub_distrib]
      refine Finset.sum_congr rfl fun m _ =>
        (Real.log_div (ne_of_gt (hσ_p m)) (ne_of_gt (hσ_pos m))).symm
    unfold burgLogDetLoheEnergy
    have hdiff :
        (-(1 / 2 : ℝ) * ∑ m : Fin N, hK.eigenvalues m * σ m - (α / 2) * ∑ m : Fin N, Real.log (σ m)) -
        (-(1 / 2 : ℝ) * ∑ m : Fin N, hK.eigenvalues m * σstar m - (α / 2) * ∑ m : Fin N, Real.log (σstar m)) =
        -(1 / 2 : ℝ) * (∑ m : Fin N, hK.eigenvalues m * (σ m - σstar m)) -
          (α / 2) * ((∑ m : Fin N, Real.log (σ m)) - (∑ m : Fin N, Real.log (σstar m))) := by
      have ha : (∑ m : Fin N, hK.eigenvalues m * σ m) - (∑ m : Fin N, hK.eigenvalues m * σstar m) =
          ∑ m : Fin N, hK.eigenvalues m * (σ m - σstar m) := by
        rw [← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun m _ => by ring
      rw [← ha]
      ring
    rw [hdiff, hlin, hlog]
    rw [Finset.sum_sub_distrib (f := fun m : Fin N => σ m / σstar m - 1)]
    ring
  -- Matrix resolvent identity: `(τ • 1 - K) * Gres = α • 1`
  have hmat_res : (τ • (1 : Matrix (Fin N) (Fin N) ℝ) - K) * Gres =
      α • (1 : Matrix (Fin N) (Fin N) ℝ) := by
    set U : Matrix (Fin N) (Fin N) ℝ := (hK.eigenvectorUnitary : Matrix (Fin N) (Fin N) ℝ)
    have hUU : U * Uᵀ = 1 := unitary_mul_transpose hK
    have hUtU : Uᵀ * U = 1 := unitary_transpose_mul hK
    have hdiag_const : ∀ c : ℝ,
        Matrix.diagonal (fun _ : Fin N => c) = c • (1 : Matrix (Fin N) (Fin N) ℝ) := by
      intro c
      ext i j
      by_cases hij : i = j
      · subst hij; simp
      · simp [Matrix.diagonal_apply_ne _ hij, Matrix.one_apply_ne hij]
    have h1_spec : τ • (1 : Matrix (Fin N) (Fin N) ℝ) - K =
        spectralMatrix hK (fun m => τ - hK.eigenvalues m) := by
      have hK_eq : K = U * Matrix.diagonal hK.eigenvalues * Uᵀ := by
        conv_lhs => rw [spectral_eq_spectralMatrix hK]
        rfl
      have hI_eq : τ • (1 : Matrix (Fin N) (Fin N) ℝ) =
          U * Matrix.diagonal (fun _ => τ) * Uᵀ := by
        rw [hdiag_const τ, Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, hUU]
      conv_lhs => rw [hI_eq, hK_eq]
      unfold spectralMatrix
      have hdiag_sub : Matrix.diagonal (fun _ : Fin N => τ) - Matrix.diagonal hK.eigenvalues =
          Matrix.diagonal (fun m => τ - hK.eigenvalues m) := by
        ext i j; by_cases hij : i = j <;> simp [hij]
      rw [← Matrix.sub_mul, ← Matrix.mul_sub, hdiag_sub]
    rw [h1_spec]
    dsimp only [Gres, resolventGram]
    unfold spectralMatrix
    calc
      (U * Matrix.diagonal (fun m => τ - hK.eigenvalues m) * Uᵀ) * (U * Matrix.diagonal σstar * Uᵀ)
          = U * Matrix.diagonal (fun m => τ - hK.eigenvalues m) * (Uᵀ * U) *
              Matrix.diagonal σstar * Uᵀ := by simp only [Matrix.mul_assoc]
      _ = U * (Matrix.diagonal (fun m => τ - hK.eigenvalues m) * Matrix.diagonal σstar) * Uᵀ := by
            rw [hUtU, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = U * Matrix.diagonal (fun _ => α) * Uᵀ := by
            congr 2
            rw [Matrix.diagonal_mul_diagonal]
            congr 1
            funext m
            dsimp only [σstar, resolventSpectrum]
            exact mul_div_cancel₀ α (ne_of_gt (by linarith [hτ_gt m]))
      _ = α • (1 : Matrix (Fin N) (Fin N) ℝ) := by
            rw [hdiag_const α, Matrix.mul_smul, Matrix.mul_one, Matrix.smul_mul, hUU]
  refine ⟨hσ_pos, hσ_sum, hshift, hgap, fun σ hσ_p hsum => ?_,
    spectralMatrix_posDef hK hσ_pos, by dsimp only [Gres, resolventGram]; rw [spectralMatrix_trace hK, hσ_sum],
    hmat_res, fun hN2 => spectralMatrix_pos_PR_gt_one hN2 hK hσ_pos⟩
  have hburg_nn : ∀ m : Fin N, 0 ≤ σ m / σstar m - 1 - Real.log (σ m / σstar m) :=
    fun m => (burg_scalar_nonneg_and_eq_iff (hσ_p m) (hσ_pos m)).1
  have hsum_nn : 0 ≤ ∑ m : Fin N, (σ m / σstar m - 1 - Real.log (σ m / σstar m)) :=
    Finset.sum_nonneg fun m _ => hburg_nn m
  have hg := hgap σ hσ_p hsum
  refine ⟨by nlinarith, ?_⟩
  constructor
  · intro heq
    have h0 : ∑ m : Fin N, (σ m / σstar m - 1 - Real.log (σ m / σstar m)) = 0 := by nlinarith
    have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun m _ => hburg_nn m)).mp h0
    funext m
    exact ((burg_scalar_nonneg_and_eq_iff (hσ_p m) (hσ_pos m)).2).mp (hall m (Finset.mem_univ m))
  · intro hEq; rw [hEq]

/-- **Theorem 3.8 — Exact Sitewise Directional Derivative of Burg Log-Det Barrier & `D = N` Determinant Bridge.**
For any ensemble `z : Fin N → Fin D → ℝ`, site `i₀ : Fin N`, direction `δ : Fin D → ℝ`, and `α : ℝ`,
whenever `C := nematicCov z` is nonsingular (`0 < Matrix.det C`):
1. **Exact Determinant Derivative (Jacobi Formula)**:
   `HasDerivAt (ε ↦ det (nematicCov (update z i₀ (z i₀ + ε • δ)))) ((2 / N) det(C) ⟨C⁻¹ z_{i₀}, δ⟩) 0`;
2. **Unscaled Log-Det Barrier** (matching Theorem 3.7's `burgLogDetLoheEnergy ... α` and
   `(τ I - K) G_res = α I` at `D = N`):
   `HasDerivAt (ε ↦ -(α / 2) log det (nematicCov ...)) (-(α / N) ⟨C⁻¹ z_{i₀}, δ⟩) 0`
   (downhill sitewise repulsion force `+(α / N) C⁻¹ z_{i₀}`);
3. **Trace-Scaled Log-Det Barrier** (matching `burgLogDetLoheEnergy ... (α * N)` and
   `(τ I - K) G_res = (α N) I` at `D = N`):
   `HasDerivAt (ε ↦ -(α N / 2) log det (nematicCov ...)) (-α ⟨C⁻¹ z_{i₀}, δ⟩) 0`
   (downhill sitewise repulsion force `+α C⁻¹ z_{i₀}`);
4. **`D = N` Gram–Covariance Determinant Bridge**:
   whenever `D = N`, `Matrix.det (gramMatrix z) = (N : ℝ) ^ N * Matrix.det (nematicCov z)`
   (showing where Theorem 3.7's `σ > 0` Gram domain and Theorem 3.8's `0 < det C` domain coincide). -/
theorem burg_logDet_sitewise_directional_deriv
    {N D : ℕ} (z : Fin N → Fin D → ℝ) (i₀ : Fin N) (δ : Fin D → ℝ) (α : ℝ)
    (hdet : 0 < Matrix.det (nematicCov z)) :
    let C := nematicCov z
    HasDerivAt
      (fun ε : ℝ => Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ))))
      ((2 / (N : ℝ)) * Matrix.det C * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 ∧
    HasDerivAt
      (fun ε : ℝ => -(α / 2) * Real.log (Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))))
      (-(α / (N : ℝ)) * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 ∧
    HasDerivAt
      (fun ε : ℝ => -(α * (N : ℝ) / 2) * Real.log (Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))))
      (-α * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 ∧
    (D = N → Matrix.det (gramMatrix z) = (N : ℝ) ^ N * Matrix.det C) := by
  intro C
  have hN : 0 < N := lt_of_le_of_lt (Nat.zero_le _) i₀.isLt
  have hN0 : (N : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hN)
  have hunit : IsUnit C.det := isUnit_iff_ne_zero.mpr (ne_of_gt hdet)
  have hCmul : C * C⁻¹ = 1 := Matrix.mul_nonsing_inv C hunit
  have hCsymm : C⁻¹ᵀ = C⁻¹ := by
    dsimp only [C]
    rw [Matrix.transpose_nonsing_inv, nematicCov_transpose z]
  -- Exact quadratic rank-1/rank-2 update of `nematicCov`
  let A : Matrix (Fin D) (Fin D) ℝ :=
    fun k l => (z i₀ k * δ l + δ k * z i₀ l) / (N : ℝ)
  let B : Matrix (Fin D) (Fin D) ℝ :=
    fun k l => (δ k * δ l) / (N : ℝ)
  have hcov_eq : ∀ ε : ℝ,
      nematicCov (Function.update z i₀ (z i₀ + ε • δ)) = C + ε • A + ε ^ 2 • B := by
    intro ε
    ext k l
    simp only [nematicCov, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul, C, A, B]
    have hdiff :
        (∑ i : Fin N, Function.update z i₀ (z i₀ + ε • δ) i k *
            Function.update z i₀ (z i₀ + ε • δ) i l) -
          (∑ i : Fin N, z i k * z i l) =
          (z i₀ k * δ l + δ k * z i₀ l) * ε + (δ k * δ l) * ε ^ 2 := by
      rw [← Finset.sum_sub_distrib]
      have hpt : ∀ i : Fin N,
          Function.update z i₀ (z i₀ + ε • δ) i k *
              Function.update z i₀ (z i₀ + ε • δ) i l - z i k * z i l =
            if i = i₀ then (z i₀ k * δ l + δ k * z i₀ l) * ε + (δ k * δ l) * ε ^ 2 else 0 := by
        intro i
        by_cases hi : i = i₀
        · rw [hi]; simp; ring
        · simp only [Function.update_of_ne hi, hi, ↓reduceIte, sub_self]
      simp_rw [hpt]
      simp
    have hsum :
        (∑ i : Fin N, Function.update z i₀ (z i₀ + ε • δ) i k *
            Function.update z i₀ (z i₀ + ε • δ) i l) =
          (∑ i : Fin N, z i k * z i l) +
          (z i₀ k * δ l + δ k * z i₀ l) * ε + (δ k * δ l) * ε ^ 2 := by linarith
    rw [hsum]
    field_simp [hN0]
  -- Factor `C + ε A + ε² B = C * (1 + ε C⁻¹ A + ε² C⁻¹ B)`
  have hdet_eq : ∀ ε : ℝ,
      Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ))) =
        Matrix.det C * Matrix.det (1 + ε • (C⁻¹ * A) + ε ^ 2 • (C⁻¹ * B)) := by
    intro ε
    rw [hcov_eq ε, ← Matrix.det_mul]
    congr 1
    rw [Matrix.mul_add, Matrix.mul_add, Matrix.mul_one, Matrix.mul_smul, Matrix.mul_smul,
      ← Matrix.mul_assoc, ← Matrix.mul_assoc, hCmul, Matrix.one_mul, Matrix.one_mul]
  -- Compute `Matrix.trace (C⁻¹ * A) = (2 / N) * dot (C⁻¹ *ᵥ z i₀) δ`
  have htr_CA : Matrix.trace (C⁻¹ * A) = (2 / (N : ℝ)) * dot (Matrix.mulVec C⁻¹ (z i₀)) δ := by
    simp only [Matrix.trace, Matrix.diag_apply, Matrix.mul_apply, A]
    have hpt : ∀ k l : Fin D,
        C⁻¹ k l * ((z i₀ l * δ k + δ l * z i₀ k) / (N : ℝ)) =
          (1 / (N : ℝ)) * (C⁻¹ k l * z i₀ l * δ k) +
          (1 / (N : ℝ)) * (C⁻¹ k l * z i₀ k * δ l) := fun k l => by ring
    simp_rw [hpt, Finset.sum_add_distrib, ← Finset.mul_sum]
    have ht1 : (∑ k : Fin D, ∑ l : Fin D, C⁻¹ k l * z i₀ l * δ k) =
        dot (Matrix.mulVec C⁻¹ (z i₀)) δ := by
      unfold dot
      refine Finset.sum_congr rfl fun k _ => ?_
      simp only [Matrix.mulVec, dotProduct, Finset.sum_mul]
    have ht2 : (∑ k : Fin D, ∑ l : Fin D, C⁻¹ k l * z i₀ k * δ l) =
        dot (Matrix.mulVec C⁻¹ (z i₀)) δ := by
      rw [Finset.sum_comm]
      unfold dot
      refine Finset.sum_congr rfl fun l _ => ?_
      simp only [Matrix.mulVec, dotProduct, Finset.sum_mul]
      refine Finset.sum_congr rfl fun k _ => ?_
      have hsym : C⁻¹ k l = C⁻¹ l k := by
        have := congrFun (congrFun hCsymm l) k
        simpa [Matrix.transpose_apply] using this
      rw [hsym]
    rw [ht1, ht2]
    ring
  have hd_det :
      HasDerivAt
        (fun ε : ℝ => Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ))))
        ((2 / (N : ℝ)) * Matrix.det C * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 := by
    have hfun : (fun ε : ℝ => Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))) =
        fun ε : ℝ => Matrix.det C * Matrix.det (1 + ε • (C⁻¹ * A) + ε ^ 2 • (C⁻¹ * B)) :=
      funext hdet_eq
    rw [hfun]
    have hraw := (hasDerivAt_det_one_add_quad (C⁻¹ * A) (C⁻¹ * B)).const_mul (Matrix.det C)
    convert hraw using 1
    rw [htr_CA]
    ring
  have hf0 : Matrix.det (nematicCov (Function.update z i₀ (z i₀ + (0 : ℝ) • δ))) ≠ 0 := by
    simp [Function.update_eq_self, ne_of_gt hdet]
  have hd_log :
      HasDerivAt
        (fun ε : ℝ => Real.log (Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))))
        ((2 / (N : ℝ)) * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 := by
    have hraw := hd_det.log hf0
    convert hraw using 1
    simp only [zero_smul, add_zero, Function.update_eq_self]
    dsimp only [C]
    field_simp [ne_of_gt hdet]
  have hd_unscaled :
      HasDerivAt
        (fun ε : ℝ => -(α / 2) * Real.log (Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))))
        (-(α / (N : ℝ)) * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 := by
    convert hd_log.const_mul (-(α / 2)) using 1
    ring
  have hd_scaled :
      HasDerivAt
        (fun ε : ℝ => -(α * (N : ℝ) / 2) * Real.log (Matrix.det (nematicCov (Function.update z i₀ (z i₀ + ε • δ)))))
        (-α * dot (Matrix.mulVec C⁻¹ (z i₀)) δ) 0 := by
    convert hd_log.const_mul (-(α * (N : ℝ) / 2)) using 1
    field_simp [hN0]
  have hdet_eq_DN : ∀ hDN : D = N,
      Matrix.det (gramMatrix z) = (N : ℝ) ^ N * Matrix.det C := by
    intro hDN
    subst hDN
    let Z : Matrix (Fin D) (Fin D) ℝ := Matrix.of z
    have hG_eq : gramMatrix z = Z * Zᵀ := by
      ext i j
      simp [gramMatrix, dot, Z, Matrix.mul_apply]
    have hC_eq : C = (1 / (D : ℝ)) • (Zᵀ * Z) := by
      ext k l
      simp only [C, nematicCov, Matrix.smul_apply, smul_eq_mul, Matrix.mul_apply,
        Matrix.transpose_apply, Matrix.of_apply, Z, one_div]
      rw [div_eq_inv_mul]
    rw [hG_eq, hC_eq, Matrix.det_mul, Matrix.det_transpose, Matrix.det_smul, Fintype.card_fin,
      Matrix.det_mul, Matrix.det_transpose]
    rw [← mul_assoc, ← mul_pow, mul_one_div_cancel hN0, one_pow, one_mul]
  exact ⟨hd_det, hd_unscaled, hd_scaled, hdet_eq_DN⟩

end Family3

/-! ## 4. Family 4 — Directed Bipartite Duality: Jordan–Wielandt Dilation & Product Sphere -/

section Family4

/-- Jordan–Wielandt Hermitian dilation `H(M) = [[0, M], [Mᵀ, 0]]` of an arbitrary directed
coupling matrix `M : Matrix (Fin N) (Fin N) ℝ`. -/
def jordanWielandt {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    Matrix (Fin N ⊕ Fin N) (Fin N ⊕ Fin N) ℝ :=
  Matrix.fromBlocks 0 M Mᵀ 0

/-- Unit product-sphere concatenation:
  `productSphereVec zL zR = (1 / √2) (zL ⊕ zR) ∈ ℝ^(D + D)`. -/
noncomputable def productSphereVec {D : ℕ} (zL zR : Fin D → ℝ) : Fin (D + D) → ℝ :=
  fun k => (1 / Real.sqrt 2) * Sum.elim zL zR (finSumFinEquiv.symm k)

/-- **Theorem 4.1 — Jordan–Wielandt Dilation is Real Symmetric (`IsHermitian`) and Traceless.**
For ANY (possibly asymmetric / directed) matrix `M : Matrix (Fin N) (Fin N) ℝ`,
`jordanWielandt M` is Hermitian (`IsHermitian`) and has zero trace (`trace = 0`). -/
theorem jordanWielandt_isHermitian {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    (jordanWielandt M).IsHermitian ∧ Matrix.trace (jordanWielandt M) = 0 := by
  refine ⟨?_, ?_⟩
  · rw [Matrix.IsHermitian, Matrix.conjTranspose_eq_transpose_of_trivial]
    unfold jordanWielandt
    rw [Matrix.fromBlocks_transpose, Matrix.transpose_zero, Matrix.transpose_transpose]
  · unfold jordanWielandt Matrix.trace Matrix.diag
    rw [Fintype.sum_sum_type]
    simp

/-- **Theorem 4.2 — Exact Jordan–Wielandt Eigenpair ↔ SVD & Mirror-Spectrum Duality.**
For any `M : Matrix (Fin N) (Fin N) ℝ`, `σ : ℝ`, and `u, v : Fin N → ℝ`:
1. `H(M) (u, v) = σ • (u, v) ↔ M v = σ • u ∧ Mᵀ u = σ • v` (singular-value equivalence);
2. **Simultaneous Mirror Negative Eigenpair**:
   `H(M) (u, v) = σ • (u, v) → H(M) (u, -v) = (-σ) • (u, -v)`. -/
theorem jordanWielandt_eigenpair_iff_svd
    {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) (σ : ℝ) (u v : Fin N → ℝ) :
    (jordanWielandt M *ᵥ Sum.elim u v = σ • Sum.elim u v ↔
      M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v) ∧
    (jordanWielandt M *ᵥ Sum.elim u v = σ • Sum.elim u v →
      jordanWielandt M *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v)) := by
  have hiff : jordanWielandt M *ᵥ Sum.elim u v = σ • Sum.elim u v ↔
      M *ᵥ v = σ • u ∧ Mᵀ *ᵥ u = σ • v := by
    unfold jordanWielandt
    rw [Matrix.fromBlocks_mulVec]
    have hcompL : Sum.elim u v ∘ Sum.inl = u := rfl
    have hcompR : Sum.elim u v ∘ Sum.inr = v := rfl
    rw [hcompL, hcompR, Matrix.zero_mulVec, Matrix.zero_mulVec, zero_add, add_zero]
    constructor
    · intro h
      refine ⟨funext fun i => ?_, funext fun i => ?_⟩
      · simpa using congrFun h (Sum.inl i)
      · simpa using congrFun h (Sum.inr i)
    · rintro ⟨h1, h2⟩
      funext x
      cases x with
      | inl i => simpa using congrFun h1 i
      | inr i => simpa using congrFun h2 i
  refine ⟨hiff, fun h => ?_⟩
  obtain ⟨h1, h2⟩ := hiff.mp h
  have hiff_neg : jordanWielandt M *ᵥ Sum.elim u (-v) = (-σ) • Sum.elim u (-v) ↔
      M *ᵥ (-v) = (-σ) • u ∧ Mᵀ *ᵥ u = (-σ) • (-v) := by
    unfold jordanWielandt
    rw [Matrix.fromBlocks_mulVec]
    have hcompL : Sum.elim u (-v) ∘ Sum.inl = u := rfl
    have hcompR : Sum.elim u (-v) ∘ Sum.inr = -v := rfl
    rw [hcompL, hcompR, Matrix.zero_mulVec, Matrix.zero_mulVec, zero_add, add_zero]
    constructor
    · intro h'
      refine ⟨funext fun i => ?_, funext fun i => ?_⟩
      · simpa using congrFun h' (Sum.inl i)
      · simpa using congrFun h' (Sum.inr i)
    · rintro ⟨ha, hb⟩
      funext x
      cases x with
      | inl i => simpa using congrFun ha i
      | inr i => simpa using congrFun hb i
  rw [hiff_neg]
  refine ⟨?_, ?_⟩
  · rw [Matrix.mulVec_neg, h1, neg_smul]
  · rw [h2, neg_smul, smul_neg, neg_neg]

/-- **Theorem 4.3 — Jordan–Wielandt Square = Block-Diagonal Gram Operators (`M Mᵀ ⊕ Mᵀ M`).**
For any `M : Matrix (Fin N) (Fin N) ℝ`:
1. `H(M) * H(M) = Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M)`;
2. Every singular eigenpair `(σ, u, v)` of `H(M)` satisfies `(M * Mᵀ) *ᵥ u = σ² • u` and
   `(Mᵀ * M) *ᵥ v = σ² • v`. -/
theorem jordanWielandt_sq_eq_blockDiag {N : ℕ} (M : Matrix (Fin N) (Fin N) ℝ) :
    jordanWielandt M * jordanWielandt M =
      Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M) ∧
    (∀ (σ : ℝ) (u v : Fin N → ℝ),
      jordanWielandt M *ᵥ Sum.elim u v = σ • Sum.elim u v →
      (M * Mᵀ) *ᵥ u = (σ ^ 2) • u ∧ (Mᵀ * M) *ᵥ v = (σ ^ 2) • v) := by
  have hsq : jordanWielandt M * jordanWielandt M = Matrix.fromBlocks (M * Mᵀ) 0 0 (Mᵀ * M) := by
    unfold jordanWielandt
    rw [Matrix.fromBlocks_multiply]
    simp
  refine ⟨hsq, fun σ u v h => ?_⟩
  obtain ⟨h1, h2⟩ := (jordanWielandt_eigenpair_iff_svd M σ u v).1.mp h
  refine ⟨?_, ?_⟩
  · rw [← Matrix.mulVec_mulVec, h2, Matrix.mulVec_smul, h1, smul_smul, sq]
  · rw [← Matrix.mulVec_mulVec, h1, Matrix.mulVec_smul, h2, smul_smul, sq]

/-- **Theorem 4.4 — Jordan–Wielandt Lohe Hamiltonian = Twice the Directed Bipartite Coupling.**
On ANY real inner-product space `E`, for ANY directed matrix `M : Matrix (Fin N) (Fin N) ℝ` and
bipartite embeddings `zL, zR : Fin N → E`:
1. `couplingLoheHamiltonian (jordanWielandt M) (Sum.elim zL zR) = 2 * ∑_i ∑_j M_{ij} ⟪zL_i, zR_j⟫_ℝ`;
2. `couplingDegreeSum (jordanWielandt M) = 2 * ∑_i ∑_j M_{ij}`;
3. On unit-sphere bipartite embeddings (`∀ i, ‖zL i‖ = 1 ∧ ‖zR i‖ = 1`),
   `couplingDirichletEnergy (jordanWielandt M) (Sum.elim zL zR) = 2 * ∑_i ∑_j M_{ij} (1 - ⟪zL_i, zR_j⟫_ℝ)`. -/
theorem jordanWielandt_loheHamiltonian_eq_two_directed_coupling
    {N : ℕ} {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]
    (M : Matrix (Fin N) (Fin N) ℝ) (zL zR : Fin N → E) :
    couplingLoheHamiltonian (fun a b => jordanWielandt M a b) (Sum.elim zL zR) =
      2 * ∑ i : Fin N, ∑ j : Fin N, M i j * inner ℝ (zL i) (zR j) ∧
    couplingDegreeSum (fun a b => jordanWielandt M a b) =
      2 * ∑ i : Fin N, ∑ j : Fin N, M i j ∧
    ((∀ i : Fin N, ‖zL i‖ = 1 ∧ ‖zR i‖ = 1) →
      couplingDirichletEnergy (fun a b => jordanWielandt M a b) (Sum.elim zL zR) =
        2 * ∑ i : Fin N, ∑ j : Fin N, M i j * (1 - inner ℝ (zL i) (zR j))) := by
  have hlohe :
      couplingLoheHamiltonian (fun a b => jordanWielandt M a b) (Sum.elim zL zR) =
        2 * ∑ i : Fin N, ∑ j : Fin N, M i j * inner ℝ (zL i) (zR j) := by
    unfold couplingLoheHamiltonian jordanWielandt
    rw [Fintype.sum_sum_type]
    simp_rw [Fintype.sum_sum_type]
    simp only [Sum.elim_inl, Sum.elim_inr, Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂,
      Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂, Matrix.zero_apply, zero_mul,
      Finset.sum_const_zero, zero_add, add_zero, Matrix.transpose_apply]
    have hswap :
        (∑ i : Fin N, ∑ j : Fin N, M j i * inner ℝ (zR i) (zL j)) =
          ∑ i : Fin N, ∑ j : Fin N, M i j * inner ℝ (zL i) (zR j) := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [real_inner_comm]
    rw [hswap]
    ring
  have hdeg :
      couplingDegreeSum (fun a b => jordanWielandt M a b) =
        2 * ∑ i : Fin N, ∑ j : Fin N, M i j := by
    unfold couplingDegreeSum jordanWielandt
    rw [Fintype.sum_sum_type]
    simp_rw [Fintype.sum_sum_type]
    simp only [Matrix.fromBlocks_apply₁₁, Matrix.fromBlocks_apply₁₂,
      Matrix.fromBlocks_apply₂₁, Matrix.fromBlocks_apply₂₂, Matrix.zero_apply,
      Finset.sum_const_zero, zero_add, add_zero, Matrix.transpose_apply]
    rw [Finset.sum_comm (f := fun i j => M j i)]
    ring
  refine ⟨hlohe, hdeg, fun hunit => ?_⟩
  have hzu : ∀ a : Fin N ⊕ Fin N, ‖Sum.elim zL zR a‖ = 1 := by
    intro a
    cases a with
    | inl i => exact (hunit i).1
    | inr i => exact (hunit i).2
  rw [couplingDirichletEnergy_eq_degreeSum_sub_loheHamiltonian _ _ hzu, hdeg, hlohe]
  have hsub :
      (∑ i : Fin N, ∑ j : Fin N, M i j) -
        (∑ i : Fin N, ∑ j : Fin N, M i j * inner ℝ (zL i) (zR j)) =
      ∑ i : Fin N, ∑ j : Fin N, M i j * (1 - inner ℝ (zL i) (zR j)) := by
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl fun j _ => by ring
  linarith

/-- **Theorem 4.5 — Product-Sphere `S^{D-1} × S^{D-1} ⊂ S^{2D-1}` Inner Product, Unit Norm & Gram Averaging.**
Concatenating left/right fibers via `productSphereVec zL zR = (1 / √2) (zL ⊕ zR)`:
1. `dot (productSphereVec uL uR) (productSphereVec vL vR) = (1/2) dot uL vL + (1/2) dot uR vR`;
2. If `normSq uL = 1` and `normSq uR = 1`, then `normSq (productSphereVec uL uR) = 1`;
3. For bipartite ensembles `zL, zR : Fin N → Fin D → ℝ`,
   `gramMatrix (fun i => productSphereVec (zL i) (zR i)) = (1/2) • gramMatrix zL + (1/2) • gramMatrix zR`. -/
theorem bipartite_productSphere_norm_and_inner
    {N D : ℕ} (zL zR : Fin N → Fin D → ℝ) :
    (∀ i j : Fin N,
      dot (productSphereVec (zL i) (zR i)) (productSphereVec (zL j) (zR j)) =
        (1 / 2 : ℝ) * dot (zL i) (zL j) + (1 / 2 : ℝ) * dot (zR i) (zR j)) ∧
    ((∀ i : Fin N, normSq (zL i) = 1 ∧ normSq (zR i) = 1) →
      ∀ i : Fin N, normSq (productSphereVec (zL i) (zR i)) = 1) ∧
    gramMatrix (fun i => productSphereVec (zL i) (zR i)) =
      (1 / 2 : ℝ) • gramMatrix zL + (1 / 2 : ℝ) • gramMatrix zR := by
  have hdot : ∀ i j : Fin N,
      dot (productSphereVec (zL i) (zR i)) (productSphereVec (zL j) (zR j)) =
        (1 / 2 : ℝ) * dot (zL i) (zL j) + (1 / 2 : ℝ) * dot (zR i) (zR j) := by
    intro i j
    unfold dot productSphereVec
    rw [← Equiv.sum_comp finSumFinEquiv]
    simp only [Equiv.symm_apply_apply]
    rw [Fintype.sum_sum_type]
    simp only [Sum.elim_inl, Sum.elim_inr]
    have hsq2 : (1 / Real.sqrt 2) * (1 / Real.sqrt 2) = (1 / 2 : ℝ) := by
      have h2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
      have hne : Real.sqrt 2 ≠ 0 := by positivity
      field_simp [hne]
      linarith
    have hL :
        (∑ x : Fin D, (1 / Real.sqrt 2 * zL i x) * (1 / Real.sqrt 2 * zL j x)) =
          (1 / 2 : ℝ) * ∑ x : Fin D, zL i x * zL j x := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun x _ => ?_
      calc
        (1 / Real.sqrt 2 * zL i x) * (1 / Real.sqrt 2 * zL j x)
            = ((1 / Real.sqrt 2) * (1 / Real.sqrt 2)) * (zL i x * zL j x) := by ring
        _ = (1 / 2 : ℝ) * (zL i x * zL j x) := by rw [hsq2]
    have hR :
        (∑ x : Fin D, (1 / Real.sqrt 2 * zR i x) * (1 / Real.sqrt 2 * zR j x)) =
          (1 / 2 : ℝ) * ∑ x : Fin D, zR i x * zR j x := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun x _ => ?_
      calc
        (1 / Real.sqrt 2 * zR i x) * (1 / Real.sqrt 2 * zR j x)
            = ((1 / Real.sqrt 2) * (1 / Real.sqrt 2)) * (zR i x * zR j x) := by ring
        _ = (1 / 2 : ℝ) * (zR i x * zR j x) := by rw [hsq2]
    rw [hL, hR]
  refine ⟨hdot, fun hunit i => ?_, ?_⟩
  · unfold normSq
    rw [hdot i i]
    have hL : dot (zL i) (zL i) = 1 := (hunit i).1
    have hR : dot (zR i) (zR i) = 1 := (hunit i).2
    rw [hL, hR]; ring
  · ext i j
    simp only [gramMatrix, Matrix.of_apply, Matrix.add_apply, Matrix.smul_apply, smul_eq_mul,
      hdot i j]

/-- **Theorem 4.6 — Product-Sphere Gram Frobenius Convexity & Unit-Sphere Participation-Ratio Boost.**
For bipartite ensembles `zL, zR : Fin N → Fin D → ℝ` with product-sphere embedding
`e i := productSphereVec (zL i) (zR i)`:
1. `‖G(e)‖_F² = (1/4) ‖G(zL)‖_F² + (1/2) ⟨G(zL), G(zR)⟩_F + (1/4) ‖G(zR)‖_F²`;
2. `‖G(e)‖_F² = (1/2) ‖G(zL)‖_F² + (1/2) ‖G(zR)‖_F² - (1/4) ‖G(zL) - G(zR)‖_F² ≤ (1/2) ‖G(zL)‖_F² + (1/2) ‖G(zR)‖_F²`,
   with equality IF AND ONLY IF `gramMatrix zL = gramMatrix zR`;
3. **Unit-Sphere Harmonic-Mean Participation-Ratio Boost**: whenever `0 < N` and both fibers lie on
   the unit sphere (`∀ i, normSq (zL i) = 1 ∧ normSq (zR i) = 1`),
     `1 / PR(G(e)) = (1/2) (1 / PR(G(zL))) + (1/2) (1 / PR(G(zR))) - (1 / (4 N²)) ‖G(zL) - G(zR)‖_F²`,
   so `2 / (1 / PR(G(zL)) + 1 / PR(G(zR))) ≤ PR(G(e))`, with equality IF AND ONLY IF
   `gramMatrix zL = gramMatrix zR` (strictly raising Participation Ratio over the harmonic average
   of the left and right fibers whenever their Gram matrices differ). -/
theorem bipartite_productSphere_frobSq_identity
    {N D : ℕ} (zL zR : Fin N → Fin D → ℝ) :
    let e : Fin N → Fin (D + D) → ℝ := fun i => productSphereVec (zL i) (zR i)
    frobSq (gramMatrix e) =
      (1 / 4 : ℝ) * frobSq (gramMatrix zL) +
      (1 / 2 : ℝ) * frobInner (gramMatrix zL) (gramMatrix zR) +
      (1 / 4 : ℝ) * frobSq (gramMatrix zR) ∧
    frobSq (gramMatrix e) =
      (1 / 2 : ℝ) * frobSq (gramMatrix zL) +
      (1 / 2 : ℝ) * frobSq (gramMatrix zR) -
      (1 / 4 : ℝ) * frobSq (gramMatrix zL - gramMatrix zR) ∧
    frobSq (gramMatrix e) ≤
      (1 / 2 : ℝ) * frobSq (gramMatrix zL) + (1 / 2 : ℝ) * frobSq (gramMatrix zR) ∧
    (frobSq (gramMatrix e) =
      (1 / 2 : ℝ) * frobSq (gramMatrix zL) + (1 / 2 : ℝ) * frobSq (gramMatrix zR) ↔
      gramMatrix zL = gramMatrix zR) ∧
    (0 < N → (∀ i : Fin N, normSq (zL i) = 1 ∧ normSq (zR i) = 1) →
      1 / participationRatio (gramMatrix e) =
        (1 / 2 : ℝ) * (1 / participationRatio (gramMatrix zL)) +
        (1 / 2 : ℝ) * (1 / participationRatio (gramMatrix zR)) -
        (1 / (4 * (N : ℝ) ^ 2)) * frobSq (gramMatrix zL - gramMatrix zR) ∧
      2 / (1 / participationRatio (gramMatrix zL) + 1 / participationRatio (gramMatrix zR)) ≤
        participationRatio (gramMatrix e) ∧
      (2 / (1 / participationRatio (gramMatrix zL) + 1 / participationRatio (gramMatrix zR)) =
        participationRatio (gramMatrix e) ↔ gramMatrix zL = gramMatrix zR)) := by
  intro e
  have hG : gramMatrix e = (1 / 2 : ℝ) • gramMatrix zL + (1 / 2 : ℝ) • gramMatrix zR :=
    (bipartite_productSphere_norm_and_inner zL zR).2.2
  have h1 :
      frobSq (gramMatrix e) =
        (1 / 4 : ℝ) * frobSq (gramMatrix zL) +
        (1 / 2 : ℝ) * frobInner (gramMatrix zL) (gramMatrix zR) +
        (1 / 4 : ℝ) * frobSq (gramMatrix zR) := by
    rw [hG, frobSq_add, frobSq_smul, frobSq_smul, frobInner_smul_right, frobInner_comm,
      frobInner_smul_right, frobInner_comm]
    ring
  have h2 :
      frobSq (gramMatrix e) =
        (1 / 2 : ℝ) * frobSq (gramMatrix zL) +
        (1 / 2 : ℝ) * frobSq (gramMatrix zR) -
        (1 / 4 : ℝ) * frobSq (gramMatrix zL - gramMatrix zR) := by
    rw [h1, frobSq_sub]
    ring
  have hnn : 0 ≤ frobSq (gramMatrix zL - gramMatrix zR) := frobSq_nonneg _
  have hiff_frob :
      frobSq (gramMatrix e) =
        (1 / 2 : ℝ) * frobSq (gramMatrix zL) + (1 / 2 : ℝ) * frobSq (gramMatrix zR) ↔
        gramMatrix zL = gramMatrix zR := by
    rw [h2]
    constructor
    · intro heq
      have h0 : frobSq (gramMatrix zL - gramMatrix zR) = 0 := by linarith
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp h0)
    · intro hEq
      rw [hEq, sub_self, (frobSq_eq_zero_iff (0 : Matrix (Fin N) (Fin N) ℝ)).mpr rfl]
      ring
  refine ⟨h1, h2, by linarith, hiff_frob, fun hN hunit => ?_⟩
  have he_unit : ∀ i : Fin N, normSq (e i) = 1 :=
    (bipartite_productSphere_norm_and_inner zL zR).2.1 hunit
  have hbL := unit_sphere_participationRatio_bounds hN zL (fun i => (hunit i).1)
  have hbR := unit_sphere_participationRatio_bounds hN zR (fun i => (hunit i).2)
  have hbe := unit_sphere_participationRatio_bounds hN e he_unit
  have hNpos : (0 : ℝ) < (N : ℝ) := Nat.cast_pos.mpr hN
  have hN2pos : (0 : ℝ) < (N : ℝ) ^ 2 := sq_pos_of_pos hNpos
  have hN2 : (N : ℝ) ^ 2 ≠ 0 := ne_of_gt hN2pos
  have hfL : 0 < frobSq (gramMatrix zL) := hbL.2.2.1
  have hfR : 0 < frobSq (gramMatrix zR) := hbR.2.2.1
  have hfe : 0 < frobSq (gramMatrix e) := hbe.2.2.1
  have hPRL_eq : participationRatio (gramMatrix zL) = (N : ℝ) ^ 2 / frobSq (gramMatrix zL) :=
    hbL.2.2.2.2.1
  have hPRR_eq : participationRatio (gramMatrix zR) = (N : ℝ) ^ 2 / frobSq (gramMatrix zR) :=
    hbR.2.2.2.2.1
  have hPRe_eq : participationRatio (gramMatrix e) = (N : ℝ) ^ 2 / frobSq (gramMatrix e) :=
    hbe.2.2.2.2.1
  have hPRL_pos : 0 < participationRatio (gramMatrix zL) := by linarith [hbL.2.2.2.2.2.1]
  have hPRR_pos : 0 < participationRatio (gramMatrix zR) := by linarith [hbR.2.2.2.2.2.1]
  have hPRe_pos : 0 < participationRatio (gramMatrix e) := by linarith [hbe.2.2.2.2.2.1]
  have hinvL : 1 / participationRatio (gramMatrix zL) = frobSq (gramMatrix zL) / (N : ℝ) ^ 2 := by
    rw [hPRL_eq]; field_simp [hN2, ne_of_gt hfL]
  have hinvR : 1 / participationRatio (gramMatrix zR) = frobSq (gramMatrix zR) / (N : ℝ) ^ 2 := by
    rw [hPRR_eq]; field_simp [hN2, ne_of_gt hfR]
  have hinve : 1 / participationRatio (gramMatrix e) = frobSq (gramMatrix e) / (N : ℝ) ^ 2 := by
    rw [hPRe_eq]; field_simp [hN2, ne_of_gt hfe]
  have hinv_id :
      1 / participationRatio (gramMatrix e) =
        (1 / 2 : ℝ) * (1 / participationRatio (gramMatrix zL)) +
        (1 / 2 : ℝ) * (1 / participationRatio (gramMatrix zR)) -
        (1 / (4 * (N : ℝ) ^ 2)) * frobSq (gramMatrix zL - gramMatrix zR) := by
    rw [hinve, hinvL, hinvR, h2]
    field_simp [hN2]
  set pL : ℝ := participationRatio (gramMatrix zL)
  set pR : ℝ := participationRatio (gramMatrix zR)
  set pe : ℝ := participationRatio (gramMatrix e)
  have hH_pos : 0 < 1 / pL + 1 / pR :=
    add_pos (div_pos one_pos hPRL_pos) (div_pos one_pos hPRR_pos)
  have hinv_le : 1 / pe ≤ (1 / 2 : ℝ) * (1 / pL) + (1 / 2 : ℝ) * (1 / pR) := by
    have hdrop : 0 ≤ (1 / (4 * (N : ℝ) ^ 2)) * frobSq (gramMatrix zL - gramMatrix zR) := by
      positivity
    linarith [hinv_id]
  have hharm_le : 2 / (1 / pL + 1 / pR) ≤ pe := by
    rw [div_le_iff₀ hH_pos]
    have h1 : 1 ≤ ((1 / 2 : ℝ) * (1 / pL) + (1 / 2 : ℝ) * (1 / pR)) * pe :=
      (div_le_iff₀ hPRe_pos).mp hinv_le
    linarith
  have hharm_iff : 2 / (1 / pL + 1 / pR) = pe ↔ gramMatrix zL = gramMatrix zR := by
    rw [div_eq_iff (ne_of_gt hH_pos)]
    constructor
    · intro heq
      have hinv_eq : 1 / pe = (1 / 2 : ℝ) * (1 / pL) + (1 / 2 : ℝ) * (1 / pR) := by
        rw [div_eq_iff (ne_of_gt hPRe_pos)]
        linarith
      have hdrop0 : (1 / (4 * (N : ℝ) ^ 2)) * frobSq (gramMatrix zL - gramMatrix zR) = 0 := by
        linarith [hinv_id]
      have hf0 : frobSq (gramMatrix zL - gramMatrix zR) = 0 :=
        (mul_eq_zero.mp hdrop0).resolve_left (by positivity)
      exact sub_eq_zero.mp ((frobSq_eq_zero_iff _).mp hf0)
    · intro hEq
      have hdrop0 : frobSq (gramMatrix zL - gramMatrix zR) = 0 := by
        rw [hEq, sub_self, (frobSq_eq_zero_iff (0 : Matrix (Fin N) (Fin N) ℝ)).mpr rfl]
      have hinv_eq : 1 / pe = (1 / 2 : ℝ) * (1 / pL) + (1 / 2 : ℝ) * (1 / pR) := by
        rw [hinv_id, hdrop0, mul_zero, sub_zero]
      have h1 : 1 = ((1 / 2 : ℝ) * (1 / pL) + (1 / 2 : ℝ) * (1 / pR)) * pe :=
        (div_eq_iff (ne_of_gt hPRe_pos)).mp hinv_eq
      linarith
  exact ⟨hinv_id, hharm_le, hharm_iff⟩

end Family4

/-! ## 5. Family 5 — Concrete Finite-Matrix Non-Vacuity Witnesses (`K₂`, Directed Shift & `C₄(2, 1)`) -/

section Family5

/-- Adjacency weights of the 2-vertex complete graph `K₂` (`1`-regular, `μ_F = 2`, `λ = (1, -1)`). -/
def w₂ : Fin 2 → Fin 2 → ℝ := fun i j => if i = j then 0 else 1

/-- Normalized Fiedler eigenvector of `K₂`: `v_F = (1/√2, -1/√2)`. -/
noncomputable def vF₂ : Fin 2 → ℝ := ![1 / Real.sqrt 2, -(1 / Real.sqrt 2)]

/-- **Theorem 5.1 — Concrete `K₂` Graph Witness: Connected, `1`-Regular, `IsSimpleFiedlerEigenpair w₂ 2 vF₂`.**
Verifies all hypotheses of Family 2's Fiedler theorems on the explicit `N = 2` graph `K₂`. -/
theorem witness_K2_simpleFiedler_and_connected :
    (∀ i : Fin 2, (∑ j : Fin 2, w₂ i j) = 1) ∧
    (∀ i j : Fin 2, Relation.ReflTransGen (fun a b => 0 < w₂ a b) i j) ∧
    IsSimpleFiedlerEigenpair w₂ 2 vF₂ ∧
    (Matrix.of w₂).IsHermitian := by
  have hreg : ∀ i : Fin 2, (∑ j : Fin 2, w₂ i j) = 1 := by
    intro i; fin_cases i <;> simp [w₂, Fin.sum_univ_two]
  have hconn : ∀ i j : Fin 2, Relation.ReflTransGen (fun a b => 0 < w₂ a b) i j := by
    intro i j
    fin_cases i <;> fin_cases j
    · exact Relation.ReflTransGen.refl
    · exact Relation.ReflTransGen.single (by simp [w₂])
    · exact Relation.ReflTransGen.single (by simp [w₂])
    · exact Relation.ReflTransGen.refl
  have hsymm : ∀ i j : Fin 2, w₂ i j = w₂ j i := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [w₂]
  have hnn : ∀ i j : Fin 2, 0 ≤ w₂ i j := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [w₂]
  have hlap : ∀ (x : Fin 2 → ℝ),
      weightedLaplacianApply w₂ x 0 = x 0 - x 1 ∧
      weightedLaplacianApply w₂ x 1 = x 1 - x 0 := by
    intro x
    unfold weightedLaplacianApply
    simp [Fin.sum_univ_two, w₂]
  have hvF_eig : IsLaplacianEigenpair w₂ 2 vF₂ := by
    intro i
    fin_cases i
    · change weightedLaplacianApply w₂ vF₂ 0 = 2 * vF₂ 0
      rw [(hlap vF₂).1]; simp [vF₂]; ring
    · change weightedLaplacianApply w₂ vF₂ 1 = 2 * vF₂ 1
      rw [(hlap vF₂).2]; simp [vF₂]; ring
  have hvF_zero : (∑ i : Fin 2, vF₂ i) = 0 := by
    simp [Fin.sum_univ_two, vF₂]
  have hvF_norm : (∑ i : Fin 2, (vF₂ i) ^ 2) = 1 := by
    simp only [Fin.sum_univ_two, vF₂, Matrix.cons_val_zero, Matrix.cons_val_one,
      even_two, Even.neg_pow, one_div, inv_pow, Real.sq_sqrt (by norm_num : (0 : ℝ) ≤ 2)]
    norm_num
  have hmin : ∀ mu u, IsLaplacianEigenpair w₂ mu u → u ≠ 0 → 0 < mu → 2 ≤ mu := by
    intro mu u heig hu hmu
    have h0 := heig 0; rw [(hlap u).1] at h0
    have h1 := heig 1; rw [(hlap u).2] at h1
    have hsum : mu * (u 0 + u 1) = 0 := by linarith
    have hu_sum : u 0 + u 1 = 0 := (mul_eq_zero.mp hsum).resolve_left (ne_of_gt hmu)
    have hu0_ne : u 0 ≠ 0 := by
      intro hz0
      apply hu
      funext i; fin_cases i
      · exact hz0
      · change u 1 = 0; linarith
    have h2u : (mu - 2) * u 0 = 0 := by linarith
    have hmu2 : mu = 2 := sub_eq_zero.mp ((mul_eq_zero.mp h2u).resolve_right hu0_ne)
    linarith
  have hsimple : ∀ u, IsLaplacianEigenpair w₂ 2 u → ∃ c : ℝ, u = c • vF₂ := by
    intro u heig
    have h0 := heig 0; rw [(hlap u).1] at h0
    have h1 := heig 1; rw [(hlap u).2] at h1
    refine ⟨u 0 * Real.sqrt 2, ?_⟩
    funext i
    have hsq : Real.sqrt 2 ≠ 0 := by positivity
    fin_cases i
    · change u 0 = (u 0 * Real.sqrt 2) * vF₂ 0
      simp only [vF₂, Matrix.cons_val_zero]
      field_simp [hsq]
    · change u 1 = (u 0 * Real.sqrt 2) * vF₂ 1
      simp only [vF₂, Matrix.cons_val_one, Matrix.cons_val_zero]
      have hu1 : u 1 = -u 0 := by linarith
      rw [hu1]
      field_simp [hsq]
  have hHerm : (Matrix.of w₂).IsHermitian := by
    ext i j; simp [Matrix.conjTranspose_apply, hsymm]
  exact ⟨hreg, hconn, ⟨hsymm, hnn, hvF_eig, by norm_num, hvF_zero, hvF_norm, hmin, hsimple⟩, hHerm⟩

/-- **Theorem 5.2 — Concrete `K₂` Water-Filling Phase Transition, Nyström Coincidence & Symmetry Breaking.**
For `K₂ := Matrix.of w₂` (`hK₂ : K₂.IsHermitian`):
1. `∃ π`, `hK₂.eigenvalues (π 0) = 1`, `hK₂.eigenvalues (π 1) = -1`, `gammaCrit (hK₂.eigenvalues ∘ π) 1 = 2`;
2. **Rank-1 Collapse + Exact `t = 1/2` Nyström Coincidence at `γ = 1 ≤ 2`**:
   `diffusionNystromTrace hK₂ = 1`, `waterfillMass hK₂.eigenvalues 0 = 1`,
   `waterfillGram hK₂ 1 0 = !![1, 1; 1, 1] = 2 • diffusionNystromHalfGram hK₂`, `PR = 1`;
3. **Fiedler Symmetry Breaking at `γ = 4 > 2`**:
   `waterfillMass hK₂.eigenvalues (-2) = 4`,
   `waterfillGram hK₂ 4 (-2) = !![1, 1/2; 1/2, 1]`,
   `participationRatio (waterfillGram hK₂ 4 (-2)) = 8 / 5 > 1`,
   strictly lower Nematic Lohe energy than `!![1, 1; 1, 1]` (`3/4 < 1`). -/
theorem witness_K2_waterfilling_phase_transition :
    let K₂ := Matrix.of w₂
    let hK₂ : K₂.IsHermitian := witness_K2_simpleFiedler_and_connected.2.2.2
    (∃ π : Equiv.Perm (Fin 2),
      hK₂.eigenvalues (π 0) = 1 ∧
      hK₂.eigenvalues (π 1) = -1 ∧
      gammaCrit (hK₂.eigenvalues ∘ π) 1 = 2) ∧
    diffusionNystromTrace hK₂ = 1 ∧
    waterfillMass hK₂.eigenvalues 0 = 1 ∧
    waterfillGram hK₂ 1 0 = Matrix.of (fun _ _ : Fin 2 => (1 : ℝ)) ∧
    waterfillGram hK₂ 1 0 = (2 : ℝ) • diffusionNystromHalfGram hK₂ ∧
    participationRatio (waterfillGram hK₂ 1 0) = 1 ∧
    waterfillMass hK₂.eigenvalues (-2) = 4 ∧
    waterfillGram hK₂ 4 (-2) = !![(1 : ℝ), (1 / 2 : ℝ); (1 / 2 : ℝ), (1 : ℝ)] ∧
    participationRatio (waterfillGram hK₂ 4 (-2)) = 8 / 5 ∧
    matrixNematicLoheEnergy K₂ 4 (waterfillGram hK₂ 4 (-2)) <
      matrixNematicLoheEnergy K₂ 4 (Matrix.of (fun _ _ : Fin 2 => (1 : ℝ))) := by
  intro K₂ hK₂
  obtain ⟨hreg, hconn, hFied, _⟩ := witness_K2_simpleFiedler_and_connected
  obtain ⟨_, hK', hspec⟩ :=
    regular_graph_fiedler_spectrum_characterization (by norm_num : 0 < 2) w₂ 1 2 vF₂ hreg hconn hFied
  cases Subsingleton.elim hK' hK₂
  obtain ⟨π, hanti, _⟩ := exists_antitone_eigenvalue_perm hK₂.eigenvalues
  obtain ⟨hlam0, hconst0, hlam1_raw, ⟨c, hc_eq, hc_sq⟩, _, hcrit⟩ := hspec π hanti
  change hK₂.eigenvalues (π 0) = 1 at hlam0
  change ∀ i j : Fin 2, eigenCol hK₂ (π 0) i = eigenCol hK₂ (π 0) j at hconst0
  change hK₂.eigenvalues (π 1) = 1 - 2 at hlam1_raw
  change eigenCol hK₂ (π 1) = c • vF₂ at hc_eq
  change gammaCrit (hK₂.eigenvalues ∘ π) 1 = 2 at hcrit
  have hlam1 : hK₂.eigenvalues (π 1) = -1 := by linarith
  -- Sum over `Fin 2` via `π`
  have hsumπ : ∀ f : Fin 2 → ℝ, (∑ m : Fin 2, f m) = f (π 0) + f (π 1) := by
    intro f
    rw [← Equiv.sum_comp π f, Fin.sum_univ_two]
  have hNys_tr : diffusionNystromTrace hK₂ = 1 := by
    unfold diffusionNystromTrace
    rw [hsumπ, hlam0, hlam1]
    norm_num
  have hmass0 : waterfillMass hK₂.eigenvalues 0 = 1 := by
    unfold waterfillMass
    rw [hsumπ, hlam0, hlam1]
    norm_num
  have hNys_bridge := nematicLohe_eq_diffusionNystrom_half_at_trace_gamma
    (by norm_num : 0 < 2) hK₂ (by linarith : 0 < diffusionNystromTrace hK₂)
  have hNys_eq : waterfillGram hK₂ 1 0 = (2 : ℝ) • diffusionNystromHalfGram hK₂ := by
    have h2 := hNys_bridge.2.1
    simp only [hNys_tr, Nat.cast_ofNat, div_one] at h2
    exact h2
  have hcollapse := (fiedler_bifurcation_threshold_and_rank1_collapse
    (by norm_num : 0 < 2) w₂ 1 2 vF₂ hreg hconn hFied hK₂).1 1 (by norm_num) (by norm_num)
  have hG1 : waterfillGram hK₂ 1 0 = Matrix.of (fun _ _ : Fin 2 => (1 : ℝ)) := by
    simpa using hcollapse.2.1
  have hPR1 : participationRatio (waterfillGram hK₂ 1 0) = 1 := by
    simpa using hcollapse.2.2
  -- Symmetry breaking at `γ = 4, τ = -2`
  have hmass4 : waterfillMass hK₂.eigenvalues (-2) = 4 := by
    unfold waterfillMass
    rw [hsumπ, hlam0, hlam1]
    norm_num
  have hc0_sq : (eigenCol hK₂ (π 0) 0) ^ 2 = 1 / 2 := by
    have hnorm := eigenCol_dot_eigenCol hK₂ (π 0) (π 0)
    simp only [↓reduceIte, dotProduct, Fin.sum_univ_two] at hnorm
    rw [hconst0 1 0] at hnorm
    linarith
  have hG4 : waterfillGram hK₂ 4 (-2) = !![(1 : ℝ), (1 / 2 : ℝ); (1 / 2 : ℝ), (1 : ℝ)] := by
    ext i j
    unfold waterfillGram
    rw [spectralMatrix_entry, hsumπ]
    unfold waterfillSpectrum
    rw [hlam0, hlam1]
    have hσ0 : ((2 : ℕ) : ℝ) / 4 * max ((1 : ℝ) - -2) 0 = 3 / 2 := by norm_num
    have hσ1 : ((2 : ℕ) : ℝ) / 4 * max ((-1 : ℝ) - -2) 0 = 1 / 2 := by norm_num
    rw [hσ0, hσ1, hconst0 i 0, hconst0 j 0, ← sq, hc0_sq, hc_eq]
    simp only [Pi.smul_apply, smul_eq_mul]
    have hcv : c * vF₂ i * (c * vF₂ j) = vF₂ i * vF₂ j := by
      calc
        c * vF₂ i * (c * vF₂ j) = c ^ 2 * (vF₂ i * vF₂ j) := by ring
        _ = vF₂ i * vF₂ j := by rw [hc_sq, one_mul]
    rw [hcv]
    have hsq2 : (1 / Real.sqrt 2) * (1 / Real.sqrt 2) = 1 / 2 := by
      have h2 : Real.sqrt 2 * Real.sqrt 2 = 2 := Real.mul_self_sqrt (by norm_num)
      have hne : Real.sqrt 2 ≠ 0 := by positivity
      field_simp [hne]; linarith
    fin_cases i <;> fin_cases j <;>
      simp only [Fin.isValue, Fin.mk_zero, Fin.mk_one, vF₂, Matrix.cons_val_zero,
        Matrix.cons_val_one, Matrix.of_apply, Matrix.cons_val', Matrix.empty_val',
        Matrix.cons_val_fin_one] <;>
      nlinarith [hsq2]
  have hPR4 : participationRatio (waterfillGram hK₂ 4 (-2)) = 8 / 5 := by
    rw [hG4]
    unfold participationRatio frobSq Matrix.trace Matrix.diag
    simp only [Fin.sum_univ_two, Fin.isValue, Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.of_apply, Matrix.cons_val', Matrix.empty_val', Matrix.cons_val_fin_one]
    norm_num
  have hstrict4 :
      matrixNematicLoheEnergy K₂ 4 (waterfillGram hK₂ 4 (-2)) <
        matrixNematicLoheEnergy K₂ 4 (Matrix.of (fun _ _ : Fin 2 => (1 : ℝ))) := by
    have h2 := (fiedler_bifurcation_threshold_and_rank1_collapse
      (by norm_num : 0 < 2) w₂ 1 2 vF₂ hreg hconn hFied hK₂).2 4 (-2) (by norm_num) hmass4
    rcases h2 with ⟨_, _, _, _, _, _, _, _, hlt⟩
    exact hlt
  exact ⟨⟨π, hlam0, hlam1, hcrit⟩, hNys_tr, hmass0, hG1, hNys_eq, hPR1, hmass4, hG4, hPR4, hstrict4⟩

/-- **Theorem 5.3 — Concrete `K₂` Witness for Both Full-Rank Cures (Heat Kernel & Closed-Form Burg Resolvent).**
For `K₂ := Matrix.of w₂` (`hK₂ : K₂.IsHermitian`, eigenvalues `(1, -1)`):
1. **Von Neumann Heat Kernel (`∀ β > 0`)**: `heatKernelGram hK₂ β` is strictly `PosDef`, has
   trace `2`, and `1 < participationRatio (heatKernelGram hK₂ β)` for EVERY `β > 0`;
2. **Burg Resolvent (`∀ α > 0`)**: the explicit closed-form shift `τ(α) = (α + √(α² + 4)) / 2`
   satisfies `∀ m, hK₂.eigenvalues m < τ(α)`, `resolventMass hK₂.eigenvalues α (τ α) = 2`,
   `(resolventGram hK₂ α (τ α)).PosDef`, `(τ α • 1 - K₂) * resolventGram hK₂ α (τ α) = α • 1`,
   and `1 < participationRatio (resolventGram hK₂ α (τ α))` for EVERY `α > 0`. -/
theorem witness_K2_cures_strict_full_rank :
    let K₂ := Matrix.of w₂
    let hK₂ : K₂.IsHermitian := witness_K2_simpleFiedler_and_connected.2.2.2
    (∀ β : ℝ, 0 < β →
      (heatKernelGram hK₂ β).PosDef ∧
      (heatKernelGram hK₂ β).trace = 2 ∧
      1 < participationRatio (heatKernelGram hK₂ β)) ∧
    (∀ α : ℝ, 0 < α →
      let τ : ℝ := (α + Real.sqrt (α ^ 2 + 4)) / 2
      (∀ m : Fin 2, hK₂.eigenvalues m < τ) ∧
      resolventMass hK₂.eigenvalues α τ = 2 ∧
      (resolventGram hK₂ α τ).PosDef ∧
      (τ • (1 : Matrix (Fin 2) (Fin 2) ℝ) - K₂) * resolventGram hK₂ α τ =
        α • (1 : Matrix (Fin 2) (Fin 2) ℝ) ∧
      1 < participationRatio (resolventGram hK₂ α τ)) := by
  intro K₂ hK₂
  obtain ⟨⟨π, hlam0, hlam1, _⟩, _⟩ := witness_K2_waterfilling_phase_transition
  constructor
  · intro β hβ
    simpa using entropicLohe_heatKernel_matrix_posDef_and_no_collapse (by norm_num : 2 ≤ 2) hK₂ hβ
  · intro α hα τ
    have hsq_pos : 0 < α ^ 2 + 4 := by positivity
    have hsqrt_sq : Real.sqrt (α ^ 2 + 4) ^ 2 = α ^ 2 + 4 := Real.sq_sqrt (le_of_lt hsq_pos)
    have hτ_gt1 : 1 < τ := by
      dsimp only [τ]
      have hgt : 2 - α < Real.sqrt (α ^ 2 + 4) := by
        by_cases h2α : 2 - α ≤ 0
        · exact lt_of_le_of_lt h2α (Real.sqrt_pos.mpr hsq_pos)
        · push Not at h2α
          have hlt_sq : (2 - α) ^ 2 < Real.sqrt (α ^ 2 + 4) ^ 2 := by
            rw [hsqrt_sq]; nlinarith
          nlinarith [Real.sqrt_nonneg (α ^ 2 + 4)]
      linarith
    have hτ_gt_all : ∀ m : Fin 2, hK₂.eigenvalues m < τ := by
      intro m
      have hm : π.symm m = 0 ∨ π.symm m = 1 := by
        have := (π.symm m).isLt; omega
      rcases hm with h0 | h1
      · have : m = π 0 := by simpa using congrArg π h0
        rw [this, hlam0]; exact hτ_gt1
      · have : m = π 1 := by simpa using congrArg π h1
        rw [this, hlam1]; linarith
    have hquad : τ ^ 2 - α * τ - 1 = 0 := by
      dsimp only [τ]
      nlinarith [hsqrt_sq]
    have hmass : resolventMass hK₂.eigenvalues α τ = 2 := by
      unfold resolventMass
      rw [← Equiv.sum_comp π (fun m => α / (τ - hK₂.eigenvalues m)), Fin.sum_univ_two, hlam0, hlam1]
      have hd1 : τ - 1 ≠ 0 := ne_of_gt (by linarith)
      have hd2 : τ - -1 ≠ 0 := ne_of_gt (by linarith)
      field_simp [hd1, hd2]
      nlinarith [hquad]
    have hburg := burgLogDetLohe_eq_laplacianResolvent_full_rank hK₂ hα hτ_gt_all
      (by simpa using hmass)
    exact ⟨hτ_gt_all, hmass, hburg.2.2.2.2.2.1, hburg.2.2.2.2.2.2.2.1,
      hburg.2.2.2.2.2.2.2.2 (by norm_num)⟩

/-- **Theorem 5.4 — Concrete Directed-Shift Jordan–Wielandt & Unit Product-Sphere Witness.**
For the asymmetric directed shift `M₂ := !![0, 1; 0, 0]`:
1. `jordanWielandt M₂` is Hermitian and traceless;
2. `u = ![1, 0], v = ![0, 1]` give simultaneous `+1` and `-1` eigenpairs of `jordanWielandt M₂`,
   with `(jordanWielandt M₂)² = fromBlocks !![1, 0; 0, 0] 0 0 !![0, 0; 0, 1]`;
3. For the concrete unit bipartite ensemble `zL = (![1, 0], ![0, 1])`, `zR = (![1, 0], ![1, 0])`,
   `productSphereVec` lands on the unit sphere `S³ ⊂ ℝ⁴` (`∀ i, normSq (e i) = 1`), has exact
   averaged Gram matrix `!![1, 1/2; 1/2, 1]`, and strictly beats the arithmetic mean of
   `‖G(zL)‖_F²` and `‖G(zR)‖_F²` (`5/2 < 3`). -/
theorem witness_directed_shift_jordanWielandt_and_productSphere :
    let M₂ : Matrix (Fin 2) (Fin 2) ℝ := !![0, 1; 0, 0]
    let u : Fin 2 → ℝ := ![1, 0]
    let v : Fin 2 → ℝ := ![0, 1]
    let zL : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![0, 1]]
    let zR : Fin 2 → Fin 2 → ℝ := ![![1, 0], ![1, 0]]
    let e : Fin 2 → Fin (2 + 2) → ℝ := fun i => productSphereVec (zL i) (zR i)
    (jordanWielandt M₂).IsHermitian ∧
    Matrix.trace (jordanWielandt M₂) = 0 ∧
    jordanWielandt M₂ *ᵥ Sum.elim u v = (1 : ℝ) • Sum.elim u v ∧
    jordanWielandt M₂ *ᵥ Sum.elim u (-v) = (-1 : ℝ) • Sum.elim u (-v) ∧
    jordanWielandt M₂ * jordanWielandt M₂ =
      Matrix.fromBlocks !![(1 : ℝ), 0; 0, 0] 0 0 !![(0 : ℝ), 0; 0, 1] ∧
    (∀ i : Fin 2, normSq (e i) = 1) ∧
    gramMatrix e = !![(1 : ℝ), (1 / 2 : ℝ); (1 / 2 : ℝ), 1] ∧
    frobSq (gramMatrix e) < (1 / 2 : ℝ) * frobSq (gramMatrix zL) +
      (1 / 2 : ℝ) * frobSq (gramMatrix zR) := by
  intro M₂ u v zL zR e
  have h1 := jordanWielandt_isHermitian M₂
  have heig : jordanWielandt M₂ *ᵥ Sum.elim u v = (1 : ℝ) • Sum.elim u v := by
    rw [(jordanWielandt_eigenpair_iff_svd M₂ 1 u v).1]
    constructor
    · ext i; fin_cases i <;> simp [M₂, u, v, mulVec, dotProduct, Fin.sum_univ_two]
    · ext i; fin_cases i <;> simp [M₂, u, v, mulVec, dotProduct, Fin.sum_univ_two]
  have heig_neg := (jordanWielandt_eigenpair_iff_svd M₂ 1 u v).2 heig
  have hsq : jordanWielandt M₂ * jordanWielandt M₂ =
      Matrix.fromBlocks !![(1 : ℝ), 0; 0, 0] 0 0 !![(0 : ℝ), 0; 0, 1] := by
    rw [(jordanWielandt_sq_eq_blockDiag M₂).1]
    congr 1
    · ext i j; fin_cases i <;> fin_cases j <;> simp [M₂, Matrix.mul_apply, Fin.sum_univ_two]
    · ext i j; fin_cases i <;> fin_cases j <;> simp [M₂, Matrix.mul_apply, Fin.sum_univ_two]
  have hunit : ∀ i : Fin 2, normSq (zL i) = 1 ∧ normSq (zR i) = 1 := by
    intro i; fin_cases i <;> simp [normSq, dot, zL, zR, Fin.sum_univ_two]
  have he_unit : ∀ i : Fin 2, normSq (e i) = 1 :=
    (bipartite_productSphere_norm_and_inner zL zR).2.1 hunit
  have he_gram : gramMatrix e = !![(1 : ℝ), (1 / 2 : ℝ); (1 / 2 : ℝ), 1] := by
    rw [(bipartite_productSphere_norm_and_inner zL zR).2.2]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [gramMatrix, dot, zL, zR, Fin.sum_univ_two] <;> norm_num
  have hfrob_lt :
      frobSq (gramMatrix e) <
        (1 / 2 : ℝ) * frobSq (gramMatrix zL) + (1 / 2 : ℝ) * frobSq (gramMatrix zR) := by
    have hle := (bipartite_productSphere_frobSq_identity zL zR).2.2.1
    have hiff := (bipartite_productSphere_frobSq_identity zL zR).2.2.2.1
    refine lt_of_le_of_ne hle fun heq => ?_
    have hLR : gramMatrix zL = gramMatrix zR := hiff.mp heq
    have h01 := congrFun (congrFun hLR 0) 1
    simp [gramMatrix, dot, zL, zR, Fin.sum_univ_two] at h01
  exact ⟨h1.1, h1.2, heig, heig_neg, hsq, he_unit, he_gram, hfrob_lt⟩

/-- Adjacency weights of the alternating weighted 4-cycle `C₄(2, 1)`:
edges `0 ↔ 1` and `2 ↔ 3` have weight `2`, edges `1 ↔ 2` and `3 ↔ 0` have weight `1`
(`3`-regular, connected, simple Fiedler value `μ_F = 2`, eigenvalues `3, 1, -1, -3`). -/
def w₄ : Fin 4 → Fin 4 → ℝ := fun i j =>
  if (i = 0 ∧ j = 1) ∨ (i = 1 ∧ j = 0) ∨ (i = 2 ∧ j = 3) ∨ (i = 3 ∧ j = 2) then 2
  else if (i = 1 ∧ j = 2) ∨ (i = 2 ∧ j = 1) ∨ (i = 3 ∧ j = 0) ∨ (i = 0 ∧ j = 3) then 1
  else 0

/-- Normalized rational Fiedler eigenvector of `C₄(2, 1)`: `(1/2, 1/2, -1/2, -1/2)`. -/
noncomputable def vF₄ : Fin 4 → ℝ := ![1 / 2, 1 / 2, -(1 / 2), -(1 / 2)]

/-- **Theorem 5.5 — Concrete `N = 4` Alternating 4-Cycle `C₄(2, 1)` Higher-Mode & `k = 2` Rank-Ceiling Witness.**
Exercises the higher-modes clause (`1 < m.val`) of Theorem 2.7 (`regular_graph_fiedler_spectrum_characterization`)
and the `k = 2` rank-saturation ceiling of Theorem 2.6 (`nematicLohe_rank_saturation_ceiling`) on the
explicit `3`-regular connected graph `w₄` with simple Fiedler eigenpair `(μ_F = 2, vF₄)`:
1. `w₄` is `3`-regular, connected, Hermitian, with `IsSimpleFiedlerEigenpair w₄ 2 vF₄`;
2. Its descending spectrum is `(3, 1, -1, -3)`, verifying `∀ m, 1 < m.val → λ(π m) < 1`,
   `γ_crit(1) = 2 = μ_F`, and `γ_crit(2) = 6`;
3. At `γ = 4 ≤ γ_crit(2) = 6` (`τ = 0`, matching `diffusionNystromTrace = 4`), both higher modes
   `π 2` and `π 3` are strictly annihilated (`waterfillSpectrum = 0`), the active support has
   cardinality `2 ≤ 2`, and `participationRatio (waterfillGram hK₄ 4 0) = 8 / 5 ≤ 2`. -/
theorem witness_C4_alternating_higher_modes :
    (∀ i : Fin 4, (∑ j : Fin 4, w₄ i j) = 3) ∧
    (∀ i j : Fin 4, Relation.ReflTransGen (fun a b => 0 < w₄ a b) i j) ∧
    IsSimpleFiedlerEigenpair w₄ 2 vF₄ ∧
    (Matrix.of w₄).IsHermitian ∧
    (∀ hK₄ : (Matrix.of w₄).IsHermitian,
      ∃ π : Equiv.Perm (Fin 4),
        Antitone (hK₄.eigenvalues ∘ π) ∧
        hK₄.eigenvalues (π 0) = 3 ∧
        hK₄.eigenvalues (π 1) = 1 ∧
        hK₄.eigenvalues (π 2) = -1 ∧
        hK₄.eigenvalues (π 3) = -3 ∧
        gammaCrit (hK₄.eigenvalues ∘ π) 1 = 2 ∧
        gammaCrit (hK₄.eigenvalues ∘ π) 2 = 6 ∧
        diffusionNystromTrace hK₄ = 4 ∧
        waterfillMass hK₄.eigenvalues 0 = 4 ∧
        waterfillSpectrum hK₄ 4 0 (π 2) = 0 ∧
        waterfillSpectrum hK₄ 4 0 (π 3) = 0 ∧
        (Finset.univ.filter (fun m : Fin 4 => 0 < waterfillSpectrum hK₄ 4 0 m)).card = 2 ∧
        participationRatio (waterfillGram hK₄ 4 0) = 8 / 5) := by
  have hreg : ∀ i : Fin 4, (∑ j : Fin 4, w₄ i j) = 3 := by
    intro i; fin_cases i <;> (simp [Fin.sum_univ_four, w₄]; norm_num)
  have h01 : 0 < w₄ 0 1 := by simp [w₄]
  have h10 : 0 < w₄ 1 0 := by simp [w₄]
  have h12 : 0 < w₄ 1 2 := by simp [w₄]
  have h21 : 0 < w₄ 2 1 := by simp [w₄]
  have h23 : 0 < w₄ 2 3 := by simp [w₄]
  have h32 : 0 < w₄ 3 2 := by simp [w₄]
  have h30 : 0 < w₄ 3 0 := by simp [w₄]
  have h03 : 0 < w₄ 0 3 := by simp [w₄]
  have hconn : ∀ i j : Fin 4, Relation.ReflTransGen (fun a b => 0 < w₄ a b) i j := by
    intro i j
    fin_cases i <;> fin_cases j
    · exact .refl
    · exact .single h01
    · exact Relation.ReflTransGen.trans (.single h01) (.single h12)
    · exact .single h03
    · exact .single h10
    · exact .refl
    · exact .single h12
    · exact Relation.ReflTransGen.trans (.single h12) (.single h23)
    · exact Relation.ReflTransGen.trans (.single h21) (.single h10)
    · exact .single h21
    · exact .refl
    · exact .single h23
    · exact .single h30
    · exact Relation.ReflTransGen.trans (.single h30) (.single h01)
    · exact .single h32
    · exact .refl
  have hsymm : ∀ i j : Fin 4, w₄ i j = w₄ j i := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [w₄]
  have hnn : ∀ i j : Fin 4, 0 ≤ w₄ i j := by
    intro i j; fin_cases i <;> fin_cases j <;> simp [w₄]
  have hlap : ∀ x : Fin 4 → ℝ,
      weightedLaplacianApply w₄ x 0 = 3 * x 0 - 2 * x 1 - x 3 ∧
      weightedLaplacianApply w₄ x 1 = 3 * x 1 - 2 * x 0 - x 2 ∧
      weightedLaplacianApply w₄ x 2 = 3 * x 2 - 2 * x 3 - x 1 ∧
      weightedLaplacianApply w₄ x 3 = 3 * x 3 - 2 * x 2 - x 0 := by
    intro x
    unfold weightedLaplacianApply
    refine ⟨?_, ?_, ?_, ?_⟩ <;> (simp [Fin.sum_univ_four, w₄]; ring)
  have hvF_eig : IsLaplacianEigenpair w₄ 2 vF₄ := by
    intro i
    have hl := hlap vF₄
    fin_cases i
    · change weightedLaplacianApply w₄ vF₄ 0 = 2 * vF₄ 0
      rw [hl.1]; simp [vF₄]; norm_num
    · change weightedLaplacianApply w₄ vF₄ 1 = 2 * vF₄ 1
      rw [hl.2.1]; simp [vF₄]; norm_num
    · change weightedLaplacianApply w₄ vF₄ 2 = 2 * vF₄ 2
      rw [hl.2.2.1]; simp [vF₄]; norm_num
    · change weightedLaplacianApply w₄ vF₄ 3 = 2 * vF₄ 3
      rw [hl.2.2.2]; simp [vF₄]; norm_num
  have hvF_zero : (∑ i : Fin 4, vF₄ i) = 0 := by
    simp [Fin.sum_univ_four, vF₄]
  have hvF_norm : (∑ i : Fin 4, (vF₄ i) ^ 2) = 1 := by
    simp [Fin.sum_univ_four, vF₄]; norm_num
  have hmin : ∀ mu u, IsLaplacianEigenpair w₄ mu u → u ≠ 0 → 0 < mu → 2 ≤ mu := by
    intro mu u heig hu hmu
    have hl := hlap u
    have h0 : 3 * u 0 - 2 * u 1 - u 3 = mu * u 0 := by rw [← hl.1]; exact heig 0
    have h1 : 3 * u 1 - 2 * u 0 - u 2 = mu * u 1 := by rw [← hl.2.1]; exact heig 1
    have h2 : 3 * u 2 - 2 * u 3 - u 1 = mu * u 2 := by rw [← hl.2.2.1]; exact heig 2
    have h3 : 3 * u 3 - 2 * u 2 - u 0 = mu * u 3 := by rw [← hl.2.2.2]; exact heig 3
    have hs : mu * (u 0 + u 1 + u 2 + u 3) = 0 := by linarith
    have hs0 : u 0 + u 1 + u 2 + u 3 = 0 := (mul_eq_zero.mp hs).resolve_left (ne_of_gt hmu)
    have ha : (mu - 2) * (u 0 + u 1 - u 2 - u 3) = 0 := by linarith
    have hb : (mu - 4) * (u 0 - u 1 - u 2 + u 3) = 0 := by linarith
    have hc : (mu - 6) * (u 0 - u 1 + u 2 - u 3) = 0 := by linarith
    by_cases ha0 : u 0 + u 1 - u 2 - u 3 ≠ 0
    · have : mu - 2 = 0 := (mul_eq_zero.mp ha).resolve_right ha0; linarith
    · push Not at ha0
      by_cases hb0 : u 0 - u 1 - u 2 + u 3 ≠ 0
      · have : mu - 4 = 0 := (mul_eq_zero.mp hb).resolve_right hb0; linarith
      · push Not at hb0
        by_cases hc0 : u 0 - u 1 + u 2 - u 3 ≠ 0
        · have : mu - 6 = 0 := (mul_eq_zero.mp hc).resolve_right hc0; linarith
        · push Not at hc0
          exfalso; apply hu; funext i
          fin_cases i
          · change u 0 = 0; linarith
          · change u 1 = 0; linarith
          · change u 2 = 0; linarith
          · change u 3 = 0; linarith
  have hsimple : ∀ u, IsLaplacianEigenpair w₄ 2 u → ∃ c : ℝ, u = c • vF₄ := by
    intro u heig
    have hl := hlap u
    have h0 : 3 * u 0 - 2 * u 1 - u 3 = 2 * u 0 := by rw [← hl.1]; exact heig 0
    have h1 : 3 * u 1 - 2 * u 0 - u 2 = 2 * u 1 := by rw [← hl.2.1]; exact heig 1
    have h2 : 3 * u 2 - 2 * u 3 - u 1 = 2 * u 2 := by rw [← hl.2.2.1]; exact heig 2
    have h3 : 3 * u 3 - 2 * u 2 - u 0 = 2 * u 3 := by rw [← hl.2.2.2]; exact heig 3
    refine ⟨2 * u 0, funext fun i => ?_⟩
    fin_cases i
    · change u 0 = (2 * u 0) * vF₄ 0; simp [vF₄]; ring
    · change u 1 = (2 * u 0) * vF₄ 1; simp [vF₄]; linarith
    · change u 2 = (2 * u 0) * vF₄ 2; simp [vF₄]; linarith
    · change u 3 = (2 * u 0) * vF₄ 3; simp [vF₄]; linarith
  have hFied : IsSimpleFiedlerEigenpair w₄ 2 vF₄ :=
    ⟨hsymm, hnn, hvF_eig, by norm_num, hvF_zero, hvF_norm, hmin, hsimple⟩
  have hHerm : (Matrix.of w₄).IsHermitian := by
    ext i j; simp [Matrix.conjTranspose_apply, hsymm]
  refine ⟨hreg, hconn, hFied, hHerm, fun hK₄ => ?_⟩
  obtain ⟨_, hK', hspec⟩ :=
    regular_graph_fiedler_spectrum_characterization (by norm_num : 0 < 4) w₄ 3 2 vF₄ hreg hconn hFied
  cases Subsingleton.elim hK' hK₄
  obtain ⟨π, hanti, _⟩ := exists_antitone_eigenvalue_perm hK₄.eigenvalues
  obtain ⟨hlam0_raw, _, hlam1_raw, _, _, hcrit1_raw⟩ := hspec π hanti
  have hlam0 : hK₄.eigenvalues (π 0) = 3 := hlam0_raw
  have hlam1 : hK₄.eigenvalues (π 1) = 1 := by
    have : hK₄.eigenvalues (π 1) = 3 - 2 := hlam1_raw
    linarith
  have hcrit1 : gammaCrit (hK₄.eigenvalues ∘ π) 1 = 2 := hcrit1_raw
  -- Any nonzero eigenvector of `Matrix.of w₄` with eigenvalue `μ` must appear in `hK₄.eigenvalues`
  have hmem_eig : ∀ (μ : ℝ) (v : Fin 4 → ℝ), v ≠ 0 → Matrix.of w₄ *ᵥ v = μ • v →
      ∃ m : Fin 4, hK₄.eigenvalues m = μ := by
    intro μ v hv_ne hv_eig
    by_contra hall
    push Not at hall
    set U : Matrix (Fin 4) (Fin 4) ℝ := (hK₄.eigenvectorUnitary : Matrix (Fin 4) (Fin 4) ℝ)
    have hUtv : Uᵀ *ᵥ v = 0 := by
      funext m
      have hmul_u := eigenCol_mulVec hK₄ m
      have hsym_dot :
          dotProduct (Matrix.of w₄ *ᵥ eigenCol hK₄ m) v =
            dotProduct (eigenCol hK₄ m) (Matrix.of w₄ *ᵥ v) := by
        simp only [dotProduct, mulVec, Matrix.of_apply, Finset.sum_mul, Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
        rw [hsymm j i]; ring
      rw [hmul_u, hv_eig] at hsym_dot
      have hscal : hK₄.eigenvalues m * dotProduct (eigenCol hK₄ m) v =
          μ * dotProduct (eigenCol hK₄ m) v := by
        rw [dotProduct, Finset.mul_sum, Finset.mul_sum]
        calc
          ∑ i : Fin 4, hK₄.eigenvalues m * (eigenCol hK₄ m i * v i)
              = ∑ i : Fin 4, (hK₄.eigenvalues m * eigenCol hK₄ m i) * v i :=
                Finset.sum_congr rfl fun i _ => by ring
          _ = ∑ i : Fin 4, eigenCol hK₄ m i * (μ * v i) := by
                simpa [dotProduct, Pi.smul_apply, smul_eq_mul] using hsym_dot
          _ = ∑ i : Fin 4, μ * (eigenCol hK₄ m i * v i) :=
                Finset.sum_congr rfl fun i _ => by ring
      have hzero : (hK₄.eigenvalues m - μ) * dotProduct (eigenCol hK₄ m) v = 0 := by linarith
      have hdot0 : dotProduct (eigenCol hK₄ m) v = 0 :=
        (mul_eq_zero.mp hzero).resolve_left (sub_ne_zero.mpr (hall m))
      simpa [U, mulVec, dotProduct, eigenCol, Matrix.transpose_apply] using hdot0
    have hv0 : v = 0 := by
      calc
        v = (1 : Matrix (Fin 4) (Fin 4) ℝ) *ᵥ v := (Matrix.one_mulVec v).symm
        _ = (U * Uᵀ) *ᵥ v := by rw [unitary_mul_transpose hK₄]
        _ = U *ᵥ (Uᵀ *ᵥ v) := by rw [Matrix.mulVec_mulVec]
        _ = 0 := by rw [hUtv, Matrix.mulVec_zero]
    exact hv_ne hv0
  let v₂ : Fin 4 → ℝ := ![1 / 2, -(1 / 2), -(1 / 2), 1 / 2]
  let v₃ : Fin 4 → ℝ := ![1 / 2, -(1 / 2), 1 / 2, -(1 / 2)]
  have hv₂_ne : v₂ ≠ 0 := by
    intro h; have := congrFun h 0; simp [v₂] at this
  have hv₃_ne : v₃ ≠ 0 := by
    intro h; have := congrFun h 0; simp [v₃] at this
  have hv₂_eig : Matrix.of w₄ *ᵥ v₂ = (-1 : ℝ) • v₂ := by
    funext i; fin_cases i <;> (simp [mulVec, dotProduct, Fin.sum_univ_four, w₄, v₂]; norm_num)
  have hv₃_eig : Matrix.of w₄ *ᵥ v₃ = (-3 : ℝ) • v₃ := by
    funext i; fin_cases i <;> (simp [mulVec, dotProduct, Fin.sum_univ_four, w₄, v₃]; norm_num)
  obtain ⟨m₂, hm₂⟩ := hmem_eig (-1) v₂ hv₂_ne hv₂_eig
  obtain ⟨m₃, hm₃⟩ := hmem_eig (-3) v₃ hv₃_ne hv₃_eig
  have hk₂_eq : hK₄.eigenvalues (π (π.symm m₂)) = -1 := by simpa using hm₂
  have hk₃_eq : hK₄.eigenvalues (π (π.symm m₃)) = -3 := by simpa using hm₃
  have hk₂_val : π.symm m₂ = 2 := by
    have hle : hK₄.eigenvalues (π (π.symm m₃)) < hK₄.eigenvalues (π (π.symm m₂)) := by linarith
    have hlt_idx : π.symm m₂ < π.symm m₃ := by
      by_contra hge
      have := hanti (not_lt.mp hge)
      change hK₄.eigenvalues (π (π.symm m₂)) ≤ hK₄.eigenvalues (π (π.symm m₃)) at this
      linarith
    have hne0 : π.symm m₂ ≠ 0 := fun h => by rw [h, hlam0] at hk₂_eq; linarith
    have hne1 : π.symm m₂ ≠ 1 := fun h => by rw [h, hlam1] at hk₂_eq; linarith
    have hval2 : (π.symm m₂).val < (π.symm m₃).val := hlt_idx
    have hval3 : (π.symm m₃).val < 4 := (π.symm m₃).isLt
    have hnot0 : (π.symm m₂).val ≠ 0 := fun h => hne0 (Fin.ext h)
    have hnot1 : (π.symm m₂).val ≠ 1 := fun h => hne1 (Fin.ext h)
    exact Fin.ext (by omega)
  have hk₃_val : π.symm m₃ = 3 := by
    have hle : hK₄.eigenvalues (π (π.symm m₃)) < hK₄.eigenvalues (π (π.symm m₂)) := by linarith
    have hlt_idx : π.symm m₂ < π.symm m₃ := by
      by_contra hge
      have := hanti (not_lt.mp hge)
      change hK₄.eigenvalues (π (π.symm m₂)) ≤ hK₄.eigenvalues (π (π.symm m₃)) at this
      linarith
    rw [hk₂_val] at hlt_idx
    have hval3 : (π.symm m₃).val < 4 := (π.symm m₃).isLt
    have hgt2 : (2 : ℕ) < (π.symm m₃).val := hlt_idx
    exact Fin.ext (by omega)
  have hlam2 : hK₄.eigenvalues (π 2) = -1 := by rw [← hk₂_val]; exact hk₂_eq
  have hlam3 : hK₄.eigenvalues (π 3) = -3 := by rw [← hk₃_val]; exact hk₃_eq
  have hsumπ : ∀ f : Fin 4 → ℝ, (∑ m : Fin 4, f m) = f (π 0) + f (π 1) + f (π 2) + f (π 3) := by
    intro f
    rw [← Equiv.sum_comp π f, Fin.sum_univ_four]
  have hcrit2 : gammaCrit (hK₄.eigenvalues ∘ π) 2 = 6 := by
    unfold gammaCrit
    rw [Fin.sum_univ_four]
    simp only [Function.comp_apply, hlam0, hlam1, hlam2, hlam3, Fin.lt_def]
    norm_num
  have hNys : diffusionNystromTrace hK₄ = 4 := by
    unfold diffusionNystromTrace
    rw [hsumπ, hlam0, hlam1, hlam2, hlam3]
    norm_num
  have hmass : waterfillMass hK₄.eigenvalues 0 = 4 := by
    unfold waterfillMass
    rw [hsumπ, hlam0, hlam1, hlam2, hlam3]
    norm_num
  have hσ0 : waterfillSpectrum hK₄ 4 0 (π 0) = 3 := by
    unfold waterfillSpectrum; rw [hlam0]; norm_num
  have hσ1 : waterfillSpectrum hK₄ 4 0 (π 1) = 1 := by
    unfold waterfillSpectrum; rw [hlam1]; norm_num
  have hceil := nematicLohe_rank_saturation_ceiling (by norm_num : 0 < 4) hK₄ π hanti
    (by norm_num : (0 : ℝ) < 4) hmass 2 (by norm_num) (by rw [hcrit2]; norm_num)
  have hσ2 : waterfillSpectrum hK₄ 4 0 (π 2) = 0 := hceil.1 2 le_rfl
  have hσ3 : waterfillSpectrum hK₄ 4 0 (π 3) = 0 := hceil.1 3 (by decide)
  have hcard : (Finset.univ.filter (fun m : Fin 4 => 0 < waterfillSpectrum hK₄ 4 0 m)).card = 2 := by
    have hset :
        Finset.univ.filter (fun m : Fin 4 => 0 < waterfillSpectrum hK₄ 4 0 m) = {π 0, π 1} := by
      ext m
      simp only [Finset.mem_filter, Finset.mem_univ, true_and, Finset.mem_insert,
        Finset.mem_singleton]
      have hm : m = π (π.symm m) := (π.apply_symm_apply m).symm
      rw [hm]
      generalize π.symm m = j
      fin_cases j
      · simp [hσ0]
      · simp [hσ1]
      · have hne0 : π 2 ≠ π 0 := fun h => absurd (π.injective h) (by decide)
        have hne1 : π 2 ≠ π 1 := fun h => absurd (π.injective h) (by decide)
        simp [hσ2, hne0, hne1]
      · have hne0 : π 3 ≠ π 0 := fun h => absurd (π.injective h) (by decide)
        have hne1 : π 3 ≠ π 1 := fun h => absurd (π.injective h) (by decide)
        simp [hσ3, hne0, hne1]
    rw [hset, Finset.card_pair]
    intro h; exact absurd (π.injective h) (by decide)
  have hPR : participationRatio (waterfillGram hK₄ 4 0) = 8 / 5 := by
    unfold participationRatio waterfillGram
    rw [spectralMatrix_trace hK₄, spectralMatrix_frobSq hK₄, hsumπ, hsumπ, hσ0, hσ1, hσ2, hσ3]
    norm_num
  exact ⟨π, hanti, hlam0, hlam1, hlam2, hlam3, hcrit1, hcrit2, hNys, hmass, hσ2, hσ3, hcard, hPR⟩

end Family5

/-! ## Registered Foundation Nodes (38 Headline Theorems — 1-to-1 `NodeMeta`) -/

section RegisteredNodes

-- Family 1 (10 nodes: 8 `.mathematics`, 2 `.rooted`)
def node_gramMatrix_posSemidef : NodeMeta :=
  { decl := ``gramMatrix_posSemidef, rung := 0, kind := .proven, root := .mathematics, imports := [],
    title := "GRAM MATRIX PSD, SYMMETRY & TRACE: gramMatrix z is IsHermitian, PosSemidef, with trace ∑ ‖z_i‖²",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_gram_frobSq_eq_sq_card_mul_nematicCov_frobSq : NodeMeta :=
  { decl := ``gram_frobSq_eq_sq_card_mul_nematicCov_frobSq, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "EXACT GRAM–COVARIANCE DUALITY: tr(G(z)) = N tr(nematicCov z) and ‖G(z)‖_F² = N² ‖nematicCov z‖_F²",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_participationRatio_gram_eq_nematicCov : NodeMeta :=
  { decl := ``participationRatio_gram_eq_nematicCov, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "PARTICIPATION-RATIO DUALITY: PR(gramMatrix z) = PR(nematicCov z) for all 0 < N",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_unit_sphere_participationRatio_bounds : NodeMeta :=
  { decl := ``unit_sphere_participationRatio_bounds, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "UNIT-SPHERE PARTICIPATION-RATIO BOUNDS & EXTREMALITIES: 1 ≤ PR(G) ≤ min(D, N), with exact iff characterizations for nematic collinearity (PR = 1), spherical isotropy (PR = D), and mutual orthogonality (PR = N)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_matrixNematicLoheEnergy_complete_square : NodeMeta :=
  { decl := ``matrixNematicLoheEnergy_complete_square, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "MATRIX NEMATIC LOHE EXACT SQUARE COMPLETION: E_NL(K, γ; G) = (γ / (4 N)) ‖G - (N / γ) K‖_F² - (N / (4 γ)) ‖K‖_F² (nearest-Gram Frobenius projection)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_nematicLoheEnergy_complete_square : NodeMeta :=
  { decl := ``nematicLoheEnergy_complete_square, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "EMBEDDING NEMATIC LOHE SQUARE COMPLETION: E_NL(K, γ; z) = (γ / (4 N)) ‖G(z) - (N / γ) K‖_F² - (N / (4 γ)) ‖K‖_F²",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_nematicLoheEnergy_eq_dirichlet_and_infonce : NodeMeta :=
  { decl := ``nematicLoheEnergy_eq_dirichlet_and_infonce, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "NEMATIC LOHE = DIRICHLET + INFONCE 2ND-ORDER POLYNOMIAL: exact identity linking nematicLoheEnergy, couplingDirichletEnergy, couplingDegreeSum, and ZeroNNFrontier.infonce_second_order_eq_mean_plus_nematic (general meanVec residual + centered specialization)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_nematicLohe_sitewise_directional_deriv : NodeMeta :=
  { decl := ``nematicLohe_sitewise_directional_deriv, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "NEMATIC LOHE SITEWISE DIRECTIONAL DERIVATIVE: exact HasDerivAt of nematicLoheEnergy at z i₀ equals ⟨-(∑ K_{i₀ j} z_j) + γ (nematicCov z) z_{i₀}, δ⟩",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1)" }

def node_nematicLoheEnergy_su2Energy_bridge : NodeMeta :=
  { decl := ``nematicLoheEnergy_su2Energy_bridge, rung := 0, kind := .proven,
    root := .rooted, imports := [],
    title := "SPINE-ROOTED SU(2) NEMATIC LOHE ENERGY BRIDGE: innerNematicLoheEnergy (Kr K) γ q = SpineSU2.su2Energy K (ofQuat q hq 1) / 4 + (γ N / 4) ‖nematicCov (quatCoords ∘ q)‖_F²",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1; spine bridge to SpineSU2.su2Energy)" }

def node_nematicLohe_quat_descent_eq_loheRHS_sub_nematic : NodeMeta :=
  { decl := ``nematicLohe_quat_descent_eq_loheRHS_sub_nematic, rung := 0, kind := .proven,
    root := .rooted, imports := [],
    title := "SPINE-ROOTED SU(2) NEMATIC LOHE DESCENT BRIDGE: unique sitewise constrained descent on S³ ⊂ ℍ equals coupledLoheDescentField minus projected nematic repulsion, and maps via toMatrixℂ (2 • ·) to SpineSU2.su2Flow + toMatrixℂ (2 • loheRHS (q i₀) (γ • innerCovApply q (q i₀)))",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 1; spine bridge to SpineSU2.su2Flow & BridgeLohe.loheRHS)" }

-- Family 2 (9 nodes: all `.mathematics`)
def node_spectral_waterfilling_threshold_exists_unique : NodeMeta :=
  { decl := ``spectral_waterfilling_threshold_exists_unique, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "SPECTRAL WATER-FILLING THRESHOLD EXISTENCE & UNIQUENESS: for 0 < N and γ > 0, ∃! τ solving ∑_m max(λ_m - τ, 0) = γ (and any solution satisfies τ < max_m λ_m)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_spectral_waterfilling_global_minimizer : NodeMeta :=
  { decl := ``spectral_waterfilling_global_minimizer, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "SPECTRAL WATER-FILLING GLOBAL OPTIMALITY & UNIQUENESS: exact gap identity (nonnegative on PSD matrices) proves waterfillGram hK γ τ is the unique global minimizer of matrixNematicLoheEnergy K γ over {G.PosSemidef ∧ tr G = N}",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_nematicLohe_eq_diffusionNystrom_half_at_trace_gamma : NodeMeta :=
  { decl := ``nematicLohe_eq_diffusionNystrom_half_at_trace_gamma, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "EXACT LOHE ≡ POSITIVE-SPECTRAL DIFFUSION NYSTRÖM (t = 1/2) COINCIDENCE: at γ_Nys = ∑ max(λ_m, 0) > 0, τ = 0 and the unique Nematic Lohe minimizer is (N / γ_Nys) • diffusionNystromHalfGram hK = (N / γ_Nys) • (Φ Φᵀ)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_exists_antitone_eigenvalue_perm : NodeMeta :=
  { decl := ``exists_antitone_eigenvalue_perm, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "UNCONDITIONAL DESCENDING EIGENVALUE SORTING: every real spectrum lam admits π ∈ S_N with Antitone (lam ∘ π) preserving waterfillMass",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_waterfilling_mode_activation_iff : NodeMeta :=
  { decl := ``waterfilling_mode_activation_iff, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "WATER-FILLING MODE ACTIVATION THRESHOLD: mode π k is strictly active (both max(λ_{π k} - τ, 0) > 0 and waterfillSpectrum > 0) iff γ > γ_crit(k) = ∑_{m < k} (λ_{π m} - λ_{π k})",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_nematicLohe_rank_saturation_ceiling : NodeMeta :=
  { decl := ``nematicLohe_rank_saturation_ceiling, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "γ RANK-SATURATION CEILING: for γ ≤ γ_crit(k) (0 < k), all modes m ≥ k vanish, active rank ≤ k, and PR(G*(γ)) ≤ k regardless of ambient dimension D",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2)" }

def node_regular_graph_fiedler_spectrum_characterization : NodeMeta :=
  { decl := ``regular_graph_fiedler_spectrum_characterization, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONNECTED d-REGULAR FIEDLER SPECTRUM: top eigenvalue is simple d (constant mode), second is simple d - μ_F (Fiedler mode), rest < d - μ_F, and γ_crit(2) = μ_F",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2; bridges to FiedlerEdgeIntegrity)" }

def node_fiedler_bifurcation_threshold_and_rank1_collapse : NodeMeta :=
  { decl := ``fiedler_bifurcation_threshold_and_rank1_collapse, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "FIEDLER PHASE TRANSITION (γ_crit = μ_F): for 0 < γ ≤ μ_F, waterfillGram = 1 ⊗ 1 (PR = 1, unique spectrahedron minimizer by Theorem 2.2); for γ > μ_F, Fiedler mode activates strictly (PR > 1, strictly lower energy than consensus)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2; bridges to FiedlerEdgeIntegrity)" }

def node_fiedler_centered_subspace_breaks_collapse : NodeMeta :=
  { decl := ``fiedler_centered_subspace_breaks_collapse, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "MEAN-CENTERING / FIEDLER-SUBSPACE COROLLARY: Fiedler.fiedlerCentered enforces G 1 = 0, projecting out constant eigenvalue d so the Fiedler mode is strictly active on the zero-mean spectrahedron for EVERY γ > 0",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 2; bridges to Fiedler & FiedlerEdgeIntegrity)" }

-- Family 3 (8 nodes: all `.mathematics`)
def node_schatten_waterfilling_threshold_exists_unique : NodeMeta :=
  { decl := ``schatten_waterfilling_threshold_exists_unique, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "SCHATTEN-p WATER-FILLING THRESHOLD (p > 1): for 0 < N and γ > 0, ∃! τ solving ∑ (max(λ_m - τ, 0) / γ)^(1/(p-1)) = N (and any solution satisfies τ < max_m λ_m)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Schatten-p Generalization)" }

def node_schatten_p_lohe_global_minimizer : NodeMeta :=
  { decl := ``schatten_p_lohe_global_minimizer, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "SCHATTEN-p NEMATIC LOHE BREGMAN GLOBAL OPTIMALITY: exact Bregman gap (nonnegative on σ ≥ 0) proves σ*_m = (max(λ_m - τ, 0)/γ)^(1/(p-1)) is the unique global minimizer",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Schatten-p Generalization)" }

def node_schatten_p_lohe_eq_diffusionNystrom_t : NodeMeta :=
  { decl := ``schatten_p_lohe_eq_diffusionNystrom_t, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "SCHATTEN-p GENERALIZATION — GENERAL-t POSITIVE-SPECTRAL NYSTRÖM: for ANY t > 0, setting p = 1 + 1/(2t) at γ_Nys(t) gives τ = 0 and unique minimizer σ*_m ∝ (λ_m^+)^(2t) (retains hard cutoff)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Schatten-p Generalization)" }

def node_entropicLohe_eq_graphHeatKernel_full_rank : NodeMeta :=
  { decl := ``entropicLohe_eq_graphHeatKernel_full_rank, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "FULL-RANK CURE 1 — VON NEUMANN ENTROPIC LOHE ≡ GRAPH HEAT KERNEL: exact KL-divergence gap proves σ*_m(β) = N exp(β λ_m)/∑ exp(β λ_k) = N exp(-β μ_m)/∑ exp(-β μ_k) is the unique global minimizer with strictly positive full rank ∀ m, 0 < σ*_m",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Full-Rank Cure 1)" }

def node_entropicLohe_heatKernel_matrix_posDef_and_no_collapse : NodeMeta :=
  { decl := ``entropicLohe_heatKernel_matrix_posDef_and_no_collapse, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "HEAT-KERNEL MATRIX POSDEF & ZERO RANK-1 COLLAPSE: for 2 ≤ N and ANY β > 0, heatKernelGram hK β is PosDef, has trace N, and satisfies 1 < PR",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Full-Rank Cure 1)" }

def node_burg_resolvent_threshold_exists_unique : NodeMeta :=
  { decl := ``burg_resolvent_threshold_exists_unique, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "BURG RESOLVENT SHIFT EXISTENCE & UNIQUENESS: for 0 < N and α > 0, ∃! τ > max_m λ_m solving ∑_m α / (τ - λ_m) = N",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Full-Rank Cure 2)" }

def node_burgLogDetLohe_eq_laplacianResolvent_full_rank : NodeMeta :=
  { decl := ``burgLogDetLohe_eq_laplacianResolvent_full_rank, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "FULL-RANK CURE 2 — BURG LOG-DET LOHE ≡ GRAPH LAPLACIAN RESOLVENT: exact Burg-divergence gap proves σ*_m(α) = α / (τ - λ_m) > 0 is the unique global minimizer, with matrix identity (τ I - K) G_res = α I, PosDef, and 1 < PR for 2 ≤ N",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Full-Rank Cure 2)" }

def node_burg_logDet_sitewise_directional_deriv : NodeMeta :=
  { decl := ``burg_logDet_sitewise_directional_deriv, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "BURG LOG-DET SITEWISE DERIVATIVE (JACOBI) & D = N BRIDGE: exact HasDerivAt of -(α/2) log det C (force +(α/N) C⁻¹ z, matching Theorem 3.7 α I) and -(α N/2) log det C (force +α C⁻¹ z, matching (α N) I), plus det(G) = N^N det(C) at D = N",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 3 — Full-Rank Cure 2)" }

-- Family 4 (6 nodes: all `.mathematics`)
def node_jordanWielandt_isHermitian : NodeMeta :=
  { decl := ``jordanWielandt_isHermitian, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "JORDAN–WIELANDT HERMITIAN DILATION: for any directed M, H(M) = [[0, M], [Mᵀ, 0]] is IsHermitian and traceless",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

def node_jordanWielandt_eigenpair_iff_svd : NodeMeta :=
  { decl := ``jordanWielandt_eigenpair_iff_svd, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "JORDAN–WIELANDT EIGENPAIR ↔ SVD & MIRROR SPECTRUM: H(M)(u, v) = σ(u, v) ↔ M v = σ u ∧ Mᵀ u = σ v, implying H(M)(u, -v) = (-σ)(u, -v)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

def node_jordanWielandt_sq_eq_blockDiag : NodeMeta :=
  { decl := ``jordanWielandt_sq_eq_blockDiag, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "JORDAN–WIELANDT SQUARE = BLOCK-DIAGONAL GRAM: H(M)² = blockDiag(M Mᵀ, Mᵀ M), squaring singular eigenpairs",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

def node_jordanWielandt_loheHamiltonian_eq_two_directed_coupling : NodeMeta :=
  { decl := ``jordanWielandt_loheHamiltonian_eq_two_directed_coupling, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "JORDAN–WIELANDT BIPARTITE LOHE HAMILTONIAN: couplingLoheHamiltonian (H(M)) (zL ⊕ zR) = 2 ∑_i ∑_j M_{ij} ⟪zL_i, zR_j⟫_ℝ (plus degree sum & unit-sphere Dirichlet form)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

def node_bipartite_productSphere_norm_and_inner : NodeMeta :=
  { decl := ``bipartite_productSphere_norm_and_inner, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "UNIT PRODUCT-SPHERE EMBEDDING: e_i = (1/√2)(zL_i ⊕ zR_i) preserves unit sphere S^{2D-1} and averages inner products and Gram matrices G(e) = (1/2) G(zL) + (1/2) G(zR)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

def node_bipartite_productSphere_frobSq_identity : NodeMeta :=
  { decl := ``bipartite_productSphere_frobSq_identity, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "PRODUCT-SPHERE GRAM FROBENIUS CONVEXITY & UNIT-SPHERE PR BOOST: ‖G(e)‖_F² = (1/2)‖G(zL)‖_F² + (1/2)‖G(zR)‖_F² - (1/4)‖G(zL) - G(zR)‖_F², yielding PR(G(e)) ≥ 2 / (1/PR(G(zL)) + 1/PR(G(zR))) on unit spheres with equality iff G(zL) = G(zR)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 4)" }

-- Family 5 (5 concrete non-vacuity witness nodes: all `.mathematics`)
def node_witness_K2_simpleFiedler_and_connected : NodeMeta :=
  { decl := ``witness_K2_simpleFiedler_and_connected, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE K₂ WITNESS (FIEDLER & CONNECTEDNESS): explicit N = 2 graph w₂ is 1-regular, connected, Hermitian, with IsSimpleFiedlerEigenpair w₂ 2 vF₂",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 5 — Non-Vacuity)" }

def node_witness_K2_waterfilling_phase_transition : NodeMeta :=
  { decl := ``witness_K2_waterfilling_phase_transition, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE K₂ PHASE TRANSITION WITNESS: realizes γ_crit = 2, rank-1 collapse + t = 1/2 Nyström coincidence at γ = 1 (PR = 1), and Fiedler symmetry breaking at γ = 4 (G* = !![1, 1/2; 1/2, 1], PR = 8/5 > 1)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 5 — Non-Vacuity)" }

def node_witness_K2_cures_strict_full_rank : NodeMeta :=
  { decl := ``witness_K2_cures_strict_full_rank, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE K₂ FULL-RANK CURES WITNESS: realizes PosDef + PR > 1 for Von Neumann Heat Kernel (∀ β > 0) and exact closed-form Burg Resolvent τ(α) = (α + √(α² + 4))/2 (∀ α > 0)",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 5 — Non-Vacuity)" }

def node_witness_directed_shift_jordanWielandt_and_productSphere : NodeMeta :=
  { decl := ``witness_directed_shift_jordanWielandt_and_productSphere, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE DIRECTED-SHIFT & PRODUCT-SPHERE WITNESS: explicit asymmetric M₂ = !![0, 1; 0, 0] realizes ±1 Jordan–Wielandt SVD eigenpairs, block-diagonal H(M₂)², and unit S³ product-sphere Gram averaging with strict Frobenius drop",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 5 — Non-Vacuity)" }

def node_witness_C4_alternating_higher_modes : NodeMeta :=
  { decl := ``witness_C4_alternating_higher_modes, rung := 0, kind := .proven,
    root := .mathematics, imports := [],
    title := "CONCRETE C₄(2, 1) HIGHER-MODE & k = 2 RANK-CEILING WITNESS: 3-regular connected 4-cycle with IsSimpleFiedlerEigenpair w₄ 2 vF₄, spectrum (3, 1, -1, -3), γ_crit(2) = 6, active rank 2, and PR = 8/5 ≤ 2 at γ = 4",
    paper := "Spectral Lohe–Nyström Duality Formalization 2026-11-28 (Family 5 — Non-Vacuity)" }

end RegisteredNodes

end Foundation.Rung0.SpectralLoheNystrom
