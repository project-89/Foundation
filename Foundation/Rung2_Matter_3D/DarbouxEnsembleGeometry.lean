/-
Rung 2 (matter / 3D) — CANONICAL 3-POINT GRAM–SCHMIDT (DARBOUX-STYLE) FRAMES, WEIGHTED
R-CONVOLUTION 3D MOLECULAR FIELD KERNELS, BOLTZMANN MULTI-CONFORMER ENSEMBLES, AND KABSCH /
PROCRUSTES SO(3) ALIGNMENT.

This module formalizes four self-contained geometric, linear-algebraic, and positive-definite
kernel theorem families powering `R3D v3` (canonical 3-point local-frame 3D molecular field
convolution, pure Schur-product multi-kernel fusion, Boltzmann conformer ensembles, and Kabsch
`SO(3)` trace alignment), building directly on `Foundation.Rung2_Matter_3D.MolecularFieldGeometry`.

Notation convention: in prose below, `‖v‖₂²` denotes the Euclidean squared norm `sqNorm3 v` on
`ℝ³ = Fin 3 → ℝ` (and `sqNormD v` on `ℝᵈ = Fin d → ℝ`), distinct from Mathlib's sup-norm `‖·‖` on
`Pi`; `‖v‖₂` denotes `norm3 v = √(sqNorm3 v)`, `‖x - y‖₂²` denotes `sqDist3 x y`, and `u × v`
denotes `cross3 u v`. Here `darbouxFrame` denotes the canonical 3-point Gram–Schmidt local frame
anchored at an ordered triple `(a₀, a₁, a₂)` (not the classical Frenet/Darboux surface-curve frame).

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta + MolecularFieldGeometry only; zero
`sorry`; all 41 headline `theorem` declarations listed below are registered 1-to-1 with `NodeMeta`
entries in §5; all internal helper lemmas are `private` and unregistered):

1. **Theorem Family 1 — Canonical 3-Point Gram–Schmidt (Darboux-Style) Frame `F(a₀, a₁, a₂) ∈ SO(3)`,
   Local-Coordinate `SE(3)` Invariance, Chiral Parity Flip, Signed-Volume Bridge & Pair Alignment
   (15 theorems):**
   - `cross3_orth_left`, `cross3_orth_right`, `sqNorm3_cross3` (Lagrange identity),
     `det_eq_dot_cross3`, and `cross3_mulVec_orth`:
     Exact algebraic identities for the 3D cross product `cross3 u v`: orthogonality to both inputs,
     Lagrange's identity `‖u × v‖₂² = ‖u‖₂² ‖v‖₂² - (u ⬝ᵥ v)²`, column-determinant scalar triple
     product `det (cols3 u v w) = (u × v) ⬝ᵥ w`, and full `O(3)` pseudovector equivariance
     `(Q *ᵥ u) × (Q *ᵥ v) = Q.det • (Q *ᵥ (u × v))`.
   - `nonCollinear3_iff_cross3_ne_zero` and `nonCollinear3_E3_invariant`:
     Non-collinearity `NonCollinear3 a₀ a₁ a₂` (`0 < sqNorm3 (cross3 (a₁ - a₀) (a₂ - a₀))`) holds
     iff `cross3 (a₁ - a₀) (a₂ - a₀) ≠ 0`, and is identically invariant under full `E(3)` motions
     `(Q ∈ O(3), t ∈ ℝ³)`.
   - `darbouxFrame_mem_SO3`:
     For any non-collinear anchor triple `(a₀, a₁, a₂)`, the Gram–Schmidt frame
     `F = darbouxFrame a₀ a₁ a₂ = cols3 e₁ e₂ e₃` lies in `SO(3)`:
     `F ∈ O(3) ∧ Fᵀ * F = 1 ∧ F * Fᵀ = 1 ∧ F.det = 1`.
   - `darbouxFrame_SE3_equivariant` and `darbouxFrame_improper_O3_equivariant`:
     Under any rigid motion `(Q ∈ O(3), t ∈ ℝ³)` (holding unconditionally on the total definition
     `darbouxFrame`):
     - If `Q.det = 1` (`SO(3)`): `darbouxFrame (Q a + t) = Q * darbouxFrame a`;
     - If `Q.det = -1` (improper `O(3)`): `darbouxFrame (Q a + t) = Q * darbouxFrame a * diag(1, 1, -1)`.
   - `darbouxLocalCoords_SE3_invariant` and `darbouxLocalCoords_improper_O3_flip`:
     For local frame coordinates `darbouxLocalCoords a₀ a₁ a₂ x = Fᵀ *ᵥ (x - triCentroid a₀ a₁ a₂)`
     (holding unconditionally on the total definition):
     - Under proper rigid motions `Q ∈ O(3), Q.det = 1, t ∈ ℝ³`, all three local coordinates are
       identically invariant: `darbouxLocalCoords (Q a + t) (Q x + t) = darbouxLocalCoords a x`;
     - Under improper rigid motions `Q ∈ O(3), Q.det = -1, t ∈ ℝ³`, coordinates `0` and `1` are
       identically invariant while coordinate `2` reverses sign (`coord 2 ↦ -(coord 2)`).
   - `darbouxLocalCoords_anchors_coplanar_and_signedTetVol`:
     For any non-collinear triple `(a₀, a₁, a₂)`:
     (i) `darbouxE3 a₀ a₁ a₂ = unit3 (cross3 (a₁ - a₀) (a₂ - a₀))` (exact positive unit normal to
         the anchor triangle);
     (ii) all three anchors lie in the `coord 2 = 0` plane (`darbouxLocalCoords a₀ a₁ a₂ aᵢ 2 = 0`
          for `i = 0, 1, 2`), justifying the in-plane / out-of-plane coordinate decomposition;
     (iii) exact bridge to `MolecularFieldGeometry.signedTetVol`: for every `x ∈ ℝ³`,
          `signedTetVol ![a₀, a₁, a₂, x] = norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) * darbouxLocalCoords a₀ a₁ a₂ x 2`.
   - `darboux_chiral_enantiomer_separation_witness`:
     Concrete **labeled** 4-point chiral tetrahedron witness (`tet0 = (0, e₀, e₁, e₂)` from
     `MolecularFieldGeometry.lean`, where all 2-point radial functionals are blind to `tet0` vs
     `-tet0`) proving that `darbouxLocalCoords` evaluates to `(-1/3, -1/3, 1)` on `tet0` and
     `(-1/3, -1/3, -1)` on `-tet0` (and under EVERY improper rigid motion
     `Q ∈ O(3), Q.det = -1, t ∈ ℝ³`): coordinates `0, 1` remain identically `-1/3`, coordinate `2`
     strictly flips from `1` to `-1` (`1 ≠ -1`), and `sqDist3 = 4 > 0`.
   - `darboux_pair_alignment_SO3_symm`:
     For any two non-collinear triples `(a₀, a₁, a₂)` and `(b₀, b₁, b₂)`, the relative rotation
     `R_AB = F_A * F_Bᵀ` lies in `SO(3)`, satisfies `R_BA = R_ABᵀ`, and satisfies the exact
     alignment identity:
     `sqDist3 (darbouxLocalCoords a x) (darbouxLocalCoords b y) = sqDist3 (x - c_a) (R_AB *ᵥ (y - c_b))`
     (and symmetrically `= sqDist3 (R_BA *ᵥ (x - c_a)) (y - c_b)`).

2. **Theorem Family 2 — Finite Weighted Set-Convolution (Single-Part Haussler R-Convolution) PSD
   Theorem for Local 3D Molecular Fields, Chiral Kernel Witness, Cosine Normalization & Pure Schur
   Fusion (12 theorems):**
   - `haussler_rconv_posSemidef`:
     Finite weighted set-convolution (single-part Haussler R-convolution) PSD theorem: if
     `K_loc : α → α → ℝ` is finite-sample PSD on type `α` (`IsPSDKernel K_loc`), then for ANY cohort
     of `N` objects carrying finite weighted collections `(M i, f i, w i)` (arbitrary sizes `M i : ℕ`
     and arbitrary real weights `w i`), the double-sum convolution Gram matrix
     `K_conv(i, j) = ∑ a, ∑ b, w i a * w j b * K_loc (f i a) (f j b)` is `PosSemidef`.
   - `isPSDKernel_hadamard`, `isPSDKernel_eqIndicator`, and `isPSDKernel_gaussianRBF3`:
     Closure of `IsPSDKernel` under entrywise Hadamard/Schur product, finite-sample PSD of the
     discrete type-matching Kronecker delta kernel `δ(a, b)`, and finite-sample PSD of the 3D
     isotropic Gaussian RBF kernel `exp(-γ ‖x - y‖₂²)` for every inverse squared bandwidth `γ > 0`
     (derived directly from `gaussianFieldOverlap_gram_posSemidef` in `MolecularFieldGeometry.lean`).
   - `darbouxLocalFieldKernel_posSemidef` and `darbouxLocalFieldKernel_SE3_invariant`:
     For the typed, anchor-edge-RBF-weighted local 3D Gaussian field kernel
     `K_loc(C₁, C₂) = δ(type₁, type₂) * exp(-γ ‖edgeVec(C₁) - edgeVec(C₂)‖₂²) * gaussianFieldOverlap(localPos(C₁), ...; localPos(C₂), ...)`:
     every finite Gram matrix (with `γ > 0` and positive atom widths `0 < alpha`) is `PosSemidef`,
     and `K_loc` is invariant under **independent** `SE(3)` rigid motions `(Q₁, t₁)` and `(Q₂, t₂)`
     of its two anchored clouds.
   - `darbouxLocalFieldKernel_chiral_enantiomer_witness`:
     Concrete kernel-level chiral mirror-separation witness on the labeled 1-atom cloud anchored at
     `(tet0 0, tet0 1, tet0 2)` with atom at `tet0 3 = (0, 0, 1)`, `w = 1`, `α = 1`: for every
     `γ : ℝ`, self-kernel is strictly positive (`0 < K(C, C)`), every proper rigid motion
     `(Q ∈ O(3), Q.det = 1, t)` preserves `K(C, T(C)) = K(C, C)`, while EVERY improper rigid motion
     `(Q ∈ O(3), Q.det = -1, t)` gives exact kernel attenuation
     `K(C, T(C)) = exp(-2) * K(C, C) < K(C, C)` (strict mirror separation at the kernel level).
   - `darbouxFieldConvKernel_posSemidef`, `darbouxFieldConvKernel_SE3_invariant`, and
     `darbouxFieldConvKernel_nonneg_and_diag_pos`:
     On any finite cohort of `N` molecules carrying finite weighted collections of
     `DarbouxAnchoredCloud τ` local frames, the molecule-level Darboux field R-convolution kernel
     `darbouxFieldConvKernel` is:
     (i) `PosSemidef` (for `0 < γ`, strictly positive atom widths `0 < alpha`, and arbitrary signed
         weights);
     (ii) invariant under **independent per-molecule** `SE(3)` rigid motions `(Q i ∈ SO(3), t i ∈ ℝ³)`;
     (iii) entrywise nonnegative under `0 < alpha` and nonnegative frame/atom weights, with strictly
          positive diagonal `0 < K(i, i)` whenever molecule `i` has at least one positively weighted
          frame containing at least one positively weighted atom.
   - `normalized_psd_kernel_posSemidef`:
     Cosine/correlation normalization theorem: if `K : Matrix (Fin N) (Fin N) ℝ` is `PosSemidef` with
     strictly positive diagonal `∀ i, 0 < K i i`, then `normalizeKernel K i j = K i j / √(K i i * K j j)`
     is symmetric (`IsHermitian`), `PosSemidef`, has unit diagonal `= 1`, satisfies `-1 ≤ K_norm i j ≤ 1`
     everywhere, and satisfies `0 ≤ K_norm i j ≤ 1` whenever `∀ i j, 0 ≤ K i j`.
   - `r3d_v3_pure_schur_darboux_psd`:
     Pure `R3D v3` Schur-product fusion theorem: whenever `K₂` is `PosSemidef`, `0 < γ`, atom
     widths are strictly positive, and `darbouxFieldConvKernel` has strictly positive diagonal, the
     fused kernel `K₂ ⊙ normalizeKernel (darbouxFieldConvKernel γ M C w)` is `PosSemidef` (and
     preserves unit diagonal when `K₂` has unit diagonal, and preserves independent per-molecule
     `SE(3)` invariance).

3. **Theorem Family 3 — Boltzmann Multi-Conformer Ensemble PSD & Conformational Variance
   Inequality (8 theorems):**
   - `boltzmannWeights_simplex` and `boltzmannWeights_energy_shift_invariant`:
     For any nonempty finite conformer set (`0 < C`), real conformer energies `E : Fin C → ℝ`, and
     inverse temperature `β : ℝ`, the Gibbs–Boltzmann weights `exp(-β E_c) / ∑ exp(-β E_{c'})` are
     strictly positive, sum to `1`, and are identically invariant under uniform energy shifts
     `E_c ↦ E_c + Δ`.
   - `boltzmannEnsembleKernel_posSemidef` and `boltzmannEnsembleKernel_bounds`:
     For any `IsPSDKernel K` and any cohort of multi-conformer molecules with weights `w i c`, the
     ensemble kernel `K_ens(i, j) = ∑_c ∑_{c'} w_{i,c} w_{j,c'} K(X_{i,c}, X_{j,c'})` is
     `PosSemidef`; under probability-simplex weights (`w ≥ 0, ∑ w = 1`), any conformer-pair bounds
     `a ≤ K (X i c) (X j c') ≤ b` are preserved (`a ≤ K_ens(i, j) ≤ b`).
   - `boltzmannEnsemble_variance_identity` and `boltzmannEnsemble_jensen_norm_sq`:
     For arbitrary finite dimension `d : ℕ`, conformer feature vectors `v : Fin C → (Fin d → ℝ)`,
     and probability-simplex weights (`∀ c, 0 ≤ w c`, `∑ c, w c = 1`), proves the exact
     conformational variance decomposition (`P3D_3D_flex`):
       `(∑ c, w c * ‖v c‖₂²) - ‖v̄‖₂² = ∑ c, w c * ‖v c - v̄‖₂² ≥ 0`,
     with exact equality characterization BOTH as `= 0 ↔ ∀ c, 0 < w c → v c = v̄` AND as
     `= 0 ↔ ∀ c₁ c₂, 0 < w c₁ → 0 < w c₂ → v c₁ = v c₂`, together with the direct Jensen
     squared-norm inequality `‖v̄‖₂² ≤ ∑ c, w c * ‖v c‖₂²`.
   - `boltzmannEnsemble_rkhs_variance_nonneg`:
     General finite-sample PSD kernel conformational variance identity: for ANY `IsPSDKernel K` and
     probability-simplex weights `w`,
       `(∑ c, w c * K(X c, X c)) - (∑ c, ∑ c', w c * w c' * K(X c, X c'))
         = (1/2) ∑ c, ∑ c', w c * w c' * (K(X c, X c) - 2 K(X c, X c') + K(X c', X c')) ≥ 0`,
     hence `∑ c, ∑ c', w c * w c' * K(X c, X c') ≤ ∑ c, w c * K(X c, X c)`.
   - `boltzmannGibbsEnsemble_posSemidef_and_bounds`:
     End-to-end instantiation feeding `boltzmannWeights (E i) β` (for `∀ i, 0 < C i`) directly into
     `boltzmannEnsembleKernel` and `boltzmannEnsemble_rkhs_variance_nonneg`: certifies `PosSemidef`,
     energy-shift invariance, bound preservation, and nonnegativity of the Gibbs conformational
     kernel variance gap.

4. **Theorem Family 4 — Exact Kabsch / Procrustes `SO(3)` Trace Identity, Optimal Translation
   Centering & Left-Right `SE(3)` Alignment Invariance (6 theorems):**
   - `kabsch_weighted_sqDist_trace_identity`:
     For every `R ∈ O(3)` and arbitrary real weights `w : Fin N → ℝ`,
       `∑ i, w i * ‖x i - R *ᵥ y i‖₂² = ∑ i, w i * ‖x i‖₂² + ∑ i, w i * ‖y i‖₂² - 2 * trace (Rᵀ * H)`,
     where `H = kabschCrossCov w x y = ∑ i, w i * (x i) (y i)ᵀ`.
   - `kabsch_optimal_translation`:
     For nonzero total weight `∑ i, w i ≠ 0`, proves the exact parallel-axis decomposition
       `∑ i, w i * ‖x i - (R *ᵥ y i + t)‖₂²
         = ∑ i, w i * ‖(x i - x̄) - R *ᵥ (y i - ȳ)‖₂² + (∑ i, w i) * ‖t - (x̄ - R *ᵥ ȳ)‖₂²`,
     certifying that for `0 < ∑ i, w i`, `t* = x̄ - R *ᵥ ȳ` is the unique minimizing translation
     for every fixed `R`.
   - `kabsch_crossCov_equivariant`:
     For arbitrary `3 × 3` matrices `U, V`, `kabschCrossCov w (U *ᵥ x) (V *ᵥ y) = U * H * Vᵀ`.
   - `kabsch_so3_invariance_left_right`:
     For independent rotations `U, V ∈ SO(3)`, the conjugation map `R ↦ U * R * Vᵀ` preserves
     `SO(3)`, preserves `kabschWeightedSqDist` and `trace (Rᵀ * H)` pointwise, leaves the nonempty
     `SO(3)` alignment-error image set identically invariant, preserves its `sInf` (with explicit
     `BddBelow` certificate under `∀ i, 0 ≤ w i`), and yields an exact iff equivalence between
     `SO(3)`-lower-bound optimality of `R*` on `(x, y)` and of `U * R* * Vᵀ` on `(U *ᵥ x, V *ᵥ y)`.
   - `kabsch_se3_min_error_invariant`:
     Full independent left-right `SE(3)` invariance under `x_i ↦ U *ᵥ x_i + t_x`,
     `y_i ↦ V *ᵥ y_i + t_y` (`U, V ∈ SO(3)`): exact equality of `SE(3)` alignment-error sets,
     exact `SE(3)` minimizer equivalence for `(R*, t*)`, and under `∀ i, 0 ≤ w i`, explicit
     `Nonempty ∧ BddBelow` certification together with exact invariance of the infimum `sInf`.
   - `kabsch_darboux_alignment_upper_bound`:
     Direct bridge from Family 1 to Family 4: for nonnegative weights `∀ i, 0 ≤ w i` and any two
     non-collinear anchor triples `(a₀, a₁, a₂)` and `(b₀, b₁, b₂)`, the local-frame weighted
     discrepancy equals the exact `SE(3)` alignment error at `(R_AB = F_A * F_Bᵀ, t_AB = c_A - R_AB *ᵥ c_B)`
     and therefore upper-bounds the optimal `SE(3)` Kabsch infimum `sInf`.

HARD BOUNDARY (honest scope; do not round up):
- All theorems here are pure deterministic finite-dimensional real analysis, linear algebra, and
  Euclidean geometry (`root := .mathematics`, `imports := []`); no conformer generator, force-field
  energy function, empirical molecular dataset, or learned model is formalized.
- `darbouxFrame` is total in Lean; on collinear anchor triples (`cross3 (a₁ - a₀) (a₂ - a₀) = 0`),
  division by zero returns Lean's junk value `0`, so `SO(3)` membership (`darbouxFrame_mem_SO3`),
  anchor coplanarity & signed-volume bridge (`darbouxLocalCoords_anchors_coplanar_and_signedTetVol`),
  pair-alignment distance preservation (`darboux_pair_alignment_SO3_symm`), and the Kabsch upper
  bound (`kabsch_darboux_alignment_upper_bound`) explicitly require `NonCollinear3` on anchor
  triples. By contrast, `SE(3)` equivariance/invariance of `darbouxFrame`, `darbouxLocalCoords`,
  and `darbouxFieldConvKernel` (as well as PSD of `darbouxFieldConvKernel` for `0 < γ` and
  `0 < alpha`) holds unconditionally on the total definition; note, however, that degenerate
  collinear frames collapse `darbouxFrame` (or its second/third columns) to `0`, losing 3D
  geometric information and chiral mirror sensitivity in those degenerate frames.
- In `darboux_chiral_enantiomer_separation_witness` and
  `darbouxLocalFieldKernel_chiral_enantiomer_witness`, the anchor triple ordering `(a₀, a₁, a₂)` is
  fixed (labeled/ordered anchor triple). Unlabeled point-cloud triple enumeration and permutation
  invariance over arbitrary atom relabelings are NOT formalized here (`darbouxFieldConvKernel_SE3_invariant`
  applies to a caller-supplied collection of anchored frames).
- In Family 4, `kabsch_so3_invariance_left_right` and `kabsch_se3_min_error_invariant` prove exact
  invariance of the `SO(3)` / `SE(3)` alignment-error sets, their infimum `sInf` (with explicit
  `Nonempty` and `BddBelow` certificates under `∀ i, 0 ≤ w i`), and optimality equivalence for any
  candidate `(R*, t*)`; existence of an attaining minimizer (via compactness of `SO(3)` or SVD
  construction `U Σ Vᵀ` with `diag(1, 1, det(U Vᵀ))`) is NOT formalized here.
- `boltzmannEnsemble_rkhs_variance_nonneg` is a finite-sample PSD kernel quadratic-form inequality
  on `IsPSDKernel K`; no infinite-dimensional Hilbert space / RKHS object is constructed in Lean.
- Physical/chemical modeling correspondences (Boltzmann weights modeling canonical conformational
  populations; `P3D_3D_flex` measuring conformational flexibility; local 3D Gaussian fields modeling
  pharmacophore-anchored steric/electrostatic fields; `R3D v3` 2D ⊙ 3D fusion) are **documented,
  not formalized**.
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.MolecularFieldGeometry

namespace Foundation.Rung2

open Foundation.Meta Finset Matrix
open scoped BigOperators Matrix

/-! ## 0. Core 3D Vector & Canonical 3-Point Frame Primitives -/

section DarbouxPrimitives

/-- Euclidean 2-norm `‖v‖₂ = √(sqNorm3 v)` on `ℝ³ = Fin 3 → ℝ`. -/
noncomputable def norm3 (v : Fin 3 → ℝ) : ℝ :=
  Real.sqrt (sqNorm3 v)

/-- Unit normalization `v / ‖v‖₂ = (norm3 v)⁻¹ • v` on `ℝ³`. -/
noncomputable def unit3 (v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (norm3 v)⁻¹ • v

/-- Standard right-handed 3D cross product `u × v` on `ℝ³ = Fin 3 → ℝ`. -/
def cross3 (u v : Fin 3 → ℝ) : Fin 3 → ℝ :=
  ![u 1 * v 2 - u 2 * v 1, u 2 * v 0 - u 0 * v 2, u 0 * v 1 - u 1 * v 0]

/-- `3 × 3` real matrix whose columns are `c₀, c₁, c₂ : Fin 3 → ℝ`. -/
def cols3 (c₀ c₁ c₂ : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun r c => ![c₀, c₁, c₂] c r

/-- Non-collinearity predicate for an ordered triple `(a₀, a₁, a₂)` in `ℝ³`:
strictly positive squared norm of the triangle area vector `(a₁ - a₀) × (a₂ - a₀)`. -/
def NonCollinear3 (a₀ a₁ a₂ : Fin 3 → ℝ) : Prop :=
  0 < sqNorm3 (cross3 (a₁ - a₀) (a₂ - a₀))

/-- Centroid `(a₀ + a₁ + a₂) / 3` of an anchor triple in `ℝ³`. -/
noncomputable def triCentroid (a₀ a₁ a₂ : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (1 / 3 : ℝ) • (a₀ + a₁ + a₂)

/-- First canonical 3-point Gram–Schmidt frame axis `e₁ = unit3 (a₁ - a₀)`. -/
noncomputable def darbouxE1 (a₀ a₁ : Fin 3 → ℝ) : Fin 3 → ℝ :=
  unit3 (a₁ - a₀)

/-- Unnormalized Gram–Schmidt second vector `(a₂ - a₀) - ⟪a₂ - a₀, e₁⟫ e₁`. -/
noncomputable def darbouxV2 (a₀ a₁ a₂ : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (a₂ - a₀) - ((a₂ - a₀) ⬝ᵥ darbouxE1 a₀ a₁) • darbouxE1 a₀ a₁

/-- Second canonical 3-point Gram–Schmidt frame axis `e₂ = unit3 (darbouxV2 a₀ a₁ a₂)`. -/
noncomputable def darbouxE2 (a₀ a₁ a₂ : Fin 3 → ℝ) : Fin 3 → ℝ :=
  unit3 (darbouxV2 a₀ a₁ a₂)

/-- Third canonical 3-point Gram–Schmidt frame axis `e₃ = e₁ × e₂`. -/
noncomputable def darbouxE3 (a₀ a₁ a₂ : Fin 3 → ℝ) : Fin 3 → ℝ :=
  cross3 (darbouxE1 a₀ a₁) (darbouxE2 a₀ a₁ a₂)

/-- Canonical right-handed 3-point Gram–Schmidt (Darboux-style) frame
`F(a₀, a₁, a₂) = [e₁ | e₂ | e₃]`. -/
noncomputable def darbouxFrame (a₀ a₁ a₂ : Fin 3 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  cols3 (darbouxE1 a₀ a₁) (darbouxE2 a₀ a₁ a₂) (darbouxE3 a₀ a₁ a₂)

/-- Local coordinates of a point `x ∈ ℝ³` expressed in the canonical 3-point frame anchored at
`(a₀, a₁, a₂)`: `F(a₀, a₁, a₂)ᵀ *ᵥ (x - triCentroid a₀ a₁ a₂)`. -/
noncomputable def darbouxLocalCoords (a₀ a₁ a₂ x : Fin 3 → ℝ) : Fin 3 → ℝ :=
  (darbouxFrame a₀ a₁ a₂)ᵀ *ᵥ (x - triCentroid a₀ a₁ a₂)

private lemma sqNorm3_eq_zero_iff (v : Fin 3 → ℝ) : sqNorm3 v = 0 ↔ v = 0 := by
  constructor
  · intro h
    unfold sqNorm3 at h
    have h0 : ∀ k : Fin 3, (v k) ^ 2 = 0 := fun k =>
      (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg (v j))).mp h k (Finset.mem_univ k)
    funext k
    exact sq_eq_zero_iff.mp (h0 k)
  · rintro rfl
    simp [sqNorm3]

private lemma sqNorm3_pos_iff (v : Fin 3 → ℝ) : 0 < sqNorm3 v ↔ v ≠ 0 := by
  constructor
  · intro h h0
    rw [h0, (sqNorm3_eq_zero_iff 0).mpr rfl] at h
    exact lt_irrefl 0 h
  · intro hne
    exact lt_of_le_of_ne (sqNorm3_nonneg v) (fun h0 => hne ((sqNorm3_eq_zero_iff v).mp h0.symm))

private lemma sqNorm3_smul (c : ℝ) (v : Fin 3 → ℝ) : sqNorm3 (c • v) = c ^ 2 * sqNorm3 v := by
  simp only [sqNorm3, Pi.smul_apply, smul_eq_mul, mul_pow, ← Finset.mul_sum]

private lemma sq_norm3 (v : Fin 3 → ℝ) : (norm3 v) ^ 2 = sqNorm3 v :=
  Real.sq_sqrt (sqNorm3_nonneg v)

private lemma sqNorm3_unit3 {v : Fin 3 → ℝ} (hv : 0 < sqNorm3 v) : sqNorm3 (unit3 v) = 1 := by
  unfold unit3
  rw [sqNorm3_smul, inv_pow, sq_norm3, inv_mul_cancel₀ hv.ne']

private lemma dotProduct_unit3_self {v : Fin 3 → ℝ} (hv : 0 < sqNorm3 v) :
    unit3 v ⬝ᵥ unit3 v = 1 := by
  rw [← sqNorm3_eq_dotProduct, sqNorm3_unit3 hv]

private lemma orth_mul_transpose {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) : Q * Qᵀ = 1 :=
  (Matrix.mem_orthogonalGroup_iff (Fin 3) ℝ).mp hQ

private lemma orth_transpose_mul {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) : Qᵀ * Q = 1 :=
  (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mp hQ

private lemma dotProduct_orth_mulVec {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (u v : Fin 3 → ℝ) :
    (Q *ᵥ u) ⬝ᵥ (Q *ᵥ v) = u ⬝ᵥ v := by
  rw [Matrix.dotProduct_mulVec, ← Matrix.vecMul_transpose, Matrix.vecMul_vecMul,
    orth_transpose_mul hQ, Matrix.vecMul_one]

private lemma norm3_orth_invariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (v : Fin 3 → ℝ) :
    norm3 (Q *ᵥ v) = norm3 v := by
  unfold norm3
  rw [sqNorm3_orth_invariant hQ]

private lemma unit3_orth_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (v : Fin 3 → ℝ) :
    unit3 (Q *ᵥ v) = Q *ᵥ unit3 v := by
  unfold unit3
  rw [norm3_orth_invariant hQ, Matrix.mulVec_smul]

private lemma cols3_mulVec_left (Q : Matrix (Fin 3) (Fin 3) ℝ) (u v w : Fin 3 → ℝ) :
    cols3 (Q *ᵥ u) (Q *ᵥ v) (Q *ᵥ w) = Q * cols3 u v w := by
  ext r c
  fin_cases c <;> simp [cols3, Matrix.mul_apply, Matrix.mulVec, dotProduct]

private lemma cols3_transpose_mul_cols3 (u₀ u₁ u₂ v₀ v₁ v₂ : Fin 3 → ℝ) :
    (cols3 u₀ u₁ u₂)ᵀ * cols3 v₀ v₁ v₂ =
      Matrix.of fun i j => ![u₀, u₁, u₂] i ⬝ᵥ ![v₀, v₁, v₂] j := by
  ext i j
  simp only [Matrix.mul_apply, Matrix.transpose_apply, cols3, Matrix.of_apply, dotProduct]

private lemma cols3_transpose_mulVec (e₀ e₁ e₂ w : Fin 3 → ℝ) :
    (cols3 e₀ e₁ e₂)ᵀ *ᵥ w = ![e₀ ⬝ᵥ w, e₁ ⬝ᵥ w, e₂ ⬝ᵥ w] := by
  funext k
  fin_cases k <;> simp [cols3, Matrix.mulVec, dotProduct, Matrix.transpose_apply]

private lemma triCentroid_affine (Q : Matrix (Fin 3) (Fin 3) ℝ) (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    triCentroid (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q *ᵥ triCentroid a₀ a₁ a₂ + t := by
  funext k
  simp only [triCentroid, Pi.smul_apply, smul_eq_mul, Pi.add_apply, Matrix.mulVec, dotProduct,
    Fin.sum_univ_three]
  ring

private lemma cross3_self (u : Fin 3 → ℝ) : cross3 u u = 0 := by
  funext k
  fin_cases k <;> simp [cross3] <;> ring

private lemma cross3_smul_left (c : ℝ) (u v : Fin 3 → ℝ) :
    cross3 (c • u) v = c • cross3 u v := by
  funext k
  fin_cases k <;> simp [cross3] <;> ring

private lemma cross3_smul_right (c : ℝ) (u v : Fin 3 → ℝ) :
    cross3 u (c • v) = c • cross3 u v := by
  funext k
  fin_cases k <;> simp [cross3] <;> ring

private lemma cross3_sub_right (u v w : Fin 3 → ℝ) :
    cross3 u (v - w) = cross3 u v - cross3 u w := by
  funext k
  fin_cases k <;> simp [cross3] <;> ring

end DarbouxPrimitives

/-! ## 1. Theorem Family 1 — Canonical 3-Point Gram–Schmidt (Darboux-Style) Frame `F ∈ SO(3)`,
Local-Coordinate `SE(3)` Invariance, Chiral Parity Flip, Signed-Volume Bridge & Pair Alignment -/

section TheoremFamily1

/-- **Theorem 1a — Left Orthogonality of 3D Cross Product (`u ⬝ᵥ (u × v) = 0`).** -/
theorem cross3_orth_left (u v : Fin 3 → ℝ) :
    u ⬝ᵥ cross3 u v = 0 := by
  simp [dotProduct, cross3, Fin.sum_univ_three]
  ring

/-- **Theorem 1b — Right Orthogonality of 3D Cross Product (`v ⬝ᵥ (u × v) = 0`).** -/
theorem cross3_orth_right (u v : Fin 3 → ℝ) :
    v ⬝ᵥ cross3 u v = 0 := by
  simp [dotProduct, cross3, Fin.sum_univ_three]
  ring

/-- **Theorem 1c — Lagrange's 3D Cross-Product Squared-Norm Identity.**
`‖u × v‖₂² = ‖u‖₂² * ‖v‖₂² - (u ⬝ᵥ v)²`. -/
theorem sqNorm3_cross3 (u v : Fin 3 → ℝ) :
    sqNorm3 (cross3 u v) = sqNorm3 u * sqNorm3 v - (u ⬝ᵥ v) ^ 2 := by
  simp [sqNorm3, dotProduct, cross3, Fin.sum_univ_three]
  ring

/-- **Theorem 1d — Column-Determinant Scalar Triple Product (`det [u | v | w] = (u × v) ⬝ᵥ w`).** -/
theorem det_eq_dot_cross3 (u v w : Fin 3 → ℝ) :
    (cols3 u v w).det = cross3 u v ⬝ᵥ w := by
  rw [Matrix.det_fin_three]
  simp [cols3, dotProduct, cross3, Fin.sum_univ_three]
  ring

/-- **Theorem 1e — Full `O(3)` Pseudovector Equivariance of the 3D Cross Product.**
For every orthogonal matrix `Q ∈ O(3)` (both proper `det Q = 1` and improper `det Q = -1`)
and all `u, v ∈ ℝ³`, `(Q *ᵥ u) × (Q *ᵥ v) = Q.det • (Q *ᵥ (u × v))`. -/
theorem cross3_mulVec_orth {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (u v : Fin 3 → ℝ) :
    cross3 (Q *ᵥ u) (Q *ᵥ v) = Q.det • (Q *ᵥ cross3 u v) := by
  have hdot : ∀ z : Fin 3 → ℝ,
      cross3 (Q *ᵥ u) (Q *ᵥ v) ⬝ᵥ z = (Q.det • (Q *ᵥ cross3 u v)) ⬝ᵥ z := by
    intro z
    let w : Fin 3 → ℝ := Qᵀ *ᵥ z
    have hQw : Q *ᵥ w = z := by
      simp only [w, Matrix.mulVec_mulVec, orth_mul_transpose hQ, Matrix.one_mulVec]
    calc
      cross3 (Q *ᵥ u) (Q *ᵥ v) ⬝ᵥ z
          = cross3 (Q *ᵥ u) (Q *ᵥ v) ⬝ᵥ (Q *ᵥ w) := by rw [hQw]
      _ = (cols3 (Q *ᵥ u) (Q *ᵥ v) (Q *ᵥ w)).det := (det_eq_dot_cross3 _ _ _).symm
      _ = (Q * cols3 u v w).det := by rw [cols3_mulVec_left]
      _ = Q.det * (cols3 u v w).det := Matrix.det_mul Q _
      _ = Q.det * (cross3 u v ⬝ᵥ w) := by rw [det_eq_dot_cross3]
      _ = Q.det * ((Q *ᵥ cross3 u v) ⬝ᵥ (Q *ᵥ w)) := by rw [dotProduct_orth_mulVec hQ]
      _ = Q.det * ((Q *ᵥ cross3 u v) ⬝ᵥ z) := by rw [hQw]
      _ = (Q.det • (Q *ᵥ cross3 u v)) ⬝ᵥ z := by rw [smul_dotProduct, smul_eq_mul]
  funext k
  have hk := hdot (Pi.single k 1)
  simpa [dotProduct_single] using hk

/-- **Theorem 1f — Non-Collinearity Equivalence (`NonCollinear3 a₀ a₁ a₂ ↔ (a₁ - a₀) × (a₂ - a₀) ≠ 0`).** -/
theorem nonCollinear3_iff_cross3_ne_zero (a₀ a₁ a₂ : Fin 3 → ℝ) :
    NonCollinear3 a₀ a₁ a₂ ↔ cross3 (a₁ - a₀) (a₂ - a₀) ≠ 0 :=
  sqNorm3_pos_iff _

/-- **Theorem 1g — Full `E(3)` Invariance of Anchor Non-Collinearity.**
For every `Q ∈ O(3)` and `t ∈ ℝ³`, `(Q *ᵥ a₀ + t, Q *ᵥ a₁ + t, Q *ᵥ a₂ + t)` is non-collinear
if and only if `(a₀, a₁, a₂)` is non-collinear. -/
theorem nonCollinear3_E3_invariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    NonCollinear3 (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) ↔ NonCollinear3 a₀ a₁ a₂ := by
  unfold NonCollinear3
  have hsub1 : (Q *ᵥ a₁ + t) - (Q *ᵥ a₀ + t) = Q *ᵥ (a₁ - a₀) := by
    rw [add_sub_add_right_eq_sub, ← Matrix.mulVec_sub]
  have hsub2 : (Q *ᵥ a₂ + t) - (Q *ᵥ a₀ + t) = Q *ᵥ (a₂ - a₀) := by
    rw [add_sub_add_right_eq_sub, ← Matrix.mulVec_sub]
  have hdet_sq : Q.det ^ 2 = 1 := by
    rcases orth_det_eq_one_or_neg_one hQ with h | h <;> rw [h] <;> norm_num
  rw [hsub1, hsub2, cross3_mulVec_orth hQ, sqNorm3_smul, hdet_sq, one_mul,
    sqNorm3_orth_invariant hQ]

private lemma sqNorm3_first_edge_pos {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    0 < sqNorm3 (a₁ - a₀) := by
  unfold NonCollinear3 at hnc
  rw [sqNorm3_cross3] at hnc
  have h1 : 0 ≤ sqNorm3 (a₁ - a₀) := sqNorm3_nonneg _
  have h2 : 0 ≤ sqNorm3 (a₂ - a₀) := sqNorm3_nonneg _
  have hsq : 0 ≤ ((a₁ - a₀) ⬝ᵥ (a₂ - a₀)) ^ 2 := sq_nonneg _
  by_contra hle
  have h0 : sqNorm3 (a₁ - a₀) = 0 := le_antisymm (not_lt.mp hle) h1
  rw [h0, zero_mul] at hnc
  linarith

private lemma darbouxV2_orth_darbouxE1 {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    darbouxV2 a₀ a₁ a₂ ⬝ᵥ darbouxE1 a₀ a₁ = 0 := by
  have he1 : darbouxE1 a₀ a₁ ⬝ᵥ darbouxE1 a₀ a₁ = 1 :=
    dotProduct_unit3_self (sqNorm3_first_edge_pos hnc)
  unfold darbouxV2
  rw [sub_dotProduct, smul_dotProduct, he1, smul_eq_mul, mul_one, sub_self]

private lemma sqNorm3_sub_proj (u e : Fin 3 → ℝ) (he : e ⬝ᵥ e = 1) :
    sqNorm3 (u - (u ⬝ᵥ e) • e) = sqNorm3 u - (u ⬝ᵥ e) ^ 2 := by
  rw [sqNorm3_eq_dotProduct, sub_dotProduct, dotProduct_sub, dotProduct_sub,
    smul_dotProduct, dotProduct_smul, smul_dotProduct, dotProduct_smul, he,
    ← sqNorm3_eq_dotProduct, dotProduct_comm e u]
  simp only [smul_eq_mul]
  ring

private lemma sqNorm3_darbouxV2_eq {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    sqNorm3 (darbouxV2 a₀ a₁ a₂) =
      sqNorm3 (cross3 (a₁ - a₀) (a₂ - a₀)) / sqNorm3 (a₁ - a₀) := by
  have hu1 : 0 < sqNorm3 (a₁ - a₀) := sqNorm3_first_edge_pos hnc
  have he1 : darbouxE1 a₀ a₁ ⬝ᵥ darbouxE1 a₀ a₁ = 1 := dotProduct_unit3_self hu1
  have hdot_e1 :
      ((a₂ - a₀) ⬝ᵥ darbouxE1 a₀ a₁) ^ 2 =
        ((a₁ - a₀) ⬝ᵥ (a₂ - a₀)) ^ 2 / sqNorm3 (a₁ - a₀) := by
    unfold darbouxE1 unit3
    rw [dotProduct_smul, smul_eq_mul, mul_pow, inv_pow, sq_norm3,
      dotProduct_comm (a₂ - a₀) (a₁ - a₀), div_eq_inv_mul]
  rw [darbouxV2, sqNorm3_sub_proj _ _ he1, hdot_e1, sqNorm3_cross3]
  field_simp [hu1.ne']

private lemma sqNorm3_darbouxV2_pos {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    0 < sqNorm3 (darbouxV2 a₀ a₁ a₂) := by
  rw [sqNorm3_darbouxV2_eq hnc]
  exact div_pos hnc (sqNorm3_first_edge_pos hnc)

/-- **Theorem 1h — Canonical 3-Point Gram–Schmidt Frame Lies in `SO(3)`.**
For any non-collinear triple `(a₀, a₁, a₂)` in `ℝ³`, the frame `F = darbouxFrame a₀ a₁ a₂` is a
proper orthogonal matrix:
`F ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ Fᵀ * F = 1 ∧ F * Fᵀ = 1 ∧ F.det = 1`. -/
theorem darbouxFrame_mem_SO3 {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    darbouxFrame a₀ a₁ a₂ ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧
    (darbouxFrame a₀ a₁ a₂)ᵀ * darbouxFrame a₀ a₁ a₂ = 1 ∧
    darbouxFrame a₀ a₁ a₂ * (darbouxFrame a₀ a₁ a₂)ᵀ = 1 ∧
    (darbouxFrame a₀ a₁ a₂).det = 1 := by
  have hu1 : 0 < sqNorm3 (a₁ - a₀) := sqNorm3_first_edge_pos hnc
  have hv2 : 0 < sqNorm3 (darbouxV2 a₀ a₁ a₂) := sqNorm3_darbouxV2_pos hnc
  have he11 : darbouxE1 a₀ a₁ ⬝ᵥ darbouxE1 a₀ a₁ = 1 := dotProduct_unit3_self hu1
  have he22 : darbouxE2 a₀ a₁ a₂ ⬝ᵥ darbouxE2 a₀ a₁ a₂ = 1 := dotProduct_unit3_self hv2
  have he12 : darbouxE1 a₀ a₁ ⬝ᵥ darbouxE2 a₀ a₁ a₂ = 0 := by
    unfold darbouxE2 unit3
    rw [dotProduct_smul, dotProduct_comm, darbouxV2_orth_darbouxE1 hnc, smul_zero]
  have he21 : darbouxE2 a₀ a₁ a₂ ⬝ᵥ darbouxE1 a₀ a₁ = 0 := by
    rw [dotProduct_comm, he12]
  have he13 : darbouxE1 a₀ a₁ ⬝ᵥ darbouxE3 a₀ a₁ a₂ = 0 :=
    cross3_orth_left _ _
  have he31 : darbouxE3 a₀ a₁ a₂ ⬝ᵥ darbouxE1 a₀ a₁ = 0 := by
    rw [dotProduct_comm, he13]
  have he23 : darbouxE2 a₀ a₁ a₂ ⬝ᵥ darbouxE3 a₀ a₁ a₂ = 0 :=
    cross3_orth_right _ _
  have he32 : darbouxE3 a₀ a₁ a₂ ⬝ᵥ darbouxE2 a₀ a₁ a₂ = 0 := by
    rw [dotProduct_comm, he23]
  have he33 : darbouxE3 a₀ a₁ a₂ ⬝ᵥ darbouxE3 a₀ a₁ a₂ = 1 := by
    rw [← sqNorm3_eq_dotProduct]
    unfold darbouxE3
    rw [sqNorm3_cross3, sqNorm3_eq_dotProduct, sqNorm3_eq_dotProduct, he11, he22, he12]
    norm_num
  have hFtF : (darbouxFrame a₀ a₁ a₂)ᵀ * darbouxFrame a₀ a₁ a₂ = 1 := by
    unfold darbouxFrame
    rw [cols3_transpose_mul_cols3]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [he11, he12, he13, he21, he22, he23, he31, he32, he33]
  have hmem : darbouxFrame a₀ a₁ a₂ ∈ Matrix.orthogonalGroup (Fin 3) ℝ :=
    (Matrix.mem_orthogonalGroup_iff' (Fin 3) ℝ).mpr hFtF
  have hFFt : darbouxFrame a₀ a₁ a₂ * (darbouxFrame a₀ a₁ a₂)ᵀ = 1 :=
    orth_mul_transpose hmem
  have hdet : (darbouxFrame a₀ a₁ a₂).det = 1 := by
    unfold darbouxFrame
    rw [det_eq_dot_cross3]
    exact he33
  exact ⟨hmem, hFtF, hFFt, hdet⟩

private lemma darbouxE1_O3_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (t a₀ a₁ : Fin 3 → ℝ) :
    darbouxE1 (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) = Q *ᵥ darbouxE1 a₀ a₁ := by
  unfold darbouxE1
  have hsub : (Q *ᵥ a₁ + t) - (Q *ᵥ a₀ + t) = Q *ᵥ (a₁ - a₀) := by
    rw [add_sub_add_right_eq_sub, ← Matrix.mulVec_sub]
  rw [hsub, unit3_orth_equivariant hQ]

private lemma darbouxE2_O3_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    darbouxE2 (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q *ᵥ darbouxE2 a₀ a₁ a₂ := by
  unfold darbouxE2 darbouxV2
  have hsub : (Q *ᵥ a₂ + t) - (Q *ᵥ a₀ + t) = Q *ᵥ (a₂ - a₀) := by
    rw [add_sub_add_right_eq_sub, ← Matrix.mulVec_sub]
  rw [hsub, darbouxE1_O3_equivariant hQ t a₀ a₁, dotProduct_orth_mulVec hQ,
    ← Matrix.mulVec_smul, ← Matrix.mulVec_sub, unit3_orth_equivariant hQ]

private lemma darbouxE3_O3_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    darbouxE3 (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q.det • (Q *ᵥ darbouxE3 a₀ a₁ a₂) := by
  unfold darbouxE3
  rw [darbouxE1_O3_equivariant hQ t a₀ a₁, darbouxE2_O3_equivariant hQ t a₀ a₁ a₂,
    cross3_mulVec_orth hQ]

/-- **Theorem 1i — Exact `SE(3)` Equivariance of the Canonical 3-Point Frame.**
For every proper rotation `Q ∈ O(3)` with `Q.det = 1` and translation `t ∈ ℝ³`,
`darbouxFrame (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q * darbouxFrame a₀ a₁ a₂`. -/
theorem darbouxFrame_SE3_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet : Q.det = 1)
    (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    darbouxFrame (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q * darbouxFrame a₀ a₁ a₂ := by
  unfold darbouxFrame
  rw [darbouxE1_O3_equivariant hQ t a₀ a₁, darbouxE2_O3_equivariant hQ t a₀ a₁ a₂,
    darbouxE3_O3_equivariant hQ t a₀ a₁ a₂, hdet, one_smul, cols3_mulVec_left]

/-- **Theorem 1j — Exact Improper-`O(3)` Chiral Frame Parity Flip.**
For every improper orthogonal transformation `Q ∈ O(3)` with `Q.det = -1` and translation `t ∈ ℝ³`,
the third frame axis flips sign:
`darbouxFrame (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) = Q * darbouxFrame a₀ a₁ a₂ * Matrix.diagonal ![1, 1, -1]`. -/
theorem darbouxFrame_improper_O3_equivariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet : Q.det = -1)
    (t a₀ a₁ a₂ : Fin 3 → ℝ) :
    darbouxFrame (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) =
      Q * darbouxFrame a₀ a₁ a₂ * Matrix.diagonal ![1, 1, -1] := by
  unfold darbouxFrame
  rw [darbouxE1_O3_equivariant hQ t a₀ a₁, darbouxE2_O3_equivariant hQ t a₀ a₁ a₂,
    darbouxE3_O3_equivariant hQ t a₀ a₁ a₂, hdet, neg_one_smul, ← Matrix.mulVec_neg,
    cols3_mulVec_left, Matrix.mul_assoc]
  congr 1
  ext r c
  fin_cases c <;> simp [cols3, Matrix.mul_diagonal]

/-- **Theorem 1k — Exact `SE(3)` Invariance of Local Frame Coordinates.**
For every proper rigid motion `(Q ∈ O(3), Q.det = 1, t ∈ ℝ³)` and any point `x ∈ ℝ³`,
`darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) = darbouxLocalCoords a₀ a₁ a₂ x`. -/
theorem darbouxLocalCoords_SE3_invariant {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet : Q.det = 1)
    (t a₀ a₁ a₂ x : Fin 3 → ℝ) :
    darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) =
      darbouxLocalCoords a₀ a₁ a₂ x := by
  unfold darbouxLocalCoords
  rw [darbouxFrame_SE3_equivariant hQ hdet t a₀ a₁ a₂, triCentroid_affine Q t a₀ a₁ a₂,
    add_sub_add_right_eq_sub, ← Matrix.mulVec_sub, Matrix.transpose_mul,
    Matrix.mulVec_mulVec, Matrix.mul_assoc, orth_transpose_mul hQ, Matrix.mul_one]

/-- **Theorem 1l — Exact Chiral Parity Flip of Local Frame Coordinates Under Improper `O(3)`.**
For every improper rigid motion `(Q ∈ O(3), Q.det = -1, t ∈ ℝ³)`:
- local coordinates `0` and `1` are identically invariant;
- local coordinate `2` reverses sign (`coord 2 ↦ -(coord 2)`). -/
theorem darbouxLocalCoords_improper_O3_flip {Q : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet : Q.det = -1)
    (t a₀ a₁ a₂ x : Fin 3 → ℝ) :
    darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) 0 =
      darbouxLocalCoords a₀ a₁ a₂ x 0 ∧
    darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) 1 =
      darbouxLocalCoords a₀ a₁ a₂ x 1 ∧
    darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) 2 =
      -(darbouxLocalCoords a₀ a₁ a₂ x 2) := by
  have hvec :
      darbouxLocalCoords (Q *ᵥ a₀ + t) (Q *ᵥ a₁ + t) (Q *ᵥ a₂ + t) (Q *ᵥ x + t) =
        Matrix.diagonal ![(1 : ℝ), 1, -1] *ᵥ darbouxLocalCoords a₀ a₁ a₂ x := by
    unfold darbouxLocalCoords
    rw [darbouxFrame_improper_O3_equivariant hQ hdet t a₀ a₁ a₂, triCentroid_affine Q t a₀ a₁ a₂,
      add_sub_add_right_eq_sub, ← Matrix.mulVec_sub, Matrix.transpose_mul, Matrix.transpose_mul,
      Matrix.diagonal_transpose, Matrix.mulVec_mulVec, Matrix.mulVec_mulVec]
    have hassoc :
        (darbouxFrame a₀ a₁ a₂)ᵀ * Qᵀ * Q = (darbouxFrame a₀ a₁ a₂)ᵀ := by
      rw [Matrix.mul_assoc, orth_transpose_mul hQ, Matrix.mul_one]
    rw [Matrix.mul_assoc, hassoc, ← Matrix.mulVec_mulVec]
  refine ⟨?_, ?_, ?_⟩
  · rw [hvec]; simp [Matrix.mulVec_diagonal]
  · rw [hvec]; simp [Matrix.mulVec_diagonal]
  · rw [hvec]; simp [Matrix.mulVec_diagonal]

/-- **Theorem 1m-0 — Anchor Coplanarity, Positive Triangle Normal & Exact `signedTetVol` Bridge.**
For any non-collinear anchor triple `(a₀, a₁, a₂)`:
1. The third axis equals the exact unit positive triangle normal:
   `darbouxE3 a₀ a₁ a₂ = unit3 (cross3 (a₁ - a₀) (a₂ - a₀))`;
2. All three anchor points lie in the `coord 2 = 0` plane (`darbouxLocalCoords a₀ a₁ a₂ aᵢ 2 = 0`
   for `i = 0, 1, 2`);
3. For every `x ∈ ℝ³`, the out-of-plane coordinate `darbouxLocalCoords a₀ a₁ a₂ x 2` is related to
   `MolecularFieldGeometry.signedTetVol` by the exact identity:
   `signedTetVol ![a₀, a₁, a₂, x] = norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) * darbouxLocalCoords a₀ a₁ a₂ x 2`. -/
theorem darbouxLocalCoords_anchors_coplanar_and_signedTetVol
    {a₀ a₁ a₂ : Fin 3 → ℝ} (hnc : NonCollinear3 a₀ a₁ a₂) :
    darbouxE3 a₀ a₁ a₂ = unit3 (cross3 (a₁ - a₀) (a₂ - a₀)) ∧
    darbouxLocalCoords a₀ a₁ a₂ a₀ 2 = 0 ∧
    darbouxLocalCoords a₀ a₁ a₂ a₁ 2 = 0 ∧
    darbouxLocalCoords a₀ a₁ a₂ a₂ 2 = 0 ∧
    (∀ x : Fin 3 → ℝ,
      signedTetVol ![a₀, a₁, a₂, x] =
        norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) * darbouxLocalCoords a₀ a₁ a₂ x 2) := by
  have hu1 : 0 < sqNorm3 (a₁ - a₀) := sqNorm3_first_edge_pos hnc
  have hv2 : 0 < sqNorm3 (darbouxV2 a₀ a₁ a₂) := sqNorm3_darbouxV2_pos hnc
  have hnorm_prod :
      norm3 (a₁ - a₀) * norm3 (darbouxV2 a₀ a₁ a₂) = norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) := by
    have h1 : 0 ≤ norm3 (a₁ - a₀) * norm3 (darbouxV2 a₀ a₁ a₂) :=
      mul_nonneg (Real.sqrt_nonneg _) (Real.sqrt_nonneg _)
    have h2 : 0 ≤ norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) := Real.sqrt_nonneg _
    refine (sq_eq_sq₀ h1 h2).mp ?_
    rw [mul_pow, sq_norm3, sq_norm3, sq_norm3, sqNorm3_darbouxV2_eq hnc,
      mul_div_cancel₀ _ hu1.ne']
  have hcross_e1_v2 :
      cross3 (darbouxE1 a₀ a₁) (darbouxV2 a₀ a₁ a₂) =
        (norm3 (a₁ - a₀))⁻¹ • cross3 (a₁ - a₀) (a₂ - a₀) := by
    unfold darbouxV2 darbouxE1 unit3
    rw [cross3_sub_right, cross3_smul_right, cross3_smul_left, cross3_smul_left,
      cross3_smul_right, cross3_self, smul_zero, smul_zero, smul_zero, sub_zero]
  have he3_eq : darbouxE3 a₀ a₁ a₂ = unit3 (cross3 (a₁ - a₀) (a₂ - a₀)) := by
    unfold darbouxE3 darbouxE2 unit3
    rw [cross3_smul_right, hcross_e1_v2, smul_smul, ← mul_inv, mul_comm, hnorm_prod]
  have hcoord2 : ∀ x : Fin 3 → ℝ,
      darbouxLocalCoords a₀ a₁ a₂ x 2 =
        unit3 (cross3 (a₁ - a₀) (a₂ - a₀)) ⬝ᵥ (x - triCentroid a₀ a₁ a₂) := by
    intro x
    unfold darbouxLocalCoords darbouxFrame
    rw [cols3_transpose_mulVec, he3_eq]
    rfl
  have horth1 : cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (a₁ - a₀) = 0 := by
    rw [dotProduct_comm]; exact cross3_orth_left _ _
  have horth2 : cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (a₂ - a₀) = 0 := by
    rw [dotProduct_comm]; exact cross3_orth_right _ _
  have hcent_orth :
      cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (triCentroid a₀ a₁ a₂ - a₀) = 0 := by
    have hdiff : triCentroid a₀ a₁ a₂ - a₀ = (1 / 3 : ℝ) • (a₁ - a₀) + (1 / 3 : ℝ) • (a₂ - a₀) := by
      funext k
      simp only [triCentroid, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul]
      ring
    rw [hdiff, dotProduct_add, dotProduct_smul, dotProduct_smul, horth1, horth2,
      smul_zero, add_zero]
  have hdot_shift : ∀ x : Fin 3 → ℝ,
      cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (x - triCentroid a₀ a₁ a₂) =
        cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (x - a₀) := by
    intro x
    have hsplit : x - triCentroid a₀ a₁ a₂ = (x - a₀) - (triCentroid a₀ a₁ a₂ - a₀) := by
      funext k; simp only [Pi.sub_apply]; ring
    rw [hsplit, dotProduct_sub, hcent_orth, sub_zero]
  have hbridge : ∀ x : Fin 3 → ℝ,
      signedTetVol ![a₀, a₁, a₂, x] =
        norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) * darbouxLocalCoords a₀ a₁ a₂ x 2 := by
    intro x
    have hvol : signedTetVol ![a₀, a₁, a₂, x] = cross3 (a₁ - a₀) (a₂ - a₀) ⬝ᵥ (x - a₀) := by
      unfold signedTetVol
      have hmat :
          (Matrix.of fun r c : Fin 3 => (![a₀, a₁, a₂, x] : Fin 4 → (Fin 3 → ℝ)) c.succ r -
              (![a₀, a₁, a₂, x] : Fin 4 → (Fin 3 → ℝ)) 0 r) =
            cols3 (a₁ - a₀) (a₂ - a₀) (x - a₀) := by
        ext r c
        fin_cases c <;> simp [cols3]
      rw [hmat, det_eq_dot_cross3]
    have hnpos : 0 < norm3 (cross3 (a₁ - a₀) (a₂ - a₀)) := Real.sqrt_pos.mpr hnc
    rw [hvol, hcoord2 x, unit3, smul_dotProduct, smul_eq_mul, hdot_shift x, ← mul_assoc,
      mul_inv_cancel₀ hnpos.ne', one_mul]
  have hcopl0 : darbouxLocalCoords a₀ a₁ a₂ a₀ 2 = 0 := by
    rw [hcoord2, unit3, smul_dotProduct, hdot_shift, sub_self, dotProduct_zero, smul_zero]
  have hcopl1 : darbouxLocalCoords a₀ a₁ a₂ a₁ 2 = 0 := by
    rw [hcoord2, unit3, smul_dotProduct, hdot_shift, horth1, smul_zero]
  have hcopl2 : darbouxLocalCoords a₀ a₁ a₂ a₂ 2 = 0 := by
    rw [hcoord2, unit3, smul_dotProduct, hdot_shift, horth2, smul_zero]
  exact ⟨he3_eq, hcopl0, hcopl1, hcopl2, hbridge⟩

/-- **Theorem 1m — Concrete Labeled 4-Point Chiral Tetrahedron Enantiomer Separation Witness.**
On the labeled right-corner chiral tetrahedron `tet0 = (0, e₀, e₁, e₂)` from
`MolecularFieldGeometry.lean` (where all 2-point radial functionals are blind to `tet0` vs `-tet0`):
1. The anchor triple `(tet0 0, tet0 1, tet0 2)` is non-collinear;
2. The fourth vertex `tet0 3` has canonical local coordinates `(-1/3, -1/3, 1)` (nonzero
   out-of-plane coordinate `1`);
3. On the mirror enantiomer `-tet0`, coordinates `0, 1` remain identically `-1/3`, coordinate `2`
   flips strictly to `-1 ≠ 1`, and `sqDist3` between the local coordinate vectors equals `4 > 0`;
4. More generally, under EVERY improper rigid motion `(Q ∈ O(3), Q.det = -1, t ∈ ℝ³)`, coordinates
   `0, 1` match identically while coordinate `2` flips strictly to `-1 ≠ 1`. -/
theorem darboux_chiral_enantiomer_separation_witness :
    NonCollinear3 (tet0 0) (tet0 1) (tet0 2) ∧
    darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) = ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), 1] ∧
    darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3) = ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), -1] ∧
    darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3) 2 ≠
      darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 2 ∧
    sqDist3 (darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3))
      (darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3)) = 4 ∧
    (∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ → Q.det = -1 →
      darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 0 =
        darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 0 ∧
      darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 1 =
        darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 1 ∧
      darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 2 =
        -1) := by
  have hnc : NonCollinear3 (tet0 0) (tet0 1) (tet0 2) := by
    unfold NonCollinear3
    simp [tet0, cross3, sqNorm3, Fin.sum_univ_three]
  have he1 : darbouxE1 (tet0 0) (tet0 1) = ![1, 0, 0] := by
    funext k
    fin_cases k <;> simp [darbouxE1, unit3, norm3, sqNorm3, tet0, Fin.sum_univ_three]
  have hv2 : darbouxV2 (tet0 0) (tet0 1) (tet0 2) = ![0, 1, 0] := by
    unfold darbouxV2
    rw [he1]
    funext k
    fin_cases k <;> simp [dotProduct, tet0, Fin.sum_univ_three]
  have he2 : darbouxE2 (tet0 0) (tet0 1) (tet0 2) = ![0, 1, 0] := by
    unfold darbouxE2
    rw [hv2]
    funext k
    fin_cases k <;> simp [unit3, norm3, sqNorm3, Fin.sum_univ_three]
  have he3 : darbouxE3 (tet0 0) (tet0 1) (tet0 2) = ![0, 0, 1] := by
    unfold darbouxE3
    rw [he1, he2]
    funext k
    fin_cases k <;> simp [cross3]
  have hloc :
      darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) = ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), 1] := by
    unfold darbouxLocalCoords darbouxFrame
    rw [he1, he2, he3, cols3_transpose_mulVec]
    funext k
    fin_cases k <;>
      simp [triCentroid, dotProduct, tet0, Fin.sum_univ_three]
  have hneg_mem : (-1 : Matrix (Fin 3) (Fin 3) ℝ) ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    simp
  have hneg_det : (-1 : Matrix (Fin 3) (Fin 3) ℝ).det = -1 := by
    rw [Matrix.det_neg, Fintype.card_fin, Matrix.det_one]
    norm_num
  have hflip_gen :
      ∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
        Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ → Q.det = -1 →
        darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 0 =
          darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 0 ∧
        darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 1 =
          darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 1 ∧
        darbouxLocalCoords (Q *ᵥ tet0 0 + t) (Q *ᵥ tet0 1 + t) (Q *ᵥ tet0 2 + t) (Q *ᵥ tet0 3 + t) 2 =
          -1 := by
    intro Q t hQ hdet
    have ⟨h0, h1, h2⟩ :=
      darbouxLocalCoords_improper_O3_flip hQ hdet t (tet0 0) (tet0 1) (tet0 2) (tet0 3)
    refine ⟨h0, h1, ?_⟩
    rw [h2, hloc]
    simp
  have hneg_loc :
      darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3) =
        ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), -1] := by
    have ⟨h0, h1, h2⟩ := hflip_gen (-1) 0 hneg_mem hneg_det
    simp only [Matrix.neg_mulVec, Matrix.one_mulVec, add_zero] at h0 h1 h2
    funext k
    fin_cases k
    · simpa [hloc] using h0
    · simpa [hloc] using h1
    · simpa using h2
  have hne :
      darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3) 2 ≠
        darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3) 2 := by
    rw [hloc, hneg_loc]
    simp
    norm_num
  have hdist :
      sqDist3 (darbouxLocalCoords (tet0 0) (tet0 1) (tet0 2) (tet0 3))
        (darbouxLocalCoords (-tet0 0) (-tet0 1) (-tet0 2) (-tet0 3)) = 4 := by
    rw [hloc, hneg_loc]
    simp [sqDist3, sqNorm3, Fin.sum_univ_three]
    norm_num
  exact ⟨hnc, hloc, hneg_loc, hne, hdist, hflip_gen⟩

/-- **Theorem 1n — Canonical Darboux Pair Alignment (`R_AB = F_A * F_Bᵀ ∈ SO(3)` & Exact Distance Identity).**
For any two non-collinear anchor triples `(a₀, a₁, a₂)` and `(b₀, b₁, b₂)` with frames
`F_A = darbouxFrame a₀ a₁ a₂`, `F_B = darbouxFrame b₀ b₁ b₂`, and relative rotations
`R_AB = F_A * F_Bᵀ`, `R_BA = F_B * F_Aᵀ`:
1. `R_AB ∈ O(3)` and `R_AB.det = 1` (proper rotation in `SO(3)`);
2. `R_BA = R_ABᵀ`;
3. For all `x, y ∈ ℝ³`,
   `sqDist3 (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y)
     = sqDist3 (x - triCentroid a₀ a₁ a₂) (R_AB *ᵥ (y - triCentroid b₀ b₁ b₂))`
   and symmetrically
   `= sqDist3 (R_BA *ᵥ (x - triCentroid a₀ a₁ a₂)) (y - triCentroid b₀ b₁ b₂)`. -/
theorem darboux_pair_alignment_SO3_symm
    {a₀ a₁ a₂ b₀ b₁ b₂ : Fin 3 → ℝ}
    (ha : NonCollinear3 a₀ a₁ a₂) (hb : NonCollinear3 b₀ b₁ b₂) :
    let F_A := darbouxFrame a₀ a₁ a₂
    let F_B := darbouxFrame b₀ b₁ b₂
    let R_AB := F_A * F_Bᵀ
    let R_BA := F_B * F_Aᵀ
    R_AB ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧
    R_AB.det = 1 ∧
    R_BA = R_ABᵀ ∧
    (∀ x y : Fin 3 → ℝ,
      sqDist3 (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y) =
        sqDist3 (x - triCentroid a₀ a₁ a₂) (R_AB *ᵥ (y - triCentroid b₀ b₁ b₂))) ∧
    (∀ x y : Fin 3 → ℝ,
      sqDist3 (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y) =
        sqDist3 (R_BA *ᵥ (x - triCentroid a₀ a₁ a₂)) (y - triCentroid b₀ b₁ b₂)) := by
  intro F_A F_B R_AB R_BA
  have ⟨hFA_mem, hFAtFA, hFAFAt, hFA_det⟩ := darbouxFrame_mem_SO3 ha
  have ⟨hFB_mem, hFBtFB, hFBFBt, hFB_det⟩ := darbouxFrame_mem_SO3 hb
  have hR_BA_eq : R_BA = R_ABᵀ := by
    simp [R_AB, R_BA, Matrix.transpose_mul]
  have hR_AB_orth : R_AB ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    calc
      R_ABᵀ * R_AB = (F_B * F_Aᵀ) * (F_A * F_Bᵀ) := by rw [← hR_BA_eq]
      _ = F_B * (F_Aᵀ * F_A) * F_Bᵀ := by simp only [Matrix.mul_assoc]
      _ = F_B * F_Bᵀ := by rw [hFAtFA, Matrix.mul_one]
      _ = 1 := hFBFBt
  have hR_AB_det : R_AB.det = 1 := by
    simp only [R_AB, F_A, F_B, Matrix.det_mul, Matrix.det_transpose, hFA_det, hFB_det, mul_one]
  have hdistA : ∀ x y : Fin 3 → ℝ,
      sqDist3 (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y) =
        sqDist3 (x - triCentroid a₀ a₁ a₂) (R_AB *ᵥ (y - triCentroid b₀ b₁ b₂)) := by
    intro x y
    have h := sqDist3_orth_translate_invariant hFA_mem 0
      (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y)
    simp only [add_zero] at h
    rw [← h]
    unfold darbouxLocalCoords
    change sqDist3 (F_A *ᵥ (F_Aᵀ *ᵥ (x - triCentroid a₀ a₁ a₂)))
      (F_A *ᵥ (F_Bᵀ *ᵥ (y - triCentroid b₀ b₁ b₂))) = _
    rw [Matrix.mulVec_mulVec, hFAFAt, Matrix.one_mulVec, Matrix.mulVec_mulVec]
  have hdistB : ∀ x y : Fin 3 → ℝ,
      sqDist3 (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y) =
        sqDist3 (R_BA *ᵥ (x - triCentroid a₀ a₁ a₂)) (y - triCentroid b₀ b₁ b₂) := by
    intro x y
    have h := sqDist3_orth_translate_invariant hFB_mem 0
      (darbouxLocalCoords a₀ a₁ a₂ x) (darbouxLocalCoords b₀ b₁ b₂ y)
    simp only [add_zero] at h
    rw [← h]
    unfold darbouxLocalCoords
    change sqDist3 (F_B *ᵥ (F_Aᵀ *ᵥ (x - triCentroid a₀ a₁ a₂)))
      (F_B *ᵥ (F_Bᵀ *ᵥ (y - triCentroid b₀ b₁ b₂))) = _
    rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, hFBFBt, Matrix.one_mulVec]
  exact ⟨hR_AB_orth, hR_AB_det, hR_BA_eq, hdistA, hdistB⟩

end TheoremFamily1

/-! ## 2. Theorem Family 2 — Finite Weighted Set-Convolution (Single-Part Haussler R-Convolution)
PSD Theorem for Local 3D Molecular Fields, Chiral Kernel Witness, Cosine Normalization & Pure
Schur Fusion -/

section TheoremFamily2

/-- A real kernel `K : α → α → ℝ` is finite-sample positive semidefinite if every finite Gram
matrix `(K (p i) (p j))_{i, j : Fin m}` is `Matrix.PosSemidef`. -/
def IsPSDKernel {α : Type*} (K : α → α → ℝ) : Prop :=
  ∀ (m : ℕ) (p : Fin m → α), (Matrix.of fun i j : Fin m => K (p i) (p j)).PosSemidef

private lemma IsPSDKernel.symm {α : Type*} {K : α → α → ℝ} (hK : IsPSDKernel K) (x y : α) :
    K x y = K y x := by
  have hG := hK 2 ![x, y]
  have h := congrFun (congrFun hG.isHermitian.eq 0) 1
  simpa [Matrix.conjTranspose_apply] using h.symm

/-- Finite weighted set-convolution (single-part Haussler R-convolution) Gram matrix on a cohort of
`N` objects where object `i` carries `M i` local substructures `f i a : α` with weights `w i a : ℝ`:
`rconvKernel K_loc M f w i j = ∑ a, ∑ b, w i a * w j b * K_loc (f i a) (f j b)`. -/
def rconvKernel {N : ℕ} {α : Type*} (K_loc : α → α → ℝ)
    (M : Fin N → ℕ) (f : ∀ i : Fin N, Fin (M i) → α) (w : ∀ i : Fin N, Fin (M i) → ℝ) :
    Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j =>
    ∑ a : Fin (M i), ∑ b : Fin (M j), w i a * w j b * K_loc (f i a) (f j b)

