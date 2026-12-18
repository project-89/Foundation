import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw

/-!
# Module 110 — Living-Lattice Shear-Free Fluid Spin-2 Tensor Gravity, Exact vDVZ Discontinuity,
# Dynamical PPN `γ = +1`, & FCC-NNN Spin-2 / In-Silico LIGO Polarization Law

Formalizes the Lean 4 backbone for Pinned Living-Gravity Open Target 3 (`Rung 2.15`, `EXP-LP-110`),
bridging Rung-0 `SubstrateSpec` (`CliffordCLR`), `Module 37` (6-NNN FCC metric bijection &
linearized Einstein–Hilbert action), `Module 47` (fixed-topology solid-shear obstruction `64 J₀ ε²`
vs. living remeshing zero mode & `F_Bessel(K)` Planck breathing), and `Module 109` (protected
massless `1/r` flux gravity):

1. **Part 1 (`shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy`,
   `root := .mathematics`):**
   - **(1A) Zero-Momentum Fluid Shear-Freeness:** On the general 6-parameter quadratic symmetric
     tensor Lagrangian `genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k h` in 3+1D `(-,+,+,+)`
     Minkowski momentum space, vanishing at `k = 0` for all symmetric `h` holds **iff**
     `m₁Sq = 0 ∧ m₂Sq = 0`.
   - **(1B) Exact Uniqueness of Linearized Einstein–Hilbert Action:** Linearized diffeomorphism
     invariance `genQuad ... k (h + gaugePert k ξ) = genQuad ... k h` for ALL symmetric `h` and
     ALL `k, ξ` holds **iff** `c₂ = -2 c₁ ∧ c₃ = 2 c₁ ∧ c₄ = -c₁ ∧ m₁Sq = 0 ∧ m₂Sq = 0`, in which
     case `genQuad ... k h = c₁ * linEinsteinAction k h` (recovering `Module 37`'s
     `linEinsteinLagrangian κ k h` at `c₁ = -(κ / 4)`).
   - **(1C) Exact 3-Way PPN `γ` & van Dam–Veltman–Zakharov (vDVZ) Discontinuity Trichotomy:**
     On static scalar + longitudinal perturbations `h_{00} = -2Φ`,
     `h_{ij} = -2Ψ δ_{ij} + 2 q_i q_j E` (`X := q² E`), proves:
     1. Exact Fierz–Pauli cancellation of `X²`:
        `h_{μν} h^{μν} - h² = 24 Φ Ψ - 24 Ψ² - 8 Φ X + 16 Ψ X`;
     2. For **EVERY** Fierz–Pauli graviton mass `m² > 0` (`κ > 0, q² > 0`), Euler–Lagrange
        stationarity of `L_FP = linEinsteinLagrangian - (κ/4) m² (h_{μν} h^{μν} - h²) + (1/2) ρ h_{00}`
        forces **`Ψ = (1/2) Φ` (`γ_vDVZ = 1/2` identically for ALL `m² > 0`!)**,
        `-3 κ (q² + m²) Φ = ρ`, and light-bending potential `Φ + Ψ = (3/2) Φ` (`1.5×` Newtonian);
     3. For shear-free massless fluid (`m² = 0`), `E` decouples identically (`∂_E L_FP ≡ 0`) and
        stationarity forces **`Ψ = Φ` (`γ_PPN = +1`)**, `-4 κ q² Φ = ρ`, and `Φ + Ψ = 2 Φ`
        (`2.0×` Newtonian);
     4. For scalar-only (`Ψ = 0`, Rungs 2.12–2.14), `Φ + Ψ = Φ` (`γ = 0`, `1.0×` Newtonian);
     5. Exact ADM exponential optical index `n_opt(Φ, γ Φ) = exp(-(1 + γ) Φ)` has `HasDerivAt`
        `-(1 + γ)` at `Φ = 0` (`1 < 3/2 < 2`).

2. **Part 2 (`fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law`,
   `root := .mathematics`):**
   - Constructs `ttSpatialInvMetric c₀Sq Ψ hp hc` directly on `Module 37`'s `spin2Basis 0` (`e_+`)
     and `spin2Basis 2` (`e_×`), computes the exact closed-form 6-NNN FCC weights `nnnWeightsOfSym`,
     and proves strict positivity of all 6 bond weights iff `2 |hp| < 1 + 2 Ψ ∧ 2 |hc| < 1 + 2 Ψ`
     (for `c₀Sq > 0`);
   - Proves exact `SO(2)` spin-2 transformation `R_z(θ) (hp e_+ + hc e_×) R_z(θ)ᵀ = (hp cos 2θ -
     hc sin 2θ) e_+ + (hp sin 2θ + hc cos 2θ) e_×`, yielding the exact `45°` polarization swap
     (`e_+ ↦ e_×`, `e_× ↦ -e_+`), `90°` sign flip (`e_+ ↦ -e_+`, `e_× ↦ -e_×`), and `180°`
     invariance;
   - Proves exact in-silico LIGO perpendicular-arm differential speed laws directly through
     `Module 37`'s `nnnMetricTensor`:
     `c_x² - c_y² = 2 c₀Sq hp` (zero `Ψ` & zero `hc` cross-talk!),
     `c_{+45}² - c_{-45}² = 2 c₀Sq hc` (zero `Ψ` & zero `hp` cross-talk!), and exact `0`
     differential strain on any isotropic scalar-only perturbation (`hp = hc = 0`).

3. **Part 3 (`massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law`,
   `root := .mathematics`):**
   - **(3A)** Proves gapless fluid spin-2 dispersion `ω = c k` (`v_p = v_g = c`, `ω(0) = 0`) versus
     gapped solid-crystal dispersion `ω = √(m² + c² k²)` (`m > 0` gap at `k = 0`, superluminal
     `v_p > c`, subluminal `0 < v_g < c`, exact `v_p v_g = c²`);
   - **(3B)** Wires `Module 47`'s `F_Bessel(K) = K R₀(K)` into the living Planck stiffness
     `κ_eff(κ₀, K_inf, K) = κ₀ * F_Bessel K / F_Bessel K_inf`: proves `0 < κ_eff`, strict
     monotonicity in `K`, exact invariance of `γ_PPN ≡ +1` for ALL `K > 0`, and strict amplification
     of radiated quadrupole spin-2 amplitude `Q / κ_eff(K)` as `K` softens (`0 < K₁ < K₂`).

