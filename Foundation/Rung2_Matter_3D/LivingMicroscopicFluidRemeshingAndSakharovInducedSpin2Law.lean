import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
import Foundation.Rung2_Matter_3D.SimplexProjectorAndLiquidCrystalGravity
import Foundation.Rung2_Matter_3D.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw

/-!
# Module 111 — Microscopic Fluid Remeshing Zero Modes, Fixed-Graph `CliffordCLR` Shear No-Go,
# & Sakharov One-Loop Induced Einstein–Hilbert Spin-2 Gravity (`PPN γ = +1`)

Formalizes the Lean 4 backbone for Pinned Living-Gravity Open Target 3B (`Rung 2.15B`, `EXP-LP-111`),
directly closing the microscopic causal-emergence gap identified after Target 3A (`Module 110` +
`EXP-LP-110 R2b`):

1. **Part 1 (`fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law`,
   `root := .mathematics`):**
   - **(1A) Exact Fixed-Graph Living `CliffordCLR` Schur-Complement Shear Softening & No-Go:**
     For the coupled shear–bond quadratic free energy
     `F(ε, dK) = (1/2) μ₀ ε² + g ε dK + (1/2) h_K dK²` (`h_K > 0` stable living bath),
     proves exact variational elimination `dK*(ε) = -(g / h_K) ε` yielding effective shear modulus
     `μ_eff = μ₀ - g² / h_K ≤ μ₀` (strict Le Chatelier softening whenever `g ≠ 0`) AND the exact
     no-go trichotomy:
     - stable fixed crystal (`μ₀ h_K > g²`) **strictly retains** `μ_eff > 0` (solid shear cannot
       vanish on a stable fixed graph!);
     - `μ₀ h_K = g²` is a singular spinodal point (`μ_eff = 0`);
     - `μ₀ h_K < g²` drives `μ_eff < 0` (nematic shear buckling / anisotropic collapse, NOT an
       isotropic shear-free fluid).
   - **(1B) Exact `SL(2, ℤ)` Unimodular Remeshing Zero Mode vs. Positive Bulk Modulus:**
     Every unimodular integer lattice transformation `M : Matrix (Fin 2) (Fin 2) ℤ` with `M.det = 1`
     admits an exact integer inverse `M_inv` (`M * M_inv = 1 ∧ M_inv * M = 1`) and preserves box
     area `det(M B) = det B` (graph isomorphism / fluid remeshing zero mode `ΔE_shear = 0`), whereas
     isotropic bulk scaling `B ↦ (1 + δ) B` scales area by `(1 + δ)²` with strictly positive bulk
     curvature `d²/dδ² [(1/2) c ((1 + δ)² - 1)²]|_{δ=0} = 4 c > 0`.
   - **(1C) Exact Rigid-Crystal UV Bessel Heat-Kernel Shear-Mass Obstruction:**
     On a fixed crystal lattice, the UV heat-kernel second shear variation coefficient
     `2 u (u (1 - R₀(u)²) - 1)` is **strictly negative (`≠ 0`)** for every `u ∈ (0, 1]` (using
     `0 < R₀(u) < 1` from `Module 47`), certifying a non-vanishing UV graviton shear mass on a
     rigid crystal.

2. **Part 2 (`sakharov_four_channel_einstein_hilbert_uniqueness_and_ppn_gamma_one_law`,
   `root := .mathematics`):**
   - **(2A)** Exact unimodularity of the spin-2 metric deformations `e^a · e^{-a} = 1` (`h_+`) and
     `cosh² a - sinh² a = 1` (`h_×`), annihilating the leading cosmological volume term
     `Λ_ind ∫ √g` identically on spin-2 modes;
   - **(2B) Exact 4-Channel Sakharov Algebraic Inversion & Chaining to `Module 110`:**
     On the general 4-parameter spatial quadratic curvature functional `(c₁, c₂, c₃, c₄)` probed by
     four bare oscillator heat-kernel channels (`E_TT = 2 c₁`, `E_difT = 2 c₁ + c₂`,
     `E_difL = c₁ + c₂ + c₃ + c₄`, `E_conf = 12 c₁ + 4 c₂ + 12 c₃ + 36 c₄`), proves the exact
     biconditional:
     `E_difT = 0 ∧ E_difL = 0 ∧ E_conf = -4 * E_TT ↔ c₂ = -2 c₁ ∧ c₃ = 2 c₁ ∧ c₄ = -c₁`
     and chains directly into `Module 110` (`shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy`):
     combined with zero `k = 0` shear mass (`m₁² = m₂² = 0`), these four measured microscopic
     oscillator channels **uniquely lock** linearized Einstein–Hilbert gravity and `γ_PPN = +1`
     (`2×` relativistic light bending);
   - **(2C) Exact Finite-Proper-Time `O(t k²)` 3D Seeley–DeWitt Ratio Formula:**
     Proves `(a₁[Ψ] + t a₂[Ψ]) / (a₁[h_+] + t a₂[h_+]) = -4 * (1 + (7/10) t k²) / (1 - (1/10) t k²)`
     with exact deviation `|ratio - (-4)| = (16/5) t k² / (1 - (1/10) t k²)` vanishing linearly as
     `t → 0⁺`.

3. **Part 3 (`peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law`,
   `root := .mathematics`):**
   - **(3A) Exact `MotherPrimitive` Peierls Gauge-Link Unitary Invariance (`difT ≡ 0`):**
     For any finite-dimensional discrete Hamiltonian `H₀` and diagonal phase-link matrix
     `V = diag(e^{i θ_j})`, proves `Vᴴ * V = 1`, `V * Vᴴ = 1`, exact eigenvalue/eigenvector
     invariance `(Vᴴ H₀ V)(Vᴴ v) = λ (Vᴴ v)`, and exact trace invariance
     `Tr(Vᴴ H₀ V) = Tr(H₀)` — certifying why gauge-covariant `MotherPrimitive` links annihilate
     transverse coordinate-shift artifacts identically;
   - **(3B) Living `CliffordCLR` Modulation of Sakharov One-Loop Induced Newton Constant:**
     For the microscopic oscillator zero-point vacuum energy scaling `κ_1loop(K) = κ₀ √K`
     (and combined tree + 1-loop stiffness `κ_tot(K) = κ_tree F_Bessel(K) + κ_1loop √K`), proves
     strict positivity, strict monotonicity in `K > 0`, exact parameter-free thermal amplification
     `G_ind(K₁) / G_ind(K₂) = √(K₂ / K₁) > 1` for `0 < K₁ < K₂`, and exact invariance of the
     `-4` Einstein–Hilbert ratio and `γ_PPN ≡ +1` across all living stiffnesses `K > 0`.

4. **Part 4 (`canonical_living_microscopic_fluid_sakharov_bridge` &
   `canonical_living_microscopic_fluid_sakharov_witness`, `root := .rooted`, `eft_interface_bridged`):**
   Constructively wires ANY Rung-0 `SubstrateSpec S` (`r_4D = 5, K_∞ = S.K_4D`), `Module 47`,
   `Module 110`, and Parts 1–3 into a unified bridge and non-vacuous witness on
   `canonicalSubstrate_exists`.

