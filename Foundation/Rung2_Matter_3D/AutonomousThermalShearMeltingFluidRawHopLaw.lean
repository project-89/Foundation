import Foundation.Meta
import Foundation.Rung2_Matter_3D.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw

/-!
# Module 116 (Rung 2.19 / Target 3C-1d — Closing Track B's Open Boundary: `EXP-LP-116`)
## Autonomous 3D Living Fluid Thermal Shear-Melting, Fixed-Wall Lagrange Volume Conservation,
## Exact Unweighted Raw-`HOP` Gradient Doubling, and CRN-vs-Independent Variance Reduction Laws

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (Closing `EXP-LP-115B R2`'s Open Frontier):**
In `EXP-LP-115B R2`, unweighted raw graph-hopping (`K_ij = (K_i + K_j)/2`, zero prescribed
`V^{2/3}` edge weights) doubled eikonal bending (`2.256×`) and delay (`1.961×`) on fixed
vacuum walls once a cohesive density pattern (`ρ ∝ e^{-3u/2}`) was initialized, whereas
unbiased 5-pass local Lloyd relaxation stalled at `~1.15×` because local Lloyd diffuses mass
only as `O(h²)` per pass. Module 116 and its companion experiment `EXP-LP-116` formalize and
test the first-principles statistical-mechanics resolution directly inside the single canonical
joint variational energy functional `E_tot(X) = F_field(X, u*(X)) + α_mech (E_coh^stab + E_qual)`
of Module 114 (ZERO `e^{-3u/2}` density thinning, ZERO weighted-Lloyd cheat, ZERO `V^{2/3}` edge
weights, FIXED outer vacuum walls, and persistent physical atoms `0..N-1`):
1. **Part 1 (`.mathematics`):** Zero-temperature solid-cage glass arrest (`kramersFlipRate → 0`
   as `T → 0⁺`) vs. finite-temperature overdamped Langevin shear-melting (`θ(t) = θ₀ e^{-t/τ} → 0`),
   proving exact collapse of the radial-tangential edge-covariance anisotropy `3 θ(t) Ψ_sim → 0`
   while preserving the 3D volume trace `6 Ψ_sim` at every time `t`.
2. **Part 2 (`.mathematics`):** Under an assumed spatially constant fixed-wall finite-box pressure
   shift `Ψ_fixed(r) = Ψ(r) - Ψ_bar`: proves `g_fixed = 1 - Ψ_bar / Ψ_shell ∈ (0, 1)` with
   `Filter.Tendsto ... (nhds 0) (nhds 1)`, exact squared-speed spatial derivative
   (`HasDerivAt` of unweighted isotropic raw-`HOP` speed squared equals `4 K₀ Φ'` vs. `2 K₀ Φ'` for
   stiffness-only — **exact `2×` squared-speed gradient ratio for every constant `Ψ_bar`**), and
   fixed-wall speed-shift ratio `1 + g_fixed → 2` as `Ψ_bar → 0`. *(Does not derive the Lagrange
   constraint from a variational problem or integrate a nonlinear chord delay — those are audited
   empirically in `EXP-LP-116`.)*
3. **Part 3 (`.mathematics`):** Assuming matching marginal expectations (`μ₁' = μ₁, μ₂' = μ₂`) and
   positive pairing covariance (`cov > 0`), proves that paired `CRN` and independent-noise difference
   estimators share identical expectation while `cov > 0` strictly reduces variance (`v₁ + v₂ - 2 cov < v₁ + v₂`).
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Bridge & non-vacuous witness instantiating
   any Rung-0 `SubstrateSpec S` (`r_4D = 5`) via Module 115 onto the explicitly projected
   conjuncts of Parts 1–3. *(Hard boundary: proves conditional continuum/statistical-mechanics
   laws; autonomous 3D finite-box Langevin convergence, persistent-atom Delaunay rewiring, and
   direct 3D unweighted raw-`HOP` wavepacket bending are audited empirically in `EXP-LP-116`.)*
-/

namespace Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.LivingFluidRewiringResolutionScalingWepAndCdtFssLaw

noncomputable section

/-! ##########################################################################################
    PART 1: THERMAL SHEAR-MELTING, KRAMERS CAGE ARREST & ISOTROPY RELAXATION LAW
    ########################################################################################## -/

section Part1ThermalShearMeltingAndCageArrest

/-- Kramers / Arrhenius topological neighbor-swap rate `ν₀ exp(-ΔE_flip / T)` across a 3D
Delaunay flip energy barrier `ΔE_flip > 0` at fluid temperature `T > 0`. -/
def kramersFlipRate (ν₀ ΔE_flip T : ℝ) : ℝ :=
  ν₀ * Real.exp (-(ΔE_flip / T))

/-- Exponential relaxation of the solid-cage deviatoric shear anisotropy parameter
`θ(t) = θ₀ exp(-t / τ_melt)` under finite-temperature fluid shear-melting (`τ_melt > 0`). -/
def shearMeltAnisotropy (θ₀ τ_melt t : ℝ) : ℝ :=
  θ₀ * Real.exp (-(t / τ_melt))

private lemma tendsto_kramersFlipRate_zero (ν₀ ΔE_flip : ℝ) (hΔ : 0 < ΔE_flip) :
    Filter.Tendsto (fun T : ℝ => kramersFlipRate ν₀ ΔE_flip T)
      (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) := by
  unfold kramersFlipRate
  have hinv : Filter.Tendsto (fun T : ℝ => T⁻¹) (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
    tendsto_inv_nhdsGT_zero
  have hmul : Filter.Tendsto (fun T : ℝ => ΔE_flip * T⁻¹)
      (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop :=
    Filter.Tendsto.const_mul_atTop hΔ hinv
  have hdiv : Filter.Tendsto (fun T : ℝ => ΔE_flip / T)
      (nhdsWithin 0 (Set.Ioi 0)) Filter.atTop := by
    simpa [div_eq_mul_inv] using hmul
  have hexp : Filter.Tendsto (fun T : ℝ => Real.exp (-(ΔE_flip / T)))
      (nhdsWithin 0 (Set.Ioi 0)) (nhds 0) :=
    (Real.tendsto_exp_neg_atTop_nhds_zero).comp hdiv
  simpa using hexp.const_mul ν₀

private lemma tendsto_shearMeltAnisotropy_zero (θ₀ τ_melt : ℝ) (hτ : 0 < τ_melt) :
    Filter.Tendsto (fun t : ℝ => shearMeltAnisotropy θ₀ τ_melt t)
      Filter.atTop (nhds 0) := by
  unfold shearMeltAnisotropy
  have hdiv : Filter.Tendsto (fun t : ℝ => t / τ_melt) Filter.atTop Filter.atTop :=
    Filter.Tendsto.atTop_div_const hτ Filter.tendsto_id
  have hexp : Filter.Tendsto (fun t : ℝ => Real.exp (-(t / τ_melt))) Filter.atTop (nhds 0) :=
    (Real.tendsto_exp_neg_atTop_nhds_zero).comp hdiv
  simpa using hexp.const_mul θ₀

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Zero-Temperature Cage Arrest vs. Thermal Fluid Mobility:** for `ν₀ > 0, ΔE_flip > 0`,
  and `0 < T₁ < T₂`: `0 < kramersFlipRate ν₀ ΔE_flip T₁ < kramersFlipRate ν₀ ΔE_flip T₂`,
  and `kramersFlipRate ν₀ ΔE_flip T → 0` as `T → 0⁺`;
- **(1B) Monotone Shear-Melting Relaxation & Isotropic Limit:** for `θ₀ > 0, τ_melt > 0` and
  `0 < t₁ < t₂`: `0 < shearMeltAnisotropy θ₀ τ_melt t₂ < shearMeltAnisotropy θ₀ τ_melt t₁ < θ₀`,
  and `shearMeltAnisotropy θ₀ τ_melt t → 0` as `t → +∞`;
- **(1C) Exact Anisotropy Collapse at Constant 3D Volume Trace:** for all `Ψ_sim, θ₀, τ_melt, t`,
  - `fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) - fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) = 3 * shearMeltAnisotropy θ₀ τ_melt t * Ψ_sim`,
  - `fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) + 2 * fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) = 6 * Ψ_sim`,
  - and for `τ_melt > 0`, the directional anisotropy tends to `0` as `t → +∞`. -/
theorem thermal_shear_melting_barrier_and_anisotropy_relaxation_law :
    (∀ ν₀ ΔE_flip T₁ T₂ : ℝ, 0 < ν₀ → 0 < ΔE_flip → 0 < T₁ → T₁ < T₂ →
      0 < kramersFlipRate ν₀ ΔE_flip T₁ ∧
      kramersFlipRate ν₀ ΔE_flip T₁ < kramersFlipRate ν₀ ΔE_flip T₂ ∧
      Filter.Tendsto (fun T : ℝ => kramersFlipRate ν₀ ΔE_flip T)
        (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)) ∧
    (∀ θ₀ τ_melt t₁ t₂ : ℝ, 0 < θ₀ → 0 < τ_melt → 0 < t₁ → t₁ < t₂ →
      0 < shearMeltAnisotropy θ₀ τ_melt t₂ ∧
      shearMeltAnisotropy θ₀ τ_melt t₂ < shearMeltAnisotropy θ₀ τ_melt t₁ ∧
      shearMeltAnisotropy θ₀ τ_melt t₁ < θ₀ ∧
      Filter.Tendsto (fun t : ℝ => shearMeltAnisotropy θ₀ τ_melt t)
        Filter.atTop (nhds 0)) ∧
    (∀ Ψ_sim θ₀ τ_melt t : ℝ,
      fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) -
        fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) =
        3 * shearMeltAnisotropy θ₀ τ_melt t * Ψ_sim ∧
      fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) +
        2 * fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) =
        6 * Ψ_sim) ∧
    (∀ Ψ_sim θ₀ τ_melt : ℝ, 0 < τ_melt →
      Filter.Tendsto
        (fun t : ℝ =>
          fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) -
            fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t))
        Filter.atTop (nhds 0)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro ν₀ ΔE_flip T₁ T₂ hν hΔ hT₁ hlt
    have hdiv : ΔE_flip / T₂ < ΔE_flip / T₁ := div_lt_div_of_pos_left hΔ hT₁ hlt
    have hexp_lt : Real.exp (-(ΔE_flip / T₁)) < Real.exp (-(ΔE_flip / T₂)) :=
      Real.exp_lt_exp.mpr (by linarith)
    refine ⟨mul_pos hν (Real.exp_pos _), ?_, tendsto_kramersFlipRate_zero ν₀ ΔE_flip hΔ⟩
    unfold kramersFlipRate
    exact mul_lt_mul_of_pos_left hexp_lt hν
  · intro θ₀ τ_melt t₁ t₂ hθ hτ ht₁ hlt
    have hdiv1 : 0 < t₁ / τ_melt := div_pos ht₁ hτ
    have hdiv12 : t₁ / τ_melt < t₂ / τ_melt := div_lt_div_of_pos_right hlt hτ
    have hexp21 : Real.exp (-(t₂ / τ_melt)) < Real.exp (-(t₁ / τ_melt)) :=
      Real.exp_lt_exp.mpr (by linarith)
    have hexp10 : Real.exp (-(t₁ / τ_melt)) < 1 := by
      simpa using Real.exp_lt_exp.mpr (by linarith : -(t₁ / τ_melt) < 0)
    refine ⟨mul_pos hθ (Real.exp_pos _), ?_, ?_, tendsto_shearMeltAnisotropy_zero θ₀ τ_melt hτ⟩
    · unfold shearMeltAnisotropy
      exact mul_lt_mul_of_pos_left hexp21 hθ
    · unfold shearMeltAnisotropy
      nlinarith
  · intro Ψ_sim θ₀ τ_melt t
    unfold fluidShellRadialShift fluidShellTangentialShift
    constructor <;> ring
  · intro Ψ_sim θ₀ τ_melt hτ
    have hlim := tendsto_shearMeltAnisotropy_zero θ₀ τ_melt hτ
    have heq : (fun t : ℝ =>
        fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) -
          fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t)) =
        (fun t : ℝ => (3 * Ψ_sim) * shearMeltAnisotropy θ₀ τ_melt t) := by
      ext t
      unfold fluidShellRadialShift fluidShellTangentialShift
      ring
    rw [heq]
    simpa using hlim.const_mul (3 * Ψ_sim)

end Part1ThermalShearMeltingAndCageArrest

/-! ##########################################################################################
    PART 2: FIXED-WALL FINITE-BOX VOLUME CONSERVATION & EXACT UNWEIGHTED RAW-`HOP` GRADIENT LAW
    ########################################################################################## -/

section Part2FixedWallConservationAndRawHopGradient

/-- Effective cohesive volume-response ratio `g_fixed = 1 - Ψ_bar / Ψ_shell` inside a fixed-wall
finite box where global volume conservation enforces `δV_fixed(r)/V₀ = 3 (Ψ(r) - Ψ_bar)`. -/
def fixedWallCohesiveRatio (Ψ_shell Ψ_bar : ℝ) : ℝ :=
  1 - Ψ_bar / Ψ_shell

/-- Linearized unweighted raw graph-hopping wave speed squared inside a fixed-wall finite box
with spatially constant Lagrange wall-pressure shift `Ψ_bar` (`K_e = (K_i + K_j)/2`, zero
prescribed `V^{2/3}` edge weights). -/
def fixedWallUnweightedRawHopSpeedSq (K₀ u Ψ Ψ_bar θ_aniso α : ℝ) : ℝ :=
  unweightedRawHopSpeedSq K₀ u (Ψ - Ψ_bar) θ_aniso α

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Finite-Box Cohesive Compression & Infinite-Box Limit:** for any gravitational well
  `Ψ_shell < Ψ_bar` with `Ψ_bar < 0`, `0 < fixedWallCohesiveRatio Ψ_shell Ψ_bar < 1`, and for
  every `Ψ_shell ≠ 0`, `Filter.Tendsto (fun Ψ_bar => fixedWallCohesiveRatio Ψ_shell Ψ_bar) (nhds 0) (nhds 1)`;
- **(2B) Exact `2×` Unweighted Raw-`HOP` Spatial-Gradient Law Even on Fixed Walls:** for any
  differentiable radial potential `Φ : ℝ → ℝ` with `HasDerivAt Φ Φ' r`, any constant fixed-wall
  pressure shift `Ψ_bar`, and any angle `α`:
  - `HasDerivAt (fun x => fixedWallUnweightedRawHopSpeedSq K₀ (2 * Φ x) (Φ x) Ψ_bar 0 α) (4 * K₀ * Φ') r`,
  - `HasDerivAt (fun x => unweightedRawHopSpeedSq K₀ (2 * Φ x) 0 0 α) (2 * K₀ * Φ') r`,
  - and whenever `K₀ ≠ 0` and `Φ' ≠ 0`, `(4 * K₀ * Φ') / (2 * K₀ * Φ') = 2`;
- **(2C) Fixed-Wall Speed-Shift Ratio `1 + g_fixed → 2`:** for `Φ ≠ 0`,
  `(2 * Φ + 2 * (Φ - Ψ_bar)) / (2 * Φ) = 1 + fixedWallCohesiveRatio Φ Ψ_bar`, which tends to `2`
  as `Ψ_bar → 0`;
- **(2D) Fixed-Wall Volume-Preserving Edge-Covariance Trace Law:** for all `Ψ, Ψ_bar, θ_aniso`,
  `fluidShellRadialShift (Ψ - Ψ_bar) θ_aniso + 2 * fluidShellTangentialShift (Ψ - Ψ_bar) θ_aniso = 6 * (Ψ - Ψ_bar)`. -/