/-- **Theorem 2a — Finite Weighted Set-Convolution (Single-Part Haussler R-Convolution) PSD Theorem.**
Whenever `K_loc : α → α → ℝ` is finite-sample PSD (`IsPSDKernel K_loc`), the weighted double-sum
convolution Gram matrix `rconvKernel K_loc M f w` on ANY finite cohort of `N` collections
(arbitrary cardinalities `M i : ℕ` and arbitrary real weights `w i`) is `PosSemidef`. -/
theorem haussler_rconv_posSemidef {N : ℕ} {α : Type*}
    {K_loc : α → α → ℝ} (hK : IsPSDKernel K_loc)
    (M : Fin N → ℕ) (f : ∀ i : Fin N, Fin (M i) → α) (w : ∀ i : Fin N, Fin (M i) → ℝ) :
    (rconvKernel K_loc M f w).PosSemidef := by
  have hHerm : (rconvKernel K_loc M f w).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, rconvKernel, Matrix.of_apply, star_trivial]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
    rw [hK.symm (f j b) (f i a)]
    ring
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro c
  let idxType := Σ i : Fin N, Fin (M i)
  let e : Fin (Fintype.card idxType) ≃ idxType := (Fintype.equivFin idxType).symm
  let p : Fin (Fintype.card idxType) → α := fun u => f (e u).1 (e u).2
  let d : Fin (Fintype.card idxType) → ℝ := fun u => c (e u).1 * w (e u).1 (e u).2
  have hG : (Matrix.of fun u v => K_loc (p u) (p v)).PosSemidef := hK _ p
  have hquad_nonneg :
      0 ≤ star d ⬝ᵥ ((Matrix.of fun u v => K_loc (p u) (p v)) *ᵥ d) :=
    hG.dotProduct_mulVec_nonneg d
  have hquad_eq :
      star c ⬝ᵥ (rconvKernel K_loc M f w *ᵥ c) =
        star d ⬝ᵥ ((Matrix.of fun u v => K_loc (p u) (p v)) *ᵥ d) := by
    simp only [dotProduct, mulVec, rconvKernel, Matrix.of_apply, star_trivial]
    have hL :
        (∑ i : Fin N, c i * ∑ j : Fin N,
          (∑ a : Fin (M i), ∑ b : Fin (M j), w i a * w j b * K_loc (f i a) (f j b)) * c j) =
          ∑ x : idxType, ∑ y : idxType,
            (c x.1 * w x.1 x.2) * (K_loc (f x.1 x.2) (f y.1 y.2) * (c y.1 * w y.1 y.2)) := by
      dsimp only [idxType]
      rw [Fintype.sum_sigma]
      refine Finset.sum_congr rfl fun i _ => ?_
      simp_rw [Fintype.sum_sigma]
      rw [Finset.mul_sum]
      calc
        ∑ j : Fin N,
            c i * ((∑ a : Fin (M i), ∑ b : Fin (M j), w i a * w j b * K_loc (f i a) (f j b)) * c j)
            = ∑ j : Fin N, ∑ a : Fin (M i), ∑ b : Fin (M j),
                (c i * w i a) * (K_loc (f i a) (f j b) * (c j * w j b)) := by
              refine Finset.sum_congr rfl fun j _ => ?_
              rw [Finset.sum_mul, Finset.mul_sum]
              refine Finset.sum_congr rfl fun a _ => ?_
              rw [Finset.sum_mul, Finset.mul_sum]
              refine Finset.sum_congr rfl fun b _ => by ring
        _ = ∑ a : Fin (M i), ∑ j : Fin N, ∑ b : Fin (M j),
              (c i * w i a) * (K_loc (f i a) (f j b) * (c j * w j b)) := Finset.sum_comm
    have hR :
        (∑ u : Fin (Fintype.card idxType), d u * ∑ v : Fin (Fintype.card idxType),
          K_loc (p u) (p v) * d v) =
          ∑ x : idxType, ∑ y : idxType,
            (c x.1 * w x.1 x.2) * (K_loc (f x.1 x.2) (f y.1 y.2) * (c y.1 * w y.1 y.2)) := by
      rw [← Equiv.sum_comp e]
      refine Finset.sum_congr rfl fun u _ => ?_
      rw [Finset.mul_sum, ← Equiv.sum_comp e]
    rw [hL, hR]
  rw [hquad_eq]
  exact hquad_nonneg

/-- **Theorem 2b — Schur / Hadamard Closure of `IsPSDKernel`.**
The pointwise product of two finite-sample PSD kernels on `α` is finite-sample PSD. -/
theorem isPSDKernel_hadamard {α : Type*} {K₁ K₂ : α → α → ℝ}
    (h₁ : IsPSDKernel K₁) (h₂ : IsPSDKernel K₂) :
    IsPSDKernel (fun x y => K₁ x y * K₂ x y) := by
  intro m p
  exact posSemidef_hadamard_schur (h₁ m p) (h₂ m p)