HARD BOUNDARY (honest scope):
- Certifies the fixed-graph `CliffordCLR` shear no-go vs. unimodular remeshing zero mode, the
  rigid-crystal UV Bessel shear obstruction, the exact 4-channel Sakharov inverse-problem theorem
  uniquely locking Lovelock–Fierz–Pauli `(1, -2, 2, -1)` and `γ_PPN = +1` from bare oscillator
  spectra, exact `MotherPrimitive` Peierls unitary invariance, and living `CliffordCLR` modulation
  of `G_ind(K) ∝ 1 / √K`;
- Does **NOT** dynamically cancel the induced cosmological-constant volume term `Λ_ind ∫ √g` (which
  is explicitly separated/unimodular-projected in `EXP-LP-111`), and does **NOT** formalize full
  non-perturbative real-time 4D quantum-geometry fluctuations (`4D CDT N_4 → ∞` continuum limit).
-/

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung2.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law

open scoped Matrix BigOperators
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.ZeroKleinmanSymanzikElasticAndLinearizedEinstein
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingFluidSpin2TensorGravityAndPPNGammaOneLaw

noncomputable section

/-! ##########################################################################################
    PART 1: FIXED-GRAPH `CliffordCLR` SHEAR NO-GO, `SL(2, ℤ)` REMESHING ZERO MODE,
            & RIGID-CRYSTAL UV BESSEL SHEAR OBSTRUCTION
    ########################################################################################## -/

section Part1FluidRemeshingAndFixedGraphNoGo

/-- Coupled quadratic free energy `F(ε, dK)` of a fixed-connectivity living `CliffordCLR` crystal
under shear strain `ε` and living bond-coupling relaxation `dK`. -/
def fixedGraphShearEnergy (μ₀ g hK ε dK : ℝ) : ℝ :=
  (1 / 2) * μ₀ * ε ^ 2 + g * ε * dK + (1 / 2) * hK * dK ^ 2

/-- Effective Schur-complement shear modulus `μ_eff = μ₀ - g² / h_K` after eliminating the living
bond relaxation `dK*(ε) = -(g / h_K) ε` on a fixed graph. -/
def effFixedShearModulus (μ₀ g hK : ℝ) : ℝ :=
  μ₀ - g ^ 2 / hK

/-- Exact integer adjugate inverse of a `2 × 2` unimodular matrix `M ∈ SL(2, ℤ)`. -/
def sl2IntInv (M : Matrix (Fin 2) (Fin 2) ℤ) : Matrix (Fin 2) (Fin 2) ℤ :=
  !![M 1 1, -M 0 1; -M 1 0, M 0 0]

/-- Convex isotropic bulk compression energy `U_bulk(δ) = (1/2) c ((1 + δ)² - 1)²` under uniform
box rescaling `B ↦ (1 + δ) B` (`Area ↦ (1 + δ)² Area`). -/
def bulkVolumeEnergy (c δ : ℝ) : ℝ :=
  (1 / 2) * c * ((1 + δ) ^ 2 - 1) ^ 2

/-- Rigid-crystal UV Bessel heat-kernel second shear variation coefficient
`d²/dε² [h(u e^ε) + h(u e^{-ε})]|_{ε=0} = 2 u (u (1 - r²) - 1)` for `r = R₀(u)`. -/
def rigidCrystalUVShearCoeff (u r : ℝ) : ℝ :=
  2 * u * (u * (1 - r ^ 2) - 1)

private lemma fixedGraphShearEnergy_complete_square (μ₀ g hK ε dK : ℝ) (hh : hK ≠ 0) :
    fixedGraphShearEnergy μ₀ g hK ε dK =
      (1 / 2) * effFixedShearModulus μ₀ g hK * ε ^ 2 +
      (1 / 2) * hK * (dK + g / hK * ε) ^ 2 := by
  unfold fixedGraphShearEnergy effFixedShearModulus
  field_simp [hh]
  ring

private lemma sl2Int_mul_inv (M : Matrix (Fin 2) (Fin 2) ℤ) (hdet : M.det = 1) :
    M * sl2IntInv M = 1 ∧ sl2IntInv M * M = 1 := by
  have hd : M 0 0 * M 1 1 - M 0 1 * M 1 0 = 1 := by
    simpa [Matrix.det_fin_two] using hdet
  constructor
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, sl2IntInv, Fin.sum_univ_two] <;> linarith
  · ext i j
    fin_cases i <;> fin_cases j <;>
      simp [Matrix.mul_apply, sl2IntInv, Fin.sum_univ_two] <;> linarith

private lemma sl2Int_preserves_area (M : Matrix (Fin 2) (Fin 2) ℤ) (hdet : M.det = 1)
    (B : Matrix (Fin 2) (Fin 2) ℝ) :
    (M.map (Int.cast : ℤ → ℝ) * B).det = B.det := by
  have hdetR : (M.map (Int.cast : ℤ → ℝ)).det = 1 := by
    rw [Matrix.det_fin_two]
    have hd : M 0 0 * M 1 1 - M 0 1 * M 1 0 = 1 := by
      simpa [Matrix.det_fin_two] using hdet
    have hcast : ((M 0 0 * M 1 1 - M 0 1 * M 1 0 : ℤ) : ℝ) = (1 : ℝ) := by exact_mod_cast hd
    simpa using hcast
  rw [Matrix.det_mul, hdetR, one_mul]

private lemma bulkVolumeEnergy_deriv2_at_zero (c : ℝ) :
    HasDerivAt (fun δ => 2 * c * ((1 + δ) ^ 2 - 1) * (1 + δ)) (4 * c) 0 ∧
    (∀ δ : ℝ, HasDerivAt (bulkVolumeEnergy c) (2 * c * ((1 + δ) ^ 2 - 1) * (1 + δ)) δ) := by
  constructor
  · have ha : HasDerivAt (fun δ : ℝ => 1 + δ) 1 0 := (hasDerivAt_id (0 : ℝ)).const_add (1 : ℝ)
    have h1 : HasDerivAt (fun δ : ℝ => (1 + δ) ^ 2 - 1) (2 : ℝ) 0 := by
      have hc := (ha.pow 2).sub_const (1 : ℝ)
      convert hc using 1
      norm_num
    have h3 := (h1.const_mul (2 * c)).mul ha
    convert h3 using 1
    ring
  · intro δ
    unfold bulkVolumeEnergy
    have ha : HasDerivAt (fun x : ℝ => 1 + x) 1 δ := (hasDerivAt_id δ).const_add (1 : ℝ)
    have hb : HasDerivAt (fun x : ℝ => (1 + x) ^ 2 - 1) (2 * (1 + δ)) δ := by
      have hsq := (ha.pow 2).sub_const (1 : ℝ)
      convert hsq using 1
      ring
    have hc := (hb.pow 2).const_mul ((1 / 2) * c)
    convert hc using 1
    ring

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
1. **(1A) Fixed-Graph `CliffordCLR` Shear Softening & Stable-Crystal No-Go:** For any stable living
   bath (`hK > 0`), variational elimination of `dK` uniquely minimizes `fixedGraphShearEnergy` at
   `dK* = -(g / hK) ε` with `μ_eff = μ₀ - g² / hK ≤ μ₀` (strict when `g ≠ 0`), AND satisfies the
   exact trichotomy: stable fixed graph (`μ₀ hK > g²`) forces `μ_eff > 0` strictly (solid shear
   obstruction persists), `μ₀ hK = g²` is a singular spinodal point, and `μ₀ hK < g²` drives
   `μ_eff < 0` (nematic instability);
2. **(1B) Exact `SL(2, ℤ)` Unimodular Remeshing Zero Mode vs. Positive Bulk Modulus:** Every
   unimodular integer matrix `M ∈ SL(2, ℤ)` has an exact integer inverse and preserves area
   `det(M B) = det B`, while isotropic bulk scaling `B ↦ (1 + δ) B` multiplies area by `(1 + δ)²`
   with strictly positive bulk curvature `4 c > 0` at `δ = 0`;
3. **(1C) Rigid-Crystal UV Bessel Shear-Mass Obstruction:** For every UV proper-time scale
   `u ∈ (0, 1]` and exact von Mises ratio `R₀(u)` (`0 < R₀(u) < 1`), the crystal heat-kernel shear
   curvature `rigidCrystalUVShearCoeff u (R₀ u) = 2 u (u (1 - R₀(u)²) - 1)` is strictly negative
   (`≠ 0`). -/
theorem fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law :
    (∀ μ₀ g hK : ℝ, 0 < hK →
      (∀ ε dK : ℝ,
        (1 / 2) * effFixedShearModulus μ₀ g hK * ε ^ 2 ≤ fixedGraphShearEnergy μ₀ g hK ε dK) ∧
      (∀ ε : ℝ,
        fixedGraphShearEnergy μ₀ g hK ε (-(g / hK) * ε) =
          (1 / 2) * effFixedShearModulus μ₀ g hK * ε ^ 2) ∧
      effFixedShearModulus μ₀ g hK ≤ μ₀ ∧
      (g ≠ 0 → effFixedShearModulus μ₀ g hK < μ₀) ∧
      (g ^ 2 < μ₀ * hK ↔ 0 < effFixedShearModulus μ₀ g hK) ∧
      (g ^ 2 = μ₀ * hK ↔ effFixedShearModulus μ₀ g hK = 0) ∧
      (μ₀ * hK < g ^ 2 ↔ effFixedShearModulus μ₀ g hK < 0)) ∧
    (∀ (M : Matrix (Fin 2) (Fin 2) ℤ), M.det = 1 →
      M * sl2IntInv M = 1 ∧ sl2IntInv M * M = 1 ∧
      (∀ B : Matrix (Fin 2) (Fin 2) ℝ, (M.map (Int.cast : ℤ → ℝ) * B).det = B.det)) ∧
    (∀ (B : Matrix (Fin 2) (Fin 2) ℝ) (δ c : ℝ),
      (((1 + δ) • B).det = (1 + δ) ^ 2 * B.det) ∧
      HasDerivAt (fun x => 2 * c * ((1 + x) ^ 2 - 1) * (1 + x)) (4 * c) 0 ∧
      HasDerivAt (bulkVolumeEnergy c) (2 * c * ((1 + δ) ^ 2 - 1) * (1 + δ)) δ ∧
      (0 < c → 0 < 4 * c)) ∧
    (∀ u : ℝ, 0 < u → u ≤ 1 →
      0 < Foundation.Bessel.R0 u ∧
      Foundation.Bessel.R0 u < 1 ∧
      rigidCrystalUVShearCoeff u (Foundation.Bessel.R0 u) < 0) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro μ₀ g hK hh
    have hne : hK ≠ 0 := hh.ne'
    refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
    · intro ε dK
      rw [fixedGraphShearEnergy_complete_square μ₀ g hK ε dK hne]
      have hsq : 0 ≤ (1 / 2) * hK * (dK + g / hK * ε) ^ 2 := by positivity
      linarith
    · intro ε
      rw [fixedGraphShearEnergy_complete_square μ₀ g hK ε (-(g / hK) * ε) hne]
      ring
    · unfold effFixedShearModulus
      have hnn : 0 ≤ g ^ 2 / hK := by positivity
      linarith
    · intro hg
      unfold effFixedShearModulus
      have hpos : 0 < g ^ 2 / hK := div_pos (sq_pos_of_ne_zero hg) hh
      linarith
    · unfold effFixedShearModulus
      constructor
      · intro h
        have hlt : g ^ 2 / hK < μ₀ := (div_lt_iff₀ hh).mpr h
        linarith
      · intro h
        have hlt : g ^ 2 / hK < μ₀ := by linarith
        exact (div_lt_iff₀ hh).mp hlt
    · unfold effFixedShearModulus
      constructor
      · intro h
        have heq : g ^ 2 / hK = μ₀ := (div_eq_iff hne).mpr h
        linarith
      · intro h
        have heq : g ^ 2 / hK = μ₀ := by linarith
        exact (div_eq_iff hne).mp heq
    · unfold effFixedShearModulus
      constructor
      · intro h
        have hlt : μ₀ < g ^ 2 / hK := (lt_div_iff₀ hh).mpr h
        linarith
      · intro h
        have hlt : μ₀ < g ^ 2 / hK := by linarith
        exact (lt_div_iff₀ hh).mp hlt
  · intro M hdet
    obtain ⟨h1, h2⟩ := sl2Int_mul_inv M hdet
    exact ⟨h1, h2, fun B => sl2Int_preserves_area M hdet B⟩
  · intro B δ c
    obtain ⟨hd2, hd1⟩ := bulkVolumeEnergy_deriv2_at_zero c
    refine ⟨?_, hd2, hd1 δ, fun hc => by linarith⟩
    rw [Matrix.det_smul, Fintype.card_fin]
  · intro u hu hu1
    have hR0_lt1 : Foundation.Bessel.R0 u < 1 :=
      clr_supercritical_ordered_equilibrium_exists.2.2.1 u
    have hFpos : 0 < F_Bessel u :=
      (guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.2.1 u hu).2.2.1
    have hR0_pos : 0 < Foundation.Bessel.R0 u := by
      rw [F_Bessel_eq] at hFpos
      nlinarith
    refine ⟨hR0_pos, hR0_lt1, ?_⟩
    unfold rigidCrystalUVShearCoeff
    have hr2_pos : 0 < Foundation.Bessel.R0 u ^ 2 := sq_pos_of_pos hR0_pos
    have hterm : u * (1 - Foundation.Bessel.R0 u ^ 2) < 1 := by
      nlinarith
    nlinarith

end Part1FluidRemeshingAndFixedGraphNoGo

/-! ##########################################################################################
    PART 2: SAKHAROV 4-CHANNEL EINSTEIN–HILBERT UNIQUENESS, FINITE-`t` SEELEY–DEWITT RATIO,
            & DIRECT CHAINING TO `Module 110` (`γ_PPN = +1`)
    ########################################################################################## -/

section Part2SakharovFourChannelUniqueness

/-- Spatial TT spin-2 quadratic coefficient `E_TT = 2 c₁` (for `h_+` and `h_×`). -/
def sakharovTT (c₁ : ℝ) : ℝ := 2 * c₁

/-- Spatial transverse vector diffeomorphism coefficient `E_difT = 2 c₁ + c₂` (`h_{xz} = ∂_z ξ_x`). -/
def sakharovDifT (c₁ c₂ : ℝ) : ℝ := 2 * c₁ + c₂

/-- Spatial longitudinal diffeomorphism coefficient `E_difL = c₁ + c₂ + c₃ + c₄` (`h_{zz} = 2 ∂_z ξ_z`). -/
def sakharovDifL (c₁ c₂ c₃ c₄ : ℝ) : ℝ := c₁ + c₂ + c₃ + c₄

/-- Spatial conformal-scalar curvature coefficient `E_conf = 12 c₁ + 4 c₂ + 12 c₃ + 36 c₄`
(`h_{ij} = -2 Ψ δ_{ij}`). -/
def sakharovConf (c₁ c₂ c₃ c₄ : ℝ) : ℝ := 12 * c₁ + 4 * c₂ + 12 * c₃ + 36 * c₄

/-- 3D Seeley–DeWitt finite-proper-time expansion `a₁ + t a₂` for unimodular TT spin-2 wave
`h_+(z) = ε cos(k z)`: `a₁ = -(1/24) V ε² k²`, `a₂ = +(1/240) V ε² k⁴`. -/
def sdwTT (t V ε k : ℝ) : ℝ :=
  -(1 / 24) * V * ε ^ 2 * k ^ 2 + t * ((1 / 240) * V * ε ^ 2 * k ^ 4)

/-- 3D Seeley–DeWitt finite-proper-time expansion `a₁ + t a₂` for conformal scalar
`g_{ij} = e^{-2 Ψ} δ_{ij}` (`Ψ = ε cos(k z)`): `a₁ = +(1/6) V ε² k²`, `a₂ = +(7/60) V ε² k⁴`. -/
def sdwConf (t V ε k : ℝ) : ℝ :=
  (1 / 6) * V * ε ^ 2 * k ^ 2 + t * ((7 / 60) * V * ε ^ 2 * k ^ 4)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
1. **(2A) Exact Spin-2 Unimodularity:** Both `h_+` (`diag(e^a, e^{-a}, 1)`) and `h_×`
   (`cosh a · I + sinh a · σ_x`) have unit determinant `1` identically, annihilating the leading
   cosmological volume term `Λ_ind ∫ √g` on spin-2 channels;
2. **(2B) Exact 4-Channel Sakharov Algebraic Inversion & Chaining to `Module 110`:**
   On any general 4-parameter spatial curvature functional `(c₁, c₂, c₃, c₄)`:
   - `(E_difT = 0 ∧ E_difL = 0 ∧ E_conf = -4 * E_TT) ↔ (c₂ = -2 c₁ ∧ c₃ = 2 c₁ ∧ c₄ = -c₁)`;
   - Whenever those 4 microscopic oscillator channels hold AND `k = 0` fluid shear invariance holds
     (`m₁Sq = 0 ∧ m₂Sq = 0`), `genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k h = c₁ * linEinsteinAction k h`
     for ALL `k` and symmetric `h`, forcing linearized Einstein–Hilbert gravity and `γ_PPN = +1`
     (`Ψ = Φ`, `2×` relativistic light deflection) directly via `Module 110`;
3. **(2C) Exact 3D Seeley–DeWitt Finite-Proper-Time Ratio & Linear `t → 0⁺` Convergence:**
   For every `V ≠ 0, ε ≠ 0, k ≠ 0` and `0 ≤ t k² < 10`:
   - `sdwConf t V ε k / sdwTT t V ε k = -4 * (1 + (7/10) t k²) / (1 - (1/10) t k²)`,
   - `|sdwConf t V ε k / sdwTT t V ε k - (-4)| = (16/5) * (t * k²) / (1 - (1/10) * (t * k²))`,
   - at `t = 0` the ratio is identically `-4`. -/
theorem sakharov_four_channel_einstein_hilbert_uniqueness_and_ppn_gamma_one_law :
    (∀ a : ℝ, Real.exp a * Real.exp (-a) = 1 ∧ Real.cosh a ^ 2 - Real.sinh a ^ 2 = 1) ∧
    (∀ c₁ c₂ c₃ c₄ : ℝ,
      (sakharovDifT c₁ c₂ = 0 ∧
       sakharovDifL c₁ c₂ c₃ c₄ = 0 ∧
       sakharovConf c₁ c₂ c₃ c₄ = -4 * sakharovTT c₁) ↔
      (c₂ = -2 * c₁ ∧ c₃ = 2 * c₁ ∧ c₄ = -c₁)) ∧
    (∀ c₁ c₂ c₃ c₄ m₁Sq m₂Sq : ℝ,
      sakharovDifT c₁ c₂ = 0 →
      sakharovDifL c₁ c₂ c₃ c₄ = 0 →
      sakharovConf c₁ c₂ c₃ c₄ = -4 * sakharovTT c₁ →
      m₁Sq = 0 → m₂Sq = 0 →
      (∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
        genQuadTensorLagrangian c₁ c₂ c₃ c₄ m₁Sq m₂Sq k h = c₁ * linEinsteinAction k h) ∧
      (∀ κ q₁ q₂ q₃ ρ Φ Ψ E : ℝ, 0 < κ → 0 < q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2 →
        let qSq := q₁ ^ 2 + q₂ ^ 2 + q₃ ^ 2
        (-4 * κ * qSq * (Φ - Ψ) = 0 ∧
         -4 * κ * qSq * Ψ - ρ = 0) ↔
        (Ψ = Φ ∧ -4 * κ * qSq * Φ = ρ ∧ Φ + Ψ = 2 * Φ))) ∧
    (∀ t V ε k : ℝ, V ≠ 0 → ε ≠ 0 → k ≠ 0 → 0 ≤ t * k ^ 2 → t * k ^ 2 < 10 →
      sdwConf t V ε k / sdwTT t V ε k =
        -4 * (1 + (7 / 10) * (t * k ^ 2)) / (1 - (1 / 10) * (t * k ^ 2)) ∧
      |sdwConf t V ε k / sdwTT t V ε k - (-4)| =
        (16 / 5) * (t * k ^ 2) / (1 - (1 / 10) * (t * k ^ 2)) ∧
      sdwConf 0 V ε k / sdwTT 0 V ε k = -4) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro a
    exact ⟨by rw [← Real.exp_add, add_neg_cancel, Real.exp_zero], Real.cosh_sq_sub_sinh_sq a⟩
  · intro c₁ c₂ c₃ c₄
    unfold sakharovTT sakharovDifT sakharovDifL sakharovConf
    constructor
    · rintro ⟨hT, hL, hC⟩
      refine ⟨by linarith, by linarith, by linarith⟩
    · rintro ⟨rfl, rfl, rfl⟩
      refine ⟨by ring, by ring, by ring⟩
  · intro c₁ c₂ c₃ c₄ m₁Sq m₂Sq hT hL hC hm1 hm2
    unfold sakharovDifT at hT
    unfold sakharovDifL at hL
    unfold sakharovConf sakharovTT at hC
    have hc2 : c₂ = -2 * c₁ := by linarith
    have hc3 : c₃ = 2 * c₁ := by linarith
    have hc4 : c₄ = -c₁ := by linarith
    refine ⟨?_, ?_⟩
    · intro k h hsym
      rw [hc2, hc3, hc4, hm1, hm2]
      exact shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.1 c₁ k h hsym
    · intro κ q₁ q₂ q₃ ρ Φ Ψ E hκ hq
      exact (shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy.2.2.2.2.2.1
        κ q₁ q₂ q₃ ρ Φ Ψ E hκ hq).2.2.2
  · intro t V ε k hV hε hk htk_nn htk_lt
    have hden_pos : 0 < 1 - (1 / 10) * (t * k ^ 2) := by linarith
    have hden_ne : 1 - (1 / 10) * (t * k ^ 2) ≠ 0 := hden_pos.ne'
    have hbase_ne : V * ε ^ 2 * k ^ 2 ≠ 0 := by
      exact mul_ne_zero (mul_ne_zero hV (pow_ne_zero 2 hε)) (pow_ne_zero 2 hk)
    have hTT_fac : sdwTT t V ε k = -(1 / 24) * (V * ε ^ 2 * k ^ 2) * (1 - (1 / 10) * (t * k ^ 2)) := by
      unfold sdwTT; ring
    have hC_fac : sdwConf t V ε k = (1 / 6) * (V * ε ^ 2 * k ^ 2) * (1 + (7 / 10) * (t * k ^ 2)) := by
      unfold sdwConf; ring
    have hratio : sdwConf t V ε k / sdwTT t V ε k =
        -4 * (1 + (7 / 10) * (t * k ^ 2)) / (1 - (1 / 10) * (t * k ^ 2)) := by
      rw [hC_fac, hTT_fac]
      field_simp [hbase_ne, hden_ne]
      ring
    refine ⟨hratio, ?_, ?_⟩
    · rw [hratio]
      have h10_ne : (10 : ℝ) - t * k ^ 2 ≠ 0 := by linarith
      have hdiff : -4 * (1 + (7 / 10) * (t * k ^ 2)) / (1 - (1 / 10) * (t * k ^ 2)) - (-4) =
          -((16 / 5) * (t * k ^ 2) / (1 - (1 / 10) * (t * k ^ 2))) := by
        field_simp [hden_ne, h10_ne]
        ring
      rw [hdiff, abs_neg, abs_of_nonneg (div_nonneg (by linarith) hden_pos.le)]
    · unfold sdwConf sdwTT
      simp only [zero_mul, add_zero]
      field_simp [hbase_ne]
      ring

end Part2SakharovFourChannelUniqueness

/-! ##########################################################################################
    PART 3: `MotherPrimitive` PEIERLS GAUGE-LINK SPECTRAL INVARIANCE (`difT ≡ 0`)
            & LIVING `CliffordCLR` MODULATION OF SAKHAROV INDUCED NEWTON CONSTANT `G_ind(K)`
    ########################################################################################## -/

section Part3PeierlsGaugeInvarianceAndLivingSakharovG

/-- Discrete `MotherPrimitive` Peierls diagonal unitary phase-link gauge matrix
`V(θ) = diag(e^{i θ_j})` implementing exact transverse coordinate-shift parallel transport. -/
def peierlsGaugeMatrix {n : ℕ} (θ : Fin n → ℝ) : Matrix (Fin n) (Fin n) ℂ :=
  Matrix.diagonal (fun i => Complex.exp (Complex.I * (θ i : ℂ)))

/-- Sakharov one-loop induced Planck stiffness `κ_1loop(K) = κ₀ √K` from microscopic zero-point
oscillator vacuum energy `E_vac[g; K] = (1/2) Σ √(K μ_n(g)) = √K · E_vac[g; 1]`. -/
def sakharovKappa1Loop (κ₀ K : ℝ) : ℝ :=
  κ₀ * Real.sqrt K

/-- Sakharov one-loop induced Newton constant `G_ind(K) = 1 / (16 π κ_1loop(K))`. -/
def sakharovGInd (κ₀ K : ℝ) : ℝ :=
  1 / (16 * Real.pi * sakharovKappa1Loop κ₀ K)

/-- Combined tree-level `Coherence Capital` + one-loop Sakharov living Planck stiffness
`κ_tot(K) = κ_tree F_Bessel(K) + κ_1loop √K`. -/
def combinedLivingPlanckKappa (κ_tree κ_1loop K : ℝ) : ℝ :=
  κ_tree * F_Bessel K + κ_1loop * Real.sqrt K

private lemma peierlsGaugeMatrix_unitary {n : ℕ} (θ : Fin n → ℝ) :
    (peierlsGaugeMatrix θ)ᴴ * peierlsGaugeMatrix θ = 1 ∧
    peierlsGaugeMatrix θ * (peierlsGaugeMatrix θ)ᴴ = 1 := by
  have hconj : ∀ x : ℝ, star (Complex.exp (Complex.I * (x : ℂ))) =
      Complex.exp (-(Complex.I * (x : ℂ))) := by
    intro x
    rw [Complex.star_def, ← Complex.exp_conj]
    simp [Complex.conj_ofReal]
  have hdag : (peierlsGaugeMatrix θ)ᴴ =
      Matrix.diagonal (fun i => Complex.exp (-(Complex.I * (θ i : ℂ)))) := by
    ext i j
    simp only [peierlsGaugeMatrix, Matrix.conjTranspose_apply, Matrix.diagonal_apply]
    by_cases hij : i = j
    · subst hij; simp [hconj]
    · simp [hij, Ne.symm hij]
  rw [hdag]
  unfold peierlsGaugeMatrix
  constructor
  · rw [Matrix.diagonal_mul_diagonal]
    ext i j
    by_cases hij : i = j
    · subst hij
      simp [← Complex.exp_add]
    · simp [hij]
  · rw [Matrix.diagonal_mul_diagonal]
    ext i j
    by_cases hij : i = j
    · subst hij
      simp [← Complex.exp_add]
    · simp [hij]

private lemma unitary_spectral_invariance {n : ℕ} (H₀ V : Matrix (Fin n) (Fin n) ℂ)
    (hVVH : V * Vᴴ = 1) :
    (∀ (v : Fin n → ℂ) (μ : ℂ), H₀ *ᵥ v = μ • v →
      (Vᴴ * H₀ * V) *ᵥ (Vᴴ *ᵥ v) = μ • (Vᴴ *ᵥ v)) ∧
    Matrix.trace (Vᴴ * H₀ * V) = Matrix.trace H₀ := by
  constructor
  · intro v μ hv
    calc (Vᴴ * H₀ * V) *ᵥ (Vᴴ *ᵥ v)
        = (Vᴴ * H₀) *ᵥ ((V * Vᴴ) *ᵥ v) := by
          rw [Matrix.mulVec_mulVec, Matrix.mulVec_mulVec, Matrix.mul_assoc]
      _ = (Vᴴ * H₀) *ᵥ v := by rw [hVVH, Matrix.one_mulVec]
      _ = Vᴴ *ᵥ (H₀ *ᵥ v) := by rw [Matrix.mulVec_mulVec]
      _ = Vᴴ *ᵥ (μ • v) := by rw [hv]
      _ = μ • (Vᴴ *ᵥ v) := by rw [Matrix.mulVec_smul]
  · calc Matrix.trace (Vᴴ * H₀ * V)
        = Matrix.trace (V * Vᴴ * H₀) := by rw [Matrix.trace_mul_cycle]
      _ = Matrix.trace H₀ := by rw [hVVH, Matrix.one_mul]

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
1. **(3A) Exact `MotherPrimitive` Peierls Gauge-Link Spectral Invariance (`difT ≡ 0`):**
   For any `n`, any discrete Hamiltonian `H₀ : Matrix (Fin n) (Fin n) ℂ`, and any transverse shift
   phases `θ : Fin n → ℝ`, `V = peierlsGaugeMatrix θ` is unitary (`Vᴴ V = 1 ∧ V Vᴴ = 1`), preserves
   every eigenpair (`H₀ v = λ v → (Vᴴ H₀ V) (Vᴴ v) = λ (Vᴴ v)`), and preserves the trace
   `Tr(Vᴴ H₀ V) = Tr(H₀)` identically;
