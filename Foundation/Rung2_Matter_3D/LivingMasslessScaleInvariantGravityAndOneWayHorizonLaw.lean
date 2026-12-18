import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Fintype.BigOperators
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Calculus.Deriv.Inv
import Mathlib.Analysis.SpecialFunctions.Pow.Deriv
import Mathlib.Analysis.SpecialFunctions.ExpDeriv
import Mathlib.Analysis.SpecialFunctions.Trigonometric.Basic
import Mathlib.Topology.Order.IntermediateValue
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw
import Foundation.Rung2_Matter_3D.LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit

/-!
# Module 109 — Protected Massless `1/r` Gravity via Gauss-Law Diffusive-Flux Living `CliffordCLR`,
# Fixed-Scale Conserved-Budget Cahn–Hilliard Dichotomy, & Living Transonic One-Way Horizon Law

Formalizes the Lean 4 backbone for Pinned Living-Gravity Open Target 2 (`Rung 2.14`, `EXP-LP-109`)
directly on top of Rung-0 `SubstrateSpec` (`CliffordCLR`) and Modules 107–108:

1. **Part 1 (`fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy`,
   `root := .mathematics`):**
   - **(1A) Conservation Does Not Remove Nonuniform Screening:** For any fixed-scale linear operator
     `J_CLR = δ_gap I + p₁ L` (`p₁ > 0`, symmetric PSD graph Laplacian `L` with Fiedler gap on `1⊥`),
     proves that projecting out the uniform mode `1` (global budget conservation or Kawasaki
     `L (J_CLR u - s) = 0` on `1⊥`) yields the *exact same* screened response on every nonuniform
     mode `L v = λ v` (`λ > 0`), preserving Yukawa mass `m² = δ_gap / p₁ > 0` whenever `δ_gap > 0`.
   - **(1B) Exact Finite-Size Cahn–Hilliard Spinodal Coarsening Threshold:** When `δ_gap < 0`
     (sub-fold regime), proves that every nonzero mode is strictly stable on small boxes
     (`λ_min > -δ_gap / p₁`, explaining `EXP-LP-108` B3 finite-box rescue) and strictly unstable
     (`δ_gap + p₁ λ_min < 0`) once the box exceeds the critical size (`λ_min < -δ_gap / p₁`).
   - **(1C) Exact Characterization of Unscreened Masslessness:** `∀ λ > 0, δ_gap + p₁ λ = p₁ λ ↔ δ_gap = 0`.

2. **Part 2 (`gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law`,
   `root := .mathematics`):**
   - **(2A) Zero-Free-Parameter Gauss-Law Diffusive-Flux Protection (`m² ≡ 0`):** For the
     diffusive-flux living `CliffordCLR` operator `M_flux = R₀ · (L · J_CLR)` (`L 1 = 0`,
     `J_CLR = δ_gap I + p₁ L`, `R₀, δ_gap > 0, p₁ ≥ 0`), proves exact shift symmetry `M_flux 1 = 0`,
     strict positive-definiteness `0 < v · M_flux v` and strict uniqueness on `1⊥` for ALL box sizes
     and ALL `δ_gap > 0` without parameter fine-tuning.
   - **(2B) Exact Pauli–Villars Partial-Fraction Decomposition, Positivity Floor & Living `G_N`
     Amplification:** Proves for every mode `λ > 0` the exact identity
     `1 / (R₀ λ (δ_gap + p₁ λ)) = (1 / (R₀ δ_gap)) * (1/λ - 1/(λ + δ_gap/p₁))` (massless `1/λ`
     IR pole + automatic UV Pauli–Villars core regulator `m_UV² = δ_gap / p₁ > 0`), exact strict
     positivity `K_∞ exp(u) > 0` for all `u : ℝ`, and strict living thermal amplification of
     Newton's constant `G_N^Liv / G_N^Loc = f₀ / (f₀ - χ_unif) > 1` (`0 < χ_unif < f₀`).
   - **(2C) Exact 3D Continuum Massless `1/r` & Inverse-Square Force Law:** Proves `HasDerivAt`
     for `Φ(r) = -G_N M / r`, strict monotonicity `Φ(r₁) < Φ(r₂) < 0`, inverse-square force
     `F(r) = -G_N M / r² < 0`, and strict dominance over every Yukawa-screened potential
     `-(G_N M / r) exp(-m r)` (`m > 0, r > 0`).

3. **Part 3 (`painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law`,
   `root := .mathematics`):**
   - **(3A) Frozen No-Horizon Criterion:** Under any strictly subsonic inflow `0 ≤ v < √K_∞`,
     outgoing characteristic speed `cOut K_∞ v = √K_∞ - v > 0` everywhere (zero horizon on Frozen).
   - **(3B) Living Transonic One-Way Horizon Existence (IVT) & Surface Gravity:** For any continuous
     positive living stiffness `K(r) > 0` (zero bulk collapse!) and inflow `v(r) ≥ 0` on
     `[r_in, r_out]` with softened core `√(K r_in) < v r_in` and stiff exterior `v r_out < √(K r_out)`,
     proves strict one-way inward trapping (`cOut < 0 ∧ cIn < 0`) inside, strict outward escape
     (`cOut > 0`) outside, exact horizon existence `∃ r_H ∈ (r_in, r_out), v r_H = √(K r_H)`, and
     positive acoustic Hawking temperature `T_H = κ_H / (2π) > 0` for any positive surface gravity.
   - **(3C) Zero-Flow (`v = 0`) Deep Optical Trap & Redshift/Impedance Law:** Proves strict escape-time
     blowup `R / √(ε K_∞) > R / √K_∞` and strictly increasing core impedance reflection
     `((1 - √ε) / (1 + √ε))² ∈ (0, 1)` as `ε → 0⁺`.

