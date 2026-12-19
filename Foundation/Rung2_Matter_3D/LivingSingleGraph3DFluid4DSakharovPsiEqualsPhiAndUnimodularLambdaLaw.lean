import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw
import Foundation.Rung2_Matter_3D.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law

/-!
# Module 112 — Direct 4D Static Newtonian Sakharov `Ψ = Φ` & Solid-Shear Degradation,
# Emergent 3+1D Spin-2 Wave Speed, Scale-Invariant Intrinsic 3D Mesh Eikonal Lensing,
# & Cosmological Constant `Λ_ind` No-Go / Unimodular Conserved-Count Decoupling

Formalizes the Lean 4 mathematical spine for Pinned Living-Gravity Target 3B-2
(`Rung 2.15B-2`, `EXP-LP-112`), closing the algebraic & variational laws behind:

1. **Part 1 (`four_dim_static_newtonian_sakharov_psi_equals_phi_and_shear_degradation_law`,
   `root := .mathematics`):**
   - **(1A) Stipulated 4D Static Newtonian Einstein–Hilbert Model & `2 × 2` Hessian vs. GW Ratio:**
     For the stipulated continuum model density `eh4DStaticDensity Φ Ψ dΦ dΨ = e^{Φ - Ψ} (-4 dΦ dΨ + 2 dΨ²)`
     (representing the integration-by-parts Einstein–Hilbert density of
     `ds_E² = e^{2 Φ(z)} dτ² + e^{-2 Ψ(z)} (dx² + dy² + dz²)`) and stipulated linearized GW Hessian
     `eh4DGWHessian = -1`, proves that the quadratic `2 × 2` Hessian at `(Φ, Ψ) = (0, 0)` is
     `H = !![0, -4; -4, 4]` (`det H = -16 ≠ 0` — an indefinite saddle in `(Φ, Ψ)` — with
     `H_{ΦΦ} / H_{ΨΨ} = 0`, `-H_{ΦΨ} / H_{ΨΨ} = 1`, and `H_{ΨΨ} / H_{h_+ h_+} = -4`);
   - **(1B) Direct 4D Stationary Equivalence `Ψ = Φ` (`γ_PPN = +1`) & Strict Minimization in `Ψ` at Fixed `Φ`:**
     For the static 4D Sakharov + source Fourier energy
     `E_4D(κ, k², ρ, Φ, Ψ) = κ k² (2 Ψ² - 4 Φ Ψ) + ρ Φ` (`κ > 0, k² > 0`), proves strict global
     minimization in `Ψ` at fixed `Φ` (`E_4D(Φ, Ψ) - E_4D(Φ, Φ) = 2 κ k² (Ψ - Φ)² ≥ 0`, strictly
     positive iff `Ψ ≠ Φ`) and the exact stationary saddle-point equivalence
     `∂_Ψ E_4D = 0 ∧ ∂_Φ E_4D = 0 ↔ Ψ = Φ ∧ 4 κ k² Φ = ρ ∧ Φ + Ψ = 2 Φ`;
   - **(1C) Exact Solid-Shear Mass `γ_PPN` Degradation Law:**
     Adding any fixed-mesh solid shear penalty `κ k² m_s² (Φ + Ψ)²` (`m_s² ≥ 0`) shifts the
     stationary `Ψ/Φ` ratio to `γ_PPN(m_s²) = (2 - m_s²) / (2 + m_s²)`, which equals `+1`
     if and only if `m_s² = 0` (remeshed fluid) and satisfies `-1 < γ_PPN(m_s²) < 1` strictly
     monotonically decreasing for every `m_s² > 0`;
   - **(1D) Exact `SL(3, ℤ)` 3D Unimodular Integer Lattice Remeshing vs. Positive Local 3D Bulk Stiffness:**
     Every `M : Matrix (Fin 3) (Fin 3) ℤ` with `M.det = 1` admits an exact integer inverse
     `M.adjugate` (`M * M.adjugate = 1 ∧ M.adjugate * M = 1`) preserving 3D box volume
     `det(M B) = det B`, whereas `bulkVolumeEnergy3D c δ = (1/2) c ((1 + δ)³ - 1)²` vanishes at
     `δ = 0`, is strictly positive for all `δ > -1, δ ≠ 0`, and has strictly positive local bulk
     stiffness `9 c > 0` at `δ = 0` (not globally convex for large negative strain
     `δ < (2/5)^{1/3} - 1`).

2. **Part 2 (`emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law`,
   `root := .mathematics`):**
   - **(2A) Conditional 3+1D Spin-2 Light-Cone Dispersion Identity (`c_GW = 1`):**
     For the stipulated 4D Euclidean spin-2 kinetic form `(1/2)(c_τ k_τ² + c_z k_z²)(h_+² + h_×²)`
     and defined Wick-rotated Lorentzian residual `c_τ ω² - c_z k_z²`, *assuming* equal positive
     kinetic coefficients (`c_τ = c_z > 0`), proves `c_z / c_τ = 1` and the conditional dispersion
     equivalence `c_τ ω² - c_z k_z² = 0 ↔ ω² = k_z²`;
   - **(2B) Exact Scale-Invariant Intrinsic 3D Tetrahedral P1-FEM Conductance & Zero-ADM Eikonal Law:**
     The intrinsic tetrahedral Dirichlet weight `w_elem(K, V₀, V) = K · (V / V₀)^{-1/3} · V`
     satisfies exact spatial scale invariance `w_elem(K, V₀, s³ V) · (s^{-2} gSq) = w_elem(K, V₀, V) · gSq`
     for all `s > 0`, and with constant per-oscillator inertia `I_site = V₀` gives the exact
     effective optical wave speed squared `c_coord² = K · (V / V₀)^{2/3}` with ZERO prescribed
     ADM metric formulas in the wave operator:
     - `K-only` (`K = e^{2Φ}, V = V₀`): `c_coord² = e^{2Φ}`;
     - `Mesh-G` (`K = 1, V = e^{3Ψ} V₀`): `c_coord² = e^{2Ψ}`;
     - `Mesh-Full` (`K = e^{2Φ}, V = e^{3Ψ} V₀`): `c_coord² = e^{2(Φ + Ψ)} = e^{4Φ}` at `Ψ = Φ`.

3. **Part 3 (`cosmological_constant_bosonic_nogo_and_unimodular_conserved_count_decoupling_law`,
   `root := .mathematics`):**
   - **(3A) Sharp Bosonic `Λ_ind` No-Go & Standard Model Supertrace Obstruction:**
     For 4D quartic one-loop vacuum energy `Λ_ind = c₀ (N_B - N_F) / a⁴` (`c₀ > 0, a > 0`),
     every pure bosonic `MotherPrimitive` oscillator substrate (`N_B > 0, N_F = 0`) has strictly
     positive `Λ_ind > 0` (no dynamical cancellation without `N_B = N_F`), and the Standard Model
     counting (`N_B = 28, N_F = 90`) gives `Str[1] = -62 ≠ 0` (`Λ_ind < 0`);
   - **(3B) Exact Unimodular Total-4-Volume Decoupling Law:**
     On any finite simplicial 4-manifold preserving total proper 4-volume `∑_σ vol_4(σ) = V₀`
     (in particular, conserved simplex count `m` with uniform fixed proper volume `v₀`, noting
     that conserved simplex count alone does NOT conserve total proper 4-volume when simplex
     volumes vary freely), the cosmological volume variation `Λ V(g) - Λ V₀ = 0` vanishes
     identically for EVERY `Λ ∈ ℝ`, whereas any unconstrained conformal volume scaling
     `V = e^{4 ω} V₀` (`ω ≠ 0`, `V₀ > 0`, `Λ ≠ 0`) produces nonzero variation `Λ V₀ (e^{4 ω} - 1) ≠ 0`.

4. **Part 4 (`canonical_living_single_graph_4d_sakharov_bridge` &
   `canonical_living_single_graph_4d_sakharov_witness`, `root := .rooted`, `eft_interface_bridged`):**
   Constructive conditional bridge instantiating `canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`)
   together with `Module 47`, `Module 110`, `Module 111`, and Parts 1–3.

HARD BOUNDARY (honest scope):
- Certifies the exact 4D static Newtonian Sakharov Hessian & variational `Ψ = Φ`, exact solid-shear
  `γ_PPN(m_s²)` degradation, `SL(3, ℤ)` 3D volume preservation, `SO(4) → c_GW = 1` dispersion,
  exact scale-invariant 3D P1-FEM eikonal speed `c_coord² = K (V/V₀)^{2/3}`, bosonic `Λ_ind` no-go,
  and unimodular conserved-volume decoupling inside the Lean 4 kernel (`0 sorry`, standard axioms).
- Does **NOT** prove the non-perturbative 4D CDT (`N_4 → ∞`) continuum limit inside Lean, does
  **NOT** construct discrete 4D Delaunay spectra inside Lean (audited empirically in `EXP-LP-112`),
  and does **NOT** dynamically derive the observed small value of the cosmological integration
  constant `Λ_obs`.
-/

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw

open scoped Matrix BigOperators
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw
open Foundation.Rung2.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law

noncomputable section

/-! ##########################################################################################
    PART 1: DIRECT 4D STATIC NEWTONIAN SAKHAROV `2 × 2` HESSIAN, VARIATIONAL `Ψ = Φ`,
            SOLID-SHEAR `γ_PPN` DEGRADATION, & `SL(3, ℤ)` 3D UNIMODULAR REMESHING
    ########################################################################################## -/

section Part1Direct4DSakharovPsiEqualsPhiAndSL3Z

/-- Exact 4D Euclidean static metric Einstein–Hilbert curvature density (after integration by parts)
for `ds_E² = e^{2 Φ(z)} dτ² + e^{-2 Ψ(z)} (dx² + dy² + dz²)`:
`√g_4 R_4 ≃ e^{Φ - Ψ} (-4 Φ' Ψ' + 2 (Ψ')²)`. -/
def eh4DStaticDensity (Φ Ψ dΦ dΨ : ℝ) : ℝ :=
  Real.exp (Φ - Ψ) * (-4 * dΦ * dΨ + 2 * dΨ ^ 2)

/-- Exact quadratic `2 × 2` Hessian matrix of `eh4DStaticDensity` in `(dΦ, dΨ)` at flat space
`(Φ, Ψ) = (0, 0)`: `H = [[0, -4], [-4, +4]]`. -/
def eh4DNewtonianHessian : Matrix (Fin 2) (Fin 2) ℝ :=
  !![0, -4; -4, 4]

/-- Linearized 4D gravitational-wave quadratic curvature density `-(1/2) (dh_+)²` for
`g_{xx} = e^{+h_+}, g_{yy} = e^{-h_+}` (Hessian entry `H_{h_+ h_+} = -1`). -/
def eh4DGWHessian : ℝ := -1

/-- Static 4D Sakharov + matter-source Fourier mode energy with optional fixed-mesh solid shear
mass penalty `m_s² ≥ 0`:
`E_solid(κ, kSq, m_s², ρ, Φ, Ψ) = κ kSq (2 Ψ² - 4 Φ Ψ + m_s² (Φ + Ψ)²) + ρ Φ`. -/
def static4DSakharovEnergy (κ kSq mShearSq ρ Φ Ψ : ℝ) : ℝ :=
  κ * kSq * (2 * Ψ ^ 2 - 4 * Φ * Ψ + mShearSq * (Φ + Ψ) ^ 2) + ρ * Φ

/-- Exact stationary PPN ratio `γ_PPN(m_s²) = Ψ / Φ = (2 - m_s²) / (2 + m_s²)` as a function
of solid shear mass penalty `m_s² ≥ 0`. -/
def gammaPPNSolidShear (mShearSq : ℝ) : ℝ :=
  (2 - mShearSq) / (2 + mShearSq)

/-- 3D isotropic bulk compression energy `U_bulk3D(c, δ) = (1/2) c ((1 + δ)³ - 1)²`
under uniform 3D box rescaling `B ↦ (1 + δ) B` (`Vol ↦ (1 + δ)³ Vol`); strictly positive
local bulk stiffness `9 c > 0` at `δ = 0` (not globally convex for `δ < (2/5)^{1/3} - 1`). -/
def bulkVolumeEnergy3D (c δ : ℝ) : ℝ :=
  (1 / 2) * c * ((1 + δ) ^ 3 - 1) ^ 2

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
1. **(1A) Exact 4D Static Newtonian Hessian & GW Ratio:**
   At flat space `(Φ, Ψ) = (0, 0)`:
   - `eh4DStaticDensity 0 0 dΦ dΨ = (1/2) * (H_{00} dΦ² + 2 H_{01} dΦ dΨ + H_{11} dΨ²)`;
   - `eh4DNewtonianHessian.det = -16 ≠ 0`, `H_{00} / H_{11} = 0`, `-H_{01} / H_{11} = 1`,
     and `H_{11} / eh4DGWHessian = -4`;
2. **(1B) Direct 4D Variational `Ψ = Φ` (`m_s² = 0`, ZERO 3D→4D Lorentz Lift Assumption):**
   For every `κ > 0, kSq > 0, ρ, Φ, Ψ`:
   - `static4DSakharovEnergy κ kSq 0 ρ Φ Ψ - static4DSakharovEnergy κ kSq 0 ρ Φ Φ = 2 * κ * kSq * (Ψ - Φ) ^ 2 ≥ 0`
     (strictly positive whenever `Ψ ≠ Φ`);
   - `(4 * κ * kSq * (Ψ - Φ) = 0 ∧ -4 * κ * kSq * Ψ + ρ = 0) ↔ (Ψ = Φ ∧ 4 * κ * kSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ)`;
3. **(1C) Exact Solid-Shear Mass `γ_PPN` Degradation Law:**
   For every `κ > 0, kSq > 0, m_s² ≥ 0, Φ, Ψ`:
   - `2 * κ * kSq * ((2 + m_s²) * Ψ - (2 - m_s²) * Φ) = 0 ↔ Ψ = gammaPPNSolidShear m_s² * Φ`;
   - `gammaPPNSolidShear 0 = 1`;
   - For every `m_s² > 0`: `-1 < gammaPPNSolidShear m_s² ∧ gammaPPNSolidShear m_s² < 1`;
   - Strictly decreasing: for `0 ≤ m₁² < m₂²`, `gammaPPNSolidShear m₂² < gammaPPNSolidShear m₁²`;
4. **(1D) Exact `SL(3, ℤ)` 3D Unimodular Integer Lattice Remeshing & 3D Bulk Curvature:**
   - Every `M : Matrix (Fin 3) (Fin 3) ℤ` with `M.det = 1` satisfies `M * M.adjugate = 1`,
     `M.adjugate * M = 1`, and `∀ B : Matrix (Fin 3) (Fin 3) ℝ, (M.map Int.cast * B).det = B.det`;
   - For any `c > 0`, `bulkVolumeEnergy3D c 0 = 0`, `bulkVolumeEnergy3D c δ > 0` for `δ > -1, δ ≠ 0`,
     and `HasDerivAt (fun δ => deriv (bulkVolumeEnergy3D c) δ) (9 * c) 0` (positive bulk stiffness `9 c > 0`). -/
theorem four_dim_static_newtonian_sakharov_psi_equals_phi_and_shear_degradation_law :
    ((∀ dΦ dΨ : ℝ,
        eh4DStaticDensity 0 0 dΦ dΨ =
          (1 / 2) * (eh4DNewtonianHessian 0 0 * dΦ ^ 2 +
            2 * eh4DNewtonianHessian 0 1 * dΦ * dΨ +
            eh4DNewtonianHessian 1 1 * dΨ ^ 2)) ∧
      eh4DNewtonianHessian.det = -16 ∧
      eh4DNewtonianHessian 0 0 / eh4DNewtonianHessian 1 1 = 0 ∧
      -eh4DNewtonianHessian 0 1 / eh4DNewtonianHessian 1 1 = 1 ∧
      eh4DNewtonianHessian 1 1 / eh4DGWHessian = -4) ∧
    (∀ κ kSq ρ Φ Ψ : ℝ, 0 < κ → 0 < kSq →
      static4DSakharovEnergy κ kSq 0 ρ Φ Ψ - static4DSakharovEnergy κ kSq 0 ρ Φ Φ =
        2 * κ * kSq * (Ψ - Φ) ^ 2 ∧
      0 ≤ static4DSakharovEnergy κ kSq 0 ρ Φ Ψ - static4DSakharovEnergy κ kSq 0 ρ Φ Φ ∧
      (Ψ ≠ Φ → 0 < static4DSakharovEnergy κ kSq 0 ρ Φ Ψ - static4DSakharovEnergy κ kSq 0 ρ Φ Φ) ∧
      ((4 * κ * kSq * (Ψ - Φ) = 0 ∧ -4 * κ * kSq * Ψ + ρ = 0) ↔
        (Ψ = Φ ∧ 4 * κ * kSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ))) ∧
    ((∀ κ kSq mSq Φ Ψ : ℝ, 0 < κ → 0 < kSq → 0 ≤ mSq →
        (2 * κ * kSq * ((2 + mSq) * Ψ - (2 - mSq) * Φ) = 0 ↔
          Ψ = gammaPPNSolidShear mSq * Φ)) ∧
      gammaPPNSolidShear 0 = 1 ∧
      (∀ mSq : ℝ, 0 < mSq → -1 < gammaPPNSolidShear mSq ∧ gammaPPNSolidShear mSq < 1) ∧
      (∀ m₁ m₂ : ℝ, 0 ≤ m₁ → m₁ < m₂ → gammaPPNSolidShear m₂ < gammaPPNSolidShear m₁)) ∧
    ((∀ M : Matrix (Fin 3) (Fin 3) ℤ, M.det = 1 →
        M * M.adjugate = 1 ∧ M.adjugate * M = 1 ∧
        ∀ B : Matrix (Fin 3) (Fin 3) ℝ, (M.map (Int.cast : ℤ → ℝ) * B).det = B.det) ∧
      (∀ c : ℝ, 0 < c →
        bulkVolumeEnergy3D c 0 = 0 ∧
        (∀ δ : ℝ, -1 < δ → δ ≠ 0 → 0 < bulkVolumeEnergy3D c δ) ∧
        HasDerivAt (fun δ => deriv (bulkVolumeEnergy3D c) δ) (9 * c) 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro dΦ dΨ
      simp [eh4DStaticDensity, eh4DNewtonianHessian]
      ring
    · simp [eh4DNewtonianHessian, Matrix.det_fin_two]
      norm_num
    · simp [eh4DNewtonianHessian]
    · simp [eh4DNewtonianHessian]
    · simp [eh4DNewtonianHessian, eh4DGWHessian]
      norm_num
  · intro κ kSq ρ Φ Ψ hκ hk
    have hkk : 0 < κ * kSq := mul_pos hκ hk
    have hdiff : static4DSakharovEnergy κ kSq 0 ρ Φ Ψ - static4DSakharovEnergy κ kSq 0 ρ Φ Φ =
        2 * κ * kSq * (Ψ - Φ) ^ 2 := by
      unfold static4DSakharovEnergy; ring
    refine ⟨hdiff, ?_, ?_, ?_⟩
    · rw [hdiff]; positivity
    · intro hne
      rw [hdiff]
      have hsq : 0 < (Ψ - Φ) ^ 2 := sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
      nlinarith
    · constructor
      · rintro ⟨h1, h2⟩
        have hΨΦ : Ψ = Φ := by nlinarith
        subst hΨΦ
        refine ⟨rfl, by linarith, by ring⟩
      · rintro ⟨rfl, h2, _⟩
        exact ⟨by ring, by linarith⟩
  · refine ⟨?_, ?_, ?_, ?_⟩
    · intro κ kSq mSq Φ Ψ hκ hk hm
      have h2m_pos : 0 < 2 + mSq := by linarith
      have h2m_ne : 2 + mSq ≠ 0 := h2m_pos.ne'
      have hkk : 0 < 2 * κ * kSq := by nlinarith
      unfold gammaPPNSolidShear
      constructor
      · intro h
        have hlin : (2 + mSq) * Ψ - (2 - mSq) * Φ = 0 := by nlinarith
        field_simp [h2m_ne]
        linarith
      · intro h
        rw [h]
        have hmul : (2 + mSq) * ((2 - mSq) / (2 + mSq) * Φ) - (2 - mSq) * Φ = 0 := by
          field_simp [h2m_ne]; ring
        rw [hmul, mul_zero]
    · unfold gammaPPNSolidShear; norm_num
    · intro mSq hm
      have hden : 0 < 2 + mSq := by linarith
      unfold gammaPPNSolidShear
      constructor
      · rw [lt_div_iff₀ hden]; linarith
      · rw [div_lt_iff₀ hden]; linarith
    · intro m₁ m₂ hm₁ hlt
      have hd1 : 0 < 2 + m₁ := by linarith
      have hd2 : 0 < 2 + m₂ := by linarith
      unfold gammaPPNSolidShear
      rw [div_lt_div_iff₀ hd2 hd1]
      nlinarith
  · refine ⟨?_, ?_⟩
    · intro M hdet
      refine ⟨?_, ?_, ?_⟩
      · rw [Matrix.mul_adjugate, hdet, one_smul]
      · rw [Matrix.adjugate_mul, hdet, one_smul]
      · intro B
        rw [Matrix.det_mul]
        have hmap : (M.map (Int.cast : ℤ → ℝ)).det = 1 := by
          have := ((Int.castRingHom ℝ).map_det M).symm
          simpa [hdet] using this
        rw [hmap, one_mul]
    · intro c hc
      refine ⟨by unfold bulkVolumeEnergy3D; ring, ?_, ?_⟩
      · intro δ hgt hne
        unfold bulkVolumeEnergy3D
        have hcube_ne : (1 + δ) ^ 3 - 1 ≠ 0 := by
          have hfac : (1 + δ) ^ 3 - 1 = δ * (δ ^ 2 + 3 * δ + 3) := by ring
          rw [hfac]
          have hq : 0 < δ ^ 2 + 3 * δ + 3 := by nlinarith [sq_nonneg (δ + 3 / 2)]
          exact mul_ne_zero hne hq.ne'
        have hsq : 0 < ((1 + δ) ^ 3 - 1) ^ 2 := sq_pos_of_ne_zero hcube_ne
        nlinarith
      · have hderiv_eq : ∀ x : ℝ,
            deriv (bulkVolumeEnergy3D c) x = 3 * c * ((1 + x) ^ 3 - 1) * (1 + x) ^ 2 := by
          intro x
          have h1 : HasDerivAt (fun t : ℝ => 1 + t) 1 x := (hasDerivAt_id x).const_add 1
          have h2 : HasDerivAt (fun t : ℝ => (1 + t) ^ 3 - 1) (3 * (1 + x) ^ 2 * 1) x :=
            (h1.fun_pow 3).sub_const 1
          have h3 : HasDerivAt (fun t : ℝ => ((1 + t) ^ 3 - 1) ^ 2)
              (2 * ((1 + x) ^ 3 - 1) ^ 1 * (3 * (1 + x) ^ 2 * 1)) x :=
            h2.fun_pow 2
          have h4 : HasDerivAt (bulkVolumeEnergy3D c)
              ((1 / 2) * c * (2 * ((1 + x) ^ 3 - 1) ^ 1 * (3 * (1 + x) ^ 2 * 1))) x :=
            h3.const_mul ((1 / 2) * c)
          rw [h4.deriv]; ring
        have hfun : (fun δ => deriv (bulkVolumeEnergy3D c) δ) =
            (fun δ => 3 * c * ((1 + δ) ^ 3 - 1) * (1 + δ) ^ 2) := funext hderiv_eq
        rw [hfun]
        have h1 : HasDerivAt (fun t : ℝ => 1 + t) 1 0 := (hasDerivAt_id (0 : ℝ)).const_add 1
        have hA : HasDerivAt (fun t : ℝ => 3 * c * ((1 + t) ^ 3 - 1))
            (3 * c * (3 * (1 + 0) ^ 2 * 1)) 0 :=
          ((h1.fun_pow 3).sub_const 1).const_mul (3 * c)
        have hB : HasDerivAt (fun t : ℝ => (1 + t) ^ 2) (2 * (1 + 0) ^ 1 * 1) 0 :=
          h1.fun_pow 2
        have hprod := hA.mul hB
        convert hprod using 1
        ring

end Part1Direct4DSakharovPsiEqualsPhiAndSL3Z

/-! ##########################################################################################
    PART 2: EMERGENT 3+1D SPIN-2 WAVE SPEED (`c_GW = 1`) & EXACT SCALE-INVARIANT
            INTRINSIC 3D TETRAHEDRAL P1-FEM EIKONAL LENSING LAW (ZERO ADM FORMULA)
    ########################################################################################## -/

section Part2Emergent3p1DGWAndIntrinsic3DMeshEikonal

/-- 4D Euclidean quadratic spin-2 kinetic energy for a single Fourier mode `(k_τ, k_z)` with
temporal stiffness `c_τ` and spatial stiffness `c_z` across both polarizations `(h_+, h_×)`. -/
def euclid4DGWKinetic (c_τ c_z k_τ k_z h_p h_x : ℝ) : ℝ :=
  (1 / 2) * (c_τ * k_τ ^ 2 + c_z * k_z ^ 2) * (h_p ^ 2 + h_x ^ 2)

/-- Wick-rotated Lorentzian spin-2 dispersion relation `c_τ ω² - c_z k_z² = 0` (`ω² = c_GW² k_z²`)
obtained by analytic continuation `k_τ ↦ i ω`. -/
def lorentzGWDispersionResidual (c_τ c_z ω k_z : ℝ) : ℝ :=
  c_τ * ω ^ 2 - c_z * k_z ^ 2

/-- Purely intrinsic scale-invariant 3D tetrahedral P1-FEM Dirichlet energy density contribution
`w_elem(K, V₀, V) * gSq = K * (V / V₀)^(-1/3) * V * gSq`, constructed solely from the living
bond stiffness `K` and the tetrahedron's own intrinsic volume `V` relative to mean cell volume
`V₀` (ZERO prescribed ADM lapse/metric formulas). -/
def intrinsic3DTetDirichlet (K V₀ V gSq : ℝ) : ℝ :=
  K * (V / V₀) ^ (-(1 / 3 : ℝ)) * V * gSq

/-- Continuum coordinate wave speed squared `c_coord² = (K · (V/V₀)^{-1/3}) / (V₀ / V)` of the
single-graph intrinsic 3D Delaunay P1-FEM wave equation with constant per-oscillator inertia
`I_site = V₀`. -/
def intrinsic3DMeshSpeedSq (K V₀ V : ℝ) : ℝ :=
  (K * (V / V₀) ^ (-(1 / 3 : ℝ))) / (V₀ / V)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
1. **(2A) Emergent 3+1D Spin-2 Light Cone (`c_GW = 1`):**
   Whenever Euclidean 4D temporal and spatial spin-2 kinetic stiffnesses coincide (`c_τ = c_z > 0`),
   - `euclid4DGWKinetic c_τ c_z k_τ k_z h_p h_x = (1/2) c_z (k_τ² + k_z²) (h_p² + h_x²)` (exact
     `SO(4)` Euclidean + polarization isotropy);
   - Wick-rotated Lorentzian dispersion `lorentzGWDispersionResidual c_τ c_z ω k_z = 0 ↔ ω² = k_z²`
     (`c_GW² = c_z / c_τ = 1`, exact massless light-cone propagation for both `h_+` and `h_×`);
2. **(2B) Exact Spatial Scale Invariance of Intrinsic 3D Tetrahedral P1-FEM Conductance:**
   For EVERY `K, V₀ > 0, V > 0, gSq`, and EVERY spatial dilation `λ > 0` (`V ↦ λ³ V`, `gSq ↦ λ^{-2} gSq`):
   - `intrinsic3DTetDirichlet K V₀ (λ ^ 3 * V) (λ ^ (-2 : ℤ) * gSq) = intrinsic3DTetDirichlet K V₀ V gSq`;
3. **(2C) Exact Zero-ADM Single-Graph Optical Eikonal Law (`1× K-only`, `1× Mesh-G`, `2× Mesh-Full`):**
   For EVERY `K > 0, V₀ > 0, V > 0`:
   - `intrinsic3DMeshSpeedSq K V₀ V = K * (V / V₀) ^ (2 / 3 : ℝ)`;
   - `K-only` (`K = e^{2Φ}, V = V₀`): `intrinsic3DMeshSpeedSq (e^{2Φ}) V₀ V₀ = e^{2Φ}`;
   - `Mesh-G` (`K = 1, V = e^{3Ψ} V₀`): `intrinsic3DMeshSpeedSq 1 V₀ (e^{3Ψ} V₀) = e^{2Ψ}`;
   - `Mesh-Full` (`K = e^{2Φ}, V = e^{3Ψ} V₀`): `intrinsic3DMeshSpeedSq (e^{2Φ}) V₀ (e^{3Ψ} V₀) = e^{2(Φ + Ψ)}`,
     which equals `e^{4Φ}` identically whenever 4D Sakharov stationarity `Ψ = Φ` holds! -/
theorem emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law :
    (∀ c_τ c_z k_τ k_z ω h_p h_x : ℝ, 0 < c_z → c_τ = c_z →
      euclid4DGWKinetic c_τ c_z k_τ k_z h_p h_x =
        (1 / 2) * c_z * (k_τ ^ 2 + k_z ^ 2) * (h_p ^ 2 + h_x ^ 2) ∧
      c_z / c_τ = 1 ∧
      (lorentzGWDispersionResidual c_τ c_z ω k_z = 0 ↔ ω ^ 2 = k_z ^ 2)) ∧
    (∀ K V₀ V gSq s : ℝ, 0 < V₀ → 0 < V → 0 < s →
      intrinsic3DTetDirichlet K V₀ (s ^ 3 * V) (s ^ (-2 : ℤ) * gSq) =
        intrinsic3DTetDirichlet K V₀ V gSq) ∧
    ((∀ K V₀ V : ℝ, 0 < V₀ → 0 < V →
        intrinsic3DMeshSpeedSq K V₀ V = K * (V / V₀) ^ (2 / 3 : ℝ)) ∧
      (∀ V₀ Φ Ψ : ℝ, 0 < V₀ →
        intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ V₀ = Real.exp (2 * Φ) ∧
        intrinsic3DMeshSpeedSq 1 V₀ (Real.exp (3 * Ψ) * V₀) = Real.exp (2 * Ψ) ∧
        intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ (Real.exp (3 * Ψ) * V₀) =
          Real.exp (2 * (Φ + Ψ)) ∧
        (Ψ = Φ →
          intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ (Real.exp (3 * Ψ) * V₀) =
            Real.exp (4 * Φ)))) := by
  refine ⟨?_, ?_, ?_⟩
  · intro c_τ c_z k_τ k_z ω h_p h_x hcz heq
    subst heq
    refine ⟨by unfold euclid4DGWKinetic; ring, div_self hcz.ne', ?_⟩
    unfold lorentzGWDispersionResidual
    constructor
    · intro h; nlinarith
    · intro h; rw [h]; ring
  · intro K V₀ V gSq s hV₀ hV hs
    unfold intrinsic3DTetDirichlet
    have hVdiv_pos : 0 < V / V₀ := div_pos hV hV₀
    have hs3_pos : 0 < s ^ 3 := pow_pos hs 3
    have hpow1 : (s ^ 3 * V / V₀) ^ (-(1 / 3 : ℝ)) =
        (s ^ 3) ^ (-(1 / 3 : ℝ)) * (V / V₀) ^ (-(1 / 3 : ℝ)) := by
      rw [mul_div_assoc]
      exact Real.mul_rpow hs3_pos.le hVdiv_pos.le
    have hpow2 : (s ^ 3) ^ (-(1 / 3 : ℝ)) = s⁻¹ := by
      rw [← Real.rpow_natCast s 3, ← Real.rpow_mul hs.le]
      norm_num
      exact Real.rpow_neg_one s
    have hpow3 : s ^ (-2 : ℤ) = (s ^ 2)⁻¹ := by
      rw [zpow_neg, zpow_ofNat]
    rw [hpow1, hpow2, hpow3]
    have hs_ne : s ≠ 0 := hs.ne'
    field_simp [hs_ne]
  · have hgen : ∀ K V₀ V : ℝ, 0 < V₀ → 0 < V →
        intrinsic3DMeshSpeedSq K V₀ V = K * (V / V₀) ^ (2 / 3 : ℝ) := by
      intro K V₀ V hV₀ hV
      unfold intrinsic3DMeshSpeedSq
      have hVdiv_pos : 0 < V / V₀ := div_pos hV hV₀
      have hdiv_eq : K * (V / V₀) ^ (-(1 / 3 : ℝ)) / (V₀ / V) =
          K * ((V / V₀) ^ (-(1 / 3 : ℝ)) * (V / V₀) ^ (1 : ℝ)) := by
        rw [Real.rpow_one]
        field_simp [hV₀.ne', hV.ne']
      rw [hdiv_eq, ← Real.rpow_add hVdiv_pos]
      norm_num
    refine ⟨hgen, ?_⟩
    intro V₀ Φ Ψ hV₀
    have hV₀_ne : V₀ ≠ 0 := hV₀.ne'
    have hexp_pow : (Real.exp (3 * Ψ)) ^ (2 / 3 : ℝ) = Real.exp (2 * Ψ) := by
      rw [← Real.exp_mul]
      congr 1; ring
    have h1 : intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ V₀ = Real.exp (2 * Φ) := by
      rw [hgen _ V₀ V₀ hV₀ hV₀, div_self hV₀_ne, Real.one_rpow, mul_one]
    have h2 : intrinsic3DMeshSpeedSq 1 V₀ (Real.exp (3 * Ψ) * V₀) = Real.exp (2 * Ψ) := by
      rw [hgen 1 V₀ _ hV₀ (mul_pos (Real.exp_pos _) hV₀), mul_div_cancel_right₀ _ hV₀_ne,
        one_mul, hexp_pow]
    have h3 : intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ (Real.exp (3 * Ψ) * V₀) =
        Real.exp (2 * (Φ + Ψ)) := by
      rw [hgen _ V₀ _ hV₀ (mul_pos (Real.exp_pos _) hV₀), mul_div_cancel_right₀ _ hV₀_ne,
        hexp_pow, ← Real.exp_add]
      congr 1; ring
    refine ⟨h1, h2, h3, ?_⟩
    intro hΨΦ
    rw [h3, hΨΦ]
    congr 1; ring

end Part2Emergent3p1DGWAndIntrinsic3DMeshEikonal

/-! ##########################################################################################
    PART 3: COSMOLOGICAL CONSTANT `Λ_ind` BOSONIC NO-GO, STANDARD MODEL SUPERTRACE
            OBSTRUCTION, & EXACT UNIMODULAR CONSERVED-SIMPLEX-COUNT DECOUPLING LAW
    ########################################################################################## -/

section Part3CosmologicalConstantNoGoAndUnimodularDecoupling

/-- 4D one-loop quartic induced cosmological constant `Λ_ind = c₀ (N_B - N_F) / a⁴` at UV
lattice spacing `a > 0` for `N_B` bosonic and `N_F` fermionic species. -/
def lambdaInd4D (c₀ N_B N_F a : ℝ) : ℝ :=
  c₀ * (N_B - N_F) / a ^ 4

/-- Cosmological constant 4-volume action term `S_Λ(Λ, V) = Λ * V`. -/
def cosmoVolumeAction (Λ V : ℝ) : ℝ :=
  Λ * V

/-- Total proper 4-volume `∑_{σ} vol_4(σ)` of a finite simplicial 4-manifold. -/
def totalSimplicial4Volume {m : ℕ} (vol4 : Fin m → ℝ) : ℝ :=
  ∑ σ : Fin m, vol4 σ

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
1. **(3A) Sharp Pure-Bosonic `Λ_ind` No-Go & Standard Model Supertrace Obstruction:**
   For every `c₀ > 0` and UV cutoff `a > 0`:
   - Every pure bosonic `MotherPrimitive` oscillator substrate (`N_B > 0, N_F = 0`) has strictly
     positive quartic vacuum energy `lambdaInd4D c₀ N_B 0 a > 0` (`≠ 0`), and `lambdaInd4D = 0 ↔ N_B = N_F`;
   - For the Standard Model particle content (`N_B = 28` gauge/Higgs bosonic helicities,
     `N_F = 90` Weyl-fermion degrees of freedom), `Str[1] = 28 - 90 = -62 ≠ 0` and
     `lambdaInd4D c₀ 28 90 a < 0` strictly;
2. **(3B) Exact Unimodular / Conserved-Simplex-Count Decoupling Law:**
   - For ANY finite simplicial 4-manifold whose fluctuations conserve total proper 4-volume
     `totalSimplicial4Volume vol4 = V₀` (in particular, a conserved-simplex-count fluid with
     `m` simplices of mean proper volume `v₀` so `V₀ = m * v₀`), the cosmological action variation
     `cosmoVolumeAction Λ (totalSimplicial4Volume vol4) - cosmoVolumeAction Λ V₀ = 0` vanishes
     **identically for EVERY `Λ ∈ ℝ`**;
   - Conversely, on ANY unconstrained global conformal volume scaling `V = e^{4 ω} V₀` (`ω ≠ 0`,
     `V₀ > 0`, `Λ ≠ 0`), `cosmoVolumeAction Λ (e^{4 ω} V₀) - cosmoVolumeAction Λ V₀ = Λ V₀ (e^{4 ω} - 1) ≠ 0`. -/
theorem cosmological_constant_bosonic_nogo_and_unimodular_conserved_count_decoupling_law :
    (∀ c₀ a : ℝ, 0 < c₀ → 0 < a →
      (∀ N_B : ℝ, 0 < N_B → 0 < lambdaInd4D c₀ N_B 0 a) ∧
      (∀ N_B N_F : ℝ, lambdaInd4D c₀ N_B N_F a = 0 ↔ N_B = N_F) ∧
      ((28 : ℝ) - 90 = -62 ∧ lambdaInd4D c₀ 28 90 a < 0)) ∧
    ((∀ {m : ℕ} (vol4 : Fin m → ℝ) (V₀ Λ : ℝ),
        totalSimplicial4Volume vol4 = V₀ →
        cosmoVolumeAction Λ (totalSimplicial4Volume vol4) - cosmoVolumeAction Λ V₀ = 0) ∧
      (∀ (m : ℕ) (v₀ Λ : ℝ),
        totalSimplicial4Volume (fun _ : Fin m => v₀) = (m : ℝ) * v₀ ∧
        cosmoVolumeAction Λ (totalSimplicial4Volume (fun _ : Fin m => v₀)) -
          cosmoVolumeAction Λ ((m : ℝ) * v₀) = 0) ∧
      (∀ Λ V₀ ω : ℝ, Λ ≠ 0 → 0 < V₀ → ω ≠ 0 →
        cosmoVolumeAction Λ (Real.exp (4 * ω) * V₀) - cosmoVolumeAction Λ V₀ =
          Λ * V₀ * (Real.exp (4 * ω) - 1) ∧
        cosmoVolumeAction Λ (Real.exp (4 * ω) * V₀) - cosmoVolumeAction Λ V₀ ≠ 0)) := by
  refine ⟨?_, ?_⟩
  · intro c₀ a hc₀ ha
    have ha4 : 0 < a ^ 4 := pow_pos ha 4
    refine ⟨?_, ?_, ?_⟩
    · intro N_B hNB
      unfold lambdaInd4D
      rw [sub_zero]
      exact div_pos (mul_pos hc₀ hNB) ha4
    · intro N_B N_F
      unfold lambdaInd4D
      constructor
      · intro h
        have hnum : c₀ * (N_B - N_F) = 0 := (div_eq_zero_iff.mp h).resolve_right ha4.ne'
        have hsub : N_B - N_F = 0 := (mul_eq_zero.mp hnum).resolve_left hc₀.ne'
        linarith
      · intro h; rw [h, sub_self, mul_zero, zero_div]
    · refine ⟨by norm_num, ?_⟩
      unfold lambdaInd4D
      have hnum : c₀ * ((28 : ℝ) - 90) < 0 := by linarith
      exact div_neg_of_neg_of_pos hnum ha4
  · refine ⟨?_, ?_, ?_⟩
    · intro m vol4 V₀ Λ hvol
      rw [hvol, sub_self]
    · intro m v₀ Λ
      have hsum : totalSimplicial4Volume (fun _ : Fin m => v₀) = (m : ℝ) * v₀ := by
        unfold totalSimplicial4Volume
        simp [nsmul_eq_mul]
      exact ⟨hsum, by rw [hsum, sub_self]⟩
    · intro Λ V₀ ω hΛ hV₀ hω
      have hfac : cosmoVolumeAction Λ (Real.exp (4 * ω) * V₀) - cosmoVolumeAction Λ V₀ =
          Λ * V₀ * (Real.exp (4 * ω) - 1) := by
        unfold cosmoVolumeAction; ring
      refine ⟨hfac, ?_⟩
      rw [hfac]
      have h4ω : 4 * ω ≠ 0 := mul_ne_zero (by norm_num) hω
      have hexp_ne : Real.exp (4 * ω) - 1 ≠ 0 := by
        intro heq
        have h1 : Real.exp (4 * ω) = Real.exp 0 := by rw [Real.exp_zero]; linarith
        exact h4ω (Real.exp_injective h1)
      exact mul_ne_zero (mul_ne_zero hΛ hV₀.ne') hexp_ne

end Part3CosmologicalConstantNoGoAndUnimodularDecoupling

/-! ##########################################################################################
    PART 4: `.rooted` (`eft_interface_bridged`) MASTER BRIDGE & NON-VACUOUS WITNESS
            WIRING RUNG-0 `SubstrateSpec` + `Module 47` + `Module 110` + `Module 111` + PARTS 1–3
    ########################################################################################## -/

section Part4RootedSingleGraph4DSakharovBridge

/-- **Part 4A Master Bridge (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`) plus
`Module 47`, `Module 110`, and `Module 111` directly into the actual conjuncts proved below:
1. Vacuum living `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) K_∞ = 0`,
   `K_∞ > 0`, `F_Bessel K_∞ > 0`) and `√2` fixed-spatial-cutoff `G_ind` scaling at `K_∞ / 2`;
2. Stipulated 4D static Newtonian Hessian ratios (`det = -16`, `-H_{01}/H_{11} = 1`,
   `H_{11}/H_{h_+ h_+} = -4`), direct 4D stationary equivalence `Ψ = Φ` (strictly minimizing in `Ψ`
   at fixed `Φ`), solid-shear degradation `γ_PPN(m_s²) < 1` for `m_s² > 0`, and `SL(3, ℤ)` volume
   preservation on the 3D Dehn shear `dehn3`;
3. Conditional Wick-rotated spin-2 dispersion equivalence (`c_τ = c_z > 0 → (c_τ ω² - c_z k_z² = 0 ↔ ω² = k_z²)`)
   and scale-invariant intrinsic 3D P1-FEM eikonal specializations (`e^{2Φ}`, `e^{2Φ}`, `e^{4Φ}`);
4. Pure-bosonic `Λ_ind > 0` no-go, Standard Model `Str[1] = -62` (`Λ_ind < 0`), and exact
   total-4-volume-preserving unimodular decoupling (`∑ vol_4 = V₀ → δS_Λ = 0` for all `Λ ∈ ℝ`). -/
theorem canonical_living_single_graph_4d_sakharov_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    let K_soft := K_inf / 2
    let dehn3 : Matrix (Fin 3) (Fin 3) ℤ := !![1, 1, 0; 0, 1, 0; 0, 0, 1]
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    sakharovGInd 1 K_soft / sakharovGInd 1 K_inf = Real.sqrt 2 ∧
    (eh4DNewtonianHessian.det = -16 ∧
      -eh4DNewtonianHessian 0 1 / eh4DNewtonianHessian 1 1 = 1 ∧
      eh4DNewtonianHessian 1 1 / eh4DGWHessian = -4 ∧
      (∀ κ kSq ρ Φ Ψ : ℝ, 0 < κ → 0 < kSq →
        ((4 * κ * kSq * (Ψ - Φ) = 0 ∧ -4 * κ * kSq * Ψ + ρ = 0) ↔
          (Ψ = Φ ∧ 4 * κ * kSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ))) ∧
      gammaPPNSolidShear 0 = 1 ∧
      (∀ mSq : ℝ, 0 < mSq → gammaPPNSolidShear mSq < 1)) ∧
    (dehn3.det = 1 ∧ dehn3 * dehn3.adjugate = 1 ∧
      ∀ B : Matrix (Fin 3) (Fin 3) ℝ, (dehn3.map (Int.cast : ℤ → ℝ) * B).det = B.det) ∧
    ((∀ c_τ c_z ω k_z : ℝ, 0 < c_z → c_τ = c_z →
        (lorentzGWDispersionResidual c_τ c_z ω k_z = 0 ↔ ω ^ 2 = k_z ^ 2)) ∧
      (∀ V₀ Φ : ℝ, 0 < V₀ →
        intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ V₀ = Real.exp (2 * Φ) ∧
        intrinsic3DMeshSpeedSq 1 V₀ (Real.exp (3 * Φ) * V₀) = Real.exp (2 * Φ) ∧
        intrinsic3DMeshSpeedSq (Real.exp (2 * Φ)) V₀ (Real.exp (3 * Φ) * V₀) = Real.exp (4 * Φ))) ∧
    (0 < lambdaInd4D 1 1 0 1 ∧
      lambdaInd4D 1 28 90 1 < 0 ∧
      ∀ {m : ℕ} (vol4 : Fin m → ℝ) (V₀ Λ : ℝ),
        totalSimplicial4Volume vol4 = V₀ →
        cosmoVolumeAction Λ (totalSimplicial4Volume vol4) - cosmoVolumeAction Λ V₀ = 0) := by
  dsimp only
  have h111 := canonical_living_microscopic_fluid_sakharov_bridge S hr4
  dsimp only at h111
  obtain ⟨hvac, hKpos, hFpos, _, _, _, _, ⟨_, _, hGrat, _⟩⟩ := h111
  have h1 := four_dim_static_newtonian_sakharov_psi_equals_phi_and_shear_degradation_law
  have h2 := emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law
  have h3 := cosmological_constant_bosonic_nogo_and_unimodular_conserved_count_decoupling_law
  have hdehn3_det : (!![(1 : ℤ), 1, 0; 0, 1, 0; 0, 0, 1] : Matrix (Fin 3) (Fin 3) ℤ).det = 1 := by
    simp [Matrix.det_fin_three]
  have hdehn3 := h1.2.2.2.1 !![(1 : ℤ), 1, 0; 0, 1, 0; 0, 0, 1] hdehn3_det
  refine ⟨hvac, hKpos, hFpos, hGrat,
    ⟨h1.1.2.1, h1.1.2.2.2.1, h1.1.2.2.2.2,
      fun κ kSq ρ Φ Ψ hκ hk => (h1.2.1 κ kSq ρ Φ Ψ hκ hk).2.2.2,
      h1.2.2.1.2.1,
      fun mSq hm => (h1.2.2.1.2.2.1 mSq hm).2⟩,
    ⟨hdehn3_det, hdehn3.1, hdehn3.2.2⟩,
    ⟨fun c_τ c_z ω k_z hcz heq => (h2.1 c_τ c_z 0 k_z ω 0 0 hcz heq).2.2, ?_⟩,
    ⟨(h3.1 1 1 one_pos one_pos).1 1 one_pos,
      (h3.1 1 1 one_pos one_pos).2.2.2,
      fun vol4 V₀ Λ hvol => h3.2.1 vol4 V₀ Λ hvol⟩⟩
  intro V₀ Φ hV₀
  have hopt := h2.2.2.2 V₀ Φ Φ hV₀
  exact ⟨hopt.1, hopt.2.1, hopt.2.2.2 rfl⟩

/-- **Part 4B Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_living_single_graph_4d_sakharov_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_single_graph_4d_sakharov_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      sakharovGInd 1 (S.K_4D / 2) / sakharovGInd 1 S.K_4D = Real.sqrt 2 ∧
      gammaPPNSolidShear 0 = 1 ∧
      gammaPPNSolidShear 1 = 1 / 3 ∧
      0 < lambdaInd4D 1 1 0 1 := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_single_graph_4d_sakharov_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hGrat, ⟨_, _, _, _, hgam0, _⟩, _, _, ⟨hlam_pos, _, _⟩⟩ := hbr
  have hgam1 : gammaPPNSolidShear 1 = 1 / 3 := by unfold gammaPPNSolidShear; norm_num
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hGrat, hgam0, hgam1, hlam_pos⟩

end Part4RootedSingleGraph4DSakharovBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 112)
    ########################################################################################## -/

section RegisteredNodes

def node_four_dim_static_newtonian_sakharov_psi_equals_phi_and_shear_degradation_law : NodeMeta :=
  { decl := ``four_dim_static_newtonian_sakharov_psi_equals_phi_and_shear_degradation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Matrix.det_fin_two, Matrix.mul_adjugate, Matrix.adjugate_mul, Matrix.det_mul, RingHom.map_det, HasDerivAt, nlinarith}",
      "MODEL: stipulated 4D Euclidean static metric Einstein-Hilbert model density e^{Phi-Psi}(-4 Phi' Psi' + 2 (Psi')^2), 2x2 Newtonian Hessian H = [[0,-4],[-4,4]] vs stipulated linearized GW H_{h+h+} = -1, solid-shear-penalized static Sakharov energy E_solid(Phi, Psi; m_s^2), unimodular SL(3, Z) 3D integer remeshing matrices, and 3D bulk energy U_bulk3D(c, delta)",
      "SCOPE: proves directly in the registered headline (1A) exact 2x2 saddle Hessian det = -16, H_{00}/H_{11} = 0, -H_{01}/H_{11} = 1, and H_{11}/H_{h+h+} = -4 on the stipulated model definitions; (1B) strict global minimization in Psi at fixed Phi and exact saddle stationary equivalence Psi = Phi (gamma_PPN = +1); (1C) exact solid-shear degradation gamma_PPN(m_s^2) = (2 - m_s^2)/(2 + m_s^2) < 1 strictly decreasing for m_s^2 > 0; and (1D) exact SL(3, Z) integer invertibility & 3D volume preservation vs positive local bulk stiffness 9 c > 0 at delta = 0 (not globally convex for large negative strain). HARD BOUNDARY: algebraic, variational, and lattice-group identities on stipulated continuum models; dynamical 3D fluid melting and discrete 4D heat-kernel extraction are audited empirically in EXP-LP-112"
    ],
    title := "PART 1 (MOD 112) — DIRECT 4D NEWTONIAN SAKHAROV `Ψ = Φ`, SOLID-SHEAR DEGRADATION, & `SL(3, ℤ)` REMESHING",
    paper := "Foundation/Rung2_Matter_3D/LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw.lean (Module 112, Part 1)" }

def node_emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law : NodeMeta :=
  { decl := ``emergent_3p1d_gw_dispersion_and_intrinsic_3d_mesh_eikonal_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.mul_rpow, Real.rpow_add, Real.rpow_mul, Real.exp_mul, Real.exp_add, field_simp}",
      "MODEL: 4D Euclidean spin-2 kinetic energy (1/2)(c_tau k_tau^2 + c_z k_z^2)(h_+^2 + h_x^2), Wick-rotated Lorentzian dispersion c_tau omega^2 - c_z k_z^2 = 0, scale-invariant intrinsic 3D tetrahedral P1-FEM Dirichlet weight K (V/V_0)^(-1/3) V gSq, and single-graph intrinsic optical wave speed c_coord^2 = (K (V/V_0)^(-1/3)) / (V_0/V)",
      "SCOPE: proves directly in the registered headline (2A) conditional on equal positive kinetic coefficients c_tau = c_z > 0, the defined Wick-rotated Lorentzian dispersion residual vanishes iff omega^2 = k_z^2 (c_GW^2 = 1); (2B) exact spatial dilation invariance of intrinsic 3D tetrahedral Dirichlet energy under V -> s^3 V, gSq -> s^(-2) gSq; and (2C) exact zero-ADM optical eikonal speed c_coord^2 = K (V/V_0)^(2/3), yielding e^(2 Phi) for K-only, e^(2 Psi) for Mesh-G, and e^(2(Phi+Psi)) = e^(4 Phi) at Psi = Phi for Mesh-Full. HARD BOUNDARY: conditional dispersion identity and continuum algebraic eikonal laws; discrete 4D Delaunay k=0-subtracted kinetic isotropy and finite-wavepacket 3D Delaunay propagation are audited in EXP-LP-112"
    ],
    title := "PART 2 (MOD 112) — EMERGENT 3+1D `c_GW = 1` DISPERSION & SCALE-INVARIANT INTRINSIC 3D MESH EIKONAL LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw.lean (Module 112, Part 2)" }

def node_cosmological_constant_bosonic_nogo_and_unimodular_conserved_count_decoupling_law : NodeMeta :=
  { decl := ``cosmological_constant_bosonic_nogo_and_unimodular_conserved_count_decoupling_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_const, Real.exp_injective, div_pos, div_neg_of_neg_of_pos}",
      "MODEL: 4D one-loop quartic induced cosmological constant Lambda_ind = c_0 (N_B - N_F) / a^4, simplicial 4-volume sum_{sigma} vol_4(sigma), and cosmological volume action S_Lambda = Lambda * V",
      "SCOPE: proves directly in the registered headline (3A) strict positivity Lambda_ind > 0 for every pure-bosonic MotherPrimitive oscillator substrate (N_B > 0, N_F = 0), exact cancellation biconditional Lambda_ind = 0 iff N_B = N_F, and Standard Model supertrace obstruction Str[1] = 28 - 90 = -62 (Lambda_ind < 0); and (3B) exact vanishing variation S_Lambda(V) - S_Lambda(V_0) = 0 on all total-4-volume-preserving fluctuations (in particular conserved simplex count m with uniform fixed simplex volume v_0; conserved simplex count alone does NOT conserve total proper volume when simplex volumes vary freely) for every Lambda, contrasted with nonzero variation Lambda V_0 (e^(4 omega) - 1) != 0 under unconstrained conformal volume scaling whenever Lambda != 0, V_0 > 0, and omega != 0. HARD BOUNDARY: conditional unimodular decoupling removes Lambda_ind from volume-preserving variations but does NOT dynamically cancel Lambda_ind or explain the small observed cosmological integration constant Lambda_obs"
    ],
    title := "PART 3 (MOD 112) — BOSONIC `Λ_ind` NO-GO & UNIMODULAR CONSERVED-SIMPLEX-COUNT DECOUPLING LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw.lean (Module 112, Part 3)" }

def node_canonical_living_single_graph_4d_sakharov_bridge : NodeMeta :=
  { decl := ``canonical_living_single_graph_4d_sakharov_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod111.{canonical_living_microscopic_fluid_sakharov_bridge, sakharovGInd}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired to vacuum CliffordCLR equilibrium, fixed-spatial-cutoff sqrt(2) G_ind scaling, stipulated 4D Newtonian Hessian & direct stationary equivalence Psi = Phi, solid-shear gamma_PPN degradation, SL(3, Z) 3D shear volume preservation, conditional Wick-rotated spin-2 dispersion equivalence, scale-invariant zero-ADM 3D mesh eikonal e^(4 Phi), and bosonic Lambda_ind no-go + total-4-volume unimodular decoupling",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all conjuncts proved directly in the headline (vacuum equilibrium, sqrt(2) fixed-cutoff G_ind scaling, 4D Newtonian Hessian ratios & stationary Psi = Phi equivalence, solid-shear degradation, SL(3, Z) volume preservation, conditional dispersion equivalence, zero-ADM eikonal specializations, bosonic Lambda_ind no-go, SM Str[1] = -62, and total-4-volume unimodular decoupling). HARD BOUNDARY (eft_interface_bridged): conditional formal interface only — does NOT construct discrete 3D/4D Delaunay spectra inside Lean, does NOT prove autonomous single-evolving-graph emergence, does NOT prove the non-perturbative 4D CDT (N_4 -> inf) continuum limit, and does NOT dynamically derive Lambda_obs"
    ],
    title := "PART 4A (MOD 112) — `.rooted` SINGLE-GRAPH 3D FLUID, 4D SAKHAROV `Ψ = Φ`, & UNIMODULAR `Λ` BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw.lean (Module 112, Part 4)" }

def node_canonical_living_single_graph_4d_sakharov_witness : NodeMeta :=
  { decl := ``canonical_living_single_graph_4d_sakharov_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_single_graph_4d_sakharov_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, sqrt(2) living G_ind scaling at K_inf / 2, gamma_PPN(0) = 1 vs gamma_PPN(1) = 1/3, and positive bosonic Lambda_ind. HARD BOUNDARY (eft_interface_bridged): conditional existence witness only; non-perturbative 4D CDT continuum limit and Lambda_obs origin remain explicitly open"
    ],
    title := "PART 4B (MOD 112) — NON-VACUOUS SINGLE-GRAPH 4D SAKHAROV & UNIMODULAR WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw.lean (Module 112, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingSingleGraph3DFluid4DSakharovPsiEqualsPhiAndUnimodularLambdaLaw
