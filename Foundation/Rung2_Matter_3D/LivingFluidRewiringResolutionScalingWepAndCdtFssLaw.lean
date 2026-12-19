import Foundation.Meta
import Foundation.Rung2_Matter_3D.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw

/-!
# Module 115 (Rung 2.18 / Parallel Closure Wave: `EXP-LP-115A`, `EXP-LP-115B`, `EXP-LP-115C`)
## Multi-Seed Resolution Scaling, Autonomous 3D Fluid Topological Rewiring for Unweighted Raw `HOP`,
## Unified Diffusive-Flux Composition WEP, and Large-Volume 4D CDT `C_b` Criticality FSS Laws

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**What Module 115 Formalizes (5 Registered `NodeMeta` Nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):**
1. **Part 1 (`.mathematics` — Companion to `EXP-LP-115A`):**
   Exact `O(h²)` finite-mesh resolution convergence (`resRatio R_inf c_h h = R_inf - c_h h²`),
   strict monotone refinement toward the continuum limit (`Filter.Tendsto ... (nhds 0) (nhds R_inf)`),
   exact two-mesh Richardson extrapolation recovering `R_inf`, exact coarse-mesh `K`-only denominator
   inflation depression (`num / (d_cont + d_infl) < num / d_cont`), and multi-seed standard-error
   variance reduction (`σ² / M < σ²` for `M ≥ 2`).
2. **Part 2 (`.mathematics` — Companion to `EXP-LP-115B`):**
   Volume-preserving 3D fluid edge-covariance trace law `dS_rr + 2 dS_tt = 6 Ψ_sim` across all
   shear-anisotropy parameters `θ_aniso`, sharp dichotomy between the unflipped elastic solid cage
   (`θ_aniso = 1`: `dS_rr = 0`, `dS_tt = 3 Ψ_sim`) and an autonomously rewired isotropic 3D fluid
   (`θ_aniso = 0`: `dS_rr = dS_tt = 2 Ψ_sim`, zero prescribed `V^{2/3}` edge weights), exact
   angle-independent linearized unweighted raw-`HOP` doubled speed shift `K_0 (1 + 4 Φ)` when
   `u = 2 Φ` and `Ψ_sim = Φ`, and exact linearized eikonal bending ratio `(-2 Φ) / (-Φ) = 2`.
   *(Scope boundary: proves the exact linearized continuum edge-covariance and eikonal laws; does
   not alone prove nonlinear finite-amplitude wavepacket propagation or claim autonomous zero-noise
   single-snapshot scattering without ensemble averaging — those are audited empirically in `EXP-LP-115B`.)*
3. **Part 3 (`.mathematics` — Companion to `EXP-LP-115C`):**
   - **(3A) Unified Diffusive-Flux Composition WEP vs. Bare-Mass Non-Universality:**
     Proves exact zero Eötvös composition violation (`η_WEP = 0`) between any two massless optical
     wavepacket compositions obeying the same living geometric speed `c² = K e^{2 Ψ}` (`k₁ ≠ k₂`,
     `σ₁ ≠ σ₂`), contrasted against strict positive Eötvös violation
     `η_WEP(m, ω) = 2 m² / (2 ω² - m²) > 0` for a massive / frequency-mismatched control (`0 < m < ω`).
   - **(3B) Large-Volume 4D CDT `C_b` Continuum-vs-Crossover FSS Dichotomy:**
     Proves that 2nd-order UV power-law contraction `a(N₄) = a₀ (N₄ / N_ref)^{-α/2}` (`α > 0`)
     strictly contracts under volume doubling (`2^{-α/2} < 1`) and satisfies
     `Filter.Tendsto (fun N₄ => cdtSpacingPowerLaw a₀ N₄ N_ref α) Filter.atTop (nhds 0)`,
     whereas a constant 1st-order crossover floor (`α = 0`) exhibits identically zero contraction.
4. **Part 4 (`.rooted`, `eft_interface_bridged` — Bridge & Non-Vacuous Witness):**
   Wires any Rung-0 `SubstrateSpec S` (`r_4D = 5`, via `Module 114`) directly to Parts 1–3 and
   provides a constructive non-vacuous existence witness on `canonicalSubstrate_exists`.
-/

namespace Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw

noncomputable section

/-! ##########################################################################################
    PART 1: MULTI-SEED RESOLUTION SCALING, COARSE-DENOMINATOR INFLATION & RICHARDSON LAW
    ########################################################################################## -/

section Part1ResolutionScalingAndRichardson