4. **Part 4 (`canonical_living_massless_flux_and_one_way_horizon_bridge` &
   `canonical_living_massless_horizon_witness`, `root := .rooted`, `eft_interface_bridged`):**
   Constructively wires Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`) and
   Module 108's 3-shell Laplacian `threeShellLaplacian` to all three laws, including an explicit
   transonic living horizon witness at `r_H = 17/12 ∈ (1, 2)` (`v = (3/4) √K_∞ < √K_∞`,
   `K(1) = K_∞ / 4`, `K(2) = K_∞`, exact surface gravity `κ_H = (1/2) √K_∞ > 0`).
-/

namespace Foundation.Rung2.LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.LivingLocalizedCurvatureYukawaGreenAndOpticalMetricLaw
open Foundation.Rung2.LivingTwoBodyAttractionEquivalencePrincipleAndMasslessLimit
open scoped BigOperators

noncomputable section

/-! ##########################################################################################
    PART 1 — FIXED-SCALE CONSERVED-BUDGET SCREENING & CAHN–HILLIARD DICHOTOMY
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1ConservedBudgetDichotomy

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Fixed-scale linear living `CliffordCLR` operator `J_CLR = δ_gap I + p₁ L`. -/
def clrLinearOp (L : Matrix ι ι ℝ) (δ_gap p₁ : ℝ) : Matrix ι ι ℝ :=
  δ_gap • (1 : Matrix ι ι ℝ) + p₁ • L

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Exact algebraic no-go & finite-size instability dichotomy for fixed-scale conserved-budget
`CliffordCLR`:
- **(1A)** Projecting out the uniform mode (Kawasaki / budget-conserved equilibrium
  `L (J_CLR u - s) = 0` on `1⊥`) is algebraically identical to `J_CLR u = s` on `1⊥`, leaving
  every nonuniform eigenmode `L v = λ v` (`λ > 0`) screened with exact Yukawa mass `m² = δ_gap / p₁ > 0`
  whenever `δ_gap > 0`.
- **(1B)** In the sub-fold regime (`δ_gap < 0`), the lowest nonzero mode `λ_min > 0` is strictly
  stable for small boxes (`λ_min > -δ_gap / p₁`) and strictly unstable (`δ_gap + p₁ λ_min < 0`)
  once the box exceeds the Cahn–Hilliard spinodal threshold (`λ_min < -δ_gap / p₁`).
- **(1C)** Exact scale-unscreened masslessness (`δ_gap + p₁ λ = p₁ λ` for all `λ > 0`) holds
  if and only if `δ_gap = 0`. -/
theorem fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy :
    -- (1A) Conserved-budget / Kawasaki equilibrium on 1⊥ preserves exact nonuniform screening mass
    (∀ (L : Matrix ι ι ℝ) (δ_gap p₁ : ℝ) (u s : ι → ℝ),
      L.IsSymm →
      L.mulVec (fun _ => 1) = 0 →
      (∀ v, IsZeroMean v → v ≠ 0 → 0 < dotProduct v (L.mulVec v)) →
      IsZeroMean u → IsZeroMean s →
      L.mulVec ((clrLinearOp L δ_gap p₁).mulVec u - s) = 0 →
      (clrLinearOp L δ_gap p₁).mulVec u = s) ∧
    (∀ (L : Matrix ι ι ℝ) (δ_gap p₁ lam : ℝ) (v : ι → ℝ),
      0 < δ_gap → 0 < p₁ → 0 < lam →
      L.mulVec v = lam • v →
      (clrLinearOp L δ_gap p₁).mulVec v = (δ_gap + p₁ * lam) • v ∧
      0 < δ_gap / p₁ ∧
      p₁ * lam < δ_gap + p₁ * lam) ∧
    -- (1B) Sub-fold (δ_gap < 0) exact Cahn–Hilliard finite-size stability/instability threshold
    (∀ (δ_gap p₁ lam_min : ℝ),
      δ_gap < 0 → 0 < p₁ → 0 < lam_min →
      let lam_star : ℝ := -δ_gap / p₁
      0 < lam_star ∧
      (lam_star < lam_min → 0 < δ_gap + p₁ * lam_min) ∧
      (lam_min < lam_star → δ_gap + p₁ * lam_min < 0)) ∧
    -- (1C) Exact characterization of unscreened massless dispersion
    (∀ (δ_gap p₁ : ℝ),
      (∀ lam : ℝ, 0 < lam → δ_gap + p₁ * lam = p₁ * lam) ↔ δ_gap = 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro L δ_gap p₁ u s hLsym hL1 hLfied hzm_u hzm_s hkaw
    set w : ι → ℝ := (clrLinearOp L δ_gap p₁).mulVec u - s
    have hzm_Lu : IsZeroMean (L.mulVec u) := by
      have h1 : dotProduct (fun _ : ι => (1 : ℝ)) (L.mulVec u) =
          dotProduct (L.mulVec (fun _ : ι => (1 : ℝ))) u := by
        rw [dotProduct_mulVec_comm_of_symm hLsym (fun _ => 1) u, dotProduct_comm]
      rw [hL1, zero_dotProduct] at h1
      simpa [IsZeroMean, dotProduct] using h1
    have hzm_w : IsZeroMean w := by
      have hJu : (clrLinearOp L δ_gap p₁).mulVec u = δ_gap • u + p₁ • L.mulVec u := by
        simp [clrLinearOp, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec]
      simp only [w, hJu, IsZeroMean, Pi.sub_apply, Pi.add_apply, Pi.smul_apply, smul_eq_mul,
        Finset.sum_sub_distrib, Finset.sum_add_distrib, ← Finset.mul_sum]
      have hu0 : ∑ i : ι, u i = 0 := hzm_u
      have hLu0 : ∑ i : ι, (L.mulVec u) i = 0 := hzm_Lu
      have hs0 : ∑ i : ι, s i = 0 := hzm_s
      rw [hu0, hLu0, hs0]; ring
    have hw0 : w = 0 := by
      by_contra hne
      have hpos := hLfied w hzm_w hne
      rw [hkaw, dotProduct_zero] at hpos
      exact lt_irrefl 0 hpos
    exact sub_eq_zero.mp hw0
  · intro L δ_gap p₁ lam v hδ hp₁ hlam hLv
    have hmul : (clrLinearOp L δ_gap p₁).mulVec v = (δ_gap + p₁ * lam) • v := by
      simp only [clrLinearOp, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, hLv,
        smul_smul, ← add_smul]
    exact ⟨hmul, div_pos hδ hp₁, by linarith⟩
  · intro δ_gap p₁ lam_min hδ hp₁ _hlam lam_star
    have hstar : 0 < lam_star := div_pos (by linarith) hp₁
    refine ⟨hstar, ?_, ?_⟩
    · intro hgt
      have hmul : -δ_gap < p₁ * lam_min := by
        have h1 : lam_star * p₁ < lam_min * p₁ := mul_lt_mul_of_pos_right hgt hp₁
        have h2 : lam_star * p₁ = -δ_gap := by
          dsimp only [lam_star]; field_simp [hp₁.ne']
        linarith
      linarith
    · intro hlt
      have hmul : p₁ * lam_min < -δ_gap := by
        have h1 : lam_min * p₁ < lam_star * p₁ := mul_lt_mul_of_pos_right hlt hp₁
        have h2 : lam_star * p₁ = -δ_gap := by
          dsimp only [lam_star]; field_simp [hp₁.ne']
        linarith
      linarith
  · intro δ_gap p₁
    constructor
    · intro hall
      have h1 := hall 1 one_pos
      linarith
    · intro h0 lam _
      rw [h0, zero_add]

end Part1ConservedBudgetDichotomy

/-! ##########################################################################################
    PART 2 — GAUSS-LAW DIFFUSIVE-FLUX MASSLESS `1/r` PROTECTION, PAULI–VILLARS REGULATOR
    & LIVING `G_N` AMPLIFICATION LAW (`root := .mathematics`)
    ########################################################################################## -/

section Part2DiffusiveFluxMasslessGravity

variable {ι : Type*} [Fintype ι] [DecidableEq ι]

/-- Zero-free-parameter Gauss-law diffusive-flux living `CliffordCLR` operator
`M_flux = R₀ · (L · J_CLR)` acting on log-stiffness `u = ln(K / K_∞)`. -/
def diffusiveFluxOp (L : Matrix ι ι ℝ) (R₀ δ_gap p₁ : ℝ) : Matrix ι ι ℝ :=
  R₀ • (L * clrLinearOp L δ_gap p₁)

/-- Continuum 3D Newtonian massless gravitational potential `Φ(r) = -G_N M / r`. -/
def newtonPotential (G_N M r : ℝ) : ℝ := -(G_N * M) / r

/-- Continuum 3D Yukawa-screened gravitational potential `Φ_Y(r) = -(G_N M / r) exp(-m r)`. -/
def yukawaPotential (G_N M m r : ℝ) : ℝ := -(G_N * M / r) * Real.exp (-m * r)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Certifies the complete algebraic and analytic massless-gravity protection law of zero-free-parameter
Gauss-law diffusive-flux living `CliffordCLR`:
- **(2A)** Exact shift symmetry `M_flux 1 = 0` (`δ_gap^flux ≡ 0` for all `δ_gap > 0`, zero fine-tuning),
  strict positive-definiteness `0 < v · M_flux v` on `1⊥`, and strict uniqueness of zero-mean
  solutions on `1⊥` at every box size.
- **(2B)** Exact Pauli–Villars partial-fraction decomposition
  `1 / (R₀ λ (δ_gap + p₁ λ)) = (1 / (R₀ δ_gap)) * (1/λ - 1/(λ + δ_gap/p₁))` separating the
  unscreened `1/λ` IR pole (`1/r` gravity) from the UV core regulator `m_UV² = δ_gap / p₁ > 0`;
  exact strict stiffness positivity `K_∞ exp(u) > 0`; and strict living thermal amplification of
  Newton's constant `G_N^Liv / G_N^Loc = f₀ / (f₀ - χ_unif) > 1` (`0 < χ_unif < f₀`).
- **(2C)** Exact 3D continuum `HasDerivAt` for `Φ(r) = -G_N M / r`, strict monotonicity, inverse-square
  force `F(r) = -G_N M / r² < 0`, and strict dominance over every Yukawa-screened potential (`m > 0`). -/
theorem gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law :
    -- (2A) Exact shift symmetry, strict coercivity & uniqueness on 1⊥ for M_flux = R₀ (L * J_CLR)
    (∀ (L : Matrix ι ι ℝ) (R₀ δ_gap p₁ : ℝ),
      L.IsSymm →
      L.mulVec (fun _ => 1) = 0 →
      (∀ v, IsZeroMean v → v ≠ 0 → 0 < dotProduct v (L.mulVec v)) →
      0 < R₀ → 0 < δ_gap → 0 ≤ p₁ →
      (diffusiveFluxOp L R₀ δ_gap p₁).mulVec (fun _ => 1) = 0 ∧
      (∀ v : ι → ℝ, IsZeroMean v → v ≠ 0 →
        0 < dotProduct v ((diffusiveFluxOp L R₀ δ_gap p₁).mulVec v)) ∧
      (∀ u₁ u₂ s : ι → ℝ, IsZeroMean u₁ → IsZeroMean u₂ →
        (diffusiveFluxOp L R₀ δ_gap p₁).mulVec u₁ = s →
        (diffusiveFluxOp L R₀ δ_gap p₁).mulVec u₂ = s → u₁ = u₂)) ∧
    -- (2B) Exact Pauli–Villars identity, positivity floor & living G_N amplification
    (∀ (R₀ f₀ χ_unif p₁ lam K_inf u : ℝ),
      0 < R₀ → 0 < χ_unif → χ_unif < f₀ → 0 < p₁ → 0 < lam → 0 < K_inf →
      let δ_gap : ℝ := f₀ - χ_unif
      let m_uv_sq : ℝ := δ_gap / p₁
      let G_loc : ℝ := 1 / (R₀ * f₀)
      let G_liv : ℝ := 1 / (R₀ * δ_gap)
      0 < δ_gap ∧ 0 < m_uv_sq ∧
      1 / (R₀ * lam * (δ_gap + p₁ * lam)) =
        G_liv * (1 / lam - 1 / (lam + m_uv_sq)) ∧
      0 < K_inf * Real.exp u ∧
      0 < G_loc ∧ G_loc < G_liv ∧
      G_liv / G_loc = f₀ / (f₀ - χ_unif) ∧ 1 < G_liv / G_loc) ∧
    -- (2C) Exact continuum 1/r potential, inverse-square force & strict dominance over Yukawa
    (∀ (G_N M r₁ r₂ m : ℝ),
      0 < G_N → 0 < M → 0 < r₁ → r₁ < r₂ → 0 < m →
      HasDerivAt (fun r => newtonPotential G_N M r) (G_N * M / r₁ ^ 2) r₁ ∧
      newtonPotential G_N M r₁ < newtonPotential G_N M r₂ ∧
      newtonPotential G_N M r₂ < 0 ∧
      -(G_N * M / r₁ ^ 2) < 0 ∧
      newtonPotential G_N M r₁ < yukawaPotential G_N M m r₁) := by
  refine ⟨?_, ?_, ?_⟩
  · intro L R₀ δ_gap p₁ hLsym hL1 hLfied hR₀ hδ hp₁
    have hshift : (diffusiveFluxOp L R₀ δ_gap p₁).mulVec (fun _ => 1) = 0 := by
      rw [diffusiveFluxOp, Matrix.smul_mulVec, ← Matrix.mulVec_mulVec]
      simp only [clrLinearOp, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
        hL1, smul_zero, add_zero, Matrix.mulVec_smul]
    have hpos : ∀ v : ι → ℝ, IsZeroMean v → v ≠ 0 →
        0 < dotProduct v ((diffusiveFluxOp L R₀ δ_gap p₁).mulVec v) := by
      intro v hzm hne
      have hquad : dotProduct v ((diffusiveFluxOp L R₀ δ_gap p₁).mulVec v) =
          R₀ * (δ_gap * dotProduct v (L.mulVec v) + p₁ * dotProduct (L.mulVec v) (L.mulVec v)) := by
        have hmul : (diffusiveFluxOp L R₀ δ_gap p₁).mulVec v =
            R₀ • (δ_gap • L.mulVec v + p₁ • L.mulVec (L.mulVec v)) := by
          rw [diffusiveFluxOp, Matrix.smul_mulVec, ← Matrix.mulVec_mulVec]
          simp only [clrLinearOp, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec,
            Matrix.mulVec_add, Matrix.mulVec_smul]
        rw [hmul, dotProduct_smul, dotProduct_add, dotProduct_smul, dotProduct_smul,
          smul_eq_mul, smul_eq_mul, smul_eq_mul]
        have hsym2 : dotProduct v (L.mulVec (L.mulVec v)) =
            dotProduct (L.mulVec v) (L.mulVec v) := by
          rw [dotProduct_mulVec_comm_of_symm hLsym v (L.mulVec v), dotProduct_comm]
        rw [hsym2]
      rw [hquad]
      have hLv_pos : 0 < dotProduct v (L.mulVec v) := hLfied v hzm hne
      have hL2_nn : 0 ≤ dotProduct (L.mulVec v) (L.mulVec v) := by
        simp only [dotProduct]
        exact Finset.sum_nonneg (fun i _ => mul_self_nonneg _)
      exact mul_pos hR₀ (by nlinarith)
    have huniq : ∀ u₁ u₂ s : ι → ℝ, IsZeroMean u₁ → IsZeroMean u₂ →
        (diffusiveFluxOp L R₀ δ_gap p₁).mulVec u₁ = s →
        (diffusiveFluxOp L R₀ δ_gap p₁).mulVec u₂ = s → u₁ = u₂ := by
      intro u₁ u₂ s hzm1 hzm2 hu1 hu2
      by_contra hne
      have hdiff_ne : u₁ - u₂ ≠ 0 := sub_ne_zero.mpr hne
      have hdiff_zm : IsZeroMean (u₁ - u₂) := by
        simp only [IsZeroMean, Pi.sub_apply, Finset.sum_sub_distrib]
        rw [hzm1, hzm2, sub_self]
      have hMdiff : (diffusiveFluxOp L R₀ δ_gap p₁).mulVec (u₁ - u₂) = 0 := by
        rw [Matrix.mulVec_sub, hu1, hu2, sub_self]
      have hp := hpos (u₁ - u₂) hdiff_zm hdiff_ne
      rw [hMdiff, dotProduct_zero] at hp
      exact lt_irrefl 0 hp
    exact ⟨hshift, hpos, huniq⟩
  · intro R₀ f₀ χ_unif p₁ lam K_inf u hR₀ hχ hlt hp₁ hlam hK δ_gap m_uv_sq G_loc G_liv
    have hδ : 0 < δ_gap := sub_pos.mpr hlt
    have hf₀ : 0 < f₀ := by linarith
    have hmuv : 0 < m_uv_sq := div_pos hδ hp₁
    have hpv : 1 / (R₀ * lam * (δ_gap + p₁ * lam)) = G_liv * (1 / lam - 1 / (lam + m_uv_sq)) := by
      dsimp only [G_liv, m_uv_sq]
      have h1 : (0 : ℝ) < δ_gap + p₁ * lam := by nlinarith
      have h2 : (0 : ℝ) < lam + δ_gap / p₁ := by positivity
      field_simp [hR₀.ne', hlam.ne', hδ.ne', hp₁.ne', h1.ne', h2.ne']
      ring
    have hKpos : 0 < K_inf * Real.exp u := mul_pos hK (Real.exp_pos u)
    have hGloc : 0 < G_loc := div_pos one_pos (mul_pos hR₀ hf₀)
    have hGliv_gt : G_loc < G_liv := by
      dsimp only [G_loc, G_liv]
      exact one_div_lt_one_div_of_lt (mul_pos hR₀ hδ) (mul_lt_mul_of_pos_left (by linarith) hR₀)
    have hrat : G_liv / G_loc = f₀ / (f₀ - χ_unif) := by
      dsimp only [G_liv, G_loc, δ_gap]
      field_simp [hR₀.ne', hf₀.ne', hδ.ne']
    have hrat_gt : 1 < G_liv / G_loc := by
      rw [hrat, one_lt_div hδ]; linarith
    exact ⟨hδ, hmuv, hpv, hKpos, hGloc, hGliv_gt, hrat, hrat_gt⟩
  · intro G_N M r₁ r₂ m hG hM hr₁ hr12 hm
    have hGM : 0 < G_N * M := mul_pos hG hM
    have hr₂ : 0 < r₂ := by linarith
    have hderiv : HasDerivAt (fun r => newtonPotential G_N M r) (G_N * M / r₁ ^ 2) r₁ := by
      have hinv : HasDerivAt (fun r : ℝ => r⁻¹) (-(r₁ ^ 2)⁻¹) r₁ := hasDerivAt_inv hr₁.ne'
      have hsc := hinv.const_mul (-(G_N * M))
      have heq : (fun r : ℝ => -(G_N * M) * r⁻¹) = (fun r : ℝ => newtonPotential G_N M r) := by
        ext r; simp [newtonPotential, div_eq_mul_inv]
      rw [heq] at hsc
      convert hsc using 1
      field_simp [hr₁.ne']
    have hmono : newtonPotential G_N M r₁ < newtonPotential G_N M r₂ := by
      simp only [newtonPotential, neg_div]
      have h1 : G_N * M / r₂ < G_N * M / r₁ := by
        rw [div_lt_div_iff₀ hr₂ hr₁]
        exact mul_lt_mul_of_pos_left hr12 hGM
      linarith
    have hneg2 : newtonPotential G_N M r₂ < 0 := by
      simp only [newtonPotential, neg_div]
      linarith [div_pos hGM hr₂]
    have hforce : -(G_N * M / r₁ ^ 2) < 0 := by
      linarith [div_pos hGM (sq_pos_of_pos hr₁)]
    have hyuk : newtonPotential G_N M r₁ < yukawaPotential G_N M m r₁ := by
      simp only [newtonPotential, yukawaPotential, neg_div]
      have hexp : Real.exp (-m * r₁) < 1 := by
        rw [Real.exp_lt_one_iff]
        nlinarith
      have hq : 0 < G_N * M / r₁ := div_pos hGM hr₁
      nlinarith
    exact ⟨hderiv, hmono, hneg2, hforce, hyuk⟩

end Part2DiffusiveFluxMasslessGravity

/-! ##########################################################################################
    PART 3 — PAINLEVÉ–GULLSTRAND LIVING TRANSONIC ONE-WAY HORIZON & DEEP OPTICAL TRAP LAW
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3OneWayHorizonAndOpticalTrap

/-- Outgoing radial Painlevé–Gullstrand characteristic speed `c_out(K, v) = √K - v`
(for stiffness `K ≥ 0` and inward radial flow speed `v = |v_r| ≥ 0`). -/
def cOut (K v : ℝ) : ℝ := Real.sqrt K - v

/-- Ingoing radial Painlevé–Gullstrand characteristic speed `c_in(K, v) = -√K - v`. -/
def cIn (K v : ℝ) : ℝ := -Real.sqrt K - v

/-- Acoustic Hawking temperature `T_H(κ_H) = κ_H / (2π)`. -/
def acousticHawkingTemp (κ_H : ℝ) : ℝ := κ_H / (2 * Real.pi)

/-- Zero-flow (`v = 0`) core acoustic impedance reflection coefficient `R(ε) = ((1 - √ε)/(1 + √ε))²`. -/
def coreImpedanceReflectance (ε : ℝ) : ℝ := ((1 - Real.sqrt ε) / (1 + Real.sqrt ε)) ^ 2

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Certifies the exact causal horizon and optical-trapping dichotomy on a living lattice:
- **(3A) Frozen No-Horizon Criterion:** Any strictly subsonic inflow `0 ≤ v < √K_∞` satisfies
  `cOut K_∞ v > 0` (all outgoing rays escape; zero horizon on Frozen).
- **(3B) Living Transonic One-Way Horizon Existence (IVT) & Acoustic Hawking Temperature:**
  If living `CliffordCLR` softens a positive core (`K(r) > 0` everywhere — zero bulk collapse!)
  below `v²` inside (`√(K r_in) < v r_in`) while keeping the exterior stiff (`v r_out < √(K r_out)`),
  then:
  (i) strictly inside (`r_in`), BOTH `cOut < 0` and `cIn < 0` (strict one-way causal trapping);
  (ii) strictly outside (`r_out`), `cOut > 0` and `cIn < 0` (normal two-way propagation);
  (iii) there exists an exact horizon radius `r_H ∈ (r_in, r_out)` where `v r_H = √(K r_H)`
  (`cOut = 0`); and
  (iv) any positive surface gravity `κ_H > 0` yields strictly positive `T_H = κ_H / (2π) > 0`.
- **(3C) Zero-Flow (`v = 0`) Deep Optical Trap:** For `0 < ε₂ < ε₁ < 1` and `K_∞, R > 0`,
  proves strict escape-time blowup `R / √(ε₂ K_∞) > R / √(ε₁ K_∞) > R / √K_∞` and strictly
  increasing core impedance reflectance `0 < R(ε₁) < R(ε₂) < 1`. -/
theorem painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law :
    -- (3A) Frozen no-horizon criterion
    (∀ (K_inf v : ℝ), 0 < K_inf → 0 ≤ v → v < Real.sqrt K_inf →
      0 < cOut K_inf v ∧ cIn K_inf v < 0) ∧
    -- (3B) Living transonic one-way horizon existence (IVT) + positive Hawking temperature
    (∀ (K v : ℝ → ℝ) (r_in r_out : ℝ),
      r_in < r_out →
      ContinuousOn K (Set.Icc r_in r_out) →
      ContinuousOn v (Set.Icc r_in r_out) →
      (∀ r ∈ Set.Icc r_in r_out, 0 < K r ∧ 0 ≤ v r) →
      Real.sqrt (K r_in) < v r_in →
      v r_out < Real.sqrt (K r_out) →
      cOut (K r_in) (v r_in) < 0 ∧
      cIn (K r_in) (v r_in) < 0 ∧
      0 < cOut (K r_out) (v r_out) ∧
      cIn (K r_out) (v r_out) < 0 ∧
      (∃ r_H ∈ Set.Ioo r_in r_out,
        cOut (K r_H) (v r_H) = 0 ∧ v r_H = Real.sqrt (K r_H) ∧ 0 < K r_H)) ∧
    (∀ (κ_H : ℝ), 0 < κ_H → 0 < acousticHawkingTemp κ_H) ∧
    -- (3C) Zero-flow (v = 0) optical redshift, escape-time blowup & impedance reflectance
    (∀ (K_inf R ε₁ ε₂ : ℝ),
      0 < K_inf → 0 < R → 0 < ε₂ → ε₂ < ε₁ → ε₁ < 1 →
      R / Real.sqrt K_inf < R / Real.sqrt (ε₁ * K_inf) ∧
      R / Real.sqrt (ε₁ * K_inf) < R / Real.sqrt (ε₂ * K_inf) ∧
      0 < coreImpedanceReflectance ε₁ ∧
      coreImpedanceReflectance ε₁ < coreImpedanceReflectance ε₂ ∧
      coreImpedanceReflectance ε₂ < 1) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro K_inf v hK hv hlt
    have hsq : 0 < Real.sqrt K_inf := Real.sqrt_pos.mpr hK
    exact ⟨by simp only [cOut]; linarith, by simp only [cIn]; linarith⟩
  · intro K v r_in r_out hlt hKcont hvcont hpos hin hout
    have hin_mem : r_in ∈ Set.Icc r_in r_out := ⟨le_rfl, hlt.le⟩
    have hout_mem : r_out ∈ Set.Icc r_in r_out := ⟨hlt.le, le_rfl⟩
    have hsq_in : 0 < Real.sqrt (K r_in) := Real.sqrt_pos.mpr (hpos r_in hin_mem).1
    have hsq_out : 0 < Real.sqrt (K r_out) := Real.sqrt_pos.mpr (hpos r_out hout_mem).1
    have hcOut_in : cOut (K r_in) (v r_in) < 0 := by simp only [cOut]; linarith
    have hcIn_in : cIn (K r_in) (v r_in) < 0 := by
      simp only [cIn]; linarith [(hpos r_in hin_mem).2]
    have hcOut_out : 0 < cOut (K r_out) (v r_out) := by simp only [cOut]; linarith
    have hcIn_out : cIn (K r_out) (v r_out) < 0 := by
      simp only [cIn]; linarith [(hpos r_out hout_mem).2]
    have hcont : ContinuousOn (fun r => cOut (K r) (v r)) (Set.Icc r_in r_out) :=
      (Real.continuous_sqrt.comp_continuousOn hKcont).sub hvcont
    have h0_mem : (0 : ℝ) ∈ Set.Icc (cOut (K r_in) (v r_in)) (cOut (K r_out) (v r_out)) :=
      ⟨hcOut_in.le, hcOut_out.le⟩
    obtain ⟨r_H, hrH_icc, hrH_eq⟩ := intermediate_value_Icc hlt.le hcont h0_mem
    have hrH_ne_in : r_H ≠ r_in := by
      intro heq; subst heq; linarith
    have hrH_ne_out : r_H ≠ r_out := by
      intro heq; subst heq; linarith
    have hrH_ioo : r_H ∈ Set.Ioo r_in r_out :=
      ⟨lt_of_le_of_ne hrH_icc.1 hrH_ne_in.symm, lt_of_le_of_ne hrH_icc.2 hrH_ne_out⟩
    have hv_eq : v r_H = Real.sqrt (K r_H) := by
      simp only [cOut] at hrH_eq; linarith
    exact ⟨hcOut_in, hcIn_in, hcOut_out, hcIn_out,
      ⟨r_H, hrH_ioo, hrH_eq, hv_eq, (hpos r_H hrH_icc).1⟩⟩
  · intro κ_H hκ
    exact div_pos hκ (mul_pos two_pos Real.pi_pos)
  · intro K_inf R ε₁ ε₂ hK hR hε₂ h21 h1lt
    have hε₁ : 0 < ε₁ := lt_trans hε₂ h21
    have hs2 : 0 < Real.sqrt ε₂ := Real.sqrt_pos.mpr hε₂
    have hs1 : 0 < Real.sqrt ε₁ := Real.sqrt_pos.mpr hε₁
    have hs21 : Real.sqrt ε₂ < Real.sqrt ε₁ := Real.sqrt_lt_sqrt hε₂.le h21
    have hs1lt : Real.sqrt ε₁ < 1 := by
      calc Real.sqrt ε₁ < Real.sqrt 1 := Real.sqrt_lt_sqrt hε₁.le h1lt
      _ = 1 := Real.sqrt_one
    have hsqK : 0 < Real.sqrt K_inf := Real.sqrt_pos.mpr hK
    have hsq1K : 0 < Real.sqrt (ε₁ * K_inf) := Real.sqrt_pos.mpr (mul_pos hε₁ hK)
    have hsq2K : 0 < Real.sqrt (ε₂ * K_inf) := Real.sqrt_pos.mpr (mul_pos hε₂ hK)
    have ht1 : R / Real.sqrt K_inf < R / Real.sqrt (ε₁ * K_inf) := by
      rw [div_lt_div_iff₀ hsqK hsq1K]
      have hltK : Real.sqrt (ε₁ * K_inf) < Real.sqrt K_inf :=
        Real.sqrt_lt_sqrt (mul_pos hε₁ hK).le (by nlinarith)
      exact mul_lt_mul_of_pos_left hltK hR
    have ht2 : R / Real.sqrt (ε₁ * K_inf) < R / Real.sqrt (ε₂ * K_inf) := by
      rw [div_lt_div_iff₀ hsq1K hsq2K]
      have hltK : Real.sqrt (ε₂ * K_inf) < Real.sqrt (ε₁ * K_inf) :=
        Real.sqrt_lt_sqrt (mul_pos hε₂ hK).le (mul_lt_mul_of_pos_right h21 hK)
      exact mul_lt_mul_of_pos_left hltK hR
    have hq1_pos : 0 < (1 - Real.sqrt ε₁) / (1 + Real.sqrt ε₁) :=
      div_pos (by linarith) (by linarith)
    have hq2_pos : 0 < (1 - Real.sqrt ε₂) / (1 + Real.sqrt ε₂) :=
      div_pos (by linarith) (by linarith)
    have hq12 : (1 - Real.sqrt ε₁) / (1 + Real.sqrt ε₁) <
        (1 - Real.sqrt ε₂) / (1 + Real.sqrt ε₂) := by
      rw [div_lt_div_iff₀ (by linarith) (by linarith)]
      nlinarith
    have hq2_lt1 : (1 - Real.sqrt ε₂) / (1 + Real.sqrt ε₂) < 1 := by
      rw [div_lt_one (by linarith)]; linarith
    refine ⟨ht1, ht2, sq_pos_of_pos hq1_pos, ?_, ?_⟩
    · simp only [coreImpedanceReflectance]
      nlinarith
    · simp only [coreImpedanceReflectance]
      nlinarith

end Part3OneWayHorizonAndOpticalTrap

/-! ##########################################################################################
    PART 4 — `.rooted` LIVING MASSLESS DIFFUSIVE-FLUX & TRANSONIC HORIZON MASTER BRIDGE
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedMasslessAndHorizonBridge

/-- Constructive positive living radial stiffness profile on `[1, 2]` with softened core
`K(1) = K_∞ / 4` and healthy stiff exterior `K(2) = K_∞`. -/
def livingHorizonK (K_inf r : ℝ) : ℝ := ((1 / 4 : ℝ) + (3 / 4 : ℝ) * (r - 1)) * K_inf

/-- **Part 4 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`S.r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`)
and Module 108's 3-shell Laplacian `threeShellLaplacian` (`L₃`) into one unified closure:
1. Vacuum `alignedCliffordCLR_U1 S.η 6 (5/6) S.K_4D = 0` with `0 < S.K_4D`;
2. Exact fixed-scale conserved-budget dichotomy on `L₃`'s Fiedler mode (`λ = 1`): screened
   `m² = 1/2 > 0` at `δ_gap = 1/2, p₁ = 1` vs. Cahn–Hilliard instability (`-1/2 < 0`) at `δ_gap = -3/2`;
3. Exact Gauss-law diffusive-flux protection (`M_flux 1 = 0`, `2×` living `G_N` amplification
   for `f₀ = 1, χ_unif = 1/2`, exact Pauli–Villars identity on `λ = 1`, `K_∞ exp(u) > 0`);
4. Exact living transonic one-way horizon witness under constant subsonic-on-Frozen inflow
   `v = (3/4) √K_∞ < √K_∞` (`cOut_frozen = (1/4) √K_∞ > 0` everywhere, zero Frozen horizon!)
   versus `livingHorizonK K_∞ r` (`K > 0` everywhere on `[1, 2]`, `cOut(1) = -(1/4) √K_∞ < 0`
   and `cIn(1) < 0` trapped inside, `cOut(2) = +(1/4) √K_∞ > 0` escaping outside, exact horizon
   at `r_H = 17/12 ∈ (1, 2)`, exact surface gravity `κ_H = (1/2) √K_∞ > 0`, `T_H > 0`) plus
   zero-flow `ε = 1/4` optical trapping (`2×` escape-time delay & `1/9` core reflectance). -/
theorem canonical_living_massless_flux_and_one_way_horizon_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf : ℝ := S.K_4D
    let v_sub : ℝ := (3 / 4 : ℝ) * Real.sqrt K_inf
    -- (1) Rung-0 vacuum CliffordCLR equilibrium & positivity
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    -- (2) Fixed-scale conserved-budget screening vs. Cahn–Hilliard sign flip on L₃ Fiedler mode
    (clrLinearOp threeShellLaplacian (1 / 2) 1).mulVec dipoleSource3 = (3 / 2 : ℝ) • dipoleSource3 ∧
    (clrLinearOp threeShellLaplacian (-(3 / 2)) 1).mulVec dipoleSource3 = (-(1 / 2) : ℝ) • dipoleSource3 ∧
    -- (3) Gauss-law diffusive-flux shift protection, 2x living G_N amplification & positivity
    (diffusiveFluxOp threeShellLaplacian 1 (1 / 2) 1).mulVec (fun _ => 1) = 0 ∧
    (1 : ℝ) / (1 * 1 * ((1 / 2 : ℝ) + 1 * 1)) =
      (1 / (1 * (1 / 2 : ℝ))) * (1 / 1 - 1 / (1 + (1 / 2 : ℝ) / 1)) ∧
    (1 / (1 * (1 / 2 : ℝ))) / (1 / (1 * (1 : ℝ))) = 2 ∧
    (∀ u : ℝ, 0 < K_inf * Real.exp u) ∧
    -- (4) Frozen subsonic no-horizon vs. Living transonic one-way horizon at r_H = 17/12 & v=0 trap
    cOut K_inf v_sub = (1 / 4 : ℝ) * Real.sqrt K_inf ∧
    0 < cOut K_inf v_sub ∧
    (∀ r ∈ Set.Icc (1 : ℝ) 2, 0 < livingHorizonK K_inf r) ∧
    cOut (livingHorizonK K_inf 1) v_sub < 0 ∧
    cIn (livingHorizonK K_inf 1) v_sub < 0 ∧
    0 < cOut (livingHorizonK K_inf 2) v_sub ∧
    ((17 / 12 : ℝ) ∈ Set.Ioo (1 : ℝ) 2 ∧
      cOut (livingHorizonK K_inf (17 / 12)) v_sub = 0 ∧
      HasDerivAt (fun r => cOut (livingHorizonK K_inf r) v_sub)
        ((1 / 2 : ℝ) * Real.sqrt K_inf) (17 / 12) ∧
      0 < acousticHawkingTemp ((1 / 2 : ℝ) * Real.sqrt K_inf)) ∧
    (1 / Real.sqrt K_inf < 1 / Real.sqrt ((1 / 4 : ℝ) * K_inf) ∧
      coreImpedanceReflectance (1 / 4) = 1 / 9) := by
  intro K_inf v_sub
  have h108 := canonical_living_two_body_wep_and_massless_bridge S hr4
  dsimp only at h108
  obtain ⟨hvac, _, _, _, _, _, ⟨Kq, _, hKq, _, hord, _⟩, _⟩ := h108
  have hKpos : 0 < K_inf := lt_trans (hKq 2).1 hord.2.2
  have hsqK : 0 < Real.sqrt K_inf := Real.sqrt_pos.mpr hKpos
  obtain ⟨hLsym, hL1, _, _, hLfied, _, hLdip, _⟩ := threeShellLaplacian_props
  have hscr : (clrLinearOp threeShellLaplacian (1 / 2) 1).mulVec dipoleSource3 =
      (3 / 2 : ℝ) • dipoleSource3 := by
    have h1 := (fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy.2.1
      threeShellLaplacian (1 / 2) 1 1 dipoleSource3 (by norm_num) one_pos one_pos
      (by simpa using hLdip)).1
    convert h1 using 2; norm_num
  have hch : (clrLinearOp threeShellLaplacian (-(3 / 2)) 1).mulVec dipoleSource3 =
      (-(1 / 2) : ℝ) • dipoleSource3 := by
    rw [clrLinearOp, Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.smul_mulVec,
      Matrix.one_mulVec, hLdip, one_smul]
    ext i; simp only [Pi.add_apply, Pi.smul_apply, smul_eq_mul]; ring
  have hflux_shift : (diffusiveFluxOp threeShellLaplacian 1 (1 / 2) 1).mulVec (fun _ => 1) = 0 :=
    (gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law.1
      threeShellLaplacian 1 (1 / 2) 1 hLsym hL1 hLfied one_pos (by norm_num) zero_le_one).1
  have hpv_ex : (1 : ℝ) / (1 * 1 * ((1 / 2 : ℝ) + 1 * 1)) =
      (1 / (1 * (1 / 2 : ℝ))) * (1 / 1 - 1 / (1 + (1 / 2 : ℝ) / 1)) := by norm_num
  have hgn_ex : (1 / (1 * (1 / 2 : ℝ))) / (1 / (1 * (1 : ℝ))) = 2 := by norm_num
  have hexp_pos : ∀ u : ℝ, 0 < K_inf * Real.exp u := fun u => mul_pos hKpos (Real.exp_pos u)
  have hfrz_eq : cOut K_inf v_sub = (1 / 4 : ℝ) * Real.sqrt K_inf := by
    dsimp only [cOut, v_sub]; ring
  have hfrz_pos : 0 < cOut K_inf v_sub := by rw [hfrz_eq]; positivity
  have hK_icc : ∀ r ∈ Set.Icc (1 : ℝ) 2, 0 < livingHorizonK K_inf r := by
    intro r hr
    dsimp only [livingHorizonK]
    exact mul_pos (by linarith [hr.1]) hKpos
  have hK1 : livingHorizonK K_inf 1 = (1 / 4 : ℝ) * K_inf := by
    dsimp only [livingHorizonK]; ring
  have hK2 : livingHorizonK K_inf 2 = K_inf := by
    dsimp only [livingHorizonK]; ring
  have hsq1 : Real.sqrt (livingHorizonK K_inf 1) = (1 / 2 : ℝ) * Real.sqrt K_inf := by
    rw [hK1, Real.sqrt_mul (by norm_num)]
    have h14 : Real.sqrt (1 / 4 : ℝ) = 1 / 2 := by
      rw [Real.sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)]; norm_num
    rw [h14]
  have hcOut1 : cOut (livingHorizonK K_inf 1) v_sub < 0 := by
    dsimp only [cOut, v_sub]; rw [hsq1]; linarith
  have hcIn1 : cIn (livingHorizonK K_inf 1) v_sub < 0 := by
    dsimp only [cIn, v_sub]; rw [hsq1]; linarith
  have hcOut2 : 0 < cOut (livingHorizonK K_inf 2) v_sub := by
    rw [hK2]; exact hfrz_pos
  have hrH_mem : (17 / 12 : ℝ) ∈ Set.Ioo (1 : ℝ) 2 := by constructor <;> norm_num
  have hKH : livingHorizonK K_inf (17 / 12) = (9 / 16 : ℝ) * K_inf := by
    dsimp only [livingHorizonK]; ring
  have hsqH : Real.sqrt (livingHorizonK K_inf (17 / 12)) = (3 / 4 : ℝ) * Real.sqrt K_inf := by
    rw [hKH, Real.sqrt_mul (by norm_num)]
    have h916 : Real.sqrt (9 / 16 : ℝ) = 3 / 4 := by
      rw [Real.sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)]; norm_num
    rw [h916]
  have hcOutH : cOut (livingHorizonK K_inf (17 / 12)) v_sub = 0 := by
    dsimp only [cOut, v_sub]; rw [hsqH]; ring
  have hderivH : HasDerivAt (fun r => cOut (livingHorizonK K_inf r) v_sub)
      ((1 / 2 : ℝ) * Real.sqrt K_inf) (17 / 12) := by
    have hlin : HasDerivAt (fun r => livingHorizonK K_inf r) ((3 / 4 : ℝ) * K_inf) (17 / 12) := by
      have h1 : HasDerivAt (fun r : ℝ => (r - 1)) 1 (17 / 12) := (hasDerivAt_id (17 / 12)).sub_const 1
      have h2 := ((h1.const_mul (3 / 4 : ℝ)).const_add (1 / 4 : ℝ)).mul_const K_inf
      convert h2 using 1
      ring
    have hKH_ne : livingHorizonK K_inf (17 / 12) ≠ 0 := by
      rw [hKH]; exact (mul_pos (by norm_num) hKpos).ne'
    have hsqd := (hlin.sqrt hKH_ne).sub_const v_sub
    convert hsqd using 1
    rw [hsqH]
    field_simp [hsqK.ne']
    rw [Real.sq_sqrt hKpos.le]
  have hTH : 0 < acousticHawkingTemp ((1 / 2 : ℝ) * Real.sqrt K_inf) :=
    painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law.2.2.1 _ (by positivity)
  have htrap : 1 / Real.sqrt K_inf < 1 / Real.sqrt ((1 / 4 : ℝ) * K_inf) := by
    have h1 := (painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law.2.2.2
      K_inf 1 (1 / 4) (1 / 8) hKpos one_pos (by norm_num) (by norm_num) (by norm_num)).1
    exact h1
  have hrefl : coreImpedanceReflectance (1 / 4) = 1 / 9 := by
    dsimp only [coreImpedanceReflectance]
    have h14 : Real.sqrt (1 / 4 : ℝ) = 1 / 2 := by
      rw [Real.sqrt_eq_iff_eq_sq (by norm_num) (by norm_num)]; norm_num
    rw [h14]; norm_num
  exact ⟨hvac, hKpos, hscr, hch, hflux_shift, hpv_ex, hgn_ex, hexp_pos,
    hfrz_eq, hfrz_pos, hK_icc, hcOut1, hcIn1, hcOut2,
    ⟨hrH_mem, hcOutH, hderivH, hTH⟩, ⟨htrap, hrefl⟩⟩

/-- **Part 4 Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_living_massless_flux_and_one_way_horizon_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_massless_horizon_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      (diffusiveFluxOp threeShellLaplacian 1 (1 / 2) 1).mulVec (fun _ => 1) = 0 ∧
      0 < cOut S.K_4D ((3 / 4 : ℝ) * Real.sqrt S.K_4D) ∧
      cOut (livingHorizonK S.K_4D 1) ((3 / 4 : ℝ) * Real.sqrt S.K_4D) < 0 ∧
      0 < cOut (livingHorizonK S.K_4D 2) ((3 / 4 : ℝ) * Real.sqrt S.K_4D) ∧
      cOut (livingHorizonK S.K_4D (17 / 12)) ((3 / 4 : ℝ) * Real.sqrt S.K_4D) = 0 ∧
      0 < acousticHawkingTemp ((1 / 2 : ℝ) * Real.sqrt S.K_4D) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_massless_flux_and_one_way_horizon_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, _, _, hflux, _, _, _, _, hfrz, _, hc1, _, hc2, ⟨_, hcH, _, hTH⟩, _⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hflux, hfrz, hc1, hc2, hcH, hTH⟩

end Part4RootedMasslessAndHorizonBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 109)
    ########################################################################################## -/

section RegisteredNodes

def node_fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy : NodeMeta :=
  { decl := ``fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod108.{IsZeroMean, dotProduct_mulVec_comm_of_symm}, Mathlib.{Matrix.add_mulVec, Matrix.smul_mulVec, Matrix.one_mulVec, Finset.sum_sub_distrib, Finset.sum_add_distrib, Finset.mul_sum, div_pos, mul_lt_mul_of_pos_right, field_simp, linarith}",
      "MODEL: fixed-scale linear living CliffordCLR operator J_CLR = delta_gap * I + p_1 * L on a symmetric graph Laplacian L (L 1 = 0, positive Fiedler gap on 1^perp)",
      "SCOPE: proves directly in the registered headline (1A) global/Kawasaki budget conservation L (J_CLR u - s) = 0 on 1^perp is algebraically identical to J_CLR u = s and leaves every nonuniform eigenmode screened with Yukawa mass m^2 = delta_gap / p_1 > 0 when delta_gap > 0; (1B) exact sub-fold (delta_gap < 0) Cahn-Hilliard finite-size threshold lam_star = -delta_gap / p_1 separating small-box stability (lam_min > lam_star) from large-box spinodal coarsening (lam_min < lam_star); and (1C) exact masslessness characterization delta_gap = 0. HARD BOUNDARY: linear spectral dichotomy on finite graphs; nonlinear 3D Cahn-Hilliard phase separation at delta_gap < 0 is tested empirically in EXP-LP-109"
    ],
    title := "PART 1 (MOD 109) — FIXED-SCALE CONSERVED-BUDGET SCREENING NO-GO & CAHN–HILLIARD DICHOTOMY",
    paper := "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean (Module 109, Part 1)" }

def node_gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law : NodeMeta :=
  { decl := ``gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod108.{IsZeroMean, dotProduct_mulVec_comm_of_symm}, Part1.{clrLinearOp}, Mathlib.{hasDerivAt_inv, Real.exp_pos, Real.exp_lt_one_iff, one_div_lt_one_div_of_lt, div_lt_div_iff₀, field_simp, linarith, nlinarith}",
      "MODEL: zero-free-parameter Gauss-law diffusive-flux living CliffordCLR operator M_flux = R_0 * (L * J_CLR) on log-stiffness u = ln(K / K_inf), with continuum 3D Newtonian potential Phi(r) = -G_N M / r and Yukawa potential -(G_N M / r) exp(-m r)",
      "SCOPE: proves directly in the registered headline (2A) exact shift symmetry M_flux 1 = 0 (zero screening mass m^2 = 0 for all delta_gap > 0 without fine-tuning), strict positive-definiteness on 1^perp, and strict uniqueness of zero-mean solutions; (2B) exact Pauli-Villars partial-fraction identity 1/(R_0 lam (delta_gap + p_1 lam)) = G_liv * (1/lam - 1/(lam + m_uv^2)), strict positivity K_inf exp(u) > 0, and exact living thermal amplification G_liv / G_loc = f_0 / (f_0 - chi_unif) > 1; and (2C) exact 3D continuum 1/r HasDerivAt, inverse-square force F = -G_N M / r^2 < 0, and strict dominance over every Yukawa potential. HARD BOUNDARY: linearized graph-flux operator and continuum 1/r radial law; nonlinear 3D XY + diffusive-flux CliffordCLR scaling across L = 12..24 is audited in EXP-LP-109"
    ],
    title := "PART 2 (MOD 109) — GAUSS-LAW DIFFUSIVE-FLUX MASSLESS `1/r` PROTECTION, PAULI–VILLARS & LIVING `G_N` AMPLIFICATION",
    paper := "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean (Module 109, Part 2)" }

def node_painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law : NodeMeta :=
  { decl := ``painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{intermediate_value_Icc, Real.continuous_sqrt, Real.sqrt_pos, Real.sqrt_lt_sqrt, Real.pi_pos, div_pos, div_lt_div_iff₀, linarith, nlinarith}",
      "MODEL: radial Painleve-Gullstrand acoustic characteristic speeds cOut(K, v) = sqrt(K) - v and cIn(K, v) = -sqrt(K) - v, acoustic Hawking temperature T_H = kappa_H / (2 pi), and zero-flow core impedance reflectance ((1 - sqrt(eps))/(1 + sqrt(eps)))^2",
      "SCOPE: proves directly in the registered headline (3A) Frozen no-horizon criterion (0 <= v < sqrt(K_inf) implies cOut > 0 everywhere); (3B) Living transonic one-way horizon existence via IVT (for continuous positive K(r) > 0 with sqrt(K(r_in)) < v(r_in) and v(r_out) < sqrt(K(r_out)), both cOut < 0 and cIn < 0 inside, cOut > 0 outside, exact horizon r_H in (r_in, r_out) with v(r_H) = sqrt(K(r_H)) and K(r_H) > 0, and T_H > 0 for kappa_H > 0); and (3C) zero-flow (v = 0) strict escape-time blowup and strictly increasing core reflectance as eps -> 0+. HARD BOUNDARY: radial characteristic-speed and WKB impedance analysis for prescribed background inflow v(r); 3D live continuing-CLR (dK/dt != 0) Painleve-Gullstrand wavepacket trapping and v = 0 optical trapping are audited empirically in EXP-LP-109"
    ],
    title := "PART 3 (MOD 109) — PAINLEVÉ–GULLSTRAND LIVING TRANSONIC ONE-WAY HORIZON & DEEP OPTICAL TRAP LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean (Module 109, Part 3)" }

def node_canonical_living_massless_flux_and_one_way_horizon_bridge : NodeMeta :=
  { decl := ``canonical_living_massless_flux_and_one_way_horizon_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod108.{threeShellLaplacian, dipoleSource3, threeShellLaplacian_props, canonical_living_two_body_wep_and_massless_bridge}, Part1.{clrLinearOp, fixed_scale_conserved_budget_screening_and_cahn_hilliard_dichotomy}, Part2.{diffusiveFluxOp, gauss_law_diffusive_flux_massless_pauli_villars_and_living_G_amplification_law}, Part3.{cOut, cIn, acousticHawkingTemp, coreImpedanceReflectance, painleve_gullstrand_living_transonic_one_way_horizon_and_optical_trap_law}",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D, c_inf = 5/6) coupled to 3-shell Laplacian L_3 and constructive living radial profile K(r) = (1/4 + 3/4 (r - 1)) K_inf on [1, 2] with subsonic-on-Frozen inflow v = (3/4) sqrt(K_inf)",
      "SCOPE: wires Rung-0 SubstrateSpec S directly to (1) exact L_3 conserved-budget screening vs Cahn-Hilliard sign flip; (2) exact Gauss-law diffusive-flux shift protection (M_flux 1 = 0), Pauli-Villars decomposition, 2x living G_N amplification, and K_inf exp(u) > 0; (3) exact constructive transonic living horizon witness where Frozen has cOut = (1/4) sqrt(K_inf) > 0 everywhere while positive living K(r) > 0 produces cOut(1) < 0, cIn(1) < 0, cOut(2) > 0, exact horizon r_H = 17/12, exact surface gravity kappa_H = (1/2) sqrt(K_inf) > 0, and T_H > 0; and (4) v = 0 deep optical delay & reflectance 1/9. HARD BOUNDARY (eft_interface_bridged): constructive 3-shell and radial-profile EFT bridge; live 3D XY + diffusive-flux CliffordCLR 1/r scaling, Cahn-Hilliard coarsening, and live continuing-CLR 3D Painleve-Gullstrand wavepacket trapping are audited empirically in EXP-LP-109, while dynamical spin-2 fluid gravity remains reserved for Rung 2.15 (EXP-LP-110)"
    ],
    title := "PART 4A (MOD 109) — `.rooted` LIVING MASSLESS DIFFUSIVE-FLUX & TRANSONIC HORIZON BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean (Module 109, Part 4)" }

def node_canonical_living_massless_horizon_witness : NodeMeta :=
  { decl := ``canonical_living_massless_horizon_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_massless_flux_and_one_way_horizon_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with exact diffusive-flux shift protection, positive subsonic Frozen cOut > 0 vs trapped living core cOut(1) < 0, escaping living exterior cOut(2) > 0, exact horizon r_H = 17/12, and positive acoustic Hawking temperature T_H > 0. HARD BOUNDARY (eft_interface_bridged): constructive EFT witness; full 3D nonlinear dynamics are executed in EXP-LP-109"
    ],
    title := "PART 4B (MOD 109) — NON-VACUOUS LIVING MASSLESS & ONE-WAY HORIZON WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw.lean (Module 109, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingMasslessScaleInvariantGravityAndOneWayHorizonLaw