/-- **Theorem 2c — Exact Type-Matching Kronecker Delta Kernel is `IsPSDKernel`.** -/
theorem isPSDKernel_eqIndicator {τ : Type*} [DecidableEq τ] :
    IsPSDKernel (fun a b : τ => if a = b then (1 : ℝ) else 0) := by
  intro m p
  have hHerm : (Matrix.of fun i j : Fin m => if p i = p j then (1 : ℝ) else 0).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, Matrix.of_apply, star_trivial, eq_comm]
  refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
  intro c
  have hquad :
      star c ⬝ᵥ ((Matrix.of fun i j : Fin m => if p i = p j then (1 : ℝ) else 0) *ᵥ c) =
        ∑ t ∈ Finset.univ.image p, (∑ i : Fin m, if p i = t then c i else 0) ^ 2 := by
    simp only [dotProduct, mulVec, Matrix.of_apply, star_trivial]
    have hR :
        ∑ t ∈ Finset.univ.image p, (∑ i : Fin m, if p i = t then c i else 0) ^ 2 =
          ∑ i : Fin m, ∑ j : Fin m,
            ∑ t ∈ Finset.univ.image p, (if p i = t then c i else 0) * (if p j = t then c j else 0) := by
      calc
        ∑ t ∈ Finset.univ.image p, (∑ i : Fin m, if p i = t then c i else 0) ^ 2
            = ∑ t ∈ Finset.univ.image p, ∑ i : Fin m, ∑ j : Fin m,
                (if p i = t then c i else 0) * (if p j = t then c j else 0) := by
              refine Finset.sum_congr rfl fun t _ => ?_
              rw [sq, Finset.sum_mul]
              refine Finset.sum_congr rfl fun i _ => Finset.mul_sum _ _ _
        _ = ∑ i : Fin m, ∑ t ∈ Finset.univ.image p, ∑ j : Fin m,
              (if p i = t then c i else 0) * (if p j = t then c j else 0) := Finset.sum_comm
        _ = ∑ i : Fin m, ∑ j : Fin m, ∑ t ∈ Finset.univ.image p,
              (if p i = t then c i else 0) * (if p j = t then c j else 0) :=
            Finset.sum_congr rfl fun i _ => Finset.sum_comm
    rw [hR]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun j _ => ?_
    have hmem : p i ∈ Finset.univ.image p := Finset.mem_image_of_mem p (Finset.mem_univ i)
    have hterm :
        ∑ t ∈ Finset.univ.image p,
          (if p i = t then c i else 0) * (if p j = t then c j else 0) =
          c i * ((if p i = p j then (1 : ℝ) else 0) * c j) := by
      rw [Finset.sum_eq_single (p i)]
      · by_cases hij : p i = p j
        · simp [hij]
        · have hji : p j ≠ p i := Ne.symm hij
          simp [hij, hji]
      · intro t _ hne
        have hne' : p i ≠ t := Ne.symm hne
        simp [hne']
      · intro hnotmem
        exact absurd hmem hnotmem
    exact hterm.symm
  rw [hquad]
  exact Finset.sum_nonneg fun t _ => sq_nonneg _

/-- **Theorem 2d — Exact Finite-Sample PSD of the 3D Isotropic Gaussian RBF Kernel.**
For every strictly positive inverse squared bandwidth `γ > 0`, the 3D Gaussian RBF kernel
`(x, y) ↦ exp(-γ ‖x - y‖₂²)` is `IsPSDKernel` (derived directly from
`gaussianFieldOverlap_gram_posSemidef` in `MolecularFieldGeometry.lean`). -/
theorem isPSDKernel_gaussianRBF3 {γ : ℝ} (hγ : 0 < γ) :
    IsPSDKernel (fun x y : Fin 3 → ℝ => Real.exp (-γ * sqDist3 x y)) := by
  intro m p
  let M : Fin m → ℕ := fun _ => 1
  let X : ∀ i : Fin m, Fin (M i) → (Fin 3 → ℝ) := fun i _ => p i
  let W : ∀ i : Fin m, Fin (M i) → ℝ := fun _ _ => 1
  let A : ∀ i : Fin m, Fin (M i) → ℝ := fun _ _ => 2 * γ
  have hA : ∀ (i : Fin m) (k : Fin (M i)), 0 < A i k := fun _ _ => by linarith
  have hG := gaussianFieldOverlap_gram_posSemidef M X W A hA
  let c : ℝ := Real.sqrt ((Real.pi / (2 * γ + 2 * γ)) ^ 3)
  have hc_pos : 0 < c := by
    refine Real.sqrt_pos.mpr (pow_pos (div_pos Real.pi_pos (by linarith)) 3)
  have hEq :
      (Matrix.of fun i j : Fin m => Real.exp (-γ * sqDist3 (p i) (p j))) =
        c⁻¹ • (Matrix.of fun i j : Fin m =>
          gaussianFieldOverlap (X i) (W i) (A i) (X j) (W j) (A j)) := by
    ext i j
    simp only [Matrix.of_apply, Matrix.smul_apply, smul_eq_mul, gaussianFieldOverlap,
      gaussianPairOverlap, M, X, W, A, Fin.sum_univ_one, one_mul]
    have hexp : -(2 * γ * (2 * γ) / (2 * γ + 2 * γ)) = -γ := by
      have hne : 2 * γ + 2 * γ ≠ 0 := by linarith
      field_simp [hne]
      ring
    rw [hexp, ← mul_assoc, inv_mul_cancel₀ hc_pos.ne', one_mul]
  rw [hEq]
  exact hG.smul (inv_nonneg.mpr hc_pos.le)

/-- A 3D atomic Gaussian cloud anchored by a canonical 3-point Gram–Schmidt frame `(a₀, a₁, a₂)`
with discrete chemical/pharmacophore frame type `frameType : τ`, atom count `nAtoms`, ambient atomic
coordinates `pos`, real weights `weight`, and Gaussian exponents `alpha`. -/
structure DarbouxAnchoredCloud (τ : Type*) where
  frameType : τ
  a₀ : Fin 3 → ℝ
  a₁ : Fin 3 → ℝ
  a₂ : Fin 3 → ℝ
  nAtoms : ℕ
  pos : Fin nAtoms → (Fin 3 → ℝ)
  weight : Fin nAtoms → ℝ
  alpha : Fin nAtoms → ℝ

/-- Anchor-triangle side-length vector `(‖a₁ - a₀‖₂, ‖a₂ - a₀‖₂, ‖a₂ - a₁‖₂) ∈ ℝ³`. -/
noncomputable def DarbouxAnchoredCloud.edgeVec {τ : Type*} (C : DarbouxAnchoredCloud τ) :
    Fin 3 → ℝ :=
  ![norm3 (C.a₁ - C.a₀), norm3 (C.a₂ - C.a₀), norm3 (C.a₂ - C.a₁)]

/-- Local frame coordinates of every atom in `C`. -/
noncomputable def DarbouxAnchoredCloud.localPos {τ : Type*} (C : DarbouxAnchoredCloud τ) :
    Fin C.nAtoms → (Fin 3 → ℝ) :=
  fun k => darbouxLocalCoords C.a₀ C.a₁ C.a₂ (C.pos k)

/-- Apply a rigid-body affine transformation `x ↦ Q *ᵥ x + t` to both the anchor triple
and all atomic positions of `C`. -/
def DarbouxAnchoredCloud.rigidTransform {τ : Type*}
    (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ) (C : DarbouxAnchoredCloud τ) :
    DarbouxAnchoredCloud τ where
  frameType := C.frameType
  a₀ := Q *ᵥ C.a₀ + t
  a₁ := Q *ᵥ C.a₁ + t
  a₂ := Q *ᵥ C.a₂ + t
  nAtoms := C.nAtoms
  pos := fun k => Q *ᵥ C.pos k + t
  weight := C.weight
  alpha := C.alpha

private lemma DarbouxAnchoredCloud.edgeVec_E3_invariant {τ : Type*}
    {Q : Matrix (Fin 3) (Fin 3) ℝ} (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (t : Fin 3 → ℝ) (C : DarbouxAnchoredCloud τ) :
    (C.rigidTransform Q t).edgeVec = C.edgeVec := by
  funext k
  fin_cases k <;>
    simp only [DarbouxAnchoredCloud.edgeVec, DarbouxAnchoredCloud.rigidTransform,
      add_sub_add_right_eq_sub, ← Matrix.mulVec_sub, norm3_orth_invariant hQ]

private lemma DarbouxAnchoredCloud.localPos_SE3_invariant {τ : Type*}
    {Q : Matrix (Fin 3) (Fin 3) ℝ} (hQ : Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet : Q.det = 1)
    (t : Fin 3 → ℝ) (C : DarbouxAnchoredCloud τ) :
    (C.rigidTransform Q t).localPos = C.localPos := by
  funext k
  exact darbouxLocalCoords_SE3_invariant hQ hdet t C.a₀ C.a₁ C.a₂ (C.pos k)

/-- Typed, anchor-edge-RBF-weighted local 3D Gaussian field kernel between two anchored clouds
`C₁, C₂`:
`K_loc(C₁, C₂) = δ(type₁, type₂) * exp(-γ ‖edgeVec(C₁) - edgeVec(C₂)‖₂²) *
  gaussianFieldOverlap(localPos(C₁), w₁, α₁; localPos(C₂), w₂, α₂)`. -/
noncomputable def darbouxLocalFieldKernel {τ : Type*} [DecidableEq τ] (γ : ℝ)
    (C₁ C₂ : DarbouxAnchoredCloud τ) : ℝ :=
  (if C₁.frameType = C₂.frameType then (1 : ℝ) else 0) *
    Real.exp (-γ * sqDist3 C₁.edgeVec C₂.edgeVec) *
    gaussianFieldOverlap C₁.localPos C₁.weight C₁.alpha C₂.localPos C₂.weight C₂.alpha

/-- Molecule-level weighted set-convolution kernel over local anchored 3D molecular fields
(`R3D v3` Darboux field kernel). -/
noncomputable def darbouxFieldConvKernel {N : ℕ} {τ : Type*} [DecidableEq τ] (γ : ℝ)
    (M : Fin N → ℕ)
    (C : ∀ i : Fin N, Fin (M i) → DarbouxAnchoredCloud τ)
    (w : ∀ i : Fin N, Fin (M i) → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  rconvKernel (darbouxLocalFieldKernel γ) M C w

/-- **Theorem 2e — Local Darboux 3D Gaussian Field Kernel Gram Matrix is `PosSemidef`.**
For any inverse squared bandwidth `γ > 0` and any finite collection `p : Fin m → DarbouxAnchoredCloud τ`
whose atomic Gaussian exponents are strictly positive, the Gram matrix of `darbouxLocalFieldKernel γ`
is `PosSemidef` (proved via two applications of the Schur Product Theorem). -/
theorem darbouxLocalFieldKernel_posSemidef {τ : Type*} [DecidableEq τ]
    {γ : ℝ} (hγ : 0 < γ) {m : ℕ} (p : Fin m → DarbouxAnchoredCloud τ)
    (hα : ∀ (i : Fin m) (k : Fin (p i).nAtoms), 0 < (p i).alpha k) :
    (Matrix.of fun i j : Fin m => darbouxLocalFieldKernel γ (p i) (p j)).PosSemidef := by
  have hType :
      (Matrix.of fun i j : Fin m =>
        if (p i).frameType = (p j).frameType then (1 : ℝ) else 0).PosSemidef :=
    isPSDKernel_eqIndicator m (fun i => (p i).frameType)
  have hEdge :
      (Matrix.of fun i j : Fin m =>
        Real.exp (-γ * sqDist3 (p i).edgeVec (p j).edgeVec)).PosSemidef :=
    isPSDKernel_gaussianRBF3 hγ m (fun i => (p i).edgeVec)
  have hField :
      (Matrix.of fun i j : Fin m =>
        gaussianFieldOverlap (p i).localPos (p i).weight (p i).alpha
          (p j).localPos (p j).weight (p j).alpha).PosSemidef :=
    gaussianFieldOverlap_gram_posSemidef (fun i => (p i).nAtoms)
      (fun i => (p i).localPos) (fun i => (p i).weight) (fun i => (p i).alpha) hα
  exact posSemidef_hadamard_schur (posSemidef_hadamard_schur hType hEdge) hField

/-- **Theorem 2f — Independent `SE(3)` Invariance of `darbouxLocalFieldKernel`.**
Applying INDEPENDENT proper rigid motions `(Q₁, t₁)` to `C₁` and `(Q₂, t₂)` to `C₂` leaves
`darbouxLocalFieldKernel γ C₁ C₂` identically invariant. -/
theorem darbouxLocalFieldKernel_SE3_invariant {τ : Type*} [DecidableEq τ] (γ : ℝ)
    {Q₁ Q₂ : Matrix (Fin 3) (Fin 3) ℝ}
    (hQ₁ : Q₁ ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet₁ : Q₁.det = 1)
    (hQ₂ : Q₂ ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hdet₂ : Q₂.det = 1)
    (t₁ t₂ : Fin 3 → ℝ) (C₁ C₂ : DarbouxAnchoredCloud τ) :
    darbouxLocalFieldKernel γ (C₁.rigidTransform Q₁ t₁) (C₂.rigidTransform Q₂ t₂) =
      darbouxLocalFieldKernel γ C₁ C₂ := by
  unfold darbouxLocalFieldKernel
  rw [C₁.edgeVec_E3_invariant hQ₁ t₁, C₂.edgeVec_E3_invariant hQ₂ t₂,
    C₁.localPos_SE3_invariant hQ₁ hdet₁ t₁, C₂.localPos_SE3_invariant hQ₂ hdet₂ t₂]
  rfl

/-- Concrete labeled 1-atom chiral cloud anchored at `(tet0 0, tet0 1, tet0 2)` with atom at
`tet0 3 = (0, 0, 1)`, unit weight `1`, and unit Gaussian exponent `1`. -/
def chiralTetCloud : DarbouxAnchoredCloud ℕ where
  frameType := 0
  a₀ := tet0 0
  a₁ := tet0 1
  a₂ := tet0 2
  nAtoms := 1
  pos := ![tet0 3]
  weight := ![1]
  alpha := ![1]

/-- **Theorem 2f' — Kernel-Level Chiral Mirror-Separation Witness (`SE(3)` Invariance vs. Improper
`O(3)` Attenuation).**
On the labeled 1-atom chiral cloud `chiralTetCloud` anchored at `(tet0 0, tet0 1, tet0 2)`:
For EVERY `γ : ℝ`:
1. Self-kernel is strictly positive: `0 < darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud`;
2. Every proper rigid motion `(Q ∈ O(3), Q.det = 1, t)` preserves the kernel identically:
   `darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
     darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud`;
3. Every improper rigid motion `(Q ∈ O(3), Q.det = -1, t)` strictly attenuates the kernel by the
   exact factor `exp(-2) < 1`:
   `darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
     Real.exp (-2) * darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud` and
   `darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) <
     darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud`. -/
theorem darbouxLocalFieldKernel_chiral_enantiomer_witness (γ : ℝ) :
    0 < darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud ∧
    (∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ → Q.det = 1 →
      darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
        darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud) ∧
    (∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ → Q.det = -1 →
      darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
        Real.exp (-2) * darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud ∧
      darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) <
        darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud) := by
  have ⟨_, hloc, _, _, _, hflip_gen⟩ := darboux_chiral_enantiomer_separation_witness
  have hself_eq :
      darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud =
        Real.sqrt ((Real.pi / (1 + 1)) ^ 3) := by
    unfold darbouxLocalFieldKernel gaussianFieldOverlap gaussianPairOverlap
    simp [chiralTetCloud, sqDist3_self]
  have hself_pos : 0 < darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud := by
    rw [hself_eq]
    exact Real.sqrt_pos.mpr (pow_pos (div_pos Real.pi_pos (by norm_num)) 3)
  have hse3 :
      ∀ (Q : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
        Q ∈ Matrix.orthogonalGroup (Fin 3) ℝ → Q.det = 1 →
        darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
          darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud := by
    intro Q t hQ hdet
    have hI : (1 : Matrix (Fin 3) (Fin 3) ℝ) ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
      rw [Matrix.mem_orthogonalGroup_iff']; simp
    have hIdet : (1 : Matrix (Fin 3) (Fin 3) ℝ).det = 1 := Matrix.det_one
    have h := darbouxLocalFieldKernel_SE3_invariant γ hI hIdet hQ hdet 0 t
      chiralTetCloud chiralTetCloud
    have hC1 : chiralTetCloud.rigidTransform 1 0 = chiralTetCloud := by
      cases chiralTetCloud; simp [DarbouxAnchoredCloud.rigidTransform]
    rwa [hC1] at h
  refine ⟨hself_pos, hse3, ?_⟩
  intro Q t hQ hdet
  have ⟨h0, h1, h2⟩ := hflip_gen Q t hQ hdet
  have hdist :
      sqDist3 (chiralTetCloud.localPos (0 : Fin 1))
        ((chiralTetCloud.rigidTransform Q t).localPos (0 : Fin 1)) = 4 := by
    have hp1 : chiralTetCloud.localPos (0 : Fin 1) = ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), 1] := by
      simpa [DarbouxAnchoredCloud.localPos, chiralTetCloud] using hloc
    have hp2 : (chiralTetCloud.rigidTransform Q t).localPos (0 : Fin 1) =
        ![-(1 / 3 : ℝ), -(1 / 3 : ℝ), -1] := by
      funext k
      fin_cases k
      · simpa [DarbouxAnchoredCloud.localPos, DarbouxAnchoredCloud.rigidTransform,
          chiralTetCloud, hloc] using h0
      · simpa [DarbouxAnchoredCloud.localPos, DarbouxAnchoredCloud.rigidTransform,
          chiralTetCloud, hloc] using h1
      · simpa [DarbouxAnchoredCloud.localPos, DarbouxAnchoredCloud.rigidTransform,
          chiralTetCloud] using h2
    rw [hp1, hp2]
    simp [sqDist3, sqNorm3, Fin.sum_univ_three]
    norm_num
  have hval :
      darbouxLocalFieldKernel γ chiralTetCloud (chiralTetCloud.rigidTransform Q t) =
        Real.exp (-2) * darbouxLocalFieldKernel γ chiralTetCloud chiralTetCloud := by
    rw [hself_eq]
    unfold darbouxLocalFieldKernel
    rw [chiralTetCloud.edgeVec_E3_invariant hQ t, sqDist3_self, mul_zero, Real.exp_zero]
    have htype : chiralTetCloud.frameType = (chiralTetCloud.rigidTransform Q t).frameType := rfl
    rw [if_pos htype, mul_one, one_mul]
    change ∑ i : Fin 1, ∑ j : Fin 1,
      (![(1 : ℝ)] i) * (![(1 : ℝ)] j) *
        (Real.sqrt ((Real.pi / ((![(1 : ℝ)] i) + (![(1 : ℝ)] j))) ^ 3) *
          Real.exp (-((![(1 : ℝ)] i) * (![(1 : ℝ)] j) / ((![(1 : ℝ)] i) + (![(1 : ℝ)] j))) *
            sqDist3 (chiralTetCloud.localPos i) ((chiralTetCloud.rigidTransform Q t).localPos j))) =
      Real.exp (-2) * Real.sqrt ((Real.pi / (1 + 1)) ^ 3)
    simp only [Fin.sum_univ_one, Matrix.cons_val_zero, one_mul, hdist]
    have hexp : -(1 / (1 + 1) : ℝ) * 4 = -2 := by norm_num
    rw [hexp, mul_comm]
  have hexp_lt_one : Real.exp (-2 : ℝ) < 1 := by
    rw [Real.exp_lt_one_iff]
    norm_num
  refine ⟨hval, ?_⟩
  rw [hval]
  nlinarith

/-- **Theorem 2g — Molecule-Level Darboux Field R-Convolution Kernel is `PosSemidef`.**
For any `0 < γ` and any finite cohort of `N` molecules carrying finite weighted collections of
`DarbouxAnchoredCloud τ` local frames with strictly positive atomic Gaussian widths (`0 < alpha`),
`darbouxFieldConvKernel γ M C w` is `PosSemidef`. -/
theorem darbouxFieldConvKernel_posSemidef {N : ℕ} {τ : Type*} [DecidableEq τ]
    {γ : ℝ} (hγ : 0 < γ)
    (M : Fin N → ℕ)
    (C : ∀ i : Fin N, Fin (M i) → DarbouxAnchoredCloud τ)
    (w : ∀ i : Fin N, Fin (M i) → ℝ)
    (hα : ∀ (i : Fin N) (a : Fin (M i)) (k : Fin (C i a).nAtoms), 0 < (C i a).alpha k) :
    (darbouxFieldConvKernel γ M C w).PosSemidef := by
  let PosCloud := { cloud : DarbouxAnchoredCloud τ // ∀ k : Fin cloud.nAtoms, 0 < cloud.alpha k }
  have hK : IsPSDKernel (fun x y : PosCloud => darbouxLocalFieldKernel γ x.1 y.1) := by
    intro m p
    exact darbouxLocalFieldKernel_posSemidef hγ (fun i => (p i).1) (fun i => (p i).2)
  have hEq :
      darbouxFieldConvKernel γ M C w =
        rconvKernel (fun x y : PosCloud => darbouxLocalFieldKernel γ x.1 y.1) M
          (fun i a => ⟨C i a, hα i a⟩) w := by
    ext i j
    rfl
  rw [hEq]
  exact haussler_rconv_posSemidef hK M (fun i a => ⟨C i a, hα i a⟩) w

/-- **Theorem 2h — Independent Per-Molecule `SE(3)` Invariance of `darbouxFieldConvKernel`.**
Moving EVERY molecule `i : Fin N` by its OWN independent proper rigid motion `(Q i ∈ SO(3), t i ∈ ℝ³)`
leaves the entire molecule-level Darboux R-convolution Gram matrix identically invariant. -/
theorem darbouxFieldConvKernel_SE3_invariant {N : ℕ} {τ : Type*} [DecidableEq τ] (γ : ℝ)
    (M : Fin N → ℕ)
    (C : ∀ i : Fin N, Fin (M i) → DarbouxAnchoredCloud τ)
    (w : ∀ i : Fin N, Fin (M i) → ℝ)
    (Q : Fin N → Matrix (Fin 3) (Fin 3) ℝ) (t : Fin N → (Fin 3 → ℝ))
    (hQ : ∀ i, Q i ∈ Matrix.orthogonalGroup (Fin 3) ℝ)
    (hdet : ∀ i, (Q i).det = 1) :
    darbouxFieldConvKernel γ M (fun i a => (C i a).rigidTransform (Q i) (t i)) w =
      darbouxFieldConvKernel γ M C w := by
  ext i j
  simp only [darbouxFieldConvKernel, rconvKernel, Matrix.of_apply]
  refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
  rw [darbouxLocalFieldKernel_SE3_invariant γ (hQ i) (hdet i) (hQ j) (hdet j) (t i) (t j)]

/-- **Theorem 2i — Nonnegativity & Strict Diagonal Positivity of `darbouxFieldConvKernel`.**
Under strictly positive widths `0 < alpha` and nonnegative frame and atom weights:
1. Every entry `darbouxFieldConvKernel γ M C w i j` is nonnegative;
2. If molecule `i` has at least one frame `a₀` with `0 < w i a₀` and at least one atom `k₀` with
   `0 < (C i a₀).weight k₀`, then `0 < darbouxFieldConvKernel γ M C w i i`. -/
theorem darbouxFieldConvKernel_nonneg_and_diag_pos {N : ℕ} {τ : Type*} [DecidableEq τ] (γ : ℝ)
    (M : Fin N → ℕ)
    (C : ∀ i : Fin N, Fin (M i) → DarbouxAnchoredCloud τ)
    (w : ∀ i : Fin N, Fin (M i) → ℝ)
    (hα : ∀ (i : Fin N) (a : Fin (M i)) (k : Fin (C i a).nAtoms), 0 < (C i a).alpha k)
    (hw : ∀ (i : Fin N) (a : Fin (M i)), 0 ≤ w i a)
    (haw : ∀ (i : Fin N) (a : Fin (M i)) (k : Fin (C i a).nAtoms), 0 ≤ (C i a).weight k) :
    (∀ i j : Fin N, 0 ≤ darbouxFieldConvKernel γ M C w i j) ∧
    (∀ i : Fin N, (∃ (a₀ : Fin (M i)) (k₀ : Fin (C i a₀).nAtoms),
      0 < w i a₀ ∧ 0 < (C i a₀).weight k₀) →
      0 < darbouxFieldConvKernel γ M C w i i) := by
  have hloc_nonneg : ∀ (i j : Fin N) (a : Fin (M i)) (b : Fin (M j)),
      0 ≤ darbouxLocalFieldKernel γ (C i a) (C j b) := by
    intro i j a b
    unfold darbouxLocalFieldKernel
    have hδ : 0 ≤ (if (C i a).frameType = (C j b).frameType then (1 : ℝ) else 0) := by
      split_ifs <;> norm_num
    have hexp : 0 ≤ Real.exp (-γ * sqDist3 (C i a).edgeVec (C j b).edgeVec) :=
      (Real.exp_pos _).le
    have hov : 0 ≤ gaussianFieldOverlap (C i a).localPos (C i a).weight (C i a).alpha
        (C j b).localPos (C j b).weight (C j b).alpha :=
      gaussianFieldOverlap_nonneg _ _ _ _ _ _ (hα i a) (hα j b) (haw i a) (haw j b)
    exact mul_nonneg (mul_nonneg hδ hexp) hov
  have hentry_nonneg : ∀ i j : Fin N, 0 ≤ darbouxFieldConvKernel γ M C w i j := by
    intro i j
    simp only [darbouxFieldConvKernel, rconvKernel, Matrix.of_apply]
    exact Finset.sum_nonneg fun a _ => Finset.sum_nonneg fun b _ =>
      mul_nonneg (mul_nonneg (hw i a) (hw j b)) (hloc_nonneg i j a b)
  refine ⟨hentry_nonneg, ?_⟩
  rintro i ⟨a₀, k₀, hwa₀, hwk₀⟩
  simp only [darbouxFieldConvKernel, rconvKernel, Matrix.of_apply]
  have hterm_nonneg : ∀ a b : Fin (M i),
      0 ≤ w i a * w i b * darbouxLocalFieldKernel γ (C i a) (C i b) :=
    fun a b => mul_nonneg (mul_nonneg (hw i a) (hw i b)) (hloc_nonneg i i a b)
  have hdiag_pos : 0 < w i a₀ * w i a₀ * darbouxLocalFieldKernel γ (C i a₀) (C i a₀) := by
    unfold darbouxLocalFieldKernel
    simp only [↓reduceIte, sqDist3_self, mul_zero, Real.exp_zero, mul_one, one_mul]
    exact mul_pos (mul_pos hwa₀ hwa₀)
      (gaussianFieldOverlap_self_pos_of_pos_weights _ _ _ (hα i a₀) (haw i a₀) k₀ hwk₀)
  have hinner :
      w i a₀ * w i a₀ * darbouxLocalFieldKernel γ (C i a₀) (C i a₀) ≤
        ∑ b : Fin (M i), w i a₀ * w i b * darbouxLocalFieldKernel γ (C i a₀) (C i b) :=
    Finset.single_le_sum (fun b _ => hterm_nonneg a₀ b) (Finset.mem_univ a₀)
  have houter :
      (∑ b : Fin (M i), w i a₀ * w i b * darbouxLocalFieldKernel γ (C i a₀) (C i b)) ≤
        ∑ a : Fin (M i), ∑ b : Fin (M i), w i a * w i b * darbouxLocalFieldKernel γ (C i a) (C i b) :=
    Finset.single_le_sum (fun a _ => Finset.sum_nonneg fun b _ => hterm_nonneg a b)
      (Finset.mem_univ a₀)
  linarith

/-- Cosine / correlation normalization of a positive-diagonal kernel matrix:
`normalizeKernel K i j = K i j / √(K i i * K j j)`. -/
noncomputable def normalizeKernel {N : ℕ} (K : Matrix (Fin N) (Fin N) ℝ) :
    Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j => K i j / Real.sqrt (K i i * K j j)

private lemma posSemidef_cauchy_schwarz {N : ℕ} {K : Matrix (Fin N) (Fin N) ℝ}
    (hK : K.PosSemidef) (hdiag : ∀ i, 0 < K i i) (i j : Fin N) :
    (K i j) ^ 2 ≤ K i i * K j j := by
  have hsym : K j i = K i j := by
    have := congrFun (congrFun hK.isHermitian.eq i) j
    simpa [Matrix.conjTranspose_apply] using this
  have hquad : ∀ t : ℝ, 0 ≤ K i i + 2 * t * K i j + t ^ 2 * K j j := by
    intro t
    let v : Fin N → ℝ := Pi.single i 1 + t • Pi.single j 1
    have hnonneg := hK.dotProduct_mulVec_nonneg v
    have heval : star v ⬝ᵥ (K *ᵥ v) = K i i + 2 * t * K i j + t ^ 2 * K j j := by
      simp only [v, star_trivial, smul_eq_mul, Matrix.mulVec_add, Matrix.mulVec_smul,
        dotProduct_add, add_dotProduct, dotProduct_smul, smul_dotProduct, Matrix.mulVec_single,
        single_dotProduct, Matrix.col_apply, op_smul_eq_smul, one_smul, one_mul, hsym]
      ring
    linarith
  have hjj : 0 < K j j := hdiag j
  have hspec := hquad (-(K i j) / K j j)
  have hne : K j j ≠ 0 := hjj.ne'
  have hval :
      K i i + 2 * (-(K i j) / K j j) * K i j + (-(K i j) / K j j) ^ 2 * K j j =
        (K i i * K j j - (K i j) ^ 2) / K j j := by
    field_simp [hne]
    ring
  rw [hval] at hspec
  have hnum := mul_nonneg hspec hjj.le
  rw [div_mul_cancel₀ _ hne] at hnum
  linarith

/-- **Theorem 2j — Kernel Cosine Normalization Theorem.**
If `K : Matrix (Fin N) (Fin N) ℝ` is `PosSemidef` with strictly positive diagonal `∀ i, 0 < K i i`,
then `K_norm = normalizeKernel K` satisfies:
1. `K_norm.IsHermitian` (symmetric);
2. `K_norm.PosSemidef`;
3. Unit diagonal: `∀ i, K_norm i i = 1`;
4. Universal range `[-1, 1]`: `∀ i j, -1 ≤ K_norm i j ∧ K_norm i j ≤ 1`;
5. Nonnegative range `[0, 1]` whenever `K` is entrywise nonnegative (`∀ i j, 0 ≤ K i j`). -/
theorem normalized_psd_kernel_posSemidef {N : ℕ}
    {K : Matrix (Fin N) (Fin N) ℝ} (hK : K.PosSemidef) (hdiag : ∀ i, 0 < K i i) :
    (normalizeKernel K).IsHermitian ∧
    (normalizeKernel K).PosSemidef ∧
    (∀ i : Fin N, normalizeKernel K i i = 1) ∧
    (∀ i j : Fin N, -1 ≤ normalizeKernel K i j ∧ normalizeKernel K i j ≤ 1) ∧
    ((∀ i j : Fin N, 0 ≤ K i j) →
      ∀ i j : Fin N, 0 ≤ normalizeKernel K i j ∧ normalizeKernel K i j ≤ 1) := by
  have hsym : ∀ i j : Fin N, K j i = K i j := by
    intro i j
    have := congrFun (congrFun hK.isHermitian.eq i) j
    simpa [Matrix.conjTranspose_apply] using this
  have hHerm : (normalizeKernel K).IsHermitian := by
    ext i j
    simp only [Matrix.conjTranspose_apply, normalizeKernel, Matrix.of_apply, star_trivial,
      hsym i j, mul_comm (K j j) (K i i)]
  have hPSD : (normalizeKernel K).PosSemidef := by
    refine Matrix.PosSemidef.of_dotProduct_mulVec_nonneg hHerm ?_
    intro x
    let d : Fin N → ℝ := fun i => (Real.sqrt (K i i))⁻¹
    have hquad :
        star x ⬝ᵥ (normalizeKernel K *ᵥ x) =
          star (fun i => d i * x i) ⬝ᵥ (K *ᵥ fun i => d i * x i) := by
      simp only [dotProduct, mulVec, normalizeKernel, Matrix.of_apply, star_trivial, Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => Finset.sum_congr rfl fun j _ => ?_
      rw [Real.sqrt_mul (hdiag i).le, div_eq_mul_inv, mul_inv]
      dsimp [d]
      ring
    rw [hquad]
    exact hK.dotProduct_mulVec_nonneg (fun i => d i * x i)
  have hunit : ∀ i : Fin N, normalizeKernel K i i = 1 := by
    intro i
    simp only [normalizeKernel, Matrix.of_apply]
    rw [← sq, Real.sqrt_sq (hdiag i).le, div_self (hdiag i).ne']
  have hbounds : ∀ i j : Fin N, -1 ≤ normalizeKernel K i j ∧ normalizeKernel K i j ≤ 1 := by
    intro i j
    have hcs := posSemidef_cauchy_schwarz hK hdiag i j
    have hcb := carbo_bounds (hdiag i) (hdiag j) hcs
    exact ⟨hcb.1, hcb.2.1⟩
  have hnonneg :
      (∀ i j : Fin N, 0 ≤ K i j) →
        ∀ i j : Fin N, 0 ≤ normalizeKernel K i j ∧ normalizeKernel K i j ≤ 1 := by
    intro hK0 i j
    have hsqrt_pos : 0 < Real.sqrt (K i i * K j j) :=
      Real.sqrt_pos.mpr (mul_pos (hdiag i) (hdiag j))
    exact ⟨div_nonneg (hK0 i j) hsqrt_pos.le, (hbounds i j).2⟩
  exact ⟨hHerm, hPSD, hunit, hbounds, hnonneg⟩

/-- **Theorem 2k — Pure `R3D v3` Schur-Product Darboux Fusion Kernel PSD & `SE(3)` Invariance.**
Given ANY positive-semidefinite 2D kernel `K₂ : Matrix (Fin N) (Fin N) ℝ`, inverse squared
bandwidth `γ > 0`, strictly positive atomic Gaussian widths (`0 < alpha`), and strictly positive
diagonal on `darbouxFieldConvKernel`, let
`K_Darboux_norm := normalizeKernel (darbouxFieldConvKernel γ M C w)`. Then:
1. The fused kernel `K_fused = K₂ ⊙ K_Darboux_norm` is `PosSemidef`;
2. If `K₂` has unit diagonal (`∀ i, K₂ i i = 1`), then `K_fused` has unit diagonal (`∀ i, K_fused i i = 1`);
3. `K_fused` is identically invariant under independent per-molecule `SE(3)` rigid motions
   `(Q i ∈ SO(3), t i ∈ ℝ³)`. -/
theorem r3d_v3_pure_schur_darboux_psd {N : ℕ} {τ : Type*} [DecidableEq τ]
    {K₂ : Matrix (Fin N) (Fin N) ℝ} (hK₂ : K₂.PosSemidef)
    {γ : ℝ} (hγ : 0 < γ)
    (M : Fin N → ℕ)
    (C : ∀ i : Fin N, Fin (M i) → DarbouxAnchoredCloud τ)
    (w : ∀ i : Fin N, Fin (M i) → ℝ)
    (hα : ∀ (i : Fin N) (a : Fin (M i)) (k : Fin (C i a).nAtoms), 0 < (C i a).alpha k)
    (hdiag : ∀ i : Fin N, 0 < darbouxFieldConvKernel γ M C w i i) :
    let K_norm := normalizeKernel (darbouxFieldConvKernel γ M C w)
    let K_fused := Matrix.of fun i j : Fin N => K₂ i j * K_norm i j
    K_fused.PosSemidef ∧
    ((∀ i : Fin N, K₂ i i = 1) → ∀ i : Fin N, K_fused i i = 1) ∧
    (∀ (Q : Fin N → Matrix (Fin 3) (Fin 3) ℝ) (t : Fin N → (Fin 3 → ℝ)),
      (∀ i, Q i ∈ Matrix.orthogonalGroup (Fin 3) ℝ) →
      (∀ i, (Q i).det = 1) →
      (Matrix.of fun i j : Fin N =>
        K₂ i j * normalizeKernel
          (darbouxFieldConvKernel γ M (fun k a => (C k a).rigidTransform (Q k) (t k)) w) i j) =
        K_fused) := by
  intro K_norm K_fused
  have hDarb := darbouxFieldConvKernel_posSemidef hγ M C w hα
  have ⟨_, hNormPSD, hNormUnit, _, _⟩ := normalized_psd_kernel_posSemidef hDarb hdiag
  refine ⟨posSemidef_hadamard_schur hK₂ hNormPSD, ?_, ?_⟩
  · intro hK₂unit i
    simp only [K_fused, K_norm, Matrix.of_apply, hK₂unit i, hNormUnit i, mul_one]
  · intro Q t hQ hdet
    rw [darbouxFieldConvKernel_SE3_invariant γ M C w Q t hQ hdet]

end TheoremFamily2

/-! ## 3. Theorem Family 3 — Boltzmann Multi-Conformer Ensemble PSD &
Conformational Variance Inequality (`P3D_3D_flex`) -/

section TheoremFamily3

/-- Canonical Gibbs–Boltzmann probability weights `w_c = exp(-β E_c) / ∑_{c'} exp(-β E_{c'})`
on a finite conformer ensemble `Fin C`. -/
noncomputable def boltzmannWeights {C : ℕ} (E : Fin C → ℝ) (β : ℝ) : Fin C → ℝ :=
  fun c => Real.exp (-β * E c) / ∑ c' : Fin C, Real.exp (-β * E c')

/-- **Theorem 3a — Boltzmann Weights Form a Strictly Positive Probability Simplex.**
For any nonempty conformer set (`0 < C`), real energies `E : Fin C → ℝ`, and inverse temperature
`β : ℝ`, every weight is strictly positive and `∑ c, boltzmannWeights E β c = 1`. -/
theorem boltzmannWeights_simplex {C : ℕ} (hC : 0 < C) (E : Fin C → ℝ) (β : ℝ) :
    (∀ c : Fin C, 0 < boltzmannWeights E β c) ∧
    (∑ c : Fin C, boltzmannWeights E β c = 1) := by
  have hZ : 0 < ∑ c' : Fin C, Real.exp (-β * E c') := by
    have hnonempty : (Finset.univ : Finset (Fin C)).Nonempty :=
      ⟨⟨0, hC⟩, Finset.mem_univ _⟩
    exact Finset.sum_pos (fun c' _ => Real.exp_pos _) hnonempty
  refine ⟨fun c => div_pos (Real.exp_pos _) hZ, ?_⟩
  unfold boltzmannWeights
  rw [← Finset.sum_div, div_self hZ.ne']

/-- **Theorem 3b — Exact Energy-Origin Shift Invariance of Boltzmann Weights.**
Shifting all conformer energies by an arbitrary constant `Δ : ℝ` leaves `boltzmannWeights`
identically unchanged. -/
theorem boltzmannWeights_energy_shift_invariant {C : ℕ} (E : Fin C → ℝ) (β Δ : ℝ) :
    boltzmannWeights (fun c => E c + Δ) β = boltzmannWeights E β := by
  funext c
  unfold boltzmannWeights
  have hfactor : ∀ c' : Fin C, Real.exp (-β * (E c' + Δ)) = Real.exp (-β * Δ) * Real.exp (-β * E c') := by
    intro c'
    rw [← Real.exp_add]
    congr 1
    ring
  simp_rw [hfactor]
  rw [← Finset.mul_sum, mul_div_mul_left _ _ (Real.exp_pos _).ne']

/-- Multi-conformer Boltzmann ensemble kernel matrix:
`boltzmannEnsembleKernel K C X w i j = ∑_c ∑_{c'} w i c * w j c' * K (X i c) (X j c')`. -/
def boltzmannEnsembleKernel {N : ℕ} {α : Type*} (K : α → α → ℝ)
    (C : Fin N → ℕ) (X : ∀ i : Fin N, Fin (C i) → α)
    (w : ∀ i : Fin N, Fin (C i) → ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  rconvKernel K C X w

/-- **Theorem 3c — Boltzmann Multi-Conformer Ensemble Kernel is `PosSemidef`.**
Whenever the single-conformer kernel `K : α → α → ℝ` is `IsPSDKernel`, the Boltzmann-weighted
multi-conformer double sum `boltzmannEnsembleKernel K C X w` is `PosSemidef`. -/
theorem boltzmannEnsembleKernel_posSemidef {N : ℕ} {α : Type*}
    {K : α → α → ℝ} (hK : IsPSDKernel K)
    (C : Fin N → ℕ) (X : ∀ i : Fin N, Fin (C i) → α)
    (w : ∀ i : Fin N, Fin (C i) → ℝ) :
    (boltzmannEnsembleKernel K C X w).PosSemidef :=
  haussler_rconv_posSemidef hK C X w

/-- **Theorem 3d — Simplex-Weighted Boltzmann Ensemble Preserves Conformer-Pair Kernel Bounds.**
Under probability-simplex weights (`w i c ≥ 0`, `∑ c, w i c = 1`), any bounds
`a ≤ K (X i c) (X j c') ≤ b` on the cohort's conformer pairs are preserved verbatim by
`boltzmannEnsembleKernel K C X w`. -/
theorem boltzmannEnsembleKernel_bounds {N : ℕ} {α : Type*}
    (K : α → α → ℝ) (a b : ℝ)
    (C : Fin N → ℕ) (X : ∀ i : Fin N, Fin (C i) → α)
    (hab : ∀ (i j : Fin N) (c : Fin (C i)) (c' : Fin (C j)),
      a ≤ K (X i c) (X j c') ∧ K (X i c) (X j c') ≤ b)
    (w : ∀ i : Fin N, Fin (C i) → ℝ)
    (hw_nonneg : ∀ i c, 0 ≤ w i c) (hw_sum : ∀ i, ∑ c : Fin (C i), w i c = 1) :
    ∀ i j : Fin N,
      a ≤ boltzmannEnsembleKernel K C X w i j ∧
      boltzmannEnsembleKernel K C X w i j ≤ b := by
  intro i j
  have hprod_sum :
      (∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c') = 1 := by
    calc
      ∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c'
          = ∑ c : Fin (C i), w i c * ∑ c' : Fin (C j), w j c' :=
            Finset.sum_congr rfl fun c _ => (Finset.mul_sum _ _ _).symm
      _ = ∑ c : Fin (C i), w i c * 1 := by simp only [hw_sum j]
      _ = 1 := by simp only [mul_one, hw_sum i]
  simp only [boltzmannEnsembleKernel, rconvKernel, Matrix.of_apply]
  constructor
  · calc
      a = (∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c') * a := by rw [hprod_sum, one_mul]
      _ = ∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c' * a := by
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun c _ => Finset.sum_mul _ _ _
      _ ≤ ∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c' * K (X i c) (X j c') :=
            Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun c' _ =>
              mul_le_mul_of_nonneg_left (hab i j c c').1
                (mul_nonneg (hw_nonneg i c) (hw_nonneg j c'))
  · calc
      ∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c' * K (X i c) (X j c')
          ≤ ∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c' * b :=
            Finset.sum_le_sum fun c _ => Finset.sum_le_sum fun c' _ =>
              mul_le_mul_of_nonneg_left (hab i j c c').2
                (mul_nonneg (hw_nonneg i c) (hw_nonneg j c'))
      _ = (∑ c : Fin (C i), ∑ c' : Fin (C j), w i c * w j c') * b := by
            rw [Finset.sum_mul]
            refine Finset.sum_congr rfl fun c _ => (Finset.sum_mul _ _ _).symm
      _ = b := by rw [hprod_sum, one_mul]

/-- Squared Euclidean norm on `ℝᵈ = Fin d → ℝ`. -/
def sqNormD {d : ℕ} (v : Fin d → ℝ) : ℝ :=
  ∑ k : Fin d, (v k) ^ 2

/-- Weighted mean (Boltzmann expectation) vector `v̄ = ∑ c, w c • v c` in `ℝᵈ`. -/
def boltzmannMean {C d : ℕ} (w : Fin C → ℝ) (v : Fin C → (Fin d → ℝ)) : Fin d → ℝ :=
  fun k => ∑ c : Fin C, w c * v c k

private lemma sqNormD_nonneg {d : ℕ} (v : Fin d → ℝ) : 0 ≤ sqNormD v :=
  Finset.sum_nonneg fun k _ => sq_nonneg (v k)

private lemma sqNormD_eq_zero_iff {d : ℕ} (v : Fin d → ℝ) : sqNormD v = 0 ↔ v = 0 := by
  constructor
  · intro h
    unfold sqNormD at h
    have h0 : ∀ k : Fin d, (v k) ^ 2 = 0 := fun k =>
      (Finset.sum_eq_zero_iff_of_nonneg (fun j _ => sq_nonneg (v j))).mp h k (Finset.mem_univ k)
    funext k
    exact sq_eq_zero_iff.mp (h0 k)
  · rintro rfl
    simp [sqNormD]

/-- **Theorem 3e — Boltzmann Conformational Variance Identity & Exact Equality Characterization
(`P3D_3D_flex`).**
For any finite dimension `d : ℕ`, conformer feature vectors `v : Fin C → (Fin d → ℝ)`, and
probability-simplex weights `w` (`∀ c, 0 ≤ w c`, `∑ c, w c = 1`), let `v̄ = boltzmannMean w v`. Then:
1. Exact variance identity:
   `(∑ c, w c * sqNormD (v c)) - sqNormD v̄ = ∑ c, w c * sqNormD (v c - v̄)`;
2. Nonnegativity: `0 ≤ ∑ c, w c * sqNormD (v c - v̄)`;
3. Equality iff every positively weighted conformer equals the mean:
   `(∑ c, w c * sqNormD (v c)) - sqNormD v̄ = 0 ↔ ∀ c, 0 < w c → v c = v̄`;
4. Equality iff all positively weighted conformers coincide pairwise:
   `(∑ c, w c * sqNormD (v c)) - sqNormD v̄ = 0 ↔ ∀ c₁ c₂, 0 < w c₁ → 0 < w c₂ → v c₁ = v c₂`. -/
theorem boltzmannEnsemble_variance_identity {C d : ℕ}
    (w : Fin C → ℝ) (v : Fin C → (Fin d → ℝ))
    (hw_nonneg : ∀ c : Fin C, 0 ≤ w c) (hw_sum : ∑ c : Fin C, w c = 1) :
    let vbar := boltzmannMean w v
    ((∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar =
      ∑ c : Fin C, w c * sqNormD (v c - vbar)) ∧
    0 ≤ ∑ c : Fin C, w c * sqNormD (v c - vbar) ∧
    ((∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar = 0 ↔
      ∀ c : Fin C, 0 < w c → v c = vbar) ∧
    ((∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar = 0 ↔
      ∀ c₁ c₂ : Fin C, 0 < w c₁ → 0 < w c₂ → v c₁ = v c₂) := by
  intro vbar
  have hvar :
      (∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar =
        ∑ c : Fin C, w c * sqNormD (v c - vbar) := by
    have h1d : ∀ k : Fin d,
        (∑ c : Fin C, w c * (v c k) ^ 2) - (vbar k) ^ 2 =
          ∑ c : Fin C, w c * (v c k - vbar k) ^ 2 := by
      intro k
      have hexp :
          (∑ c : Fin C, w c * (v c k - vbar k) ^ 2) =
            (∑ c : Fin C, w c * (v c k) ^ 2) -
            2 * vbar k * (∑ c : Fin C, w c * v c k) +
            (∑ c : Fin C, w c) * (vbar k) ^ 2 := by
        have hterm : ∀ c : Fin C,
            w c * (v c k - vbar k) ^ 2 =
              w c * (v c k) ^ 2 - 2 * vbar k * (w c * v c k) + w c * (vbar k) ^ 2 := by
          intro c; ring
        simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
          ← Finset.sum_mul]
      rw [hexp, hw_sum]
      change (∑ c : Fin C, w c * (v c k) ^ 2) - (vbar k) ^ 2 =
        (∑ c : Fin C, w c * (v c k) ^ 2) - 2 * vbar k * (vbar k) + 1 * (vbar k) ^ 2
      ring
    unfold sqNormD
    have hL :
        (∑ c : Fin C, w c * ∑ k : Fin d, (v c k) ^ 2) - ∑ k : Fin d, (vbar k) ^ 2 =
          ∑ k : Fin d, ((∑ c : Fin C, w c * (v c k) ^ 2) - (vbar k) ^ 2) := by
      rw [Finset.sum_sub_distrib]
      congr 1
      calc
        ∑ c : Fin C, w c * ∑ k : Fin d, (v c k) ^ 2
            = ∑ c : Fin C, ∑ k : Fin d, w c * (v c k) ^ 2 :=
              Finset.sum_congr rfl fun c _ => Finset.mul_sum _ _ _
        _ = ∑ k : Fin d, ∑ c : Fin C, w c * (v c k) ^ 2 := Finset.sum_comm
    have hR :
        ∑ c : Fin C, w c * ∑ k : Fin d, ((v c - vbar) k) ^ 2 =
          ∑ k : Fin d, ∑ c : Fin C, w c * (v c k - vbar k) ^ 2 := by
      calc
        ∑ c : Fin C, w c * ∑ k : Fin d, ((v c - vbar) k) ^ 2
            = ∑ c : Fin C, ∑ k : Fin d, w c * (v c k - vbar k) ^ 2 :=
              Finset.sum_congr rfl fun c _ => by
                rw [Finset.mul_sum]
                rfl
        _ = ∑ k : Fin d, ∑ c : Fin C, w c * (v c k - vbar k) ^ 2 := Finset.sum_comm
    rw [hL, hR]
    exact Finset.sum_congr rfl fun k _ => h1d k
  have hnonneg : 0 ≤ ∑ c : Fin C, w c * sqNormD (v c - vbar) :=
    Finset.sum_nonneg fun c _ => mul_nonneg (hw_nonneg c) (sqNormD_nonneg _)
  have hiff_mean :
      (∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar = 0 ↔
        ∀ c : Fin C, 0 < w c → v c = vbar := by
    rw [hvar, Finset.sum_eq_zero_iff_of_nonneg (fun c _ => mul_nonneg (hw_nonneg c) (sqNormD_nonneg _))]
    constructor
    · intro hzero c hwc
      have hterm := hzero c (Finset.mem_univ c)
      rcases mul_eq_zero.mp hterm with h0 | hsq0
      · linarith
      · exact sub_eq_zero.mp ((sqNormD_eq_zero_iff _).mp hsq0)
    · intro hall c _
      rcases eq_or_lt_of_le (hw_nonneg c) with h0 | hpos
      · rw [← h0, zero_mul]
      · rw [hall c hpos, sub_self, (sqNormD_eq_zero_iff 0).mpr rfl, mul_zero]
  have hiff_pair :
      (∑ c : Fin C, w c * sqNormD (v c)) - sqNormD vbar = 0 ↔
        ∀ c₁ c₂ : Fin C, 0 < w c₁ → 0 < w c₂ → v c₁ = v c₂ := by
    rw [hiff_mean]
    constructor
    · intro hmean c₁ c₂ h1 h2
      rw [hmean c₁ h1, hmean c₂ h2]
    · intro hpair c hwc
      have hvbar_eq : vbar = v c := by
        funext k
        change ∑ c' : Fin C, w c' * v c' k = v c k
        have hterm : ∀ c' : Fin C, w c' * v c' k = w c' * v c k := by
          intro c'
          rcases eq_or_lt_of_le (hw_nonneg c') with h0 | hpos
          · rw [← h0, zero_mul, zero_mul]
          · rw [hpair c' c hpos hwc]
        simp_rw [hterm]
        rw [← Finset.sum_mul, hw_sum, one_mul]
      exact hvbar_eq.symm
  exact ⟨hvar, hnonneg, hiff_mean, hiff_pair⟩

/-- **Theorem 3f — Jensen Squared-Norm Inequality for Boltzmann Conformer Ensembles.**
Under probability-simplex weights `w` (`∀ c, 0 ≤ w c`, `∑ c, w c = 1`),
`‖∑ c, w c • v c‖₂² ≤ ∑ c, w c * ‖v c‖₂²`. -/
theorem boltzmannEnsemble_jensen_norm_sq {C d : ℕ}
    (w : Fin C → ℝ) (v : Fin C → (Fin d → ℝ))
    (hw_nonneg : ∀ c : Fin C, 0 ≤ w c) (hw_sum : ∑ c : Fin C, w c = 1) :
    sqNormD (boltzmannMean w v) ≤ ∑ c : Fin C, w c * sqNormD (v c) := by
  have ⟨hvar, hnonneg, _, _⟩ := boltzmannEnsemble_variance_identity w v hw_nonneg hw_sum
  linarith

/-- **Theorem 3g — General Finite-Sample PSD Kernel Conformational Variance Nonnegativity.**
For ANY finite-sample PSD kernel `K : α → α → ℝ` (`IsPSDKernel K`) and probability-simplex weights
`w` (`∀ c, 0 ≤ w c`, `∑ c, w c = 1`):
`(∑ c, w c * K(X c, X c)) - (∑ c, ∑ c', w c * w c' * K(X c, X c'))
  = (1 / 2) * ∑ c, ∑ c', w c * w c' * (K(X c, X c) - 2 * K(X c, X c') + K(X c', X c')) ≥ 0`,
and hence `∑ c, ∑ c', w c * w c' * K(X c, X c') ≤ ∑ c, w c * K(X c, X c)`. -/
theorem boltzmannEnsemble_rkhs_variance_nonneg {C : ℕ} {α : Type*}
    {K : α → α → ℝ} (hK : IsPSDKernel K)
    (X : Fin C → α) (w : Fin C → ℝ)
    (hw_nonneg : ∀ c : Fin C, 0 ≤ w c) (hw_sum : ∑ c : Fin C, w c = 1) :
    ((∑ c : Fin C, w c * K (X c) (X c)) -
      (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) =
      (1 / 2 : ℝ) * ∑ c : Fin C, ∑ c' : Fin C,
        w c * w c' * (K (X c) (X c) - 2 * K (X c) (X c') + K (X c') (X c'))) ∧
    0 ≤ (∑ c : Fin C, w c * K (X c) (X c)) -
      (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) ∧
    (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) ≤
      ∑ c : Fin C, w c * K (X c) (X c) := by
  have hpair_nonneg : ∀ c c' : Fin C,
      0 ≤ K (X c) (X c) - 2 * K (X c) (X c') + K (X c') (X c') := by
    intro c c'
    have hG := hK 2 ![X c, X c']
    have hq := hG.dotProduct_mulVec_nonneg ![1, -1]
    have hsym := hK.symm (X c') (X c)
    simp only [dotProduct, mulVec, Matrix.of_apply, star_trivial, Fin.sum_univ_two,
      Matrix.cons_val_zero, Matrix.cons_val_one, hsym] at hq
    linarith
  have hident :
      (∑ c : Fin C, w c * K (X c) (X c)) -
        (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) =
        (1 / 2 : ℝ) * ∑ c : Fin C, ∑ c' : Fin C,
          w c * w c' * (K (X c) (X c) - 2 * K (X c) (X c') + K (X c') (X c')) := by
    have hA :
        (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c)) =
          ∑ c : Fin C, w c * K (X c) (X c) := by
      refine Finset.sum_congr rfl fun c _ => ?_
      calc
        ∑ c' : Fin C, w c * w c' * K (X c) (X c)
            = (∑ c' : Fin C, w c') * (w c * K (X c) (X c)) := by
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun c' _ => by ring
        _ = w c * K (X c) (X c) := by rw [hw_sum, one_mul]
    have hB :
        (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c') (X c')) =
          ∑ c' : Fin C, w c' * K (X c') (X c') := by
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun c' _ => ?_
      calc
        ∑ c : Fin C, w c * w c' * K (X c') (X c')
            = (∑ c : Fin C, w c) * (w c' * K (X c') (X c')) := by
              rw [Finset.sum_mul]
              refine Finset.sum_congr rfl fun c _ => by ring
        _ = w c' * K (X c') (X c') := by rw [hw_sum, one_mul]
    have hexp :
        (∑ c : Fin C, ∑ c' : Fin C,
          w c * w c' * (K (X c) (X c) - 2 * K (X c) (X c') + K (X c') (X c'))) =
          (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c)) -
          2 * (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) +
          (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c') (X c')) := by
      have hterm : ∀ c c' : Fin C,
          w c * w c' * (K (X c) (X c) - 2 * K (X c) (X c') + K (X c') (X c')) =
            w c * w c' * K (X c) (X c) - 2 * (w c * w c' * K (X c) (X c')) +
            w c * w c' * K (X c') (X c') := fun c c' => by ring
      simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
    rw [hexp, hA, hB]
    ring
  have hnonneg :
      0 ≤ (∑ c : Fin C, w c * K (X c) (X c)) -
        (∑ c : Fin C, ∑ c' : Fin C, w c * w c' * K (X c) (X c')) := by
    rw [hident]
    exact mul_nonneg (by norm_num) (Finset.sum_nonneg fun c _ => Finset.sum_nonneg fun c' _ =>
      mul_nonneg (mul_nonneg (hw_nonneg c) (hw_nonneg c')) (hpair_nonneg c c'))
  exact ⟨hident, hnonneg, by linarith⟩

/-- **Theorem 3h — End-to-End Gibbs–Boltzmann Ensemble PSD, Shift Invariance, Bounds & Variance Gap.**
Instantiates `boltzmannEnsembleKernel` directly with `boltzmannWeights (E i) β` on a cohort of `N`
nonempty conformer ensembles (`∀ i, 0 < C i`) for any `IsPSDKernel K`:
1. The Gibbs-weighted ensemble matrix is `PosSemidef`;
2. Shifting each molecule `i`'s conformer energies by any constant `Δ i` leaves the ensemble matrix
   identically invariant;
3. Any conformer-pair bounds `a ≤ K (X i c) (X j c') ≤ b` are preserved by the ensemble matrix;
4. Each molecule's ensemble self-kernel is bounded above by its Gibbs-average conformer self-kernel:
   `K_gibbs i i ≤ ∑ c, boltzmannWeights (E i) β c * K (X i c) (X i c)`. -/
theorem boltzmannGibbsEnsemble_posSemidef_and_bounds {N : ℕ} {α : Type*}
    {K : α → α → ℝ} (hK : IsPSDKernel K)
    (C : Fin N → ℕ) (hC : ∀ i : Fin N, 0 < C i)
    (X : ∀ i : Fin N, Fin (C i) → α)
    (E : ∀ i : Fin N, Fin (C i) → ℝ) (β : ℝ) :
    (boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (E i) β)).PosSemidef ∧
    (∀ Δ : Fin N → ℝ,
      boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (fun c => E i c + Δ i) β) =
        boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (E i) β)) ∧
    (∀ a b : ℝ,
      (∀ (i j : Fin N) (c : Fin (C i)) (c' : Fin (C j)),
        a ≤ K (X i c) (X j c') ∧ K (X i c) (X j c') ≤ b) →
      ∀ i j : Fin N,
        a ≤ boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (E i) β) i j ∧
        boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (E i) β) i j ≤ b) ∧
    (∀ i : Fin N,
      boltzmannEnsembleKernel K C X (fun i => boltzmannWeights (E i) β) i i ≤
        ∑ c : Fin (C i), boltzmannWeights (E i) β c * K (X i c) (X i c)) := by
  have hw_nonneg : ∀ (i : Fin N) (c : Fin (C i)), 0 ≤ boltzmannWeights (E i) β c :=
    fun i c => ((boltzmannWeights_simplex (hC i) (E i) β).1 c).le
  have hw_sum : ∀ i : Fin N, ∑ c : Fin (C i), boltzmannWeights (E i) β c = 1 :=
    fun i => (boltzmannWeights_simplex (hC i) (E i) β).2
  refine ⟨boltzmannEnsembleKernel_posSemidef hK C X _, ?_, ?_, ?_⟩
  · intro Δ
    have hshift :
        (fun i => boltzmannWeights (fun c => E i c + Δ i) β) =
          (fun i => boltzmannWeights (E i) β) := by
      funext i
      exact boltzmannWeights_energy_shift_invariant (E i) β (Δ i)
    rw [hshift]
  · intro a b hab
    exact boltzmannEnsembleKernel_bounds K a b C X hab _ hw_nonneg hw_sum
  · intro i
    have hvar := boltzmannEnsemble_rkhs_variance_nonneg hK (X i) (boltzmannWeights (E i) β)
      (hw_nonneg i) (hw_sum i)
    simpa [boltzmannEnsembleKernel, rconvKernel] using hvar.2.2

end TheoremFamily3

/-! ## 4. Theorem Family 4 — Exact Kabsch / Procrustes `SO(3)` Trace Identity,
Optimal Translation Centering & Left-Right `SE(3)` Alignment Invariance -/

section TheoremFamily4

/-- Weighted Kabsch cross-covariance matrix `H = ∑_i w_i x_i y_iᵀ ∈ ℝ^{3 × 3}`. -/
def kabschCrossCov {N : ℕ} (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ)) :
    Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun r c => ∑ i : Fin N, w i * x i r * y i c

/-- Weighted rotational squared-distance alignment error `∑_i w_i ‖x_i - R *ᵥ y_i‖₂²`. -/
def kabschWeightedSqDist {N : ℕ} (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    (R : Matrix (Fin 3) (Fin 3) ℝ) : ℝ :=
  ∑ i : Fin N, w i * sqDist3 (x i) (R *ᵥ y i)

/-- Weighted full `SE(3)` squared-distance alignment error `∑_i w_i ‖x_i - (R *ᵥ y_i + t)‖₂²`. -/
def kabschSE3SqDist {N : ℕ} (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ) : ℝ :=
  ∑ i : Fin N, w i * sqDist3 (x i) (R *ᵥ y i + t)

/-- Image set of `SO(3)` rotational alignment errors for `(w, x, y)`. -/
def kabschSO3ErrorSet {N : ℕ} (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ)) : Set ℝ :=
  { e : ℝ | ∃ R : Matrix (Fin 3) (Fin 3) ℝ,
    R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 ∧ kabschWeightedSqDist w x y R = e }

/-- Image set of `SE(3)` rigid-body alignment errors for `(w, x, y)`. -/
def kabschSE3ErrorSet {N : ℕ} (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ)) : Set ℝ :=
  { e : ℝ | ∃ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
    R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 ∧ kabschSE3SqDist w x y R t = e }

/-- **Theorem 4a — Exact Kabsch / Procrustes `O(3)` Trace Identity.**
For every orthogonal matrix `R ∈ O(3)` and arbitrary real weights `w : Fin N → ℝ`,
`∑ i, w i * ‖x i - R *ᵥ y i‖₂² = ∑ i, w i * ‖x i‖₂² + ∑ i, w i * ‖y i‖₂² - 2 * trace (Rᵀ * H)`,
where `H = kabschCrossCov w x y`. -/
theorem kabsch_weighted_sqDist_trace_identity {N : ℕ}
    (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    {R : Matrix (Fin 3) (Fin 3) ℝ} (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) :
    kabschWeightedSqDist w x y R =
      (∑ i : Fin N, w i * sqNorm3 (x i)) +
      (∑ i : Fin N, w i * sqNorm3 (y i)) -
      2 * Matrix.trace (Rᵀ * kabschCrossCov w x y) := by
  have htrace :
      Matrix.trace (Rᵀ * kabschCrossCov w x y) =
        ∑ i : Fin N, w i * (x i ⬝ᵥ (R *ᵥ y i)) := by
    simp only [Matrix.trace, Matrix.diag, Matrix.mul_apply, Matrix.transpose_apply,
      kabschCrossCov, Matrix.of_apply, dotProduct, Matrix.mulVec]
    calc
      ∑ a : Fin 3, ∑ b : Fin 3, R b a * ∑ i : Fin N, w i * x i b * y i a
          = ∑ a : Fin 3, ∑ b : Fin 3, ∑ i : Fin N, w i * (x i b * (R b a * y i a)) := by
            refine Finset.sum_congr rfl fun a _ => Finset.sum_congr rfl fun b _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun i _ => by ring
      _ = ∑ a : Fin 3, ∑ i : Fin N, ∑ b : Fin 3, w i * (x i b * (R b a * y i a)) :=
            Finset.sum_congr rfl fun a _ => Finset.sum_comm
      _ = ∑ i : Fin N, ∑ a : Fin 3, ∑ b : Fin 3, w i * (x i b * (R b a * y i a)) :=
            Finset.sum_comm
      _ = ∑ i : Fin N, ∑ b : Fin 3, ∑ a : Fin 3, w i * (x i b * (R b a * y i a)) :=
            Finset.sum_congr rfl fun i _ => Finset.sum_comm
      _ = ∑ i : Fin N, w i * ∑ b : Fin 3, x i b * ∑ a : Fin 3, R b a * y i a := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun b _ => ?_
            rw [Finset.mul_sum, Finset.mul_sum]
  have hpoint : ∀ i : Fin N,
      sqDist3 (x i) (R *ᵥ y i) =
        sqNorm3 (x i) + sqNorm3 (y i) - 2 * (x i ⬝ᵥ (R *ᵥ y i)) := by
    intro i
    have hRy := sqNorm3_orth_invariant hR (y i)
    rw [← hRy]
    unfold sqDist3
    rw [sqNorm3_eq_dotProduct, sqNorm3_eq_dotProduct, sqNorm3_eq_dotProduct,
      sub_dotProduct, dotProduct_sub, dotProduct_sub, dotProduct_comm (R *ᵥ y i) (x i)]
    ring
  unfold kabschWeightedSqDist
  simp_rw [hpoint]
  have hexp :
      (∑ i : Fin N, w i * (sqNorm3 (x i) + sqNorm3 (y i) - 2 * (x i ⬝ᵥ (R *ᵥ y i)))) =
        (∑ i : Fin N, w i * sqNorm3 (x i)) +
        (∑ i : Fin N, w i * sqNorm3 (y i)) -
        2 * (∑ i : Fin N, w i * (x i ⬝ᵥ (R *ᵥ y i))) := by
    have hterm : ∀ i : Fin N,
        w i * (sqNorm3 (x i) + sqNorm3 (y i) - 2 * (x i ⬝ᵥ (R *ᵥ y i))) =
          w i * sqNorm3 (x i) + w i * sqNorm3 (y i) - 2 * (w i * (x i ⬝ᵥ (R *ᵥ y i))) := by
      intro i; ring
    simp_rw [hterm, Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
  rw [hexp, htrace]

/-- **Theorem 4b — Exact Kabsch Optimal Translation Centering (Parallel-Axis Decomposition).**
For any nonzero total weight `∑ i, w i ≠ 0`, any `3 × 3` matrix `R`, and any translation `t ∈ ℝ³`,
let `xbar = com3 x w`, `ybar = com3 y w`, and `t* = xbar - R *ᵥ ybar`. Then:
1. Exact decomposition:
   `kabschSE3SqDist w x y R t = kabschWeightedSqDist w (fun i => x i - xbar) (fun i => y i - ybar) R + (∑ i, w i) * sqDist3 t t*`;
2. Whenever `0 < ∑ i, w i`, `kabschSE3SqDist w x y R t* ≤ kabschSE3SqDist w x y R t` for all `t`,
   with equality if and only if `t = t*`. -/
theorem kabsch_optimal_translation {N : ℕ}
    (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    (hw_ne : ∑ i : Fin N, w i ≠ 0)
    (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ) :
    let xbar := com3 x w
    let ybar := com3 y w
    let tStar := xbar - R *ᵥ ybar
    kabschSE3SqDist w x y R t =
      kabschWeightedSqDist w (fun i => x i - xbar) (fun i => y i - ybar) R +
        (∑ i : Fin N, w i) * sqDist3 t tStar ∧
    (0 < ∑ i : Fin N, w i →
      kabschSE3SqDist w x y R tStar ≤ kabschSE3SqDist w x y R t ∧
      (kabschSE3SqDist w x y R t = kabschSE3SqDist w x y R tStar ↔ t = tStar)) := by
  intro xbar ybar tStar
  have hzero_x : ∀ k : Fin 3, ∑ i : Fin N, w i * (x i k - xbar k) = 0 := by
    intro k
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, xbar, com3]
    rw [mul_div_cancel₀ _ hw_ne, sub_self]
  have hzero_y : ∀ k : Fin 3, ∑ i : Fin N, w i * (y i k - ybar k) = 0 := by
    intro k
    simp only [mul_sub, Finset.sum_sub_distrib, ← Finset.sum_mul, ybar, com3]
    rw [mul_div_cancel₀ _ hw_ne, sub_self]
  have hzero_Ry : ∀ k : Fin 3, ∑ i : Fin N, w i * (R *ᵥ (y i - ybar)) k = 0 := by
    intro k
    simp only [Matrix.mulVec, dotProduct, Pi.sub_apply]
    calc
      ∑ i : Fin N, w i * ∑ j : Fin 3, R k j * (y i j - ybar j)
          = ∑ i : Fin N, ∑ j : Fin 3, R k j * (w i * (y i j - ybar j)) := by
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.mul_sum]
            refine Finset.sum_congr rfl fun j _ => by ring
      _ = ∑ j : Fin 3, R k j * ∑ i : Fin N, w i * (y i j - ybar j) := by
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun j _ => (Finset.mul_sum _ _ _).symm
      _ = 0 := by
            simp [hzero_y]
  have hdecomp :
      kabschSE3SqDist w x y R t =
        kabschWeightedSqDist w (fun i => x i - xbar) (fun i => y i - ybar) R +
          (∑ i : Fin N, w i) * sqDist3 t tStar := by
    let δ : Fin 3 → ℝ := t - tStar
    have hsplit : ∀ i : Fin N,
        x i - (R *ᵥ y i + t) = ((x i - xbar) - R *ᵥ (y i - ybar)) - δ := by
      intro i
      funext k
      simp only [δ, tStar, Pi.sub_apply, Pi.add_apply, Matrix.mulVec_sub]
      ring
    unfold kabschSE3SqDist kabschWeightedSqDist sqDist3
    simp_rw [hsplit]
    have hcoord : ∀ k : Fin 3,
        ∑ i : Fin N, w i * (((x i - xbar) k - (R *ᵥ (y i - ybar)) k) - δ k) ^ 2 =
          (∑ i : Fin N, w i * ((x i - xbar) k - (R *ᵥ (y i - ybar)) k) ^ 2) +
            (∑ i : Fin N, w i) * (δ k) ^ 2 := by
      intro k
      have hterm : ∀ i : Fin N,
          w i * (((x i - xbar) k - (R *ᵥ (y i - ybar)) k) - δ k) ^ 2 =
            w i * ((x i - xbar) k - (R *ᵥ (y i - ybar)) k) ^ 2 -
            2 * δ k * (w i * (x i k - xbar k)) +
            2 * δ k * (w i * (R *ᵥ (y i - ybar)) k) +
            w i * (δ k) ^ 2 := by
        intro i
        simp only [Pi.sub_apply]
        ring
      simp_rw [hterm, Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum,
        ← Finset.sum_mul, hzero_x k, hzero_Ry k]
      ring
    unfold sqNorm3
    calc
      ∑ i : Fin N, w i * ∑ k : Fin 3, (((x i - xbar) - R *ᵥ (y i - ybar) - δ) k) ^ 2
          = ∑ k : Fin 3, ∑ i : Fin N,
              w i * (((x i - xbar) k - (R *ᵥ (y i - ybar)) k) - δ k) ^ 2 := by
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun k _ => ?_
            simp only [Finset.mul_sum]
            rfl
      _ = ∑ k : Fin 3,
            ((∑ i : Fin N, w i * ((x i - xbar) k - (R *ᵥ (y i - ybar)) k) ^ 2) +
              (∑ i : Fin N, w i) * (δ k) ^ 2) :=
            Finset.sum_congr rfl fun k _ => hcoord k
      _ = (∑ i : Fin N, w i * ∑ k : Fin 3, (((x i - xbar) - R *ᵥ (y i - ybar)) k) ^ 2) +
            (∑ i : Fin N, w i) * ∑ k : Fin 3, ((t - tStar) k) ^ 2 := by
            rw [Finset.sum_add_distrib, ← Finset.mul_sum]
            congr 1
            rw [Finset.sum_comm]
            refine Finset.sum_congr rfl fun i _ => ?_
            rw [Finset.mul_sum]
            rfl
  refine ⟨hdecomp, ?_⟩
  intro hw_pos
  have hstar_val :
      kabschSE3SqDist w x y R tStar =
        kabschWeightedSqDist w (fun i => x i - xbar) (fun i => y i - ybar) R := by
    have hsplit0 : ∀ i : Fin N,
        x i - (R *ᵥ y i + tStar) = (x i - xbar) - R *ᵥ (y i - ybar) := by
      intro i
      funext k
      simp only [tStar, Pi.sub_apply, Pi.add_apply, Matrix.mulVec_sub]
      ring
    unfold kabschSE3SqDist kabschWeightedSqDist sqDist3
    refine Finset.sum_congr rfl fun i _ => by rw [hsplit0 i]
  rw [hdecomp, hstar_val]
  refine ⟨by linarith [mul_nonneg hw_pos.le (sqDist3_nonneg t tStar)], ?_⟩
  constructor
  · intro heq
    have hmul0 : (∑ i : Fin N, w i) * sqDist3 t tStar = 0 := by linarith
    rcases mul_eq_zero.mp hmul0 with h0 | hd0
    · linarith
    · exact sub_eq_zero.mp ((sqNorm3_eq_zero_iff _).mp hd0)
  · rintro rfl
    rw [sqDist3_self, mul_zero, add_zero]

/-- **Theorem 4c — Exact Bilinear Equivariance of the Kabsch Cross-Covariance Matrix.**
For ANY `3 × 3` real matrices `U, V`,
`kabschCrossCov w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) = U * kabschCrossCov w x y * Vᵀ`. -/
theorem kabsch_crossCov_equivariant {N : ℕ}
    (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    (U V : Matrix (Fin 3) (Fin 3) ℝ) :
    kabschCrossCov w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) =
      U * kabschCrossCov w x y * Vᵀ := by
  ext r c
  simp only [kabschCrossCov, Matrix.of_apply, Matrix.mul_apply, Matrix.transpose_apply,
    Matrix.mulVec, dotProduct]
  calc
    ∑ i : Fin N, w i * (∑ a : Fin 3, U r a * x i a) * (∑ b : Fin 3, V c b * y i b)
        = ∑ i : Fin N, ∑ b : Fin 3, ∑ a : Fin 3, w i * (U r a * x i a) * (V c b * y i b) := by
          refine Finset.sum_congr rfl fun i _ => ?_
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun b _ => ?_
          rw [Finset.mul_sum, Finset.sum_mul]
    _ = ∑ b : Fin 3, ∑ i : Fin N, ∑ a : Fin 3, w i * (U r a * x i a) * (V c b * y i b) :=
          Finset.sum_comm
    _ = ∑ b : Fin 3, ∑ a : Fin 3, ∑ i : Fin N, w i * (U r a * x i a) * (V c b * y i b) :=
          Finset.sum_congr rfl fun b _ => Finset.sum_comm
    _ = ∑ b : Fin 3, (∑ a : Fin 3, U r a * ∑ i : Fin N, w i * x i a * y i b) * V c b := by
          refine Finset.sum_congr rfl fun b _ => ?_
          rw [Finset.sum_mul]
          refine Finset.sum_congr rfl fun a _ => ?_
          rw [Finset.mul_sum, Finset.sum_mul]
          refine Finset.sum_congr rfl fun i _ => by ring

private lemma so3_conj_mem {U V R : Matrix (Fin 3) (Fin 3) ℝ}
    (hU : U ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hUdet : U.det = 1)
    (hV : V ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hVdet : V.det = 1)
    (hR : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hRdet : R.det = 1) :
    U * R * Vᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ (U * R * Vᵀ).det = 1 := by
  have horth : U * R * Vᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    calc
      (U * R * Vᵀ)ᵀ * (U * R * Vᵀ)
          = V * Rᵀ * Uᵀ * (U * R * Vᵀ) := by simp [Matrix.transpose_mul, Matrix.mul_assoc]
      _ = V * Rᵀ * (Uᵀ * U) * R * Vᵀ := by simp only [Matrix.mul_assoc]
      _ = V * (Rᵀ * R) * Vᵀ := by rw [orth_transpose_mul hU, Matrix.mul_one]; simp only [Matrix.mul_assoc]
      _ = V * Vᵀ := by rw [orth_transpose_mul hR, Matrix.mul_one]
      _ = 1 := orth_mul_transpose hV
  have hdet : (U * R * Vᵀ).det = 1 := by
    simp [Matrix.det_mul, Matrix.det_transpose, hUdet, hRdet, hVdet]
  exact ⟨horth, hdet⟩

/-- **Theorem 4d — Exact Left-Right `SO(3)` Equivariance & Infimum-Error Invariance of Kabsch Alignment.**
For independent proper rotations `U, V ∈ SO(3)` transforming point clouds `x ↦ U *ᵥ x` and `y ↦ V *ᵥ y`:
1. Conjugation `R ↦ U * R * Vᵀ` preserves `SO(3)`;
2. Pointwise alignment error is identically invariant:
   `kabschWeightedSqDist w (U *ᵥ x) (V *ᵥ y) (U * R * Vᵀ) = kabschWeightedSqDist w x y R`;
3. The Kabsch trace objective is identically invariant:
   `trace ((U * R * Vᵀ)ᵀ * kabschCrossCov w (U *ᵥ x) (V *ᵥ y)) = trace (Rᵀ * kabschCrossCov w x y)`;
4. The `SO(3)` error image sets are nonempty and coincide identically;
5. Under nonnegative weights `∀ i, 0 ≤ w i`, the `SO(3)` error set is `BddBelow` (by `0`) and its
   infimum `sInf` is identically invariant;
6. Any candidate `Rstar` achieves the `SO(3)` lower bound on `(x, y)` if and only if
   `U * Rstar * Vᵀ` achieves the `SO(3)` lower bound on `(U *ᵥ x, V *ᵥ y)`. -/
theorem kabsch_so3_invariance_left_right {N : ℕ}
    (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    {U V : Matrix (Fin 3) (Fin 3) ℝ}
    (hU : U ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hUdet : U.det = 1)
    (hV : V ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hVdet : V.det = 1) :
    (∀ R : Matrix (Fin 3) (Fin 3) ℝ,
      R ∈ Matrix.orthogonalGroup (Fin 3) ℝ → R.det = 1 →
      U * R * Vᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ (U * R * Vᵀ).det = 1) ∧
    (∀ R : Matrix (Fin 3) (Fin 3) ℝ,
      kabschWeightedSqDist w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) (U * R * Vᵀ) =
        kabschWeightedSqDist w x y R) ∧
    (∀ R : Matrix (Fin 3) (Fin 3) ℝ,
      Matrix.trace ((U * R * Vᵀ)ᵀ * kabschCrossCov w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i)) =
        Matrix.trace (Rᵀ * kabschCrossCov w x y)) ∧
    (kabschSO3ErrorSet w x y).Nonempty ∧
    kabschSO3ErrorSet w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) = kabschSO3ErrorSet w x y ∧
    ((∀ i : Fin N, 0 ≤ w i) →
      BddBelow (kabschSO3ErrorSet w x y) ∧
      sInf (kabschSO3ErrorSet w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i)) =
        sInf (kabschSO3ErrorSet w x y)) ∧
    (∀ Rstar : Matrix (Fin 3) (Fin 3) ℝ,
      (∀ R : Matrix (Fin 3) (Fin 3) ℝ, R ∈ Matrix.orthogonalGroup (Fin 3) ℝ → R.det = 1 →
        kabschWeightedSqDist w x y Rstar ≤ kabschWeightedSqDist w x y R) ↔
      (∀ R' : Matrix (Fin 3) (Fin 3) ℝ, R' ∈ Matrix.orthogonalGroup (Fin 3) ℝ → R'.det = 1 →
        kabschWeightedSqDist w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) (U * Rstar * Vᵀ) ≤
          kabschWeightedSqDist w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) R')) := by
  have hUt : Uᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    simpa [Matrix.transpose_transpose] using orth_mul_transpose hU
  have hVt : Vᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    simpa [Matrix.transpose_transpose] using orth_mul_transpose hV
  have hUtdet : Uᵀ.det = 1 := by simp [Matrix.det_transpose, hUdet]
  have hVtdet : Vᵀ.det = 1 := by simp [Matrix.det_transpose, hVdet]
  have hobj : ∀ R : Matrix (Fin 3) (Fin 3) ℝ,
      kabschWeightedSqDist w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) (U * R * Vᵀ) =
        kabschWeightedSqDist w x y R := by
    intro R
    unfold kabschWeightedSqDist
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 1
    have hmul : (U * R * Vᵀ) *ᵥ (V *ᵥ y i) = U *ᵥ (R *ᵥ y i) := by
      rw [Matrix.mulVec_mulVec, Matrix.mul_assoc U R Vᵀ, Matrix.mul_assoc U (R * Vᵀ) V,
        Matrix.mul_assoc R Vᵀ V, orth_transpose_mul hV, Matrix.mul_one, ← Matrix.mulVec_mulVec]
    rw [hmul]
    have hinv := sqDist3_orth_translate_invariant hU 0 (x i) (R *ᵥ y i)
    simpa using hinv
  have htr : ∀ R : Matrix (Fin 3) (Fin 3) ℝ,
      Matrix.trace ((U * R * Vᵀ)ᵀ * kabschCrossCov w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i)) =
        Matrix.trace (Rᵀ * kabschCrossCov w x y) := by
    intro R
    rw [kabsch_crossCov_equivariant]
    have hmat :
        (U * R * Vᵀ)ᵀ * (U * kabschCrossCov w x y * Vᵀ) =
          V * (Rᵀ * kabschCrossCov w x y) * Vᵀ := by
      calc
        (U * R * Vᵀ)ᵀ * (U * kabschCrossCov w x y * Vᵀ)
            = V * Rᵀ * Uᵀ * (U * kabschCrossCov w x y * Vᵀ) := by
              simp [Matrix.transpose_mul, Matrix.mul_assoc]
        _ = V * Rᵀ * (Uᵀ * U) * kabschCrossCov w x y * Vᵀ := by simp only [Matrix.mul_assoc]
        _ = V * (Rᵀ * kabschCrossCov w x y) * Vᵀ := by
              rw [orth_transpose_mul hU, Matrix.mul_one]; simp only [Matrix.mul_assoc]
    rw [hmat, Matrix.trace_mul_cycle, orth_transpose_mul hV, Matrix.one_mul]
  have hnonempty : (kabschSO3ErrorSet w x y).Nonempty := by
    refine ⟨kabschWeightedSqDist w x y 1, 1, ?_, Matrix.det_one, rfl⟩
    rw [Matrix.mem_orthogonalGroup_iff']
    simp
  have hset :
      kabschSO3ErrorSet w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i) = kabschSO3ErrorSet w x y := by
    ext e
    constructor
    · rintro ⟨R', hR', hR'det, rfl⟩
      let R : Matrix (Fin 3) (Fin 3) ℝ := Uᵀ * R' * V
      have hR_mem : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 := by
        simpa [R, Matrix.transpose_transpose] using so3_conj_mem hUt hUtdet hVt hVtdet hR' hR'det
      have hback : U * R * Vᵀ = R' := by
        simp only [R, Matrix.mul_assoc]
        rw [← Matrix.mul_assoc U Uᵀ, orth_mul_transpose hU, Matrix.one_mul,
          orth_mul_transpose hV, Matrix.mul_one]
      refine ⟨R, hR_mem.1, hR_mem.2, ?_⟩
      rw [← hobj R, hback]
    · rintro ⟨R, hR, hRdet, rfl⟩
      have hconj := so3_conj_mem hU hUdet hV hVdet hR hRdet
      exact ⟨U * R * Vᵀ, hconj.1, hconj.2, hobj R⟩
  have hinf :
      (∀ i : Fin N, 0 ≤ w i) →
        BddBelow (kabschSO3ErrorSet w x y) ∧
        sInf (kabschSO3ErrorSet w (fun i => U *ᵥ x i) (fun i => V *ᵥ y i)) =
          sInf (kabschSO3ErrorSet w x y) := by
    intro hw
    refine ⟨⟨0, ?_⟩, congrArg sInf hset⟩
    rintro e ⟨R, _, _, rfl⟩
    exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sqDist3_nonneg _ _)
  refine ⟨fun R hR hRdet => so3_conj_mem hU hUdet hV hVdet hR hRdet,
    hobj, htr, hnonempty, hset, hinf, ?_⟩
  intro Rstar
  constructor
  · intro hmin R' hR' hR'det
    let R : Matrix (Fin 3) (Fin 3) ℝ := Uᵀ * R' * V
    have hR_mem : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 := by
      simpa [R, Matrix.transpose_transpose] using so3_conj_mem hUt hUtdet hVt hVtdet hR' hR'det
    have hback : U * R * Vᵀ = R' := by
      simp only [R, Matrix.mul_assoc]
      rw [← Matrix.mul_assoc U Uᵀ, orth_mul_transpose hU, Matrix.one_mul,
        orth_mul_transpose hV, Matrix.mul_one]
    rw [hobj Rstar, ← hback, hobj R]
    exact hmin R hR_mem.1 hR_mem.2
  · intro hmin' R hR hRdet
    have hconj := so3_conj_mem hU hUdet hV hVdet hR hRdet
    have h := hmin' (U * R * Vᵀ) hconj.1 hconj.2
    rwa [hobj Rstar, hobj R] at h

/-- **Theorem 4e — Full Independent Left-Right `SE(3)` Invariance of Kabsch Alignment Error Set,
Infimum & Minimizer Equivalence.**
For independent proper rigid motions `(U ∈ SO(3), t_x ∈ ℝ³)` on `x` and `(V ∈ SO(3), t_y ∈ ℝ³)` on
`y`:
1. The `SE(3)` error image sets are nonempty and coincide identically;
2. Under nonnegative weights `∀ i, 0 ≤ w i`, the `SE(3)` error set is `BddBelow` (by `0`) and its
   infimum `sInf` is identically invariant;
3. Any candidate `(Rstar, tstar)` achieves the `SE(3)` lower bound on `(x, y)` if and only if
   `(U * Rstar * Vᵀ, U *ᵥ tstar + t_x - (U * Rstar * Vᵀ) *ᵥ t_y)` achieves the `SE(3)` lower bound
   on `(U *ᵥ x + t_x, V *ᵥ y + t_y)`. -/
theorem kabsch_se3_min_error_invariant {N : ℕ}
    (w : Fin N → ℝ) (x y : Fin N → (Fin 3 → ℝ))
    {U V : Matrix (Fin 3) (Fin 3) ℝ}
    (hU : U ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hUdet : U.det = 1)
    (hV : V ∈ Matrix.orthogonalGroup (Fin 3) ℝ) (hVdet : V.det = 1)
    (t_x t_y : Fin 3 → ℝ) :
    (kabschSE3ErrorSet w x y).Nonempty ∧
    kabschSE3ErrorSet w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y) =
      kabschSE3ErrorSet w x y ∧
    ((∀ i : Fin N, 0 ≤ w i) →
      BddBelow (kabschSE3ErrorSet w x y) ∧
      sInf (kabschSE3ErrorSet w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y)) =
        sInf (kabschSE3ErrorSet w x y)) ∧
    (∀ (Rstar : Matrix (Fin 3) (Fin 3) ℝ) (tstar : Fin 3 → ℝ),
      (∀ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
        R ∈ Matrix.orthogonalGroup (Fin 3) ℝ → R.det = 1 →
        kabschSE3SqDist w x y Rstar tstar ≤ kabschSE3SqDist w x y R t) ↔
      (∀ (R' : Matrix (Fin 3) (Fin 3) ℝ) (t' : Fin 3 → ℝ),
        R' ∈ Matrix.orthogonalGroup (Fin 3) ℝ → R'.det = 1 →
        kabschSE3SqDist w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y)
          (U * Rstar * Vᵀ) (U *ᵥ tstar + t_x - (U * Rstar * Vᵀ) *ᵥ t_y) ≤
          kabschSE3SqDist w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y) R' t')) := by
  have hUt : Uᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    simpa [Matrix.transpose_transpose] using orth_mul_transpose hU
  have hVt : Vᵀ ∈ Matrix.orthogonalGroup (Fin 3) ℝ := by
    rw [Matrix.mem_orthogonalGroup_iff']
    simpa [Matrix.transpose_transpose] using orth_mul_transpose hV
  have hUtdet : Uᵀ.det = 1 := by simp [Matrix.det_transpose, hUdet]
  have hVtdet : Vᵀ.det = 1 := by simp [Matrix.det_transpose, hVdet]
  have hpoint : ∀ (R : Matrix (Fin 3) (Fin 3) ℝ) (t : Fin 3 → ℝ),
      kabschSE3SqDist w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y)
        (U * R * Vᵀ) (U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y) =
      kabschSE3SqDist w x y R t := by
    intro R t
    unfold kabschSE3SqDist
    refine Finset.sum_congr rfl fun i _ => ?_
    congr 1
    have harg :
        (U * R * Vᵀ) *ᵥ (V *ᵥ y i + t_y) + (U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y) =
          U *ᵥ (R *ᵥ y i + t) + t_x := by
      rw [Matrix.mulVec_add, Matrix.mulVec_add, Matrix.mulVec_mulVec, Matrix.mul_assoc U R Vᵀ,
        Matrix.mul_assoc U (R * Vᵀ) V, Matrix.mul_assoc R Vᵀ V, orth_transpose_mul hV,
        Matrix.mul_one, ← Matrix.mulVec_mulVec]
      funext k
      simp only [Pi.add_apply, Pi.sub_apply]
      ring
    rw [harg]
    exact sqDist3_orth_translate_invariant hU t_x (x i) (R *ᵥ y i + t)
  have hnonempty : (kabschSE3ErrorSet w x y).Nonempty := by
    refine ⟨kabschSE3SqDist w x y 1 0, 1, 0, ?_, Matrix.det_one, rfl⟩
    rw [Matrix.mem_orthogonalGroup_iff']
    simp
  have hset :
      kabschSE3ErrorSet w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y) =
        kabschSE3ErrorSet w x y := by
    ext e
    constructor
    · rintro ⟨R', t', hR', hR'det, rfl⟩
      let R : Matrix (Fin 3) (Fin 3) ℝ := Uᵀ * R' * V
      let t : Fin 3 → ℝ := Uᵀ *ᵥ (t' - t_x + R' *ᵥ t_y)
      have hR_mem : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 := by
        simpa [R, Matrix.transpose_transpose] using so3_conj_mem hUt hUtdet hVt hVtdet hR' hR'det
      have hbackR : U * R * Vᵀ = R' := by
        simp only [R, Matrix.mul_assoc]
        rw [← Matrix.mul_assoc U Uᵀ, orth_mul_transpose hU, Matrix.one_mul,
          orth_mul_transpose hV, Matrix.mul_one]
      have hbackT : U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y = t' := by
        rw [hbackR]
        simp only [t, Matrix.mulVec_mulVec, orth_mul_transpose hU, Matrix.one_mulVec]
        funext k
        simp only [Pi.add_apply, Pi.sub_apply]
        ring
      refine ⟨R, t, hR_mem.1, hR_mem.2, ?_⟩
      rw [← hpoint R t, hbackT, hbackR]
    · rintro ⟨R, t, hR, hRdet, rfl⟩
      have hconj := so3_conj_mem hU hUdet hV hVdet hR hRdet
      exact ⟨U * R * Vᵀ, U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y, hconj.1, hconj.2, hpoint R t⟩
  have hinf :
      (∀ i : Fin N, 0 ≤ w i) →
        BddBelow (kabschSE3ErrorSet w x y) ∧
        sInf (kabschSE3ErrorSet w (fun i => U *ᵥ x i + t_x) (fun i => V *ᵥ y i + t_y)) =
          sInf (kabschSE3ErrorSet w x y) := by
    intro hw
    refine ⟨⟨0, ?_⟩, congrArg sInf hset⟩
    rintro e ⟨R, t, _, _, rfl⟩
    exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sqDist3_nonneg _ _)
  refine ⟨hnonempty, hset, hinf, ?_⟩
  intro Rstar tstar
  constructor
  · intro hmin R' t' hR' hR'det
    let R : Matrix (Fin 3) (Fin 3) ℝ := Uᵀ * R' * V
    let t : Fin 3 → ℝ := Uᵀ *ᵥ (t' - t_x + R' *ᵥ t_y)
    have hR_mem : R ∈ Matrix.orthogonalGroup (Fin 3) ℝ ∧ R.det = 1 := by
      simpa [R, Matrix.transpose_transpose] using so3_conj_mem hUt hUtdet hVt hVtdet hR' hR'det
    have hbackR : U * R * Vᵀ = R' := by
      simp only [R, Matrix.mul_assoc]
      rw [← Matrix.mul_assoc U Uᵀ, orth_mul_transpose hU, Matrix.one_mul,
        orth_mul_transpose hV, Matrix.mul_one]
    have hbackT : U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y = t' := by
      rw [hbackR]
      simp only [t, Matrix.mulVec_mulVec, orth_mul_transpose hU, Matrix.one_mulVec]
      funext k
      simp only [Pi.add_apply, Pi.sub_apply]
      ring
    rw [hpoint Rstar tstar, ← hbackT, ← hbackR, hpoint R t]
    exact hmin R t hR_mem.1 hR_mem.2
  · intro hmin' R t hR hRdet
    have hconj := so3_conj_mem hU hUdet hV hVdet hR hRdet
    have h := hmin' (U * R * Vᵀ) (U *ᵥ t + t_x - (U * R * Vᵀ) *ᵥ t_y) hconj.1 hconj.2
    rwa [hpoint Rstar tstar, hpoint R t] at h

/-- **Theorem 4f — Bridge: Darboux Local-Frame Discrepancy Equals an Exact `SE(3)` Alignment Error
and Upper-Bounds Optimal Kabsch `SE(3)` Infimum Error.**
For any nonnegative weights `∀ i, 0 ≤ w i` and any two non-collinear anchor triples
`(a₀, a₁, a₂)` and `(b₀, b₁, b₂)` with `R_AB = F_A * F_Bᵀ ∈ SO(3)` and
`t_AB = triCentroid a₀ a₁ a₂ - R_AB *ᵥ triCentroid b₀ b₁ b₂`:
1. `∑ i, w i * sqDist3 (darbouxLocalCoords a (x i)) (darbouxLocalCoords b (y i))
     = kabschSE3SqDist w x y R_AB t_AB`;
2. `sInf (kabschSE3ErrorSet w x y)
     ≤ ∑ i, w i * sqDist3 (darbouxLocalCoords a (x i)) (darbouxLocalCoords b (y i))`. -/
theorem kabsch_darboux_alignment_upper_bound {N : ℕ}
    (w : Fin N → ℝ) (hw : ∀ i : Fin N, 0 ≤ w i)
    (x y : Fin N → (Fin 3 → ℝ))
    {a₀ a₁ a₂ b₀ b₁ b₂ : Fin 3 → ℝ}
    (ha : NonCollinear3 a₀ a₁ a₂) (hb : NonCollinear3 b₀ b₁ b₂) :
    let R_AB := darbouxFrame a₀ a₁ a₂ * (darbouxFrame b₀ b₁ b₂)ᵀ
    let t_AB := triCentroid a₀ a₁ a₂ - R_AB *ᵥ triCentroid b₀ b₁ b₂
    (∑ i : Fin N, w i * sqDist3 (darbouxLocalCoords a₀ a₁ a₂ (x i))
        (darbouxLocalCoords b₀ b₁ b₂ (y i))) =
      kabschSE3SqDist w x y R_AB t_AB ∧
    sInf (kabschSE3ErrorSet w x y) ≤
      ∑ i : Fin N, w i * sqDist3 (darbouxLocalCoords a₀ a₁ a₂ (x i))
        (darbouxLocalCoords b₀ b₁ b₂ (y i)) := by
  intro R_AB t_AB
  have ⟨hR_mem, hR_det, _, hdistA, _⟩ := darboux_pair_alignment_SO3_symm ha hb
  have heq :
      (∑ i : Fin N, w i * sqDist3 (darbouxLocalCoords a₀ a₁ a₂ (x i))
          (darbouxLocalCoords b₀ b₁ b₂ (y i))) =
        kabschSE3SqDist w x y R_AB t_AB := by
    unfold kabschSE3SqDist
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [hdistA (x i) (y i)]
    congr 1
    have hshift :
        sqDist3 (x i - triCentroid a₀ a₁ a₂) (R_AB *ᵥ (y i - triCentroid b₀ b₁ b₂)) =
          sqDist3 (x i) (R_AB *ᵥ y i + t_AB) := by
      have h := sqDist3_translate (x i - triCentroid a₀ a₁ a₂)
        (R_AB *ᵥ (y i - triCentroid b₀ b₁ b₂)) (triCentroid a₀ a₁ a₂)
      rw [← h]
      congr 1
      · funext k; simp only [Pi.add_apply, Pi.sub_apply]; ring
      · funext k
        simp only [t_AB, Matrix.mulVec_sub, Pi.add_apply, Pi.sub_apply]
        ring
    exact hshift
  refine ⟨heq, ?_⟩
  rw [heq]
  have hbdd : BddBelow (kabschSE3ErrorSet w x y) := by
    refine ⟨0, ?_⟩
    rintro e ⟨R, t, _, _, rfl⟩
    exact Finset.sum_nonneg fun i _ => mul_nonneg (hw i) (sqDist3_nonneg _ _)
  have hmem : kabschSE3SqDist w x y R_AB t_AB ∈ kabschSE3ErrorSet w x y :=
    ⟨R_AB, t_AB, hR_mem, hR_det, rfl⟩
  exact csInf_le hbdd hmem

end TheoremFamily4

/-! ## 5. Registered `NodeMeta` DAG Records (1-to-1 with All 41 Headline Theorems) -/

section RegisteredNodes

def node_cross3_orth_left : NodeMeta :=
  { decl := ``cross3_orth_left, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1A (CROSS PRODUCT LEFT ORTHOGONALITY): u ⬝ᵥ cross3 u v = 0",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1a)" }

def node_cross3_orth_right : NodeMeta :=
  { decl := ``cross3_orth_right, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1B (CROSS PRODUCT RIGHT ORTHOGONALITY): v ⬝ᵥ cross3 u v = 0",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1b)" }

def node_sqNorm3_cross3 : NodeMeta :=
  { decl := ``sqNorm3_cross3, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1C (LAGRANGE 3D CROSS-PRODUCT IDENTITY): sqNorm3 (cross3 u v) = sqNorm3 u * sqNorm3 v - (u ⬝ᵥ v)²",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1c)" }

def node_det_eq_dot_cross3 : NodeMeta :=
  { decl := ``det_eq_dot_cross3, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1D (SCALAR TRIPLE PRODUCT DETERMINANT): (cols3 u v w).det = cross3 u v ⬝ᵥ w",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1d)" }

def node_cross3_mulVec_orth : NodeMeta :=
  { decl := ``cross3_mulVec_orth, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1E (O(3) PSEUDOVECTOR CROSS-PRODUCT EQUIVARIANCE): Q ∈ O(3) → cross3 (Q *ᵥ u) (Q *ᵥ v) = Q.det • (Q *ᵥ cross3 u v)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1e)" }