4. **Part 4 (`canonical_living_fluid_spin2_and_ppn_gamma_one_bridge` &
   `canonical_living_fluid_spin2_witness`, `root := .rooted`, `eft_interface_bridged`):**
   Constructively wires ANY Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`)
   plus `Module 37`, `Module 47`, and `Module 109` into one unified bridge and non-vacuous witness
   on `canonicalSubstrate_exists`.

HARD BOUNDARY (honest scope):
- Certifies the linearized 3+1D diffeomorphism-invariant fluid spin-2 tensor uniqueness theorem,
  exact Fierz–Pauli vDVZ (`γ = 1/2`) vs. Fluid GR (`γ = +1`) vs. Scalar (`γ = 0`) trichotomy,
  exact 6-NNN FCC spin-2 algebra & LIGO perpendicular-arm separation, and living `F_Bessel(K)`
  Planck-stiffness breathing invariance of `γ_PPN ≡ +1`;
- Does **NOT** formalize full nonlinear strong-field Einstein field equations `G_{μν} = 8πG T_{μν}`
  (binary black-hole mergers) or non-perturbative dynamical-topology 4D CDT continuum limits.
-/

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw

open scoped Matrix BigOperators
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw

noncomputable section

/-! ##########################################################################################
    PART 1 — SHEAR-FREE LINEARIZED DIFFEOMORPHISM UNIQUENESS & EXACT vDVZ / PPN `γ` TRICHOTOMY
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1UniquenessAndVDVZ

/-- Lorentzian squared norm `h_{μν} h^{μν} = ∑_{μ,ν} η_μ η_ν h_{μν}²` in `(-,+,+,+)`. -/
def hNormSq (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  ∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * h μ ν

/-- Lorentzian divergence squared `(div h)_ν (div h)^ν = ∑_ν η_ν (minkDiv k h ν)²`. -/
def minkDivNormSq (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  ∑ ν : Fin 4, eta4 ν * minkDiv k h ν * minkDiv k h ν

/-- Mixed trace–double-divergence contraction `(k^α (div h)_α) · h_tr`. -/
def minkKDivTrace (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  (∑ α : Fin 4, eta4 α * k α * minkDiv k h α) * minkTrace h

/-- General 6-parameter Lorentz-covariant quadratic symmetric-tensor Lagrangian in 3+1D momentum
space (4 two-derivative kinetic invariants + 2 zero-momentum mass/shear-stiffness invariants). -/
def genQuadTensorLagrangian (c₁ c₂ c₃ c₄ m₁Sq m₂Sq : ℝ) (k : Fin 4 → ℝ)
    (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  c₁ * minkNormSq k * hNormSq h +
  c₂ * minkDivNormSq k h +
  c₃ * minkKDivTrace k h +
  c₄ * minkNormSq k * (minkTrace h) ^ 2 +
  m₁Sq * hNormSq h +
  m₂Sq * (minkTrace h) ^ 2

/-- Ghost-free Fierz–Pauli mass invariant `h_{μν} h^{μν} - h²`. -/
def fierzPauliMassQuad (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  hNormSq h - (minkTrace h) ^ 2

/-- Massive Fierz–Pauli quadratic Lorentzian Lagrangian (`mSq = 0` recovers `Module 37`'s
`linEinsteinLagrangian κ k h`). -/
def fierzPauliLagrangian (κ mSq : ℝ) (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ) : ℝ :=
  linEinsteinLagrangian κ k h - (κ / 4) * mSq * fierzPauliMassQuad h

/-- General static scalar + longitudinal spatial metric perturbation in momentum space
`k = (0, q₁, q₂, q₃)`: `h_{00} = -2Φ`, `h_{ij} = -2Ψ δ_{ij} + 2 q_i q_j E`. -/
def staticFierzPauliPert (q₁ q₂ q₃ Φ Ψ E : ℝ) : Matrix (Fin 4) (Fin 4) ℝ :=
  newtonianGaugePert Φ Ψ + gaugePert ![0, q₁, q₂, q₃] ![0, q₁ * E, q₂ * E, q₃ * E]

/-- Exponential ADM optical refractive index `n_opt(Φ, Ψ) = exp(-(Φ + Ψ))` from `c_light = e^{Φ+Ψ}`. -/
def admOpticalIndex (Φ Ψ : ℝ) : ℝ :=
  Real.exp (-(Φ + Ψ))

/-- Exact expansion of `Module 37`'s `linEinsteinAction k h` in the 4 kinetic invariants for any
symmetric perturbation `h`. -/
lemma linEinsteinAction_eq_four_invariants (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ)
    (hsym : hᵀ = h) :
    linEinsteinAction k h =
      minkNormSq k * hNormSq h - 2 * minkDivNormSq k h +
      2 * minkKDivTrace k h - minkNormSq k * (minkTrace h) ^ 2 := by
  have hμν : ∀ μ ν : Fin 4, h μ ν = h ν μ := by
    intro μ ν
    simpa [Matrix.transpose_apply] using congrFun (congrFun hsym ν) μ
  have hs1 : (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (minkNormSq k * h μ ν)) =
      minkNormSq k * hNormSq h := by
    unfold hNormSq
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun μ _ => ?_
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun ν _ => by ring
  have hs2 : (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k μ * minkDiv k h ν)) =
      minkDivNormSq k h := by
    unfold minkDivNormSq
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun ν _ => ?_
    have hexp : eta4 ν * minkDiv k h ν * minkDiv k h ν =
        ∑ μ : Fin 4, eta4 μ * eta4 ν * h μ ν * (k μ * minkDiv k h ν) := by
      conv_lhs => rw [mul_assoc]; arg 2; arg 1; unfold minkDiv
      rw [Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun μ _ => by ring
    exact hexp.symm
  have hs3 : (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k ν * minkDiv k h μ)) =
      minkDivNormSq k h := by
    unfold minkDivNormSq
    refine Finset.sum_congr rfl fun μ _ => ?_
    have hexp : eta4 μ * minkDiv k h μ * minkDiv k h μ =
        ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k ν * minkDiv k h μ) := by
      conv_lhs => rw [mul_assoc]; arg 2; arg 1; unfold minkDiv
      rw [Finset.sum_mul, Finset.mul_sum]
      refine Finset.sum_congr rfl fun ν _ => by rw [hμν μ ν]; ring
    exact hexp.symm
  have hs4 : (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k μ * k ν * minkTrace h)) =
      minkKDivTrace k h := by
    unfold minkKDivTrace
    rw [Finset.sum_mul]
    rw [Finset.sum_comm]
    refine Finset.sum_congr rfl fun ν _ => ?_
    unfold minkDiv
    rw [Finset.mul_sum, Finset.sum_mul]
    refine Finset.sum_congr rfl fun μ _ => by ring
  have hs5 : (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν *
      ((if μ = ν then eta4 μ else 0) *
        ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))) =
      minkKDivTrace k h - minkNormSq k * (minkTrace h) ^ 2 := by
    set C : ℝ := (∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h
    have hrow : ∀ μ : Fin 4,
        (∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * ((if μ = ν then eta4 μ else 0) * C)) =
        eta4 μ * h μ μ * C := by
      intro μ
      rw [Finset.sum_eq_single μ]
      · simp only [↓reduceIte]
        have he := eta4_sq μ
        calc eta4 μ * eta4 μ * h μ μ * (eta4 μ * C)
            = (eta4 μ * eta4 μ) * (eta4 μ * h μ μ * C) := by ring
          _ = eta4 μ * h μ μ * C := by rw [he, one_mul]
      · intro ν _ hne; simp [hne.symm]
      · intro hm; exact absurd (Finset.mem_univ μ) hm
    simp_rw [hrow, ← Finset.sum_mul]
    change minkTrace h * C = minkKDivTrace k h - minkNormSq k * (minkTrace h) ^ 2
    simp only [C, minkKDivTrace]
    ring
  unfold linEinsteinAction
  have hsplit :
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * linEinstein2 k h μ ν) =
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (minkNormSq k * h μ ν)) -
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k μ * minkDiv k h ν)) -
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k ν * minkDiv k h μ)) +
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * (k μ * k ν * minkTrace h)) +
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν *
        ((if μ = ν then eta4 μ else 0) *
          ((∑ α : Fin 4, eta4 α * k α * minkDiv k h α) - minkNormSq k * minkTrace h))) := by
    simp only [linEinstein2, Matrix.of_apply, mul_add, mul_sub, Finset.sum_add_distrib,
      Finset.sum_sub_distrib]
  rw [hsplit, hs1, hs2, hs3, hs4, hs5]
  ring

/-- Exact invariance of `Module 37`'s `linEinsteinAction` under arbitrary linearized diffeomorphisms
`h ↦ h + gaugePert k ξ` (symmetric `h`). -/
lemma linEinsteinAction_add_gaugePert (k ξ : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ)
    (hsym : hᵀ = h) :
    linEinsteinAction k (h + gaugePert k ξ) = linEinsteinAction k h := by
  have hGlin : ∀ (A B : Matrix (Fin 4) (Fin 4) ℝ),
      linEinstein2 k (A + B) = linEinstein2 k A + linEinstein2 k B := by
    intro A B
    ext μ ν
    simp only [linEinstein2, Matrix.of_apply, Matrix.add_apply, minkDiv, minkTrace,
      Fin.sum_univ_four, eta4]
    ring
  have hGgauge : linEinstein2 k (gaugePert k ξ) = 0 :=
    (linEinstein2_symmetry_gauge_invariance_and_bianchi.2.1 k ξ).2
  have hGsum : linEinstein2 k (h + gaugePert k ξ) = linEinstein2 k h := by
    rw [hGlin, hGgauge, add_zero]
  have hGsym : (linEinstein2 k h)ᵀ = linEinstein2 k h :=
    linEinstein2_symmetry_gauge_invariance_and_bianchi.1 k h hsym
  have hBianchi : ∀ ν : Fin 4, ∑ μ : Fin 4, eta4 μ * k μ * linEinstein2 k h μ ν = 0 :=
    linEinstein2_symmetry_gauge_invariance_and_bianchi.2.2 k h hsym
  have hcross :
      (∑ μ : Fin 4, ∑ ν : Fin 4,
        eta4 μ * eta4 ν * gaugePert k ξ μ ν * linEinstein2 k h μ ν) = 0 := by
    have hsplit :
        (∑ μ : Fin 4, ∑ ν : Fin 4,
          eta4 μ * eta4 ν * gaugePert k ξ μ ν * linEinstein2 k h μ ν) =
        (∑ ν : Fin 4, eta4 ν * ξ ν * (∑ μ : Fin 4, eta4 μ * k μ * linEinstein2 k h μ ν)) +
        (∑ μ : Fin 4, eta4 μ * ξ μ * (∑ ν : Fin 4, eta4 ν * k ν * linEinstein2 k h ν μ)) := by
      have hGμν : ∀ μ ν : Fin 4, linEinstein2 k h μ ν = linEinstein2 k h ν μ := by
        intro μ ν
        simpa [Matrix.transpose_apply] using congrFun (congrFun hGsym ν) μ
      calc
        (∑ μ : Fin 4, ∑ ν : Fin 4,
            eta4 μ * eta4 ν * gaugePert k ξ μ ν * linEinstein2 k h μ ν)
          = (∑ μ : Fin 4, ∑ ν : Fin 4,
              eta4 μ * eta4 ν * (k μ * ξ ν) * linEinstein2 k h μ ν) +
            (∑ μ : Fin 4, ∑ ν : Fin 4,
              eta4 μ * eta4 ν * (k ν * ξ μ) * linEinstein2 k h μ ν) := by
            simp only [gaugePert, Matrix.of_apply, mul_add, add_mul, Finset.sum_add_distrib]
        _ = (∑ ν : Fin 4, eta4 ν * ξ ν * (∑ μ : Fin 4, eta4 μ * k μ * linEinstein2 k h μ ν)) +
            (∑ μ : Fin 4, eta4 μ * ξ μ * (∑ ν : Fin 4, eta4 ν * k ν * linEinstein2 k h ν μ)) := by
            congr 1
            · rw [Finset.sum_comm]
              refine Finset.sum_congr rfl fun ν _ => ?_
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun μ _ => by ring
            · refine Finset.sum_congr rfl fun μ _ => ?_
              rw [Finset.mul_sum]
              refine Finset.sum_congr rfl fun ν _ => ?_
              rw [hGμν μ ν]; ring
    rw [hsplit]
    simp [hBianchi]
  unfold linEinsteinAction
  rw [hGsum]
  have hexp :
      (∑ μ : Fin 4, ∑ ν : Fin 4,
        eta4 μ * eta4 ν * (h + gaugePert k ξ) μ ν * linEinstein2 k h μ ν) =
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * h μ ν * linEinstein2 k h μ ν) +
      (∑ μ : Fin 4, ∑ ν : Fin 4, eta4 μ * eta4 ν * gaugePert k ξ μ ν * linEinstein2 k h μ ν) := by
    simp only [Matrix.add_apply, mul_add, add_mul, Finset.sum_add_distrib]
  rw [hexp, hcross, add_zero]

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Certifies the complete linearized shear-free fluid spin-2 uniqueness and vDVZ / PPN `γ` trichotomy:
- **(1A) Zero-Momentum Shear-Freeness:** Vanishing at `k = 0` on all symmetric `h` holds **iff**
  `m₁Sq = 0 ∧ m₂Sq = 0`;
- **(1B) Exact Uniqueness of Linearized Einstein–Hilbert:** Linearized diffeomorphism invariance
  `L(k, h + gaugePert k ξ) = L(k, h)` for ALL symmetric `h` and ALL `k, ξ` holds **iff**
  `(c₂, c₃, c₄, m₁Sq, m₂Sq) = (-2 c₁, 2 c₁, -c₁, 0, 0)`, uniquely recovering
  `c₁ * linEinsteinAction k h` (and `linEinsteinLagrangian κ k h` at `c₁ = -(κ / 4)`);
- **(1C) Exact 3-Way PPN `γ` & vDVZ Discontinuity Trichotomy:**
  - Exact Fierz–Pauli cancellation of `X²`:
    `fierzPauliMassQuad (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) = 24 Φ Ψ - 24 Ψ² - 8 Φ X + 16 Ψ X`
    (`X = q² E`), while `linEinsteinLagrangian` is identically independent of `E`;
  - **Massive Fierz–Pauli (`mSq > 0`):** Exact variational stationarity forces **`Ψ = (1/2) Φ`
    (`γ_vDVZ = 1/2` for EVERY `m² > 0`, non-vanishing vDVZ discontinuity!)**,
    `-3 κ (q² + m²) Φ = ρ`, and `Φ + Ψ = (3/2) Φ`;
  - **Massless Shear-Free Fluid (`mSq = 0`):** `E` decouples (`∂_E L_FP ≡ 0`), stationarity forces
    **`Ψ = Φ` (`γ_PPN = +1`)**, `-4 κ q² Φ = ρ`, and `Φ + Ψ = 2 Φ`;
  - **ADM Optical Index (`1 + γ`):** `HasDerivAt (fun Φ => admOpticalIndex Φ (γ * Φ)) (-(1 + γ)) 0`,
    giving exact `1 < 3/2 < 2` separation across Scalar (`γ = 0`), vDVZ (`γ = 1/2`), and Fluid GR
    (`γ = +1`). -/
theorem shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy :
    -- (1A) Zero-momentum shear-free fluid criterion
    (∀ (c₁ c₂ c₃ c₄ m₁Sq m₂Sq : ℝ),
      (∀ h : Matrix (Fin 4) (Fin 4) ℝ, hᵀ = h →
        genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq 0 h = 0) ↔
      (m₁Sq = 0 ∧ m₂Sq = 0)) ∧
    -- (1B) Exact uniqueness of linearized Einstein–Hilbert from diffeomorphism invariance
    (∀ (c₁ c₂ c₃ c₄ m₁Sq m₂Sq : ℝ),
      (∀ (k ξ : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
        genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k (h + gaugePert k ξ) =
          genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k h) ↔
      (c₂ = -2 * c₁ ∧ c₃ = 2 * c₁ ∧ c₄ = -c₁ ∧ m₁Sq = 0 ∧ m₂Sq = 0)) ∧
    (∀ (c₁ : ℝ) (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      genQuadTensorLagrangian c₁ (-2 * c₁) (2 * c₁) (-c₁) 0 0 k h =
        c₁ * linEinsteinAction k h) ∧
    -- (1C) Exact Fierz–Pauli static Lagrangian, vDVZ γ = 1/2 vs Fluid GR γ = +1 & optical index
    (∀ (κ mSq q₁ q₂ q₃ ρ Φ Ψ E : ℝ),
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq : ℝ := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let X : ℝ := qSq * E
      let h := staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E
      hᵀ = h ∧
      fierzPauliMassQuad h = 24 * Φ * Ψ - 24 * Ψ ^ 2 - 8 * Φ * X + 16 * Ψ * X ∧
      fierzPauliLagrangian κ mSq k h + (1 / 2 : ℝ) * ρ * h 0 0 =
        -2 * κ * qSq * (2 * Φ * Ψ - Ψ ^ 2) -
        (κ / 4) * mSq * (24 * Φ * Ψ - 24 * Ψ ^ 2 - 8 * Φ * X + 16 * Ψ * X) - ρ * Φ) ∧
    (∀ (κ mSq q₁ q₂ q₃ ρ Φ Ψ E : ℝ),
      0 < κ → 0 < mSq → 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq : ℝ := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let L_FP := fun φ ψ e =>
        fierzPauliLagrangian κ mSq k (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) 0 0
      HasDerivAt (fun e => L_FP Φ Ψ e) (2 * κ * mSq * qSq * (Φ - 2 * Ψ)) E ∧
      HasDerivAt (fun ψ => L_FP Φ ψ E)
        (-4 * κ * qSq * (Φ - Ψ) - 6 * κ * mSq * Φ + 12 * κ * mSq * Ψ - 4 * κ * mSq * qSq * E) Ψ ∧
      HasDerivAt (fun φ => L_FP φ Ψ E)
        (-4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ) Φ ∧
      ((2 * κ * mSq * qSq * (Φ - 2 * Ψ) = 0 ∧
        -4 * κ * qSq * (Φ - Ψ) - 6 * κ * mSq * Φ + 12 * κ * mSq * Ψ - 4 * κ * mSq * qSq * E = 0 ∧
        -4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ = 0) ↔
       (Ψ = (1 / 2 : ℝ) * Φ ∧
        2 * mSq * E = -Φ ∧
        -3 * κ * (qSq + mSq) * Φ = ρ ∧
        Φ + Ψ = (3 / 2 : ℝ) * Φ))) ∧
    (∀ (κ q₁ q₂ q₃ ρ Φ Ψ E : ℝ),
      0 < κ → 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq : ℝ := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let L_fl := fun φ ψ e =>
        fierzPauliLagrangian κ 0 k (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) 0 0
      HasDerivAt (fun e => L_fl Φ Ψ e) 0 E ∧
      HasDerivAt (fun ψ => L_fl Φ ψ E) (-4 * κ * qSq * (Φ - Ψ)) Ψ ∧
      HasDerivAt (fun φ => L_fl φ Ψ E) (-4 * κ * qSq * Ψ - ρ) Φ ∧
      ((-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
       (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ))) ∧
    (∀ (γ : ℝ),
      HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ (γ * Φ)) (-(1 + γ)) 0) := by
  have huniq_eq : ∀ (c₁ : ℝ) (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      genQuadTensorLagrangian c₁ (-2 * c₁) (2 * c₁) (-c₁) 0 0 k h =
        c₁ * linEinsteinAction k h := by
    intro c₁ k h hsym
    rw [linEinsteinAction_eq_four_invariants k h hsym, genQuadTensorLagrangian]
    ring
  have hfp_eval : ∀ (κ mSq q₁ q₂ q₃ ρ Φ Ψ E : ℝ),
      let k : Fin 4 → ℝ := ![0, q₁, q₂, q₃]
      let qSq : ℝ := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
      let X : ℝ := qSq * E
      let h := staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E
      hᵀ = h ∧
      fierzPauliMassQuad h = 24 * Φ * Ψ - 24 * Ψ ^ 2 - 8 * Φ * X + 16 * Ψ * X ∧
      fierzPauliLagrangian κ mSq k h + (1 / 2 : ℝ) * ρ * h 0 0 =
        -2 * κ * qSq * (2 * Φ * Ψ - Ψ ^ 2) -
        (κ / 4) * mSq * (24 * Φ * Ψ - 24 * Ψ ^ 2 - 8 * Φ * X + 16 * Ψ * X) - ρ * Φ := by
    intro κ mSq q₁ q₂ q₃ ρ Φ Ψ E
    dsimp only
    have hsym_ng : (newtonianGaugePert Φ Ψ)ᵀ = newtonianGaugePert Φ Ψ := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [newtonianGaugePert]
    have hsym_g : (gaugePert ![0, q₁, q₂, q₃] ![0, q₁ * E, q₂ * E, q₃ * E])ᵀ =
        gaugePert ![0, q₁, q₂, q₃] ![0, q₁ * E, q₂ * E, q₃ * E] :=
      (linEinstein2_symmetry_gauge_invariance_and_bianchi.2.1 _ _).1
    have hsym : (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E)ᵀ = staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E := by
      rw [staticFierzPauliPert, Matrix.transpose_add, hsym_ng, hsym_g]
    have hmass : fierzPauliMassQuad (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) =
        24 * Φ * Ψ - 24 * Ψ ^ 2 - 8 * Φ * ((q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * E) +
        16 * Ψ * ((q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * E) := by
      have htr : minkTrace (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) =
          2 * Φ - 6 * Ψ + 2 * (q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * E := by
        rw [minkTrace, Fin.sum_univ_four]
        simp [staticFierzPauliPert, newtonianGaugePert, gaugePert, eta4]
        ring
      have hn0 : (∑ ν : Fin 4, eta4 0 * eta4 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 0 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 0 ν) = 4 * Φ ^ 2 := by
        rw [Fin.sum_univ_four]
        simp [staticFierzPauliPert, newtonianGaugePert, gaugePert, eta4]
        ring
      have hn1 : (∑ ν : Fin 4, eta4 1 * eta4 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 1 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 1 ν) =
          (-2 * Ψ + 2 * q₁ ^ 2 * E) ^ 2 + (2 * q₁ * q₂ * E) ^ 2 + (2 * q₁ * q₃ * E) ^ 2 := by
        rw [Fin.sum_univ_four]
        simp [staticFierzPauliPert, newtonianGaugePert, gaugePert, eta4]
        ring
      have hn2 : (∑ ν : Fin 4, eta4 2 * eta4 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 2 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 2 ν) =
          (2 * q₂ * q₁ * E) ^ 2 + (-2 * Ψ + 2 * q₂ ^ 2 * E) ^ 2 + (2 * q₂ * q₃ * E) ^ 2 := by
        rw [Fin.sum_univ_four]
        simp [staticFierzPauliPert, newtonianGaugePert, gaugePert, eta4]
        ring
      have hn3 : (∑ ν : Fin 4, eta4 3 * eta4 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 3 ν *
            staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E 3 ν) =
          (2 * q₃ * q₁ * E) ^ 2 + (2 * q₃ * q₂ * E) ^ 2 + (-2 * Ψ + 2 * q₃ ^ 2 * E) ^ 2 := by
        rw [Fin.sum_univ_four]
        simp [staticFierzPauliPert, newtonianGaugePert, gaugePert, eta4]
        ring
      have hsq : hNormSq (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) =
          4 * Φ ^ 2 +
          ((-2 * Ψ + 2 * q₁ ^ 2 * E) ^ 2 + (2 * q₁ * q₂ * E) ^ 2 + (2 * q₁ * q₃ * E) ^ 2) +
          ((2 * q₂ * q₁ * E) ^ 2 + (-2 * Ψ + 2 * q₂ ^ 2 * E) ^ 2 + (2 * q₂ * q₃ * E) ^ 2) +
          ((2 * q₃ * q₁ * E) ^ 2 + (2 * q₃ * q₂ * E) ^ 2 + (-2 * Ψ + 2 * q₃ ^ 2 * E) ^ 2) := by
        rw [hNormSq, Fin.sum_univ_four, hn0, hn1, hn2, hn3]
      rw [fierzPauliMassQuad, hsq, htr]
      ring
    have hact : linEinsteinAction ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) =
        8 * (q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) * (2 * Φ * Ψ - Ψ ^ 2) := by
      rw [staticFierzPauliPert, linEinsteinAction_add_gaugePert _ _ _ hsym_ng]
      exact (linearized_einstein_ppn_gamma_one_and_massless_tt.1 q₁ q₂ q₃ Φ Ψ).2.2
    have h00 : (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ E) 0 0 = -2 * Φ := by
      simp [staticFierzPauliPert, newtonianGaugePert, gaugePert]
    refine ⟨hsym, hmass, ?_⟩
    rw [fierzPauliLagrangian, linEinsteinLagrangian, hact, hmass, h00]
    ring
  refine ⟨?_, ?_, huniq_eq, hfp_eval, ?_, ?_, ?_⟩
  · -- (1A) Zero-momentum fluid shear-freeness
    intro c₁ c₂ c₃ c₄ m₁Sq m₂Sq
    constructor
    · intro hzero
      have htt_sym : (ttWavePert 1 0)ᵀ = ttWavePert 1 0 := by
        ext i j; fin_cases i <;> fin_cases j <;> simp [ttWavePert]
      have h1 := hzero (ttWavePert 1 0) htt_sym
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv,
        hNormSq, minkTrace, ttWavePert, eta4, Fin.sum_univ_four] at h1
      have hm1 : m₁Sq = 0 := by linarith
      have hid_sym : (1 : Matrix (Fin 4) (Fin 4) ℝ)ᵀ = 1 := Matrix.transpose_one
      have h2 := hzero 1 hid_sym
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv,
        hNormSq, minkTrace, eta4, Fin.sum_univ_four] at h2
      have hm2 : m₂Sq = 0 := by linarith
      exact ⟨hm1, hm2⟩
    · rintro ⟨rfl, rfl⟩ h _
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv]
  · -- (1B) Exact uniqueness from linearized diffeomorphism invariance
    intro c₁ c₂ c₃ c₄ m₁Sq m₂Sq
    constructor
    · intro hinv
      have h0sym : (0 : Matrix (Fin 4) (Fin 4) ℝ)ᵀ = 0 := Matrix.transpose_zero
      have hpg : ∀ (k ξ : Fin 4 → ℝ),
          genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k (gaugePert k ξ) = 0 := by
        intro k ξ
        have h := hinv k ξ 0 h0sym
        rw [zero_add] at h
        have hz : genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k 0 = 0 := by
          simp [genQuadTensorLagrangian, hNormSq, minkDivNormSq, minkKDivTrace, minkDiv, minkTrace]
        rw [hz] at h
        exact h
      -- Probe 1: transverse gauge perturbation k = (0,0,0,t), ξ = (0,1,0,0) at t = 1 and t = 2
      have ht1 := hpg ![0, 0, 0, 1] ![0, 1, 0, 0]
      have ht2 := hpg ![0, 0, 0, 2] ![0, 1, 0, 0]
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv,
        hNormSq, minkTrace, gaugePert, eta4, Fin.sum_univ_four] at ht1 ht2
      have hc2 : c₂ = -2 * c₁ := by linarith
      have hm1 : m₁Sq = 0 := by linarith
      -- Probe 2: longitudinal gauge perturbation k = (0,0,0,t), ξ = (0,0,0,1) at t = 1 and t = 2
      have hl1 := hpg ![0, 0, 0, 1] ![0, 0, 0, 1]
      have hl2 := hpg ![0, 0, 0, 2] ![0, 0, 0, 1]
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv,
        hNormSq, minkTrace, gaugePert, eta4, Fin.sum_univ_four] at hl1 hl2
      have hm2 : m₂Sq = 0 := by linarith
      have hsumc : c₁ + c₂ + c₃ + c₄ = 0 := by linarith
      -- Probe 3: non-gauge background h = diag(0, 1, 1, 0) + longitudinal gauge k = ξ = (0,0,0,1)
      let hbg : Matrix (Fin 4) (Fin 4) ℝ := !![0, 0, 0, 0; 0, 1, 0, 0; 0, 0, 1, 0; 0, 0, 0, 0]
      have hbg_sym : hbgᵀ = hbg := by
        ext i j; fin_cases i <;> fin_cases j <;> simp [hbg]
      have hcross := hinv ![0, 0, 0, 1] ![0, 0, 0, 1] hbg hbg_sym
      simp [genQuadTensorLagrangian, minkNormSq, minkDivNormSq, minkKDivTrace, minkDiv,
        hNormSq, minkTrace, gaugePert, hbg, eta4, Fin.sum_univ_four] at hcross
      have hc4 : c₄ = -c₁ := by linarith [hsumc, hc2, hcross, hm1, hm2]
      have hc3 : c₃ = 2 * c₁ := by linarith [hsumc, hc2, hc4]
      exact ⟨hc2, hc3, hc4, hm1, hm2⟩
    · rintro ⟨rfl, rfl, rfl, rfl, rfl⟩ k ξ h hsym
      have hsum_sym : (h + gaugePert k ξ)ᵀ = h + gaugePert k ξ := by
        rw [Matrix.transpose_add, hsym, (linEinstein2_symmetry_gauge_invariance_and_bianchi.2.1 k ξ).1]
      rw [huniq_eq c₁ k (h + gaugePert k ξ) hsum_sym, huniq_eq c₁ k h hsym,
        linEinsteinAction_add_gaugePert k ξ h hsym]
  · -- (1C-i) Massive Fierz–Pauli (m² > 0): exact vDVZ discontinuity γ = 1/2
    intro κ mSq q₁ q₂ q₃ ρ Φ Ψ E hκ hm hq
    dsimp only
    set qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
    have hL : ∀ φ ψ e : ℝ,
        fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) 0 0 =
        -2 * κ * qSq * (2 * φ * ψ - ψ ^ 2) -
        (κ / 4) * mSq * (24 * φ * ψ - 24 * ψ ^ 2 - 8 * φ * (qSq * e) + 16 * ψ * (qSq * e)) -
        ρ * φ := fun φ ψ e => (hfp_eval κ mSq q₁ q₂ q₃ ρ φ ψ e).2.2
    have hdE : HasDerivAt
        (fun e => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) 0 0)
        (2 * κ * mSq * qSq * (Φ - 2 * Ψ)) E := by
      have hfn : (fun e => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) 0 0) =
          fun e => (2 * κ * mSq * qSq * (Φ - 2 * Ψ)) * e +
            (-2 * κ * qSq * (2 * Φ * Ψ - Ψ ^ 2) -
             (κ / 4) * mSq * (24 * Φ * Ψ - 24 * Ψ ^ 2) - ρ * Φ) := by
        ext e; rw [hL Φ Ψ e]; ring
      rw [hfn]
      have h1 := ((hasDerivAt_id E).const_mul (2 * κ * mSq * qSq * (Φ - 2 * Ψ))).add
        (hasDerivAt_const E (-2 * κ * qSq * (2 * Φ * Ψ - Ψ ^ 2) -
          (κ / 4) * mSq * (24 * Φ * Ψ - 24 * Ψ ^ 2) - ρ * Φ))
      convert h1 using 1; ring
    have hdΨ : HasDerivAt
        (fun ψ => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) 0 0)
        (-4 * κ * qSq * (Φ - Ψ) - 6 * κ * mSq * Φ + 12 * κ * mSq * Ψ - 4 * κ * mSq * qSq * E) Ψ := by
      have hfn : (fun ψ => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) 0 0) =
          fun ψ => (2 * κ * qSq + 6 * κ * mSq) * ψ ^ 2 +
            (-4 * κ * qSq * Φ - 6 * κ * mSq * Φ - 4 * κ * mSq * qSq * E) * ψ +
            (2 * κ * mSq * Φ * qSq * E - ρ * Φ) := by
        ext ψ; rw [hL Φ ψ E]; ring
      rw [hfn]
      have h1 := (hasDerivAt_pow 2 Ψ).const_mul (2 * κ * qSq + 6 * κ * mSq)
      have h2 := (hasDerivAt_id Ψ).const_mul (-4 * κ * qSq * Φ - 6 * κ * mSq * Φ - 4 * κ * mSq * qSq * E)
      have h3 := (h1.add h2).add (hasDerivAt_const Ψ (2 * κ * mSq * Φ * qSq * E - ρ * Φ))
      convert h3 using 1
      norm_num; ring
    have hdΦ : HasDerivAt
        (fun φ => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) 0 0)
        (-4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ) Φ := by
      have hfn : (fun φ => fierzPauliLagrangian κ mSq ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) 0 0) =
          fun φ => (-4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ) * φ +
            (2 * κ * qSq * Ψ ^ 2 + 6 * κ * mSq * Ψ ^ 2 - 4 * κ * mSq * Ψ * qSq * E) := by
        ext φ; rw [hL φ Ψ E]; ring
      rw [hfn]
      have h1 := ((hasDerivAt_id Φ).const_mul
        (-4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ)).add
        (hasDerivAt_const Φ (2 * κ * qSq * Ψ ^ 2 + 6 * κ * mSq * Ψ ^ 2 - 4 * κ * mSq * Ψ * qSq * E))
      convert h1 using 1; ring
    have hiff :
        (2 * κ * mSq * qSq * (Φ - 2 * Ψ) = 0 ∧
         -4 * κ * qSq * (Φ - Ψ) - 6 * κ * mSq * Φ + 12 * κ * mSq * Ψ - 4 * κ * mSq * qSq * E = 0 ∧
         -4 * κ * qSq * Ψ - 6 * κ * mSq * Ψ + 2 * κ * mSq * qSq * E - ρ = 0) ↔
        (Ψ = (1 / 2 : ℝ) * Φ ∧ 2 * mSq * E = -Φ ∧ -3 * κ * (qSq + mSq) * Φ = ρ ∧
         Φ + Ψ = (3 / 2 : ℝ) * Φ) := by
      have hpos1 : 0 < 2 * κ * mSq * qSq := by positivity
      have hpos2 : 0 < 2 * κ * qSq := by positivity
      constructor
      · rintro ⟨he1, he2, he3⟩
        have hΨ_sub : Φ - 2 * Ψ = 0 := (mul_eq_zero.mp he1).resolve_left hpos1.ne'
        have hΨ : Ψ = (1 / 2 : ℝ) * Φ := by linarith
        rw [hΨ] at he2 he3
        have hE_fac : 2 * κ * qSq * (2 * mSq * E + Φ) = 0 := by linarith
        have hE_sum : 2 * mSq * E + Φ = 0 := (mul_eq_zero.mp hE_fac).resolve_left hpos2.ne'
        have hE : 2 * mSq * E = -Φ := by linarith
        have h2mE : 2 * κ * mSq * qSq * E = -κ * qSq * Φ := by
          have : 2 * κ * mSq * qSq * E = κ * qSq * (2 * mSq * E) := by ring
          rw [this, hE]; ring
        have hpoi : -3 * κ * (qSq + mSq) * Φ = ρ := by linarith [h2mE, he3]
        exact ⟨hΨ, hE, hpoi, by linarith⟩
      · rintro ⟨hΨ, hE, hpoi, _⟩
        rw [hΨ]
        have h2mE : 2 * κ * mSq * qSq * E = -κ * qSq * Φ := by
          have : 2 * κ * mSq * qSq * E = κ * qSq * (2 * mSq * E) := by ring
          rw [this, hE]; ring
        refine ⟨by ring, by linarith [h2mE], by linarith [h2mE, hpoi]⟩
    exact ⟨hdE, hdΨ, hdΦ, hiff⟩
  · -- (1C-ii) Massless shear-free fluid (m² = 0): exact γ_PPN = +1
    intro κ q₁ q₂ q₃ ρ Φ Ψ E hκ hq
    dsimp only
    set qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
    have hL : ∀ φ ψ e : ℝ,
        fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ ψ e) 0 0 =
        -2 * κ * qSq * (2 * φ * ψ - ψ ^ 2) - ρ * φ := by
      intro φ ψ e
      have h := (hfp_eval κ 0 q₁ q₂ q₃ ρ φ ψ e).2.2
      simpa using h
    have hdE : HasDerivAt
        (fun e => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) 0 0) 0 E := by
      have hfn : (fun e => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ Ψ e) 0 0) =
          fun _ => -2 * κ * qSq * (2 * Φ * Ψ - Ψ ^ 2) - ρ * Φ := by
        ext e; exact hL Φ Ψ e
      rw [hfn]
      exact hasDerivAt_const E _
    have hdΨ : HasDerivAt
        (fun ψ => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) 0 0)
        (-4 * κ * qSq * (Φ - Ψ)) Ψ := by
      have hfn : (fun ψ => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ Φ ψ E) 0 0) =
          fun ψ => (2 * κ * qSq) * ψ ^ 2 + (-4 * κ * qSq * Φ) * ψ + (-ρ * Φ) := by
        ext ψ; rw [hL Φ ψ E]; ring
      rw [hfn]
      have h1 := (hasDerivAt_pow 2 Ψ).const_mul (2 * κ * qSq)
      have h2 := (hasDerivAt_id Ψ).const_mul (-4 * κ * qSq * Φ)
      have h3 := (h1.add h2).add (hasDerivAt_const Ψ (-ρ * Φ))
      convert h3 using 1
      norm_num; ring
    have hdΦ : HasDerivAt
        (fun φ => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃] (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) 0 0)
        (-4 * κ * qSq * Ψ - ρ) Φ := by
      have hfn : (fun φ => fierzPauliLagrangian κ 0 ![0, q₁, q₂, q₃]
            (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) +
          (1 / 2 : ℝ) * ρ * (staticFierzPauliPert q₁ q₂ q₃ φ Ψ E) 0 0) =
          fun φ => (-4 * κ * qSq * Ψ - ρ) * φ + 2 * κ * qSq * Ψ ^ 2 := by
        ext φ; rw [hL φ Ψ E]; ring
      rw [hfn]
      have h1 := ((hasDerivAt_id Φ).const_mul (-4 * κ * qSq * Ψ - ρ)).add
        (hasDerivAt_const Φ (2 * κ * qSq * Ψ ^ 2))
      convert h1 using 1; ring
    have hiff : (-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
        (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ) := by
      have hneg : -4 * κ * qSq ≠ 0 := by nlinarith
      constructor
      · rintro ⟨h1, h2⟩
        have hsub : Φ - Ψ = 0 := (mul_eq_zero.mp h1).resolve_left hneg
        have hpe : Ψ = Φ := by linarith
        exact ⟨hpe, by rw [← hpe]; linarith, by linarith⟩
      · rintro ⟨hpe, hpoi, _⟩
        rw [hpe]
        exact ⟨by ring, by linarith⟩
    exact ⟨hdE, hdΨ, hdΦ, hiff⟩
  · -- (1C-iii) ADM optical refractive index derivative -(1 + γ) at Φ = 0
    intro γ
    have hfn : (fun Φ : ℝ => admOpticalIndex Φ (γ * Φ)) = fun Φ : ℝ => Real.exp (-(1 + γ) * Φ) := by
      ext Φ; unfold admOpticalIndex; congr 1; ring
    rw [hfn]
    have hlin : HasDerivAt (fun Φ : ℝ => -(1 + γ) * Φ) (-(1 + γ)) 0 := by
      simpa using (hasDerivAt_id (0 : ℝ)).const_mul (-(1 + γ))
    have hexp := hlin.exp
    simpa using hexp

end Part1UniquenessAndVDVZ

/-! ##########################################################################################
    PART 2 — FCC-NNN SPIN-2 POLARIZATION ROTATION & IN-SILICO LIGO TIDAL STRAIN LAW
    (`root := .mathematics`)
    ########################################################################################## -/

section Part2Spin2AndLIGO

/-- 3D spatial inverse-metric stiffness matrix for a `z`-propagating TT gravitational wave
`(h_+, h_×)` plus isotropic spatial potential `Ψ`, built directly on `Module 37`'s `spin2Basis`. -/
def ttSpatialInvMetric (c₀Sq Ψ hp hc : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  (c₀Sq * (1 + 2 * Ψ)) • (1 : Matrix (Fin 3) (Fin 3) ℝ) +
  (c₀Sq * hp) • spin2Basis 0 +
  (c₀Sq * hc) • spin2Basis 2

/-- Rotation matrix `R_z(θ)` by angle `θ` around the `z`-axis in `ℝ³`. -/
def rotZ (θ : ℝ) : Matrix (Fin 3) (Fin 3) ℝ :=
  !![Real.cos θ, -Real.sin θ, 0;
     Real.sin θ,  Real.cos θ, 0;
     0,           0,          1]

/-- Unit interferometer arm vectors along `x`, `y`, `+45°`, and `-45°` in the `(x, y)` plane. -/
def ligoArmX : Fin 3 → ℝ := ![1, 0, 0]
def ligoArmY : Fin 3 → ℝ := ![0, 1, 0]
def ligoArmP45 : Fin 3 → ℝ := ![1 / Real.sqrt 2, 1 / Real.sqrt 2, 0]
def ligoArmM45 : Fin 3 → ℝ := ![1 / Real.sqrt 2, -(1 / Real.sqrt 2), 0]

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Certifies the exact 6-NNN FCC realization, spin-2 rotation law, and in-silico LIGO perpendicular-arm
tidal strain separation directly through `Module 37`'s `nnnMetricTensor` and `nnnWeightsOfSym`:
- **(2A) Exact Closed-Form 6-NNN Realization & Positive-Weight Stability Cone:**
  Every `ttSpatialInvMetric c₀Sq Ψ hp hc` is symmetric, reconstructed identically by
  `nnnMetricTensor (nnnWeightsOfSym M) = M`, has closed-form weights `c₀Sq (1 + 2Ψ ± 2 hp)/16`
  and `c₀Sq (1 + 2Ψ ± 2 hc)/16`, and stays strictly inside the positive-weight ghost-free FCC cone
  `∀ m, 0 < nnnWeightsOfSym M m` **iff** `2 |hp| < 1 + 2 Ψ ∧ 2 |hc| < 1 + 2 Ψ` (for `c₀Sq > 0`);
- **(2B) Exact `SO(2)` Spin-2 Rotation Law:** `rotZ θ` is orthogonal and transforms
  `hp e_+ + hc e_×` with exact double-angle harmonic `2 θ` — proving exact `45°` (`π/4`) swap
  `e_+ ↦ e_×, e_× ↦ -e_+`, exact `90°` (`π/2`) sign flip `e_+ ↦ -e_+, e_× ↦ -e_×`, and exact
  `180°` (`π`) spin-2 invariance;
- **(2C) Exact In-Silico LIGO Perpendicular-Arm Differential Speed & Zero-Cross-Talk Law:**
  For `M := nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc))`, proves:
  `c_x² - c_y² = 2 c₀Sq hp` (zero `Ψ`, zero `hc` cross-talk),
  `c_{+45}² - c_{-45}² = 2 c₀Sq hc` (zero `Ψ`, zero `hp` cross-talk), and identically `0`
  differential strain on any isotropic scalar-only perturbation (`hp = 0, hc = 0`). -/
theorem fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law :
    -- (2A) Exact 6-NNN weights & positive-weight cone characterization
    (∀ (c₀Sq Ψ hp hc : ℝ),
      let M := ttSpatialInvMetric c₀Sq Ψ hp hc
      let J := nnnWeightsOfSym M
      Mᵀ = M ∧
      nnnMetricTensor J = M ∧
      J 0 = c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 ∧
      J 1 = c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 ∧
      J 2 = c₀Sq * (1 + 2 * Ψ + 2 * hc) / 16 ∧
      J 3 = c₀Sq * (1 + 2 * Ψ - 2 * hc) / 16 ∧
      J 4 = c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 ∧
      J 5 = c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 ∧
      (0 < c₀Sq → ((∀ m : Fin 6, 0 < J m) ↔
        2 * |hp| < 1 + 2 * Ψ ∧ 2 * |hc| < 1 + 2 * Ψ))) ∧
    -- (2B) Exact SO(2) spin-2 double-angle rotation, 45° swap, 90° sign flip & 180° invariance
    (∀ (θ hp hc : ℝ),
      rotZ θ * (rotZ θ)ᵀ = 1 ∧
      rotZ θ * (hp • spin2Basis 0 + hc • spin2Basis 2) * (rotZ θ)ᵀ =
        (hp * Real.cos (2 * θ) - hc * Real.sin (2 * θ)) • spin2Basis 0 +
        (hp * Real.sin (2 * θ) + hc * Real.cos (2 * θ)) • spin2Basis 2) ∧
    (rotZ (Real.pi / 4) * spin2Basis 0 * (rotZ (Real.pi / 4))ᵀ = spin2Basis 2 ∧
     rotZ (Real.pi / 4) * spin2Basis 2 * (rotZ (Real.pi / 4))ᵀ = -spin2Basis 0 ∧
     rotZ (Real.pi / 2) * spin2Basis 0 * (rotZ (Real.pi / 2))ᵀ = -spin2Basis 0 ∧
     rotZ (Real.pi / 2) * spin2Basis 2 * (rotZ (Real.pi / 2))ᵀ = -spin2Basis 2 ∧
     ∀ hp hc : ℝ,
       rotZ Real.pi * (hp • spin2Basis 0 + hc • spin2Basis 2) * (rotZ Real.pi)ᵀ =
         hp • spin2Basis 0 + hc • spin2Basis 2) ∧
    -- (2C) Exact LIGO perpendicular-arm differential speeds & zero cross-talk / scalar null
    (∀ (c₀Sq Ψ hp hc : ℝ),
      let M := nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc))
      dotProduct ligoArmX (M *ᵥ ligoArmX) = c₀Sq * (1 + 2 * Ψ + hp) ∧
      dotProduct ligoArmY (M *ᵥ ligoArmY) = c₀Sq * (1 + 2 * Ψ - hp) ∧
      dotProduct ligoArmP45 (M *ᵥ ligoArmP45) = c₀Sq * (1 + 2 * Ψ + hc) ∧
      dotProduct ligoArmM45 (M *ᵥ ligoArmM45) = c₀Sq * (1 + 2 * Ψ - hc) ∧
      dotProduct ligoArmX (M *ᵥ ligoArmX) - dotProduct ligoArmY (M *ᵥ ligoArmY) = 2 * c₀Sq * hp ∧
      dotProduct ligoArmP45 (M *ᵥ ligoArmP45) - dotProduct ligoArmM45 (M *ᵥ ligoArmM45) =
        2 * c₀Sq * hc) := by
  have h2A : ∀ (c₀Sq Ψ hp hc : ℝ),
      let M := ttSpatialInvMetric c₀Sq Ψ hp hc
      let J := nnnWeightsOfSym M
      Mᵀ = M ∧
      nnnMetricTensor J = M ∧
      J 0 = c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 ∧
      J 1 = c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 ∧
      J 2 = c₀Sq * (1 + 2 * Ψ + 2 * hc) / 16 ∧
      J 3 = c₀Sq * (1 + 2 * Ψ - 2 * hc) / 16 ∧
      J 4 = c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 ∧
      J 5 = c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 ∧
      (0 < c₀Sq → ((∀ m : Fin 6, 0 < J m) ↔
        2 * |hp| < 1 + 2 * Ψ ∧ 2 * |hc| < 1 + 2 * Ψ)) := by
    intro c₀Sq Ψ hp hc
    dsimp only
    have hsym : (ttSpatialInvMetric c₀Sq Ψ hp hc)ᵀ = ttSpatialInvMetric c₀Sq Ψ hp hc := by
      ext i j; fin_cases i <;> fin_cases j <;> simp [ttSpatialInvMetric, spin2Basis]
    have hrec : nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc)) =
        ttSpatialInvMetric c₀Sq Ψ hp hc :=
      nnnMetricTensor_nnnWeightsOfSym _ hsym
    have hJ0 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 0 =
        c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    have hJ1 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 1 =
        c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    have hJ2 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 2 =
        c₀Sq * (1 + 2 * Ψ + 2 * hc) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    have hJ3 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 3 =
        c₀Sq * (1 + 2 * Ψ - 2 * hc) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    have hJ4 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 4 =
        c₀Sq * (1 + 2 * Ψ + 2 * hp) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    have hJ5 : nnnWeightsOfSym (ttSpatialInvMetric c₀Sq Ψ hp hc) 5 =
        c₀Sq * (1 + 2 * Ψ - 2 * hp) / 16 := by
      simp [nnnWeightsOfSym, ttSpatialInvMetric, spin2Basis]; ring
    refine ⟨hsym, hrec, hJ0, hJ1, hJ2, hJ3, hJ4, hJ5, fun hc0 => ?_⟩
    constructor
    · intro hall
      have hp0 := hall 0; rw [hJ0] at hp0
      have hp1 := hall 1; rw [hJ1] at hp1
      have hp2 := hall 2; rw [hJ2] at hp2
      have hp3 := hall 3; rw [hJ3] at hp3
      have hmul_pos : ∀ x : ℝ, 0 < c₀Sq * x / 16 → 0 < x := by
        intro x hx
        have hx1 : 0 < c₀Sq * x := by linarith
        exact (mul_pos_iff_of_pos_left hc0).mp hx1
      have a0 := hmul_pos _ hp0
      have a1 := hmul_pos _ hp1
      have a2 := hmul_pos _ hp2
      have a3 := hmul_pos _ hp3
      have h2abs : |(2 : ℝ)| = 2 := by norm_num
      constructor
      · rw [show 2 * |hp| = |2 * hp| by rw [abs_mul, h2abs]]
        exact abs_lt.mpr ⟨by linarith, by linarith⟩
      · rw [show 2 * |hc| = |2 * hc| by rw [abs_mul, h2abs]]
        exact abs_lt.mpr ⟨by linarith, by linarith⟩
    · rintro ⟨hhp, hhc⟩ m
      have h2abs : |(2 : ℝ)| = 2 := by norm_num
      have hhp' : |2 * hp| < 1 + 2 * Ψ := by
        rwa [abs_mul, h2abs]
      have hhc' : |2 * hc| < 1 + 2 * Ψ := by
        rwa [abs_mul, h2abs]
      obtain ⟨hpL, hpU⟩ := abs_lt.mp hhp'
      obtain ⟨hcL, hcU⟩ := abs_lt.mp hhc'
      match m with
      | 0 => rw [hJ0]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
      | 1 => rw [hJ1]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
      | 2 => rw [hJ2]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
      | 3 => rw [hJ3]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
      | 4 => rw [hJ4]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
      | 5 => rw [hJ5]; exact div_pos (mul_pos hc0 (by linarith)) (by norm_num)
  have h2B : ∀ (θ hp hc : ℝ),
      rotZ θ * (rotZ θ)ᵀ = 1 ∧
      rotZ θ * (hp • spin2Basis 0 + hc • spin2Basis 2) * (rotZ θ)ᵀ =
        (hp * Real.cos (2 * θ) - hc * Real.sin (2 * θ)) • spin2Basis 0 +
        (hp * Real.sin (2 * θ) + hc * Real.cos (2 * θ)) • spin2Basis 2 := by
    intro θ hp hc
    have hcs := Real.sin_sq_add_cos_sq θ
    have hsinSq : Real.sin θ ^ 2 = 1 - Real.cos θ ^ 2 := by linarith
    have hcos2 := Real.cos_two_mul θ
    have hsin2 := Real.sin_two_mul θ
    constructor
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotZ, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three] <;>
        nlinarith [hcs]
    · ext i j
      fin_cases i <;> fin_cases j <;>
        simp [rotZ, spin2Basis, Matrix.mul_apply, Matrix.transpose_apply, Fin.sum_univ_three,
          hcos2, hsin2] <;>
        ring_nf <;>
        rw [hsinSq] <;>
        ring
  refine ⟨h2A, h2B, ?_, ?_⟩
  · -- Special angles 45°, 90°, 180°
    have h45p : rotZ (Real.pi / 4) * spin2Basis 0 * (rotZ (Real.pi / 4))ᵀ = spin2Basis 2 := by
      have h := (h2B (Real.pi / 4) 1 0).2
      have harg : 2 * (Real.pi / 4) = Real.pi / 2 := by ring
      rw [harg, Real.cos_pi_div_two, Real.sin_pi_div_two] at h
      simpa using h
    have h45c : rotZ (Real.pi / 4) * spin2Basis 2 * (rotZ (Real.pi / 4))ᵀ = -spin2Basis 0 := by
      have h := (h2B (Real.pi / 4) 0 1).2
      have harg : 2 * (Real.pi / 4) = Real.pi / 2 := by ring
      rw [harg, Real.cos_pi_div_two, Real.sin_pi_div_two] at h
      simpa using h
    have h90p : rotZ (Real.pi / 2) * spin2Basis 0 * (rotZ (Real.pi / 2))ᵀ = -spin2Basis 0 := by
      have h := (h2B (Real.pi / 2) 1 0).2
      have harg : 2 * (Real.pi / 2) = Real.pi := by ring
      rw [harg, Real.cos_pi, Real.sin_pi] at h
      simpa using h
    have h90c : rotZ (Real.pi / 2) * spin2Basis 2 * (rotZ (Real.pi / 2))ᵀ = -spin2Basis 2 := by
      have h := (h2B (Real.pi / 2) 0 1).2
      have harg : 2 * (Real.pi / 2) = Real.pi := by ring
      rw [harg, Real.cos_pi, Real.sin_pi] at h
      simpa using h
    have h180 : ∀ hp hc : ℝ,
        rotZ Real.pi * (hp • spin2Basis 0 + hc • spin2Basis 2) * (rotZ Real.pi)ᵀ =
          hp • spin2Basis 0 + hc • spin2Basis 2 := by
      intro hp hc
      have h := (h2B Real.pi hp hc).2
      rw [Real.cos_two_pi, Real.sin_two_pi] at h
      simpa using h
    exact ⟨h45p, h45c, h90p, h90c, h180⟩
  · -- (2C) LIGO perpendicular-arm differential speeds
    intro c₀Sq Ψ hp hc
    dsimp only
    rw [(h2A c₀Sq Ψ hp hc).2.1]
    have hsq2 : (Real.sqrt 2) ^ 2 = 2 := Real.sq_sqrt (by norm_num)
    have hsq2_ne : Real.sqrt 2 ≠ 0 := (Real.sqrt_pos.mpr (by norm_num)).ne'
    have hx : dotProduct ligoArmX (ttSpatialInvMetric c₀Sq Ψ hp hc *ᵥ ligoArmX) =
        c₀Sq * (1 + 2 * Ψ + hp) := by
      simp [ligoArmX, ttSpatialInvMetric, spin2Basis, dotProduct, Matrix.mulVec,
        Fin.sum_univ_three]; ring
    have hy : dotProduct ligoArmY (ttSpatialInvMetric c₀Sq Ψ hp hc *ᵥ ligoArmY) =
        c₀Sq * (1 + 2 * Ψ - hp) := by
      simp [ligoArmY, ttSpatialInvMetric, spin2Basis, dotProduct, Matrix.mulVec,
        Fin.sum_univ_three]; ring
    have hp45 : dotProduct ligoArmP45 (ttSpatialInvMetric c₀Sq Ψ hp hc *ᵥ ligoArmP45) =
        c₀Sq * (1 + 2 * Ψ + hc) := by
      simp [ligoArmP45, ttSpatialInvMetric, spin2Basis, dotProduct, Matrix.mulVec,
        Fin.sum_univ_three]
      field_simp [hsq2_ne]
      rw [hsq2]; ring
    have hm45 : dotProduct ligoArmM45 (ttSpatialInvMetric c₀Sq Ψ hp hc *ᵥ ligoArmM45) =
        c₀Sq * (1 + 2 * Ψ - hc) := by
      simp [ligoArmM45, ttSpatialInvMetric, spin2Basis, dotProduct, Matrix.mulVec,
        Fin.sum_univ_three]
      field_simp [hsq2_ne]
      rw [hsq2]; ring
    exact ⟨hx, hy, hp45, hm45, by linarith, by linarith⟩

end Part2Spin2AndLIGO

/-! ##########################################################################################
    PART 3 — GAPLESS FLUID SPIN-2 VS. SOLID GAP & LIVING `F_Bessel(K)` PLANCK BREATHING LAW
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3DispersionAndLivingPlanckBreathing

/-- Gapless fluid spin-2 dispersion `ω_fluid(c, k) = c * k`. -/
def fluidSpin2Omega (c k : ℝ) : ℝ := c * k

/-- Gapped solid-crystal spin-2 dispersion `ω_solid(c, m, k) = √(m² + c² k²)`. -/
def solidSpin2Omega (c m k : ℝ) : ℝ := Real.sqrt (m ^ 2 + c ^ 2 * k ^ 2)

/-- Living `CliffordCLR` Planck stiffness `κ_eff(κ₀, K_inf, K) = κ₀ * F_Bessel K / F_Bessel K_inf`
anchored directly to `Module 47`'s `F_Bessel K = K * R₀(K) = capital (R₀(K)) K`. -/
def livingPlanckKappa (κ₀ K_inf K : ℝ) : ℝ :=
  κ₀ * (F_Bessel K / F_Bessel K_inf)

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Certifies the dispersion dichotomy between gapless fluid spin-2 and gapped solid crystal alongside
the exact living `CliffordCLR` Planck-stiffness breathing law:
- **(3A) Gapless Fluid vs. Gapped Solid Dispersion:**
  For `c > 0, m > 0, k > 0`:
  - Fluid spin-2 has zero `k = 0` gap (`fluidSpin2Omega c 0 = 0`), exact phase speed `ω / k = c`,
    and exact group speed `HasDerivAt = c` (`v_p = v_g = c`);
  - Solid-crystal spin-2 has strictly positive `k = 0` gap `solidSpin2Omega c m 0 = m > 0`,
    strictly superluminal phase speed `v_p > c`, strictly subluminal group speed `0 < v_g < c`
    (`HasDerivAt = c² k / ω`), and exact product `v_p * v_g = c²`;
- **(3B) Living `CliffordCLR` Planck-Stiffness Breathing (`κ_eff ∝ F_Bessel(K)`):**
  For any `κ₀ > 0, K_inf > 0, K > 0`:
  - `0 < livingPlanckKappa κ₀ K_inf K` and `livingPlanckKappa κ₀ K_inf K_inf = κ₀`;
  - Exact PPN `γ = +1` invariance under living vacuum breathing: static fluid Euler–Lagrange
    stationarity at `κ = livingPlanckKappa κ₀ K_inf K` STILL forces **`Ψ = Φ` (`γ_PPN ≡ +1`)**
    for EVERY `K > 0`;
  - Strict gravitational-wave quadrupole amplification under living vacuum softening:
    `0 < K₁ < K₂ → Q > 0 → Q / livingPlanckKappa κ₀ K_inf K₂ < Q / livingPlanckKappa κ₀ K_inf K₁`. -/
theorem massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law :
    -- (3A) Gapless fluid vs gapped solid dispersion
    (∀ (c m k : ℝ), 0 < c → 0 < m → 0 < k →
      let ω_fl := fluidSpin2Omega c k
      let ω_so := solidSpin2Omega c m k
      let vg_so := c ^ 2 * k / ω_so
      fluidSpin2Omega c 0 = 0 ∧
      ω_fl / k = c ∧
      HasDerivAt (fluidSpin2Omega c) c k ∧
      solidSpin2Omega c m 0 = m ∧
      0 < ω_so ∧
      c < ω_so / k ∧
      HasDerivAt (solidSpin2Omega c m) vg_so k ∧
      0 < vg_so ∧ vg_so < c ∧
      (ω_so / k) * vg_so = c ^ 2) ∧
    -- (3B) Living Planck-stiffness breathing preserves γ_PPN ≡ +1 & amplifies softened GW strain
    (∀ (κ₀ K_inf K : ℝ), 0 < κ₀ → 0 < K_inf → 0 < K →
      0 < livingPlanckKappa κ₀ K_inf K ∧
      livingPlanckKappa κ₀ K_inf K_inf = κ₀ ∧
      (∀ (q₁ q₂ q₃ ρ Φ Ψ : ℝ), 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
        let κ := livingPlanckKappa κ₀ K_inf K
        let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
        ((-4 * κ * qSq * (Φ - Ψ) = 0 ∧ -4 * κ * qSq * Ψ - ρ = 0) ↔
          (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ)))) ∧
    (∀ (κ₀ K_inf K₁ K₂ Q : ℝ), 0 < κ₀ → 0 < K_inf → 0 < K₁ → K₁ < K₂ → 0 < Q →
      livingPlanckKappa κ₀ K_inf K₁ < livingPlanckKappa κ₀ K_inf K₂ ∧
      Q / livingPlanckKappa κ₀ K_inf K₂ < Q / livingPlanckKappa κ₀ K_inf K₁) := by
  have hF_pos : ∀ K : ℝ, 0 < K → 0 < F_Bessel K := fun K hK =>
    (guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.2.1 K hK).2.2.1
  have hF_mono : StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) :=
    guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.1
  refine ⟨?_, ?_, ?_⟩
  · -- (3A) Dispersion dichotomy
    intro c m k hc hm hk
    dsimp only
    have hfl0 : fluidSpin2Omega c 0 = 0 := by simp [fluidSpin2Omega]
    have hfl_vp : fluidSpin2Omega c k / k = c := by
      unfold fluidSpin2Omega; field_simp [hk.ne']
    have hfl_vg : HasDerivAt (fluidSpin2Omega c) c k := by
      unfold fluidSpin2Omega
      convert (hasDerivAt_id k).const_mul c using 1
      ring
    have hso0 : solidSpin2Omega c m 0 = m := by
      simp [solidSpin2Omega, Real.sqrt_sq hm.le]
    have hrad_pos : 0 < m ^ 2 + c ^ 2 * k ^ 2 := by positivity
    have hso_pos : 0 < solidSpin2Omega c m k := Real.sqrt_pos.mpr hrad_pos
    have hck_lt : c * k < solidSpin2Omega c m k := by
      have h1 : (c * k) ^ 2 < m ^ 2 + c ^ 2 * k ^ 2 := by nlinarith [sq_pos_of_pos hm]
      calc c * k = Real.sqrt ((c * k) ^ 2) := (Real.sqrt_sq (mul_pos hc hk).le).symm
        _ < Real.sqrt (m ^ 2 + c ^ 2 * k ^ 2) := Real.sqrt_lt_sqrt (sq_nonneg _) h1
    have hso_vp : c < solidSpin2Omega c m k / k := by
      rw [lt_div_iff₀ hk]; exact hck_lt
    have hso_vg : HasDerivAt (solidSpin2Omega c m)
        (c ^ 2 * k / solidSpin2Omega c m k) k := by
      have hinner : HasDerivAt (fun x : ℝ => m ^ 2 + c ^ 2 * x ^ 2) (2 * c ^ 2 * k) k := by
        have hsq := (hasDerivAt_pow 2 k).const_mul (c ^ 2)
        have hadd := (hasDerivAt_const k (m ^ 2)).add hsq
        convert hadd using 1
        norm_num; ring
      have hsqd := hinner.sqrt hrad_pos.ne'
      convert hsqd using 1
      unfold solidSpin2Omega
      field_simp [hso_pos.ne']
    have hvg_pos : 0 < c ^ 2 * k / solidSpin2Omega c m k := div_pos (by positivity) hso_pos
    have hvg_lt : c ^ 2 * k / solidSpin2Omega c m k < c := by
      rw [div_lt_iff₀ hso_pos]
      have : c ^ 2 * k = c * (c * k) := by ring
      rw [this]
      exact mul_lt_mul_of_pos_left hck_lt hc
    have hprod : (solidSpin2Omega c m k / k) * (c ^ 2 * k / solidSpin2Omega c m k) = c ^ 2 := by
      field_simp [hk.ne', hso_pos.ne']
    exact ⟨hfl0, hfl_vp, hfl_vg, hso0, hso_pos, hso_vp, hso_vg, hvg_pos, hvg_lt, hprod⟩
  · -- (3B-i) Positive living Planck stiffness & γ_PPN ≡ +1 invariance
    intro κ₀ K_inf K hκ₀ hKinf hK
    have hFK : 0 < F_Bessel K := hF_pos K hK
    have hFKinf : 0 < F_Bessel K_inf := hF_pos K_inf hKinf
    have hκpos : 0 < livingPlanckKappa κ₀ K_inf K := by
      unfold livingPlanckKappa; exact mul_pos hκ₀ (div_pos hFK hFKinf)
    have hκeq : livingPlanckKappa κ₀ K_inf K_inf = κ₀ := by
      unfold livingPlanckKappa; field_simp [hFKinf.ne']
    refine ⟨hκpos, hκeq, fun q₁ q₂ q₃ ρ Φ Ψ hq => ?_⟩
    dsimp only
    have hneg : -4 * livingPlanckKappa κ₀ K_inf K * (q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2) ≠ 0 := by
      nlinarith
    constructor
    · rintro ⟨h1, h2⟩
      have hsub : Φ - Ψ = 0 := (mul_eq_zero.mp h1).resolve_left hneg
      have hpe : Ψ = Φ := by linarith
      exact ⟨hpe, by rw [← hpe]; linarith⟩
    · rintro ⟨hpe, hpoi⟩
      rw [hpe]
      exact ⟨by ring, by linarith⟩
  · -- (3B-ii) Strict GW quadrupole amplification under living vacuum softening
    intro κ₀ K_inf K₁ K₂ Q hκ₀ hKinf hK₁ h12 hQ
    have hK₂ : 0 < K₂ := lt_trans hK₁ h12
    have hFKinf : 0 < F_Bessel K_inf := hF_pos K_inf hKinf
    have hF12 : F_Bessel K₁ < F_Bessel K₂ := hF_mono hK₁.le hK₂.le h12
    have hκ1 : 0 < livingPlanckKappa κ₀ K_inf K₁ := by
      unfold livingPlanckKappa; exact mul_pos hκ₀ (div_pos (hF_pos K₁ hK₁) hFKinf)
    have hκ2 : 0 < livingPlanckKappa κ₀ K_inf K₂ := by
      unfold livingPlanckKappa; exact mul_pos hκ₀ (div_pos (hF_pos K₂ hK₂) hFKinf)
    have hκ12 : livingPlanckKappa κ₀ K_inf K₁ < livingPlanckKappa κ₀ K_inf K₂ := by
      unfold livingPlanckKappa
      exact mul_lt_mul_of_pos_left (div_lt_div_of_pos_right hF12 hFKinf) hκ₀
    have hamp : Q / livingPlanckKappa κ₀ K_inf K₂ < Q / livingPlanckKappa κ₀ K_inf K₁ := by
      rw [div_lt_div_iff₀ hκ2 hκ1]
      exact mul_lt_mul_of_pos_left hκ12 hQ
    exact ⟨hκ12, hamp⟩

end Part3DispersionAndLivingPlanckBreathing

/-! ##########################################################################################
    PART 4 — `.rooted` LIVING FLUID SPIN-2 & PPN `γ = +1` MASTER BRIDGE & WITNESS
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedFluidSpin2Bridge

/-- **Part 4A Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`)
plus `Module 37`, `Module 47`, and `Module 109` into one unified living fluid spin-2 gravity closure:
1. Rung-0 vacuum `alignedCliffordCLR_U1 S.η 6 (5/6) S.K_4D = 0`, `0 < S.K_4D`, `0 < F_Bessel S.K_4D`;
2. `Module 47` solid-shear vs. living remeshing separation (`≥ 64 J₀ ε²` fixed-crystal obstruction
   vs. zero-variation living remeshing `E_remesh' ≡ 0`);