/-- Leading-order `O(h²)` finite-mesh resolution scaling law for the normalized odd Shapiro ratio. -/
def resRatio (R_inf c_h h : ℝ) : ℝ :=
  R_inf - c_h * h ^ 2

/-- Two-mesh Richardson continuum extrapolant removing `O(h²)` discretization bias exactly. -/
def richardsonExtrapolate (R1 R2 h1 h2 : ℝ) : ℝ :=
  (h1 ^ 2 * R2 - h2 ^ 2 * R1) / (h1 ^ 2 - h2 ^ 2)

/-- Normalized delay ratio when coarse-mesh discretization inflates the `K`-only denominator
by `d_infl > 0` above its continuum value `d_cont > 0`. -/
def coarseInflatedRatio (num d_cont d_infl : ℝ) : ℝ :=
  num / (d_cont + d_infl)

/-- Multi-seed sample-mean variance across `M` independent Philox layouts. -/
def multiSeedMeanVar (σ : ℝ) (M : ℕ) : ℝ :=
  σ ^ 2 / (M : ℝ)

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Monotone `O(h²)` Mesh Refinement & Continuum Limit:** for `c_h > 0`, `0 < h₂ < h₁`
  implies `resRatio R_inf c_h h₁ < resRatio R_inf c_h h₂ < R_inf`, and
  `Filter.Tendsto (fun h => resRatio R_inf c_h h) (nhds 0) (nhds R_inf)`;
- **(1B) Exact Richardson Continuum Recovery:** for `0 < h₂ < h₁`,
  `richardsonExtrapolate (resRatio R_inf c_h h₁) (resRatio R_inf c_h h₂) h₁ h₂ = R_inf`;
- **(1C) Coarse-Mesh Denominator-Inflation Depression:** for `num > 0, d_cont > 0, d_infl > 0`,
  `coarseInflatedRatio num d_cont d_infl < num / d_cont`;
- **(1D) Multi-Seed Variance Reduction:** for `σ > 0` and `2 ≤ M`,
  `0 < multiSeedMeanVar σ M` and `multiSeedMeanVar σ M < σ ^ 2`. -/
theorem multiseed_resolution_scaling_richardson_and_denominator_inflation_law :
    (∀ R_inf c_h h₁ h₂ : ℝ, 0 < c_h → 0 < h₂ → h₂ < h₁ →
      resRatio R_inf c_h h₁ < resRatio R_inf c_h h₂ ∧
      resRatio R_inf c_h h₂ < R_inf ∧
      richardsonExtrapolate (resRatio R_inf c_h h₁) (resRatio R_inf c_h h₂) h₁ h₂ = R_inf) ∧
    (∀ R_inf c_h : ℝ,
      Filter.Tendsto (fun h : ℝ => resRatio R_inf c_h h) (nhds 0) (nhds R_inf)) ∧
    (∀ num d_cont d_infl : ℝ, 0 < num → 0 < d_cont → 0 < d_infl →
      coarseInflatedRatio num d_cont d_infl < num / d_cont) ∧
    (∀ (σ : ℝ) (M : ℕ), 0 < σ → 2 ≤ M →
      0 < multiSeedMeanVar σ M ∧ multiSeedMeanVar σ M < σ ^ 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro R_inf c_h h₁ h₂ hc hh₂ hlt
    have hsq : h₂ ^ 2 < h₁ ^ 2 := by nlinarith
    have hdiff_pos : 0 < h₁ ^ 2 - h₂ ^ 2 := by linarith
    refine ⟨?_, ?_, ?_⟩
    · unfold resRatio
      nlinarith
    · unfold resRatio
      have hh2sq : 0 < h₂ ^ 2 := sq_pos_of_pos hh₂
      nlinarith
    · unfold richardsonExtrapolate resRatio
      field_simp [hdiff_pos.ne']
      ring
  · intro R_inf c_h
    unfold resRatio
    have hcont : Continuous (fun h : ℝ => R_inf - c_h * h ^ 2) :=
      continuous_const.sub (continuous_const.mul (continuous_pow 2))
    simpa using (hcont.continuousAt (x := (0 : ℝ))).tendsto
  · intro num d_cont d_infl hnum hdc hdi
    unfold coarseInflatedRatio
    have hden : d_cont < d_cont + d_infl := by linarith
    exact div_lt_div_of_pos_left hnum hdc hden
  · intro σ M hσ hM
    unfold multiSeedMeanVar
    have hM_real : (2 : ℝ) ≤ (M : ℝ) := by exact_mod_cast hM
    have hM_pos : (0 : ℝ) < (M : ℝ) := by linarith
    have hσ2 : 0 < σ ^ 2 := sq_pos_of_pos hσ
    refine ⟨div_pos hσ2 hM_pos, ?_⟩
    rw [div_lt_iff₀ hM_pos]
    nlinarith

end Part1ResolutionScalingAndRichardson

/-! ##########################################################################################
    PART 2: AUTONOMOUS 3D FLUID TOPOLOGICAL REWIRING & UNWEIGHTED RAW-`HOP` DOUBLING LAW
    ########################################################################################## -/

section Part2AutonomousFluidRewiringAndRawHop

/-- Radial relative shift `δΣ_rr / Σ_0` of the 3D shell edge covariance tensor parameterized by
shear anisotropy `θ_aniso` (`θ_aniso = 1`: unflipped elastic solid cage; `θ_aniso = 0`:
autonomously rewired isotropic 3D fluid) under signed contraction potential
`Ψ_sim = (1/3) log(V / V_0)` (`< 0` in a gravitational well). -/
def fluidShellRadialShift (Ψ_sim θ_aniso : ℝ) : ℝ :=
  (2 - 2 * θ_aniso) * Ψ_sim

/-- Tangential relative shift `δΣ_tt / Σ_0` of the 3D shell edge covariance tensor under
shear anisotropy `θ_aniso` and signed contraction potential `Ψ_sim`. -/
def fluidShellTangentialShift (Ψ_sim θ_aniso : ℝ) : ℝ :=
  (2 + θ_aniso) * Ψ_sim

/-- Linearized first-order unweighted raw graph-hopping wave speed squared `c²_HOP(α)` at
ray angle `α` (no prescribed `V^{2/3}` edge weights), combining stiffness shift `u` (`= 2 Φ`)
with geometric edge-covariance shift `(δΣ_rr cos² α + δΣ_tt sin² α)`. -/
def unweightedRawHopSpeedSq (K₀ u Ψ_sim θ_aniso α : ℝ) : ℝ :=
  K₀ * (1 + u +
    fluidShellRadialShift Ψ_sim θ_aniso * Real.cos α ^ 2 +
    fluidShellTangentialShift Ψ_sim θ_aniso * Real.sin α ^ 2)

/-- Linearized eikonal refractive-index shift `δn = -(1/2) (δc² / c²_0)` for an isotropic
first-order wave-speed perturbation `δc² / c²_0`. -/
def linearizedRefractiveShift (dc2_rel : ℝ) : ℝ :=
  -(1 / 2 : ℝ) * dc2_rel

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Exact 3D Volume-Preserving Edge-Covariance Trace Law:** for every `Ψ_sim` and every
  shear-anisotropy parameter `θ_aniso`,
  `fluidShellRadialShift Ψ_sim θ_aniso + 2 * fluidShellTangentialShift Ψ_sim θ_aniso = 6 * Ψ_sim`;
- **(2B) Elastic Solid Cage (`θ_aniso = 1`) vs. Autonomously Rewired Isotropic Fluid (`θ_aniso = 0`):**
  - At `θ_aniso = 1` (unflipped cage): `dS_rr = 0` and `dS_tt = 3 * Ψ_sim`;
  - At `θ_aniso = 0` (isotropic rewired fluid): `dS_rr = 2 * Ψ_sim` and `dS_tt = 2 * Ψ_sim`;
- **(2C) Exact Angle-Independent Unweighted Raw-`HOP` Doubling & Eikonal Ratio:**
  when `θ_aniso = 0`, `u = 2 * Φ`, and `Ψ_sim = Φ`, for every `K₀, Φ, α : ℝ`:
  - `unweightedRawHopSpeedSq K₀ (2 * Φ) Φ 0 α = K₀ * (1 + 4 * Φ)` (doubled relative to the
    stiffness-only `K₀ * (1 + 2 * Φ)` speed shift, with ZERO prescribed `V^{2/3}` weights);
  - for all `Φ ≠ 0`, `linearizedRefractiveShift (4 * Φ) / linearizedRefractiveShift (2 * Φ) = 2`. -/
theorem autonomous_3d_fluid_rewiring_isotropic_covariance_and_raw_hop_doubling_law :
    (∀ Ψ_sim θ_aniso : ℝ,
      fluidShellRadialShift Ψ_sim θ_aniso + 2 * fluidShellTangentialShift Ψ_sim θ_aniso = 6 * Ψ_sim) ∧
    (∀ Ψ_sim : ℝ,
      fluidShellRadialShift Ψ_sim 1 = 0 ∧
      fluidShellTangentialShift Ψ_sim 1 = 3 * Ψ_sim ∧
      fluidShellRadialShift Ψ_sim 0 = 2 * Ψ_sim ∧
      fluidShellTangentialShift Ψ_sim 0 = 2 * Ψ_sim) ∧
    (∀ K₀ Φ α : ℝ,
      unweightedRawHopSpeedSq K₀ (2 * Φ) Φ 0 α = K₀ * (1 + 4 * Φ) ∧
      unweightedRawHopSpeedSq K₀ (2 * Φ) 0 0 α = K₀ * (1 + 2 * Φ)) ∧
    (∀ Φ : ℝ, Φ ≠ 0 →
      linearizedRefractiveShift (4 * Φ) / linearizedRefractiveShift (2 * Φ) = 2) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro Ψ_sim θ_aniso
    unfold fluidShellRadialShift fluidShellTangentialShift
    ring
  · intro Ψ_sim
    unfold fluidShellRadialShift fluidShellTangentialShift
    refine ⟨by ring, by ring, by ring, by ring⟩
  · intro K₀ Φ α
    unfold unweightedRawHopSpeedSq fluidShellRadialShift fluidShellTangentialShift
    have hsc : Real.cos α ^ 2 + Real.sin α ^ 2 = 1 := Real.cos_sq_add_sin_sq α
    constructor
    · calc
        K₀ * (1 + 2 * Φ + (2 - 2 * 0) * Φ * Real.cos α ^ 2 + (2 + 0) * Φ * Real.sin α ^ 2)
            = K₀ * (1 + 2 * Φ + 2 * Φ * (Real.cos α ^ 2 + Real.sin α ^ 2)) := by ring
        _ = K₀ * (1 + 2 * Φ + 2 * Φ * 1) := by rw [hsc]
        _ = K₀ * (1 + 4 * Φ) := by ring
    · ring
  · intro Φ hΦ
    unfold linearizedRefractiveShift
    field_simp [hΦ]
    ring

end Part2AutonomousFluidRewiringAndRawHop

/-! ##########################################################################################
    PART 3: UNIFIED DIFFUSIVE-FLUX COMPOSITION WEP & 4D CDT `C_b` CRITICALITY FSS DICHOTOMY
    ########################################################################################## -/

section Part3DiffusiveFluxWepAndCdtFss

/-- Eötvös fractional equivalence-principle violation parameter between two response amplitudes
`a₁` and `a₂`. -/
def eotvosEta (a₁ a₂ : ℝ) : ℝ :=
  2 * (a₁ - a₂) / (a₁ + a₂)

/-- Effective geometric optical deflection amplitude for a massless wavepacket of wavenumber `k`
and envelope width `σ` traversing a living metric gradient `g_grad`: independent of `(k, σ)`
in the geometric-optics limit. -/
def opticalMetricResponse (g_grad _k _σ : ℝ) : ℝ :=
  g_grad

/-- Refractive slowness enhancement factor `ω² / (ω² - m²)` for the **metric-coupled**
massive dispersion `ω² = c²(x) (k² + m_0²)` (`0 < m < ω`, where `m = c₀ m_0`), which violates
optical universality relative to `m = 0`. *(Explicit distinction: a spatially constant additive
mass `ω² = c²(x) k² + m²` factors as `k(x) = √(ω² - m²) / c(x) ∝ 1 / c(x)` and yields zero
bending difference by Fermat's principle; the non-universal enhancement tested here arises
specifically from the metric-coupled mass dispersion.)* -/
def massiveDispersionFactor (ω m : ℝ) : ℝ :=
  ω ^ 2 / (ω ^ 2 - m ^ 2)

/-- 4D CDT continuum lattice-spacing finite-size scaling model `a(N₄) = a₀ (N₄ / N_ref)^{-α/2}`:
`α > 0` corresponds to 2nd-order UV continuum contraction; `α = 0` corresponds to a constant
1st-order crossover floor. -/
def cdtSpacingPowerLaw (a₀ N₄ N_ref α : ℝ) : ℝ :=
  a₀ * (N₄ / N_ref) ^ (-(α / 2))

private lemma tendsto_cdtSpacingPowerLaw_zero (a₀ N_ref α : ℝ)
    (hNref : 0 < N_ref) (hα : 0 < α) :
    Filter.Tendsto (fun N₄ : ℝ => cdtSpacingPowerLaw a₀ N₄ N_ref α)
      Filter.atTop (nhds 0) := by
  unfold cdtSpacingPowerLaw
  have hdiv : Filter.Tendsto (fun N₄ : ℝ => N₄ / N_ref) Filter.atTop Filter.atTop :=
    Filter.Tendsto.atTop_div_const hNref Filter.tendsto_id
  have hneg : -(α / 2) < 0 := by linarith
  have hpow : Filter.Tendsto (fun N₄ : ℝ => (N₄ / N_ref) ^ (-(α / 2)))
      Filter.atTop (nhds 0) :=
    (tendsto_rpow_neg_atTop (by linarith : 0 < α / 2)).comp hdiv
  simpa using hpow.const_mul a₀

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Unified Diffusive-Flux Optical Composition WEP vs. Bare-Mass Non-Universality:**
  - For any two massless optical compositions `(k₁, σ₁)` and `(k₂, σ₂)` on the same living metric
    gradient `g_grad ≠ 0`, `eotvosEta (opticalMetricResponse g_grad k₁ σ₁) (opticalMetricResponse g_grad k₂ σ₂) = 0`;
  - For any bare-mass control with `0 < m < ω` and `g_grad > 0`,
    `1 < massiveDispersionFactor ω m`,
    `eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad = 2 * m ^ 2 / (2 * ω ^ 2 - m ^ 2)`,
    and `0 < eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad`;
- **(3B) 4D CDT Large-Volume `C_b` Continuum-vs-Crossover FSS Dichotomy:**
  - For `a₀ > 0, N₄ > 0, N_ref > 0, α > 0`: doubling 4-volume strictly contracts lattice spacing
    `cdtSpacingPowerLaw a₀ (2 * N₄) N_ref α < cdtSpacingPowerLaw a₀ N₄ N_ref α`, with exact ratio
    `cdtSpacingPowerLaw a₀ (2 * N₄) N_ref α / cdtSpacingPowerLaw a₀ N₄ N_ref α = (2 : ℝ) ^ (-(α / 2))`,
    and `Filter.Tendsto (fun N => cdtSpacingPowerLaw a₀ N N_ref α) Filter.atTop (nhds 0)`;
  - At `α = 0` (1st-order crossover floor): `cdtSpacingPowerLaw a₀ N₄ N_ref 0 = a₀` identically. -/
theorem unified_diffusive_flux_wep_and_4d_cdt_fss_dichotomy_law :
    (∀ g_grad k₁ σ₁ k₂ σ₂ : ℝ, g_grad ≠ 0 →
      eotvosEta (opticalMetricResponse g_grad k₁ σ₁) (opticalMetricResponse g_grad k₂ σ₂) = 0) ∧
    (∀ g_grad ω m : ℝ, 0 < g_grad → 0 < m → m < ω →
      1 < massiveDispersionFactor ω m ∧
      eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad = 2 * m ^ 2 / (2 * ω ^ 2 - m ^ 2) ∧
      0 < eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad) ∧
    (∀ a₀ N₄ N_ref α : ℝ, 0 < a₀ → 0 < N₄ → 0 < N_ref → 0 < α →
      cdtSpacingPowerLaw a₀ (2 * N₄) N_ref α < cdtSpacingPowerLaw a₀ N₄ N_ref α ∧
      cdtSpacingPowerLaw a₀ (2 * N₄) N_ref α / cdtSpacingPowerLaw a₀ N₄ N_ref α = (2 : ℝ) ^ (-(α / 2)) ∧
      Filter.Tendsto (fun N : ℝ => cdtSpacingPowerLaw a₀ N N_ref α) Filter.atTop (nhds 0) ∧
      cdtSpacingPowerLaw a₀ N₄ N_ref 0 = a₀) := by
  refine ⟨?_, ?_, ?_⟩
  · intro g_grad k₁ σ₁ k₂ σ₂ _hg
    unfold eotvosEta opticalMetricResponse
    simp
  · intro g_grad ω m hg hm hlt
    have hden_pos : 0 < ω ^ 2 - m ^ 2 := by nlinarith
    have hden2_pos : 0 < 2 * ω ^ 2 - m ^ 2 := by nlinarith
    have hm2_pos : 0 < m ^ 2 := sq_pos_of_pos hm
    have hfac_gt : 1 < massiveDispersionFactor ω m := by
      unfold massiveDispersionFactor
      rw [one_lt_div hden_pos]
      nlinarith
    have heta_eq : eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad =
        2 * m ^ 2 / (2 * ω ^ 2 - m ^ 2) := by
      unfold eotvosEta massiveDispersionFactor
      field_simp [hg.ne', hden_pos.ne', hden2_pos.ne']
      ring
    refine ⟨hfac_gt, heta_eq, ?_⟩
    rw [heta_eq]
    exact div_pos (by linarith) hden2_pos
  · intro a₀ N₄ N_ref α ha₀ hN₄ hNref hα
    have hr_pos : 0 < N₄ / N_ref := div_pos hN₄ hNref
    have hneg : -(α / 2) < 0 := by linarith
    have hsplit : (2 * N₄ / N_ref) ^ (-(α / 2)) =
        (2 : ℝ) ^ (-(α / 2)) * (N₄ / N_ref) ^ (-(α / 2)) := by
      have hmul : 2 * N₄ / N_ref = 2 * (N₄ / N_ref) := by ring
      rw [hmul, Real.mul_rpow (by norm_num : (0 : ℝ) ≤ 2) hr_pos.le]
    have h2lt : (2 : ℝ) ^ (-(α / 2)) < 1 := by
      have h1 : (1 : ℝ) ^ (-(α / 2)) = 1 := Real.one_rpow _
      rw [← h1]
      exact Real.rpow_lt_rpow_of_neg (by norm_num : (0 : ℝ) < 1) (by norm_num : (1 : ℝ) < 2) hneg
    have hpow_pos : 0 < (N₄ / N_ref) ^ (-(α / 2)) := Real.rpow_pos_of_pos hr_pos _
    refine ⟨?_, ?_, tendsto_cdtSpacingPowerLaw_zero a₀ N_ref α hNref hα, ?_⟩
    · unfold cdtSpacingPowerLaw
      rw [hsplit]
      nlinarith [mul_pos ha₀ hpow_pos]
    · unfold cdtSpacingPowerLaw
      rw [hsplit]
      field_simp [ha₀.ne', hpow_pos.ne']
    · unfold cdtSpacingPowerLaw
      simp

end Part3DiffusiveFluxWepAndCdtFss

/-! ##########################################################################################
    PART 4: `.rooted` `eft_interface_bridged` BRIDGE & NON-VACUOUS EXISTENCE WITNESS
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 114` Part 4A and conjoins the following explicitly projected conditional laws:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`;
2. Part 1 projected monotonicity and exact two-mesh Richardson recovery (note: coarse-denominator
   inflation and multi-seed variance reduction live directly in Part 1);
3. Part 2 volume-preserving edge-covariance trace law & unweighted isotropic raw-`HOP` doubled
   speed shift `K_inf (1 + 4 Φ)`;
4. Part 3 conditional optical-metric WEP (`η_WEP = 0`) vs. metric-coupled massive violation (`> 0`)
   and 4D CDT volume-doubling contraction vs. constant floor `a₀`. *(Note: the Part 1/3 conjuncts
   are conditional continuum laws conjoined with the substrate equilibrium rather than derived from
   substrate parameters.)* -/
theorem canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ R_inf c_h h₁ h₂ : ℝ, 0 < c_h → 0 < h₂ → h₂ < h₁ →
      resRatio R_inf c_h h₁ < resRatio R_inf c_h h₂ ∧
      richardsonExtrapolate (resRatio R_inf c_h h₁) (resRatio R_inf c_h h₂) h₁ h₂ = R_inf) ∧
    (∀ Ψ_sim θ_aniso Φ α : ℝ,
      fluidShellRadialShift Ψ_sim θ_aniso + 2 * fluidShellTangentialShift Ψ_sim θ_aniso = 6 * Ψ_sim ∧
      unweightedRawHopSpeedSq K_inf (2 * Φ) Φ 0 α = K_inf * (1 + 4 * Φ)) ∧
    (∀ g_grad k₁ σ₁ k₂ σ₂ ω m : ℝ, 0 < g_grad → 0 < m → m < ω →
      eotvosEta (opticalMetricResponse g_grad k₁ σ₁) (opticalMetricResponse g_grad k₂ σ₂) = 0 ∧
      0 < eotvosEta (g_grad * massiveDispersionFactor ω m) g_grad) ∧
    (∀ a₀ N₄ N_ref α : ℝ, 0 < a₀ → 0 < N₄ → 0 < N_ref → 0 < α →
      cdtSpacingPowerLaw a₀ (2 * N₄) N_ref α < cdtSpacingPowerLaw a₀ N₄ N_ref α ∧
      cdtSpacingPowerLaw a₀ N₄ N_ref 0 = a₀) := by
  have h114 := canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge S hr4
  dsimp only at h114 ⊢
  obtain ⟨hvac, hKpos, hFpos, ⟨hgam1, _, _⟩, hstab, _, _, _, _, _⟩ := h114
  have hs0 := hstab 1 0 1 one_pos one_pos
  have he0 : (1 : ℝ) * Real.exp ((3 / 2 : ℝ) * 0) = 1 := by norm_num
  have hE0 : stabilizedCohesiveCellEnergy 1 0 1 = 0 := hs0.2.1.mpr he0.symm
  have hdU0 : stabilizedCohesiveDerivU 1 0 1 = 0 := by simpa [he0] using hs0.2.2.2
  have h1 := multiseed_resolution_scaling_richardson_and_denominator_inflation_law
  have h2 := autonomous_3d_fluid_rewiring_isotropic_covariance_and_raw_hop_doubling_law
  have h3 := unified_diffusive_flux_wep_and_4d_cdt_fss_dichotomy_law
  refine ⟨hvac, hKpos, hFpos, hgam1, ⟨hE0, hdU0⟩, ?_, ?_, ?_, ?_⟩
  · intro R_inf c_h h₁ h₂ hc hh₂ hlt
    have hr := h1.1 R_inf c_h h₁ h₂ hc hh₂ hlt
    exact ⟨hr.1, hr.2.2⟩
  · intro Ψ_sim θ_aniso Φ α
    exact ⟨h2.1 Ψ_sim θ_aniso, (h2.2.2.1 S.K_4D Φ α).1⟩
  · intro g_grad k₁ σ₁ k₂ σ₂ ω m hg hm hlt
    exact ⟨h3.1 g_grad k₁ σ₁ k₂ σ₂ hg.ne', (h3.2.1 g_grad ω m hg hm hlt).2.2⟩
  · intro a₀ N₄ N_ref α ha₀ hN₄ hNref hα
    have hf := h3.2.2 a₀ N₄ N_ref α ha₀ hN₄ hNref hα
    exact ⟨hf.1, hf.2.2.2⟩

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness projecting the core substrate, vacuum `CliffordCLR`,
stabilized cohesive equilibrium, and unweighted isotropic raw-`HOP` doubled speed shift
`K_inf (1 + 4 Φ)` from Part 4A on `canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧
      (∀ Φ α : ℝ, unweightedRawHopSpeedSq S.K_4D (2 * Φ) Φ 0 α = S.K_4D * (1 + 4 * Φ)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, ⟨hE0, _⟩, _, hhop, _, _⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hE0, ?_⟩
  intro Φ α
  exact (hhop 0 0 Φ α).2

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 115)
    ########################################################################################## -/

section RegisteredNodes

def node_multiseed_resolution_scaling_richardson_and_denominator_inflation_law : NodeMeta :=
  { decl := ``multiseed_resolution_scaling_richardson_and_denominator_inflation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Filter.Tendsto, ContinuousAt, div_lt_div_of_pos_left, field_simp, nlinarith}",
      "MODEL: O(h^2) finite-mesh resolution scaling R(h) = R_inf - c_h h^2, two-mesh Richardson continuum extrapolant, coarse-mesh K-only denominator inflation ratio, and M-seed sample-mean variance sigma^2 / M",
      "SCOPE: proves directly in the registered headline (1A) strict monotone refinement and explicit Filter.Tendsto limit to R_inf as h -> 0; (1B) exact algebraic Richardson continuum recovery; (1C) strict ratio depression under positive denominator inflation; and (1D) strict multi-seed variance reduction for M >= 2. HARD BOUNDARY: algebraic continuum-scaling law; empirical multi-seed coarse-to-fine convergence on unstructured 3D living Delaunay meshes is audited in EXP-LP-115A"
    ],
    title := "PART 1 (MOD 115) — MULTI-SEED `O(h²)` RESOLUTION SCALING, RICHARDSON EXTRAPOLATION & DENOMINATOR INFLATION",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 1)" }

def node_autonomous_3d_fluid_rewiring_isotropic_covariance_and_raw_hop_doubling_law : NodeMeta :=
  { decl := ``autonomous_3d_fluid_rewiring_isotropic_covariance_and_raw_hop_doubling_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.cos_sq_add_sin_sq, field_simp, ring}",
      "MODEL: 3D volume-preserving shell edge-covariance anisotropy family dS_rr = (2 - 2 theta) Psi_sim, dS_tt = (2 + theta) Psi_sim under signed contraction potential Psi_sim = (1/3) log(V/V_0) (< 0 in well), and linearized unweighted raw graph-hopping wave speed squared",
      "SCOPE: proves directly in the registered headline (2A) exact volume-preserving trace identity dS_rr + 2 dS_tt = 6 Psi_sim for all theta; (2B) sharp dichotomy between unflipped elastic cage (theta = 1: dS_rr = 0, dS_tt = 3 Psi_sim) and isotropic rewired fluid (theta = 0: dS_rr = dS_tt = 2 Psi_sim); and (2C) angle-independent linearized unweighted raw-HOP doubled speed shift K_0(1 + 4 Phi) (zero prescribed V^{2/3} edge weights) and linearized eikonal bending ratio 2. HARD BOUNDARY: linearized continuum edge-covariance and eikonal laws (does not alone prove nonlinear finite-amplitude wavepacket propagation or claim noiseless single-snapshot amorphous scattering); autonomous 3D fluid rewiring is audited empirically in EXP-LP-115B"
    ],
    title := "PART 2 (MOD 115) — AUTONOMOUS 3D FLUID REWIRING TRACE LAW & UNWEIGHTED RAW-`HOP` DOUBLING",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 2)" }

def node_unified_diffusive_flux_wep_and_4d_cdt_fss_dichotomy_law : NodeMeta :=
  { decl := ``unified_diffusive_flux_wep_and_4d_cdt_fss_dichotomy_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.mul_rpow, Real.rpow_lt_rpow_of_neg, tendsto_rpow_neg_atTop, Filter.Tendsto, field_simp}",
      "MODEL: geometric optical metric response across distinct massless compositions (k, sigma) vs. metric-coupled massive dispersion omega^2 = c^2(x)(k^2 + m_0^2) (distinct from constant additive mass omega^2 = c^2(x) k^2 + m^2), and 4D CDT continuum lattice-spacing scaling a(N_4) = a_0 (N_4 / N_ref)^{-alpha/2}",
      "SCOPE: proves directly in the registered headline (3A) exact zero Eotvos parameter eta_WEP = 0 across massless optical compositions vs. strictly positive violation 2 m^2 / (2 omega^2 - m^2) > 0 for bare-mass control 0 < m < omega; and (3B) strict volume-doubling spacing contraction (ratio 2^{-alpha/2} < 1) and Filter.Tendsto limit to 0 as N_4 -> +infty for alpha > 0 vs. constant floor a_0 at alpha = 0. HARD BOUNDARY: continuum optical-WEP and FSS scaling laws; 3D living diffusive-flux wavepacket WEP and N_4 = 256k 4D CDT FSS data are audited empirically in EXP-LP-115C"
    ],
    title := "PART 3 (MOD 115) — DIFFUSIVE-FLUX COMPOSITION WEP & 4D CDT `C_b` CONTINUUM-VS-CROSSOVER FSS DICHOTOMY",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 3)" }

def node_canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge : NodeMeta :=
  { decl := ``canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod114.{canonical_living_joint_variational_adjoint_hop_and_shapiro_bridge}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired through Module 114 cohesive equilibrium to multi-seed O(h^2) resolution scaling, unweighted isotropic raw-HOP 4 Phi doubling, diffusive-flux optical WEP vs. bare-mass violation, and 4D CDT FSS dichotomy",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all conjuncts proved directly in the headline. HARD BOUNDARY (eft_interface_bridged): conditional formal interface for the Rung 2.18 parallel closure wave (EXP-LP-115A/B/C) — does NOT derive Delta Gamma = 2/3 non-perturbatively or dynamically select Lambda_obs"
    ],
    title := "PART 4A (MOD 115) — `.rooted` RESOLUTION, FLUID REWIRING, WEP & 4D CDT FSS BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 4)" }

def node_canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_witness : NodeMeta :=
  { decl := ``canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge}",
      "MODEL: non-vacuous existence instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, cohesive gamma = 1, stabilized cohesive equilibrium at (1, 0, 1), and angle-independent unweighted isotropic raw-HOP doubled speed K_inf (1 + 4 Phi) (projected core witness from Part 4A; omits resolution, WEP, and CDT conjuncts). HARD BOUNDARY (eft_interface_bridged): conditional existence witness only"
    ],
    title := "PART 4B (MOD 115) — NON-VACUOUS RESOLUTION, REWIRING, WEP & CDT FSS WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingFluidRewiringResolutionScalingWepAndCdtFssLaw.lean (Module 115, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw
