/-
Rung 2 (matter / 3D) — ZERO-KLEINMAN 6D DIAMOND METRIC SPAN, SYMANZIK `O(k⁴) ≡ 0` CURVED-METRIC
STENCIL, ELASTIC PROPER-LENGTH DIFFEOMORPHISM WARD IDENTITY, & LINEARIZED 3+1D EINSTEIN–HILBERT /
PPN `γ = +1` / `4B + 1F` SUPERTRACE (Module 37 — Gap 4A).

Directly extends `Foundation.Rung2_Matter_3D.Diamond` (`Foundation.Rung2.δ`) and
`Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2` (`Foundation.Rung2.DiamondEmergentMetric`:
`diamondFccPair`, `diamondAffineTensor`, `diamondBondDipole`, `diamondRelaxedAcousticMetric`) to
close key structural boundaries in emergent lattice gravity (`EXP-LP-016A`, `EXP-LP-017`,
`EXP-LP-018`, `EXP-LP-019`, `EXP-LP-025`):

WHAT IS PROVEN (3 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; all `root := .mathematics`):

1. **Zero-Kleinman 6D Diamond Metric Span, Full 5D Spin-2 (`E_g ⊕ T_2`) Surjectivity, & Exact ADM
   Curved Light Cone (`zero_kleinman_6d_metric_span_spin2_and_adm_light_cone`,
   `rung := 2, root := .mathematics`):**
   - Defines the 6 inversion-symmetric next-nearest-neighbor (NNN) FCC pair bond vectors
     `fccVec m := δ (diamondFccPair m).1 - δ (diamondFccPair m).2` directly from
     `Foundation.Rung2.δ` and Module 29B's `diamondFccPair` (each `‖fccVec m‖₂² = 8`), and the
     NNN stiffness tensor `nnnMetricTensor J := ∑ m : Fin 6, J m • (fccVec m ⊗ fccVec m)`.
   - **Exact 6D Bijection `ℝ⁶ ↔ Sym₃(ℝ)`:** Constructs the closed-form linear inverse
     `nnnWeightsOfSym M : Fin 6 → ℝ` and proves:
     1. Every `nnnMetricTensor J` is symmetric with `tr = 8 ∑ m, J m` (`tr = 0 ↔ ∑ m, J m = 0`),
        quadratic form `vᵀ (nnnMetricTensor J) v = ∑ m, J m (v · fccVec m)²`, and uniform isotropy
        `nnnMetricTensor (const J₀) = (16 J₀) • I₃`;
     2. Exact right inverse: `Mᵀ = M → nnnMetricTensor (nnnWeightsOfSym M) = M`;
     3. Exact left inverse: `nnnWeightsOfSym (nnnMetricTensor J) = J` (uniqueness / injectivity);
     4. **Zero-Kleinman Uniform-NN Backbone for Arbitrary Finite NNN Modulation Amplitude `J`:**
        Keeping the 4 NN tetrahedral bonds uniform (`K_a = K_nn`) gives exact zero NN dipole
        `diamondBondDipole (const K_nn) = 0` and exact agreement of Module 29B's sublattice-relaxed
        and affine NN tensors (`K_nn ≠ 0 → diamondRelaxedAcousticMetric (const K_nn) = diamondAffineTensor (const K_nn)`),
        while the posited combined `O(k²)` stiffness
        `combinedDiamondMetric K_nn J = (2 K_nn) • I₃ + nnnMetricTensor J` spans all symmetric
        `3 × 3` stiffness tensors (with exact `50/50` NN+NNN isotropic calibration at `K_nn = c₀/4, J_m = c₀/32`);
     5. **Exact 5D Traceless Spin-2 Surjectivity (Closing Module 29B's `E`-Shear Obstruction):**
        Exhibits the canonical 5D traceless symmetric basis (`h_+ = diag(1,-1,0)`, `h_{E2} = diag(1,1,-2)`,
        `h_×`, `h_xz`, `h_yz` — physics labels `E_g ⊕ T_2`), proves pairwise Frobenius orthogonality
        and linear independence of all 5 basis matrices, proves exact NNN preimages for each basis
        matrix (explicitly achieving `diag(1, -1, 0)` unreachable at linear order in NN weights),
        and proves full surjectivity onto all traceless symmetric `3 × 3` matrices;
     6. **Exact Covariant Zero-Shift ADM Curved Acoustic Light Cone:** For any lapse `N > 0`, positive
        volume scale `sqrtDetγ > 0`, and symmetric inverse 3-metric `γinv`, setting `I = sqrtDetγ / N`
        and `K = (N * sqrtDetγ) • γinv = nnnMetricTensor (admMetricWeights N sqrtDetγ γinv)` yields
        the exact curved acoustic dispersion `ω² = (1 / I) kᵀ K k ↔ qᵀ g_ADM⁻¹ q = 0` for
        `q = ![ω, k 0, k 1, k 2]` and `g_ADM⁻¹ = diag(-1/N², γinv)`.

2. **Exact 2-Shell Symanzik Curved-Metric `O(k⁴) ≡ 0` Cancellation & Elastic Proper-Length Grid
   Diffeomorphism Ward Identity (`symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward`,
   `rung := 2, root := .mathematics`):**
   - **(2a) 2-Shell Symanzik Dispersion Kernel (`symanzikDisp θ := (8/3)(1 - cos θ) - (1/6)(1 - cos 2θ)`):**
     1. Exact algebraic factorization `symanzikDisp θ = (1/3) * (1 - cos θ) * (7 - cos θ)`, global
        nonnegativity `0 ≤ symanzikDisp θ`, and strict Brillouin-zone positivity
        `symanzikDisp θ = 0 ↔ cos θ = 1` (zero ghost modes in 1D);
     2. Elementary global 8th-order Taylor sandwich `|symanzikDisp θ - (θ² - θ⁶ / 90)| ≤ θ⁸ / 900`
        for ALL `θ : ℝ`, yielding exact `Filter.Tendsto` limits along `𝓝[≠] 0`:
        `symanzikDisp θ / θ² → 1`, `(symanzikDisp θ - θ²) / θ⁴ → 0` (**exact `O(θ⁴) ≡ 0`**), and
        `(symanzikDisp θ - θ²) / θ⁶ → -1/90`;
     3. **Universal Curved-Metric 3D FCC Symanzik Operator:** For EVERY symmetric `3 × 3` spatial
        metric `M` (`Mᵀ = M`) and EVERY wavevector direction `n : Fin 3 → ℝ`, the 1-band 2-shell
        FCC Symanzik operator `symanzikCurvedDisp M k := ∑ m, nnnWeightsOfSym M m * symanzikDisp (k · u_m)`
        (replacing Module 34's unimproved 1-shell NN dispersion) recovers `M` at `O(t²)`
        (`symanzikCurvedDisp M (t • n) / t² → nᵀ M n`), annihilates the entire quartic dispersion
        defect at `O(t⁴)` (`(symanzikCurvedDisp M (t • n) - t² nᵀ M n) / t⁴ → 0`), attains exact
        `O(t⁶)` limit `-(1/90) ∑ m, nnnWeightsOfSym M m * (n · u_m)⁶`, and is globally nonnegative
        (`0 ≤ symanzikCurvedDisp M k`) on the positive-weight FCC cone `∀ m, 0 ≤ nnnWeightsOfSym M m`
        (which strictly contains isotropic `c₀ • I₃` for all `c₀ > 0`).
   - **(2b) Exact Elastic Proper-Length Grid Diffeomorphism Ward Identity (`EXP-LP-018` Part 1):**
     1. For ANY invertible `3 × 3` deformation matrix `A` (`IsUnit A.det`), induced metric
        `γ := (A⁻¹)ᵀ * A⁻¹` is symmetric and strictly positive definite (`∀ v ≠ 0, 0 < vᵀ γ v`);
     2. Exact proper bond-length invariance `(A u)ᵀ γ (A u) = uᵀ u` and exact Bloch-phase invariance
        `((A⁻¹)ᵀ k) · (A u) = k · u` for all `k, u : Fin 3 → ℝ`, forcing exact invariance of ANY
        Bloch-phase dispersion functional under vertex deformation `(r, k) ↦ (A r, (A⁻¹)ᵀ k)`;
     3. **Explicit Elastic-Metric Bridge & Zero-Regulator Ward Identities:** For the explicit diagonal
        deformation `A(Ψ, h_+) = diag(e^{Ψ - h_+/2}, e^{Ψ + h_+/2}, e^Ψ)`, proves `IsUnit (det A)`,
        `elasticMetric (A(Ψ, h_+)) = newtonianPlusMetric3D Ψ h_+ = diag(e^{-2Ψ + h_+}, e^{-2Ψ - h_+}, e^{-2Ψ})`,
        and Jacobian volume identity `(det A)⁻¹ = √(det γ) = e^{-3Ψ}`; hence the posited covariant
        volume density `f_raw(Φ, Ψ, h_+) = f₀ e^Φ √(det γ)` satisfies `f_raw = f₀ e^{Φ - 3Ψ}`,
        exact zero graviton mass derivatives (`∂_{h_+} f_raw = 0`, `∂²_{h_+} f_raw = 0`), and exact
        covariant `√(-g)` Ward derivatives `∂_Φ f_raw|_0 = f₀` and `∂_Ψ f_raw|_0 = -3 f₀`.

3. **Linearized 3+1D Einstein–Hilbert / Fierz–Pauli Gauge Invariance, Exact Contracted Bianchi
   Identity, PPN `γ = +1`, & `4B + 1F` Seeley–DeWitt Supertrace
   (`linearized_einstein_bianchi_ppn_gamma_one_and_4b1f_supertrace`,
   `rung := 2, root := .mathematics`):**
   - **(3a) Momentum-Space Linearized Einstein Operator `linEinstein2 k h` on `(-,+,+,+)` Minkowski:**
     1. Exact symmetry `(linEinstein2 k h)ᵀ = linEinstein2 k h` for every symmetric `h`;
     2. **Exact Linearized Diffeomorphism Gauge Invariance:** `linEinstein2 k (gaugePert k ξ) = 0` for
        EVERY `k, ξ : Fin 4 → ℝ` where `(gaugePert k ξ)_{μν} = k_μ ξ_ν + k_ν ξ_μ`;
     3. **Exact Linearized Contracted Bianchi Identity:** `∑_μ η_μ k_μ (linEinstein2 k h μ ν) = 0` for
        EVERY symmetric `h` and EVERY `k : Fin 4 → ℝ`.
   - **(3b) Exact Static Newtonian PPN `γ = +1` (Attractive Poisson Law) & Massless TT Spin-2 Modes:**
     Using the standard Lorentzian Einstein–Hilbert quadratic Lagrangian
     `linEinsteinLagrangian κ k h := -(κ / 4) * linEinsteinAction k h = -(κ / 4) * h^{μν} (2 G^{(1)}_{μν})`:
     1. On static Newtonian-gauge metric `h = diag(-2Φ, -2Ψ, -2Ψ, -2Ψ)` (`ds² = -(1+2Φ)dt² + (1-2Ψ)d𝐱²`)
        with `k = (0, q)`, proves `2 G^{(1)}_{00} = -4 q² Ψ`,
        `2 G^{(1)}_{ij} = 2 (Φ - Ψ) (q_i q_j - q² δ_{ij})` (spatial anisotropic stress vanishes for
        all `q` iff `Φ = Ψ`), `linEinsteinAction = 8 q² (2 Φ Ψ - Ψ²)`, and
        `L_tot(Φ, Ψ) := linEinsteinLagrangian κ k h + (1 / 2) ρ h_{00} = -2 κ q² (2 Φ Ψ - Ψ²) - ρ Φ`;
        proves variational stationarity (`κ > 0, q² > 0`) forces **`Ψ = Φ` (`γ_PPN = +1`)** AND the
        exact **attractive** Fourier-space Poisson equation **`-4 κ q² Φ = ρ`** (matching
        `κ * (2 G^{(1)}_{00}) = ρ`, i.e., `∇² Φ = +4πG ρ` with `κ = 1/(16πG)`);
     2. On transverse-traceless wave `h_TT(h_+, h_×)` with `k = (ω, 0, 0, k_z)`, proves `tr = 0`,
        `div = 0`, `linEinstein2 k h_TT = (-ω² + k_z²) • h_TT`, right-sign Lorentzian kinetic
        Lagrangian `linEinsteinLagrangian κ k h_TT = (κ / 2) (ω² - k_z²) (h_+² + h_×²)`, and exact
        massless null dispersion `linEinstein2 k h_TT = 0 ↔ ω² = k_z²` for `(h_+, h_×) ≠ (0, 0)`.
   - **(3c) Exact `4B + 1F` Curved-Tetrad Seeley–DeWitt Heat-Kernel Supertrace (`EXP-LP-017`):**
     Using the standard integrated 4D Seeley–DeWitt effective-action coefficients (normalized to
     `2 Γ_E = -∫_s^∞ (dt / t) (4π t)^{-2} ∫ √g (a₀ + t a₁ R)`, so `∫_s^∞ t^{-3} dt = 1/(2 s²)`
     and `∫_s^∞ t^{-2} dt = 1/s`): 1 real scalar (`a₀ = 1`, `a₁ = 1/6`) gives
     `Λ_1B = -1/(32 π² s²)`, `κ_1B = 1/(96 π² s)`; 1 curved-tetrad 4-component Dirac fermion
     (`a₀ = 4`, Lichnerowicz–Weitzenböck `a₁_comp = 1/6 - 1/4 = -1/12` with Grassmann minus sign)
     gives `Λ_1F = +4/(32 π² s²)`, `κ_1F = 2/(96 π² s)`. Proves for EVERY `s > 0`:
     `Λ_4B(s) + Λ_1F(s) = 0` (**exact quartic cosmological-constant cancellation**) while
     `κ_4B(s) + κ_1F(s) = 6 κ_1B(s) = 1 / (16 π² s) > 0` (**additive attractive Newton constant**).

HARD BOUNDARY (do not round up):
- **Metric Span & Zero-Kleinman Scope (Part 1):** Certifies exact 6D NNN spatial stiffness bijection
  `ℝ⁶ ↔ Sym₃(ℝ)` (via left/right inverses on linear maps; not packaged as a `LinearEquiv`), uniform
  NN dipole vanishing & `diamondRelaxedAcousticMetric = diamondAffineTensor` from Module 29B, full
  5D traceless spin-2 surjectivity & pairwise orthogonal/independent `spin2Basis` (`E_g ⊕ T_2` are
  descriptive `O_h` physics labels, not formalized finite-group representation theory), and exact
  algebraic zero-shift ADM null-cone equivalence (for arbitrary positive `sqrtDetγ > 0` and symmetric
  `γinv`, since `sqrtDetγ` cancels from `(1/I) K = N² γinv`). `combinedDiamondMetric` is posited as
  the `O(k²)` effective stiffness: Module 37 does NOT formalize a 2-sublattice NN+NNN Bloch dynamical
  matrix or Schur-complement elimination, nor inhomogeneous spatially varying curved continuum limits.
- **Symanzik & Elastic-Grid Scope (Part 2):** Certifies strict Brillouin-zone positivity of the 1D
  kernel `symanzikDisp` and global nonnegativity of 3D `symanzikCurvedDisp M` on the positive-weight
  FCC cone `∀ m, 0 ≤ nnnWeightsOfSym M m` (outside this cone — e.g., strongly anisotropic
  `M = diag(1, 1, 100)` with negative NNN weights — `symanzikCurvedDisp M` can take negative values
  and is NOT ghost-free). `symanzikCurvedDisp` is a 1-band 2-shell FCC NNN operator replacing
  Module 34's unimproved 1-shell NN dispersion (it does NOT cancel unimproved NN hopping inside a
  combined NN+NNN model). In Part 2b, `elasticRawZPE = f₀ N √(det γ)` posits the covariant scaling of
  the raw zero-point energy density rather than deriving it via a 3D Brillouin-zone measure integral,
  and does NOT formalize inhomogeneous 1-loop Duhamel heat-kernel convergence on curved 3D lattices.
- **Linearized Gravity & Supertrace Scope (Part 3):** Certifies exact momentum-space linearized
  Einstein–Hilbert gauge invariance, contracted Bianchi identity, static Newtonian PPN `γ = +1`
  (standard GR implies `2×` Newtonian light deflection, though null geodesic deflection is not
  formalized here) with exact attractive Poisson sign `-4 κ q² Φ = ρ`, right-sign massless
  `h_+/h_×` dispersion, and algebraic 4D Seeley–DeWitt `4B + 1F` supertrace cancellation. Does NOT
  formalize full nonlinear curved-manifold Riemann/Ricci tensor geometry, Lovelock uniqueness, or a
  first-principles derivation of the curved-tetrad Seeley–DeWitt heat-kernel asymptotic expansion.
- **Rooting classification:** All three master theorems are honestly marked `root := .mathematics`
  (building directly on `Foundation.Rung2_Matter_3D.Diamond` and
  `Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2`).

HONEST STATUS: `proven` (kernel-certified, no axioms beyond `[propext, Classical.choice, Quot.sound]`,
zero `sorry`).
-/
import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung2_Matter_3D.DiamondEmergentMetricAndSpin2

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein

open Filter Topology
open scoped Matrix
open Foundation.Meta Foundation.Rung2 Foundation.Rung2.DiamondEmergentMetric

noncomputable section

/-! ## Part 1: Zero-Kleinman 6D Diamond NNN Metric Span, `E_g ⊕ T_2` Spin-2 & ADM Light Cone -/

section ZeroKleinmanMetricAndADM

/-- The 6 next-nearest-neighbor (NNN) FCC pair bond vectors on the 3D diamond lattice,
defined directly from `Foundation.Rung2.δ` and Module 29B's `diamondFccPair`:
`fccVec m = δ (diamondFccPair m).1 - δ (diamondFccPair m).2`.
Concretely: `(0,2,2), (2,0,2), (2,2,0), (2,-2,0), (2,0,-2), (0,2,-2)`. -/
def fccVec (m : Fin 6) : Fin 3 → ℝ :=
  fun i => ((δ (diamondFccPair m).1 i - δ (diamondFccPair m).2 i : ℤ) : ℝ)

lemma fccVec_normSq (m : Fin 6) : dotProduct (fccVec m) (fccVec m) = 8 := by
  fin_cases m <;>
    simp [fccVec, diamondFccPair, δ, dotProduct, Fin.sum_univ_three] <;> norm_num

/-- Next-nearest-neighbor FCC rank-2 spatial stiffness tensor `∑_{m=0}^5 J_m u_m u_mᵀ`. -/
def nnnMetricTensor (J : Fin 6 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  ∑ m : Fin 6, J m • Matrix.vecMulVec (fccVec m) (fccVec m)

/-- Closed-form inverse mapping any `3 × 3` symmetric stiffness matrix `M` to its unique
6 NNN FCC bond weights `J_nnn(M) : Fin 6 → ℝ`. -/
def nnnWeightsOfSym (M : Matrix (Fin 3) (Fin 3) ℝ) : Fin 6 → ℝ
  | 0 => (-M 0 0 + M 1 1 + M 2 2 + 2 * M 1 2) / 16
  | 1 => ( M 0 0 - M 1 1 + M 2 2 + 2 * M 0 2) / 16
  | 2 => ( M 0 0 + M 1 1 - M 2 2 + 2 * M 0 1) / 16
  | 3 => ( M 0 0 + M 1 1 - M 2 2 - 2 * M 0 1) / 16
  | 4 => ( M 0 0 - M 1 1 + M 2 2 - 2 * M 0 2) / 16
  | 5 => (-M 0 0 + M 1 1 + M 2 2 - 2 * M 1 2) / 16

/-- Explicit matrix formula for `nnnMetricTensor J`. -/
lemma nnnMetricTensor_eq_matrix (J : Fin 6 → ℝ) :
    nnnMetricTensor J =
      !![4 * (J 1 + J 2 + J 3 + J 4), 4 * (J 2 - J 3),             4 * (J 1 - J 4);
         4 * (J 2 - J 3),             4 * (J 0 + J 2 + J 3 + J 5), 4 * (J 0 - J 5);
         4 * (J 1 - J 4),             4 * (J 0 - J 5),             4 * (J 0 + J 1 + J 4 + J 5)] := by
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [nnnMetricTensor, fccVec, diamondFccPair, δ, Matrix.vecMulVec_apply,
      Fin.sum_univ_six] <;> ring

lemma nnnMetricTensor_transpose (J : Fin 6 → ℝ) :
    (nnnMetricTensor J)ᵀ = nnnMetricTensor J := by
  rw [nnnMetricTensor_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;> simp

lemma nnnMetricTensor_trace (J : Fin 6 → ℝ) :
    (nnnMetricTensor J).trace = 8 * ∑ m : Fin 6, J m := by
  rw [nnnMetricTensor_eq_matrix]
  simp [Matrix.trace, Matrix.diag, Fin.sum_univ_three, Fin.sum_univ_six]
  ring

lemma nnnMetricTensor_uniform (J₀ : ℝ) :
    nnnMetricTensor (fun _ => J₀) = (16 * J₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
  rw [nnnMetricTensor_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;> simp <;> ring

lemma nnnMetricTensor_quadratic (J : Fin 6 → ℝ) (v : Fin 3 → ℝ) :
    dotProduct v (nnnMetricTensor J *ᵥ v) = ∑ m : Fin 6, J m * (dotProduct v (fccVec m)) ^ 2 := by
  rw [nnnMetricTensor_eq_matrix]
  simp [dotProduct, Matrix.mulVec, fccVec, diamondFccPair, δ, Fin.sum_univ_three,
    Fin.sum_univ_six]
  ring

/-- **Right Inverse (Surjectivity onto `Sym₃(ℝ)`):** Every symmetric `3 × 3` spatial stiffness
tensor `M` is exactly realized by `nnnMetricTensor (nnnWeightsOfSym M)`. -/
theorem nnnMetricTensor_nnnWeightsOfSym (M : Matrix (Fin 3) (Fin 3) ℝ) (hM : Mᵀ = M) :
    nnnMetricTensor (nnnWeightsOfSym M) = M := by
  have h10 : M 1 0 = M 0 1 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hM 0) 1
  have h20 : M 2 0 = M 0 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hM 0) 2
  have h21 : M 2 1 = M 1 2 := by simpa [Matrix.transpose_apply] using congrFun (congrFun hM 1) 2
  rw [nnnMetricTensor_eq_matrix]
  ext i j
  fin_cases i <;> fin_cases j <;>
    simp [nnnWeightsOfSym, h10, h20, h21] <;> ring

/-- **Left Inverse (Uniqueness / Injectivity):** `nnnWeightsOfSym` recovers `J` uniquely. -/
theorem nnnWeightsOfSym_nnnMetricTensor (J : Fin 6 → ℝ) :
    nnnWeightsOfSym (nnnMetricTensor J) = J := by
  ext m
  rw [nnnMetricTensor_eq_matrix]
  fin_cases m <;> simp [nnnWeightsOfSym] <;> ring

/-- Combined `4 NN + 6 NNN` diamond acoustic stiffness tensor (with uniform NN backbone `K_nn`,
matching `EXP-LP-016A` and `EXP-LP-025`'s `(1/2) ∑_a K_nn δ_a δ_aᵀ + ∑_m J_m u_m u_mᵀ`). -/
def combinedDiamondMetric (K_nn : ℝ) (J : Fin 6 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  (1 / 2 : ℝ) • diamondAffineTensor (fun _ => K_nn) + nnnMetricTensor J

lemma combinedDiamondMetric_eq (K_nn : ℝ) (J : Fin 6 → ℝ) :
    combinedDiamondMetric K_nn J =
      (2 * K_nn) • (1 : Matrix (Fin 3) (Fin 3) ℝ) + nnnMetricTensor J := by
  have haff : diamondAffineTensor (fun _ => K_nn) = (4 * K_nn) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [diamondAffineTensor, diamondBondVec, δ, Fin.sum_univ_four] <;> ring
  rw [combinedDiamondMetric, haff, smul_smul, show (1 / 2 : ℝ) * (4 * K_nn) = 2 * K_nn by ring]

/-- **50/50 NN+NNN Isotropic Calibration (`EXP-LP-025`):** Setting `K_nn = c₀ / 4` and
`J_m = c₀ / 32` gives equal `(c₀ / 2) • I₃` contributions from NN and NNN bonds totaling `c₀ • I₃`. -/
lemma combinedDiamondMetric_50_50_split (c₀ : ℝ) :
    (1 / 2 : ℝ) • diamondAffineTensor (fun _ => c₀ / 4) = (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
    nnnMetricTensor (fun _ => c₀ / 32) = (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
    combinedDiamondMetric (c₀ / 4) (fun _ => c₀ / 32) = c₀ • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
  have h1 : (1 / 2 : ℝ) • diamondAffineTensor (fun _ => c₀ / 4) =
      (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [diamondAffineTensor, diamondBondVec, δ, Fin.sum_univ_four] <;> ring
  have h2 : nnnMetricTensor (fun _ => c₀ / 32) = (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) := by
    rw [nnnMetricTensor_uniform]; congr 1; ring
  refine ⟨h1, h2, ?_⟩
  rw [combinedDiamondMetric, h1, h2, ← add_smul]
  congr 1; ring

/-- Canonical 5D traceless symmetric (`2 E_g ⊕ 3 T_2`) spin-2 polarization basis in `ℝ^{3×3}`:
`0`: `h_+ = diag(1, -1, 0)` (`E_g`), `1`: `h_{E2} = diag(1, 1, -2)` (`E_g`),
`2`: `h_×` (`xy`, `T_2`), `3`: `h_xz` (`T_2`), `4`: `h_yz` (`T_2`). -/
def spin2Basis : Fin 5 → Matrix (Fin 3) (Fin 3) ℝ
  | 0 => !![1, 0, 0; 0, -1, 0; 0, 0, 0]
  | 1 => !![1, 0, 0; 0,  1, 0; 0, 0, -2]
  | 2 => !![0, 1, 0; 1,  0, 0; 0, 0, 0]
  | 3 => !![0, 0, 1; 0,  0, 0; 1, 0, 0]
  | 4 => !![0, 0, 0; 0,  0, 1; 0, 1, 0]

lemma spin2Basis_sym_traceless_and_nnn_exact (b : Fin 5) :
    (spin2Basis b)ᵀ = spin2Basis b ∧
    (spin2Basis b).trace = 0 ∧
    nnnMetricTensor (nnnWeightsOfSym (spin2Basis b)) = spin2Basis b ∧
    ∑ m : Fin 6, nnnWeightsOfSym (spin2Basis b) m = 0 := by
  have hsym : (spin2Basis b)ᵀ = spin2Basis b := by
    fin_cases b <;> ext i j <;> fin_cases i <;> fin_cases j <;> simp [spin2Basis]
  have htr : (spin2Basis b).trace = 0 := by
    fin_cases b <;> simp [spin2Basis, Matrix.trace, Matrix.diag, Fin.sum_univ_three]
    norm_num
  have hrec := nnnMetricTensor_nnnWeightsOfSym (spin2Basis b) hsym
  have hsum : ∑ m : Fin 6, nnnWeightsOfSym (spin2Basis b) m = 0 := by
    have ht := nnnMetricTensor_trace (nnnWeightsOfSym (spin2Basis b))
    rw [hrec, htr] at ht
    linarith
  exact ⟨hsym, htr, hrec, hsum⟩

/-- Pairwise Frobenius orthogonality and linear independence of the 5 canonical traceless
symmetric spin-2 basis matrices `spin2Basis`. -/
lemma spin2Basis_orthogonal_and_independent :
    (∀ b₁ b₂ : Fin 5, b₁ ≠ b₂ → (spin2Basis b₁ * spin2Basis b₂).trace = 0) ∧
    (∀ c : Fin 5 → ℝ, (∑ b : Fin 5, c b • spin2Basis b) = 0 → ∀ b : Fin 5, c b = 0) := by
  constructor
  · intro b₁ b₂ hne
    fin_cases b₁ <;> fin_cases b₂ <;> try exact absurd rfl hne
    all_goals simp [spin2Basis, Matrix.trace, Matrix.diag, Matrix.mul_apply, Fin.sum_univ_three]
  · intro c h0
    have e00 := congrFun (congrFun h0 0) 0
    have e11 := congrFun (congrFun h0 1) 1
    have e22 := congrFun (congrFun h0 2) 2
    have e01 := congrFun (congrFun h0 0) 1
    have e02 := congrFun (congrFun h0 0) 2
    have e12 := congrFun (congrFun h0 1) 2
    simp [spin2Basis, Fin.sum_univ_five] at e00 e11 e22 e01 e02 e12
    intro b
    fin_cases b <;> dsimp <;> linarith

/-- Zero-shift ADM site inertia `I = √γ / N`, spatial stiffness `K = N √γ γ⁻¹`, NNN weights,
and 4D inverse ADM metric `g^{μν} = diag(-1/N², γ⁻¹)`. -/
def admInertia (N sqrtDetγ : ℝ) : ℝ := sqrtDetγ / N

def admStiffness (N sqrtDetγ : ℝ) (γinv : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  (N * sqrtDetγ) • γinv

def admMetricWeights (N sqrtDetγ : ℝ) (γinv : Matrix (Fin 3) (Fin 3) ℝ) : Fin 6 → ℝ :=
  nnnWeightsOfSym (admStiffness N sqrtDetγ γinv)

def admInvMetric4D (N : ℝ) (γinv : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν =>
    match μ, ν with
    | 0, 0 => -(1 / N ^ 2)
    | 0, ⟨_ + 1, _⟩ => 0
    | ⟨_ + 1, _⟩, 0 => 0
    | ⟨i + 1, hi⟩, ⟨j + 1, hj⟩ => γinv ⟨i, Nat.lt_of_succ_lt_succ hi⟩ ⟨j, Nat.lt_of_succ_lt_succ hj⟩

/-- **Exact ADM Curved Acoustic Light-Cone Equivalence:**
For any positive lapse `N > 0`, positive volume factor `sqrtDetγ > 0`, and symmetric inverse
3-metric `γinv`, the NNN-realized curved acoustic dispersion `ω² = (1 / I) kᵀ K k` is identically
the 4D ADM curved null cone `qᵀ g_ADM⁻¹ q = 0` (`q = ![ω, k 0, k 1, k 2]`). -/
theorem adm_curved_light_cone_equivalence
    (N sqrtDetγ : ℝ) (hN : 0 < N) (hγ : 0 < sqrtDetγ)
    (γinv : Matrix (Fin 3) (Fin 3) ℝ) (hγsym : γinvᵀ = γinv)
    (ω : ℝ) (k : Fin 3 → ℝ) :
    let K := nnnMetricTensor (admMetricWeights N sqrtDetγ γinv)
    let q : Fin 4 → ℝ := ![ω, k 0, k 1, k 2]
    K = admStiffness N sqrtDetγ γinv ∧
    (1 / admInertia N sqrtDetγ) * dotProduct k (K *ᵥ k) = N ^ 2 * dotProduct k (γinv *ᵥ k) ∧
    (ω ^ 2 = (1 / admInertia N sqrtDetγ) * dotProduct k (K *ᵥ k) ↔
      dotProduct q (admInvMetric4D N γinv *ᵥ q) = 0) := by
  dsimp only
  have hKsym : (admStiffness N sqrtDetγ γinv)ᵀ = admStiffness N sqrtDetγ γinv := by
    rw [admStiffness, Matrix.transpose_smul, hγsym]
  have hK : nnnMetricTensor (admMetricWeights N sqrtDetγ γinv) = admStiffness N sqrtDetγ γinv :=
    nnnMetricTensor_nnnWeightsOfSym _ hKsym
  have hNne : N ≠ 0 := ne_of_gt hN
  have hγne : sqrtDetγ ≠ 0 := ne_of_gt hγ
  have hdisp : (1 / admInertia N sqrtDetγ) * dotProduct k (nnnMetricTensor (admMetricWeights N sqrtDetγ γinv) *ᵥ k) =
      N ^ 2 * dotProduct k (γinv *ᵥ k) := by
    rw [hK, admStiffness, admInertia, Matrix.smul_mulVec, dotProduct_smul, smul_eq_mul]
    field_simp [hNne, hγne]
  have hquad : dotProduct ![ω, k 0, k 1, k 2] (admInvMetric4D N γinv *ᵥ ![ω, k 0, k 1, k 2]) =
      -(ω ^ 2 / N ^ 2) + dotProduct k (γinv *ᵥ k) := by
    simp [dotProduct, Matrix.mulVec, admInvMetric4D, Fin.sum_univ_four, Fin.sum_univ_three]
    ring
  refine ⟨hK, hdisp, ?_⟩
  rw [hdisp, hquad]
  have hN2 : N ^ 2 ≠ 0 := pow_ne_zero 2 hNne
  constructor
  · intro h
    rw [h]
    field_simp [hN2]
    ring
  · intro h
    have h1 : ω ^ 2 / N ^ 2 = dotProduct k (γinv *ᵥ k) := by linarith
    calc ω ^ 2 = N ^ 2 * (ω ^ 2 / N ^ 2) := by field_simp [hN2]
      _ = N ^ 2 * dotProduct k (γinv *ᵥ k) := by rw [h1]

/-- **Master Packaged Theorem 1 (Module 37 — Zero-Kleinman 6D Metric Span, Spin-2 & ADM Light Cone):**
Certifies the exact `ℝ⁶ ↔ Sym₃(ℝ)` NNN FCC stiffness bijection directly on `Foundation.Rung2.δ`
and `diamondFccPair`, uniform-NN zero-Kleinman dipole and relaxed=affine identity for arbitrary
finite NNN modulation amplitude `J` (at `O(k²)`), exact 50/50 NN+NNN calibration, full 5D traceless
spin-2 surjectivity & pairwise orthogonal/independent `spin2Basis` including `h_+ = diag(1,-1,0)`,
and exact covariant zero-shift ADM curved light-cone equivalence. -/
theorem zero_kleinman_6d_metric_span_spin2_and_adm_light_cone :
    -- (1a) Exact 6D bijection ℝ⁶ ↔ Sym₃(ℝ), trace law, uniform isotropy & quadratic form
    ((∀ m : Fin 6, dotProduct (fccVec m) (fccVec m) = 8) ∧
     (∀ J : Fin 6 → ℝ, (nnnMetricTensor J)ᵀ = nnnMetricTensor J) ∧
     (∀ J : Fin 6 → ℝ, (nnnMetricTensor J).trace = 8 * ∑ m : Fin 6, J m) ∧
     (∀ J : Fin 6 → ℝ, (nnnMetricTensor J).trace = 0 ↔ ∑ m : Fin 6, J m = 0) ∧
     (∀ J₀ : ℝ, nnnMetricTensor (fun _ => J₀) = (16 * J₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ)) ∧
     (∀ (J : Fin 6 → ℝ) (v : Fin 3 → ℝ),
        dotProduct v (nnnMetricTensor J *ᵥ v) = ∑ m : Fin 6, J m * (dotProduct v (fccVec m)) ^ 2) ∧
     (∀ M : Matrix (Fin 3) (Fin 3) ℝ, Mᵀ = M → nnnMetricTensor (nnnWeightsOfSym M) = M) ∧
     (∀ J : Fin 6 → ℝ, nnnWeightsOfSym (nnnMetricTensor J) = J)) ∧
    -- (1b) Uniform-NN zero-Kleinman backbone, 50/50 split & full 5D traceless spin-2 basis/surjectivity
    ((∀ (K_nn : ℝ) (J : Fin 6 → ℝ),
        diamondBondDipole (fun _ => K_nn) = 0 ∧
        (K_nn ≠ 0 → diamondRelaxedAcousticMetric (fun _ => K_nn) = diamondAffineTensor (fun _ => K_nn)) ∧
        combinedDiamondMetric K_nn J = (2 * K_nn) • (1 : Matrix (Fin 3) (Fin 3) ℝ) + nnnMetricTensor J) ∧
     (∀ c₀ : ℝ,
        (1 / 2 : ℝ) • diamondAffineTensor (fun _ => c₀ / 4) = (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
        nnnMetricTensor (fun _ => c₀ / 32) = (c₀ / 2) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
        combinedDiamondMetric (c₀ / 4) (fun _ => c₀ / 32) = c₀ • (1 : Matrix (Fin 3) (Fin 3) ℝ)) ∧
     (∀ b : Fin 5,
        (spin2Basis b)ᵀ = spin2Basis b ∧ (spin2Basis b).trace = 0 ∧
        nnnMetricTensor (nnnWeightsOfSym (spin2Basis b)) = spin2Basis b ∧
        ∑ m : Fin 6, nnnWeightsOfSym (spin2Basis b) m = 0) ∧
     (∀ b₁ b₂ : Fin 5, b₁ ≠ b₂ → (spin2Basis b₁ * spin2Basis b₂).trace = 0) ∧
     (∀ c : Fin 5 → ℝ, (∑ b : Fin 5, c b • spin2Basis b) = 0 → ∀ b : Fin 5, c b = 0) ∧
     (∀ M : Matrix (Fin 3) (Fin 3) ℝ, Mᵀ = M → M.trace = 0 →
        ∃ J : Fin 6 → ℝ, (∑ m : Fin 6, J m = 0) ∧ nnnMetricTensor J = M)) ∧
    -- (1c) Exact covariant ADM curved acoustic light cone
    (∀ (N sqrtDetγ : ℝ), 0 < N → 0 < sqrtDetγ →
      ∀ (γinv : Matrix (Fin 3) (Fin 3) ℝ), γinvᵀ = γinv →
      ∀ (ω : ℝ) (k : Fin 3 → ℝ),
        let K := nnnMetricTensor (admMetricWeights N sqrtDetγ γinv)
        let q : Fin 4 → ℝ := ![ω, k 0, k 1, k 2]
        K = admStiffness N sqrtDetγ γinv ∧
        (1 / admInertia N sqrtDetγ) * dotProduct k (K *ᵥ k) = N ^ 2 * dotProduct k (γinv *ᵥ k) ∧
        (ω ^ 2 = (1 / admInertia N sqrtDetγ) * dotProduct k (K *ᵥ k) ↔
          dotProduct q (admInvMetric4D N γinv *ᵥ q) = 0)) := by
  refine ⟨⟨fccVec_normSq, nnnMetricTensor_transpose, nnnMetricTensor_trace,
      fun J => by rw [nnnMetricTensor_trace]; constructor <;> intro h <;> linarith,
      nnnMetricTensor_uniform, nnnMetricTensor_quadratic,
      nnnMetricTensor_nnnWeightsOfSym, nnnWeightsOfSym_nnnMetricTensor⟩,
    ⟨?_, combinedDiamondMetric_50_50_split, spin2Basis_sym_traceless_and_nnn_exact,
      spin2Basis_orthogonal_and_independent.1, spin2Basis_orthogonal_and_independent.2, ?_⟩,
    fun N s hN hs γinv hγ ω k => adm_curved_light_cone_equivalence N s hN hs γinv hγ ω k⟩
  · intro K_nn J
    have hdip : diamondBondDipole (fun _ => K_nn) = 0 := by
      ext i
      fin_cases i <;> simp [diamondBondDipole, diamondBondVec, δ, Fin.sum_univ_four]
    refine ⟨hdip, fun _ => ?_, combinedDiamondMetric_eq K_nn J⟩
    simp [diamondRelaxedAcousticMetric, hdip]; rfl
  · intro M hMsym hMtr
    refine ⟨nnnWeightsOfSym M, ?_, nnnMetricTensor_nnnWeightsOfSym M hMsym⟩
    have ht := nnnMetricTensor_trace (nnnWeightsOfSym M)
    rw [nnnMetricTensor_nnnWeightsOfSym M hMsym, hMtr] at ht
    linarith

end ZeroKleinmanMetricAndADM

/-! ## Part 2: Symanzik Curved-Metric `O(k⁴) ≡ 0` Stencil & Elastic Proper-Length Ward Identity -/

section SymanzikAndElasticDiffeo

/-- 2-shell Symanzik dispersion kernel (`EXP-LP-018` Part 4):
`symanzikDisp θ = (8/3)(1 - cos θ) - (1/6)(1 - cos (2θ)) = θ² - (1/90) θ⁶ + O(θ⁸)`. -/
def symanzikDisp (θ : ℝ) : ℝ :=
  (8 / 3 : ℝ) * (1 - Real.cos θ) - (1 / 6 : ℝ) * (1 - Real.cos (2 * θ))

/-- Exact positivity factorization `symanzikDisp θ = (1/3) (1 - cos θ) (7 - cos θ)`. -/
lemma symanzikDisp_factorization (θ : ℝ) :
    symanzikDisp θ = (1 / 3 : ℝ) * (1 - Real.cos θ) * (7 - Real.cos θ) := by
  rw [symanzikDisp, Real.cos_two_mul]
  ring

/-- Global nonnegativity and strict Brillouin-zone positivity (zero ghost modes). -/
theorem symanzikDisp_nonneg_and_zero_iff (θ : ℝ) :
    0 ≤ symanzikDisp θ ∧ (symanzikDisp θ = 0 ↔ Real.cos θ = 1) := by
  rw [symanzikDisp_factorization]
  have hle : Real.cos θ ≤ 1 := Real.cos_le_one θ
  have h7 : (0 : ℝ) < 7 - Real.cos θ := by linarith [Real.neg_one_le_cos θ]
  constructor
  · positivity
  · constructor
    · intro h
      have h1 : (1 - Real.cos θ) * (7 - Real.cos θ) = 0 := by linarith
      rcases mul_eq_zero.mp h1 with h0 | h0
      · linarith
      · linarith
    · intro h; rw [h]; ring

/-- Elementary global 8th-order Taylor sandwich for `Real.cos` on `ℝ`, proved cleanly by
iterated monotonicity on `[0, ∞)` plus evenness `cos(-x) = cos x`. -/
lemma cos_taylor8_bounds (x : ℝ) :
    1 - x ^ 2 / 2 + x ^ 4 / 24 - x ^ 6 / 720 ≤ Real.cos x ∧
    Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 - x ^ 6 / 720 + x ^ 8 / 40320 := by
  suffices hnonneg : ∀ t : ℝ, 0 ≤ t →
      1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720 ≤ Real.cos t ∧
      Real.cos t ≤ 1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720 + t ^ 8 / 40320 by
    rcases le_total 0 x with hx | hx
    · exact hnonneg x hx
    · have h := hnonneg (-x) (by linarith)
      have hev : (-x) ^ 2 = x ^ 2 ∧ (-x) ^ 4 = x ^ 4 ∧ (-x) ^ 6 = x ^ 6 ∧ (-x) ^ 8 = x ^ 8 :=
        ⟨by ring, by ring, by ring, by ring⟩
      rw [Real.cos_neg, hev.1, hev.2.1, hev.2.2.1, hev.2.2.2] at h
      exact h
  -- Iterated nonnegativity from `cos t ≤ 1` on `[0, ∞)`:
  have step : ∀ (f f' : ℝ → ℝ), f 0 = 0 → (∀ t, HasDerivAt f (f' t) t) →
      (∀ t, 0 ≤ t → 0 ≤ f' t) → ∀ t, 0 ≤ t → 0 ≤ f t := by
    intro f f' h0 hd hnn t ht
    have hm : MonotoneOn f (Set.Ici 0) :=
      monotoneOn_of_deriv_nonneg (convex_Ici 0)
        (fun u _ => (hd u).continuousAt.continuousWithinAt)
        (fun u _ => (hd u).differentiableAt.differentiableWithinAt)
        (fun u hu => by rw [(hd u).deriv]; exact hnn u (le_of_lt (by simpa using hu)))
    have := hm (Set.self_mem_Ici) (Set.mem_Ici.mpr ht) ht
    linarith
  have h1 : ∀ t, 0 ≤ t → 0 ≤ t - Real.sin t :=
    step (fun t => t - Real.sin t) (fun t => 1 - Real.cos t) (by simp)
      (fun t => (hasDerivAt_id t).sub (Real.hasDerivAt_sin t))
      (fun t _ => by linarith [Real.cos_le_one t])
  have h2 : ∀ t, 0 ≤ t → 0 ≤ Real.cos t - (1 - t ^ 2 / 2) :=
    step (fun t => Real.cos t - (1 - t ^ 2 / 2)) (fun t => t - Real.sin t) (by simp)
      (fun t => by
        have := (Real.hasDerivAt_cos t).sub ((hasDerivAt_const t (1 : ℝ)).sub
          (((hasDerivAt_pow 2 t).div_const 2)))
        convert this using 1; ring)
      h1
  have h3 : ∀ t, 0 ≤ t → 0 ≤ Real.sin t - (t - t ^ 3 / 6) :=
    step (fun t => Real.sin t - (t - t ^ 3 / 6)) (fun t => Real.cos t - (1 - t ^ 2 / 2)) (by simp)
      (fun t => by
        have := (Real.hasDerivAt_sin t).sub ((hasDerivAt_id t).sub
          (((hasDerivAt_pow 3 t).div_const 6)))
        convert this using 1; ring)
      h2
  have h4 : ∀ t, 0 ≤ t → 0 ≤ (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t :=
    step (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (fun t => Real.sin t - (t - t ^ 3 / 6)) (by simp)
      (fun t => by
        have := (((hasDerivAt_const t (1 : ℝ)).sub ((hasDerivAt_pow 2 t).div_const 2)).add
          ((hasDerivAt_pow 4 t).div_const 24)).sub (Real.hasDerivAt_cos t)
        convert this using 1; ring)
      h3
  have h5 : ∀ t, 0 ≤ t → 0 ≤ (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t :=
    step (fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t)
      (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t) (by simp)
      (fun t => by
        have := (((hasDerivAt_id t).sub ((hasDerivAt_pow 3 t).div_const 6)).add
          ((hasDerivAt_pow 5 t).div_const 120)).sub (Real.hasDerivAt_sin t)
        convert this using 1; ring)
      h4
  have h6 : ∀ t, 0 ≤ t → 0 ≤ Real.cos t - (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720) :=
    step (fun t => Real.cos t - (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720))
      (fun t => (t - t ^ 3 / 6 + t ^ 5 / 120) - Real.sin t) (by simp)
      (fun t => by
        have := (Real.hasDerivAt_cos t).sub ((((hasDerivAt_const t (1 : ℝ)).sub
          ((hasDerivAt_pow 2 t).div_const 2)).add ((hasDerivAt_pow 4 t).div_const 24)).sub
          ((hasDerivAt_pow 6 t).div_const 720))
        convert this using 1; ring)
      h5
  have h7 : ∀ t, 0 ≤ t → 0 ≤ Real.sin t - (t - t ^ 3 / 6 + t ^ 5 / 120 - t ^ 7 / 5040) :=
    step (fun t => Real.sin t - (t - t ^ 3 / 6 + t ^ 5 / 120 - t ^ 7 / 5040))
      (fun t => Real.cos t - (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720)) (by simp)
      (fun t => by
        have := (Real.hasDerivAt_sin t).sub ((((hasDerivAt_id t).sub
          ((hasDerivAt_pow 3 t).div_const 6)).add ((hasDerivAt_pow 5 t).div_const 120)).sub
          ((hasDerivAt_pow 7 t).div_const 5040))
        convert this using 1; ring)
      h6
  have h8 : ∀ t, 0 ≤ t → 0 ≤ (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720 + t ^ 8 / 40320) - Real.cos t :=
    step (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24 - t ^ 6 / 720 + t ^ 8 / 40320) - Real.cos t)
      (fun t => Real.sin t - (t - t ^ 3 / 6 + t ^ 5 / 120 - t ^ 7 / 5040)) (by simp)
      (fun t => by
        have := (((((hasDerivAt_const t (1 : ℝ)).sub ((hasDerivAt_pow 2 t).div_const 2)).add
          ((hasDerivAt_pow 4 t).div_const 24)).sub ((hasDerivAt_pow 6 t).div_const 720)).add
          ((hasDerivAt_pow 8 t).div_const 40320)).sub (Real.hasDerivAt_cos t)
        convert this using 1; ring)
      h7
  intro t ht
  exact ⟨by linarith [h6 t ht], by linarith [h8 t ht]⟩

/-- Global 8th-order error envelope for `symanzikDisp θ`:
`-(1/15120) θ⁸ ≤ symanzikDisp θ - (θ² - θ⁶ / 90) ≤ (2/1890) θ⁸` (so `|...| ≤ θ⁸ / 900`). -/
lemma symanzikDisp_taylor6_envelope (θ : ℝ) :
    -(θ ^ 8 / 900) ≤ symanzikDisp θ - (θ ^ 2 - θ ^ 6 / 90) ∧
    symanzikDisp θ - (θ ^ 2 - θ ^ 6 / 90) ≤ θ ^ 8 / 900 := by
  have h1 := cos_taylor8_bounds θ
  have h2 := cos_taylor8_bounds (2 * θ)
  have _ : 0 ≤ θ ^ 8 := by positivity
  rw [symanzikDisp]
  constructor <;> nlinarith

/-- Exact `O(θ²)`, `O(θ⁴) ≡ 0`, and `O(θ⁶) = -1/90` continuum limits of `symanzikDisp`. -/
theorem symanzikDisp_tendsto_limits :
    Tendsto (fun θ : ℝ => symanzikDisp θ / θ ^ 2) (𝓝[≠] 0) (𝓝 1) ∧
    Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 4) (𝓝[≠] 0) (𝓝 0) ∧
    Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 6) (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ))) := by
  have hlim6 : Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 6) (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ))) := by
    refine tendsto_of_tendsto_of_tendsto_of_le_of_le'
      (g := fun θ : ℝ => -(1 / 90 : ℝ) - θ ^ 2 / 900)
      (h := fun θ : ℝ => -(1 / 90 : ℝ) + θ ^ 2 / 900) ?_ ?_ ?_ ?_
    · have hc : Continuous (fun θ : ℝ => -(1 / 90 : ℝ) - θ ^ 2 / 900) := by fun_prop
      simpa using (hc.continuousAt (x := 0)).tendsto.mono_left nhdsWithin_le_nhds
    · have hc : Continuous (fun θ : ℝ => -(1 / 90 : ℝ) + θ ^ 2 / 900) := by fun_prop
      simpa using (hc.continuousAt (x := 0)).tendsto.mono_left nhdsWithin_le_nhds
    · filter_upwards [self_mem_nhdsWithin] with θ hθ
      have hθne : θ ≠ 0 := hθ
      have hpos : 0 < θ ^ 6 := by positivity
      have henv := (symanzikDisp_taylor6_envelope θ).1
      rw [le_div_iff₀ hpos]
      nlinarith
    · filter_upwards [self_mem_nhdsWithin] with θ hθ
      have hθne : θ ≠ 0 := hθ
      have hpos : 0 < θ ^ 6 := by positivity
      have henv := (symanzikDisp_taylor6_envelope θ).2
      rw [div_le_iff₀ hpos]
      nlinarith
  have hlim4 : Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 4) (𝓝[≠] 0) (𝓝 0) := by
    have hmul : Tendsto (fun θ : ℝ => ((symanzikDisp θ - θ ^ 2) / θ ^ 6) * θ ^ 2)
        (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ) * 0 ^ 2)) :=
      hlim6.mul (((continuous_pow 2).continuousAt.tendsto).mono_left nhdsWithin_le_nhds)
    simp only [zero_pow (by norm_num : 2 ≠ 0), mul_zero] at hmul
    refine hmul.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with θ hθ
    have hθne : θ ≠ 0 := hθ
    field_simp [hθne]
  have hlim2 : Tendsto (fun θ : ℝ => symanzikDisp θ / θ ^ 2) (𝓝[≠] 0) (𝓝 1) := by
    have hadd : Tendsto (fun θ : ℝ => ((symanzikDisp θ - θ ^ 2) / θ ^ 4) * θ ^ 2 + 1)
        (𝓝[≠] 0) (𝓝 (0 * 0 ^ 2 + 1)) :=
      (hlim4.mul (((continuous_pow 2).continuousAt.tendsto).mono_left nhdsWithin_le_nhds)).add
        tendsto_const_nhds
    simp only [zero_mul, zero_add] at hadd
    refine hadd.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with θ hθ
    have hθne : θ ≠ 0 := hθ
    field_simp [hθne]
    ring
  exact ⟨hlim2, hlim4, hlim6⟩

/-- Curved-metric 6-bond 2-shell Symanzik dispersion operator on the 3D diamond FCC shell. -/
def symanzikCurvedDisp (M : Matrix (Fin 3) (Fin 3) ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∑ m : Fin 6, nnnWeightsOfSym M m * symanzikDisp (dotProduct k (fccVec m))

/-- **Universal Curved-Metric `O(k⁴) ≡ 0` Cancellation Theorem:**
For EVERY symmetric `3 × 3` spatial stiffness matrix `M` (`Mᵀ = M`) and EVERY direction
`n : Fin 3 → ℝ`, `symanzikCurvedDisp M (t • n)` recovers `nᵀ M n` at `O(t²)`, has
**identically zero `O(t⁴)` dispersion defect**, and has exact `O(t⁶)` leading remainder
`-(1/90) ∑ m, nnnWeightsOfSym M m * (n · u_m)⁶`. -/
theorem symanzikCurvedDisp_ok4_cancellation
    (M : Matrix (Fin 3) (Fin 3) ℝ) (hM : Mᵀ = M) (n : Fin 3 → ℝ) :
    Tendsto (fun t : ℝ => symanzikCurvedDisp M (t • n) / t ^ 2) (𝓝[≠] 0) (𝓝 (dotProduct n (M *ᵥ n))) ∧
    Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 4)
      (𝓝[≠] 0) (𝓝 0) ∧
    Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 6)
      (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ) * ∑ m : Fin 6, nnnWeightsOfSym M m * (dotProduct n (fccVec m)) ^ 6)) := by
  have hquad : dotProduct n (M *ᵥ n) =
      ∑ m : Fin 6, nnnWeightsOfSym M m * (dotProduct n (fccVec m)) ^ 2 := by
    have hrec := nnnMetricTensor_nnnWeightsOfSym M hM
    conv_lhs => rw [← hrec]
    exact nnnMetricTensor_quadratic (nnnWeightsOfSym M) n
  -- Per-bond `O(t⁶)` limit:
  have hterm6 : ∀ m : Fin 6,
      Tendsto (fun t : ℝ => nnnWeightsOfSym M m *
          ((symanzikDisp (t * dotProduct n (fccVec m)) - (t * dotProduct n (fccVec m)) ^ 2) / t ^ 6))
        (𝓝[≠] 0) (𝓝 (nnnWeightsOfSym M m * (-(1 / 90 : ℝ) * (dotProduct n (fccVec m)) ^ 6))) := by
    intro m
    set α := dotProduct n (fccVec m)
    by_cases hα : α = 0
    · have hfn : (fun t : ℝ => nnnWeightsOfSym M m *
          ((symanzikDisp (t * α) - (t * α) ^ 2) / t ^ 6)) = fun _ => 0 := by
        ext t; simp [hα, symanzikDisp]
      rw [hfn, hα]
      simp
    · have hscale : Tendsto (fun t : ℝ => t * α) (𝓝[≠] 0) (𝓝[≠] 0) := by
        rw [tendsto_nhdsWithin_iff]
        refine ⟨?_, ?_⟩
        · have hc : Continuous (fun t : ℝ => t * α) := continuous_id.mul continuous_const
          simpa using (hc.continuousAt (x := 0)).tendsto.mono_left nhdsWithin_le_nhds
        · filter_upwards [self_mem_nhdsWithin] with t ht
          exact mul_ne_zero ht hα
      have hcomp := (symanzikDisp_tendsto_limits.2.2.comp hscale).mul_const (α ^ 6)
      have hconst := hcomp.const_mul (nnnWeightsOfSym M m)
      refine hconst.congr' ?_
      filter_upwards [self_mem_nhdsWithin] with t ht
      have htne : t ≠ 0 := ht
      dsimp only [Function.comp_apply]
      field_simp [htne, hα]
  have hsum6 : Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 6)
      (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ) * ∑ m : Fin 6, nnnWeightsOfSym M m * (dotProduct n (fccVec m)) ^ 6)) := by
    have hs := tendsto_finsetSum Finset.univ (fun m _ => hterm6 m)
    have htarget : (∑ m : Fin 6, nnnWeightsOfSym M m * (-(1 / 90 : ℝ) * (dotProduct n (fccVec m)) ^ 6)) =
        -(1 / 90 : ℝ) * ∑ m : Fin 6, nnnWeightsOfSym M m * (dotProduct n (fccVec m)) ^ 6 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun m _ => by ring
    rw [htarget] at hs
    refine hs.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    have htne : t ≠ 0 := ht
    rw [symanzikCurvedDisp, hquad, Finset.mul_sum, ← Finset.sum_sub_distrib, Finset.sum_div]
    refine Finset.sum_congr rfl fun m _ => ?_
    rw [smul_dotProduct, smul_eq_mul]
    field_simp [htne]
  have hsum4 : Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 4)
      (𝓝[≠] 0) (𝓝 0) := by
    have hmul := hsum6.mul (((continuous_pow 2).continuousAt.tendsto).mono_left nhdsWithin_le_nhds)
    simp only [zero_pow (by norm_num : 2 ≠ 0), mul_zero] at hmul
    refine hmul.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    have htne : t ≠ 0 := ht
    field_simp [htne]
  have hsum2 : Tendsto (fun t : ℝ => symanzikCurvedDisp M (t • n) / t ^ 2)
      (𝓝[≠] 0) (𝓝 (dotProduct n (M *ᵥ n))) := by
    have hadd := (hsum4.mul (((continuous_pow 2).continuousAt.tendsto).mono_left nhdsWithin_le_nhds)).add
      (tendsto_const_nhds (x := dotProduct n (M *ᵥ n)))
    simp only [zero_mul, zero_add] at hadd
    refine hadd.congr' ?_
    filter_upwards [self_mem_nhdsWithin] with t ht
    have htne : t ≠ 0 := ht
    field_simp [htne]
    ring
  exact ⟨hsum2, hsum4, hsum6⟩

/-- Global nonnegativity of 3D `symanzikCurvedDisp M` on the positive-weight FCC cone
`∀ m, 0 ≤ nnnWeightsOfSym M m`, together with strict positivity of all 6 weights for isotropic
metrics `c₀ • I₃` (`c₀ > 0`). -/
lemma symanzikCurvedDisp_positive_cone :
    (∀ (M : Matrix (Fin 3) (Fin 3) ℝ), (∀ m : Fin 6, 0 ≤ nnnWeightsOfSym M m) →
      ∀ k : Fin 3 → ℝ, 0 ≤ symanzikCurvedDisp M k) ∧
    (∀ c₀ : ℝ, 0 < c₀ → ∀ m : Fin 6, 0 < nnnWeightsOfSym (c₀ • (1 : Matrix (Fin 3) (Fin 3) ℝ)) m) := by
  constructor
  · intro M hpos k
    exact Finset.sum_nonneg fun m _ =>
      mul_nonneg (hpos m) (symanzikDisp_nonneg_and_zero_iff (dotProduct k (fccVec m))).1
  · intro c₀ hc₀ m
    fin_cases m <;> simp [nnnWeightsOfSym] <;> linarith

/-- Induced spatial metric `γ(A) = (A⁻¹)ᵀ A⁻¹` for an elastic grid vertex deformation `r' = A r`. -/
def elasticMetric (A : Matrix (Fin 3) (Fin 3) ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  A⁻¹ᵀ * A⁻¹

/-- Elastic proper-length grid invariance (`EXP-LP-018` Part 1):
for any invertible `A` (`IsUnit A.det`), `γ = (A⁻¹)ᵀ A⁻¹` is symmetric positive-definite,
preserves proper bond lengths `(A u)ᵀ γ (A u) = uᵀ u`, preserves Bloch phases
`((A⁻¹)ᵀ k) · (A u) = k · u`, and leaves ANY Bloch-phase dispersion functional invariant. -/
theorem elastic_grid_proper_length_and_bloch_invariance
    (A : Matrix (Fin 3) (Fin 3) ℝ) (hA : IsUnit A.det) :
    let γ := elasticMetric A
    γᵀ = γ ∧
    (∀ v : Fin 3 → ℝ, v ≠ 0 → 0 < dotProduct v (γ *ᵥ v)) ∧
    (∀ u : Fin 3 → ℝ, dotProduct (A *ᵥ u) (γ *ᵥ (A *ᵥ u)) = dotProduct u u) ∧
    (∀ k u : Fin 3 → ℝ, dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ u) = dotProduct k u) ∧
    (∀ (F : (Fin 6 → ℝ) → ℝ) (k : Fin 3 → ℝ),
      F (fun m => dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ fccVec m)) =
      F (fun m => dotProduct k (fccVec m))) := by
  dsimp only
  have hinvL : A⁻¹ * A = 1 := Matrix.nonsing_inv_mul A hA
  have hinvR : A * A⁻¹ = 1 := Matrix.mul_nonsing_inv A hA
  have hsym : (elasticMetric A)ᵀ = elasticMetric A := by
    simp [elasticMetric, Matrix.transpose_mul]
  have hpd : ∀ v : Fin 3 → ℝ, v ≠ 0 → 0 < dotProduct v (elasticMetric A *ᵥ v) := by
    intro v hv
    have hrew : dotProduct v (elasticMetric A *ᵥ v) = dotProduct (A⁻¹ *ᵥ v) (A⁻¹ *ᵥ v) := by
      rw [elasticMetric, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec,
        Matrix.vecMul_transpose]
    rw [hrew]
    have hne : A⁻¹ *ᵥ v ≠ 0 := by
      intro h0
      apply hv
      calc v = (1 : Matrix (Fin 3) (Fin 3) ℝ) *ᵥ v := by simp
        _ = (A * A⁻¹) *ᵥ v := by rw [hinvR]
        _ = A *ᵥ (A⁻¹ *ᵥ v) := by rw [Matrix.mulVec_mulVec]
        _ = 0 := by rw [h0, Matrix.mulVec_zero]
    have hex : ∃ i : Fin 3, (A⁻¹ *ᵥ v) i ≠ 0 := by
      by_contra hall
      push Not at hall
      exact hne (funext hall)
    rcases hex with ⟨i₀, hi₀⟩
    have hsum : dotProduct (A⁻¹ *ᵥ v) (A⁻¹ *ᵥ v) = ∑ i : Fin 3, (A⁻¹ *ᵥ v) i ^ 2 := by
      simp [dotProduct, sq]
    rw [hsum]
    exact Finset.sum_pos' (fun i _ => sq_nonneg _) ⟨i₀, Finset.mem_univ i₀, sq_pos_of_ne_zero hi₀⟩
  have hlen : ∀ u : Fin 3 → ℝ, dotProduct (A *ᵥ u) (elasticMetric A *ᵥ (A *ᵥ u)) = dotProduct u u := by
    intro u
    rw [elasticMetric, ← Matrix.mulVec_mulVec, Matrix.dotProduct_mulVec, Matrix.vecMul_transpose,
      Matrix.mulVec_mulVec, hinvL, Matrix.one_mulVec]
  have hphase : ∀ k u : Fin 3 → ℝ, dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ u) = dotProduct k u := by
    intro k u
    rw [Matrix.dotProduct_mulVec, Matrix.vecMul_mulVec, Matrix.transpose_transpose, hinvL,
      Matrix.vecMul_one]
  have hF : ∀ (F : (Fin 6 → ℝ) → ℝ) (k : Fin 3 → ℝ),
      F (fun m => dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ fccVec m)) =
      F (fun m => dotProduct k (fccVec m)) := by
    intro F k
    congr 1
    ext m
    exact hphase k (fccVec m)
  exact ⟨hsym, hpd, hlen, hphase, hF⟩

/-- Explicit diagonal elastic deformation `A(Ψ, h_+) = diag(e^{Ψ - h_+/2}, e^{Ψ + h_+/2}, e^Ψ)`
inducing `newtonianPlusMetric3D Ψ h_+` via `elasticMetric A = (A⁻¹)ᵀ A⁻¹`. -/
def newtonianPlusDeform (Ψ hp : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![Real.exp (Ψ - hp / 2), 0, 0;
     0, Real.exp (Ψ + hp / 2), 0;
     0, 0, Real.exp Ψ]

/-- Diagonal Newtonian + `h_+` spatial metric `γ(Ψ, h_+) = diag(e^{-2Ψ + h_+}, e^{-2Ψ - h_+}, e^{-2Ψ})`. -/
def newtonianPlusMetric3D (Ψ hp : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![Real.exp (-2 * Ψ + hp), 0, 0;
     0, Real.exp (-2 * Ψ - hp), 0;
     0, 0, Real.exp (-2 * Ψ)]

/-- Explicit bridge connecting `elasticMetric` to `newtonianPlusMetric3D` and proving the
Jacobian volume identity `(det A)⁻¹ = √(det γ) = e^{-3Ψ}`. -/
lemma elasticMetric_newtonianPlusDeform_bridge (Ψ hp : ℝ) :
    (newtonianPlusDeform Ψ hp).det = Real.exp (3 * Ψ) ∧
    IsUnit (newtonianPlusDeform Ψ hp).det ∧
    elasticMetric (newtonianPlusDeform Ψ hp) = newtonianPlusMetric3D Ψ hp ∧
    ((newtonianPlusDeform Ψ hp).det)⁻¹ = Real.sqrt (newtonianPlusMetric3D Ψ hp).det := by
  have hdetA : (newtonianPlusDeform Ψ hp).det = Real.exp (3 * Ψ) := by
    simp [newtonianPlusDeform, Matrix.det_fin_three, ← Real.exp_add]
    ring
  have hunitA : IsUnit (newtonianPlusDeform Ψ hp).det := by
    rw [hdetA]; exact isUnit_iff_ne_zero.mpr (ne_of_gt (Real.exp_pos _))
  let invA : Matrix (Fin 3) (Fin 3) ℝ :=
    !![Real.exp (-Ψ + hp / 2), 0, 0;
       0, Real.exp (-Ψ - hp / 2), 0;
       0, 0, Real.exp (-Ψ)]
  have hmul : invA * newtonianPlusDeform Ψ hp = 1 := by
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [invA, newtonianPlusDeform, Matrix.mul_apply, Fin.sum_univ_three, ← Real.exp_add]
  have hinvA : (newtonianPlusDeform Ψ hp)⁻¹ = invA :=
    Matrix.inv_eq_left_inv hmul
  have hel : elasticMetric (newtonianPlusDeform Ψ hp) = newtonianPlusMetric3D Ψ hp := by
    rw [elasticMetric, hinvA]
    ext i j
    fin_cases i <;> fin_cases j <;>
      simp [invA, newtonianPlusMetric3D, Matrix.mul_apply, Fin.sum_univ_three, ← Real.exp_add] <;> ring
  have hdetG : (newtonianPlusMetric3D Ψ hp).det = Real.exp (-6 * Ψ) := by
    simp [newtonianPlusMetric3D, Matrix.det_fin_three, ← Real.exp_add]
    ring
  have hjac : ((newtonianPlusDeform Ψ hp).det)⁻¹ = Real.sqrt (newtonianPlusMetric3D Ψ hp).det := by
    rw [hdetA, hdetG, ← Real.exp_neg]
    have hsq : Real.sqrt (Real.exp (-6 * Ψ)) = Real.exp (-3 * Ψ) := by
      rw [show (-6 * Ψ : ℝ) = (-3 * Ψ) + (-3 * Ψ) by ring, Real.exp_add,
        Real.sqrt_mul_self (le_of_lt (Real.exp_pos _))]
    rw [hsq]
    congr 1; ring
  exact ⟨hdetA, hunitA, hel, hjac⟩

/-- Raw zero-regulator covariant zero-point energy density on an elastic proper-length grid
(positing `f_raw = f₀ * N(Φ) * √(det γ)` with `N(Φ) = e^Φ`). -/
def elasticRawZPE (f₀ Φ Ψ hp : ℝ) : ℝ :=
  f₀ * Real.exp Φ * Real.sqrt (newtonianPlusMetric3D Ψ hp).det

/-- **Exact Elastic-Grid Zero-Regulator Diffeomorphism Ward Identities (`EXP-LP-018` Part 1):**
`det γ(Ψ, h_+) = e^{-6Ψ}` (exact `h_+`-independence), `f_raw = f₀ e^{Φ - 3Ψ}`, exact zero graviton
mass derivatives (`∂_{h_+} f_raw = 0`, `∂²_{h_+} f_raw = 0`), and exact `√(-g)` Ward derivatives
`∂_Φ f_raw|_0 = f₀` and `∂_Ψ f_raw|_0 = -3 f₀`. -/
theorem elastic_raw_zpe_ward_identities (f₀ : ℝ) :
    (∀ Ψ hp : ℝ, (newtonianPlusMetric3D Ψ hp).det = Real.exp (-6 * Ψ)) ∧
    (∀ Φ Ψ hp : ℝ, elasticRawZPE f₀ Φ Ψ hp = f₀ * Real.exp (Φ - 3 * Ψ)) ∧
    (∀ Φ Ψ hp : ℝ, HasDerivAt (fun h => elasticRawZPE f₀ Φ Ψ h) 0 hp) ∧
    (∀ Φ Ψ hp : ℝ, HasDerivAt (fun h => deriv (fun h' => elasticRawZPE f₀ Φ Ψ h') h) 0 hp) ∧
    HasDerivAt (fun Φ => elasticRawZPE f₀ Φ 0 0) f₀ 0 ∧
    HasDerivAt (fun Ψ => elasticRawZPE f₀ 0 Ψ 0) (-3 * f₀) 0 := by
  have hdet : ∀ Ψ hp : ℝ, (newtonianPlusMetric3D Ψ hp).det = Real.exp (-6 * Ψ) := by
    intro Ψ hp
    simp [newtonianPlusMetric3D, Matrix.det_fin_three, ← Real.exp_add]
    ring
  have hfraw : ∀ Φ Ψ hp : ℝ, elasticRawZPE f₀ Φ Ψ hp = f₀ * Real.exp (Φ - 3 * Ψ) := by
    intro Φ Ψ hp
    rw [elasticRawZPE, hdet]
    have hsq : Real.sqrt (Real.exp (-6 * Ψ)) = Real.exp (-3 * Ψ) := by
      rw [show (-6 * Ψ : ℝ) = (-3 * Ψ) + (-3 * Ψ) by ring, Real.exp_add,
        Real.sqrt_mul_self (le_of_lt (Real.exp_pos _))]
    rw [hsq, mul_assoc, ← Real.exp_add]
    congr 2; ring
  have hdh : ∀ Φ Ψ hp : ℝ, HasDerivAt (fun h => elasticRawZPE f₀ Φ Ψ h) 0 hp := by
    intro Φ Ψ hp
    have hconst : (fun h => elasticRawZPE f₀ Φ Ψ h) = fun _ => f₀ * Real.exp (Φ - 3 * Ψ) := by
      ext h; exact hfraw Φ Ψ h
    rw [hconst]
    exact hasDerivAt_const hp _
  have hd2h : ∀ Φ Ψ hp : ℝ,
      HasDerivAt (fun h => deriv (fun h' => elasticRawZPE f₀ Φ Ψ h') h) 0 hp := by
    intro Φ Ψ hp
    have hzero : (fun h => deriv (fun h' => elasticRawZPE f₀ Φ Ψ h') h) = fun _ => 0 := by
      ext h; exact (hdh Φ Ψ h).deriv
    rw [hzero]
    exact hasDerivAt_const hp _
  have hdPhi : HasDerivAt (fun Φ => elasticRawZPE f₀ Φ 0 0) f₀ 0 := by
    have hfn : (fun Φ => elasticRawZPE f₀ Φ 0 0) = fun Φ => f₀ * Real.exp Φ := by
      ext Φ; rw [hfraw]; simp
    rw [hfn]
    simpa using (Real.hasDerivAt_exp 0).const_mul f₀
  have hdPsi : HasDerivAt (fun Ψ => elasticRawZPE f₀ 0 Ψ 0) (-3 * f₀) 0 := by
    have hfn : (fun Ψ => elasticRawZPE f₀ 0 Ψ 0) = fun Ψ => f₀ * Real.exp (-3 * Ψ) := by
      ext Ψ; rw [hfraw]; simp
    rw [hfn]
    have hlin : HasDerivAt (fun Ψ : ℝ => -3 * Ψ) (-3) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).const_mul (-3 : ℝ)
    have hexp : HasDerivAt (fun Ψ : ℝ => Real.exp (-3 * Ψ)) (Real.exp (-3 * 0) * (-3)) 0 :=
      (Real.hasDerivAt_exp (-3 * 0)).comp 0 hlin
    have hmul := hexp.const_mul f₀
    convert hmul using 1
    simp; ring
  exact ⟨hdet, hfraw, hdh, hd2h, hdPhi, hdPsi⟩

/-- **Master Packaged Theorem 2 (Module 37 — Symanzik `O(k⁴) ≡ 0` Curved-Metric Stencil &
Elastic Proper-Length Grid Diffeomorphism Ward Identity):**
Unifies strict Brillouin-zone positivity, global 8th-order Taylor envelope, and exact
`O(θ²) / O(θ⁴)=0 / O(θ⁶)=-1/90` limits of the 2-shell Symanzik kernel, universal `O(k⁴) ≡ 0`
cancellation across every curved symmetric 3-metric `M` and direction `n` + positive-weight cone
nonnegativity, exact elastic proper-length & Bloch-phase invariance for every invertible `A`,
explicit `elasticMetric (newtonianPlusDeform Ψ hp) = newtonianPlusMetric3D Ψ hp` Jacobian bridge,
and exact zero-regulator graviton-mass (`m_TT² ≡ 0`) & `-3 : 1` covariant `√(-g)` Ward identities. -/
theorem symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward :
    -- (2a) 2-shell Symanzik positivity, global envelope, curved-metric O(k⁴) ≡ 0 & positive cone
    ((∀ θ : ℝ, symanzikDisp θ = (1 / 3 : ℝ) * (1 - Real.cos θ) * (7 - Real.cos θ) ∧
        0 ≤ symanzikDisp θ ∧ (symanzikDisp θ = 0 ↔ Real.cos θ = 1)) ∧
     (∀ θ : ℝ, -(θ ^ 8 / 900) ≤ symanzikDisp θ - (θ ^ 2 - θ ^ 6 / 90) ∧
        symanzikDisp θ - (θ ^ 2 - θ ^ 6 / 90) ≤ θ ^ 8 / 900) ∧
     Tendsto (fun θ : ℝ => symanzikDisp θ / θ ^ 2) (𝓝[≠] 0) (𝓝 1) ∧
     Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 4) (𝓝[≠] 0) (𝓝 0) ∧
     Tendsto (fun θ : ℝ => (symanzikDisp θ - θ ^ 2) / θ ^ 6) (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ))) ∧
     (∀ (M : Matrix (Fin 3) (Fin 3) ℝ), Mᵀ = M → ∀ n : Fin 3 → ℝ,
       Tendsto (fun t : ℝ => symanzikCurvedDisp M (t • n) / t ^ 2) (𝓝[≠] 0) (𝓝 (dotProduct n (M *ᵥ n))) ∧
       Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 4)
         (𝓝[≠] 0) (𝓝 0) ∧
       Tendsto (fun t : ℝ => (symanzikCurvedDisp M (t • n) - t ^ 2 * dotProduct n (M *ᵥ n)) / t ^ 6)
         (𝓝[≠] 0) (𝓝 (-(1 / 90 : ℝ) * ∑ m : Fin 6, nnnWeightsOfSym M m * (dotProduct n (fccVec m)) ^ 6))) ∧
     (∀ (M : Matrix (Fin 3) (Fin 3) ℝ), (∀ m : Fin 6, 0 ≤ nnnWeightsOfSym M m) →
       ∀ k : Fin 3 → ℝ, 0 ≤ symanzikCurvedDisp M k) ∧
     (∀ c₀ : ℝ, 0 < c₀ → ∀ m : Fin 6, 0 < nnnWeightsOfSym (c₀ • (1 : Matrix (Fin 3) (Fin 3) ℝ)) m)) ∧
    -- (2b) Elastic proper-length invariance, explicit deformation bridge & zero-regulator Ward identities
    ((∀ (A : Matrix (Fin 3) (Fin 3) ℝ), IsUnit A.det →
        let γ := elasticMetric A
        γᵀ = γ ∧
        (∀ v : Fin 3 → ℝ, v ≠ 0 → 0 < dotProduct v (γ *ᵥ v)) ∧
        (∀ u : Fin 3 → ℝ, dotProduct (A *ᵥ u) (γ *ᵥ (A *ᵥ u)) = dotProduct u u) ∧
        (∀ k u : Fin 3 → ℝ, dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ u) = dotProduct k u) ∧
        (∀ (F : (Fin 6 → ℝ) → ℝ) (k : Fin 3 → ℝ),
          F (fun m => dotProduct (A⁻¹ᵀ *ᵥ k) (A *ᵥ fccVec m)) =
          F (fun m => dotProduct k (fccVec m)))) ∧
     (∀ Ψ hp : ℝ,
        (newtonianPlusDeform Ψ hp).det = Real.exp (3 * Ψ) ∧
        IsUnit (newtonianPlusDeform Ψ hp).det ∧
        elasticMetric (newtonianPlusDeform Ψ hp) = newtonianPlusMetric3D Ψ hp ∧
        ((newtonianPlusDeform Ψ hp).det)⁻¹ = Real.sqrt (newtonianPlusMetric3D Ψ hp).det) ∧
     (∀ f₀ : ℝ,
        (∀ Ψ hp : ℝ, (newtonianPlusMetric3D Ψ hp).det = Real.exp (-6 * Ψ)) ∧
        (∀ Φ Ψ hp : ℝ, elasticRawZPE f₀ Φ Ψ hp = f₀ * Real.exp (Φ - 3 * Ψ)) ∧
        (∀ Φ Ψ hp : ℝ, HasDerivAt (fun h => elasticRawZPE f₀ Φ Ψ h) 0 hp) ∧
        (∀ Φ Ψ hp : ℝ, HasDerivAt (fun h => deriv (fun h' => elasticRawZPE f₀ Φ Ψ h') h) 0 hp) ∧
        HasDerivAt (fun Φ => elasticRawZPE f₀ Φ 0 0) f₀ 0 ∧
        HasDerivAt (fun Ψ => elasticRawZPE f₀ 0 Ψ 0) (-3 * f₀) 0)) :=
  ⟨⟨fun θ => ⟨symanzikDisp_factorization θ, (symanzikDisp_nonneg_and_zero_iff θ).1,
      (symanzikDisp_nonneg_and_zero_iff θ).2⟩,
    symanzikDisp_taylor6_envelope,
    symanzikDisp_tendsto_limits.1, symanzikDisp_tendsto_limits.2.1, symanzikDisp_tendsto_limits.2.2,
    symanzikCurvedDisp_ok4_cancellation,
    symanzikCurvedDisp_positive_cone.1, symanzikCurvedDisp_positive_cone.2⟩,
   ⟨elastic_grid_proper_length_and_bloch_invariance,
    elasticMetric_newtonianPlusDeform_bridge,
    elastic_raw_zpe_ward_identities⟩⟩

end SymanzikAndElasticDiffeo

/-! ## Part 3: Linearized 3+1D Einstein–Hilbert / Bianchi / PPN `γ = +1` & `4B + 1F` Supertrace -/

section LinearizedEinsteinAndSupertrace

/-- Diagonal 3+1D Minkowski signature `η = (-1, +1, +1, +1)` (natural units `c = 1`). -/
def eta4 : Fin 4 → ℝ
  | 0 => -1
  | 1 => 1
  | 2 => 1
  | 3 => 1

lemma eta4_sq (μ : Fin 4) : eta4 μ * eta4 μ = 1 := by
  fin_cases μ <;> simp [eta4]

/-- Minkowski trace `h_tr = η^{αβ} h_{αβ}` of a `4 × 4` perturbation `h`. -/
def minkTrace (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  ∑ α : Fin 4, eta4 α * h α α

/-- Minkowski momentum norm squared `k² = η^{αβ} k_α k_β`. -/
def minkNormSq (k : Fin 4 → ℝ) : ℝ :=
  ∑ α : Fin 4, eta4 α * k α * k α

/-- Momentum-space divergence `(div h)_ν = η^{αβ} k_α h_{βν}`. -/
def minkDiv (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) (ν : Fin 4) : ℝ :=
  ∑ α : Fin 4, eta4 α * k α * h α ν

/-- Exact momentum-space linearized Einstein tensor `2 G^{(1)}_{μν}(k, h)` on `(-,+,+,+)` Minkowski:
`2 G^{(1)}_{μν} = k² h_{μν} - k_μ (div h)_ν - k_ν (div h)_μ + k_μ k_ν h_tr
                  + η_{μν} (k · div h - k² h_tr)`. -/
def linEinstein2 (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν =>
    minkNormSq k * h μ ν
    - k μ * minkDiv k h ν
    - k ν * minkDiv k h μ
    + k μ * k ν * minkTrace h
    + (if μ = ν then eta4 μ else 0) *
        ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h)

/-- Pure linearized diffeomorphism / gauge perturbation `h_{μν} = k_μ ξ_ν + k_ν ξ_μ`. -/
def gaugePert (k ξ : Fin 4 → ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  Matrix.of fun μ ν => k μ * ξ ν + k ν * ξ μ

/-- Quadratic momentum-space Einstein contraction `h^{μν} (2 G^{(1)}_{μν}(k, h))`
(equals `-(4 / κ)` times the Lorentzian Einstein–Hilbert quadratic Lagrangian `linEinsteinLagrangian`). -/
def linEinsteinAction (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  ∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * linEinstein2 k h μ ν

/-- Lorentzian linearized Einstein–Hilbert quadratic Lagrangian density in `(-,+,+,+)` signature
(`κ = 1 / (16 π G) > 0`): `L_EH(κ, k, h) = -(κ / 4) * h^{μν} (2 G^{(1)}_{μν})`, giving positive
kinetic sign `+(κ / 2)(ω² - k_z²)(h_+² + h_×²)` on TT waves and attractive gravity with matter
coupling `L_m = +(1 / 2) T^{μν} h_{μν} = -ρ Φ`. -/
def linEinsteinLagrangian (κ : ℝ) (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  -(κ / 4) * linEinsteinAction k h

/-- **Symmetry, Exact Linearized Diffeomorphism Gauge Invariance & Exact Contracted Bianchi
Identity of `linEinstein2`:** -/
theorem linEinstein2_symmetry_gauge_invariance_and_bianchi :
    (∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      (linEinstein2 k h)ᵀ = linEinstein2 k h) ∧
    (∀ (k ξ : Fin 4 → ℝ), (gaugePert k ξ)ᵀ = gaugePert k ξ ∧
      linEinstein2 k (gaugePert k ξ) = 0) ∧
    (∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      ∀ ν : Fin 4, ∑ μ : Fin 4, eta4 μ * k μ * linEinstein2 k h μ ν = 0) := by
  refine ⟨?_, ?_, ?_⟩
  · intro k h hsym
    ext μ ν
    have hμν : h ν μ = h μ ν := by
      simpa [Matrix.transpose_apply] using congrFun (congrFun hsym μ) ν
    simp only [Matrix.transpose_apply, linEinstein2, Matrix.of_apply, hμν]
    by_cases heq : ν = μ
    · subst heq; ring
    · have hne : μ ≠ ν := Ne.symm heq
      simp [heq, hne]; ring
  · intro k ξ
    refine ⟨by ext μ ν; simp [gaugePert, add_comm], ?_⟩
    have htr : minkTrace (gaugePert k ξ) = 2 * ∑ α : Fin 4, eta4 α * k α * ξ α := by
      simp [minkTrace, gaugePert, Fin.sum_univ_four, eta4]; ring
    have hdiv : ∀ ν : Fin 4, minkDiv k (gaugePert k ξ) ν =
        minkNormSq k * ξ ν + k ν * (∑ α : Fin 4, eta4 α * k α * ξ α) := by
      intro ν
      fin_cases ν <;> simp [minkDiv, gaugePert, minkNormSq, Fin.sum_univ_four, eta4] <;> ring
    have hkdiv : (∑ α : Fin 4, eta4 α * k α * minkDiv k (gaugePert k ξ) α) =
        2 * minkNormSq k * (∑ α : Fin 4, eta4 α * k α * ξ α) := by
      simp_rw [hdiv]
      simp [minkNormSq, Fin.sum_univ_four, eta4]; ring
    ext μ ν
    simp only [linEinstein2, Matrix.of_apply, Matrix.zero_apply]
    rw [htr, hdiv ν, hdiv μ, hkdiv]
    simp only [gaugePert, Matrix.of_apply]
    ring
  · intro k h _ ν
    have hterm1 : (∑ μ : Fin 4, eta4 μ * k μ * (minkNormSq k * h μ ν)) =
        minkNormSq k * minkDiv k h ν := by
      simp [minkDiv, Finset.mul_sum]; refine Finset.sum_congr rfl fun μ _ => by ring
    have hterm2 : (∑ μ : Fin 4, eta4 μ * k μ * (k μ * minkDiv k h ν)) =
        minkNormSq k * minkDiv k h ν := by
      simp [minkNormSq, Finset.sum_mul]; refine Finset.sum_congr rfl fun μ _ => by ring
    have hterm3 : (∑ μ : Fin 4, eta4 μ * k μ * (k ν * minkDiv k h μ)) =
        k ν * ∑ μ : Fin 4, eta4 μ * k μ * minkDiv k h μ := by
      rw [Finset.mul_sum]; refine Finset.sum_congr rfl fun μ _ => by ring
    have hterm4 : (∑ μ : Fin 4, eta4 μ * k μ * (k μ * k ν * minkTrace h)) =
        k ν * (minkNormSq k * minkTrace h) := by
      simp [minkNormSq, Finset.mul_sum, Finset.sum_mul]
      refine Finset.sum_congr rfl fun μ _ => by ring
    have hterm5 : (∑ μ : Fin 4, eta4 μ * k μ * ((if μ = ν then eta4 μ else 0) *
          ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))) =
        k ν * ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h) := by
      rw [Finset.sum_eq_single ν]
      · simp only [↓reduceIte]
        have he := eta4_sq ν
        calc eta4 ν * k ν * (eta4 ν * ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))
            = (eta4 ν * eta4 ν) * (k ν * ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h)) := by ring
          _ = k ν * ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h) := by rw [he, one_mul]
      · intro μ _ hne; simp [hne]
      · intro h; exact absurd (Finset.mem_univ ν) h
    simp only [linEinstein2, Matrix.of_apply]
    have hsplit : (∑ μ : Fin 4, eta4 μ * k μ *
        (minkNormSq k * h μ ν - k μ * minkDiv k h ν - k ν * minkDiv k h μ +
          k μ * k ν * minkTrace h + (if μ = ν then eta4 μ else 0) *
            ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))) =
        (∑ μ : Fin 4, eta4 μ * k μ * (minkNormSq k * h μ ν)) -
        (∑ μ : Fin 4, eta4 μ * k μ * (k μ * minkDiv k h ν)) -
        (∑ μ : Fin 4, eta4 μ * k μ * (k ν * minkDiv k h μ)) +
        (∑ μ : Fin 4, eta4 μ * k μ * (k μ * k ν * minkTrace h)) +
        (∑ μ : Fin 4, eta4 μ * k μ * ((if μ = ν then eta4 μ else 0) *
          ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))) := by
      simp only [mul_add, mul_sub, Finset.sum_add_distrib, Finset.sum_sub_distrib]
    rw [hsplit, hterm1, hterm2, hterm3, hterm4, hterm5]
    ring

/-- Static Newtonian-gauge metric perturbation `h = diag(-2Φ, -2Ψ, -2Ψ, -2Ψ)`
(corresponding to `ds² = -(1 + 2Φ) dt² + (1 - 2Ψ) d𝐱²`). -/
def newtonianGaugePert (Φ Ψ : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![-2 * Φ, 0, 0, 0;
     0, -2 * Ψ, 0, 0;
     0, 0, -2 * Ψ, 0;
     0, 0, 0, -2 * Ψ]

/-- Transverse-traceless spin-2 gravitational wave perturbation propagating along `z`:
`h_TT(h_+, h_×)` with nonzero entries in the `(x, y)` plane only. -/
def ttWavePert (hp hc : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  !![0, 0, 0, 0;
     0, hp, hc, 0;
     0, hc, -hp, 0;
     0, 0, 0, 0]

/-- **Static Newtonian PPN `γ = +1` (Attractive Poisson Law) & Massless Spin-2 (`h_+, h_×`) Theorem:**
1. On static `k = (0, q₁, q₂, q₃)` and `h = newtonianGaugePert Φ Ψ`:
   - `2 G^{(1)}_{00} = -4 (q₁² + q₂² + q₃²) Ψ` and `2 G^{(1)}_{i+1, j+1} = 2 (Φ - Ψ) (q_i q_j - q² δ_{ij})`;
   - `linEinsteinAction k h = 8 q² (2 Φ Ψ - Ψ²)` and Lorentzian Lagrangian coupled to matter
     `L_tot(Φ, Ψ) := linEinsteinLagrangian κ k h + (1 / 2) ρ h_{00} = -2 κ q² (2 Φ Ψ - Ψ²) - ρ Φ`;
   - Variational stationarity of `L_tot` (`κ > 0, q² > 0`) forces **`Ψ = Φ` (`γ_PPN = +1`)** AND
     exact **attractive** Fourier-space Poisson law **`-4 κ q² Φ = ρ`** (matching Einstein's `00`
     equation `κ * linEinstein2 k h 0 0 = ρ`, i.e., `∇² Φ = +4πG ρ` with `κ = 1/(16πG)`).
2. On `k = (ω, 0, 0, k_z)` and `h = ttWavePert hp hc`:
   - Exact transverse-traceless (`minkTrace = 0`, `minkDiv = 0`);
   - `linEinstein2 k h_TT = (-ω² + k_z²) • h_TT`, `linEinsteinAction = 2 (-ω² + k_z²) (hp² + hc²)`,
     and right-sign Lorentzian kinetic Lagrangian
     `linEinsteinLagrangian κ k h_TT = (κ / 2) (ω² - k_z²) (hp² + hc²)`;
   - Both `h_+` and `h_×` are degenerate massless null spin-2 modes (`ω² = k_z²`). -/
theorem linearized_einstein_ppn_gamma_one_and_massless_tt :
    (∀ (q₁ q₂ q₃ Φ Ψ : ℝ),
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let h := newtonianGaugePert Φ Ψ
      linEinstein2 k h 0 0 = -4 * qSq * Ψ ∧
      (∀ i j : Fin 3,
        linEinstein2 k h i.succ j.succ =
          2 * (Φ - Ψ) * (k i.succ * k j.succ - (if i = j then qSq else 0))) ∧
      linEinsteinAction k h = 8 * qSq * (2 * Φ * Ψ - Ψ ^ 2)) ∧
    (∀ (κ q₁ q₂ q₃ ρ Φ Ψ : ℝ), 0 < κ → 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let L_tot := fun φ ψ =>
        linEinsteinLagrangian κ k (newtonianGaugePert φ ψ) +
          (1 / 2 : ℝ) * ρ * (newtonianGaugePert φ ψ) 0 0
      (∀ φ ψ, L_tot φ ψ = -2 * κ * qSq * (2 * φ * ψ - ψ ^ 2) - ρ * φ) ∧
      (HasDerivAt (fun ψ => L_tot Φ ψ) (-4 * κ * qSq * (Φ - Ψ)) Ψ ∧
       HasDerivAt (fun φ => L_tot φ Ψ) (-4 * κ * qSq * Ψ - ρ) Φ) ∧
      ((-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
        (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧
         κ * linEinstein2 k (newtonianGaugePert Φ Ψ) 0 0 = ρ))) ∧
    (∀ (κ ω kz hp hc : ℝ),
      let k : Fin 4 → ℝ := ![ω, 0, 0, kz]
      let h := ttWavePert hp hc
      minkTrace h = 0 ∧
      (∀ ν : Fin 4, minkDiv k h ν = 0) ∧
      linEinstein2 k h = (-(ω ^ 2) + kz ^ 2) • h ∧
      linEinsteinAction k h = 2 * (-(ω ^ 2) + kz ^ 2) * (hp ^ 2 + hc ^ 2) ∧
      linEinsteinLagrangian κ k h = (κ / 2) * (ω ^ 2 - kz ^ 2) * (hp ^ 2 + hc ^ 2) ∧
      ((hp ≠ 0 ∨ hc ≠ 0) → (linEinstein2 k h = 0 ↔ ω ^ 2 = kz ^ 2))) := by
  have hstat : ∀ (q₁ q₂ q₃ Φ Ψ : ℝ),
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let h := newtonianGaugePert Φ Ψ
      linEinstein2 k h 0 0 = -4 * qSq * Ψ ∧
      (∀ i j : Fin 3,
        linEinstein2 k h i.succ j.succ =
          2 * (Φ - Ψ) * (k i.succ * k j.succ - (if i = j then qSq else 0))) ∧
      linEinsteinAction k h = 8 * qSq * (2 * Φ * Ψ - Ψ ^ 2) := by
    intro q₁ q₂ q₃ Φ Ψ
    dsimp only
    have h00 : linEinstein2 ![0, q₁, q₂, q₃] (newtonianGaugePert Φ Ψ) 0 0 =
        -4 * (q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * Ψ := by
      simp [linEinstein2, minkNormSq, minkDiv, minkTrace, newtonianGaugePert, eta4,
        Fin.sum_univ_four]
      ring
    have hij : ∀ i j : Fin 3,
        linEinstein2 ![0, q₁, q₂, q₃] (newtonianGaugePert Φ Ψ) i.succ j.succ =
          2 * (Φ - Ψ) * ((![0, q₁, q₂, q₃] : Fin 4 → ℝ) i.succ * (![0, q₁, q₂, q₃] : Fin 4 → ℝ) j.succ -
            (if i = j then q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 else 0)) := by
      intro i j
      fin_cases i <;> fin_cases j <;>
        simp [linEinstein2, minkNormSq, minkDiv, minkTrace, newtonianGaugePert, eta4,
          Fin.sum_univ_four] <;> ring
    have hact : linEinsteinAction ![0, q₁, q₂, q₃] (newtonianGaugePert Φ Ψ) =
        8 * (q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * (2 * Φ * Ψ - Ψ ^ 2) := by
      simp [linEinsteinAction, linEinstein2, minkNormSq, minkDiv, minkTrace, newtonianGaugePert,
        eta4, Fin.sum_univ_four]
      ring
    exact ⟨h00, hij, hact⟩
  refine ⟨hstat, ?_, ?_⟩
  · intro κ q₁ q₂ q₃ ρ Φ Ψ hκ hq
    dsimp only
    set qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
    have hLtot : ∀ φ ψ : ℝ,
        linEinsteinLagrangian κ ![0, q₁, q₂, q₃] (newtonianGaugePert φ ψ) +
          (1 / 2 : ℝ) * ρ * (newtonianGaugePert φ ψ) 0 0 =
        -2 * κ * qSq * (2 * φ * ψ - ψ ^ 2) - ρ * φ := by
      intro φ ψ
      rw [linEinsteinLagrangian, (hstat q₁ q₂ q₃ φ ψ).2.2]
      simp [newtonianGaugePert]
      ring
    have hdΨ : HasDerivAt
        (fun ψ => linEinsteinLagrangian κ ![0, q₁, q₂, q₃] (newtonianGaugePert Φ ψ) +
          (1 / 2 : ℝ) * ρ * (newtonianGaugePert Φ ψ) 0 0)
        (-4 * κ * qSq * (Φ - Ψ)) Ψ := by
      have hfn : (fun ψ => linEinsteinLagrangian κ ![0, q₁, q₂, q₃] (newtonianGaugePert Φ ψ) +
            (1 / 2 : ℝ) * ρ * (newtonianGaugePert Φ ψ) 0 0) =
          fun ψ => -2 * κ * qSq * (2 * Φ * ψ - ψ ^ 2) - ρ * Φ := by
        ext ψ; exact hLtot Φ ψ
      rw [hfn]
      have h1 : HasDerivAt (fun ψ : ℝ => 2 * Φ * ψ) (2 * Φ * 1) Ψ :=
        (hasDerivAt_id Ψ).const_mul (2 * Φ)
      have h2 : HasDerivAt (fun ψ : ℝ => ψ ^ 2) ((2 : ℕ) * Ψ ^ (2 - 1)) Ψ :=
        hasDerivAt_pow 2 Ψ
      have h3 := ((h1.sub h2).const_mul (-2 * κ * qSq)).sub (hasDerivAt_const Ψ (ρ * Φ))
      convert h3 using 1
      norm_num; ring
    have hdΦ : HasDerivAt
        (fun φ => linEinsteinLagrangian κ ![0, q₁, q₂, q₃] (newtonianGaugePert φ Ψ) +
          (1 / 2 : ℝ) * ρ * (newtonianGaugePert φ Ψ) 0 0)
        (-4 * κ * qSq * Ψ - ρ) Φ := by
      have hfn : (fun φ => linEinsteinLagrangian κ ![0, q₁, q₂, q₃] (newtonianGaugePert φ Ψ) +
            (1 / 2 : ℝ) * ρ * (newtonianGaugePert φ Ψ) 0 0) =
          fun φ => -2 * κ * qSq * ((2 * Ψ) * φ - Ψ ^ 2) - ρ * φ := by
        ext φ; rw [hLtot φ Ψ]; ring
      rw [hfn]
      have h1 : HasDerivAt (fun φ : ℝ => (2 * Ψ) * φ) ((2 * Ψ) * 1) Φ :=
        (hasDerivAt_id Φ).const_mul (2 * Ψ)
      have h2 := ((h1.sub (hasDerivAt_const Φ (Ψ ^ 2))).const_mul (-2 * κ * qSq)).sub
        ((hasDerivAt_id Φ).const_mul ρ)
      convert h2 using 1
      ring
    have hiff : (-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
        (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧
         κ * linEinstein2 ![0, q₁, q₂, q₃] (newtonianGaugePert Φ Ψ) 0 0 = ρ) := by
      have hneg : -4 * κ * qSq ≠ 0 := by nlinarith
      have h00 := (hstat q₁ q₂ q₃ Φ Ψ).1
      constructor
      · rintro ⟨h1, h2⟩
        have hsub : Φ - Ψ = 0 := (mul_eq_zero.mp h1).resolve_left hneg
        have hpe : Ψ = Φ := by linarith
        refine ⟨hpe, by rw [← hpe]; linarith, ?_⟩
        rw [h00]; linarith
      · rintro ⟨hpe, hpoi, _⟩
        rw [hpe]
        exact ⟨by ring, by linarith⟩
    exact ⟨hLtot, ⟨hdΨ, hdΦ⟩, hiff⟩
  · intro κ ω kz hp hc
    dsimp only
    have htr : minkTrace (ttWavePert hp hc) = 0 := by
      simp [minkTrace, ttWavePert, eta4, Fin.sum_univ_four]
    have hdiv : ∀ ν : Fin 4, minkDiv ![ω, 0, 0, kz] (ttWavePert hp hc) ν = 0 := by
      intro ν
      fin_cases ν <;> simp [minkDiv, ttWavePert, eta4, Fin.sum_univ_four]
    have hnorm : minkNormSq ![ω, 0, 0, kz] = -(ω ^ 2) + kz ^ 2 := by
      simp [minkNormSq, eta4, Fin.sum_univ_four]; ring
    have hkdiv : (∑ α : Fin 4, eta4 α * (![ω, 0, 0, kz] : Fin 4 → ℝ) α *
        minkDiv ![ω, 0, 0, kz] (ttWavePert hp hc) α) = 0 := by
      simp [hdiv]
    have hG : linEinstein2 ![ω, 0, 0, kz] (ttWavePert hp hc) =
        (-(ω ^ 2) + kz ^ 2) • ttWavePert hp hc := by
      ext μ ν
      simp only [linEinstein2, Matrix.of_apply, Matrix.smul_apply, smul_eq_mul]
      rw [htr, hdiv ν, hdiv μ, hkdiv, hnorm]
      ring
    have hact : linEinsteinAction ![ω, 0, 0, kz] (ttWavePert hp hc) =
        2 * (-(ω ^ 2) + kz ^ 2) * (hp ^ 2 + hc ^ 2) := by
      rw [linEinsteinAction, hG]
      simp [ttWavePert, eta4, Fin.sum_univ_four]
      ring
    have hlag : linEinsteinLagrangian κ ![ω, 0, 0, kz] (ttWavePert hp hc) =
        (κ / 2) * (ω ^ 2 - kz ^ 2) * (hp ^ 2 + hc ^ 2) := by
      rw [linEinsteinLagrangian, hact]; ring
    have hnull : (hp ≠ 0 ∨ hc ≠ 0) →
        (linEinstein2 ![ω, 0, 0, kz] (ttWavePert hp hc) = 0 ↔ ω ^ 2 = kz ^ 2) := by
      intro hnz
      rw [hG]
      constructor
      · intro h0
        rcases hnz with hpn | hcn
        · have e11 := congrFun (congrFun h0 1) 1
          simp [ttWavePert] at e11
          have hfac : -(ω ^ 2) + kz ^ 2 = 0 := e11.resolve_right hpn
          linarith
        · have e12 := congrFun (congrFun h0 1) 2
          simp [ttWavePert] at e12
          have hfac : -(ω ^ 2) + kz ^ 2 = 0 := e12.resolve_right hcn
          linarith
      · intro heq
        have hfac : -(ω ^ 2) + kz ^ 2 = 0 := by linarith
        rw [hfac, zero_smul]
    exact ⟨htr, hdiv, hG, hact, hlag, hnull⟩

/-- Standard integrated 4D Seeley–DeWitt heat-kernel effective-action coefficients (normalized to
`2 Γ_E = -∫_s^∞ (dt / t) (4π t)^{-2} ∫ √g (a₀ + t a₁ R)`, with `∫_s^∞ t^{-3} dt = 1/(2 s²)` and
`∫_s^∞ t^{-2} dt = 1/s`) for 1 real minimally coupled scalar (`a₀ = 1`, `a₁ = +1/6`) and 1
curved-tetrad 4-component Dirac fermion (`a₀ = 4`, Lichnerowicz–Weitzenböck
`a₁_comp = 1/6 - 1/4 = -1/12` with Grassmann fermion-loop sign flip). -/
def sdLambda1B (s : ℝ) : ℝ := -(1 : ℝ) / (32 * Real.pi ^ 2 * s ^ 2)
def sdKappa1B  (s : ℝ) : ℝ := (1 : ℝ) / (96 * Real.pi ^ 2 * s)
def sdLambda4B (s : ℝ) : ℝ := 4 * sdLambda1B s
def sdKappa4B  (s : ℝ) : ℝ := 4 * sdKappa1B s
def sdLambda1F (s : ℝ) : ℝ := 4 / (32 * Real.pi ^ 2 * s ^ 2)
def sdKappa1F  (s : ℝ) : ℝ := (-(4 : ℝ) * ((1 / 6 : ℝ) - (1 / 4 : ℝ))) / (16 * Real.pi ^ 2 * s)

/-- **Exact `4B + 1F` Seeley–DeWitt Supertrace Theorem (`EXP-LP-017`):**
For every proper-time cutoff `s > 0`, combining 4 real scalar bosons and 1 curved-tetrad
4-component Dirac fermion cancels the quartic cosmological-constant divergence identically
(`Λ_4B + Λ_1F = 0`) while adding constructively to the attractive Einstein–Hilbert coupling
(`κ_4B + κ_1F = 6 κ_1B = 1 / (16 π² s) > 0`). -/
theorem seeley_dewitt_4b1f_supertrace (s : ℝ) (hs : 0 < s) :
    sdLambda4B s + sdLambda1F s = 0 ∧
    sdKappa1F s = 2 * sdKappa1B s ∧
    sdKappa4B s + sdKappa1F s = 6 * sdKappa1B s ∧
    sdKappa4B s + sdKappa1F s = 1 / (16 * Real.pi ^ 2 * s) ∧
    0 < sdKappa4B s + sdKappa1F s := by
  have hpi : 0 < Real.pi := Real.pi_pos
  have hpine : Real.pi ≠ 0 := ne_of_gt hpi
  have hsne : s ≠ 0 := ne_of_gt hs
  have hL : sdLambda4B s + sdLambda1F s = 0 := by
    simp only [sdLambda4B, sdLambda1B, sdLambda1F]
    field_simp [hpine, hsne]; ring
  have hKF : sdKappa1F s = 2 * sdKappa1B s := by
    simp only [sdKappa1F, sdKappa1B]
    field_simp [hpine, hsne]; ring
  have hK6 : sdKappa4B s + sdKappa1F s = 6 * sdKappa1B s := by
    rw [sdKappa4B, hKF]; ring
  have hKval : sdKappa4B s + sdKappa1F s = 1 / (16 * Real.pi ^ 2 * s) := by
    rw [hK6, sdKappa1B]
    field_simp [hpine, hsne]; ring
  have hKpos : 0 < sdKappa4B s + sdKappa1F s := by
    rw [hKval]; positivity
  exact ⟨hL, hKF, hK6, hKval, hKpos⟩

/-- **Master Packaged Theorem 3 (Module 37 — Linearized 3+1D Einstein–Hilbert, Contracted Bianchi,
PPN `γ = +1` & `4B + 1F` Seeley–DeWitt Supertrace):**
Unifies exact momentum-space linearized Einstein tensor symmetry, linearized diffeomorphism
invariance, contracted Bianchi identity `k^μ G^{(1)}_{μν} = 0`, exact static Newtonian-gauge
PPN `γ = +1` (`Ψ = Φ`) + attractive Fourier Poisson law (`-4 κ q² Φ = ρ`, matching `κ · 2 G^{(1)}_{00} = ρ`),
exact right-sign massless degenerate `h_+ / h_×` spin-2 dispersion, and exact integrated `2 Γ_E`
`4B + 1F` UV cosmological-constant cancellation with additive attractive `κ_tot = 6 κ_1B > 0`. -/
theorem linearized_einstein_bianchi_ppn_gamma_one_and_4b1f_supertrace :
    -- (3a) Symmetry, linearized diffeomorphism gauge invariance & contracted Bianchi identity
    ((∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
        (linEinstein2 k h)ᵀ = linEinstein2 k h) ∧
     (∀ (k ξ : Fin 4 → ℝ), (gaugePert k ξ)ᵀ = gaugePert k ξ ∧
        linEinstein2 k (gaugePert k ξ) = 0) ∧
     (∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
        ∀ ν : Fin 4, ∑ μ : Fin 4, eta4 μ * k μ * linEinstein2 k h μ ν = 0)) ∧
    -- (3b) Static Newtonian PPN γ = +1 (Ψ = Φ), attractive Poisson law & massless TT spin-2 modes
    ((∀ (q₁ q₂ q₃ Φ Ψ : ℝ),
        let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
        let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
        let h := newtonianGaugePert Φ Ψ
        linEinstein2 k h 0 0 = -4 * qSq * Ψ ∧
        (∀ i j : Fin 3,
          linEinstein2 k h i.succ j.succ =
            2 * (Φ - Ψ) * (k i.succ * k j.succ - (if i = j then qSq else 0))) ∧
        linEinsteinAction k h = 8 * qSq * (2 * Φ * Ψ - Ψ ^ 2)) ∧
     (∀ (κ q₁ q₂ q₃ ρ Φ Ψ : ℝ), 0 < κ → 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
        let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
        let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
        let L_tot := fun φ ψ =>
          linEinsteinLagrangian κ k (newtonianGaugePert φ ψ) +
            (1 / 2 : ℝ) * ρ * (newtonianGaugePert φ ψ) 0 0
        (∀ φ ψ, L_tot φ ψ = -2 * κ * qSq * (2 * φ * ψ - ψ ^ 2) - ρ * φ) ∧
        (HasDerivAt (fun ψ => L_tot Φ ψ) (-4 * κ * qSq * (Φ - Ψ)) Ψ ∧
         HasDerivAt (fun φ => L_tot φ Ψ) (-4 * κ * qSq * Ψ - ρ) Φ) ∧
        ((-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
          (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧
           κ * linEinstein2 k (newtonianGaugePert Φ Ψ) 0 0 = ρ))) ∧
     (∀ (κ ω kz hp hc : ℝ),
        let k : Fin 4 → ℝ := ![ω, 0, 0, kz]
        let h := ttWavePert hp hc
        minkTrace h = 0 ∧
        (∀ ν : Fin 4, minkDiv k h ν = 0) ∧
        linEinstein2 k h = (-(ω ^ 2) + kz ^ 2) • h ∧
        linEinsteinAction k h = 2 * (-(ω ^ 2) + kz ^ 2) * (hp ^ 2 + hc ^ 2) ∧
        linEinsteinLagrangian κ k h = (κ / 2) * (ω ^ 2 - kz ^ 2) * (hp ^ 2 + hc ^ 2) ∧
        ((hp ≠ 0 ∨ hc ≠ 0) → (linEinstein2 k h = 0 ↔ ω ^ 2 = kz ^ 2)))) ∧
    -- (3c) 4B + 1F Seeley–DeWitt supertrace cancellation
    (∀ s : ℝ, 0 < s →
      sdLambda4B s + sdLambda1F s = 0 ∧
      sdKappa1F s = 2 * sdKappa1B s ∧
      sdKappa4B s + sdKappa1F s = 6 * sdKappa1B s ∧
      sdKappa4B s + sdKappa1F s = 1 / (16 * Real.pi ^ 2 * s) ∧
      0 < sdKappa4B s + sdKappa1F s) :=
  ⟨linEinstein2_symmetry_gauge_invariance_and_bianchi,
   linearized_einstein_ppn_gamma_one_and_massless_tt,
   seeley_dewitt_4b1f_supertrace⟩

end LinearizedEinsteinAndSupertrace

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_zero_kleinman_6d_metric_span_spin2_and_adm_light_cone : NodeMeta :=
  { decl := ``zero_kleinman_6d_metric_span_spin2_and_adm_light_cone,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: Foundation.Rung2.δ tetrahedral NN bonds & Module 29B diamondFccPair 6 NNN FCC bond vectors fccVec (‖u_m‖² = 8), posited combined 4 NN + 6 NNN O(k²) stiffness tensor, 5D traceless spin-2 basis spin2Basis, and zero-shift ADM inverse metric admInvMetric4D",
      "SCOPE: exact bijection ℝ⁶ ↔ Sym₃(ℝ) via nnnWeightsOfSym, uniform-NN zero-Kleinman dipole and relaxed=affine identity for arbitrary finite NNN modulation amplitude J, exact 50/50 NN+NNN calibration, pairwise orthogonal/independent 5D traceless spin-2 basis & full surjectivity closing Module 29B's E-shear obstruction (including diag(1,-1,0)), and exact algebraic zero-shift ADM light-cone equivalence; does NOT formalize a 2-sublattice NN+NNN Bloch Schur complement, O_h group rep theory, or inhomogeneous curved continuum limits"
    ],
    title := "ZERO-KLEINMAN 6D DIAMOND NNN METRIC BIJECTION (ℝ⁶ ↔ Sym₃), FULL 5D SPIN-2 SURJECTIVITY & COVARIANT ADM LIGHT CONE: proves the 6 NNN FCC bond pairs on Foundation.Rung2.δ form an exact bijection onto all symmetric 3×3 stiffness tensors with zero uniform-NN Kleinman dipole (diamondRelaxedAcousticMetric = diamondAffineTensor) for arbitrary finite NNN amplitude J, proves pairwise orthogonality, independence, and full 5D traceless spin-2 surjectivity closing Module 29B's E-shear obstruction, proves exact 50/50 NN+NNN isotropy, and proves exact equivalence of curved acoustic dispersion with the 4D ADM null cone",
    paper := "Foundation/Rung2_Matter_3D/ZeroKleinmanSymanzikElasticAndLinearizedEinstein.lean (Module 37, Part 1)" }

def node_symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward : NodeMeta :=
  { decl := ``symanzik_curved_metric_ok4_cancellation_and_elastic_diffeo_ward,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: 2-shell Symanzik dispersion kernel symanzikDisp θ = (8/3)(1 - cos θ) - (1/6)(1 - cos 2θ), 1-band 2-shell curved-metric FCC operator symanzikCurvedDisp M k, elastic vertex deformation r' = A r with γ = (A⁻¹)ᵀ A⁻¹ and dual k' = (A⁻¹)ᵀ k, explicit newtonianPlusDeform bridge, and posited covariant volume density elasticRawZPE",
      "SCOPE: strict 1D Brillouin-zone positivity (zero ghosts), global 8th-order Taylor envelope, exact O(θ²)=1 / O(θ⁴)=0 / O(θ⁶)=-1/90 Tendsto limits, universal O(k⁴) ≡ 0 cancellation on EVERY symmetric curved 3-metric M and direction n + nonnegativity on the positive-weight FCC cone (strictly containing isotropic c₀ I₃), exact elastic proper-length & Bloch-phase invariance, explicit (det A)⁻¹ = √(det γ) bridge, exact m_TT² ≡ 0 graviton mass vanishing, and exact -3:1 √(-g) Ward derivatives; does NOT guarantee ghost-freeness outside the positive-weight FCC cone, cancel unimproved NN hopping in a combined NN+NNN model, or formalize inhomogeneous 3D BZ integrals / 1-loop Duhamel convergence"
    ],
    title := "SYMANZIK O(k⁴) ≡ 0 CURVED-METRIC DISPERSION CANCELLATION & ELASTIC PROPER-LENGTH DIFFEOMORPHISM WARD IDENTITY: proves ghost-free 1D positivity, global Taylor envelope, and exact O(θ⁴)=0 / O(θ⁶)=-1/90 limits of the 2-shell Symanzik stencil, proves universal O(k⁴) ≡ 0 cancellation across every curved symmetric 3-metric on 3D FCC diamond + positive-weight cone nonnegativity, and proves exact elastic vertex-deformation invariance, explicit (det A)⁻¹ = √(det γ) Jacobian bridge, m_TT² ≡ 0, and -3:1 covariant volume-element Ward identities",
    paper := "Foundation/Rung2_Matter_3D/ZeroKleinmanSymanzikElasticAndLinearizedEinstein.lean (Module 37, Part 2)" }

def node_linearized_einstein_bianchi_ppn_gamma_one_and_4b1f_supertrace : NodeMeta :=
  { decl := ``linearized_einstein_bianchi_ppn_gamma_one_and_4b1f_supertrace,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: momentum-space linearized 3+1D Einstein operator linEinstein2 k h and Lorentzian Lagrangian linEinsteinLagrangian κ k h = -(κ/4) h^{μν} (2 G^{(1)}_{μν}) on (-,+,+,+) Minkowski, linearized diffeomorphism gauge perturbations k_μ ξ_ν + k_ν ξ_μ, static Newtonian-gauge metric diag(-2Φ,-2Ψ,-2Ψ,-2Ψ), transverse-traceless spin-2 wave ttWavePert hp hc, and integrated 2Γ_E 4D Seeley–DeWitt 4B+1F coefficients",
      "SCOPE: exact linearized diffeomorphism gauge invariance, exact contracted Bianchi identity k^μ G^{(1)}_{μν} = 0, exact static Newtonian PPN γ = +1 (Ψ = Φ) and attractive Fourier Poisson law -4 κ q² Φ = ρ matching κ·(2 G^{(1)}_{00}) = ρ, right-sign massless degenerate h_+/h_× null dispersion, and exact 4B+1F quartic Λ_cc = 0 cancellation with additive κ_tot = 6 κ_1B > 0; does NOT formalize null geodesic light deflection, nonlinear curved-manifold Riemann/Ricci tensors, Lovelock uniqueness, or a first-principles derivation of the curved-tetrad Seeley–DeWitt heat-kernel asymptotic expansion"
    ],
    title := "LINEARIZED 3+1D EINSTEIN–HILBERT GAUGE INVARIANCE, CONTRACTED BIANCHI IDENTITY, PPN γ = +1 (ATTRACTIVE POISSON) & 4B+1F SEELEY–DEWITT SUPERTRACE: proves momentum-space linearized diffeomorphism invariance and contracted Bianchi identity k^μ G^{(1)}_{μν} = 0, proves static Newtonian Lorentzian stationarity forces Ψ = Φ (γ_PPN = +1) and exact attractive Poisson law -4 κ q² Φ = ρ matching κ·(2 G^{(1)}_{00}) = ρ, proves right-sign massless degenerate h_+/h_× spin-2 propagation, and proves exact integrated 2Γ_E 4B+1F quartic Λ_cc cancellation with additive attractive κ_tot = 6 κ_1B > 0",
    paper := "Foundation/Rung2_Matter_3D/ZeroKleinmanSymanzikElasticAndLinearizedEinstein.lean (Module 37, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