3. Exact linearized diffeomorphism uniqueness of `linEinsteinAction` + exact 3-way PPN optical
   lensing / Shapiro multiplier separation (`1` Scalar vs. `3/2` vDVZ Massive Solid vs. `2` Fluid GR);
4. Exact 6-NNN FCC spin-2 polarization & in-silico LIGO witness at `c₀Sq = S.K_4D, hp = 1/10`
   (and `hc = 1/10`): strictly positive all-6 bond weights, exact `45°` polarization swap,
   `diff_xy = (1/5) S.K_4D` with `diff_45 = 0` under `h_+`, and `diff_45 = (1/5) S.K_4D` with
   `diff_xy = 0` under `h_×`;
5. Exact living Planck-stiffness breathing witness at softened `K_soft = S.K_4D / 2 < S.K_4D`:
   strict GW quadrupole amplification `1 / κ_eff(K_∞) < 1 / κ_eff(K_soft)` while `γ_PPN ≡ +1`
   and `c_GW = c_light` remain invariant. -/
theorem canonical_living_fluid_spin2_and_ppn_gamma_one_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf : ℝ := S.K_4D
    let K_soft : ℝ := K_inf / 2
    -- (1) Rung-0 vacuum CliffordCLR equilibrium & Bessel coherence capital positivity
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    -- (2) Module 47 solid-crystal shear obstruction vs living remeshing zero mode
    (∀ (K_nn J₀ : NNReal) (ε : ℝ) (u : Fin 3 → ℝ),
      64 * (J₀ : ℝ) * ε ^ 2 ≤
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (shearPlus3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (fccVec m) (shearPlus3 ε *ᵥ fccVec m) ^ 2 ∧
      (∃ E_rem' : ℝ → ℝ,
        (∀ t : ℝ, HasDerivAt
          (fun s => Foundation.Rung0.Spine.energy
            (Foundation.Rung2.MotherPrimitivePhysicsBridges.diamondNNNNNCoupling K_nn (fun _ => J₀))
            (Foundation.Rung0.Spine.unitState (diamondStarRemeshedPhase ε s))) (E_rem' t) t) ∧
        (∀ t : ℝ, E_rem' t = 0) ∧ HasDerivAt E_rem' 0 0)) ∧
    -- (3) Linearized diffeomorphism uniqueness + exact 3-way PPN optical index derivative trichotomy
    (∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      genQuadTensorLagrangian (-(K_inf / 4)) (K_inf / 2) (-(K_inf / 2)) (K_inf / 4) 0 0 k h =
        linEinsteinLagrangian K_inf k h) ∧
    (HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ (0 * Φ)) (-1) 0 ∧
     HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ ((1 / 2 : ℝ) * Φ)) (-(3 / 2 : ℝ)) 0 ∧
     HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ (1 * Φ)) (-2) 0) ∧
    -- (4) Exact 6-NNN FCC spin-2 positive-cone & LIGO orthogonal-channel witness at K_inf
    ((∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 (1 / 10) 0) m) ∧
     (∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 0 (1 / 10)) m) ∧
     (let Mp := nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 (1 / 10) 0))
      dotProduct ligoArmX (Mp *ᵥ ligoArmX) - dotProduct ligoArmY (Mp *ᵥ ligoArmY) = K_inf / 5 ∧
      dotProduct ligoArmP45 (Mp *ᵥ ligoArmP45) - dotProduct ligoArmM45 (Mp *ᵥ ligoArmM45) = 0) ∧
     (let Mc := nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 0 (1 / 10)))
      dotProduct ligoArmX (Mc *ᵥ ligoArmX) - dotProduct ligoArmY (Mc *ᵥ ligoArmY) = 0 ∧
      dotProduct ligoArmP45 (Mc *ᵥ ligoArmP45) - dotProduct ligoArmM45 (Mc *ᵥ ligoArmM45) = K_inf / 5)) ∧
    -- (5) Living Planck-stiffness breathing amplification at K_soft = K_inf / 2 with γ_PPN ≡ +1
    (0 < livingPlanckKappa K_inf K_inf K_soft ∧
     livingPlanckKappa K_inf K_inf K_soft < livingPlanckKappa K_inf K_inf K_inf ∧
     1 / livingPlanckKappa K_inf K_inf K_inf < 1 / livingPlanckKappa K_inf K_inf K_soft) := by
  intro K_inf K_soft
  have h109 := canonical_living_massless_flux_and_one_way_horizon_bridge S hr4
  dsimp only at h109
  have hvac : alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 := h109.1
  have hKpos : 0 < K_inf := h109.2.1
  have hFpos : 0 < F_Bessel K_inf :=
    (guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.2.1 K_inf hKpos).2.2.1
  have h47 : ∀ (K_nn J₀ : NNReal) (ε : ℝ) (u : Fin 3 → ℝ),
      64 * (J₀ : ℝ) * ε ^ 2 ≤
        ((K_nn : ℝ) / 2) * ∑ a : Fin 4,
          (dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a)
            (shearPlus3 ε *ᵥ Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) +
           2 * dotProduct (Foundation.Rung2.DiamondEmergentMetric.diamondBondVec a) u) ^ 2 +
        (J₀ : ℝ) * ∑ m : Fin 6,
          dotProduct (fccVec m) (shearPlus3 ε *ᵥ fccVec m) ^ 2 ∧
      (∃ E_rem' : ℝ → ℝ,
        (∀ t : ℝ, HasDerivAt
          (fun s => Foundation.Rung0.Spine.energy
            (Foundation.Rung2.MotherPrimitivePhysicsBridges.diamondNNNNNCoupling K_nn (fun _ => J₀))
            (Foundation.Rung0.Spine.unitState (diamondStarRemeshedPhase ε s))) (E_rem' t) t) ∧
        (∀ t : ℝ, E_rem' t = 0) ∧ HasDerivAt E_rem' 0 0) := by
    intro K_nn J₀ ε u
    have h := proper_length_diffeo_schur_ward_and_liquid_crystal_shear_vs_regge.2.2.2.1 K_nn J₀ ε u
    dsimp only at h
    exact ⟨h.2.2.2.2.1, h.2.2.2.2.2.2.2⟩
  have hEH : ∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
      genQuadTensorLagrangian (-(K_inf / 4)) (K_inf / 2) (-(K_inf / 2)) (K_inf / 4) 0 0 k h =
        linEinsteinLagrangian K_inf k h := by
    intro k h hsym
    have h1 := shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.1
      (-(K_inf / 4)) k h hsym
    have hc2 : -2 * -(K_inf / 4) = K_inf / 2 := by ring
    have hc3 : 2 * -(K_inf / 4) = -(K_inf / 2) := by ring
    have hc4 : -(-(K_inf / 4)) = K_inf / 4 := by ring
    rw [hc2, hc3, hc4] at h1
    rw [h1, linEinsteinLagrangian]
  have hopt0 : HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ (0 * Φ)) (-1) 0 := by
    convert shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.2.2.2.2 0 using 1
    norm_num
  have hoptHalf : HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ ((1 / 2 : ℝ) * Φ)) (-(3 / 2 : ℝ)) 0 := by
    convert shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.2.2.2.2 (1 / 2) using 1
    norm_num
  have hopt1 : HasDerivAt (fun Φ : ℝ => admOpticalIndex Φ (1 * Φ)) (-2) 0 := by
    convert shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.2.2.2.2 1 using 1
    norm_num
  have hpos_p : ∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 (1 / 10) 0) m := by
    have hiff := (fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law.1
      K_inf 0 (1 / 10) 0).2.2.2.2.2.2.2.2 hKpos
    exact hiff.mpr (by norm_num)
  have hpos_c : ∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric K_inf 0 0 (1 / 10)) m := by
    have hiff := (fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law.1
      K_inf 0 0 (1 / 10)).2.2.2.2.2.2.2.2 hKpos
    exact hiff.mpr (by norm_num)
  have hligo_p := fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law.2.2.2
    K_inf 0 (1 / 10) 0
  have hligo_c := fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law.2.2.2
    K_inf 0 0 (1 / 10)
  have hKsoft_pos : 0 < K_soft := half_pos hKpos
  have hKsoft_lt : K_soft < K_inf := half_lt_self hKpos
  have hbr_pos := (massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law.2.1
    K_inf K_inf K_soft hKpos hKpos hKsoft_pos).1
  have hbr_amp := massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law.2.2
    K_inf K_inf K_soft K_inf 1 hKpos hKpos hKsoft_pos hKsoft_lt one_pos
  refine ⟨hvac, hKpos, hFpos, h47, hEH, ⟨hopt0, hoptHalf, hopt1⟩,
    ⟨hpos_p, hpos_c, ?_, ?_⟩, ⟨hbr_pos, hbr_amp.1, hbr_amp.2⟩⟩
  · dsimp only at hligo_p ⊢
    exact ⟨by linarith [hligo_p.2.2.2.2.1], by linarith [hligo_p.2.2.2.2.2]⟩
  · dsimp only at hligo_c ⊢
    exact ⟨by linarith [hligo_c.2.2.2.2.1], by linarith [hligo_c.2.2.2.2.2]⟩