theorem fixed_wall_volume_conservation_gradient_doubling_and_delay_limit_law :
    (∀ Ψ_shell Ψ_bar : ℝ, Ψ_shell < Ψ_bar → Ψ_bar < 0 →
      0 < fixedWallCohesiveRatio Ψ_shell Ψ_bar ∧
      fixedWallCohesiveRatio Ψ_shell Ψ_bar < 1) ∧
    (∀ Ψ_shell : ℝ, Ψ_shell ≠ 0 →
      Filter.Tendsto (fun Ψ_bar : ℝ => fixedWallCohesiveRatio Ψ_shell Ψ_bar) (nhds 0) (nhds 1)) ∧
    (∀ (Φ : ℝ → ℝ) (Φ' r K₀ Ψ_bar α : ℝ), HasDerivAt Φ Φ' r →
      HasDerivAt (fun x : ℝ => fixedWallUnweightedRawHopSpeedSq K₀ (2 * Φ x) (Φ x) Ψ_bar 0 α)
        (4 * K₀ * Φ') r ∧
      HasDerivAt (fun x : ℝ => unweightedRawHopSpeedSq K₀ (2 * Φ x) 0 0 α)
        (2 * K₀ * Φ') r ∧
      (K₀ ≠ 0 → Φ' ≠ 0 → (4 * K₀ * Φ') / (2 * K₀ * Φ') = 2)) ∧
    (∀ Φ Ψ_bar : ℝ, Φ ≠ 0 →
      (2 * Φ + 2 * (Φ - Ψ_bar)) / (2 * Φ) = 1 + fixedWallCohesiveRatio Φ Ψ_bar) ∧
    (∀ Φ : ℝ, Φ ≠ 0 →
      Filter.Tendsto (fun Ψ_bar : ℝ => 1 + fixedWallCohesiveRatio Φ Ψ_bar) (nhds 0) (nhds 2)) ∧
    (∀ Ψ Ψ_bar θ_aniso : ℝ,
      fluidShellRadialShift (Ψ - Ψ_bar) θ_aniso +
        2 * fluidShellTangentialShift (Ψ - Ψ_bar) θ_aniso = 6 * (Ψ - Ψ_bar)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro Ψ_shell Ψ_bar hlt hneg
    have hneg_s : Ψ_shell < 0 := by linarith
    have hpos_s : 0 < -Ψ_shell := by linarith
    have hpos_b : 0 < -Ψ_bar := by linarith
    have hblts : -Ψ_bar < -Ψ_shell := by linarith
    have hfrac_pos : 0 < Ψ_bar / Ψ_shell := by
      rw [show Ψ_bar / Ψ_shell = (-Ψ_bar) / (-Ψ_shell) by field_simp [hneg_s.ne]]
      exact div_pos hpos_b hpos_s
    have hfrac_lt1 : Ψ_bar / Ψ_shell < 1 := by
      rw [show Ψ_bar / Ψ_shell = (-Ψ_bar) / (-Ψ_shell) by field_simp [hneg_s.ne], div_lt_one hpos_s]
      exact hblts
    unfold fixedWallCohesiveRatio
    constructor <;> linarith
  · intro Ψ_shell _hΨ
    unfold fixedWallCohesiveRatio
    have hcont : Continuous (fun Ψ_bar : ℝ => 1 - Ψ_bar / Ψ_shell) :=
      continuous_const.sub (continuous_id.div_const Ψ_shell)
    simpa using (hcont.continuousAt (x := (0 : ℝ))).tendsto
  · intro Φ Φ' r K₀ Ψ_bar α hΦ
    have hsc : Real.cos α ^ 2 + Real.sin α ^ 2 = 1 := Real.cos_sq_add_sin_sq α
    have hfun_hop : (fun x : ℝ => fixedWallUnweightedRawHopSpeedSq K₀ (2 * Φ x) (Φ x) Ψ_bar 0 α) =
        (fun x : ℝ => K₀ * (1 - 2 * Ψ_bar) + (4 * K₀) * Φ x) := by
      ext x
      unfold fixedWallUnweightedRawHopSpeedSq unweightedRawHopSpeedSq
        fluidShellRadialShift fluidShellTangentialShift
      calc
        K₀ * (1 + 2 * Φ x + (2 - 2 * 0) * (Φ x - Ψ_bar) * Real.cos α ^ 2 +
            (2 + 0) * (Φ x - Ψ_bar) * Real.sin α ^ 2)
            = K₀ * (1 + 2 * Φ x + 2 * (Φ x - Ψ_bar) * (Real.cos α ^ 2 + Real.sin α ^ 2)) := by ring
        _ = K₀ * (1 + 2 * Φ x + 2 * (Φ x - Ψ_bar) * 1) := by rw [hsc]
        _ = K₀ * (1 - 2 * Ψ_bar) + (4 * K₀) * Φ x := by ring
    have hfun_k : (fun x : ℝ => unweightedRawHopSpeedSq K₀ (2 * Φ x) 0 0 α) =
        (fun x : ℝ => K₀ + (2 * K₀) * Φ x) := by
      ext x
      unfold unweightedRawHopSpeedSq fluidShellRadialShift fluidShellTangentialShift
      ring
    refine ⟨?_, ?_, ?_⟩
    · rw [hfun_hop]
      convert (hasDerivAt_const r (K₀ * (1 - 2 * Ψ_bar))).add (hΦ.const_mul (4 * K₀)) using 1
      ring
    · rw [hfun_k]
      convert (hasDerivAt_const r K₀).add (hΦ.const_mul (2 * K₀)) using 1
      ring
    · intro hK hΦ'
      field_simp [hK, hΦ']
      ring
  · intro Φ Ψ_bar hΦ
    unfold fixedWallCohesiveRatio
    field_simp [hΦ]
  · intro Φ _hΦ
    unfold fixedWallCohesiveRatio
    have hcont : Continuous (fun Ψ_bar : ℝ => 1 + (1 - Ψ_bar / Φ)) :=
      continuous_const.add (continuous_const.sub (continuous_id.div_const Φ))
    convert (hcont.continuousAt (x := (0 : ℝ))).tendsto using 2
    norm_num
  · intro Ψ Ψ_bar θ_aniso
    unfold fluidShellRadialShift fluidShellTangentialShift
    ring

end Part2FixedWallConservationAndRawHopGradient

/-! ##########################################################################################
    PART 3: COMMON-RANDOM-NUMBERS (`CRN`) VS. INDEPENDENT-NOISE UNBIASEDNESS & VARIANCE LAW
    ########################################################################################## -/

section Part3CrnVsIndependentNoise

/-- Expected difference between two arm expectations `μ₁` and `μ₂`. -/
def armExpectationDiff (μ₁ μ₂ : ℝ) : ℝ :=
  μ₁ - μ₂

/-- Variance of a paired common-random-numbers (`CRN`) difference estimator with marginal
variances `v₁, v₂` and pairing covariance `cov`. -/
def crnDiffVariance (v₁ v₂ cov : ℝ) : ℝ :=
  v₁ + v₂ - 2 * cov

/-- Variance of an independent-noise difference estimator (`cov = 0`). -/
def indepDiffVariance (v₁ v₂ : ℝ) : ℝ :=
  v₁ + v₂

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(3A) Shared-Expectation Unbiasedness:** paired CRN and independent-noise difference
  estimators built on arms with equal marginal expectations `μ₁' = μ₁, μ₂' = μ₂` have identical
  expectation `armExpectationDiff μ₁ μ₂ = armExpectationDiff μ₁' μ₂'`;
- **(3B) Strict Variance Reduction & Cauchy–Schwarz Nonnegativity:** for `v₁ > 0, v₂ > 0`:
  - `cov > 0 → crnDiffVariance v₁ v₂ cov < indepDiffVariance v₁ v₂`,
  - `cov ^ 2 ≤ v₁ * v₂ → 0 ≤ crnDiffVariance v₁ v₂ cov`,
  - and `crnDiffVariance v₁ v₂ 0 = indepDiffVariance v₁ v₂`. -/
theorem crn_vs_independent_noise_unbiasedness_and_variance_reduction_law :
    (∀ μ₁ μ₂ μ₁' μ₂' : ℝ, μ₁' = μ₁ → μ₂' = μ₂ →
      armExpectationDiff μ₁ μ₂ = armExpectationDiff μ₁' μ₂') ∧
    (∀ v₁ v₂ cov : ℝ, 0 < v₁ → 0 < v₂ → 0 < cov →
      crnDiffVariance v₁ v₂ cov < indepDiffVariance v₁ v₂) ∧
    (∀ v₁ v₂ cov : ℝ, 0 < v₁ → 0 < v₂ → cov ^ 2 ≤ v₁ * v₂ →
      0 ≤ crnDiffVariance v₁ v₂ cov) ∧
    (∀ v₁ v₂ : ℝ, crnDiffVariance v₁ v₂ 0 = indepDiffVariance v₁ v₂) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro μ₁ μ₂ μ₁' μ₂' h1 h2
    unfold armExpectationDiff
    rw [h1, h2]
  · intro v₁ v₂ cov _hv₁ _hv₂ hcov
    unfold crnDiffVariance indepDiffVariance
    linarith
  · intro v₁ v₂ cov hv₁ hv₂ hcs
    unfold crnDiffVariance
    have hsq : 0 ≤ (v₁ - v₂) ^ 2 := sq_nonneg (v₁ - v₂)
    have hsum_pos : 0 < v₁ + v₂ := by linarith
    have hbound : (2 * cov) ^ 2 ≤ (v₁ + v₂) ^ 2 := by nlinarith
    have hle : 2 * cov ≤ v₁ + v₂ := by nlinarith
    linarith
  · intro v₁ v₂
    unfold crnDiffVariance indepDiffVariance
    ring

end Part3CrnVsIndependentNoise

/-! ##########################################################################################
    PART 4: `.rooted` `eft_interface_bridged` BRIDGE & NON-VACUOUS EXISTENCE WITNESS
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Headline Bridge (`root := .rooted`, `eft_interface_bridged`):**
Constructively instantiates any Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_inf = S.K_4D`) via
`Module 115` Part 4A and conjoins the following explicitly projected conditional laws:
1. Vacuum `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 = 0`), `K_inf > 0`, `F_Bessel K_inf > 0`,
   cohesive `γ_PPN = 1`, and zero-tadpole stabilized cohesive equilibrium at `(1, 0, 1)`
   (`stabilizedCohesiveCellEnergy = 0` and `stabilizedCohesiveDerivU = 0`);
2. Part 1 projected Kramers zero-temperature cage arrest (`kramersFlipRate → 0` as `T → 0⁺`) and
   thermal shear-melting anisotropy collapse `fluidShellTangentialShift - fluidShellRadialShift → 0`
   (note: the constant-trace identity lives directly in Part 1);
3. Part 2 projected squared-speed spatial-gradient derivative `4 K_inf Φ'` vs. `2 K_inf Φ'` (ratio `2`)
   for any assumed constant fixed-wall shift `Ψ_bar`, plus speed-ratio limit `1 + g_fixed → 2`;
4. Part 3 projected CRN vs. independent-noise strict variance reduction under assumed `cov > 0`.
*(Note: Parts 1–3 are conditional continuum/statistical-mechanics laws conjoined with the substrate
equilibrium; empirical 3D Langevin autonomous fluid convergence is audited in `EXP-LP-116`.)* -/
theorem canonical_autonomous_shear_melting_fluid_raw_hop_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧ stabilizedCohesiveDerivU 1 0 1 = 0) ∧
    (∀ ν₀ ΔE_flip : ℝ, 0 < ΔE_flip →
      Filter.Tendsto (fun T : ℝ => kramersFlipRate ν₀ ΔE_flip T)
        (nhdsWithin 0 (Set.Ioi 0)) (nhds 0)) ∧
    (∀ Ψ_sim θ₀ τ_melt : ℝ, 0 < τ_melt →
      Filter.Tendsto
        (fun t : ℝ =>
          fluidShellTangentialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t) -
            fluidShellRadialShift Ψ_sim (shearMeltAnisotropy θ₀ τ_melt t))
        Filter.atTop (nhds 0)) ∧
    (∀ (Φ : ℝ → ℝ) (Φ' r Ψ_bar α : ℝ), HasDerivAt Φ Φ' r →
      HasDerivAt (fun x : ℝ => fixedWallUnweightedRawHopSpeedSq K_inf (2 * Φ x) (Φ x) Ψ_bar 0 α)
        (4 * K_inf * Φ') r ∧
      HasDerivAt (fun x : ℝ => unweightedRawHopSpeedSq K_inf (2 * Φ x) 0 0 α)
        (2 * K_inf * Φ') r ∧
      (Φ' ≠ 0 → (4 * K_inf * Φ') / (2 * K_inf * Φ') = 2)) ∧
    (∀ Φ : ℝ, Φ ≠ 0 →
      Filter.Tendsto (fun Ψ_bar : ℝ => 1 + fixedWallCohesiveRatio Φ Ψ_bar) (nhds 0) (nhds 2)) ∧
    (∀ v₁ v₂ cov : ℝ, 0 < v₁ → 0 < v₂ → 0 < cov →
      crnDiffVariance v₁ v₂ cov < indepDiffVariance v₁ v₂) := by
  have h115 := canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge S hr4
  dsimp only at h115 ⊢
  obtain ⟨hvac, hKpos, hFpos, hgam1, hstab0, _, _, _, _⟩ := h115
  have h1 := thermal_shear_melting_barrier_and_anisotropy_relaxation_law
  have h2 := fixed_wall_volume_conservation_gradient_doubling_and_delay_limit_law
  have h3 := crn_vs_independent_noise_unbiasedness_and_variance_reduction_law
  refine ⟨hvac, hKpos, hFpos, hgam1, hstab0, ?_, ?_, ?_, ?_, ?_⟩
  · intro ν₀ ΔE_flip hΔ
    exact tendsto_kramersFlipRate_zero ν₀ ΔE_flip hΔ
  · intro Ψ_sim θ₀ τ_melt hτ
    exact h1.2.2.2 Ψ_sim θ₀ τ_melt hτ
  · intro Φ Φ' r Ψ_bar α hΦ
    have hd := h2.2.2.1 Φ Φ' r S.K_4D Ψ_bar α hΦ
    refine ⟨hd.1, hd.2.1, fun hΦ' => hd.2.2 hKpos.ne' hΦ'⟩
  · intro Φ hΦ
    exact h2.2.2.2.2.1 Φ hΦ
  · intro v₁ v₂ cov hv₁ hv₂ hcov
    exact h3.2.1 v₁ v₂ cov hv₁ hv₂ hcov

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness projecting the core substrate (`r_4D = 5, r_5D = 7`),
vacuum `CliffordCLR` equilibrium, `K_4D > 0`, `F_Bessel K_4D > 0`, `γ_PPN = 1`, zero cohesive
energy `stabilizedCohesiveCellEnergy 1 0 1 = 0` (omitting `stabilizedCohesiveDerivU`), and exact
fixed-wall unweighted raw-`HOP` `2×` squared-speed derivative from Part 4A on
`canonicalSubstrate_exists`. -/
theorem canonical_autonomous_shear_melting_fluid_raw_hop_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      stabilizedCohesiveCellEnergy 1 0 1 = 0 ∧
      (∀ (Φ : ℝ → ℝ) (Φ' r Ψ_bar α : ℝ), HasDerivAt Φ Φ' r →
        HasDerivAt (fun x : ℝ => fixedWallUnweightedRawHopSpeedSq S.K_4D (2 * Φ x) (Φ x) Ψ_bar 0 α)
          (4 * S.K_4D * Φ') r ∧
        (Φ' ≠ 0 → (4 * S.K_4D * Φ') / (2 * S.K_4D * Φ') = 2)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_autonomous_shear_melting_fluid_raw_hop_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, hgam1, ⟨hE0, _⟩, _, _, hgrad, _, _⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hE0, ?_⟩
  intro Φ Φ' r Ψ_bar α hΦ
  have hd := hgrad Φ Φ' r Ψ_bar α hΦ
  exact ⟨hd.1, hd.2.2⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 116)
    ########################################################################################## -/

section RegisteredNodes

def node_thermal_shear_melting_barrier_and_anisotropy_relaxation_law : NodeMeta :=
  { decl := ``thermal_shear_melting_barrier_and_anisotropy_relaxation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Real.exp_lt_exp, Real.tendsto_exp_neg_atTop_nhds_zero, tendsto_inv_nhdsGT_zero, Filter.Tendsto}",
      "MODEL: Kramers/Arrhenius flip rate nu_0 exp(-Delta E_flip / T) across a 3D Delaunay flip barrier and exponential shear-melting anisotropy theta(t) = theta_0 exp(-t / tau_melt) coupled to Module 115 shell covariance shifts",
      "SCOPE: proves directly (1A) strict temperature monotonicity and zero-temperature glass arrest as T -> 0+; (1B) strict monotone relaxation of shear anisotropy to 0 as t -> +infty; and (1C) exact collapse of radial-tangential covariance anisotropy 3 theta(t) Psi_sim -> 0 while preserving the exact 3D volume trace 6 Psi_sim. HARD BOUNDARY: continuum kinetic relaxation law; finite-N 3D Langevin autonomous fluid shear-melting is audited empirically in EXP-LP-116"
    ],
    title := "PART 1 (MOD 116) — THERMAL SHEAR-MELTING, KRAMERS CAGE ARREST & ISOTROPY RELAXATION",
    paper := "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116, Part 1)" }

def node_fixed_wall_volume_conservation_gradient_doubling_and_delay_limit_law : NodeMeta :=
  { decl := ``fixed_wall_volume_conservation_gradient_doubling_and_delay_limit_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{HasDerivAt, Filter.Tendsto, ContinuousAt, Real.cos_sq_add_sin_sq, field_simp}",
      "MODEL: fixed-wall finite-box Lagrange pressure shift Psi_fixed(r) = Psi(r) - Psi_bar enforcing zero net box volume change, cohesive shell ratio g_fixed = 1 - Psi_bar / Psi_shell, and linearized unweighted raw-HOP speed K_0 (1 + u + dS)",
      "SCOPE: proves directly (2A) 0 < g_fixed < 1 in a finite well and g_fixed -> 1 as Psi_bar -> 0; (2B) exact HasDerivAt 4 K_0 Phi' vs 2 K_0 Phi' yielding exact gradient ratio 2 for every constant wall pressure shift Psi_bar and angle alpha; (2C) fixed-wall speed/delay shift ratio 1 + g_fixed -> 2 as Psi_bar -> 0; and (2D) exact fixed-wall trace identity 6 (Psi - Psi_bar). HARD BOUNDARY: linearized continuum fixed-wall law; finite-box unstructured 3D fluid propagation is audited in EXP-LP-116"
    ],
    title := "PART 2 (MOD 116) — FIXED-WALL VOLUME CONSERVATION & EXACT UNWEIGHTED RAW-`HOP` `2×` GRADIENT LAW",
    paper := "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116, Part 2)" }

def node_crn_vs_independent_noise_unbiasedness_and_variance_reduction_law : NodeMeta :=
  { decl := ``crn_vs_independent_noise_unbiasedness_and_variance_reduction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{sq_nonneg, nlinarith, linarith, ring}",
      "MODEL: marginal expectation difference mu_1 - mu_2 and estimator variances v_1 + v_2 - 2 cov (CRN) vs v_1 + v_2 (independent noise)",
      "SCOPE: proves directly (3A) identical expectation between paired CRN and independent-noise difference estimators when marginal expectations match; (3B) strict variance reduction under cov > 0 and Cauchy-Schwarz variance nonnegativity under cov^2 <= v_1 v_2; and (3C) exact equality at cov = 0. HARD BOUNDARY: statistical variance-reduction identity; both CRN and zero-CRN independent thermal arms are executed empirically in EXP-LP-116"
    ],
    title := "PART 3 (MOD 116) — CRN VS. INDEPENDENT-NOISE UNBIASEDNESS & VARIANCE-REDUCTION LAW",
    paper := "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116, Part 3)" }

def node_canonical_autonomous_shear_melting_fluid_raw_hop_bridge : NodeMeta :=
  { decl := ``canonical_autonomous_shear_melting_fluid_raw_hop_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod115.{canonical_living_fluid_rewiring_resolution_wep_and_cdt_fss_bridge}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired via Module 115 to thermal shear-melting cage arrest & anisotropy collapse, fixed-wall exact 2x unweighted raw-HOP spatial gradient & infinite-box delay limit, and CRN variance reduction",
      "SCOPE: constructively instantiates any Rung-0 SubstrateSpec S (r_4D = 5) across all projected conjuncts proved in the headline. HARD BOUNDARY (eft_interface_bridged): conditional formal interface for Target 3C-1d (EXP-LP-116) — does NOT derive Delta Gamma = 2/3 non-perturbatively, resolve 4D CDT Target 3C-2, or dynamically select Lambda_obs"
    ],
    title := "PART 4A (MOD 116) — `.rooted` AUTONOMOUS SHEAR-MELTING FLUID RAW-`HOP` BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116, Part 4)" }

def node_canonical_autonomous_shear_melting_fluid_raw_hop_witness : NodeMeta :=
  { decl := ``canonical_autonomous_shear_melting_fluid_raw_hop_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_autonomous_shear_melting_fluid_raw_hop_bridge}",
      "MODEL: non-vacuous existence instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel a Rung-0 SubstrateSpec S with vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, cohesive gamma = 1, stabilized cohesive equilibrium at (1, 0, 1), and exact fixed-wall unweighted raw-HOP 2x spatial-gradient derivative (projected core witness from Part 4A). HARD BOUNDARY (eft_interface_bridged): conditional existence witness only"
    ],
    title := "PART 4B (MOD 116) — NON-VACUOUS AUTONOMOUS SHEAR-MELTING FLUID WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/AutonomousThermalShearMeltingFluidRawHopLaw.lean (Module 116, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.AutonomousThermalShearMeltingFluidRawHopLaw
