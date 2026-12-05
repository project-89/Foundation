/-
Rung 2 (matter / 3D) — 3D DIAMOND CLAMPED AFFINE & SUBLATTICE-RELAXED ACOUSTIC METRICS,
UNIVERSAL `{111}` CLEAVAGE, LINEAR OFF-DIAGONAL SHEAR SPLIT, NON-UNIFORM BIPARTITE 2-BAND BLOCH
DISPERSION, CONTINUUM METRIC LIMIT, & 3+1D MINKOWSKI INSTANTIATION (Module 29B).

Connects Rung-2 tetrahedral diamond bond geometry (`Foundation.Rung2.δ` in `Diamond.lean`) to a
posited 2-sublattice harmonic Bloch dynamical matrix (for both non-uniform bond weights `K : Fin 4 → ℝ`
and uniform `K₀`) and instantiates Rung-0 flat 3+1D Minkowski geometry
(`InertialWaveMinkowskiAndCausalContinuity.lean`, Module 28):
1. The exact `3 × 3` rank-2 bond-stiffness geometry of bond-modulated 3D diamond — distinguishing
   the **clamped / affine bond-stiffness tensor** `G_◇^aff(K) = ∑_a K_a δ_a δ_aᵀ` from the
   **sublattice-relaxed bipartite acoustic metric** `G_◇^relax(K) = G_◇^aff(K) - w(K) w(K)ᵀ / S(K)`
   obtained by eliminating the internal optical sublattice shift `ϕ` (Schur complement; minimum
   when `S(K) > 0`); and
2. The exact **non-uniform** and **uniform** 2-sublattice bipartite diamond Bloch dynamical matrices
   `D_◇(I₀, K, a_lat, k)` and `D_◇(I₀, K₀, a_lat, k)` built on `Foundation.Rung2.δ` (with unnormalized
   `|δ_a| = √3`, so nearest-neighbor bond distance is `√3 · a_lat` and conventional cubic lattice
   constant is `4 · a_lat`), proving **directly** that Theorem 1's `G_◇^relax(K)` is the unique
   exact `O(k²)` continuum acoustic metric of the non-uniform Bloch acoustic branch
   (`ω_{◇,-}²(K, t v) / t² → (a_lat² / (2 I₀)) vᵀ G_◇^relax(K) v` as `t → 0`), proving the uniform
   isotropic leading acoustic phase speed `c_◇ = a_lat * √(2 K₀ / I₀)` (`ω_{◇,-}²(t v) / (t² ‖v‖₂²) → c_◇²`),
   acoustic-branch phase-velocity subluminality `ω_{◇,-}²(k) < c_◇² ‖k‖₂²` (`k ≠ 0`), exact
   leading null-cone equivalence against `minkowskiInvMetric c_◇ 2`, finite-`k` cubic anisotropy
   and optical-branch superluminal phase-velocity witnesses, and instantiating Module 28's flat
   3+1D Minkowski metric `minkowskiMetric c_◇ 2` and collinear Lorentz boost isometries at `c = c_◇`.

WHAT IS PROVEN (2 registered Rung-2 headline theorems with `NodeMeta`; `0 sorry`, standard Lean
axioms `[propext, Classical.choice, Quot.sound]` only; both `root := .mathematics`):

1. **3D Diamond Clamped Affine & Sublattice-Relaxed Acoustic Metrics, Universal `{111}` Cleavage &
   Linear Off-Diagonal Shear Split (`diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split`,
   `rung := 2, root := .mathematics`, `LT-38` / `EXP-LT-201..210`):**
   - **(1a) Clamped / Affine Rank-2 Bond-Stiffness Tensor (`diamondAffineTensor`):** Defines
     `G_◇^aff(K) := ∑_{a : Fin 4} K_a · δ_a δ_aᵀ` directly from `Foundation.Rung2.δ`. Proves
     symmetry, Walsh–Hadamard matrix form `!![s, q₀₁, q₀₂; q₀₁, s, q₁₂; q₀₂, q₁₂, s]`, uniform
     isotropy `G_◇^aff(const K₀) = (4 K₀) • I₃`, exact quadratic form `vᵀ G_◇^aff(K) v = ∑_a K_a (δ_a · v)²`
     with `∑_a (δ_a · v)² = 4 ‖v‖₂²`, spectral bracket `4 K_min ‖v‖₂² ≤ vᵀ G_◇^aff(K) v ≤ 4 K_max ‖v‖₂²`,
     strict positive-definiteness for `∀ a, 0 < K a`, exact algebraic determinant identity
     `det G_◇^aff(K) = 16 (K₀ K₁ K₂ + K₀ K₁ K₃ + K₀ K₂ K₃ + K₁ K₂ K₃)`, universal single-bond
     clamped positivity (`∀ a₀ : Fin 4`, `K a₀ = 0` with the other 3 positive keeps `det G_◇^aff > 0`
     and strict positive-definiteness), versus two-bond clamped degeneracy on the representative
     pair `(2, 3)` (`K₂ = K₃ = 0 → det = 0` with explicit null vector `![0, 1, -1] ≠ 0`).
   - **(1b) Sublattice-Relaxed Bipartite Acoustic Metric (`diamondRelaxedAcousticMetric`):** Defines
     the tetrahedral bond-dipole vector `w(K) := ∑_a K_a δ_a` and Schur-complement relaxed metric
     `G_◇^relax(K) := G_◇^aff(K) - w(K) w(K)ᵀ / S(K)`. Proves symmetry, uniform equivalence
     (`K₀ ≠ 0 → w(const K₀) = 0 ∧ G_◇^relax(const K₀) = (4 K₀) • I₃`), the exact sublattice-shift
     completion-of-squares identity (a variational minimum over `ϕ` when `S(K) > 0`; stated
     algebraically for `S(K) ≠ 0`, maximization for `S(K) < 0`):
     `∑_a K_a (δ_a · v - ϕ)² = vᵀ G_◇^relax(K) v + S(K) (ϕ - (w(K)·v)/S(K))²`,
     centered variance quadratic form `vᵀ G_◇^relax(K) v = ∑_a K_a (δ_a · v - (w(K)·v)/S(K))²`,
     exact determinant identity `det G_◇^relax(K) = 256 K₀ K₁ K₂ K₃ / (K₀ + K₁ + K₂ + K₃)`,
     exact strict positive-definiteness characterization for `S(K) > 0`
     (`(∀ v ≠ 0, 0 < vᵀ G_◇^relax(K) v) ↔ ∀ a, 0 < K a`, proved via the bond-isolation identity
     `16 K_{a₀} = δ_{a₀}ᵀ G_◇^relax(K) δ_{a₀} + S(K) (-1 - (w(K)·δ_{a₀})/S(K))²`), AND
     **universal single-bond `{111}` cleavage** (physically interpreted as honeycomb-sheet cleavage):
     for EVERY `a₀ : Fin 4`, setting `K a₀ = 0` (with `S(K) ≠ 0`) yields `det G_◇^relax(K) = 0`
     with exact nonzero cleavage kernel vector `δ_{a₀} ≠ 0`, `G_◇^relax(K) *ᵥ δ_{a₀} = 0`, and
     `δ_{a₀}ᵀ G_◇^relax(K) δ_{a₀} = 0`.
   - **(1c) Linearized First-Order Scalar ⊕ Off-Diagonal Shear Split (`A₁ ⊕ T₂` in physics notation)
     & Linear Diagonal-Shear (`E`) Obstruction:**
     For perturbations `K_a = K₀ + δK_a`, proves both exact affine decomposition
     `G_◇^aff(K₀ + δK) = (4 K₀) • I₃ + G_◇^aff(δK)` and the exact first-order derivative
     `∂_ε G_◇^relax(K₀ + ε δK)|_{ε=0} = G_◇^aff(δK)` (for `K₀ ≠ 0`, showing the Schur complement
     `-w wᵀ / S` vanishes to first order around uniform `K₀`). Proves
     `tr G_◇^aff(δK) = 3 ∑_a δK_a`, exact trace-free equivalence `tr = 0 ↔ ∑_a δK_a = 0`,
     Frobenius-orthogonal decomposition `G_◇^aff(δK) = s(δK) • I₃ + G_◇^aff(δK^TF)` with
     `‖G_◇^aff(δK)‖_F² = 3 s² + 2 (q₀₁² + q₀₂² + q₁₂²)`, exact surjectivity onto all 3-dim
     symmetric zero-diagonal shear matrices (`T₂` in `T_d` physics notation), AND the exact
     first-order diagonal-equality obstruction: `G_◇^aff(δK)` always has equal diagonals, so
     `diag(1, -1, 0)` is unreachable at linear order in nearest-neighbor scalar bond modulations.
   - **(1d) Concrete Non-Vacuity Witnesses:**
     (i) Uniform `K = (1, 1, 1, 1)`: `G_◇^aff = G_◇^relax = 4 I₃`, `det = 64`;
     (ii) Clamped-vs-relaxed single-bond cleavage contrast at `K = (1, 1, 1, 0)`:
          `det G_◇^aff = 16` whereas `det G_◇^relax = 0` and `G_◇^relax *ᵥ δ₃ = 0`;
     (iii) Pure first-order traceless off-diagonal shear `δK = (1, -1, -1, 1)`:
          `∑ δK = 0`, `tr = 0`, `G_◇^aff(δK) = !![0, 4, 0; 4, 0, 0; 0, 0, 0]`;
     (iv) Finite-perturbation diagonal-shear splitting under sublattice relaxation at
          `K = (2, 2, 1, 1)`: `G_◇^relax = !![16/3, 0, 0; 0, 6, 2; 0, 2, 6]` with `16/3 ≠ 6`
          (explicitly breaking linear diagonal equality) and `det = 512 / 3`.

2. **Non-Uniform & Uniform Bipartite 3D Diamond Bloch Dispersion, Exact `G_◇^relax(K)` Continuum
   Metric Limit, Acoustic Phase Speed `c_◇`, & 3+1D Minkowski Instantiation
   (`diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation`,
   `rung := 2, root := .mathematics`, `LT-39`):**
   - **(2a) Exact Non-Uniform & Uniform 2-Sublattice Diamond Bloch Matrices & Eigenmodes:**
     Defines `diamondWeightedStructFactor K a_lat k` and proves it equals
     `∑_{a : Fin 4} (K_a : ℂ) * exp(i a_lat (δ_a · k))` (and uniform `f(k) = ∑_a exp(i a_lat (δ_a · k))`).
     Posits the standard harmonic `2 × 2` Hermitian Bloch matrix
     `D_◇(I₀, K, a_lat, k) = (1 / I₀) !![S(K), -f_K(k); -f̄_K(k), S(K)]` directly on `Foundation.Rung2.δ`.
     Proves the exact 6-FCC-pair weighted norm-squared identity
     `|f_K(k)|² = S(K)² - 4 ∑_{p : Fin 6} K_{p.1} K_{p.2} sin²(a_lat ((δ_{p.1} - δ_{p.2}) · k) / 2)`,
     exact Hermitian / trace / determinant / eigenpair identities for BOTH non-uniform `K` and
     uniform `K₀`, strict optical gap `0 < ω_+²(0) = 8 K₀ / I₀` (guarded by `0 < I₀, 0 < K₀`)
     alongside gapless acoustic `ω_-²(0) = 0`, explicit nonzero eigenvectors whenever `f(k) ≠ 0`,
     and scalar degeneracy `D_◇ = (4 K₀ / I₀) • I₂` whenever `f(k) = 0`.
   - **(2b) Exact Bridge to Theorem 1's `G_◇^relax(K)`, Continuum Squeeze Limit, Acoustic Phase
     Speed `c_◇`, Exact `[100]` Formula, & Non-Sharp Global Quartic Lower-Bound Envelope:**
     - **Non-uniform bridge to Theorem 1:** Proves the exact algebraic identity
       `∑_{p : Fin 6} K_{p.1} K_{p.2} ((δ_{p.1} - δ_{p.2}) · k)² = S(K) · kᵀ G_◇^relax(K) k`
       (`S(K) ≠ 0`); proves for all `0 < I₀`, `∀ a, 0 ≤ K a`, `0 < S(K)`, and all `k : Fin 3 → ℝ`
       the global non-uniform acoustic upper bound (via optimal sublattice phase rotation
       `ϕ* = -a_lat (w(K) · k) / S(K)`) AND non-sharp global quartic lower-bound envelope:
       `(a_lat² / (2 I₀)) kᵀ G_◇^relax(K) k - (a_lat⁴ / (24 I₀ S(K))) ∑_p K_{p.1} K_{p.2} ((δ_{p.1}-δ_{p.2})·k)⁴ ≤ ω_{◇,-}²(K, k) ≤ (a_lat² / (2 I₀)) kᵀ G_◇^relax(K) k`;
       and proves by `Filter.Tendsto` squeeze along `𝓝[≠] 0` that for EVERY direction `v`:
       `ω_{◇,-}²(K, t · v) / t² → (a_lat² / (2 I₀)) vᵀ G_◇^relax(K) v` — identifying Theorem 1's
       `G_◇^relax(K)` as the exact `O(k²)` continuum acoustic metric along every ray `t · v`.
     - **Uniform specialization & isotropic leading acoustic phase speed `c_◇ := a_lat √(2 K₀ / I₀)`:**
       Proves `(a_lat² / (2 I₀)) kᵀ G_◇^relax(const K₀) k = c_◇² ‖k‖₂²`, exact continuum limit
       `ω_{◇,-}²(t · v) / (t² ‖v‖₂²) → c_◇²` for every nonzero `v`, strict **acoustic-branch
       phase-velocity** subluminality `ω_{◇,-}²(k) < c_◇² ‖k‖₂²` for all `k ≠ 0`, exact `[100]`
       closed form `ω_{◇,-}²(q, 0, 0) = (4 K₀ / I₀) (1 - cos(a_lat q))` (whenever `0 ≤ cos(a_lat q)`),
       and the uniform non-sharp global quartic lower-bound envelope with coefficient
       `-(K₀ a_lat⁴ / (96 I₀))` (explicitly noting this is a one-sided envelope whose `[100]`
       coefficient is `4×` looser than the exact `[100]` Taylor defect `-K₀ a_lat⁴ / (6 I₀)`).
   - **(2c) Leading Null-Cone Equivalence & Module 28 Flat 3+1D Minkowski Instantiation (`d = 2`):**
     Proves that the leading acoustic dispersion relation `ω² = c_◇² ‖k‖₂²` is identically the
     null cone of `minkowskiInvMetric c_◇ 2` (`![ω, k 0, k 1, k 2]ᵀ η(c_◇)⁻¹ ![ω, k 0, k 1, k 2] = 0`),
     and instantiates Module 28's `∀ c > 0` flat 3+1D Minkowski metric theorem at `c = c_◇`
     (`η₀₀ = -(2 K₀ a_lat² / I₀) < 0`, `η η⁻¹ = 1`, collinear boost isometry and interval invariance
     for `|v| < c_◇`).
   - **(2d) Concrete Non-Vacuity Witnesses (`I₀ = 2, K₀ = 1, a_lat = 1 → c_◇ = 1`):**
     (i) Band splitting AND optical-branch phase-velocity violation at `k_split = (π/3, 0, 0)`:
         `|f| = 2`, `v_ac ≠ 0`, `ω_-² = 1 < (π/3)² = c_◇² ‖k_split‖₂² < 3 = ω_+²` (proving `ω ≤ c_◇ ‖k‖`
         holds on the acoustic branch and FAILS on the optical branch);
     (ii) Equal-norm finite-`k` cubic anisotropy / rotational-symmetry breaking contrasting X-point
          `k_X = (π/2, 0, 0)` (`f = 0`, `ω_-² = ω_+² = 2`) against `k_221 = (π/3, π/3, π/6)`
          (`‖k_221‖₂² = ‖k_X‖₂² = π²/4`, yet `|f|² = 3`, `ω_-²(k_221) = 2 - √3/2 < 2 = ω_-²(k_X)`);
     (iii) Non-uniform anisotropic continuum-metric separation at Theorem 1's `K_E = (2, 2, 1, 1)`
           (`I₀ = 2, a_lat = 1`): proves `ω_{◇,-}²(K_E, t e₀) / t² → 4/3` and
           `ω_{◇,-}²(K_E, t e₁) / t² → 3/2`, matching `G_◇^relax(K_E)` (`4/3 ≠ 3/2`) and strictly
           separating from `G_◇^aff(K_E)` along `e₀` (where `G_◇^aff(K_E)` gives `3/2 ≠ 4/3`).

HARD BOUNDARY (do not round up):
- **Scalar (1 DoF/site) rank-2 spatial stiffness vs. 4D spin-2 field theory & unformalized `T_d` labels (filename & Thm 1):**
  All matrices in this file model a single scalar phase field (`1` DoF per site on the 2-sublattice
  diamond crystal); the word `Spin2` in this file's name refers only to the `3 × 3` symmetric
  spatial stiffness decomposition (`1` isotropic trace + `3` off-diagonal shear components at first
  order, plus `1` finite-perturbation diagonal-splitting witness `K = (2,2,1,1)` under sublattice
  relaxation).
  Physics labels `A₁, T₂, E, T_d` are descriptive terminology only — no finite group representation
  theory is formalized, no surjectivity onto the full 5-dimensional traceless symmetric space is
  proven, no second-derivative theorem is proven for `E`, and NO 4D linearized Einstein/Fierz–Pauli
  spin-2 graviton dynamics or curved-spacetime GR (`LT-38`) is formalized.
- **Degenerate `S(K) = 0` & `S(K) < 0` regimes (Thm 1b):** Because `diamondRelaxedAcousticMetric`
  divides by `S(K)`, Lean's `x / 0 = 0` convention makes `G_◇^relax = G_◇^aff` silently at `S(K) = 0`;
  all relaxed-metric theorems therefore guard `S(K) ≠ 0` or `0 < S(K)`. The completion-of-squares
  identity is a variational *minimum* over `ϕ` only when `0 < S(K)` (it is a maximum when `S(K) < 0`,
  where `G_◇^relax` can even be positive definite on unstable signed-bond lattices). Two-bond
  clamped degeneracy in `(1a)` is proved on the representative pair `(2, 3)`.
- **Posited harmonic Bloch matrix, phase-velocity-only bound, & Minkowski instantiation scope (Thm 2):**
  `diamondWeightedBlochMatrix` and `diamondBlochMatrix` are posited standard harmonic 2-sublattice
  nearest-neighbor Bloch matrices built on `Foundation.Rung2.δ` (`|δ_a| = √3`, nearest-neighbor
  bond length `√3 a_lat`, cubic cell constant `4 a_lat`), NOT derived via infinite-lattice Fourier
  reduction from Module 28 Thm 1's coupled ODEs, and operate strictly in the conservative `γ = 0`
  harmonic regime (disjoint from `γ > 0` Rayleigh dissipation in Module 29A). The speed `c_◇`
  (`diamondAcousticPhaseSpeed`) is the isotropic leading **acoustic-branch phase speed** of this
  posited Bloch matrix; NO group-velocity or continuous-time Lieb–Robinson signal-speed bound is
  proven, and the optical branch explicitly exceeds `c_◇ ‖k‖₂` (witnessed at `k_split`). In `(2c)`,
  only the leading `O(k²)` acoustic dispersion defines the null cone of `η(c_◇)⁻¹`; every finite
  nonzero **acoustic** mode `k ≠ 0` lies strictly off the `η(c_◇)⁻¹` null cone (`ω_-² < c_◇² ‖k‖₂²`,
  whereas the optical branch crosses and exceeds it), and
  finite-`k` cubic dispersion anisotropy (witnessed by `k_X` vs `k_221`) explicitly breaks
  rotational and Lorentz boost invariance at finite `k`. Instantiating Module 28's `∀ c > 0`
  Minkowski theorem at `c = c_◇` does NOT derive Lorentz symmetry from the discrete ODE.
- **Non-sharp global quartic lower-bound envelope (Thm 2b):** The global lower bound in `(2b)` uses
  `S - |f| ≥ (S² - |f|²) / (2 S)`, which drops the nonnegative `(S - |f|)² / (2 S)` remainder.
  Consequently, at uniform `K₀`, the global lower-bound quartic coefficient along `[100]` is
  `-2 K₀ a_lat⁴ / (3 I₀)`, which is `4×` looser than the exact `[100]` Taylor defect
  `-K₀ a_lat⁴ / (6 I₀)` (visible directly from the exact `[100]` formula `4 K₀(1 - cos(a_lat q))/I₀`).
  This lower bound is a one-sided continuum-limit envelope, NOT the exact dispersion defect and NOT
  an upper quartic bound.
- **Rooting classification:** Both theorems are honestly marked `root := .mathematics` (building on
  `Foundation.Rung2.δ` and Module 28's `.mathematics` Minkowski metric, neither of which is a
  Rung-0 Spine constant).
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.Diamond
import Foundation.Rung0_Substrate.InertialWaveMinkowskiAndCausalContinuity

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.DiamondEmergentMetric

open Foundation.Meta Foundation.Rung2 Matrix BigOperators Filter Topology
open Foundation.Rung0.InertialWaveMinkowski

noncomputable section

/-! ## Section 0: Quartic Cosine Upper Bound (Extending Mathlib's Quadratic Bounds) -/

section TrigBounds

private lemma nonneg_of_hasDerivAt_nonneg {f f' : ℝ → ℝ}
    (hf : ∀ t, HasDerivAt f (f' t) t) (h0 : f 0 = 0)
    (hpos : ∀ t, 0 ≤ t → 0 ≤ f' t) {x : ℝ} (hx : 0 ≤ x) : 0 ≤ f x := by
  have hmono : MonotoneOn f (Set.Ici 0) :=
    monotoneOn_of_deriv_nonneg (convex_Ici 0)
      (fun t _ => (hf t).continuousAt.continuousWithinAt)
      (fun t _ => (hf t).differentiableAt.differentiableWithinAt)
      (fun t ht => by
        rw [(hf t).deriv]
        exact hpos t (le_of_lt (by simpa [interior_Ici] using ht)))
  have := hmono Set.self_mem_Ici hx hx
  linarith

private lemma sin_ge_cube_nonneg {x : ℝ} (hx : 0 ≤ x) : x - x ^ 3 / 6 ≤ Real.sin x := by
  have h : 0 ≤ (fun t => Real.sin t - (t - t ^ 3 / 6)) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => Real.sin t - (t - t ^ 3 / 6)) (f' := fun t => Real.cos t - (1 - t ^ 2 / 2))
      (fun t => by
        have hp : HasDerivAt (fun s : ℝ => s ^ 3 / 6) (t ^ 2 / 2) t := by
          convert ((hasDerivAt_pow 3 t).div_const 6) using 1; ring
        exact (Real.hasDerivAt_sin t).fun_sub ((hasDerivAt_id t).fun_sub hp))
      (by simp) (fun t _ => by linarith [Real.one_sub_sq_div_two_le_cos (x := t)]) hx
  linarith

private lemma cos_le_quartic_nonneg {x : ℝ} (hx : 0 ≤ x) :
    Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  have h : 0 ≤ (fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t) x :=
    nonneg_of_hasDerivAt_nonneg
      (f := fun t => (1 - t ^ 2 / 2 + t ^ 4 / 24) - Real.cos t)
      (f' := fun t => Real.sin t - (t - t ^ 3 / 6))
      (fun t => by
        have hp2 : HasDerivAt (fun s : ℝ => s ^ 2 / 2) t t := by
          convert ((hasDerivAt_pow 2 t).div_const 2) using 1; ring
        have hp4 : HasDerivAt (fun s : ℝ => s ^ 4 / 24) (t ^ 3 / 6) t := by
          convert ((hasDerivAt_pow 4 t).div_const 24) using 1; ring
        convert (((hasDerivAt_const t (1 : ℝ)).fun_sub hp2).fun_add hp4).fun_sub
          (Real.hasDerivAt_cos t) using 1
        ring)
      (by simp) (fun t ht => by linarith [sin_ge_cube_nonneg ht]) hx
  linarith

private lemma cos_le_quartic (x : ℝ) : Real.cos x ≤ 1 - x ^ 2 / 2 + x ^ 4 / 24 := by
  rcases le_total 0 x with hx | hx
  · exact cos_le_quartic_nonneg hx
  · have h := cos_le_quartic_nonneg (neg_nonneg.mpr hx)
    rw [Real.cos_neg] at h
    linarith [show (-x) ^ 2 = x ^ 2 by ring, show (-x) ^ 4 = x ^ 4 by ring]

private lemma sin_sq_ge_sq_sub_fourth (u : ℝ) : u ^ 2 - u ^ 4 / 3 ≤ Real.sin u ^ 2 := by
  have htrig : Real.sin u ^ 2 = (1 - Real.cos (2 * u)) / 2 := by
    have hcos := Real.cos_two_mul u
    have hpyth := Real.sin_sq_add_cos_sq u
    linarith
  rw [htrig]
  have h4 := cos_le_quartic (2 * u)
  linarith

end TrigBounds

/-! ## Section 1: Theorem 1 — Clamped Affine & Sublattice-Relaxed 3D Diamond Metrics, Universal `{111}` Cleavage & Linear Shear Split -/

section DiamondMetrics

/-- Real-valued tetrahedral diamond bond vectors lifted from `Foundation.Rung2.δ : Fin 4 → Fin 3 → ℤ`
(unnormalized, `|δ_a| = √3`). -/
def diamondBondVec (a : Fin 4) (μ : Fin 3) : ℝ :=
  (Foundation.Rung2.δ a μ : ℝ)

/-- Clamped / affine rank-2 `3 × 3` bond-stiffness tensor on the 3D diamond tetrahedron
(internal sublattice shift frozen to zero):
`G_◇^aff(K)_{μν} = ∑_{a : Fin 4} K_a · δ_{a,μ} · δ_{a,ν}`. -/
def diamondAffineTensor (K : Fin 4 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun μ ν => ∑ a : Fin 4, K a * diamondBondVec a μ * diamondBondVec a ν

/-- Tetrahedral `A₁` scalar breathing / total-stiffness mode `S(K) = K₀ + K₁ + K₂ + K₃`. -/
def diamondScalarMode (K : Fin 4 → ℝ) : ℝ :=
  K 0 + K 1 + K 2 + K 3

/-- Tetrahedral `T₂` off-diagonal `xy` shear mode `q₀₁(K) = K₀ - K₁ - K₂ + K₃`. -/
def diamondShearXY (K : Fin 4 → ℝ) : ℝ :=
  K 0 - K 1 - K 2 + K 3

/-- Tetrahedral `T₂` off-diagonal `xz` shear mode `q₀₂(K) = K₀ - K₁ + K₂ - K₃`. -/
def diamondShearXZ (K : Fin 4 → ℝ) : ℝ :=
  K 0 - K 1 + K 2 - K 3

/-- Tetrahedral `T₂` off-diagonal `yz` shear mode `q₁₂(K) = K₀ + K₁ - K₂ - K₃`. -/
def diamondShearYZ (K : Fin 4 → ℝ) : ℝ :=
  K 0 + K 1 - K 2 - K 3

/-- Zero-sum (trace-free `T₂`) projection of a 4-bond coupling perturbation `δK`. -/
def diamondTracelessPart (δK : Fin 4 → ℝ) : Fin 4 → ℝ :=
  fun a => δK a - (1 / 4 : ℝ) * diamondScalarMode δK

/-- Bond-weighted tetrahedral dipole vector `w(K)_μ = ∑_{a : Fin 4} K_a · δ_{a,μ}` driving internal
optical sublattice relaxation in bipartite 3D diamond. -/
def diamondBondDipole (K : Fin 4 → ℝ) : Fin 3 → ℝ :=
  fun μ => ∑ a : Fin 4, K a * diamondBondVec a μ

/-- Sublattice-relaxed bipartite 3D diamond acoustic metric (Schur complement eliminating the
internal optical sublattice shift `ϕ` from `∑_a K_a (δ_a · v - ϕ)²`):
`G_◇^relax(K)_{μν} = G_◇^aff(K)_{μν} - w(K)_μ w(K)_ν / S(K)`. -/
def diamondRelaxedAcousticMetric (K : Fin 4 → ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  Matrix.of fun μ ν =>
    diamondAffineTensor K μ ν - diamondBondDipole K μ * diamondBondDipole K ν / diamondScalarMode K

private lemma diamondAffineTensor_explicit (K : Fin 4 → ℝ) :
    diamondAffineTensor K =
      !![diamondScalarMode K, diamondShearXY K, diamondShearXZ K;
         diamondShearXY K, diamondScalarMode K, diamondShearYZ K;
         diamondShearXZ K, diamondShearYZ K, diamondScalarMode K] := by
  ext μ ν
  fin_cases μ <;> fin_cases ν <;>
    simp [diamondAffineTensor, diamondBondVec, Foundation.Rung2.δ,
      diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ, Fin.sum_univ_four] <;>
    ring

private lemma diamondBondDipole_explicit (K : Fin 4 → ℝ) :
    diamondBondDipole K = ![diamondShearYZ K, diamondShearXZ K, diamondShearXY K] := by
  ext μ
  fin_cases μ <;>
    simp [diamondBondDipole, diamondBondVec, Foundation.Rung2.δ,
      diamondShearXY, diamondShearXZ, diamondShearYZ, Fin.sum_univ_four] <;>
    ring

private lemma diamondAffineTensor_quadForm (K : Fin 4 → ℝ) (v : Fin 3 → ℝ) :
    dotProduct v (diamondAffineTensor K *ᵥ v) =
      ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 := by
  rw [diamondAffineTensor_explicit]
  simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_three, Fin.sum_univ_four,
    diamondBondVec, Foundation.Rung2.δ, diamondScalarMode, diamondShearXY, diamondShearXZ,
    diamondShearYZ, Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
  ring

private lemma diamondBond_isotropic_sum (v : Fin 3 → ℝ) :
    ∑ a : Fin 4, (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 =
      4 * ∑ μ : Fin 3, (v μ) ^ 2 := by
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
    Matrix.tail_cons, Int.cast_one, Int.cast_neg]
  ring

private lemma diamondBond_zero_sum (v : Fin 3 → ℝ) :
    ∑ a : Fin 4, ∑ μ : Fin 3, diamondBondVec a μ * v μ = 0 := by
  simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
    Matrix.tail_cons, Int.cast_one, Int.cast_neg]
  ring

private lemma diamondAffineTensor_det (K : Fin 4 → ℝ) :
    Matrix.det (diamondAffineTensor K) =
      16 * (K 0 * K 1 * K 2 + K 0 * K 1 * K 3 + K 0 * K 2 * K 3 + K 1 * K 2 * K 3) := by
  rw [diamondAffineTensor_explicit, Matrix.det_fin_three]
  simp only [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ,
    Matrix.of_apply, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons]
  ring

private lemma diamondRelaxedAcousticMetric_det (K : Fin 4 → ℝ) (hS : diamondScalarMode K ≠ 0) :
    Matrix.det (diamondRelaxedAcousticMetric K) =
      256 * K 0 * K 1 * K 2 * K 3 / diamondScalarMode K := by
  rw [Matrix.det_fin_three]
  simp only [diamondRelaxedAcousticMetric, Matrix.of_apply, diamondAffineTensor_explicit,
    diamondBondDipole_explicit, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons]
  field_simp [hS]
  unfold diamondScalarMode diamondShearXY diamondShearXZ diamondShearYZ
  ring

private lemma diamondRelaxedAcousticMetric_variational (K : Fin 4 → ℝ)
    (hS : diamondScalarMode K ≠ 0) (v : Fin 3 → ℝ) (ϕ : ℝ) :
    ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ - ϕ) ^ 2 =
      dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) +
        diamondScalarMode K * (ϕ - dotProduct (diamondBondDipole K) v / diamondScalarMode K) ^ 2 := by
  simp only [diamondRelaxedAcousticMetric, Matrix.mulVec, dotProduct, Fin.sum_univ_four,
    Fin.sum_univ_three, Matrix.of_apply, diamondAffineTensor_explicit, diamondBondDipole_explicit,
    diamondBondVec, Foundation.Rung2.δ, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
    Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
  field_simp [hS]
  unfold diamondScalarMode diamondShearXY diamondShearXZ diamondShearYZ
  ring

private lemma diamondRelaxedAcousticMetric_quadForm (K : Fin 4 → ℝ)
    (hS : diamondScalarMode K ≠ 0) (v : Fin 3 → ℝ) :
    dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) =
      ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ -
        dotProduct (diamondBondDipole K) v / diamondScalarMode K) ^ 2 := by
  have h := diamondRelaxedAcousticMetric_variational K hS v
    (dotProduct (diamondBondDipole K) v / diamondScalarMode K)
  linarith [show (dotProduct (diamondBondDipole K) v / diamondScalarMode K -
      dotProduct (diamondBondDipole K) v / diamondScalarMode K) ^ 2 = 0 by ring]

private lemma diamond_three_bonds_injective_any (a₀ : Fin 4) (v : Fin 3 → ℝ)
    (h : ∀ a : Fin 4, a ≠ a₀ → ∑ μ : Fin 3, diamondBondVec a μ * v μ = 0) :
    v = 0 := by
  fin_cases a₀
  · have h1 := h 1 (by decide); have h2 := h 2 (by decide); have h3 := h 3 (by decide)
    simp only [Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg] at h1 h2 h3
    ext μ; fin_cases μ <;> simp <;> linarith
  · have h0 := h 0 (by decide); have h2 := h 2 (by decide); have h3 := h 3 (by decide)
    simp only [Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg] at h0 h2 h3
    ext μ; fin_cases μ <;> simp <;> linarith
  · have h0 := h 0 (by decide); have h1 := h 1 (by decide); have h3 := h 3 (by decide)
    simp only [Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg] at h0 h1 h3
    ext μ; fin_cases μ <;> simp <;> linarith
  · have h0 := h 0 (by decide); have h1 := h 1 (by decide); have h2 := h 2 (by decide)
    simp only [Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg] at h0 h1 h2
    ext μ; fin_cases μ <;> simp <;> linarith

private lemma diamondBondVec_ne_zero (a₀ : Fin 4) : diamondBondVec a₀ ≠ 0 := by
  intro h0
  have h := congr_fun h0 0
  fin_cases a₀ <;> simp [diamondBondVec, Foundation.Rung2.δ] at h

private lemma fin3_cases (μ : Fin 3) : μ = 0 ∨ μ = 1 ∨ μ = 2 :=
  match μ with
  | ⟨0, _⟩ => Or.inl rfl
  | ⟨1, _⟩ => Or.inr (Or.inl rfl)
  | ⟨2, _⟩ => Or.inr (Or.inr rfl)

private lemma fin4_cases (a : Fin 4) : a = 0 ∨ a = 1 ∨ a = 2 ∨ a = 3 :=
  match a with
  | ⟨0, _⟩ => Or.inl rfl
  | ⟨1, _⟩ => Or.inr (Or.inl rfl)
  | ⟨2, _⟩ => Or.inr (Or.inr (Or.inl rfl))
  | ⟨3, _⟩ => Or.inr (Or.inr (Or.inr rfl))

private lemma diamondRelaxedAcousticMetric_bond_isolation (a₀ : Fin 4) (K : Fin 4 → ℝ)
    (hS : diamondScalarMode K ≠ 0) :
    16 * K a₀ = dotProduct (diamondBondVec a₀) (diamondRelaxedAcousticMetric K *ᵥ diamondBondVec a₀) +
      diamondScalarMode K * (-1 - dotProduct (diamondBondDipole K) (diamondBondVec a₀) / diamondScalarMode K) ^ 2 := by
  have hvar := diamondRelaxedAcousticMetric_variational K hS (diamondBondVec a₀) (-1)
  have hlhs : ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * diamondBondVec a₀ μ - (-1)) ^ 2 =
      16 * K a₀ := by
    rcases fin4_cases a₀ with rfl | rfl | rfl | rfl <;>
      (simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
        Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
        Matrix.tail_cons, Int.cast_one, Int.cast_neg]; ring)
  linarith

private lemma diamondRelaxedAcousticMetric_cleavage_kernel (a₀ : Fin 4) (K : Fin 4 → ℝ)
    (ha₀ : K a₀ = 0) (hS : diamondScalarMode K ≠ 0) :
    diamondRelaxedAcousticMetric K *ᵥ diamondBondVec a₀ = 0 := by
  ext μ
  rcases fin4_cases a₀ with rfl | rfl | rfl | rfl <;>
    rcases fin3_cases μ with rfl | rfl | rfl <;>
    (simp only [diamondRelaxedAcousticMetric, Matrix.mulVec, dotProduct, Fin.sum_univ_three,
      Matrix.of_apply, diamondAffineTensor_explicit, diamondBondDipole_explicit, diamondBondVec,
      Foundation.Rung2.δ, Matrix.cons_val', Matrix.cons_val_zero, Matrix.cons_val_one,
      Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg,
      Pi.zero_apply];
     field_simp [hS];
     unfold diamondScalarMode diamondShearXY diamondShearXZ diamondShearYZ;
     rw [ha₀]; ring)

/-- **THEOREM 1 (Rung 2, `.mathematics` — `LT-38` / `EXP-LT-201..210`):**
3D Diamond Clamped Affine Bond-Stiffness Tensor (`G_◇^aff`) vs. Sublattice-Relaxed Bipartite
Acoustic Metric (`G_◇^relax`), Exact Determinants, Universal Single-Bond `{111}` Cleavage,
Linearized Scalar ⊕ Off-Diagonal Shear Split (`A₁ ⊕ T₂`) with First-Order Diagonal-Equality (`E`)
Obstruction vs. Finite-Perturbation Relaxed Diagonal-Splitting Witness, and Concrete Non-Vacuity
Witnesses. -/
theorem diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split :
    -- (1a) Clamped / affine bond-stiffness tensor: Walsh-Hadamard form, isotropy, positivity, det, universal single-bond positivity, & pair-(2,3) degeneracy
    ((∀ K : Fin 4 → ℝ,
        (diamondAffineTensor K)ᵀ = diamondAffineTensor K ∧
        diamondAffineTensor K =
          !![diamondScalarMode K, diamondShearXY K, diamondShearXZ K;
             diamondShearXY K, diamondScalarMode K, diamondShearYZ K;
             diamondShearXZ K, diamondShearYZ K, diamondScalarMode K]) ∧
     (∀ K₀ : ℝ, diamondAffineTensor (fun _ => K₀) = (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ)) ∧
     (∀ (K : Fin 4 → ℝ) (v : Fin 3 → ℝ),
        dotProduct v (diamondAffineTensor K *ᵥ v) =
          ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 ∧
        ∑ a : Fin 4, (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 = 4 * ∑ μ : Fin 3, (v μ) ^ 2) ∧
     (∀ (K : Fin 4 → ℝ) (K_min K_max : ℝ),
        (∀ a, K_min ≤ K a) → (∀ a, K a ≤ K_max) →
        ∀ v : Fin 3 → ℝ,
          4 * K_min * ∑ μ : Fin 3, (v μ) ^ 2 ≤ dotProduct v (diamondAffineTensor K *ᵥ v) ∧
          dotProduct v (diamondAffineTensor K *ᵥ v) ≤ 4 * K_max * ∑ μ : Fin 3, (v μ) ^ 2) ∧
     (∀ K : Fin 4 → ℝ, (∀ a, 0 < K a) →
        ∀ v : Fin 3 → ℝ,
          0 ≤ dotProduct v (diamondAffineTensor K *ᵥ v) ∧
          (dotProduct v (diamondAffineTensor K *ᵥ v) = 0 ↔ v = 0)) ∧
     (∀ K : Fin 4 → ℝ,
        Matrix.det (diamondAffineTensor K) =
          16 * (K 0 * K 1 * K 2 + K 0 * K 1 * K 3 + K 0 * K 2 * K 3 + K 1 * K 2 * K 3)) ∧
     (∀ (a₀ : Fin 4) (K : Fin 4 → ℝ), K a₀ = 0 → (∀ a : Fin 4, a ≠ a₀ → 0 < K a) →
        0 < Matrix.det (diamondAffineTensor K) ∧
        ∀ v : Fin 3 → ℝ,
          0 ≤ dotProduct v (diamondAffineTensor K *ᵥ v) ∧
          (dotProduct v (diamondAffineTensor K *ᵥ v) = 0 ↔ v = 0)) ∧
     (∀ K : Fin 4 → ℝ, K 2 = 0 → K 3 = 0 →
        Matrix.det (diamondAffineTensor K) = 0 ∧
        ∃ v : Fin 3 → ℝ, v ≠ 0 ∧ dotProduct v (diamondAffineTensor K *ᵥ v) = 0)) ∧
    -- (1b) Sublattice-relaxed bipartite acoustic metric (Schur complement): variational identity, det = 256 K₀K₁K₂K₃/S, strict PD ↔ all 4 bonds > 0 (for S(K) > 0), & universal (111) cleavage
    ((∀ K : Fin 4 → ℝ, (diamondRelaxedAcousticMetric K)ᵀ = diamondRelaxedAcousticMetric K) ∧
     (∀ K₀ : ℝ, K₀ ≠ 0 →
        diamondScalarMode (fun _ => K₀) ≠ 0 ∧
        diamondBondDipole (fun _ => K₀) = 0 ∧
        diamondRelaxedAcousticMetric (fun _ => K₀) = (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ)) ∧
     (∀ K : Fin 4 → ℝ, diamondScalarMode K ≠ 0 →
        Matrix.det (diamondRelaxedAcousticMetric K) =
          256 * K 0 * K 1 * K 2 * K 3 / diamondScalarMode K ∧
        (∀ (v : Fin 3 → ℝ) (ϕ : ℝ),
          ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ - ϕ) ^ 2 =
            dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) +
              diamondScalarMode K * (ϕ - dotProduct (diamondBondDipole K) v / diamondScalarMode K) ^ 2) ∧
        (∀ v : Fin 3 → ℝ,
          dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) =
            ∑ a : Fin 4, K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ -
              dotProduct (diamondBondDipole K) v / diamondScalarMode K) ^ 2)) ∧
     (∀ K : Fin 4 → ℝ, (∀ a, 0 < K a) →
        0 < Matrix.det (diamondRelaxedAcousticMetric K) ∧
        ∀ v : Fin 3 → ℝ,
          0 ≤ dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) ∧
          (dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) = 0 ↔ v = 0)) ∧
     (∀ K : Fin 4 → ℝ, 0 < diamondScalarMode K →
        ((∀ v : Fin 3 → ℝ, v ≠ 0 → 0 < dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v)) ↔
          ∀ a : Fin 4, 0 < K a)) ∧
     (∀ (a₀ : Fin 4) (K : Fin 4 → ℝ), K a₀ = 0 → diamondScalarMode K ≠ 0 →
        Matrix.det (diamondRelaxedAcousticMetric K) = 0 ∧
        diamondBondVec a₀ ≠ 0 ∧
        diamondRelaxedAcousticMetric K *ᵥ diamondBondVec a₀ = 0 ∧
        dotProduct (diamondBondVec a₀) (diamondRelaxedAcousticMetric K *ᵥ diamondBondVec a₀) = 0)) ∧
    -- (1c) Linearized first-order A₁ ⊕ T₂ split, exact G_◇^relax first variation, & linear E-shear obstruction
    ((∀ (K₀ : ℝ) (δK : Fin 4 → ℝ),
        diamondAffineTensor (fun a => K₀ + δK a) =
          (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ) + diamondAffineTensor δK) ∧
     (∀ (K₀ : ℝ) (δK : Fin 4 → ℝ) (μ ν : Fin 3), K₀ ≠ 0 →
        HasDerivAt (fun ε : ℝ => diamondRelaxedAcousticMetric (fun a => K₀ + ε * δK a) μ ν)
          (diamondAffineTensor δK μ ν) 0) ∧
     (∀ δK : Fin 4 → ℝ,
        Matrix.trace (diamondAffineTensor δK) = 3 * diamondScalarMode δK ∧
        (Matrix.trace (diamondAffineTensor δK) = 0 ↔ ∑ a : Fin 4, δK a = 0) ∧
        diamondAffineTensor δK =
          diamondScalarMode δK • (1 : Matrix (Fin 3) (Fin 3) ℝ) +
            diamondAffineTensor (diamondTracelessPart δK) ∧
        Matrix.trace (diamondAffineTensor (diamondTracelessPart δK)) = 0 ∧
        (∀ μ : Fin 3, diamondAffineTensor (diamondTracelessPart δK) μ μ = 0) ∧
        (∑ μ : Fin 3, ∑ ν : Fin 3,
            (diamondScalarMode δK • (1 : Matrix (Fin 3) (Fin 3) ℝ)) μ ν *
              diamondAffineTensor (diamondTracelessPart δK) μ ν = 0) ∧
        (∑ μ : Fin 3, ∑ ν : Fin 3, (diamondAffineTensor δK μ ν) ^ 2 =
          3 * (diamondScalarMode δK) ^ 2 +
            2 * ((diamondShearXY δK) ^ 2 + (diamondShearXZ δK) ^ 2 + (diamondShearYZ δK) ^ 2))) ∧
     (∀ a b c : ℝ,
        let δK : Fin 4 → ℝ :=
          ![(a + b + c) / 4, (-a - b + c) / 4, (-a + b - c) / 4, (a - b - c) / 4]
        ∑ k : Fin 4, δK k = 0 ∧
        Matrix.trace (diamondAffineTensor δK) = 0 ∧
        diamondAffineTensor δK = !![0, a, b; a, 0, c; b, c, 0]) ∧
     (∀ δK : Fin 4 → ℝ,
        diamondAffineTensor δK 0 0 = diamondAffineTensor δK 1 1 ∧
        diamondAffineTensor δK 1 1 = diamondAffineTensor δK 2 2 ∧
        diamondAffineTensor δK ≠ !![1, 0, 0; 0, -1, 0; 0, 0, 0])) ∧
    -- (1d) Concrete non-vacuity witnesses: uniform, clamped-vs-relaxed cleavage, pure linear T₂, & finite-perturbation relaxed diagonal-splitting witness
    ((diamondAffineTensor (fun _ => 1) = (4 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
      diamondRelaxedAcousticMetric (fun _ => 1) = (4 : ℝ) • (1 : Matrix (Fin 3) (Fin 3) ℝ) ∧
      Matrix.det (diamondAffineTensor (fun _ => 1)) = 64 ∧
      Matrix.det (diamondRelaxedAcousticMetric (fun _ => 1)) = 64) ∧
     (Matrix.det (diamondAffineTensor ![1, 1, 1, 0]) = 16 ∧
      Matrix.det (diamondRelaxedAcousticMetric ![1, 1, 1, 0]) = 0 ∧
      diamondRelaxedAcousticMetric ![1, 1, 1, 0] *ᵥ diamondBondVec 3 = 0) ∧
     (let δK : Fin 4 → ℝ := ![1, -1, -1, 1]
      ∑ a : Fin 4, δK a = 0 ∧
      Matrix.trace (diamondAffineTensor δK) = 0 ∧
      diamondAffineTensor δK = !![0, 4, 0; 4, 0, 0; 0, 0, 0]) ∧
     (let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
      diamondRelaxedAcousticMetric K_E = !![16 / 3, 0, 0; 0, 6, 2; 0, 2, 6] ∧
      diamondRelaxedAcousticMetric K_E 0 0 ≠ diamondRelaxedAcousticMetric K_E 1 1 ∧
      Matrix.det (diamondRelaxedAcousticMetric K_E) = 512 / 3)) := by
  have h1b_pd : ∀ K : Fin 4 → ℝ, (∀ a, 0 < K a) →
      0 < Matrix.det (diamondRelaxedAcousticMetric K) ∧
      ∀ v : Fin 3 → ℝ,
        0 ≤ dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) ∧
        (dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) = 0 ↔ v = 0) := by
    intro K hK
    have hS_pos : 0 < diamondScalarMode K := by
      unfold diamondScalarMode
      linarith [hK 0, hK 1, hK 2, hK 3]
    refine ⟨?_, ?_⟩
    · rw [diamondRelaxedAcousticMetric_det K hS_pos.ne']
      have h0 := hK 0; have h1 := hK 1; have h2 := hK 2; have h3 := hK 3
      positivity
    · intro v
      rw [diamondRelaxedAcousticMetric_quadForm K hS_pos.ne' v]
      set μv : ℝ := dotProduct (diamondBondDipole K) v / diamondScalarMode K
      have hnn : ∀ a : Fin 4, 0 ≤ K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ - μv) ^ 2 :=
        fun a => mul_nonneg (hK a).le (sq_nonneg _)
      refine ⟨Finset.sum_nonneg fun a _ => hnn a, ?_⟩
      constructor
      · intro h0
        have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hnn a)).mp h0
        have heq : ∀ a : Fin 4, ∑ μ : Fin 3, diamondBondVec a μ * v μ = μv := fun a => by
          have ha := sq_eq_zero_iff.mp
            ((mul_eq_zero.mp (hall a (Finset.mem_univ a))).resolve_left (hK a).ne')
          linarith
        have hsum_eq : ∑ a : Fin 4, ∑ μ : Fin 3, diamondBondVec a μ * v μ = 4 * μv := by
          simp only [heq, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
          ring
        have hμ0 : μv = 0 := by linarith [diamondBond_zero_sum v]
        exact diamond_three_bonds_injective_any 3 v fun a _ => by rw [heq a, hμ0]
      · intro hv
        subst hv
        have hμ0 : μv = 0 := by simp [μv]
        simp [hμ0]
  refine ⟨⟨?_, ?_, ?_, ?_, ?_, diamondAffineTensor_det, ?_, ?_⟩,
    ⟨?_, ?_, ?_, h1b_pd, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, ?_, ?_, ?_⟩⟩
  · -- (1a-i) symmetry + explicit Walsh-Hadamard matrix
    intro K
    refine ⟨?_, diamondAffineTensor_explicit K⟩
    rw [diamondAffineTensor_explicit]
    ext μ ν
    fin_cases μ <;> fin_cases ν <;> simp
  · -- (1a-ii) uniform isotropy
    intro K₀
    rw [diamondAffineTensor_explicit]
    ext μ ν
    fin_cases μ <;> fin_cases ν <;>
      simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> ring
  · -- (1a-iii) quad form + isotropic sum
    intro K v
    exact ⟨diamondAffineTensor_quadForm K v, diamondBond_isotropic_sum v⟩
  · -- (1a-iv) spectral bracket
    intro K K_min K_max hmin hmax v
    have hmin_eq : 4 * K_min * ∑ μ : Fin 3, (v μ) ^ 2 = K_min * (4 * ∑ μ : Fin 3, (v μ) ^ 2) := by ring
    have hmax_eq : 4 * K_max * ∑ μ : Fin 3, (v μ) ^ 2 = K_max * (4 * ∑ μ : Fin 3, (v μ) ^ 2) := by ring
    rw [diamondAffineTensor_quadForm, hmin_eq, hmax_eq, ← diamondBond_isotropic_sum v,
      Finset.mul_sum, Finset.mul_sum]
    constructor
    · exact Finset.sum_le_sum fun a _ =>
        mul_le_mul_of_nonneg_right (hmin a) (sq_nonneg _)
    · exact Finset.sum_le_sum fun a _ =>
        mul_le_mul_of_nonneg_right (hmax a) (sq_nonneg _)
  · -- (1a-v) strict PD for all K_a > 0
    intro K hK v
    rw [diamondAffineTensor_quadForm]
    have hnn : ∀ a : Fin 4, 0 ≤ K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 := fun a =>
      mul_nonneg (hK a).le (sq_nonneg _)
    refine ⟨Finset.sum_nonneg fun a _ => hnn a, ?_⟩
    constructor
    · intro h0
      have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hnn a)).mp h0
      exact diamond_three_bonds_injective_any 3 v fun a _ =>
        sq_eq_zero_iff.mp ((mul_eq_zero.mp (hall a (Finset.mem_univ a))).resolve_left (hK a).ne')
    · intro hv; subst hv; simp
  · -- (1a-vii) universal single-bond clamped affine positivity for arbitrary a₀ : Fin 4
    intro a₀ K ha₀ hpos
    refine ⟨?_, ?_⟩
    · rw [diamondAffineTensor_det]
      rcases fin4_cases a₀ with rfl | rfl | rfl | rfl
      · rw [ha₀]; have h1 := hpos 1 (by decide); have h2 := hpos 2 (by decide); have h3 := hpos 3 (by decide); positivity
      · rw [ha₀]; have h0 := hpos 0 (by decide); have h2 := hpos 2 (by decide); have h3 := hpos 3 (by decide); positivity
      · rw [ha₀]; have h0 := hpos 0 (by decide); have h1 := hpos 1 (by decide); have h3 := hpos 3 (by decide); positivity
      · rw [ha₀]; have h0 := hpos 0 (by decide); have h1 := hpos 1 (by decide); have h2 := hpos 2 (by decide); positivity
    · intro v
      rw [diamondAffineTensor_quadForm]
      have hnn : ∀ a : Fin 4, 0 ≤ K a * (∑ μ : Fin 3, diamondBondVec a μ * v μ) ^ 2 := fun a => by
        by_cases hEq : a = a₀
        · subst hEq; simp [ha₀]
        · exact mul_nonneg (hpos a hEq).le (sq_nonneg _)
      refine ⟨Finset.sum_nonneg fun a _ => hnn a, ?_⟩
      constructor
      · intro hz
        have hall := (Finset.sum_eq_zero_iff_of_nonneg (fun a _ => hnn a)).mp hz
        exact diamond_three_bonds_injective_any a₀ v fun a hne =>
          sq_eq_zero_iff.mp ((mul_eq_zero.mp (hall a (Finset.mem_univ a))).resolve_left (hpos a hne).ne')
      · intro hv; subst hv; simp
  · -- (1a-viii) two-bond clamped degeneracy (K₂ = K₃ = 0, explicit witness ![0, 1, -1])
    intro K h2 h3
    refine ⟨by rw [diamondAffineTensor_det, h2, h3]; ring, ?_⟩
    refine ⟨![0, 1, -1], ?_, ?_⟩
    · intro h0
      have := congr_fun h0 1
      simp at this
    · rw [diamondAffineTensor_quadForm]
      simp [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ, h2, h3]
  · -- (1b-i) symmetry of relaxed acoustic metric
    intro K
    ext μ ν
    simp only [Matrix.transpose_apply, diamondRelaxedAcousticMetric, Matrix.of_apply,
      diamondAffineTensor_explicit]
    fin_cases μ <;> fin_cases ν <;> simp <;> ring
  · -- (1b-ii) uniform equivalence of relaxed acoustic metric (K₀ ≠ 0)
    intro K₀ hK₀
    have hS : diamondScalarMode (fun _ => K₀) ≠ 0 := by
      unfold diamondScalarMode
      intro h0
      exact hK₀ (by linarith)
    have hdip : diamondBondDipole (fun _ => K₀) = 0 := by
      rw [diamondBondDipole_explicit]
      ext μ
      fin_cases μ <;> simp [diamondShearXY, diamondShearXZ, diamondShearYZ]
    refine ⟨hS, hdip, ?_⟩
    ext μ ν
    simp only [diamondRelaxedAcousticMetric, Matrix.of_apply, hdip, Pi.zero_apply, zero_mul,
      zero_div, sub_zero, diamondAffineTensor_explicit]
    fin_cases μ <;> fin_cases ν <;>
      simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> ring
  · -- (1b-iii) exact det, variational minimization identity, & variance quad form
    intro K hS
    exact ⟨diamondRelaxedAcousticMetric_det K hS,
      diamondRelaxedAcousticMetric_variational K hS,
      diamondRelaxedAcousticMetric_quadForm K hS⟩
  · -- (1b-v) exact strict PD iff ∀ a, 0 < K a (for 0 < S(K))
    intro K hS
    constructor
    · intro hpd a₀
      have hiso := diamondRelaxedAcousticMetric_bond_isolation a₀ K hS.ne'
      have hpos := hpd (diamondBondVec a₀) (diamondBondVec_ne_zero a₀)
      have hnn : 0 ≤ diamondScalarMode K *
          (-1 - dotProduct (diamondBondDipole K) (diamondBondVec a₀) / diamondScalarMode K) ^ 2 :=
        mul_nonneg hS.le (sq_nonneg _)
      linarith
    · intro hK v hv
      rcases (h1b_pd K hK).2 v with ⟨hnn, hiff⟩
      exact lt_of_le_of_ne hnn (Ne.symm (mt hiff.mp hv))
  · -- (1b-vi) universal single-bond (111) honeycomb sheet cleavage for arbitrary a₀ : Fin 4
    intro a₀ K ha₀ hS
    have hdet : Matrix.det (diamondRelaxedAcousticMetric K) = 0 := by
      rw [diamondRelaxedAcousticMetric_det K hS]
      rcases fin4_cases a₀ with rfl | rfl | rfl | rfl <;> simp [ha₀]
    have hker := diamondRelaxedAcousticMetric_cleavage_kernel a₀ K ha₀ hS
    exact ⟨hdet, diamondBondVec_ne_zero a₀, hker, by rw [hker, dotProduct_zero]⟩
  · -- (1c-i) exact linearization of affine tensor
    intro K₀ δK
    rw [diamondAffineTensor_explicit, diamondAffineTensor_explicit]
    ext μ ν
    fin_cases μ <;> fin_cases ν <;>
      simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> ring
  · -- (1c-ii) exact first-order variation of G_◇^relax around uniform K₀ ≠ 0 equals G_◇^aff(δK)
    intro K₀ δK μ ν hK₀
    have haff : ∀ ε : ℝ, diamondAffineTensor (fun a => K₀ + ε * δK a) μ ν =
        diamondAffineTensor (fun _ => K₀) μ ν + ε * diamondAffineTensor δK μ ν := by
      intro ε
      simp only [diamondAffineTensor, Matrix.of_apply, Fin.sum_univ_four]
      ring
    have hdip : ∀ (ε : ℝ) (ρ : Fin 3),
        diamondBondDipole (fun a => K₀ + ε * δK a) ρ = ε * diamondBondDipole δK ρ := by
      intro ε ρ
      rcases fin3_cases ρ with rfl | rfl | rfl <;>
        (simp only [diamondBondDipole_explicit, diamondShearXY, diamondShearXZ, diamondShearYZ,
          Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
          Matrix.tail_cons]; ring)
    have hS_eq : ∀ ε : ℝ,
        diamondScalarMode (fun a => K₀ + ε * δK a) = 4 * K₀ + ε * diamondScalarMode δK := by
      intro ε; unfold diamondScalarMode; ring
    have hfun : (fun ε : ℝ => diamondRelaxedAcousticMetric (fun a => K₀ + ε * δK a) μ ν) =
        fun ε : ℝ => (diamondAffineTensor (fun _ => K₀) μ ν + ε * diamondAffineTensor δK μ ν) -
          (ε ^ 2 * (diamondBondDipole δK μ * diamondBondDipole δK ν)) / (4 * K₀ + ε * diamondScalarMode δK) := by
      ext ε
      simp only [diamondRelaxedAcousticMetric, Matrix.of_apply, haff, hdip, hS_eq]
      ring
    rw [hfun]
    have hd1 : HasDerivAt (fun ε : ℝ => diamondAffineTensor (fun _ => K₀) μ ν + ε * diamondAffineTensor δK μ ν)
        (diamondAffineTensor δK μ ν) 0 := by
      convert (hasDerivAt_const (0 : ℝ) (diamondAffineTensor (fun _ => K₀) μ ν)).add
        ((hasDerivAt_id (0 : ℝ)).mul_const (diamondAffineTensor δK μ ν)) using 1; ring
    have hd_num : HasDerivAt (fun ε : ℝ => ε ^ 2 * (diamondBondDipole δK μ * diamondBondDipole δK ν)) 0 0 := by
      convert ((hasDerivAt_pow 2 (0 : ℝ)).mul_const (diamondBondDipole δK μ * diamondBondDipole δK ν)) using 1; ring
    have hd_den : HasDerivAt (fun ε : ℝ => 4 * K₀ + ε * diamondScalarMode δK) (diamondScalarMode δK) 0 := by
      convert (hasDerivAt_const (0 : ℝ) (4 * K₀)).add
        ((hasDerivAt_id (0 : ℝ)).mul_const (diamondScalarMode δK)) using 1; ring
    have hden0 : (4 * K₀ + 0 * diamondScalarMode δK) ≠ 0 := by
      simp [hK₀]
    have hd_schur : HasDerivAt
        (fun ε : ℝ => (ε ^ 2 * (diamondBondDipole δK μ * diamondBondDipole δK ν)) / (4 * K₀ + ε * diamondScalarMode δK))
        0 0 := by
      convert hd_num.div hd_den hden0 using 1; ring
    convert hd1.sub hd_schur using 1; ring
  · -- (1c-iii) A₁ ⊕ T₂ trace, Frobenius orthogonality, & Frobenius norm
    intro δK
    have htr : Matrix.trace (diamondAffineTensor δK) = 3 * diamondScalarMode δK := by
      rw [diamondAffineTensor_explicit, Matrix.trace]
      simp [Fin.sum_univ_three]
      ring
    have htr_iff : Matrix.trace (diamondAffineTensor δK) = 0 ↔ ∑ a : Fin 4, δK a = 0 := by
      rw [htr]
      unfold diamondScalarMode
      simp only [Fin.sum_univ_four]
      constructor <;> intro h <;> linarith
    have hsplit : diamondAffineTensor δK =
        diamondScalarMode δK • (1 : Matrix (Fin 3) (Fin 3) ℝ) +
          diamondAffineTensor (diamondTracelessPart δK) := by
      rw [diamondAffineTensor_explicit, diamondAffineTensor_explicit]
      ext μ ν
      fin_cases μ <;> fin_cases ν <;>
        simp [diamondTracelessPart, diamondScalarMode, diamondShearXY, diamondShearXZ,
          diamondShearYZ] <;> ring
    have hdiag0 : ∀ μ : Fin 3, diamondAffineTensor (diamondTracelessPart δK) μ μ = 0 := by
      intro μ
      rw [diamondAffineTensor_explicit]
      fin_cases μ <;> simp [diamondTracelessPart, diamondScalarMode] <;> ring
    have htr0 : Matrix.trace (diamondAffineTensor (diamondTracelessPart δK)) = 0 := by
      simp [Matrix.trace, hdiag0]
    have horth : ∑ μ : Fin 3, ∑ ν : Fin 3,
        (diamondScalarMode δK • (1 : Matrix (Fin 3) (Fin 3) ℝ)) μ ν *
          diamondAffineTensor (diamondTracelessPart δK) μ ν = 0 := by
      simp [Fin.sum_univ_three, hdiag0]
    have hfrob : ∑ μ : Fin 3, ∑ ν : Fin 3, (diamondAffineTensor δK μ ν) ^ 2 =
        3 * (diamondScalarMode δK) ^ 2 +
          2 * ((diamondShearXY δK) ^ 2 + (diamondShearXZ δK) ^ 2 + (diamondShearYZ δK) ^ 2) := by
      rw [diamondAffineTensor_explicit]
      simp [Fin.sum_univ_three]
      ring
    exact ⟨htr, htr_iff, hsplit, htr0, hdiag0, horth, hfrob⟩
  · -- (1c-iii) surjectivity onto 3-dim T₂ symmetric zero-diagonal shear matrices
    intro a b c
    dsimp only
    have hsum : ∑ k : Fin 4,
        (![(a + b + c) / 4, (-a - b + c) / 4, (-a + b - c) / 4, (a - b - c) / 4] : Fin 4 → ℝ) k = 0 := by
      simp [Fin.sum_univ_four]; ring
    have hmat : diamondAffineTensor ![(a + b + c) / 4, (-a - b + c) / 4, (-a + b - c) / 4, (a - b - c) / 4] =
        !![0, a, b; a, 0, c; b, c, 0] := by
      rw [diamondAffineTensor_explicit]
      ext μ ν
      fin_cases μ <;> fin_cases ν <;>
        simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> ring
    have htr : Matrix.trace (diamondAffineTensor ![(a + b + c) / 4, (-a - b + c) / 4, (-a + b - c) / 4, (a - b - c) / 4]) = 0 := by
      rw [hmat, Matrix.trace]; simp [Fin.sum_univ_three]
    exact ⟨hsum, htr, hmat⟩
  · -- (1c-iv) linear first-order E-shear obstruction
    intro δK
    have h01 : diamondAffineTensor δK 0 0 = diamondAffineTensor δK 1 1 := by
      rw [diamondAffineTensor_explicit]; simp
    have h12 : diamondAffineTensor δK 1 1 = diamondAffineTensor δK 2 2 := by
      rw [diamondAffineTensor_explicit]; simp
    refine ⟨h01, h12, ?_⟩
    intro heq
    have h0 := congr_fun (congr_fun heq 0) 0
    have h1 := congr_fun (congr_fun heq 1) 1
    simp at h0 h1
    linarith
  · -- (1d-i) uniform witness K = (1, 1, 1, 1)
    have hS1 : diamondScalarMode (fun _ => (1 : ℝ)) ≠ 0 := by unfold diamondScalarMode; norm_num
    refine ⟨?_, ?_, ?_, ?_⟩
    · rw [diamondAffineTensor_explicit]
      ext μ ν
      fin_cases μ <;> fin_cases ν <;>
        simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> norm_num
    · ext μ ν
      simp only [diamondRelaxedAcousticMetric, Matrix.of_apply, diamondAffineTensor_explicit,
        diamondBondDipole_explicit]
      fin_cases μ <;> fin_cases ν <;>
        simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> norm_num
    · rw [diamondAffineTensor_det]; norm_num
    · rw [diamondRelaxedAcousticMetric_det _ hS1]; unfold diamondScalarMode; norm_num
  · -- (1d-ii) clamped-vs-relaxed single-bond cleavage contrast K = (1, 1, 1, 0)
    have hS3 : diamondScalarMode (![1, 1, 1, 0] : Fin 4 → ℝ) ≠ 0 := by
      simp [diamondScalarMode]; norm_num
    refine ⟨by rw [diamondAffineTensor_det]; simp, ?_, ?_⟩
    · rw [diamondRelaxedAcousticMetric_det _ hS3]; simp
    · exact diamondRelaxedAcousticMetric_cleavage_kernel 3 ![1, 1, 1, 0] (by simp) hS3
  · -- (1d-iii) pure first-order traceless T₂ shear witness δK = (1, -1, -1, 1)
    dsimp only
    have hsum : ∑ a : Fin 4, (![1, -1, -1, 1] : Fin 4 → ℝ) a = 0 := by
      simp [Fin.sum_univ_four]
    have hmat : diamondAffineTensor ![1, -1, -1, 1] = !![0, 4, 0; 4, 0, 0; 0, 0, 0] := by
      rw [diamondAffineTensor_explicit]
      ext μ ν
      fin_cases μ <;> fin_cases ν <;>
        simp [diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> norm_num
    have htr : Matrix.trace (diamondAffineTensor ![1, -1, -1, 1]) = 0 := by
      rw [hmat, Matrix.trace]; simp [Fin.sum_univ_three]
    exact ⟨hsum, htr, hmat⟩
  · -- (1d-iv) finite-perturbation E-type diagonal-splitting witness under sublattice relaxation
    dsimp only
    let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
    have hS_E : diamondScalarMode K_E ≠ 0 := by unfold diamondScalarMode; simp [K_E]; norm_num
    have hmat : diamondRelaxedAcousticMetric K_E = !![16 / 3, 0, 0; 0, 6, 2; 0, 2, 6] := by
      ext μ ν
      simp only [diamondRelaxedAcousticMetric, Matrix.of_apply, diamondAffineTensor_explicit,
        diamondBondDipole_explicit]
      fin_cases μ <;> fin_cases ν <;>
        simp [K_E, diamondScalarMode, diamondShearXY, diamondShearXZ, diamondShearYZ] <;> norm_num
    have hdiag_ne : diamondRelaxedAcousticMetric K_E 0 0 ≠ diamondRelaxedAcousticMetric K_E 1 1 := by
      rw [hmat]; norm_num
    have hdet : Matrix.det (diamondRelaxedAcousticMetric K_E) = 512 / 3 := by
      rw [diamondRelaxedAcousticMetric_det K_E hS_E]
      unfold diamondScalarMode
      simp [K_E]
      norm_num
    exact ⟨hmat, hdiag_ne, hdet⟩

end DiamondMetrics

/-! ## Section 2: Theorem 2 — Non-Uniform & Uniform Bipartite 3D Diamond Bloch Dispersion, Exact `G_◇^relax(K)` Continuum Metric Limit, Acoustic Phase Speed `c_◇`, & 3+1D Minkowski Instantiation -/

section DiamondBlochDispersion

/-- Real part of the non-uniform bipartite diamond structure factor
`Re f_K(k) = ∑_{a : Fin 4} K_a cos(a_lat (δ_a · k))`. -/
def diamondWeightedStructFactorRe (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∑ a : Fin 4, K a * Real.cos (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ)

/-- Imaginary part of the non-uniform bipartite diamond structure factor
`Im f_K(k) = ∑_{a : Fin 4} K_a sin(a_lat (δ_a · k))`. -/
def diamondWeightedStructFactorIm (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∑ a : Fin 4, K a * Real.sin (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ)

/-- Complex non-uniform bipartite diamond structure factor `f_K(k) = ∑_{a : Fin 4} K_a exp(i a_lat (δ_a · k))`. -/
def diamondWeightedStructFactor (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℂ :=
  ⟨diamondWeightedStructFactorRe K a_lat k, diamondWeightedStructFactorIm K a_lat k⟩

/-- Squared modulus `|f_K(k)|² = (Re f_K(k))² + (Im f_K(k))²`. -/
def diamondWeightedStructFactorNormSq (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (diamondWeightedStructFactorRe K a_lat k) ^ 2 + (diamondWeightedStructFactorIm K a_lat k) ^ 2

/-- Modulus `|f_K(k)| = √(|f_K(k)|²)`. -/
def diamondWeightedStructFactorAbs (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  Real.sqrt (diamondWeightedStructFactorNormSq K a_lat k)

/-- Posited non-uniform harmonic `2 × 2` Hermitian Bloch dynamical matrix of the 2-sublattice
bipartite 3D diamond crystal with bond weights `K : Fin 4 → ℝ` built on `Foundation.Rung2.δ`:
`D_◇(I₀, K, a_lat, k) = (1 / I₀) !![S(K), -f_K(k); -f̄_K(k), S(K)]`. -/
def diamondWeightedBlochMatrix (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) :
    Matrix (Fin 2) (Fin 2) ℂ :=
  !![((diamondScalarMode K / I₀ : ℝ) : ℂ),
     -((1 / I₀ : ℝ) : ℂ) * diamondWeightedStructFactor K a_lat k;
     -((1 / I₀ : ℝ) : ℂ) * star (diamondWeightedStructFactor K a_lat k),
     ((diamondScalarMode K / I₀ : ℝ) : ℂ)]

/-- Non-uniform acoustic-branch squared frequency `ω_{◇,-}²(K, k) = (S(K) - |f_K(k)|) / I₀`. -/
def diamondWeightedAcousticOmegaSq (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) / I₀

/-- Non-uniform optical-branch squared frequency `ω_{◇,+}²(K, k) = (S(K) + |f_K(k)|) / I₀`. -/
def diamondWeightedOpticalOmegaSq (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (diamondScalarMode K + diamondWeightedStructFactorAbs K a_lat k) / I₀

/-- Real part of the uniform bipartite diamond structure factor `Re f(k) = ∑_{a : Fin 4} cos(a_lat (δ_a · k))`. -/
def diamondStructFactorRe (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∑ a : Fin 4, Real.cos (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ)

/-- Imaginary part of the uniform bipartite diamond structure factor `Im f(k) = ∑_{a : Fin 4} sin(a_lat (δ_a · k))`. -/
def diamondStructFactorIm (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  ∑ a : Fin 4, Real.sin (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ)

/-- Complex uniform bipartite diamond structure factor `f(k) = ∑_{a : Fin 4} exp(i a_lat (δ_a · k))`. -/
def diamondStructFactor (a_lat : ℝ) (k : Fin 3 → ℝ) : ℂ :=
  ⟨diamondStructFactorRe a_lat k, diamondStructFactorIm a_lat k⟩

/-- Squared modulus `|f(k)|² = (Re f(k))² + (Im f(k))²` of the uniform diamond structure factor. -/
def diamondStructFactorNormSq (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (diamondStructFactorRe a_lat k) ^ 2 + (diamondStructFactorIm a_lat k) ^ 2

/-- Modulus `|f(k)| = √(|f(k)|²)` of the uniform diamond structure factor. -/
def diamondStructFactorAbs (a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  Real.sqrt (diamondStructFactorNormSq a_lat k)

/-- The 6 unordered pairs of tetrahedral diamond bonds `(a < b)` whose differences `δ_a - δ_b` form
the FCC next-nearest-neighbor shell. -/
def diamondFccPair : Fin 6 → Fin 4 × Fin 4
  | 0 => (0, 1)
  | 1 => (0, 2)
  | 2 => (0, 3)
  | 3 => (1, 2)
  | 4 => (1, 3)
  | 5 => (2, 3)

/-- Posited uniform harmonic `2 × 2` Hermitian Bloch dynamical matrix of the 2-sublattice bipartite
3D diamond crystal built on `Foundation.Rung2.δ`:
`D_◇(I₀, K₀, a_lat, k) = (K₀ / I₀) !![4, -f(k); -f̄(k), 4]`. -/
def diamondBlochMatrix (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ) : Matrix (Fin 2) (Fin 2) ℂ :=
  !![((4 * K₀ / I₀ : ℝ) : ℂ), -((K₀ / I₀ : ℝ) : ℂ) * diamondStructFactor a_lat k;
     -((K₀ / I₀ : ℝ) : ℂ) * star (diamondStructFactor a_lat k), ((4 * K₀ / I₀ : ℝ) : ℂ)]

/-- Uniform acoustic-branch squared frequency `ω_{◇,-}²(k) = (K₀ / I₀) (4 - |f(k)|)` on bipartite 3D diamond. -/
def diamondAcousticOmegaSq (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (K₀ / I₀) * (4 - diamondStructFactorAbs a_lat k)

/-- Uniform optical-branch squared frequency `ω_{◇,+}²(k) = (K₀ / I₀) (4 + |f(k)|)` on bipartite 3D diamond. -/
def diamondOpticalOmegaSq (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ) : ℝ :=
  (K₀ / I₀) * (4 + diamondStructFactorAbs a_lat k)

/-- Isotropic leading continuum acoustic phase speed of the posited uniform 2-sublattice 3D diamond
Bloch matrix (`|δ_a| = √3`, nearest-neighbor bond distance `√3 a_lat`, cubic constant `4 a_lat`):
`c_◇(I₀, K₀, a_lat) = a_lat * √(2 K₀ / I₀)`. -/
def diamondAcousticPhaseSpeed (I₀ K₀ a_lat : ℝ) : ℝ :=
  a_lat * Real.sqrt (2 * K₀ / I₀)

private lemma cos_sub_eq_one_sub_two_sin_sq (α β : ℝ) :
    Real.cos α * Real.cos β + Real.sin α * Real.sin β = 1 - 2 * Real.sin ((α - β) / 2) ^ 2 := by
  have h1 := Real.cos_sub α β
  have h2 := Real.cos_two_mul ((α - β) / 2)
  have hpyth := Real.sin_sq_add_cos_sq ((α - β) / 2)
  have hmul : 2 * ((α - β) / 2) = α - β := by ring
  rw [hmul] at h2
  linarith

private lemma diamondWeightedStructFactor_eq_exp_sum (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactor K a_lat k =
      ∑ a : Fin 4,
        (K a : ℂ) * Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) := by
  apply Complex.ext
  · simp only [diamondWeightedStructFactor, diamondWeightedStructFactorRe, Complex.re_sum,
      Complex.mul_re, Complex.ofReal_re, Complex.ofReal_im, zero_mul, sub_zero]
    refine Finset.sum_congr rfl fun a _ => ?_
    have hexp :
        Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) =
          Complex.exp (((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ) * Complex.I) := by
      congr 1; ring
    rw [hexp, Complex.exp_ofReal_mul_I_re]
  · simp only [diamondWeightedStructFactor, diamondWeightedStructFactorIm, Complex.im_sum,
      Complex.mul_im, Complex.ofReal_re, Complex.ofReal_im, zero_mul, add_zero]
    refine Finset.sum_congr rfl fun a _ => ?_
    have hexp :
        Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) =
          Complex.exp (((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ) * Complex.I) := by
      congr 1; ring
    rw [hexp, Complex.exp_ofReal_mul_I_im]

private lemma diamondStructFactor_eq_exp_sum (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondStructFactor a_lat k =
      ∑ a : Fin 4,
        Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) := by
  have h := diamondWeightedStructFactor_eq_exp_sum (fun _ => (1 : ℝ)) a_lat k
  have hlhs : diamondWeightedStructFactor (fun _ => (1 : ℝ)) a_lat k = diamondStructFactor a_lat k := by
    apply Complex.ext <;>
      simp [diamondWeightedStructFactor, diamondWeightedStructFactorRe,
        diamondWeightedStructFactorIm, diamondStructFactor, diamondStructFactorRe,
        diamondStructFactorIm]
  rw [hlhs] at h
  simpa using h

private lemma diamondWeightedStructFactorNormSq_eq_fcc (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactorNormSq K a_lat k =
      (diamondScalarMode K) ^ 2 -
        4 * ∑ p : Fin 6,
          K (diamondFccPair p).1 * K (diamondFccPair p).2 *
            Real.sin (a_lat * (∑ μ : Fin 3,
              (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 := by
  unfold diamondWeightedStructFactorNormSq diamondWeightedStructFactorRe diamondWeightedStructFactorIm
    diamondScalarMode
  set α : Fin 4 → ℝ := fun a => a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ
  have hdiff : ∀ a b : Fin 4,
      (α a - α b) / 2 =
        a_lat * (∑ μ : Fin 3, (diamondBondVec a μ - diamondBondVec b μ) * k μ) / 2 := by
    intro a b
    simp only [α, Fin.sum_univ_three]
    ring
  have hsq :
      (∑ a : Fin 4, K a * Real.cos (α a)) ^ 2 + (∑ a : Fin 4, K a * Real.sin (α a)) ^ 2 =
        K 0 ^ 2 * (Real.cos (α 0) ^ 2 + Real.sin (α 0) ^ 2) +
        K 1 ^ 2 * (Real.cos (α 1) ^ 2 + Real.sin (α 1) ^ 2) +
        K 2 ^ 2 * (Real.cos (α 2) ^ 2 + Real.sin (α 2) ^ 2) +
        K 3 ^ 2 * (Real.cos (α 3) ^ 2 + Real.sin (α 3) ^ 2) +
        2 * (K 0 * K 1 * (Real.cos (α 0) * Real.cos (α 1) + Real.sin (α 0) * Real.sin (α 1)) +
             K 0 * K 2 * (Real.cos (α 0) * Real.cos (α 2) + Real.sin (α 0) * Real.sin (α 2)) +
             K 0 * K 3 * (Real.cos (α 0) * Real.cos (α 3) + Real.sin (α 0) * Real.sin (α 3)) +
             K 1 * K 2 * (Real.cos (α 1) * Real.cos (α 2) + Real.sin (α 1) * Real.sin (α 2)) +
             K 1 * K 3 * (Real.cos (α 1) * Real.cos (α 3) + Real.sin (α 1) * Real.sin (α 3)) +
             K 2 * K 3 * (Real.cos (α 2) * Real.cos (α 3) + Real.sin (α 2) * Real.sin (α 3))) := by
    simp only [Fin.sum_univ_four]
    ring
  rw [hsq]
  rw [Real.cos_sq_add_sin_sq (α 0), Real.cos_sq_add_sin_sq (α 1),
      Real.cos_sq_add_sin_sq (α 2), Real.cos_sq_add_sin_sq (α 3)]
  rw [cos_sub_eq_one_sub_two_sin_sq (α 0) (α 1),
      cos_sub_eq_one_sub_two_sin_sq (α 0) (α 2),
      cos_sub_eq_one_sub_two_sin_sq (α 0) (α 3),
      cos_sub_eq_one_sub_two_sin_sq (α 1) (α 2),
      cos_sub_eq_one_sub_two_sin_sq (α 1) (α 3),
      cos_sub_eq_one_sub_two_sin_sq (α 2) (α 3)]
  rw [hdiff 0 1, hdiff 0 2, hdiff 0 3, hdiff 1 2, hdiff 1 3, hdiff 2 3]
  simp only [Fin.sum_univ_six, diamondFccPair]
  ring

private lemma diamondWeightedFcc_sum_sq_eq_relaxed (K : Fin 4 → ℝ) (hS : diamondScalarMode K ≠ 0)
    (k : Fin 3 → ℝ) :
    ∑ p : Fin 6,
        K (diamondFccPair p).1 * K (diamondFccPair p).2 *
          (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 2 =
      diamondScalarMode K * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) := by
  rw [diamondRelaxedAcousticMetric_quadForm K hS k]
  set x : Fin 4 → ℝ := fun a => ∑ μ : Fin 3, diamondBondVec a μ * k μ
  have hdiff : ∀ a b : Fin 4,
      ∑ μ : Fin 3, (diamondBondVec a μ - diamondBondVec b μ) * k μ = x a - x b := by
    intro a b
    simp only [x, Fin.sum_univ_three]
    ring
  have hdip : dotProduct (diamondBondDipole K) k = ∑ a : Fin 4, K a * x a := by
    simp only [dotProduct, diamondBondDipole, x, Fin.sum_univ_three, Fin.sum_univ_four]
    ring
  simp only [Fin.sum_univ_six, diamondFccPair, hdiff 0 1, hdiff 0 2, hdiff 0 3, hdiff 1 2,
    hdiff 1 3, hdiff 2 3, hdip, Fin.sum_univ_four]
  unfold diamondScalarMode at hS ⊢
  field_simp [hS]
  ring

private lemma diamondWeightedStructFactorAbs_le_scalar (K : Fin 4 → ℝ) (hK : ∀ a, 0 ≤ K a)
    (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactorAbs K a_lat k ≤ diamondScalarMode K := by
  have hS_nn : 0 ≤ diamondScalarMode K := by
    unfold diamondScalarMode; linarith [hK 0, hK 1, hK 2, hK 3]
  unfold diamondWeightedStructFactorAbs
  rw [Real.sqrt_le_left hS_nn, diamondWeightedStructFactorNormSq_eq_fcc]
  have hsum : 0 ≤ ∑ p : Fin 6,
      K (diamondFccPair p).1 * K (diamondFccPair p).2 *
        Real.sin (a_lat * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 :=
    Finset.sum_nonneg fun p _ => mul_nonneg (mul_nonneg (hK _) (hK _)) (sq_nonneg _)
  linarith

private lemma diamondWeightedStructFactor_rotRe_le_abs (K : Fin 4 → ℝ) (a_lat : ℝ)
    (k : Fin 3 → ℝ) (ϕ : ℝ) :
    ∑ a : Fin 4, K a * Real.cos (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) ≤
      diamondWeightedStructFactorAbs K a_lat k := by
  set R : ℝ := diamondWeightedStructFactorRe K a_lat k
  set J : ℝ := diamondWeightedStructFactorIm K a_lat k
  have hrot :
      ∑ a : Fin 4, K a * Real.cos (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) =
        Real.cos ϕ * R - Real.sin ϕ * J := by
    unfold R J diamondWeightedStructFactorRe diamondWeightedStructFactorIm
    simp only [Fin.sum_univ_four, Real.cos_add]
    ring
  rw [hrot]
  have hpyth : (Real.cos ϕ * R - Real.sin ϕ * J) ^ 2 + (Real.sin ϕ * R + Real.cos ϕ * J) ^ 2 =
      R ^ 2 + J ^ 2 := by
    have hsc := Real.sin_sq_add_cos_sq ϕ
    calc (Real.cos ϕ * R - Real.sin ϕ * J) ^ 2 + (Real.sin ϕ * R + Real.cos ϕ * J) ^ 2
        = (Real.sin ϕ ^ 2 + Real.cos ϕ ^ 2) * (R ^ 2 + J ^ 2) := by ring
      _ = R ^ 2 + J ^ 2 := by rw [hsc, one_mul]
  unfold diamondWeightedStructFactorAbs diamondWeightedStructFactorNormSq
  calc Real.cos ϕ * R - Real.sin ϕ * J
      ≤ |Real.cos ϕ * R - Real.sin ϕ * J| := le_abs_self _
    _ = Real.sqrt ((Real.cos ϕ * R - Real.sin ϕ * J) ^ 2) := (Real.sqrt_sq_eq_abs _).symm
    _ ≤ Real.sqrt (R ^ 2 + J ^ 2) :=
          Real.sqrt_le_sqrt (by linarith [sq_nonneg (Real.sin ϕ * R + Real.cos ϕ * J)])

private lemma diamondWeightedStructFactor_mul_star (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactor K a_lat k * star (diamondWeightedStructFactor K a_lat k) =
      ((diamondWeightedStructFactorAbs K a_lat k : ℂ) ^ 2) := by
  have hnn : 0 ≤ diamondWeightedStructFactorNormSq K a_lat k := by
    unfold diamondWeightedStructFactorNormSq; positivity
  have hsq : (diamondWeightedStructFactorAbs K a_lat k) ^ 2 = diamondWeightedStructFactorNormSq K a_lat k :=
    Real.sq_sqrt hnn
  apply Complex.ext
  · simp only [diamondWeightedStructFactor, Complex.mul_re, Complex.star_def, Complex.conj_re,
      Complex.conj_im, ← Complex.ofReal_pow, Complex.ofReal_re, hsq, diamondWeightedStructFactorNormSq]
    ring
  · simp only [diamondWeightedStructFactor, Complex.mul_im, Complex.star_def, Complex.conj_re,
      Complex.conj_im, ← Complex.ofReal_pow, Complex.ofReal_im]
    ring

private lemma diamondWeighted_const_eq (I₀ K₀ a_lat : ℝ) (hK₀ : 0 ≤ K₀) (k : Fin 3 → ℝ) :
    diamondWeightedStructFactor (fun _ => K₀) a_lat k = (K₀ : ℂ) * diamondStructFactor a_lat k ∧
    diamondWeightedStructFactorAbs (fun _ => K₀) a_lat k = K₀ * diamondStructFactorAbs a_lat k ∧
    diamondWeightedBlochMatrix I₀ (fun _ => K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k ∧
    diamondWeightedAcousticOmegaSq I₀ (fun _ => K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
    diamondWeightedOpticalOmegaSq I₀ (fun _ => K₀) a_lat k = diamondOpticalOmegaSq I₀ K₀ a_lat k := by
  have hre : diamondWeightedStructFactorRe (fun _ => K₀) a_lat k = K₀ * diamondStructFactorRe a_lat k := by
    unfold diamondWeightedStructFactorRe diamondStructFactorRe
    rw [← Finset.mul_sum]
  have him : diamondWeightedStructFactorIm (fun _ => K₀) a_lat k = K₀ * diamondStructFactorIm a_lat k := by
    unfold diamondWeightedStructFactorIm diamondStructFactorIm
    rw [← Finset.mul_sum]
  have hf : diamondWeightedStructFactor (fun _ => K₀) a_lat k = (K₀ : ℂ) * diamondStructFactor a_lat k := by
    apply Complex.ext
    · simp [diamondWeightedStructFactor, diamondStructFactor, hre]
    · simp [diamondWeightedStructFactor, diamondStructFactor, him]
  have habs : diamondWeightedStructFactorAbs (fun _ => K₀) a_lat k = K₀ * diamondStructFactorAbs a_lat k := by
    unfold diamondWeightedStructFactorAbs diamondWeightedStructFactorNormSq
      diamondStructFactorAbs diamondStructFactorNormSq
    rw [hre, him, show (K₀ * diamondStructFactorRe a_lat k) ^ 2 + (K₀ * diamondStructFactorIm a_lat k) ^ 2 =
      K₀ ^ 2 * ((diamondStructFactorRe a_lat k) ^ 2 + (diamondStructFactorIm a_lat k) ^ 2) by ring]
    rw [Real.sqrt_mul (sq_nonneg K₀), Real.sqrt_sq hK₀]
  have hS : diamondScalarMode (fun _ => K₀) = 4 * K₀ := by unfold diamondScalarMode; ring
  have hmat : diamondWeightedBlochMatrix I₀ (fun _ => K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k := by
    ext i j
    have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
    have hj : j = 0 ∨ j = 1 := match j with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
    rcases hi with rfl | rfl <;> rcases hj with rfl | rfl
    · simp [diamondWeightedBlochMatrix, diamondBlochMatrix, hS]
    · simp only [diamondWeightedBlochMatrix, diamondBlochMatrix, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, hf, Complex.ofReal_div, Complex.ofReal_one]
      ring
    · simp only [diamondWeightedBlochMatrix, diamondBlochMatrix, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, hf, star_mul, Complex.star_def,
        Complex.conj_ofReal, Complex.ofReal_div, Complex.ofReal_one]
      ring
    · simp [diamondWeightedBlochMatrix, diamondBlochMatrix, hS]
  have hac : diamondWeightedAcousticOmegaSq I₀ (fun _ => K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k := by
    unfold diamondWeightedAcousticOmegaSq diamondAcousticOmegaSq
    rw [hS, habs]; ring
  have hop : diamondWeightedOpticalOmegaSq I₀ (fun _ => K₀) a_lat k = diamondOpticalOmegaSq I₀ K₀ a_lat k := by
    unfold diamondWeightedOpticalOmegaSq diamondOpticalOmegaSq
    rw [hS, habs]; ring
  exact ⟨hf, habs, hmat, hac, hop⟩

private lemma diamondWeightedAcousticOmegaSq_bounds (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ)
    (hI : 0 < I₀) (hK : ∀ a, 0 ≤ K a) (hS : 0 < diamondScalarMode K) (k : Fin 3 → ℝ) :
    0 ≤ diamondWeightedAcousticOmegaSq I₀ K a_lat k ∧
    diamondWeightedAcousticOmegaSq I₀ K a_lat k ≤
      (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) ∧
    (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
        (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
          ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
            (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
      diamondWeightedAcousticOmegaSq I₀ K a_lat k := by
  have habs_le := diamondWeightedStructFactorAbs_le_scalar K hK a_lat k
  have hnn : 0 ≤ diamondWeightedAcousticOmegaSq I₀ K a_lat k := by
    unfold diamondWeightedAcousticOmegaSq
    exact div_nonneg (by linarith) hI.le
  -- Upper bound via optimal sublattice phase rotation ϕ* = -a_lat * (w(K) · k) / S(K)
  have hhi : diamondWeightedAcousticOmegaSq I₀ K a_lat k ≤
      (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) := by
    set ϕ : ℝ := -(a_lat * (dotProduct (diamondBondDipole K) k / diamondScalarMode K))
    have hrot := diamondWeightedStructFactor_rotRe_le_abs K a_lat k ϕ
    have hcos_sum :
        diamondScalarMode K -
            (a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) ≤
          ∑ a : Fin 4, K a * Real.cos (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) := by
      rw [diamondRelaxedAcousticMetric_quadForm K hS.ne' k]
      have hterm :
          ∑ a : Fin 4, K a * (1 - (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) ^ 2 / 2) ≤
            ∑ a : Fin 4, K a * Real.cos (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) :=
        Finset.sum_le_sum fun a _ =>
          mul_le_mul_of_nonneg_left Real.one_sub_sq_div_two_le_cos (hK a)
      have hlhs :
          ∑ a : Fin 4, K a * (1 - (a_lat * (∑ μ : Fin 3, diamondBondVec a μ * k μ) + ϕ) ^ 2 / 2) =
            diamondScalarMode K -
              (a_lat ^ 2 / 2) * ∑ a : Fin 4,
                K a * (∑ μ : Fin 3, diamondBondVec a μ * k μ -
                  dotProduct (diamondBondDipole K) k / diamondScalarMode K) ^ 2 := by
        simp only [ϕ, diamondScalarMode, Fin.sum_univ_four]
        ring
      linarith
    have hSsub : diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k ≤
        (a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) := by
      linarith
    unfold diamondWeightedAcousticOmegaSq
    have hdiv := div_le_div_of_nonneg_right hSsub hI.le
    calc (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) / I₀
        ≤ ((a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k)) / I₀ := hdiv
      _ = (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) := by
            field_simp [hI.ne']
  -- Lower bound: S - |f_K| ≥ (S² - |f_K|²) / (2 S) ≥ (a_lat² / 2) kᵀ G^relax k - (a_lat⁴ / (24 S)) ∑_p K_a K_b ((δ_a-δ_b)·k)⁴
  have hlo :
      (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
          (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
            ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
        diamondWeightedAcousticOmegaSq I₀ K a_lat k := by
    have hsq_abs : (diamondWeightedStructFactorAbs K a_lat k) ^ 2 =
        diamondWeightedStructFactorNormSq K a_lat k :=
      Real.sq_sqrt (by unfold diamondWeightedStructFactorNormSq; positivity)
    have hdiff2S :
        (diamondScalarMode K ^ 2 - diamondWeightedStructFactorNormSq K a_lat k) / (2 * diamondScalarMode K) ≤
          diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k := by
      have hfac :
          (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) *
            (diamondScalarMode K + diamondWeightedStructFactorAbs K a_lat k) =
          diamondScalarMode K ^ 2 - diamondWeightedStructFactorNormSq K a_lat k := by
        rw [← hsq_abs]; ring
      have hge :
          (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) *
            (diamondScalarMode K + diamondWeightedStructFactorAbs K a_lat k) ≤
          (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) * (2 * diamondScalarMode K) :=
        mul_le_mul_of_nonneg_left (by linarith) (by linarith)
      rw [hfac] at hge
      exact (div_le_iff₀ (by linarith : 0 < 2 * diamondScalarMode K)).mpr hge
    rw [diamondWeightedStructFactorNormSq_eq_fcc] at hdiff2S
    have hsin_lb :
        ∑ p : Fin 6,
            K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              ((a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 -
              (a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 4 / 3) ≤
          ∑ p : Fin 6,
            K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              Real.sin (a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 :=
      Finset.sum_le_sum fun p _ =>
        mul_le_mul_of_nonneg_left (sin_sq_ge_sq_sub_fourth _) (mul_nonneg (hK _) (hK _))
    have hpoly_eq :
        (2 / diamondScalarMode K) *
          ∑ p : Fin 6,
            K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              ((a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 -
              (a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 4 / 3) =
          (a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
            (a_lat ^ 4 / (24 * diamondScalarMode K)) *
              ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 := by
      have hsplit :
          ∑ p : Fin 6,
            K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              ((a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 -
              (a_lat * (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 4 / 3) =
          (a_lat ^ 2 / 4) *
            ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 2 -
          (a_lat ^ 4 / 48) *
            ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 := by
        rw [Finset.mul_sum, Finset.mul_sum, ← Finset.sum_sub_distrib]
        refine Finset.sum_congr rfl fun p _ => by ring
      rw [hsplit, diamondWeightedFcc_sum_sq_eq_relaxed K hS.ne' k]
      field_simp [hS.ne']
      ring
    have hcoeff_2S :
        (diamondScalarMode K ^ 2 -
            (diamondScalarMode K ^ 2 -
              4 * ∑ p : Fin 6,
                K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                  Real.sin (a_lat * (∑ μ : Fin 3,
                    (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2)) /
            (2 * diamondScalarMode K) =
          (2 / diamondScalarMode K) *
            ∑ p : Fin 6,
              K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                Real.sin (a_lat * (∑ μ : Fin 3,
                  (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 := by
      field_simp [hS.ne']
      ring
    have hmul_lb := mul_le_mul_of_nonneg_left hsin_lb (by positivity : (0 : ℝ) ≤ 2 / diamondScalarMode K)
    rw [hpoly_eq] at hmul_lb
    rw [hcoeff_2S] at hdiff2S
    have hSge :
        (a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
          (a_lat ^ 4 / (24 * diamondScalarMode K)) *
            ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
          diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k :=
      le_trans hmul_lb hdiff2S
    unfold diamondWeightedAcousticOmegaSq
    have hdiv := div_le_div_of_nonneg_right hSge hI.le
    calc (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
            (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
              ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4
        = ((a_lat ^ 2 / 2) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
            (a_lat ^ 4 / (24 * diamondScalarMode K)) *
              ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4) / I₀ := by
            field_simp [hI.ne', hS.ne']
      _ ≤ (diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) / I₀ := hdiv
  exact ⟨hnn, hhi, hlo⟩

private lemma diamondWeightedAcousticOmegaSq_tendsto_relaxed (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ)
    (hI : 0 < I₀) (hK : ∀ a, 0 ≤ K a) (hS : 0 < diamondScalarMode K) (v : Fin 3 → ℝ) :
    Tendsto
      (fun t : ℝ => diamondWeightedAcousticOmegaSq I₀ K a_lat (fun μ => t * v μ) / t ^ 2)
      (𝓝[≠] (0 : ℝ))
      (𝓝 ((a_lat ^ 2 / (2 * I₀)) * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v))) := by
  set L : ℝ := (a_lat ^ 2 / (2 * I₀)) * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v)
  set C : ℝ :=
    (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
      ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
        (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * v μ) ^ 4
  have hlo_ev : ∀ᶠ t : ℝ in 𝓝[≠] (0 : ℝ),
      L - C * t ^ 2 ≤ diamondWeightedAcousticOmegaSq I₀ K a_lat (fun μ => t * v μ) / t ^ 2 := by
    filter_upwards [self_mem_nhdsWithin] with t ht
    have htne : t ≠ 0 := ht
    have ht2_pos : 0 < t ^ 2 := sq_pos_of_ne_zero htne
    have hbd := (diamondWeightedAcousticOmegaSq_bounds I₀ K a_lat hI hK hS (fun μ => t * v μ)).2.2
    have hq : dotProduct (fun μ => t * v μ) (diamondRelaxedAcousticMetric K *ᵥ fun μ => t * v μ) =
        t ^ 2 * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) := by
      simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_three]
      ring
    have h4 :
        ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
          (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * (t * v μ)) ^ 4 =
        t ^ 4 * ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
          (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * v μ) ^ 4 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun p _ => ?_
      simp only [Fin.sum_univ_three]
      ring
    rw [hq, h4] at hbd
    have hdiv := div_le_div_of_nonneg_right hbd ht2_pos.le
    have hlhs :
        ((a_lat ^ 2 / (2 * I₀)) * (t ^ 2 * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v)) -
          (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
            (t ^ 4 * ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * v μ) ^ 4)) / t ^ 2 =
        L - C * t ^ 2 := by
      dsimp only [L, C]
      field_simp [htne]
    linarith
  have hhi_ev : ∀ᶠ t : ℝ in 𝓝[≠] (0 : ℝ),
      diamondWeightedAcousticOmegaSq I₀ K a_lat (fun μ => t * v μ) / t ^ 2 ≤ L := by
    filter_upwards [self_mem_nhdsWithin] with t ht
    have htne : t ≠ 0 := ht
    have ht2_pos : 0 < t ^ 2 := sq_pos_of_ne_zero htne
    have hbd := (diamondWeightedAcousticOmegaSq_bounds I₀ K a_lat hI hK hS (fun μ => t * v μ)).2.1
    have hq : dotProduct (fun μ => t * v μ) (diamondRelaxedAcousticMetric K *ᵥ fun μ => t * v μ) =
        t ^ 2 * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v) := by
      simp only [dotProduct, Matrix.mulVec, Fin.sum_univ_three]
      ring
    rw [hq] at hbd
    have hdiv := div_le_div_of_nonneg_right hbd ht2_pos.le
    have hrhs : ((a_lat ^ 2 / (2 * I₀)) * (t ^ 2 * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v))) / t ^ 2 = L := by
      dsimp only [L]
      field_simp [htne]
    linarith
  have hlo_lim : Tendsto (fun t : ℝ => L - C * t ^ 2) (𝓝[≠] (0 : ℝ)) (𝓝 L) := by
    have hcont : Continuous (fun t : ℝ => L - C * t ^ 2) := by fun_prop
    have hlim : Tendsto (fun t : ℝ => L - C * t ^ 2) (𝓝[≠] (0 : ℝ)) (𝓝 (L - C * (0 : ℝ) ^ 2)) :=
      (hcont.continuousAt (x := (0 : ℝ))).tendsto.mono_left nhdsWithin_le_nhds
    simpa using hlim
  exact tendsto_of_tendsto_of_tendsto_of_le_of_le' hlo_lim tendsto_const_nhds hlo_ev hhi_ev

private lemma diamondStructFactorNormSq_eq_fcc (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondStructFactorNormSq a_lat k =
      16 - 4 * ∑ p : Fin 6,
        Real.sin (a_lat * (∑ μ : Fin 3,
          (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 := by
  have h := diamondWeightedStructFactorNormSq_eq_fcc (fun _ => (1 : ℝ)) a_lat k
  have hlhs : diamondWeightedStructFactorNormSq (fun _ => (1 : ℝ)) a_lat k = diamondStructFactorNormSq a_lat k := by
    unfold diamondWeightedStructFactorNormSq diamondWeightedStructFactorRe diamondWeightedStructFactorIm
      diamondStructFactorNormSq diamondStructFactorRe diamondStructFactorIm
    simp
  rw [hlhs] at h
  simpa [diamondScalarMode, show (1 + 1 + 1 + 1 : ℝ) ^ 2 = 16 by norm_num] using h

private lemma diamondFcc_sum_sq (k : Fin 3 → ℝ) :
    ∑ p : Fin 6,
        (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 2 =
      16 * ∑ μ : Fin 3, (k μ) ^ 2 := by
  simp only [Fin.sum_univ_six, Fin.sum_univ_three, diamondFccPair, diamondBondVec, Foundation.Rung2.δ,
    Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
    Matrix.tail_cons, Int.cast_one, Int.cast_neg]
  ring

private lemma diamondStructFactorAbs_le_four (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondStructFactorAbs a_lat k ≤ 4 := by
  unfold diamondStructFactorAbs
  rw [Real.sqrt_le_left (by norm_num : (0 : ℝ) ≤ 4), diamondStructFactorNormSq_eq_fcc]
  have hsum : 0 ≤ ∑ p : Fin 6,
      Real.sin (a_lat * (∑ μ : Fin 3,
        (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 :=
    Finset.sum_nonneg fun p _ => sq_nonneg _
  linarith

private lemma diamondStructFactorRe_le_abs (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondStructFactorRe a_lat k ≤ diamondStructFactorAbs a_lat k := by
  unfold diamondStructFactorAbs diamondStructFactorNormSq
  calc diamondStructFactorRe a_lat k
      ≤ |diamondStructFactorRe a_lat k| := le_abs_self _
    _ = Real.sqrt ((diamondStructFactorRe a_lat k) ^ 2) := (Real.sqrt_sq_eq_abs _).symm
    _ ≤ Real.sqrt ((diamondStructFactorRe a_lat k) ^ 2 + (diamondStructFactorIm a_lat k) ^ 2) :=
          Real.sqrt_le_sqrt (by linarith [sq_nonneg (diamondStructFactorIm a_lat k)])

private lemma diamondStructFactor_mul_star (a_lat : ℝ) (k : Fin 3 → ℝ) :
    diamondStructFactor a_lat k * star (diamondStructFactor a_lat k) =
      ((diamondStructFactorAbs a_lat k : ℂ) ^ 2) := by
  have hnn : 0 ≤ diamondStructFactorNormSq a_lat k := by
    unfold diamondStructFactorNormSq; positivity
  have hsq : (diamondStructFactorAbs a_lat k) ^ 2 = diamondStructFactorNormSq a_lat k :=
    Real.sq_sqrt hnn
  apply Complex.ext
  · simp only [diamondStructFactor, Complex.mul_re, Complex.star_def, Complex.conj_re,
      Complex.conj_im, ← Complex.ofReal_pow, Complex.ofReal_re, hsq, diamondStructFactorNormSq]
    ring
  · simp only [diamondStructFactor, Complex.mul_im, Complex.star_def, Complex.conj_re,
      Complex.conj_im, ← Complex.ofReal_pow, Complex.ofReal_im]
    ring

private lemma diamondAcousticOmegaSq_axis100 (I₀ K₀ a_lat q : ℝ) (hcos : 0 ≤ Real.cos (a_lat * q)) :
    diamondAcousticOmegaSq I₀ K₀ a_lat ![q, 0, 0] = (4 * K₀ / I₀) * (1 - Real.cos (a_lat * q)) := by
  have hre : diamondStructFactorRe a_lat ![q, 0, 0] = 4 * Real.cos (a_lat * q) := by
    unfold diamondStructFactorRe
    simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg, one_mul, neg_mul, mul_zero, add_zero,
      mul_neg, Real.cos_neg]
    ring
  have him : diamondStructFactorIm a_lat ![q, 0, 0] = 0 := by
    unfold diamondStructFactorIm
    simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
      Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
      Matrix.tail_cons, Int.cast_one, Int.cast_neg, one_mul, neg_mul, mul_zero, add_zero,
      mul_neg, Real.sin_neg]
    ring
  have habs : diamondStructFactorAbs a_lat ![q, 0, 0] = 4 * Real.cos (a_lat * q) := by
    unfold diamondStructFactorAbs diamondStructFactorNormSq
    rw [hre, him, show (4 * Real.cos (a_lat * q)) ^ 2 + 0 ^ 2 = (4 * Real.cos (a_lat * q)) ^ 2 by ring]
    exact Real.sqrt_sq (by linarith)
  unfold diamondAcousticOmegaSq
  rw [habs]
  ring

/-- **THEOREM 2 (Rung 2, `.mathematics` — `LT-39`):**
Non-Uniform & Uniform 2-Sublattice Bipartite 3D Diamond Bloch Dispersion (`IsHermitian`,
Exponential Structure Factor, Nonzero Eigenmodes & Degenerate Scalar Limit), Exact Bridge to
Theorem 1's `G_◇^relax(K)` & Continuum Squeeze Limit, Isotropic Leading Acoustic Phase Speed `c_◇`,
Acoustic-Branch Phase-Velocity Subluminality & Non-Sharp Global Quartic Lower-Bound Envelope,
Leading Null-Cone Equivalence & Flat 3+1D Minkowski Instantiation, and Band-Splitting / Optical
Superluminality / Finite-`k` Cubic Anisotropy / Anisotropic `G_◇^relax` Separation Witnesses. -/
theorem diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation :
    -- (2a) Non-uniform & uniform 2-sublattice diamond structure factor (= ∑ K_a exp(i a_lat δ_a·k)), 6-pair identity, & 2×2 Hermitian Bloch eigenmodes
    ((∀ (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ),
        diamondWeightedStructFactor K a_lat k =
          ∑ a : Fin 4,
            (K a : ℂ) * Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) ∧
        diamondWeightedStructFactorNormSq K a_lat k =
          (diamondScalarMode K) ^ 2 -
            4 * ∑ p : Fin 6,
              K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                Real.sin (a_lat * (∑ μ : Fin 3,
                  (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 ∧
        ((∀ a, 0 ≤ K a) →
          0 ≤ diamondWeightedStructFactorAbs K a_lat k ∧
          diamondWeightedStructFactorAbs K a_lat k ≤ diamondScalarMode K)) ∧
     (∀ (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ) (k : Fin 3 → ℝ),
        let D := diamondWeightedBlochMatrix I₀ K a_lat k
        let v_ac : Fin 2 → ℂ := ![(diamondWeightedStructFactorAbs K a_lat k : ℂ), star (diamondWeightedStructFactor K a_lat k)]
        let v_op : Fin 2 → ℂ := ![(diamondWeightedStructFactorAbs K a_lat k : ℂ), -star (diamondWeightedStructFactor K a_lat k)]
        D.IsHermitian ∧
        Matrix.trace D = ((diamondWeightedAcousticOmegaSq I₀ K a_lat k + diamondWeightedOpticalOmegaSq I₀ K a_lat k : ℝ) : ℂ) ∧
        Matrix.det D = ((diamondWeightedAcousticOmegaSq I₀ K a_lat k * diamondWeightedOpticalOmegaSq I₀ K a_lat k : ℝ) : ℂ) ∧
        D *ᵥ v_ac = ((diamondWeightedAcousticOmegaSq I₀ K a_lat k : ℝ) : ℂ) • v_ac ∧
        D *ᵥ v_op = ((diamondWeightedOpticalOmegaSq I₀ K a_lat k : ℝ) : ℂ) • v_op ∧
        (diamondWeightedStructFactor K a_lat k ≠ 0 → v_ac ≠ 0 ∧ v_op ≠ 0)) ∧
     (∀ (a_lat : ℝ) (k : Fin 3 → ℝ),
        diamondStructFactor a_lat k =
          ∑ a : Fin 4, Complex.exp (Complex.I * ((a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ : ℝ) : ℂ)) ∧
        diamondStructFactorNormSq a_lat k =
          16 - 4 * ∑ p : Fin 6,
            Real.sin (a_lat * (∑ μ : Fin 3,
              (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) / 2) ^ 2 ∧
        0 ≤ diamondStructFactorAbs a_lat k ∧
        diamondStructFactorAbs a_lat k ≤ 4) ∧
     (∀ (I₀ K₀ a_lat : ℝ), 0 < I₀ → 0 < K₀ →
        diamondStructFactorAbs a_lat 0 = 4 ∧
        diamondAcousticOmegaSq I₀ K₀ a_lat 0 = 0 ∧
        diamondOpticalOmegaSq I₀ K₀ a_lat 0 = 8 * K₀ / I₀ ∧
        0 < diamondOpticalOmegaSq I₀ K₀ a_lat 0) ∧
     (∀ (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ),
        let D := diamondBlochMatrix I₀ K₀ a_lat k
        let v_ac : Fin 2 → ℂ := ![(diamondStructFactorAbs a_lat k : ℂ), star (diamondStructFactor a_lat k)]
        let v_op : Fin 2 → ℂ := ![(diamondStructFactorAbs a_lat k : ℂ), -star (diamondStructFactor a_lat k)]
        D.IsHermitian ∧
        Matrix.trace D = ((diamondAcousticOmegaSq I₀ K₀ a_lat k + diamondOpticalOmegaSq I₀ K₀ a_lat k : ℝ) : ℂ) ∧
        Matrix.det D = ((diamondAcousticOmegaSq I₀ K₀ a_lat k * diamondOpticalOmegaSq I₀ K₀ a_lat k : ℝ) : ℂ) ∧
        D *ᵥ v_ac = ((diamondAcousticOmegaSq I₀ K₀ a_lat k : ℝ) : ℂ) • v_ac ∧
        D *ᵥ v_op = ((diamondOpticalOmegaSq I₀ K₀ a_lat k : ℝ) : ℂ) • v_op ∧
        (diamondStructFactor a_lat k ≠ 0 → v_ac ≠ 0 ∧ v_op ≠ 0) ∧
        (diamondStructFactor a_lat k = 0 →
          D = ((4 * K₀ / I₀ : ℝ) : ℂ) • (1 : Matrix (Fin 2) (Fin 2) ℂ)))) ∧
    -- (2b) Exact non-uniform bridge to Theorem 1's G_◇^relax(K), continuum squeeze limit, uniform acoustic phase speed c_◇, exact [100] formula, & non-sharp global quartic lower-bound envelope
    ((∀ (I₀ : ℝ) (K : Fin 4 → ℝ) (a_lat : ℝ),
        0 < I₀ → (∀ a, 0 ≤ K a) → 0 < diamondScalarMode K →
        (∀ k : Fin 3 → ℝ,
          ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
            (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 2 =
            diamondScalarMode K * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) ∧
          0 ≤ diamondWeightedAcousticOmegaSq I₀ K a_lat k ∧
          diamondWeightedAcousticOmegaSq I₀ K a_lat k ≤
            (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) ∧
          (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric K *ᵥ k) -
              (a_lat ^ 4 / (24 * I₀ * diamondScalarMode K)) *
                ∑ p : Fin 6, K (diamondFccPair p).1 * K (diamondFccPair p).2 *
                  (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
            diamondWeightedAcousticOmegaSq I₀ K a_lat k) ∧
        (∀ v : Fin 3 → ℝ,
          Tendsto
            (fun t : ℝ => diamondWeightedAcousticOmegaSq I₀ K a_lat (fun μ => t * v μ) / t ^ 2)
            (𝓝[≠] (0 : ℝ))
            (𝓝 ((a_lat ^ 2 / (2 * I₀)) * dotProduct v (diamondRelaxedAcousticMetric K *ᵥ v))))) ∧
     (∀ (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ), 0 < I₀ → 0 < K₀ → 0 < a_lat →
        let c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
        0 < c ∧
        c ^ 2 = 2 * K₀ * a_lat ^ 2 / I₀ ∧
        diamondWeightedBlochMatrix I₀ (fun _ => K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k ∧
        diamondWeightedAcousticOmegaSq I₀ (fun _ => K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
        (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric (fun _ => K₀) *ᵥ k) =
          c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 ∧
        0 ≤ diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
        diamondAcousticOmegaSq I₀ K₀ a_lat k ≤ c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 ∧
        ((∃ μ : Fin 3, k μ ≠ 0) →
          diamondAcousticOmegaSq I₀ K₀ a_lat k < c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2) ∧
        c ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) -
            (K₀ * a_lat ^ 4 / (96 * I₀)) *
              ∑ p : Fin 6, (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
          diamondAcousticOmegaSq I₀ K₀ a_lat k) ∧
     (∀ (I₀ K₀ a_lat : ℝ) (v : Fin 3 → ℝ), 0 < I₀ → 0 < K₀ → 0 < a_lat → (∃ μ : Fin 3, v μ ≠ 0) →
        Tendsto
          (fun t : ℝ => diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * v μ) / (t ^ 2 * ∑ μ : Fin 3, (v μ) ^ 2))
          (𝓝[≠] (0 : ℝ))
          (𝓝 ((diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2))) ∧
     (∀ (I₀ K₀ a_lat q : ℝ), 0 ≤ Real.cos (a_lat * q) →
        diamondAcousticOmegaSq I₀ K₀ a_lat ![q, 0, 0] = (4 * K₀ / I₀) * (1 - Real.cos (a_lat * q)))) ∧
    -- (2c) Leading acoustic null-cone equivalence for η(c_◇)⁻¹ & instantiation of Module 28 flat 3+1D Minkowski metric (d = 2) at c = c_◇
    (∀ (I₀ K₀ a_lat : ℝ), 0 < I₀ → 0 < K₀ → 0 < a_lat →
      let c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
      (∀ (ω : ℝ) (k : Fin 3 → ℝ),
        ω ^ 2 = c ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) ↔
          dotProduct ![ω, k 0, k 1, k 2] (minkowskiInvMetric c 2 *ᵥ ![ω, k 0, k 1, k 2]) = 0) ∧
      minkowskiMetric c 2 0 0 = -(2 * K₀ * a_lat ^ 2 / I₀) ∧
      minkowskiMetric c 2 0 0 < 0 ∧
      (∀ i : Fin 4, i ≠ 0 → minkowskiMetric c 2 i i = 1) ∧
      minkowskiMetric c 2 * minkowskiInvMetric c 2 = 1 ∧
      (∀ v : ℝ, |v| < c →
        (lorentzBoost c v 2)ᵀ * minkowskiMetric c 2 * lorentzBoost c v 2 = minkowskiMetric c 2 ∧
        ∀ x : Fin 4 → ℝ, minkowskiInterval c (lorentzBoost c v 2 *ᵥ x) = minkowskiInterval c x)) ∧
    -- (2d) Concrete witnesses: (i) band splitting & optical superluminality, (ii) equal-norm finite-k cubic anisotropy (k_X vs k_221), (iii) non-uniform G_◇^relax vs G_◇^aff continuum separation at K_E = (2,2,1,1)
    (diamondAcousticPhaseSpeed 2 1 1 = 1 ∧
     (let k_split : Fin 3 → ℝ := ![Real.pi / 3, 0, 0]
      diamondStructFactorAbs 1 k_split = 2 ∧
      (![(diamondStructFactorAbs 1 k_split : ℂ), star (diamondStructFactor 1 k_split)] : Fin 2 → ℂ) ≠ 0 ∧
      diamondAcousticOmegaSq 2 1 1 k_split = 1 ∧
      diamondOpticalOmegaSq 2 1 1 k_split = 3 ∧
      diamondAcousticOmegaSq 2 1 1 k_split < (diamondAcousticPhaseSpeed 2 1 1) ^ 2 * ∑ μ : Fin 3, (k_split μ) ^ 2 ∧
      (diamondAcousticPhaseSpeed 2 1 1) ^ 2 * ∑ μ : Fin 3, (k_split μ) ^ 2 < diamondOpticalOmegaSq 2 1 1 k_split) ∧
     (let k_X : Fin 3 → ℝ := ![Real.pi / 2, 0, 0]
      let k_221 : Fin 3 → ℝ := ![Real.pi / 3, Real.pi / 3, Real.pi / 6]
      diamondStructFactorRe 1 k_X = 0 ∧
      diamondStructFactorIm 1 k_X = 0 ∧
      diamondStructFactorAbs 1 k_X = 0 ∧
      diamondAcousticOmegaSq 2 1 1 k_X = 2 ∧
      diamondOpticalOmegaSq 2 1 1 k_X = 2 ∧
      diamondAcousticOmegaSq 2 1 1 k_X < (diamondAcousticPhaseSpeed 2 1 1) ^ 2 * ∑ μ : Fin 3, (k_X μ) ^ 2 ∧
      (∑ μ : Fin 3, (k_221 μ) ^ 2 = ∑ μ : Fin 3, (k_X μ) ^ 2) ∧
      diamondStructFactorNormSq 1 k_221 = 3 ∧
      diamondAcousticOmegaSq 2 1 1 k_221 = 2 - Real.sqrt 3 / 2 ∧
      diamondAcousticOmegaSq 2 1 1 k_221 < diamondAcousticOmegaSq 2 1 1 k_X) ∧
     (let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
      let e₀ : Fin 3 → ℝ := ![1, 0, 0]
      let e₁ : Fin 3 → ℝ := ![0, 1, 0]
      ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₀ (diamondRelaxedAcousticMetric K_E *ᵥ e₀) = 4 / 3 ∧
      ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₀ (diamondAffineTensor K_E *ᵥ e₀) = 3 / 2 ∧
      ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₁ (diamondRelaxedAcousticMetric K_E *ᵥ e₁) = 3 / 2 ∧
      Tendsto (fun t : ℝ => diamondWeightedAcousticOmegaSq 2 K_E 1 (fun μ => t * e₀ μ) / t ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (4 / 3 : ℝ)) ∧
      Tendsto (fun t : ℝ => diamondWeightedAcousticOmegaSq 2 K_E 1 (fun μ => t * e₁ μ) / t ^ 2)
        (𝓝[≠] (0 : ℝ)) (𝓝 (3 / 2 : ℝ)))) := by
  have h2b_unif : ∀ (I₀ K₀ a_lat : ℝ) (k : Fin 3 → ℝ), 0 < I₀ → 0 < K₀ → 0 < a_lat →
      let c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
      0 < c ∧
      c ^ 2 = 2 * K₀ * a_lat ^ 2 / I₀ ∧
      diamondWeightedBlochMatrix I₀ (fun _ => K₀) a_lat k = diamondBlochMatrix I₀ K₀ a_lat k ∧
      diamondWeightedAcousticOmegaSq I₀ (fun _ => K₀) a_lat k = diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
      (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric (fun _ => K₀) *ᵥ k) =
        c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 ∧
      0 ≤ diamondAcousticOmegaSq I₀ K₀ a_lat k ∧
      diamondAcousticOmegaSq I₀ K₀ a_lat k ≤ c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 ∧
      ((∃ μ : Fin 3, k μ ≠ 0) →
        diamondAcousticOmegaSq I₀ K₀ a_lat k < c ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2) ∧
      c ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) -
          (K₀ * a_lat ^ 4 / (96 * I₀)) *
            ∑ p : Fin 6, (∑ μ : Fin 3,
              (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
        diamondAcousticOmegaSq I₀ K₀ a_lat k := by
    intro I₀ K₀ a_lat k hI hK ha
    dsimp only
    have hc_pos : 0 < diamondAcousticPhaseSpeed I₀ K₀ a_lat := by
      unfold diamondAcousticPhaseSpeed
      exact mul_pos ha (Real.sqrt_pos.mpr (by positivity))
    have hc_sq : (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 = 2 * K₀ * a_lat ^ 2 / I₀ := by
      unfold diamondAcousticPhaseSpeed
      rw [mul_pow, Real.sq_sqrt (by positivity : (0 : ℝ) ≤ 2 * K₀ / I₀)]
      field_simp [hI.ne']
    have hconst := diamondWeighted_const_eq I₀ K₀ a_lat hK.le k
    have hS_pos : 0 < diamondScalarMode (fun _ => K₀) := by unfold diamondScalarMode; linarith
    have hG_unif : diamondRelaxedAcousticMetric (fun _ => K₀) = (4 * K₀) • (1 : Matrix (Fin 3) (Fin 3) ℝ) :=
      (diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split.2.1.2.1 K₀ hK.ne').2.2
    have hmetric_eq :
        (a_lat ^ 2 / (2 * I₀)) * dotProduct k (diamondRelaxedAcousticMetric (fun _ => K₀) *ᵥ k) =
          (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 := by
      rw [hG_unif, hc_sq]
      simp only [dotProduct, Matrix.mulVec, Matrix.smul_apply, Matrix.one_apply, smul_eq_mul,
        Fin.sum_univ_three, ↓reduceIte, Fin.reduceEq, mul_one, mul_zero]
      field_simp [hI.ne']
      ring
    have hcoeff_pos : 0 < K₀ / I₀ := div_pos hK hI
    have habs_le := diamondStructFactorAbs_le_four a_lat k
    have hnn : 0 ≤ diamondAcousticOmegaSq I₀ K₀ a_lat k := by
      unfold diamondAcousticOmegaSq
      exact mul_nonneg hcoeff_pos.le (by linarith)
    have hbd := diamondWeightedAcousticOmegaSq_bounds I₀ (fun _ => K₀) a_lat hI (fun _ => hK.le) hS_pos k
    have hle : diamondAcousticOmegaSq I₀ K₀ a_lat k ≤
        (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 := by
      rw [← hconst.2.2.2.1, ← hmetric_eq]
      exact hbd.2.1
    -- Strict acoustic phase-velocity subluminality for k ≠ 0
    have hstrict : (∃ μ : Fin 3, k μ ≠ 0) →
        diamondAcousticOmegaSq I₀ K₀ a_lat k <
          (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 := by
      rintro ⟨μ₀, hμ₀⟩
      have hre_le := diamondStructFactorRe_le_abs a_lat k
      have hsum_quad :
          ∑ a : Fin 4, (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 / 2 =
            2 * a_lat ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 := by
        have h1 : ∑ a : Fin 4, (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 / 2 =
            (a_lat ^ 2 / 2) * ∑ a : Fin 4, (∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 := by
          rw [Finset.mul_sum]
          refine Finset.sum_congr rfl fun a _ => by ring
        rw [h1, diamondBond_isotropic_sum k]
        ring
      have hksq_pos : 0 < ∑ μ : Fin 3, (k μ) ^ 2 :=
        Finset.sum_pos' (fun μ _ => sq_nonneg _) ⟨μ₀, Finset.mem_univ μ₀, sq_pos_of_ne_zero hμ₀⟩
      have hdot_exists : ∃ a₀ : Fin 4, ∑ μ : Fin 3, diamondBondVec a₀ μ * k μ ≠ 0 := by
        by_contra hno
        have hall0 : ∀ a : Fin 4, ∑ μ : Fin 3, diamondBondVec a μ * k μ = 0 := fun a =>
          by_contra fun hne => hno ⟨a, hne⟩
        have hsum0 : ∑ a : Fin 4, (∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 = 0 :=
          Finset.sum_eq_zero fun a _ => by rw [hall0 a]; norm_num
        rw [diamondBond_isotropic_sum k] at hsum0
        linarith
      rcases hdot_exists with ⟨a₀, ha₀⟩
      have harg_ne : a_lat * ∑ μ : Fin 3, diamondBondVec a₀ μ * k μ ≠ 0 := mul_ne_zero ha.ne' ha₀
      have hcos_lt :
          4 - ∑ a : Fin 4, (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 / 2 <
            diamondStructFactorRe a_lat k := by
        unfold diamondStructFactorRe
        have hstep :
            ∑ a : Fin 4, (1 - (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ) ^ 2 / 2) <
              ∑ a : Fin 4, Real.cos (a_lat * ∑ μ : Fin 3, diamondBondVec a μ * k μ) :=
          Finset.sum_lt_sum (fun a _ => Real.one_sub_sq_div_two_le_cos)
            ⟨a₀, Finset.mem_univ a₀, Real.one_sub_sq_div_two_lt_cos harg_ne⟩
        rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin] at hstep
        simpa using hstep
      have hfour_sub_lt : 4 - diamondStructFactorAbs a_lat k < 2 * a_lat ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2 := by
        linarith
      unfold diamondAcousticOmegaSq
      rw [hc_sq]
      have h1 := mul_lt_mul_of_pos_left hfour_sub_lt hcoeff_pos
      have hrhs : (K₀ / I₀) * (2 * a_lat ^ 2 * ∑ μ : Fin 3, (k μ) ^ 2) =
          2 * K₀ * a_lat ^ 2 / I₀ * ∑ μ : Fin 3, (k μ) ^ 2 := by field_simp [hI.ne']
      linarith
    have hlo :
        (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) -
            (K₀ * a_lat ^ 4 / (96 * I₀)) *
              ∑ p : Fin 6, (∑ μ : Fin 3,
                (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 ≤
          diamondAcousticOmegaSq I₀ K₀ a_lat k := by
      have hlo_w := hbd.2.2
      rw [hconst.2.2.2.1, hmetric_eq] at hlo_w
      have hq4_eq :
          (a_lat ^ 4 / (24 * I₀ * diamondScalarMode (fun _ => K₀))) *
            ∑ p : Fin 6, K₀ * K₀ *
              (∑ μ : Fin 3, (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 =
          (K₀ * a_lat ^ 4 / (96 * I₀)) *
            ∑ p : Fin 6, (∑ μ : Fin 3,
              (diamondBondVec (diamondFccPair p).1 μ - diamondBondVec (diamondFccPair p).2 μ) * k μ) ^ 4 := by
        have hS4 : diamondScalarMode (fun _ => K₀) = 4 * K₀ := by unfold diamondScalarMode; ring
        rw [hS4, Finset.mul_sum, Finset.mul_sum]
        refine Finset.sum_congr rfl fun p _ => ?_
        field_simp [hI.ne', hK.ne']
        ring
      rw [hq4_eq] at hlo_w
      exact hlo_w
    exact ⟨hc_pos, hc_sq, hconst.2.2.1, hconst.2.2.2.1, hmetric_eq, hnn, hle, hstrict, hlo⟩
  refine ⟨⟨?_, ?_, ?_, ?_, ?_⟩, ⟨?_, h2b_unif, ?_, ?_⟩, ?_, ?_⟩
  · -- (2a-i) Non-uniform weighted structure factor exp sum, 6-pair identity, & abs bounds
    intro K a_lat k
    exact ⟨diamondWeightedStructFactor_eq_exp_sum K a_lat k,
      diamondWeightedStructFactorNormSq_eq_fcc K a_lat k,
      fun hK => ⟨Real.sqrt_nonneg _, diamondWeightedStructFactorAbs_le_scalar K hK a_lat k⟩⟩
  · -- (2a-ii) Non-uniform weighted Bloch matrix Hermiticity, trace, det, eigenmodes
    intro I₀ K a_lat k
    dsimp only
    have hff := diamondWeightedStructFactor_mul_star K a_lat k
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
    · ext i j
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      have hj : j = 0 ∨ j = 1 := match j with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
        simp [diamondWeightedBlochMatrix, Matrix.conjTranspose_apply]
    · unfold diamondWeightedBlochMatrix diamondWeightedAcousticOmegaSq diamondWeightedOpticalOmegaSq
      simp only [Matrix.trace, Fin.sum_univ_two, Matrix.diag_apply, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Complex.ofReal_add, Complex.ofReal_sub,
        Complex.ofReal_div]
      ring
    · unfold diamondWeightedBlochMatrix diamondWeightedAcousticOmegaSq diamondWeightedOpticalOmegaSq
      rw [Matrix.det_fin_two]
      simp only [Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one]
      calc ((diamondScalarMode K / I₀ : ℝ) : ℂ) * ((diamondScalarMode K / I₀ : ℝ) : ℂ) -
              (-((1 / I₀ : ℝ) : ℂ) * diamondWeightedStructFactor K a_lat k) *
                (-((1 / I₀ : ℝ) : ℂ) * star (diamondWeightedStructFactor K a_lat k))
          = ((diamondScalarMode K / I₀ : ℝ) : ℂ) ^ 2 -
              ((1 / I₀ : ℝ) : ℂ) ^ 2 *
                (diamondWeightedStructFactor K a_lat k * star (diamondWeightedStructFactor K a_lat k)) := by ring
        _ = ((diamondScalarMode K / I₀ : ℝ) : ℂ) ^ 2 -
              ((1 / I₀ : ℝ) : ℂ) ^ 2 * ((diamondWeightedStructFactorAbs K a_lat k : ℂ) ^ 2) := by rw [hff]
        _ = ((((diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) / I₀) *
              ((diamondScalarMode K + diamondWeightedStructFactorAbs K a_lat k) / I₀) : ℝ) : ℂ) := by
              simp only [Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_add,
                Complex.ofReal_div, Complex.ofReal_one]
              ring
    · ext i
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl
      · simp only [diamondWeightedBlochMatrix, diamondWeightedAcousticOmegaSq, Matrix.mulVec,
          dotProduct, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul]
        calc ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) +
                -((1 / I₀ : ℝ) : ℂ) * diamondWeightedStructFactor K a_lat k *
                  star (diamondWeightedStructFactor K a_lat k)
            = ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) -
                ((1 / I₀ : ℝ) : ℂ) *
                  (diamondWeightedStructFactor K a_lat k * star (diamondWeightedStructFactor K a_lat k)) := by ring
          _ = ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) -
                ((1 / I₀ : ℝ) : ℂ) * ((diamondWeightedStructFactorAbs K a_lat k : ℂ) ^ 2) := by rw [hff]
          _ = (((diamondScalarMode K - diamondWeightedStructFactorAbs K a_lat k) / I₀ : ℝ) : ℂ) *
                (diamondWeightedStructFactorAbs K a_lat k : ℂ) := by
              simp only [Complex.ofReal_sub, Complex.ofReal_div, Complex.ofReal_one]
              ring
      · simp only [diamondWeightedBlochMatrix, diamondWeightedAcousticOmegaSq, Matrix.mulVec,
          dotProduct, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul, Complex.ofReal_sub, Complex.ofReal_div, Complex.ofReal_one]
        ring
    · ext i
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl
      · simp only [diamondWeightedBlochMatrix, diamondWeightedOpticalOmegaSq, Matrix.mulVec,
          dotProduct, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul]
        calc ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) +
                -((1 / I₀ : ℝ) : ℂ) * diamondWeightedStructFactor K a_lat k *
                  -star (diamondWeightedStructFactor K a_lat k)
            = ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) +
                ((1 / I₀ : ℝ) : ℂ) *
                  (diamondWeightedStructFactor K a_lat k * star (diamondWeightedStructFactor K a_lat k)) := by ring
          _ = ((diamondScalarMode K / I₀ : ℝ) : ℂ) * (diamondWeightedStructFactorAbs K a_lat k : ℂ) +
                ((1 / I₀ : ℝ) : ℂ) * ((diamondWeightedStructFactorAbs K a_lat k : ℂ) ^ 2) := by rw [hff]
          _ = (((diamondScalarMode K + diamondWeightedStructFactorAbs K a_lat k) / I₀ : ℝ) : ℂ) *
                (diamondWeightedStructFactorAbs K a_lat k : ℂ) := by
              simp only [Complex.ofReal_add, Complex.ofReal_div, Complex.ofReal_one]
              ring
      · simp only [diamondWeightedBlochMatrix, diamondWeightedOpticalOmegaSq, Matrix.mulVec,
          dotProduct, Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul, Complex.ofReal_add, Complex.ofReal_div, Complex.ofReal_one]
        ring
    · intro hfne
      constructor
      · intro h0
        have h1 : star (diamondWeightedStructFactor K a_lat k) = 0 := by
          simpa [Matrix.cons_val_one] using congr_fun h0 1
        exact hfne (star_eq_zero.mp h1)
      · intro h0
        have h1 : -star (diamondWeightedStructFactor K a_lat k) = 0 := by
          simpa [Matrix.cons_val_one] using congr_fun h0 1
        exact hfne (star_eq_zero.mp (neg_eq_zero.mp h1))
  · -- (2a-iii) Uniform structure factor exp sum, 6-pair identity, & abs bounds
    intro a_lat k
    exact ⟨diamondStructFactor_eq_exp_sum a_lat k,
      diamondStructFactorNormSq_eq_fcc a_lat k, Real.sqrt_nonneg _,
      diamondStructFactorAbs_le_four a_lat k⟩
  · -- (2a-iv) Uniform k = 0 gapless acoustic vs strictly positive gapped optical (guarded by 0 < I₀, 0 < K₀)
    intro I₀ K₀ a_lat hI hK
    have habs0 : diamondStructFactorAbs a_lat 0 = 4 := by
      unfold diamondStructFactorAbs
      rw [diamondStructFactorNormSq_eq_fcc]
      simp
      norm_num
    have hop0 : diamondOpticalOmegaSq I₀ K₀ a_lat 0 = 8 * K₀ / I₀ := by
      unfold diamondOpticalOmegaSq; rw [habs0]; ring
    refine ⟨habs0, ?_, hop0, ?_⟩
    · unfold diamondAcousticOmegaSq; rw [habs0]; ring
    · rw [hop0]; positivity
  · -- (2a-v) Uniform Bloch matrix Hermiticity, trace, det, explicit eigenmodes, non-vanishing & degenerate scalar limit
    intro I₀ K₀ a_lat k
    dsimp only
    have hff := diamondStructFactor_mul_star a_lat k
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · ext i j
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      have hj : j = 0 ∨ j = 1 := match j with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
        simp [diamondBlochMatrix, Matrix.conjTranspose_apply]
    · unfold diamondBlochMatrix diamondAcousticOmegaSq diamondOpticalOmegaSq
      simp only [Matrix.trace, Fin.sum_univ_two, Matrix.diag_apply, Matrix.of_apply,
        Matrix.cons_val_zero, Matrix.cons_val_one, Complex.ofReal_add, Complex.ofReal_sub,
        Complex.ofReal_mul, Complex.ofReal_div, Complex.ofReal_ofNat]
      ring
    · unfold diamondBlochMatrix diamondAcousticOmegaSq diamondOpticalOmegaSq
      rw [Matrix.det_fin_two]
      simp only [Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one]
      calc ((4 * K₀ / I₀ : ℝ) : ℂ) * ((4 * K₀ / I₀ : ℝ) : ℂ) -
              (-((K₀ / I₀ : ℝ) : ℂ) * diamondStructFactor a_lat k) *
                (-((K₀ / I₀ : ℝ) : ℂ) * star (diamondStructFactor a_lat k))
          = ((4 * K₀ / I₀ : ℝ) : ℂ) ^ 2 -
              ((K₀ / I₀ : ℝ) : ℂ) ^ 2 * (diamondStructFactor a_lat k * star (diamondStructFactor a_lat k)) := by ring
        _ = ((4 * K₀ / I₀ : ℝ) : ℂ) ^ 2 -
              ((K₀ / I₀ : ℝ) : ℂ) ^ 2 * ((diamondStructFactorAbs a_lat k : ℂ) ^ 2) := by rw [hff]
        _ = (((K₀ / I₀ * (4 - diamondStructFactorAbs a_lat k)) *
              (K₀ / I₀ * (4 + diamondStructFactorAbs a_lat k)) : ℝ) : ℂ) := by
              simp only [Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_add,
                Complex.ofReal_div, Complex.ofReal_ofNat]
              ring
    · ext i
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl
      · simp only [diamondBlochMatrix, diamondAcousticOmegaSq, Matrix.mulVec, dotProduct,
          Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul]
        calc ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) +
                -((K₀ / I₀ : ℝ) : ℂ) * diamondStructFactor a_lat k * star (diamondStructFactor a_lat k)
            = ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) -
                ((K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactor a_lat k * star (diamondStructFactor a_lat k)) := by ring
          _ = ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) -
                ((K₀ / I₀ : ℝ) : ℂ) * ((diamondStructFactorAbs a_lat k : ℂ) ^ 2) := by rw [hff]
          _ = (((K₀ / I₀) * (4 - diamondStructFactorAbs a_lat k) : ℝ) : ℂ) *
                (diamondStructFactorAbs a_lat k : ℂ) := by
              simp only [Complex.ofReal_mul, Complex.ofReal_sub, Complex.ofReal_div, Complex.ofReal_ofNat]
              ring
      · simp only [diamondBlochMatrix, diamondAcousticOmegaSq, Matrix.mulVec, dotProduct,
          Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul, Complex.ofReal_mul, Complex.ofReal_sub,
          Complex.ofReal_div, Complex.ofReal_ofNat]
        ring
    · ext i
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl
      · simp only [diamondBlochMatrix, diamondOpticalOmegaSq, Matrix.mulVec, dotProduct,
          Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul]
        calc ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) +
                -((K₀ / I₀ : ℝ) : ℂ) * diamondStructFactor a_lat k * -star (diamondStructFactor a_lat k)
            = ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) +
                ((K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactor a_lat k * star (diamondStructFactor a_lat k)) := by ring
          _ = ((4 * K₀ / I₀ : ℝ) : ℂ) * (diamondStructFactorAbs a_lat k : ℂ) +
                ((K₀ / I₀ : ℝ) : ℂ) * ((diamondStructFactorAbs a_lat k : ℂ) ^ 2) := by rw [hff]
          _ = (((K₀ / I₀) * (4 + diamondStructFactorAbs a_lat k) : ℝ) : ℂ) *
                (diamondStructFactorAbs a_lat k : ℂ) := by
              simp only [Complex.ofReal_mul, Complex.ofReal_add, Complex.ofReal_div, Complex.ofReal_ofNat]
              ring
      · simp only [diamondBlochMatrix, diamondOpticalOmegaSq, Matrix.mulVec, dotProduct,
          Fin.sum_univ_two, Matrix.of_apply, Matrix.cons_val_zero, Matrix.cons_val_one,
          Pi.smul_apply, smul_eq_mul, Complex.ofReal_mul, Complex.ofReal_add,
          Complex.ofReal_div, Complex.ofReal_ofNat]
        ring
    · intro hfne
      constructor
      · intro h0
        have h1 : star (diamondStructFactor a_lat k) = 0 := by
          simpa [Matrix.cons_val_one] using congr_fun h0 1
        exact hfne (star_eq_zero.mp h1)
      · intro h0
        have h1 : -star (diamondStructFactor a_lat k) = 0 := by
          simpa [Matrix.cons_val_one] using congr_fun h0 1
        exact hfne (star_eq_zero.mp (neg_eq_zero.mp h1))
    · intro hf0
      ext i j
      have hi : i = 0 ∨ i = 1 := match i with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      have hj : j = 0 ∨ j = 1 := match j with | ⟨0, _⟩ => Or.inl rfl | ⟨1, _⟩ => Or.inr rfl
      rcases hi with rfl | rfl <;> rcases hj with rfl | rfl <;>
        simp [diamondBlochMatrix, hf0]
  · -- (2b-i) Non-uniform bridge to Theorem 1's G_◇^relax(K) & continuum squeeze limit
    intro I₀ K a_lat hI hK hS
    refine ⟨fun k => ?_, fun v => diamondWeightedAcousticOmegaSq_tendsto_relaxed I₀ K a_lat hI hK hS v⟩
    have hbd := diamondWeightedAcousticOmegaSq_bounds I₀ K a_lat hI hK hS k
    exact ⟨diamondWeightedFcc_sum_sq_eq_relaxed K hS.ne' k, hbd.1, hbd.2.1, hbd.2.2⟩
  · -- (2b-iii) Uniform continuum phase-velocity limit uniquely pinning c_◇²
    intro I₀ K₀ a_lat v hI hK ha ⟨μ₀, hμ₀⟩
    have hv_pos : 0 < ∑ μ : Fin 3, (v μ) ^ 2 :=
      Finset.sum_pos' (fun μ _ => sq_nonneg _) ⟨μ₀, Finset.mem_univ μ₀, sq_pos_of_ne_zero hμ₀⟩
    have hS_pos : 0 < diamondScalarMode (fun _ => K₀) := by unfold diamondScalarMode; linarith
    have hlim := diamondWeightedAcousticOmegaSq_tendsto_relaxed I₀ (fun _ => K₀) a_lat hI (fun _ => hK.le) hS_pos v
    have hmetric_v := (h2b_unif I₀ K₀ a_lat v hI hK ha).2.2.2.2.1
    rw [hmetric_v] at hlim
    have hdiv := hlim.div_const (∑ μ : Fin 3, (v μ) ^ 2)
    have hfun_eq :
        (fun t : ℝ => diamondWeightedAcousticOmegaSq I₀ (fun _ => K₀) a_lat (fun μ => t * v μ) / t ^ 2 /
            ∑ μ : Fin 3, (v μ) ^ 2) =
          (fun t : ℝ => diamondAcousticOmegaSq I₀ K₀ a_lat (fun μ => t * v μ) /
            (t ^ 2 * ∑ μ : Fin 3, (v μ) ^ 2)) := by
      ext t
      rw [(diamondWeighted_const_eq I₀ K₀ a_lat hK.le (fun μ => t * v μ)).2.2.2.1, div_div]
    have hrhs_eq :
        (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * (∑ μ : Fin 3, (v μ) ^ 2) / (∑ μ : Fin 3, (v μ) ^ 2) =
          (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 :=
      mul_div_cancel_right₀ _ hv_pos.ne'
    rw [hfun_eq, hrhs_eq] at hdiv
    exact hdiv
  · -- (2b-iv) Exact [100] closed form
    intro I₀ K₀ a_lat q hcos
    exact diamondAcousticOmegaSq_axis100 I₀ K₀ a_lat q hcos
  · -- (2c) Leading null-cone equivalence for η(c_◇)⁻¹ & instantiation of Module 28 flat 3+1D Minkowski metric (d = 2) at c = c_◇
    intro I₀ K₀ a_lat hI hK ha
    dsimp only
    have hb := h2b_unif I₀ K₀ a_lat 0 hI hK ha
    have hc_pos : 0 < diamondAcousticPhaseSpeed I₀ K₀ a_lat := hb.1
    have hc_sq : (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 = 2 * K₀ * a_lat ^ 2 / I₀ := hb.2.1
    have hnull : ∀ (ω : ℝ) (k : Fin 3 → ℝ),
        ω ^ 2 = (diamondAcousticPhaseSpeed I₀ K₀ a_lat) ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) ↔
          dotProduct ![ω, k 0, k 1, k 2]
            (minkowskiInvMetric (diamondAcousticPhaseSpeed I₀ K₀ a_lat) 2 *ᵥ ![ω, k 0, k 1, k 2]) = 0 := by
      intro ω k
      set c := diamondAcousticPhaseSpeed I₀ K₀ a_lat
      have hquad :
          dotProduct ![ω, k 0, k 1, k 2] (minkowskiInvMetric c 2 *ᵥ ![ω, k 0, k 1, k 2]) =
            ((c ^ 2 * (∑ μ : Fin 3, (k μ) ^ 2) - ω ^ 2) / c ^ 2) := by
        simp only [dotProduct, minkowskiInvMetric, Matrix.mulVec_diagonal,
          Fin.sum_univ_four, Fin.sum_univ_three, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.head_cons, Matrix.cons_val_two, Matrix.cons_val_three, Matrix.tail_cons,
          ↓reduceIte, Fin.reduceEq]
        field_simp [hc_pos.ne']
        ring
      rw [hquad, div_eq_zero_iff]
      have hc2_ne : c ^ 2 ≠ 0 := pow_ne_zero 2 hc_pos.ne'
      simp only [hc2_ne, or_false]
      constructor <;> intro h <;> linarith
    have h3a := minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance.1
      (diamondAcousticPhaseSpeed I₀ K₀ a_lat) 2 hc_pos
    refine ⟨hnull, by rw [h3a.1, hc_sq], h3a.2.1, h3a.2.2.1, h3a.2.2.2.1, ?_⟩
    intro v hv
    have h3b := minkowski_metric_signature_lorentz_boosts_and_dalembertian_invariance.2.1.2.1
      (diamondAcousticPhaseSpeed I₀ K₀ a_lat) v 2 hc_pos hv
    exact ⟨h3b.1, h3b.2.2.1⟩
  · -- (2d) Concrete witnesses
    have hc1 : diamondAcousticPhaseSpeed 2 1 1 = 1 := by
      unfold diamondAcousticPhaseSpeed
      norm_num
    refine ⟨hc1, ?_, ?_, ?_⟩
    · -- (2d-i) Band splitting & optical superluminal phase-velocity witness at k_split = (π/3, 0, 0)
      dsimp only
      let k_split : Fin 3 → ℝ := ![Real.pi / 3, 0, 0]
      have hre : diamondStructFactorRe 1 k_split = 2 := by
        unfold diamondStructFactorRe
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_split, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        simp only [one_mul, neg_mul, mul_zero, add_zero, Real.cos_neg, Real.cos_pi_div_three]
        norm_num
      have him : diamondStructFactorIm 1 k_split = 0 := by
        unfold diamondStructFactorIm
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_split, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        simp only [one_mul, neg_mul, mul_zero, add_zero, Real.sin_neg]
        ring
      have habs : diamondStructFactorAbs 1 k_split = 2 := by
        unfold diamondStructFactorAbs diamondStructFactorNormSq
        rw [hre, him]
        norm_num
      have hvac_ne :
          (![(diamondStructFactorAbs 1 k_split : ℂ), star (diamondStructFactor 1 k_split)] : Fin 2 → ℂ) ≠ 0 := by
        intro h0
        have hcomp := congr_fun h0 0
        simp [habs] at hcomp
      have hac : diamondAcousticOmegaSq 2 1 1 k_split = 1 := by
        unfold diamondAcousticOmegaSq; rw [habs]; norm_num
      have hop : diamondOpticalOmegaSq 2 1 1 k_split = 3 := by
        unfold diamondOpticalOmegaSq; rw [habs]; norm_num
      have hne : k_split 0 ≠ 0 := by
        simp only [k_split, Matrix.cons_val_zero]
        exact div_ne_zero Real.pi_ne_zero (by norm_num)
      have hlt := (h2b_unif 2 1 1 k_split (by norm_num) zero_lt_one zero_lt_one).2.2.2.2.2.2.2.1 ⟨0, hne⟩
      have hop_gt : (diamondAcousticPhaseSpeed 2 1 1) ^ 2 * ∑ μ : Fin 3, (k_split μ) ^ 2 <
          diamondOpticalOmegaSq 2 1 1 k_split := by
        rw [hc1, hop]
        simp only [Fin.sum_univ_three, k_split, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons]
        have hpi4 : Real.pi < 4 := Real.pi_lt_four
        have hpi0 : 0 < Real.pi := Real.pi_pos
        nlinarith
      exact ⟨habs, hvac_ne, hac, hop, hlt, hop_gt⟩
    · -- (2d-ii) X-point band touch & equal-norm finite-k cubic anisotropy witness (k_X vs k_221)
      dsimp only
      let k_X : Fin 3 → ℝ := ![Real.pi / 2, 0, 0]
      let k_221 : Fin 3 → ℝ := ![Real.pi / 3, Real.pi / 3, Real.pi / 6]
      have hre : diamondStructFactorRe 1 k_X = 0 := by
        unfold diamondStructFactorRe
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_X, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        simp only [one_mul, neg_mul, mul_zero, add_zero, Real.cos_neg, Real.cos_pi_div_two]
      have him : diamondStructFactorIm 1 k_X = 0 := by
        unfold diamondStructFactorIm
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_X, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        simp only [one_mul, neg_mul, mul_zero, add_zero, Real.sin_neg]
        ring
      have habs : diamondStructFactorAbs 1 k_X = 0 := by
        unfold diamondStructFactorAbs diamondStructFactorNormSq
        rw [hre, him]
        norm_num
      have hac : diamondAcousticOmegaSq 2 1 1 k_X = 2 := by
        unfold diamondAcousticOmegaSq; rw [habs]; norm_num
      have hop : diamondOpticalOmegaSq 2 1 1 k_X = 2 := by
        unfold diamondOpticalOmegaSq; rw [habs]; norm_num
      have hne : k_X 0 ≠ 0 := by
        simp only [k_X, Matrix.cons_val_zero]
        exact div_ne_zero Real.pi_ne_zero (by norm_num)
      have hlt := (h2b_unif 2 1 1 k_X (by norm_num) zero_lt_one zero_lt_one).2.2.2.2.2.2.2.1 ⟨0, hne⟩
      have hnorm_eq : ∑ μ : Fin 3, (k_221 μ) ^ 2 = ∑ μ : Fin 3, (k_X μ) ^ 2 := by
        simp only [Fin.sum_univ_three, k_221, k_X, Matrix.cons_val_zero, Matrix.cons_val_one,
          Matrix.head_cons, Matrix.cons_val_two, Matrix.tail_cons]
        ring
      have hre221 : diamondStructFactorRe 1 k_221 = Real.sqrt 3 / 2 := by
        unfold diamondStructFactorRe
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_221, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        have h0 : 1 * (1 * (Real.pi / 3) + 1 * (Real.pi / 3) + 1 * (Real.pi / 6)) =
            Real.pi - Real.pi / 6 := by ring
        have h1 : 1 * (1 * (Real.pi / 3) + -1 * (Real.pi / 3) + -1 * (Real.pi / 6)) =
            -(Real.pi / 6) := by ring
        have h2 : 1 * (-1 * (Real.pi / 3) + 1 * (Real.pi / 3) + -1 * (Real.pi / 6)) =
            -(Real.pi / 6) := by ring
        have h3 : 1 * (-1 * (Real.pi / 3) + -1 * (Real.pi / 3) + 1 * (Real.pi / 6)) =
            -(Real.pi / 2) := by ring
        rw [h0, h1, h2, h3, Real.cos_pi_sub, Real.cos_neg, Real.cos_neg, Real.cos_pi_div_six,
          Real.cos_pi_div_two]
        ring
      have him221 : diamondStructFactorIm 1 k_221 = -(3 / 2 : ℝ) := by
        unfold diamondStructFactorIm
        simp only [Fin.sum_univ_four, Fin.sum_univ_three, diamondBondVec, Foundation.Rung2.δ,
          k_221, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons,
          Matrix.cons_val_two, Matrix.tail_cons, Int.cast_one, Int.cast_neg]
        have h0 : 1 * (1 * (Real.pi / 3) + 1 * (Real.pi / 3) + 1 * (Real.pi / 6)) =
            Real.pi - Real.pi / 6 := by ring
        have h1 : 1 * (1 * (Real.pi / 3) + -1 * (Real.pi / 3) + -1 * (Real.pi / 6)) =
            -(Real.pi / 6) := by ring
        have h2 : 1 * (-1 * (Real.pi / 3) + 1 * (Real.pi / 3) + -1 * (Real.pi / 6)) =
            -(Real.pi / 6) := by ring
        have h3 : 1 * (-1 * (Real.pi / 3) + -1 * (Real.pi / 3) + 1 * (Real.pi / 6)) =
            -(Real.pi / 2) := by ring
        rw [h0, h1, h2, h3, Real.sin_pi_sub, Real.sin_neg, Real.sin_neg, Real.sin_pi_div_six,
          Real.sin_pi_div_two]
        ring
      have hnormSq221 : diamondStructFactorNormSq 1 k_221 = 3 := by
        unfold diamondStructFactorNormSq
        rw [hre221, him221]
        have hsq3 : Real.sqrt 3 ^ 2 = 3 := Real.sq_sqrt (by norm_num)
        nlinarith
      have hac221 : diamondAcousticOmegaSq 2 1 1 k_221 = 2 - Real.sqrt 3 / 2 := by
        unfold diamondAcousticOmegaSq diamondStructFactorAbs
        rw [hnormSq221]
        ring
      have haniso : diamondAcousticOmegaSq 2 1 1 k_221 < diamondAcousticOmegaSq 2 1 1 k_X := by
        rw [hac221, hac]
        have hsq3_pos : 0 < Real.sqrt 3 := Real.sqrt_pos.mpr (by norm_num)
        linarith
      exact ⟨hre, him, habs, hac, hop, hlt, hnorm_eq, hnormSq221, hac221, haniso⟩
    · -- (2d-iii) Non-uniform anisotropic continuum-metric separation at K_E = (2,2,1,1)
      dsimp only
      let K_E : Fin 4 → ℝ := ![2, 2, 1, 1]
      let e₀ : Fin 3 → ℝ := ![1, 0, 0]
      let e₁ : Fin 3 → ℝ := ![0, 1, 0]
      have hKE_mat : diamondRelaxedAcousticMetric K_E = !![16 / 3, 0, 0; 0, 6, 2; 0, 2, 6] :=
        diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split.2.2.2.2.2.2.1
      have hKE_nn : ∀ a : Fin 4, 0 ≤ K_E a := by
        intro a
        rcases fin4_cases a with rfl | rfl | rfl | rfl <;>
          simp [K_E]
      have hKE_S : 0 < diamondScalarMode K_E := by
        unfold diamondScalarMode
        simp only [K_E, Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.cons_val_two,
          Matrix.cons_val_three, Matrix.head_cons, Matrix.tail_cons]
        norm_num
      have hrel0 : ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₀ (diamondRelaxedAcousticMetric K_E *ᵥ e₀) = 4 / 3 := by
        rw [hKE_mat]
        simp only [dotProduct, Matrix.mulVec, e₀, Fin.sum_univ_three, Matrix.of_apply,
          Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
          Matrix.tail_cons]
        norm_num
      have haff0 : ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₀ (diamondAffineTensor K_E *ᵥ e₀) = 3 / 2 := by
        rw [diamondAffineTensor_explicit K_E]
        simp only [dotProduct, Matrix.mulVec, e₀, Fin.sum_univ_three, Matrix.of_apply,
          Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
          Matrix.cons_val_three, Matrix.tail_cons, diamondScalarMode, K_E]
        norm_num
      have hrel1 : ((1 : ℝ) ^ 2 / (2 * 2)) * dotProduct e₁ (diamondRelaxedAcousticMetric K_E *ᵥ e₁) = 3 / 2 := by
        rw [hKE_mat]
        simp only [dotProduct, Matrix.mulVec, e₁, Fin.sum_univ_three, Matrix.of_apply,
          Matrix.cons_val_zero, Matrix.cons_val_one, Matrix.head_cons, Matrix.cons_val_two,
          Matrix.tail_cons]
        norm_num
      have hlim0 := diamondWeightedAcousticOmegaSq_tendsto_relaxed 2 K_E 1 (by norm_num) hKE_nn hKE_S e₀
      have hlim1 := diamondWeightedAcousticOmegaSq_tendsto_relaxed 2 K_E 1 (by norm_num) hKE_nn hKE_S e₁
      rw [hrel0] at hlim0
      rw [hrel1] at hlim1
      exact ⟨hrel0, haff0, hrel1, hlim0, hlim1⟩

end DiamondBlochDispersion

/-! ## Registered Rung-2 NodeMeta Entries -/

section RegisteredNodes

def node_diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split : NodeMeta :=
  { decl := ``diamond_affine_and_relaxed_acoustic_metric_cleavage_and_shear_split,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: rank-2 spatial bond-stiffness tensors G_◇^aff(K) = ∑ K_a δ_a δ_aᵀ and Schur-complement sublattice-relaxed metric G_◇^relax(K) = G_◇^aff(K) - w(K)w(K)ᵀ/S(K) built on unnormalized Foundation.Rung2.δ (|δ_a| = √3)",
      "SCOPE: completion-of-squares identity is a variational minimum over ϕ only for 0 < S(K) (algebraic for S(K) ≠ 0; at S(K) = 0 Lean's x/0 = 0 gives G_◇^relax = G_◇^aff); physics labels A₁, T₂, E, T_d are informal terminology (no group representation theory formalized); linear order reaches only the 3 off-diagonal zero-diagonal shear components (diagonal-splitting E witnessed at finite K = (2,2,1,1), no second-derivative theorem or full 5D traceless surjectivity); filename Spin2 does not denote 4D graviton/GR dynamics; two-bond clamped degeneracy proved on pair (2,3)"
    ],
    title := "3D DIAMOND CLAMPED AFFINE & SUBLATTICE-RELAXED ACOUSTIC METRICS, UNIVERSAL {111} CLEAVAGE & LINEAR OFF-DIAGONAL SHEAR SPLIT (LT-38 / EXP-LT-201..210): builds both clamped affine bond-stiffness tensor G_◇^aff(K) = ∑ K_a δ_a δ_aᵀ and Schur-complement sublattice-relaxed metric G_◇^relax(K) = G_◇^aff(K) - w(K)w(K)ᵀ/S(K) on Foundation.Rung2.δ; proves exact completion-of-squares identity ∑ K_a(δ_a·v - ϕ)² = vᵀG_◇^relax v + S(ϕ - w·v/S)² (minimum for S > 0), exact determinants det G_◇^aff = 16 e₃(K) vs det G_◇^relax = 256 K₀K₁K₂K₃/S(K), exact strict PD characterization for S(K) > 0 (G_◇^relax strictly PD ↔ ∀ a, K_a > 0), universal single-bond {111} cleavage (∀ a₀, K_{a₀}=0 ∧ S(K)≠0 ⇒ det G_◇^relax = 0 ∧ G_◇^relax *ᵥ δ_{a₀} = 0) vs clamped single-bond positivity; proves ∂_ε G_◇^relax(K₀ + ε δK)|_{ε=0} = G_◇^aff(δK) (K₀ ≠ 0), Frobenius-orthogonal scalar ⊕ 3D off-diagonal shear split, linear diagonal-equality obstruction, and finite-perturbation relaxed diagonal-splitting witness K = (2,2,1,1)",
    paper := "Foundation/Rung2_Matter_3D/DiamondEmergentMetricAndSpin2.lean (Module 29B, Part 1 — LT-38)" }

def node_diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation : NodeMeta :=
  { decl := ``diamond_bipartite_bloch_dispersion_relaxed_metric_limit_and_minkowski_instantiation,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "MODEL: non-uniform and uniform 2-sublattice harmonic Bloch matrices D_◇(I₀, K, a_lat, k) and D_◇(I₀, K₀, a_lat, k) are posited directly on Foundation.Rung2.δ (|δ_a| = √3, nearest-neighbor distance √3 a_lat, cubic constant 4 a_lat), not derived via infinite-lattice Fourier reduction from Module 28 ODEs; conservative γ = 0 harmonic regime (disjoint from γ > 0 Rayleigh dissipation in Module 29A)",
      "SCOPE: c_◇ = a_lat √(2 K₀ / I₀) is the isotropic leading acoustic-branch phase speed of the posited scalar (1 DoF/site) Bloch matrix (no group-velocity or Lieb-Robinson signal-speed bound; optical branch phase speed violates ω ≤ c_◇ ‖k‖₂ at k = (π/3,0,0)); the Filter.Tendsto squeeze is a per-ray directional limit along t · v (t → 0, t ≠ 0); global quartic lower bound is a non-sharp one-sided envelope (4× looser along [100] than the exact Taylor defect of 4 K₀(1 - cos(a_lat q))/I₀); (2c) links the leading O(k²) acoustic dispersion to η(c_◇)⁻¹'s null cone and instantiates Module 28's ∀ c > 0 flat Minkowski theorem, while finite-k cubic anisotropy (witnessed by k_X vs k_221) breaks rotational and Lorentz invariance at finite k"
    ],
    title := "NON-UNIFORM & UNIFORM BIPARTITE 3D DIAMOND BLOCH DISPERSION, EXACT G_◇^relax(K) CONTINUUM METRIC LIMIT, ACOUSTIC PHASE SPEED c_◇ & 3+1D MINKOWSKI INSTANTIATION (LT-39): posits non-uniform and uniform 2×2 Hermitian diamond Bloch matrices on Foundation.Rung2.δ with exponential structure factor f_K(k) = ∑ K_a exp(i a_lat δ_a·k); proves exact 6-FCC-pair norm-squared identity, Hermitian eigenmodes, and strictly positive optical gap 8 K₀/I₀ > 0; bridges Theorem 1 directly into Bloch dynamics via global upper/lower sandwich and Filter.Tendsto squeeze limit ω_{◇,-}²(K, t v)/t² → (a_lat²/(2 I₀)) vᵀ G_◇^relax(K) v, specializing at uniform K₀ to c_◇² = 2 K₀ a_lat²/I₀ with strict acoustic-branch phase-velocity subluminality ω_-²(k) < c_◇²‖k‖₂² (k ≠ 0), exact [100] formula 4 K₀(1 - cos(a_lat q))/I₀, and non-sharp global quartic lower-bound envelope; proves leading null-cone equivalence for minkowskiInvMetric c_◇ 2 and instantiates Module 28's flat 3+1D Minkowski boosts; witnesses band splitting & optical superluminality (k_split), equal-norm finite-k cubic anisotropy (k_X vs k_221), and non-uniform G_◇^relax vs G_◇^aff separation at K_E = (2,2,1,1)",
    paper := "Foundation/Rung2_Matter_3D/DiamondEmergentMetricAndSpin2.lean (Module 29B, Part 2 — LT-39)" }

end RegisteredNodes

end

end Foundation.Rung2.DiamondEmergentMetric