/-- **Part 4B Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_living_fluid_spin2_and_ppn_gamma_one_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_fluid_spin2_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      (∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 (1 / 10) 0) m) ∧
      (∀ m : Fin 6, 0 < nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 0 (1 / 10)) m) ∧
      dotProduct ligoArmX
          (nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 (1 / 10) 0)) *ᵥ ligoArmX) -
        dotProduct ligoArmY
          (nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 (1 / 10) 0)) *ᵥ ligoArmY) =
        S.K_4D / 5 ∧
      dotProduct ligoArmP45
          (nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 0 (1 / 10))) *ᵥ ligoArmP45) -
        dotProduct ligoArmM45
          (nnnMetricTensor (nnnWeightsOfSym (ttSpatialInvMetric S.K_4D 0 0 (1 / 10))) *ᵥ ligoArmM45) =
        S.K_4D / 5 ∧
      1 / livingPlanckKappa S.K_4D S.K_4D S.K_4D <
        1 / livingPlanckKappa S.K_4D S.K_4D (S.K_4D / 2) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_fluid_spin2_and_ppn_gamma_one_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, _, _, _, ⟨hp, hc, ⟨hdxp, _⟩, ⟨_, hd45c⟩⟩, ⟨_, _, hamp⟩⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hp, hc, hdxp, hd45c, hamp⟩