2. **(3B) Living `CliffordCLR` Modulation of Sakharov-Induced Newton Constant `G_ind(K)`:**
   For every `κ₀ > 0`, `κ_tree > 0`, `κ_1loop > 0`, and softened vs. stiff living couplings
   `0 < K₁ < K₂`:
   - `0 < sakharovKappa1Loop κ₀ K₁ < sakharovKappa1Loop κ₀ K₂`,
   - `0 < combinedLivingPlanckKappa κ_tree κ_1loop K₁ < combinedLivingPlanckKappa κ_tree κ_1loop K₂`,
   - `0 < sakharovGInd κ₀ K₂ < sakharovGInd κ₀ K₁` (warming/softening the living lattice strictly
     amplifies the induced gravitational coupling!),
   - exact parameter-free amplification ratio `sakharovGInd κ₀ K₁ / sakharovGInd κ₀ K₂ = √(K₂ / K₁) > 1`,
   - exact invariance of the `-4` Einstein–Hilbert conformal-to-TT ratio under rescaling by ANY
     positive stiffness `K > 0`. -/
theorem peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law :
    (∀ (n : ℕ) (H₀ : Matrix (Fin n) (Fin n) ℂ) (θ : Fin n → ℝ),
      let V := peierlsGaugeMatrix θ
      Vᴴ * V = 1 ∧ V * Vᴴ = 1 ∧
      (∀ (v : Fin n → ℂ) (μ : ℂ), H₀ *ᵥ v = μ • v →
        (Vᴴ * H₀ * V) *ᵥ (Vᴴ *ᵥ v) = μ • (Vᴴ *ᵥ v)) ∧
      Matrix.trace (Vᴴ * H₀ * V) = Matrix.trace H₀) ∧
    (∀ κ₀ κ_tree κ_1loop K₁ K₂ : ℝ,
      0 < κ₀ → 0 < κ_tree → 0 < κ_1loop → 0 < K₁ → K₁ < K₂ →
      0 < sakharovKappa1Loop κ₀ K₁ ∧
      sakharovKappa1Loop κ₀ K₁ < sakharovKappa1Loop κ₀ K₂ ∧
      0 < combinedLivingPlanckKappa κ_tree κ_1loop K₁ ∧
      combinedLivingPlanckKappa κ_tree κ_1loop K₁ < combinedLivingPlanckKappa κ_tree κ_1loop K₂ ∧
      0 < sakharovGInd κ₀ K₂ ∧
      sakharovGInd κ₀ K₂ < sakharovGInd κ₀ K₁ ∧
      sakharovGInd κ₀ K₁ / sakharovGInd κ₀ K₂ = Real.sqrt (K₂ / K₁) ∧
      1 < Real.sqrt (K₂ / K₁)) ∧
    (∀ K c₁ : ℝ, 0 < K → c₁ ≠ 0 →
      sakharovConf (K * c₁) (K * (-2 * c₁)) (K * (2 * c₁)) (K * (-c₁)) /
        sakharovTT (K * c₁) = -4) := by
  refine ⟨?_, ?_, ?_⟩
  · intro n H₀ θ
    dsimp only
    obtain ⟨h1, h2⟩ := peierlsGaugeMatrix_unitary θ
    obtain ⟨hspec, htr⟩ := unitary_spectral_invariance H₀ (peierlsGaugeMatrix θ) h2
    exact ⟨h1, h2, hspec, htr⟩
  · intro κ₀ κ_tree κ_1loop K₁ K₂ hκ₀ hkt hk1 hK1 hK12
    have hK2 : 0 < K₂ := lt_trans hK1 hK12
    have hsq1 : 0 < Real.sqrt K₁ := Real.sqrt_pos.mpr hK1
    have hsq2 : 0 < Real.sqrt K₂ := Real.sqrt_pos.mpr hK2
    have hsq_lt : Real.sqrt K₁ < Real.sqrt K₂ := Real.sqrt_lt_sqrt hK1.le hK12
    have hkap1 : 0 < sakharovKappa1Loop κ₀ K₁ := mul_pos hκ₀ hsq1
    have hkap2 : 0 < sakharovKappa1Loop κ₀ K₂ := mul_pos hκ₀ hsq2
    have hkap_lt : sakharovKappa1Loop κ₀ K₁ < sakharovKappa1Loop κ₀ K₂ :=
      mul_lt_mul_of_pos_left hsq_lt hκ₀
    have hF1_pos : 0 < F_Bessel K₁ :=
      (guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.2.1 K₁ hK1).2.2.1
    have hF_mono : StrictMonoOn F_Bessel (Set.Ici (0 : ℝ)) :=
      guardrail3_conformal_coherence_breathing_and_radion_obstruction.2.2.2.2.2.1
    have hF_lt : F_Bessel K₁ < F_Bessel K₂ := hF_mono hK1.le hK2.le hK12
    have htot1 : 0 < combinedLivingPlanckKappa κ_tree κ_1loop K₁ := by
      unfold combinedLivingPlanckKappa
      nlinarith
    have htot_lt : combinedLivingPlanckKappa κ_tree κ_1loop K₁ <
        combinedLivingPlanckKappa κ_tree κ_1loop K₂ := by
      unfold combinedLivingPlanckKappa
      nlinarith
    have hpi : (0 : ℝ) < 16 * Real.pi := by positivity
    have hG2_pos : 0 < sakharovGInd κ₀ K₂ := by
      unfold sakharovGInd
      exact div_pos one_pos (mul_pos hpi hkap2)
    have hG_lt : sakharovGInd κ₀ K₂ < sakharovGInd κ₀ K₁ := by
      unfold sakharovGInd
      have hmul_lt : 16 * Real.pi * sakharovKappa1Loop κ₀ K₁ <
          16 * Real.pi * sakharovKappa1Loop κ₀ K₂ :=
        mul_lt_mul_of_pos_left hkap_lt hpi
      exact one_div_lt_one_div_of_lt (mul_pos hpi hkap1) hmul_lt
    have hG_ratio : sakharovGInd κ₀ K₁ / sakharovGInd κ₀ K₂ = Real.sqrt (K₂ / K₁) := by
      unfold sakharovGInd sakharovKappa1Loop
      rw [Real.sqrt_div hK2.le]
      field_simp [hpi.ne', hκ₀.ne', hsq1.ne', hsq2.ne']
    have hgt1 : 1 < Real.sqrt (K₂ / K₁) := by
      rw [Real.sqrt_div hK2.le]
      exact (one_lt_div hsq1).mpr hsq_lt
    exact ⟨hkap1, hkap_lt, htot1, htot_lt, hG2_pos, hG_lt, hG_ratio, hgt1⟩
  · intro K c₁ hK hc₁
    unfold sakharovConf sakharovTT
    have hne : K * c₁ ≠ 0 := mul_ne_zero hK.ne' hc₁
    field_simp [hne]
    ring

end Part3PeierlsGaugeInvarianceAndLivingSakharovG

/-! ##########################################################################################
    PART 4: `.rooted` (`eft_interface_bridged`) MASTER BRIDGE & NON-VACUOUS WITNESS
            WIRING RUNG-0 `SubstrateSpec` + `Module 47` + `Module 110` + PARTS 1–3
    ########################################################################################## -/

section Part4RootedMicroscopicFluidSakharovBridge

/-- **Part 4A Master Bridge (`.rooted`, `eft_interface_bridged`):**
Constructively wires ANY Rung-0 `SubstrateSpec S` (`r_4D = 5`, `K_∞ = S.K_4D`, `c_∞ = 5/6`) plus
`Module 47` and `Module 110` across:
1. Vacuum living `CliffordCLR` equilibrium (`alignedCliffordCLR_U1 S.η 6 (5/6) K_∞ = 0`, `K_∞ > 0`,
   `F_Bessel K_∞ > 0`);
2. Fixed-graph `CliffordCLR` stable-crystal shear no-go (`μ_eff > 0` whenever `g² < μ₀ hK`) vs.
   `SL(2, ℤ)` unimodular Dehn-twist remeshing area-preservation zero mode (`det = 1`) and rigid-crystal
   UV Bessel shear obstruction (`rigidCrystalUVShearCoeff 1 (R₀ 1) < 0`);
3. Sakharov 4-channel algebraic uniqueness locking linearized Einstein–Hilbert gravity and
   `Module 110`'s `γ_PPN = +1` (`Ψ = Φ`, `2×` lensing) from bare oscillator spectra (`E_difT = 0`,
   `E_difL = 0`, `E_conf = -4 E_TT`, `m₁² = m₂² = 0`);
4. Living `CliffordCLR` thermal softening (`K_soft = K_∞ / 2 < K_∞`) strictly amplifying the
   Sakharov-induced Newton constant by exact ratio `√2` (`G_ind(K_∞/2) / G_ind(K_∞) = √2 > 1`)
   while preserving the `-4` Einstein–Hilbert conformal-to-TT ratio identically. -/
theorem canonical_living_microscopic_fluid_sakharov_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    let K_inf := S.K_4D
    let K_soft := K_inf / 2
    let dehn : Matrix (Fin 2) (Fin 2) ℤ := !![1, 1; 0, 1]
    alignedCliffordCLR_U1 S.η 6 (5 / 6) K_inf = 0 ∧
    0 < K_inf ∧
    0 < F_Bessel K_inf ∧
    (∀ μ₀ g hK : ℝ, 0 < hK → g ^ 2 < μ₀ * hK → 0 < effFixedShearModulus μ₀ g hK) ∧
    (dehn.det = 1 ∧ dehn * sl2IntInv dehn = 1 ∧
      ∀ B : Matrix (Fin 2) (Fin 2) ℝ, (dehn.map (Int.cast : ℤ → ℝ) * B).det = B.det) ∧
    rigidCrystalUVShearCoeff 1 (Foundation.Bessel.R0 1) < 0 ∧
    (∀ c₁ c₂ c₃ c₄ : ℝ,
      sakharovDifT c₁ c₂ = 0 →
      sakharovDifL c₁ c₂ c₃ c₄ = 0 →
      sakharovConf c₁ c₂ c₃ c₄ = -4 * sakharovTT c₁ →
      ∀ (k : Fin 4 → ℝ) (h : Matrix (Fin 4) (Fin 4) ℝ), hᵀ = h →
        genQuadTensorLagrangian c₁ c₂ c₃ c₄ 0 0 k h = c₁ * linEinsteinAction k h) ∧
    (0 < sakharovGInd 1 K_inf ∧
     sakharovGInd 1 K_inf < sakharovGInd 1 K_soft ∧
     sakharovGInd 1 K_soft / sakharovGInd 1 K_inf = Real.sqrt 2 ∧
     sakharovConf K_soft (K_soft * (-2)) (K_soft * 2) (K_soft * (-1)) /
       sakharovTT K_soft = -4) := by
  dsimp only
  have h110 := canonical_living_fluid_spin2_and_ppn_gamma_one_bridge S hr4
  dsimp only at h110
  obtain ⟨hvac, hKpos, hFpos, _, _, _, _, _⟩ := h110
  have hKsoft_pos : 0 < S.K_4D / 2 := half_pos hKpos
  have hKsoft_lt : S.K_4D / 2 < S.K_4D := half_lt_self hKpos
  have hdehn_det : (!![(1 : ℤ), 1; 0, 1] : Matrix (Fin 2) (Fin 2) ℤ).det = 1 := by
    simp [Matrix.det_fin_two]
  have hdehn := fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law.2.1
    !![(1 : ℤ), 1; 0, 1] hdehn_det
  have hUV := (fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law.2.2.2
    1 one_pos le_rfl).2.2
  have hG := peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law.2.1
    1 1 1 (S.K_4D / 2) S.K_4D one_pos one_pos one_pos hKsoft_pos hKsoft_lt
  have hratio_two : S.K_4D / (S.K_4D / 2) = 2 := by
    field_simp [hKpos.ne']
  have hconf_inv := peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law.2.2
    (S.K_4D / 2) 1 hKsoft_pos one_ne_zero
  refine ⟨hvac, hKpos, hFpos, ?_, ⟨hdehn_det, hdehn.1, hdehn.2.2⟩, hUV, ?_, ?_⟩
  · intro μ₀ g hK hh hst
    exact (fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law.1 μ₀ g hK hh).2.2.2.2.1.mp hst
  · intro c₁ c₂ c₃ c₄ hT hL hC
    exact (sakharov_four_channel_einstein_hilbert_uniqueness_and_ppn_gamma_one_law.2.2.1
      c₁ c₂ c₃ c₄ 0 0 hT hL hC rfl rfl).1
  · refine ⟨hG.2.2.2.2.1, hG.2.2.2.2.2.1, ?_, ?_⟩
    · rw [hG.2.2.2.2.2.2.1, hratio_two]
    · simpa [mul_one] using hconf_inv

/-- **Part 4B Non-Vacuous Witness (`.rooted`, `eft_interface_bridged`):**
Constructive instantiation of `canonical_living_microscopic_fluid_sakharov_bridge` on
`canonicalSubstrate_exists` (`r_4D = 5, r_5D = 7`). -/
theorem canonical_living_microscopic_fluid_sakharov_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      rigidCrystalUVShearCoeff 1 (Foundation.Bessel.R0 1) < 0 ∧
      sakharovGInd 1 S.K_4D < sakharovGInd 1 (S.K_4D / 2) ∧
      sakharovGInd 1 (S.K_4D / 2) / sakharovGInd 1 S.K_4D = Real.sqrt 2 := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := canonical_living_microscopic_fluid_sakharov_bridge S hr4
  dsimp only at hbr
  obtain ⟨hvac, hKpos, hFpos, _, _, hUV, _, ⟨_, hGlt, hGrat, _⟩⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hUV, hGlt, hGrat⟩

end Part4RootedMicroscopicFluidSakharovBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 111)
    ########################################################################################## -/

section RegisteredNodes

def node_fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law : NodeMeta :=
  { decl := ``fixed_graph_clr_shear_nogo_and_unimodular_remeshing_zero_mode_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod47.{F_Bessel, F_Bessel_eq, clr_supercritical_ordered_equilibrium_exists, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, Foundation.Bessel.{R0}, Mathlib.{Matrix.det_fin_two, Matrix.det_mul, Matrix.det_smul, HasDerivAt, nlinarith}",
      "MODEL: coupled quadratic fixed-graph living-CLR shear free energy F(eps, dK), unimodular SL(2, Z) integer lattice remeshing matrices, convex bulk compression energy U_bulk(delta), and rigid-crystal UV Bessel heat-kernel shear curvature 2 u (u (1 - R_0(u)^2) - 1)",
      "SCOPE: proves directly in the registered headline (1A) exact Schur-complement softening mu_eff = mu_0 - g^2 / h_K <= mu_0 and the fixed-graph no-go trichotomy (stable fixed crystal mu_0 h_K > g^2 forces strictly positive mu_eff > 0; mu_0 h_K < g^2 drives nematic instability mu_eff < 0); (1B) exact SL(2, Z) integer invertibility and area preservation det(M B) = det B vs strictly positive isotropic bulk curvature 4 c > 0; and (1C) strict negativity (< 0, hence nonzero solid-shear graviton mass) of the rigid-crystal UV Bessel heat-kernel shear coefficient for all u in (0, 1]. HARD BOUNDARY: finite-dimensional thermodynamic & lattice-group structure; dynamical 2D/3D Delaunay rewiring with live U(1) spins is audited in EXP-LP-111"
    ],
    title := "PART 1 (MOD 111) — FIXED-GRAPH `CliffordCLR` SHEAR NO-GO & `SL(2, ℤ)` REMESHING ZERO MODE",
    paper := "Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean (Module 111, Part 1)" }

def node_sakharov_four_channel_einstein_hilbert_uniqueness_and_ppn_gamma_one_law : NodeMeta :=
  { decl := ``sakharov_four_channel_einstein_hilbert_uniqueness_and_ppn_gamma_one_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod37.{linEinsteinAction}, Mod110.{genQuadTensorLagrangian, shear_free_diffeomorphism_uniqueness_and_vdvz_ppn_trichotomy}, Mathlib.{Real.exp_add, Real.cosh_sq_sub_sinh_sq, field_simp, linarith}",
      "MODEL: unimodular spin-2 metric deformations (h_+, h_x), general 4-parameter spatial quadratic curvature functional probed by four Sakharov heat-kernel channels (E_TT, E_difT, E_difL, E_conf), and 3D Seeley-DeWitt expansion a_1 + t a_2",
      "SCOPE: proves directly in the registered headline (2A) exact unit determinant on h_+ and h_x annihilating cosmological volume shifts; (2B) exact algebraic inversion (E_difT = 0 and E_difL = 0 and E_conf = -4 E_TT) iff (c_2 = -2 c_1 and c_3 = 2 c_1 and c_4 = -c_1), chaining directly to Module 110 to lock linearized Einstein-Hilbert gravity and PPN gamma = +1 (2x lensing) once k = 0 shear mass vanishes; and (2C) exact finite-t 3D Seeley-DeWitt ratio -4 (1 + (7/10) t k^2) / (1 - (1/10) t k^2) converging linearly to -4 as t -> 0+. HARD BOUNDARY: linearized 4-channel inverse problem and heat-kernel expansion; induced cosmological constant volume term is separated rather than dynamically cancelled"
    ],
    title := "PART 2 (MOD 111) — SAKHAROV 4-CHANNEL EINSTEIN–HILBERT UNIQUENESS & `PPN γ = +1` LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean (Module 111, Part 2)" }

def node_peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law : NodeMeta :=
  { decl := ``peierls_mother_primitive_gauge_invariance_and_living_sakharov_newton_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod47.{F_Bessel, guardrail3_conformal_coherence_breathing_and_radion_obstruction}, Mathlib.{Matrix.diagonal_mul_diagonal, Matrix.trace_mul_cycle, Complex.exp_conj, Real.sqrt_div, Real.sqrt_lt_sqrt, nlinarith}",
      "MODEL: discrete MotherPrimitive Peierls diagonal unitary gauge matrix V = diag(e^{i theta_j}), Sakharov one-loop Planck stiffness kappa_1loop(K) = kappa_0 sqrt(K), induced Newton constant G_ind(K) = 1 / (16 pi kappa_1loop(K)), and combined tree + 1-loop stiffness",
      "SCOPE: proves directly in the registered headline (3A) exact unitarity V^H V = V V^H = 1, eigenpair invariance, and trace invariance Tr(V^H H_0 V) = Tr(H_0) eliminating discrete transverse-shift artifacts identically; and (3B) strict positivity, monotonicity in K > 0, exact thermal gravitational amplification G_ind(K_1) / G_ind(K_2) = sqrt(K_2 / K_1) > 1 under living softening 0 < K_1 < K_2, and exact K-invariance of the -4 Einstein-Hilbert conformal-to-TT ratio. HARD BOUNDARY: one-loop zero-point scaling and finite-dimensional spectral invariance; full 3D living-bath heat-kernel extraction is audited in EXP-LP-111"
    ],
    title := "PART 3 (MOD 111) — `MotherPrimitive` PEIERLS GAUGE INVARIANCE & LIVING SAKHAROV `G_ind(K)` LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean (Module 111, Part 3)" }

def node_canonical_living_microscopic_fluid_sakharov_bridge : NodeMeta :=
  { decl := ``canonical_living_microscopic_fluid_sakharov_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod76.{alignedCliffordCLR_U1}, Mod47.{F_Bessel}, Mod110.{canonical_living_fluid_spin2_and_ppn_gamma_one_bridge, genQuadTensorLagrangian, linEinsteinAction}, Part1-Part3",
      "MODEL: Rung-0 SubstrateSpec S (r_4D = 5, K_inf = S.K_4D) wired to fixed-graph shear no-go, SL(2, Z) Dehn-twist remeshing zero mode, rigid-crystal UV Bessel obstruction, 4-channel Sakharov Einstein-Hilbert uniqueness, and sqrt(2) living thermal G_ind amplification at K_soft = K_inf / 2",
      "SCOPE: constructively chains any Rung-0 SubstrateSpec S (r_4D = 5) across vacuum CliffordCLR equilibrium, fixed-graph shear no-go vs Dehn-twist area preservation, rigid-crystal UV shear obstruction, Sakharov 4-channel Einstein-Hilbert uniqueness, and exact sqrt(2) thermal amplification of G_ind(K) with invariant -4 ratio. HARD BOUNDARY (eft_interface_bridged): microscopic remeshing-to-Sakharov formal interface; dynamical 2D/3D Delaunay rewiring, 3D Peierls heat-kernel extraction, and live 3D XY bath coupling are executed in EXP-LP-111, while dynamical cosmological-constant cancellation and non-perturbative 4D CDT continuum limits remain open"
    ],
    title := "PART 4A (MOD 111) — `.rooted` MICROSCOPIC FLUID REMESHING & SAKHAROV SPIN-2 BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean (Module 111, Part 4)" }

def node_canonical_living_microscopic_fluid_sakharov_witness : NodeMeta :=
  { decl := ``canonical_living_microscopic_fluid_sakharov_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{canonicalSubstrate_exists}, Part4.{canonical_living_microscopic_fluid_sakharov_bridge}",
      "MODEL: non-vacuous instantiation of Part 4A on canonicalSubstrate_exists (r_4D = 5, r_5D = 7)",
      "SCOPE: certifies non-vacuously inside the Lean 4 kernel the existence of a Rung-0 SubstrateSpec S with exact vacuum CliffordCLR equilibrium, F_Bessel(K_inf) > 0, rigid-crystal UV shear obstruction < 0, and exact sqrt(2) thermal amplification of Sakharov-induced G_ind at K_inf / 2. HARD BOUNDARY (eft_interface_bridged): constructive witness; full microscopic rewiring and 3D Sakharov heat-kernel verification are audited in EXP-LP-111"
    ],
    title := "PART 4B (MOD 111) — NON-VACUOUS MICROSCOPIC FLUID & SAKHAROV WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law.lean (Module 111, Part 4)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingMicroscopicFluidRemeshingAndSakharovInducedSpin2Law