def node_nonCollinear3_iff_cross3_ne_zero : NodeMeta :=
  { decl := ``nonCollinear3_iff_cross3_ne_zero, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1F (NON-COLLINEARITY CHARACTERIZATION): NonCollinear3 a₀ a₁ a₂ ↔ cross3 (a₁ - a₀) (a₂ - a₀) ≠ 0",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1f)" }

def node_nonCollinear3_E3_invariant : NodeMeta :=
  { decl := ``nonCollinear3_E3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1G (E(3) INVARIANCE OF NON-COLLINEARITY): Q ∈ O(3), t ∈ ℝ³ → NonCollinear3 (Q a + t) ↔ NonCollinear3 a",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1g)" }

def node_darbouxFrame_mem_SO3 : NodeMeta :=
  { decl := ``darbouxFrame_mem_SO3, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1H (CANONICAL 3-POINT FRAME IN SO(3)): NonCollinear3 a₀ a₁ a₂ → F ∈ O(3) ∧ Fᵀ*F = 1 ∧ F*Fᵀ = 1 ∧ F.det = 1",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1h)" }

def node_darbouxFrame_SE3_equivariant : NodeMeta :=
  { decl := ``darbouxFrame_SE3_equivariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1I (SE(3) EQUIVARIANCE OF 3-POINT FRAME): Q ∈ O(3), Q.det = 1 → darbouxFrame (Q a + t) = Q * darbouxFrame a",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1i)" }

def node_darbouxFrame_improper_O3_equivariant : NodeMeta :=
  { decl := ``darbouxFrame_improper_O3_equivariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1J (IMPROPER O(3) FRAME PARITY FLIP): Q ∈ O(3), Q.det = -1 → darbouxFrame (Q a + t) = Q * darbouxFrame a * diag(1, 1, -1)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1j)" }

def node_darbouxLocalCoords_SE3_invariant : NodeMeta :=
  { decl := ``darbouxLocalCoords_SE3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1K (SE(3) INVARIANCE OF LOCAL FRAME COORDINATES): Q ∈ O(3), Q.det = 1 → darbouxLocalCoords (Q a + t) (Q x + t) = darbouxLocalCoords a x",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1k)" }

def node_darbouxLocalCoords_improper_O3_flip : NodeMeta :=
  { decl := ``darbouxLocalCoords_improper_O3_flip, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1L (IMPROPER O(3) LOCAL COORDINATE PARITY FLIP): Q ∈ O(3), Q.det = -1 → coords 0,1 invariant and coord 2 reverses sign",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1l)" }

def node_darbouxLocalCoords_anchors_coplanar_and_signedTetVol : NodeMeta :=
  { decl := ``darbouxLocalCoords_anchors_coplanar_and_signedTetVol, rung := 2, kind := .proven,
    root := .mathematics, imports := [],
    title := "FAMILY 1M-0 (ANCHOR COPLANARITY & SIGNED-VOLUME BRIDGE): NonCollinear3 a₀ a₁ a₂ → e₃ = unit3((a₁-a₀)×(a₂-a₀)), anchors have coord 2 = 0, and signedTetVol ![a₀,a₁,a₂,x] = ‖(a₁-a₀)×(a₂-a₀)‖₂ * coord 2",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1m-0)" }

def node_darboux_chiral_enantiomer_separation_witness : NodeMeta :=
  { decl := ``darboux_chiral_enantiomer_separation_witness, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1M (LABELED CHIRAL TETRAHEDRON ENANTIOMER SEPARATION WITNESS): ordered tet0 local coords (-1/3,-1/3,1) vs mirror (-1/3,-1/3,-1) under every improper O(3) motion",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1m)" }

def node_darboux_pair_alignment_SO3_symm : NodeMeta :=
  { decl := ``darboux_pair_alignment_SO3_symm, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 1N (PAIR ALIGNMENT SO(3) & DISTANCE IDENTITY): NonCollinear3 a, b → R_AB = F_A*F_Bᵀ ∈ SO(3), R_BA = R_ABᵀ, and sqDist3 (loc_A x) (loc_B y) = sqDist3 (x - c_A) (R_AB *ᵥ (y - c_B))",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 1n)" }

def node_haussler_rconv_posSemidef : NodeMeta :=
  { decl := ``haussler_rconv_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2A (WEIGHTED SET-CONVOLUTION / SINGLE-PART HAUSSLER R-CONVOLUTION PSD): IsPSDKernel K_loc → rconvKernel K_loc M f w is PosSemidef",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2a)" }

def node_isPSDKernel_hadamard : NodeMeta :=
  { decl := ``isPSDKernel_hadamard, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2B (SCHUR CLOSURE OF PSD KERNELS): IsPSDKernel K₁ → IsPSDKernel K₂ → IsPSDKernel (K₁ * K₂)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2b)" }

def node_isPSDKernel_eqIndicator : NodeMeta :=
  { decl := ``isPSDKernel_eqIndicator, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2C (TYPE-MATCHING KRONECKER KERNEL PSD): discrete equality indicator δ(a, b) is IsPSDKernel",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2c)" }

def node_isPSDKernel_gaussianRBF3 : NodeMeta :=
  { decl := ``isPSDKernel_gaussianRBF3, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2D (3D GAUSSIAN RBF KERNEL FINITE-SAMPLE PSD): 0 < γ → (x, y) ↦ exp(-γ ‖x - y‖₂²) is IsPSDKernel",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2d)" }

def node_darbouxLocalFieldKernel_posSemidef : NodeMeta :=
  { decl := ``darbouxLocalFieldKernel_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2E (LOCAL DARBOUX 3D GAUSSIAN FIELD KERNEL PSD): for 0 < γ and 0 < alpha, typed + anchor-edge-RBF + local 3D Gaussian field Gram matrix is PosSemidef",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2e)" }

def node_darbouxLocalFieldKernel_SE3_invariant : NodeMeta :=
  { decl := ``darbouxLocalFieldKernel_SE3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2F (INDEPENDENT SE(3) INVARIANCE OF LOCAL DARBOUX FIELD KERNEL): independent (Q₁, t₁), (Q₂, t₂) ∈ SE(3) leave darbouxLocalFieldKernel invariant",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2f)" }

def node_darbouxLocalFieldKernel_chiral_enantiomer_witness : NodeMeta :=
  { decl := ``darbouxLocalFieldKernel_chiral_enantiomer_witness, rung := 2, kind := .proven,
    root := .mathematics, imports := [],
    title := "FAMILY 2F' (KERNEL-LEVEL CHIRAL MIRROR-SEPARATION WITNESS): on labeled chiralTetCloud, K(C,C) > 0, every SE(3) motion preserves K, and every improper O(3) motion gives K = exp(-2)*K(C,C) < K(C,C)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2f')" }

def node_darbouxFieldConvKernel_posSemidef : NodeMeta :=
  { decl := ``darbouxFieldConvKernel_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2G (MOLECULE-LEVEL DARBOUX FIELD R-CONVOLUTION KERNEL PSD): for 0 < γ and 0 < alpha, darbouxFieldConvKernel γ M C w is PosSemidef",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2g)" }

def node_darbouxFieldConvKernel_SE3_invariant : NodeMeta :=
  { decl := ``darbouxFieldConvKernel_SE3_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2H (INDEPENDENT PER-MOLECULE SE(3) INVARIANCE OF DARBOUX CONV KERNEL): per-molecule (Q i ∈ SO(3), t i) leave darbouxFieldConvKernel invariant",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2h)" }

def node_darbouxFieldConvKernel_nonneg_and_diag_pos : NodeMeta :=
  { decl := ``darbouxFieldConvKernel_nonneg_and_diag_pos, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2I (NONNEGATIVITY & DIAGONAL POSITIVITY OF DARBOUX CONV KERNEL): for 0 < alpha and nonnegative frame/atom weights, K ≥ 0, and a positive frame+atom weight gives K i i > 0",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2i)" }

def node_normalized_psd_kernel_posSemidef : NodeMeta :=
  { decl := ``normalized_psd_kernel_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2J (PSD KERNEL COSINE NORMALIZATION): K PosSemidef with ∀ i, 0 < K i i → K i j / √(K i i * K j j) is symmetric, PosSemidef, unit-diagonal, in [-1,1] (and [0,1] if K ≥ 0)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2j)" }

def node_r3d_v3_pure_schur_darboux_psd : NodeMeta :=
  { decl := ``r3d_v3_pure_schur_darboux_psd, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 2K (R3D v3 PURE SCHUR-PRODUCT DARBOUX FUSION PSD & SE(3) INVARIANCE): for K₂ PosSemidef, 0 < γ, 0 < alpha, and positive conv diagonal, K₂ ⊙ normalizeKernel(darbouxFieldConvKernel) is PosSemidef and per-molecule SE(3)-invariant",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 2k)" }

def node_boltzmannWeights_simplex : NodeMeta :=
  { decl := ``boltzmannWeights_simplex, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3A (BOLTZMANN PROBABILITY SIMPLEX): 0 < C → boltzmannWeights E β are strictly positive and sum to 1",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3a)" }

def node_boltzmannWeights_energy_shift_invariant : NodeMeta :=
  { decl := ``boltzmannWeights_energy_shift_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3B (BOLTZMANN ENERGY-SHIFT INVARIANCE): boltzmannWeights (E + Δ) β = boltzmannWeights E β",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3b)" }

def node_boltzmannEnsembleKernel_posSemidef : NodeMeta :=
  { decl := ``boltzmannEnsembleKernel_posSemidef, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3C (BOLTZMANN MULTI-CONFORMER ENSEMBLE KERNEL PSD): IsPSDKernel K → boltzmannEnsembleKernel K C X w is PosSemidef",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3c)" }

def node_boltzmannEnsembleKernel_bounds : NodeMeta :=
  { decl := ``boltzmannEnsembleKernel_bounds, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3D (BOLTZMANN ENSEMBLE SIMPLEX BOUND PRESERVATION): for simplex weights (0 ≤ w, ∑ w = 1), conformer-pair bounds a ≤ K(X_{i,c}, X_{j,c'}) ≤ b are preserved",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3d)" }

def node_boltzmannEnsemble_variance_identity : NodeMeta :=
  { decl := ``boltzmannEnsemble_variance_identity, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3E (BOLTZMANN CONFORMATIONAL VARIANCE IDENTITY P3D_3D_flex): for simplex weights (0 ≤ w, ∑ w = 1), ∑ w_c ‖v_c‖² - ‖v̄‖² = ∑ w_c ‖v_c - v̄‖² ≥ 0, with exact iff zero-variance characterization",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3e)" }

def node_boltzmannEnsemble_jensen_norm_sq : NodeMeta :=
  { decl := ``boltzmannEnsemble_jensen_norm_sq, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3F (BOLTZMANN ENSEMBLE JENSEN SQUARED-NORM INEQUALITY): for simplex weights (0 ≤ w, ∑ w = 1), ‖∑ w_c v_c‖₂² ≤ ∑ w_c ‖v_c‖₂²",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3f)" }

def node_boltzmannEnsemble_rkhs_variance_nonneg : NodeMeta :=
  { decl := ``boltzmannEnsemble_rkhs_variance_nonneg, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 3G (PSD KERNEL CONFORMATIONAL VARIANCE NONNEGATIVITY): for IsPSDKernel K and simplex weights (0 ≤ w, ∑ w = 1), ∑ w_c K(X_c,X_c) - ∑ w_c w_{c'} K(X_c,X_{c'}) ≥ 0",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3g)" }

def node_boltzmannGibbsEnsemble_posSemidef_and_bounds : NodeMeta :=
  { decl := ``boltzmannGibbsEnsemble_posSemidef_and_bounds, rung := 2, kind := .proven,
    root := .mathematics, imports := [],
    title := "FAMILY 3H (END-TO-END GIBBS-BOLTZMANN ENSEMBLE PSD, SHIFT INVARIANCE & BOUNDS): for IsPSDKernel K and ∀ i, 0 < C i, boltzmannWeights-weighted ensemble is PosSemidef, energy-shift invariant, bound-preserving, and K_ens(i,i) ≤ ∑ w_{i,c} K(X_{i,c},X_{i,c})",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 3h)" }

def node_kabsch_weighted_sqDist_trace_identity : NodeMeta :=
  { decl := ``kabsch_weighted_sqDist_trace_identity, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4A (KABSCH / PROCRUSTES O(3) TRACE IDENTITY): R ∈ O(3) → ∑ w_i ‖x_i - R*ᵥy_i‖₂² = ∑ w_i ‖x_i‖₂² + ∑ w_i ‖y_i‖₂² - 2 * trace(Rᵀ * H)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4a)" }

def node_kabsch_optimal_translation : NodeMeta :=
  { decl := ``kabsch_optimal_translation, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4B (KABSCH OPTIMAL TRANSLATION PARALLEL-AXIS DECOMPOSITION): ∑ w_i ≠ 0 splits SE(3) error into centered error + (∑ w_i) ‖t - (x̄ - R*ᵥȳ)‖₂² (unique minimizer for 0 < ∑ w_i)",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4b)" }

def node_kabsch_crossCov_equivariant : NodeMeta :=
  { decl := ``kabsch_crossCov_equivariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4C (KABSCH CROSS-COVARIANCE EQUIVARIANCE): kabschCrossCov w (U*ᵥx) (V*ᵥy) = U * kabschCrossCov w x y * Vᵀ",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4c)" }

def node_kabsch_so3_invariance_left_right : NodeMeta :=
  { decl := ``kabsch_so3_invariance_left_right, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4D (KABSCH LEFT-RIGHT SO(3) EQUIVARIANCE & INFIMUM-ERROR INVARIANCE): U, V ∈ SO(3) shifts R ↦ U*R*Vᵀ preserving error, trace, nonempty SO(3) error set, minimizers, and (for 0 ≤ w) BddBelow & sInf",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4d)" }

def node_kabsch_se3_min_error_invariant : NodeMeta :=
  { decl := ``kabsch_se3_min_error_invariant, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4E (KABSCH FULL LEFT-RIGHT SE(3) ERROR-SET & INFIMUM INVARIANCE): independent (U, t_x), (V, t_y) ∈ SE(3) preserve nonempty SE(3) error set, minimizers, and (for 0 ≤ w) BddBelow & sInf",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4e)" }

def node_kabsch_darboux_alignment_upper_bound : NodeMeta :=
  { decl := ``kabsch_darboux_alignment_upper_bound, rung := 2, kind := .proven, root := .mathematics,
    imports := [],
    title := "FAMILY 4F (DARBOUX-TO-KABSCH SE(3) UPPER BOUND BRIDGE): for 0 ≤ w and NonCollinear3 a, b, weighted local-frame discrepancy equals SE(3) error at (F_A*F_Bᵀ, c_A - R_AB*ᵥc_B) and upper-bounds Kabsch sInf",
    paper := "R3D v3 Darboux Ensemble Geometry (Theorem Family 4f)" }

end RegisteredNodes

end Foundation.Rung2