end Part4RootedFluidSpin2Bridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 110)
    ########################################################################################## -/

section RegisteredNodes

def node_shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy : NodeMeta :=
  { decl := ``shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod37.{eta4, minkTrace, minkNormSq, minkDiv, linEinstein2, gaugePert, linEinsteinAction, linEinsteinLagrangian, newtonianGaugePert, ttWavePert, linEinstein2_symmetry_gauge_invariance_and_bianchi, linearized_einstein_ppn_gamma_one_and_massless_tt}, Mathlib.{HasDerivAt, Real.exp, Fin.sum_univ_four, linarith, ring}",
      "MODEL: general 6-parameter Lorentz-covariant quadratic symmetric-tensor Lagrangian genQuadTensorLagrangian in 3+1D (-,+,+,+) momentum space, Fierz-Pauli mass term h_{mu nu} h^{mu nu} - h^2, static scalar+longitudinal perturbation h_00 = -2 Phi, h_ij = -2 Psi delta_ij + 2 q_i q_j E, and ADM optical index exp(-(Phi + Psi))",
      "SCOPE: proves directly in the registered headline (1A) zero-momentum shear-freeness iff m_1^2 = m_2^2 = 0; (1B) exact uniqueness of linearized Einstein-Hilbert action from linearized diffeomorphism invariance L(k, h + gaugePert k xi) = L(k, h) forcing (c_2, c_3, c_4, m_1^2, m_2^2) = (-2 c_1, 2 c_1, -c_1, 0, 0); and (1C) exact 3-way PPN gamma & vDVZ discontinuity trichotomy via HasDerivAt: every Fierz-Pauli mass m^2 > 0 forces Psi = (1/2) Phi (gamma_vDVZ = 1/2, 1.5x lensing, exact X^2 cancellation), shear-free fluid m^2 = 0 forces Psi = Phi (gamma_PPN = +1, 2.0x lensing), scalar-only gives gamma = 0 (1.0x lensing), with exact ADM optical index derivative -(1 + gamma) at Phi = 0. HARD BOUNDARY: linearized 3+1D tensor field theory in momentum space; nonlinear strong-field Einstein equations G_{mu nu} = 8 pi G T_{mu nu} are outside scope"
    ],
    title := "PART 1 (MOD 110) — SHEAR-FREE DIFFEOMORPHISM UNIQUENESS & EXACT vDVZ / PPN `γ` TRICHOTOMY",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean (Module 110, Part 1)" }

def node_fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law : NodeMeta :=
  { decl := ``fcc_nnn_spin2_polarization_rotation_and_ligo_tidal_strain_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod37.{nnnMetricTensor, nnnWeightsOfSym, spin2Basis, nnnMetricTensor_nnnWeightsOfSym}, Mathlib.{Real.cos_two_mul, Real.sin_two_mul, Real.sin_sq_add_cos_sq, Real.sq_sqrt, Fin.sum_univ_three, abs_lt, nlinarith}",
      "MODEL: 6-NNN FCC realization of ttSpatialInvMetric c_0^2 Psi h_+ h_x via Module 37 spin2Basis and nnnWeightsOfSym, SO(2) z-rotation rotZ theta, and unit perpendicular interferometer arms (x, y) and (+45 deg, -45 deg)",
      "SCOPE: proves directly in the registered headline (2A) exact closed-form 6-NNN weights c_0^2 (1 + 2 Psi +/- 2 h_{+,x}) / 16 and exact positive-weight ghost-free cone characterization 2|h_+| < 1 + 2 Psi and 2|h_x| < 1 + 2 Psi; (2B) exact SO(2) spin-2 double-angle transformation 2 theta yielding 45 deg swap (e_+ -> e_x, e_x -> -e_+), 90 deg sign flip, and 180 deg invariance; and (2C) exact LIGO perpendicular-arm differential speed separation c_x^2 - c_y^2 = 2 c_0^2 h_+ and c_{+45}^2 - c_{-45}^2 = 2 c_0^2 h_x with identically zero cross-talk and zero isotropic scalar contamination. HARD BOUNDARY: O(k^2) spatial metric tensor algebra on 6-NNN FCC bonds; finite-k 3D wavepacket interferometry on a live dK/dt != 0 lattice is audited empirically in EXP-LP-110"
    ],
    title := "PART 2 (MOD 110) — 6-NNN FCC SPIN-2 POLARIZATION ROTATION & IN-SILICO LIGO TIDAL STRAIN LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean (Module 110, Part 2)" }

def node_massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law : NodeMeta :=
  { decl := ``massless_fluid_spin2_dispersion_vs_solid_gap_and_living_planck_breathing_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod47.{F_Bessel, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, Mathlib.{HasDerivAt, Real.sqrt_pos, Real.sqrt_lt_sqrt, div_lt_div_iff₀, field_simp, nlinarith}",
      "MODEL: gapless fluid spin-2 dispersion omega = c k vs gapped solid-crystal dispersion omega = sqrt(m^2 + c^2 k^2), and living CliffordCLR Planck stiffness kappa_eff(K) = kappa_0 F_Bessel(K) / F_Bessel(K_inf)",
      "SCOPE: proves directly in the registered headline (3A) zero k = 0 gap and v_p = v_g = c on fluid spin-2 vs strictly positive mass gap m > 0, superluminal v_p > c, subluminal 0 < v_g < c, and v_p v_g = c^2 on gapped solid crystal; and (3B) strict positivity and monotonicity of living Planck stiffness kappa_eff(K) = kappa_0 F_Bessel(K) / F_Bessel(K_inf), exact invariance of PPN gamma = +1 across every K > 0, and strict amplification of radiated quadrupole strain Q / kappa_eff(K) under living vacuum softening 0 < K_1 < K_2. HARD BOUNDARY: continuum dispersion and static/quadrupole Planck-stiffness scaling; dynamical 3D lattice quadrupole radiation under live dK/dt != 0 CliffordCLR is audited in EXP-LP-110"
    ],
    title := "PART 3 (MOD 110) — GAPLESS FLUID SPIN-2 DISPERSION & LIVING `F_Bessel(K)` PLANCK BREATHING LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean (Module 110, Part 3)" }

def node_canonical_living_fluid_spin2_and_ppn_gamma_one_bridge : NodeMeta :=
  { decl := ``canonical_living_fluid_spin2_and_ppn_gamma_one_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod37.{fccVec, nnnMetricTensor, nnnWeightsOfSym, linEinsteinLagrangian}, Mod47.{F_Bessel, shearPlus3, diamondStarRemeshedPhase, proper_length_diffeo_schur_ward_and_liquid_crystal_shear_vs_regge, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, Mod109.{canonical_living_massless_flux_and_one_way_horizon_bridge}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D, c_inf = 5/6) wired directly to Module 47 solid-shear vs living-remeshing separation, linearized Einstein uniqueness & vDVZ/GR/Scalar optical index trichotomy, 6-NNN FCC spin-2 LIGO witnesses (h_+, h_x = 1/10), and softened living Planck breathing at K_soft = K_inf / 2",
      "SCOPE: constructively bridges any Rung-0 SubstrateSpec S (r_4D = 5) across (1) vacuum CliffordCLR equilibrium and F_Bessel(K_inf) > 0; (2) Module 47 solid-shear >= 64 J_0 eps^2 vs living-remeshing zero variation; (3) linearized diffeomorphism uniqueness and exact 1 / 1.5 / 2 optical index derivatives; (4) strictly positive 6-NNN weights and orthogonal LIGO strain witnesses (diff_xy = K_inf / 5 vs 0, diff_45 = K_inf / 5 vs 0); and (5) strict living quadrupole amplification under K_soft = K_inf / 2 with gamma_PPN = +1 invariant. HARD BOUNDARY (eft_interface_bridged): linearized diffeomorphism-invariant fluid EFT bridge; live dK/dt != 0 3D dynamical relaxation, wavepacket lensing/Shapiro delay, quadrupole radiation, and in-silico 3D LIGO interferometry are executed in EXP-LP-110, while full nonlinear strong-field Einstein equations remain outside scope"
    ],
    title := "PART 4A (MOD 110) — `.rooted` LIVING FLUID SPIN-2 & PPN `γ = +1` MASTER BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean (Module 110, Part 4)" }

def node_canonical_living_fluid_spin2_witness : NodeMeta :=
  { decl := ``canonical_living_fluid_spin2_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_fluid_spin2_and_ppn_gamma_one_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with exact vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, strictly positive 6-NNN FCC spin-2 weights for h_+ and h_x, exact orthogonal LIGO tidal strain separation K_inf / 5, and strict living Planck-stiffness GW amplification at K_inf / 2. HARD BOUNDARY (eft_interface_bridged): constructive linearized fluid-EFT witness; full 3D living-lattice dynamics are audited in EXP-LP-110"
    ],
    title := "PART 4B (MOD 110) — NON-VACUOUS LIVING FLUID SPIN-2 & LIGO WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidSpin2TensorGravityAndPPNGammaOneLaw.lean (Module 110, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw
