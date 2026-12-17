import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.SpecificLimits.Basic
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
import Foundation.Rung2_Matter_3D.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry

/-!
# Module 104 — Hypercolor–Color Strong-Coupling RG Monotonicity & Casimir Sign Inversion,
# Exact Discrete Tangent-Relaxation Endpoint Identity, Curvature-Excess Cliff Amplification,
# and Kernel-Certified Physical-Alignment Living-Slab Witness

Establishes the formal mathematical backbone of Rung 2.9 (`EXP-LP-104A/B`) on a living,
self-adjusting 5D `CliffordCLR` coupled-oscillator lattice (`dK/dt ≠ 0`):

1. **Part 1 (`hypercolor_color_rg_monotonicity_and_casimir_sign_inversion_law`, `.mathematics`):**
   - Exact 1-loop rationalized (`τ = t / (2π)`) color inverse coupling at `M_Z` when hypercolor
     confines at `τ_hc = (A_h - A_h^*) / B_h > τ_break`:
     `A_3(M_Z) = A_4 - (B_3 / B_h) (A_h - A_h^*) - (B_4 - B_3) τ_break - B_3 τ_low`,
     with strict monotonicity in `A_h`, `τ_break`, and `τ_low` whenever `0 < B_3 < B_4, 0 < B_h`
     (and strict reciprocal monotonicity for `α_s = 1 / A_3` when positive);
   - Exact rational group-theory & 1-loop beta/Witten-parity accounting across symplectic
     hypercolor groups `Sp(d_h)` (`d_h ∈ {4, 6, 8}`, `C_A = (d_h+2)/2`, `C_F = (d_h+1)/4`,
     `b_h = -(11 C_A - 4)/3`, `χ_R` weak betas `b_L = (d_h - 10)/3`, `b_R = (d_h - 8)/3`,
     highlighting that `Sp(8)` hits `b_R = 0` and loses strict 1-loop `SU(2)_R` AF) alongside
     the minimal `SU(5)_h` Witten-parity obstruction (`5_h ⊕ 5̄_h` gives `17` odd Weyl doublets);
   - Exact universal same-profile heavy KK Casimir formula
     `T_G = (C_A / 4) T_4 + (8 C_F / 15 - C_A / 4) U` (`U = T_{4,tad}`):
     - `Sp(4)`: `T_{Sp4} = (3/4) T_4 - (1/12) U` and `A_{Sp4} - A_4 > 4π((5/8) κ₁ + k_BF) > 0`
       for `T_4, U < 0`, proving strict wrong-sign worsening `A_3(M_Z; A_{Sp4}) < A_3(M_Z; A_4)`;
     - `Sp(6)`: `T_{Sp6} = T_4 - (1/15) U` and `A_{Sp6} - A_4 > 4π((1/8) κ₁) > 0` for `U < 0`;
     - `Sp(8)`: `T_{Sp8} = (5/4) T_4 - (1/20) U` and exact sign-inversion biconditional
       `A_{Sp8} - A_4 < 0 ↔ (1/4) T_4 - (1/20) U < 4π((3/8) κ₁ + k_BF)`.

2. **Part 2 (`discrete_tangent_relaxation_and_endpoint_compliance_bias_law`, `.mathematics`):**
   - Exact `m`-substep state-dependent mobility tangent-linear evolution `tangentSubstepIter`
     with substep contraction product `ρ = ∏_{j=0}^{m-1} (1 - δ f R_j)`:
     proves `K_m - K_eq = ρ (K_0 - K_eq)` and exact finite-epoch endpoint identity
     `K_post = K_eq(c) - (ρ / (1 - ρ)) (K_post - K_pre)` (for `ρ ≠ 1`), plus the exact
     `W`-epoch window-averaging telescoping identity controlled by `K_W - K_0`;
   - Exact conditional sampled-input geometric relaxation corollary: for `M(θ) = θ / (D + p θ)`
     with `0 < p < f, D = f - p`, proves `M'(θ) = D / (D + p θ)² > 0`, strict finite-horizon
     ordering `0 < M(1 - r_-^n) < M(1 - r_+^n) < 1/f` for `0 < r_+ < r_- < 1, n ≥ 1`,
     `Tendsto` limit `1/f` as `n → ∞`, AND an explicit heterogeneous-`(p, D)` counterexample
     (`10/11 > 5/8`) proving the ordering is NOT unconditional when `(p, D)` also vary.

3. **Part 3 (`curvature_excess_coefficient_and_cliff_amplification_law`, `.mathematics`):**
   - Proves that Module 103's living-minus-linear second-order bond slope difference is exact and
     completely `q`-independent:
     `twoCurvBondSlope f p b q - twoCurvBondSlope f p 0 q = -b p² / (2 (f - p)³) < 0`,
     defining the quadratic curvature-excess magnitude `curvatureExcessAmp f p b = b p² / (f - p)³ > 0`
     (`D_K - D_T = curvatureExcessAmp f p b · h² + o(h²)`), with strict monotonicity in `b`, `p`,
     and cubic cliff divergence `(f - p)⁻³`, plus exact specialization `-b / f` at `p = f / 2`.

4. **Part 4 (`canonical_living_wall_relaxation_and_curvature_excess_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Reuses Module 103's irreducible `LivingComplianceTwoCurvatureBridgePackage S P` over
     Module 79's `TwoStageLivingUnquenchedSlabPackage S` (ZERO new fields, ZERO piggybacks),
     wiring Rung 0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`) and `P.h_eq_WallU1Unq` to:
     (1) living wall/bulk/vertical ordering, exact wall alignment `cW`, and `0 < fW, 0 < bW`;
     (2) exact `m`-substep discrete tangent-relaxation endpoint identity at `(P.KWallU1Unq, cW, fW)`;
     (3) exact confounder-free compliance hierarchy AND `q`-independent curvature-excess cliff
         amplification for every conditional local plaquette jet `0 < p < fW, q : ℝ`.

5. **Part 5 (`canonical_physical_alignment_witness_and_wall_curvature_excess`, `.rooted`, `eft_interface_bridged`):**
   - Constructive kernel-certified physical-alignment witness on Module 79's canonical unquenched
     5D living slab (`r_4D = 5, r_5D = 7, P4Unq = 75/100, P5Unq = 95/100, cW = 199/260`) with
     `(K_*/2, 3K_*/2, 7K_*/4)`: proves **inside Lean 4** via Module 72's Amos sandwich
     (`K_*² < 86009/67600`, `(7K_*/4)² < 4214441/1081600 < 4 < K_{c=1,r=6}²`) that ALL FOUR
     equilibrium alignments lie strictly inside `(0, 1)`, together with the strict compliance
     hierarchy and exact wall curvature-excess identity `-bW / fW < 0` at `p = fW / 2`.
-/

namespace Foundation.Rung2.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess

open scoped BigOperators Topology
open Filter Finset
open Foundation.Meta
open Foundation.Rung0.CliffordMotherPrimitive (R_U1)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1 alignedCliffordCLR_U1_existsUnique_iff alignedCliffordCLR_U1_amos_sandwich)
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
  (cHorizWall)
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
  (TwoStageLivingUnquenchedSlabPackage canonical_two_stage_living_unquenched_slab_instantiation)
open Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
  (eqAlignmentU1 R_U1_pos_of_pos hasDerivAt_eqAlignmentU1 invResponseU1Deriv
   hasDerivAt_invResponseU1_and_bounds)
open Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
  (shift4DLatticeMSbar directBondCompliance twoCurvBondSlope
   LivingComplianceTwoCurvatureBridgePackage substrateWallSlope substrateWallCurvature
   canonical_living_direct_ps_compliance_two_curvature_bridge)

noncomputable section

/-! ##########################################################################################
    PART 1 — HYPERCOLOR–COLOR 1-LOOP RG MONOTONICITY, SYMPLECTIC BETA/ANOMALY ACCOUNTING
    & CONDITIONAL CASIMIR SIGN INVERSION (`root := .mathematics`)
    ########################################################################################## -/

section Part1HypercolorRunningAndCasimirInversion

/-- Rationalized 1-loop hypercolor confinement running length `τ_hc = t_hc / (2π) = (A_h - A_h^*) / B_h`
    for positive asymptotic-freedom magnitude `B_h = -b_h > 0`. -/
def psTauHC (Ah AhStar Bh : ℝ) : ℝ :=
  (Ah - AhStar) / Bh

/-- Exact 1-loop color inverse coupling `A_3(M_Z)` in Direct Pati–Salam with hypercolor confinement
    below Pati–Salam breaking (`τ_hc > τ_break`), rationalized via `τ = t / (2π)`:
    `A_3(M_Z) = A_4 - (B_3 / B_h) (A_h - A_h^*) - (B_4 - B_3) τ_break - B_3 τ_low`. -/
def psColorInvAlphaAtMZ (A4 Ah AhStar B4 B3 Bh tauBreak tauLow : ℝ) : ℝ :=
  A4 - (B3 / Bh) * (Ah - AhStar) - (B4 - B3) * tauBreak - B3 * tauLow

/-- Exact 1-loop running equivalence and strict monotonicity of `A_3(M_Z)` (and `α_s = 1 / A_3`)
    in `A_h`, `τ_break`, and `τ_low` whenever `0 < B_3 < B_4` and `0 < B_h`. -/
theorem psColorInvAlphaAtMZ_identity_and_monotonicity
    (A4 Ah AhStar B4 B3 Bh tauBreak tauLow : ℝ)
    (hB3 : 0 < B3) (hB4 : B3 < B4) (hBh : 0 < Bh) :
    (A4 - B4 * tauBreak - B3 * (psTauHC Ah AhStar Bh - tauBreak) - B3 * tauLow =
      psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tauLow) ∧
    (∀ Ah1 Ah2 : ℝ, Ah1 < Ah2 →
      psColorInvAlphaAtMZ A4 Ah2 AhStar B4 B3 Bh tauBreak tauLow <
        psColorInvAlphaAtMZ A4 Ah1 AhStar B4 B3 Bh tauBreak tauLow) ∧
    (∀ Ah1 Ah2 : ℝ, Ah1 < Ah2 →
      0 < psColorInvAlphaAtMZ A4 Ah2 AhStar B4 B3 Bh tauBreak tauLow →
      1 / psColorInvAlphaAtMZ A4 Ah1 AhStar B4 B3 Bh tauBreak tauLow <
        1 / psColorInvAlphaAtMZ A4 Ah2 AhStar B4 B3 Bh tauBreak tauLow) ∧
    (∀ tb1 tb2 : ℝ, tb1 < tb2 →
      psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tb2 tauLow <
        psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tb1 tauLow) ∧
    (∀ tl1 tl2 : ℝ, tl1 < tl2 →
      psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tl2 <
        psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tl1) := by
  have hBh_ne : Bh ≠ 0 := hBh.ne'
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · unfold psTauHC psColorInvAlphaAtMZ
    field_simp [hBh_ne]
    ring
  · intro Ah1 Ah2 hlt
    unfold psColorInvAlphaAtMZ
    have hcoeff : 0 < B3 / Bh := div_pos hB3 hBh
    nlinarith
  · intro Ah1 Ah2 hlt hpos2
    have hdec : psColorInvAlphaAtMZ A4 Ah2 AhStar B4 B3 Bh tauBreak tauLow <
        psColorInvAlphaAtMZ A4 Ah1 AhStar B4 B3 Bh tauBreak tauLow := by
      unfold psColorInvAlphaAtMZ
      have hcoeff : 0 < B3 / Bh := div_pos hB3 hBh
      nlinarith
    exact one_div_lt_one_div_of_lt hpos2 hdec
  · intro tb1 tb2 hlt
    unfold psColorInvAlphaAtMZ
    nlinarith
  · intro tl1 tl2 hlt
    unfold psColorInvAlphaAtMZ
    nlinarith

/-- Exact symplectic group Casimirs `C_A(Sp(d_h)) = (d_h + 2) / 2`, `C_F(Sp(d_h)) = (d_h + 1) / 4`
    (with `T_F = 1/2`), 1-loop hypercolor beta `b_h = -(11 C_A - 4) / 3` (4 Weyl fundamentals),
    and Direct Pati–Salam `χ_R` 1-loop weak betas `b_L = (d_h - 10) / 3`, `b_R = (d_h - 8) / 3`. -/
def spCA (dh : ℚ) : ℚ := (dh + 2) / 2
def spCF (dh : ℚ) : ℚ := (dh + 1) / 4
def spBetaH (dh : ℚ) : ℚ := -(11 * spCA dh - 4) / 3
def spWeakBetaLChiR (dh : ℚ) : ℚ := -(22 : ℚ) / 3 + 4 + dh / 3
def spWeakBetaRChiR (dh : ℚ) : ℚ := -(22 : ℚ) / 3 + 4 + dh / 3 + 2 / 3

/-- Exact symplectic `Sp(4), Sp(6), Sp(8)` beta/Casimir/Witten-parity accounting plus the
    minimal `SU(5)_h` (`5_h ⊕ 5̄_h`, 17 odd weak doublets) Witten-parity obstruction. -/
theorem symplectic_hypercolor_betas_and_su5h_witten_obstruction :
    (spCA 4 = 3 ∧ spCF 4 = 5 / 4 ∧ spBetaH 4 = -(29 : ℚ) / 3 ∧
     spWeakBetaLChiR 4 = -2 ∧ spWeakBetaRChiR 4 = -(4 : ℚ) / 3) ∧
    (spCA 6 = 4 ∧ spCF 6 = 7 / 4 ∧ spBetaH 6 = -(40 : ℚ) / 3 ∧
     spWeakBetaLChiR 6 = -(4 : ℚ) / 3 ∧ spWeakBetaRChiR 6 = -(2 : ℚ) / 3) ∧
    (spCA 8 = 5 ∧ spCF 8 = 9 / 4 ∧ spBetaH 8 = -17 ∧
     spWeakBetaLChiR 8 = -(2 : ℚ) / 3 ∧ spWeakBetaRChiR 8 = 0) ∧
    (Even (12 + 4 : ℕ) ∧ Even (12 + 6 : ℕ) ∧ Even (12 + 8 : ℕ) ∧ ¬ Even (12 + 5 : ℕ)) := by
  unfold spBetaH spCA spCF spWeakBetaLChiR spWeakBetaRChiR
  refine ⟨by norm_num, by norm_num, by norm_num, ⟨⟨8, by norm_num⟩, ⟨9, by norm_num⟩, ⟨10, by norm_num⟩, ?_⟩⟩
  intro ⟨k, hk⟩
  omega

/-- Exact universal same-profile heavy KK Casimir decomposition and conditional sign-inversion law
    comparing `Sp(4)`, `Sp(6)`, and `Sp(8)` against `SU(4)` (`C_A = 4, C_F = 15/8`):
    (1) `T_G = (C_A / 4) T_4 + (8 C_F / 15 - C_A / 4) U` for `T_G = C_A D_det + C_F D_tad`,
        `T_4 = 4 D_det + (15/8) D_tad`, `U = (15/8) D_tad`;
    (2) `Sp(4)`: `T_{Sp4} = (3/4) T_4 - (1/12) U`, `s_{Sp4} - s_4 = 4π((5/8) κ₁ + k_BF) > 0`,
        and for `T_4 < 0, U < 0`, `A_{Sp4} - A_4 > s_{Sp4} - s_4 > 0`;
    (3) `Sp(6)`: `T_{Sp6} = T_4 - (1/15) U`, `s_{Sp6} - s_4 = 4π((1/8) κ₁) > 0`,
        and for `U < 0`, `A_{Sp6} - A_4 > s_{Sp6} - s_4 > 0`;
    (4) `Sp(8)`: `T_{Sp8} = (5/4) T_4 - (1/20) U`, `s_{Sp8} - s_4 = -4π((3/8) κ₁ + k_BF) < 0`,
        and `(A_bare + s_{Sp8} + T_{Sp8}) - (A_bare + s_4 + T_4) < 0 ↔ (1/4) T_4 - (1/20) U < 4π((3/8) κ₁ + k_BF)`. -/
theorem hypercolor_same_profile_casimir_and_sign_inversion
    (kappa1 kBF A_bare D_det D_tad : ℝ)
    (hκ : 0 < kappa1) (hk : 0 < kBF) :
    let s4 := shift4DLatticeMSbar kappa1 kBF (15 / 8) 4
    let sSp4 := shift4DLatticeMSbar kappa1 kBF (5 / 4) 3
    let sSp6 := shift4DLatticeMSbar kappa1 kBF (7 / 4) 4
    let sSp8 := shift4DLatticeMSbar kappa1 kBF (9 / 4) 5
    let T4 := 4 * D_det + (15 / 8) * D_tad
    let U := (15 / 8) * D_tad
    let TSp4 := 3 * D_det + (5 / 4) * D_tad
    let TSp6 := 4 * D_det + (7 / 4) * D_tad
    let TSp8 := 5 * D_det + (9 / 4) * D_tad
    (∀ CA CF : ℝ, CA * D_det + CF * D_tad = (CA / 4) * T4 + (8 * CF / 15 - CA / 4) * U) ∧
    (TSp4 = (3 / 4) * T4 - (1 / 12) * U ∧
     sSp4 - s4 = 4 * Real.pi * ((5 / 8) * kappa1 + kBF) ∧
     0 < sSp4 - s4 ∧
     (T4 < 0 → U < 0 → sSp4 - s4 < (A_bare + sSp4 + TSp4) - (A_bare + s4 + T4))) ∧
    (TSp6 = T4 - (1 / 15) * U ∧
     sSp6 - s4 = 4 * Real.pi * ((1 / 8) * kappa1) ∧
     0 < sSp6 - s4 ∧
     (U < 0 → sSp6 - s4 < (A_bare + sSp6 + TSp6) - (A_bare + s4 + T4))) ∧
    (TSp8 = (5 / 4) * T4 - (1 / 20) * U ∧
     sSp8 - s4 = -(4 * Real.pi * ((3 / 8) * kappa1 + kBF)) ∧
     sSp8 - s4 < 0 ∧
     ((A_bare + sSp8 + TSp8) - (A_bare + s4 + T4) < 0 ↔
       (1 / 4) * T4 - (1 / 20) * U < 4 * Real.pi * ((3 / 8) * kappa1 + kBF))) := by
  intro s4 sSp4 sSp6 sSp8 T4 U TSp4 TSp6 TSp8
  have hpi : 0 < Real.pi := Real.pi_pos
  have hs4_diff : sSp4 - s4 = 4 * Real.pi * ((5 / 8) * kappa1 + kBF) := by
    dsimp [sSp4, s4]; unfold shift4DLatticeMSbar; ring
  have hs6_diff : sSp6 - s4 = 4 * Real.pi * ((1 / 8) * kappa1) := by
    dsimp [sSp6, s4]; unfold shift4DLatticeMSbar; ring
  have hs8_diff : sSp8 - s4 = -(4 * Real.pi * ((3 / 8) * kappa1 + kBF)) := by
    dsimp [sSp8, s4]; unfold shift4DLatticeMSbar; ring
  have hT4_eq : TSp4 = (3 / 4) * T4 - (1 / 12) * U := by dsimp [TSp4, T4, U]; ring
  have hT6_eq : TSp6 = T4 - (1 / 15) * U := by dsimp [TSp6, T4, U]; ring
  have hT8_eq : TSp8 = (5 / 4) * T4 - (1 / 20) * U := by dsimp [TSp8, T4, U]; ring
  refine ⟨?_, ⟨hT4_eq, hs4_diff, by rw [hs4_diff]; positivity, ?_⟩,
    ⟨hT6_eq, hs6_diff, by rw [hs6_diff]; positivity, ?_⟩,
    ⟨hT8_eq, hs8_diff, by rw [hs8_diff]; exact neg_lt_zero.mpr (by positivity), ?_⟩⟩
  · intro CA CF; dsimp [T4, U]; ring
  · intro hT4 hU; linarith
  · intro hU; linarith
  · constructor <;> intro h <;> linarith

/-- **Part 1 Headline Theorem (`.mathematics`):**
Direct Pati–Salam hypercolor–color 1-loop RG monotonicity, symplectic `Sp(4), Sp(6), Sp(8)`
beta/anomaly accounting (including `Sp(8)` `b_R = 0` and minimal `SU(5)_h` Witten-parity obstruction),
conditional same-profile Casimir sign-inversion identities, and strict wrong-sign `Sp(4)` worsening
of `A_3(M_Z)` at equal bare coupling when `T_4, U < 0`. -/
theorem hypercolor_color_rg_monotonicity_and_casimir_sign_inversion_law :
    (∀ A4 Ah AhStar B4 B3 Bh tauBreak tauLow : ℝ, 0 < B3 → B3 < B4 → 0 < Bh →
      A4 - B4 * tauBreak - B3 * (psTauHC Ah AhStar Bh - tauBreak) - B3 * tauLow =
        psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tauLow ∧
      (∀ Ah1 Ah2 : ℝ, Ah1 < Ah2 →
        psColorInvAlphaAtMZ A4 Ah2 AhStar B4 B3 Bh tauBreak tauLow <
          psColorInvAlphaAtMZ A4 Ah1 AhStar B4 B3 Bh tauBreak tauLow) ∧
      (∀ tb1 tb2 : ℝ, tb1 < tb2 →
        psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tb2 tauLow <
          psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tb1 tauLow) ∧
      (∀ tl1 tl2 : ℝ, tl1 < tl2 →
        psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tl2 <
          psColorInvAlphaAtMZ A4 Ah AhStar B4 B3 Bh tauBreak tl1)) ∧
    ((spBetaH 4 = -(29 : ℚ) / 3 ∧ spBetaH 6 = -(40 : ℚ) / 3 ∧ spBetaH 8 = -17 ∧
      spWeakBetaRChiR 8 = 0) ∧
     (Even (12 + 4 : ℕ) ∧ Even (12 + 6 : ℕ) ∧ Even (12 + 8 : ℕ) ∧ ¬ Even (12 + 5 : ℕ))) ∧
    (∀ kappa1 kBF A_bare D_det D_tad AhStar B4 B3 Bh tauBreak tauLow : ℝ,
      0 < kappa1 → 0 < kBF → 0 < B3 → B3 < B4 → 0 < Bh →
      let s4 := shift4DLatticeMSbar kappa1 kBF (15 / 8) 4
      let sSp4 := shift4DLatticeMSbar kappa1 kBF (5 / 4) 3
      let sSp6 := shift4DLatticeMSbar kappa1 kBF (7 / 4) 4
      let sSp8 := shift4DLatticeMSbar kappa1 kBF (9 / 4) 5
      let T4 := 4 * D_det + (15 / 8) * D_tad
      let U := (15 / 8) * D_tad
      let TSp4 := 3 * D_det + (5 / 4) * D_tad
      let TSp6 := 4 * D_det + (7 / 4) * D_tad
      let TSp8 := 5 * D_det + (9 / 4) * D_tad
      (sSp8 < s4 ∧ s4 < sSp6 ∧ sSp6 < sSp4) ∧
      TSp4 = (3 / 4) * T4 - (1 / 12) * U ∧
      TSp6 = T4 - (1 / 15) * U ∧
      TSp8 = (5 / 4) * T4 - (1 / 20) * U ∧
      (T4 < 0 → U < 0 →
        sSp4 - s4 < (A_bare + sSp4 + TSp4) - (A_bare + s4 + T4) ∧
        psColorInvAlphaAtMZ (A_bare + s4 + T4) (A_bare + sSp4 + TSp4) AhStar B4 B3 Bh tauBreak tauLow <
          psColorInvAlphaAtMZ (A_bare + s4 + T4) (A_bare + s4 + T4) AhStar B4 B3 Bh tauBreak tauLow) ∧
      ((A_bare + sSp8 + TSp8) - (A_bare + s4 + T4) < 0 ↔
        (1 / 4) * T4 - (1 / 20) * U < 4 * Real.pi * ((3 / 8) * kappa1 + kBF))) := by
  have hsp := symplectic_hypercolor_betas_and_su5h_witten_obstruction
  refine ⟨?_, ⟨⟨hsp.1.2.2.1, hsp.2.1.2.2.1, hsp.2.2.1.2.2.1, hsp.2.2.1.2.2.2.2⟩, hsp.2.2.2⟩, ?_⟩
  · intro A4 Ah AhStar B4 B3 Bh tauBreak tauLow hB3 hB4 hBh
    have h := psColorInvAlphaAtMZ_identity_and_monotonicity A4 Ah AhStar B4 B3 Bh tauBreak tauLow hB3 hB4 hBh
    exact ⟨h.1, h.2.1, h.2.2.2.1, h.2.2.2.2⟩
  · intro kappa1 kBF A_bare D_det D_tad AhStar B4 B3 Bh tauBreak tauLow hκ hk hB3 hB4 hBh
      s4 sSp4 sSp6 sSp8 T4 U TSp4 TSp6 TSp8
    have hc := hypercolor_same_profile_casimir_and_sign_inversion kappa1 kBF A_bare D_det D_tad hκ hk
    dsimp only at hc
    have hord : sSp8 < s4 ∧ s4 < sSp6 ∧ sSp6 < sSp4 := by
      have h1 : sSp8 < s4 := by linarith [hc.2.2.2.2.2.1]
      have h2 : s4 < sSp6 := by linarith [hc.2.2.1.2.2.1]
      have h3 : sSp6 < sSp4 := by
        have hpi : 0 < Real.pi := Real.pi_pos
        have hdiff : sSp4 - sSp6 = 4 * Real.pi * ((1 / 2) * kappa1 + kBF) := by
          linarith [hc.2.1.2.1, hc.2.2.1.2.1]
        have hpos : 0 < 4 * Real.pi * ((1 / 2) * kappa1 + kBF) := by positivity
        linarith
      exact ⟨h1, h2, h3⟩
    refine ⟨hord, hc.2.1.1, hc.2.2.1.1, hc.2.2.2.1, ?_, hc.2.2.2.2.2.2⟩
    intro hT4 hU
    have hgap : sSp4 - s4 < (A_bare + sSp4 + TSp4) - (A_bare + s4 + T4) := hc.2.1.2.2.2 hT4 hU
    have hpos_gap : 0 < sSp4 - s4 := hc.2.1.2.2.1
    have hAh_gt : A_bare + s4 + T4 < A_bare + sSp4 + TSp4 := by linarith
    have hmono := (psColorInvAlphaAtMZ_identity_and_monotonicity (A_bare + s4 + T4) (A_bare + s4 + T4)
      AhStar B4 B3 Bh tauBreak tauLow hB3 hB4 hBh).2.1 _ _ hAh_gt
    exact ⟨hgap, hmono⟩

end Part1HypercolorRunningAndCasimirInversion

/-! ##########################################################################################
    PART 2 — EXACT DISCRETE TANGENT-LINEAR RELAXATION, FINITE-WINDOW ENDPOINT IDENTITY
    & CONDITIONAL GEOMETRIC COMPLIANCE COROLLARY (`root := .mathematics`)
    ########################################################################################## -/

section Part2DiscreteRelaxationAndEndpointIdentity

/-- Exact `m`-substep state-dependent mobility tangent-linear update holding `c` (hence `K_eq`)
    fixed across substeps: `K_{j+1} = K_j + δ R_j f (K_eq - K_j)`. -/
def tangentSubstepIter (δ f K_eq : ℝ) (R : ℕ → ℝ) (K0 : ℝ) : ℕ → ℝ
  | 0 => K0
  | j + 1 =>
      let Kj := tangentSubstepIter δ f K_eq R K0 j
      Kj + δ * R j * (f * (K_eq - Kj))

/-- Exact substep contraction product `ρ_m = ∏_{j=0}^{m-1} (1 - δ f R_j)`. -/
def tangentRhoProd (δ f : ℝ) (R : ℕ → ℝ) : ℕ → ℝ
  | 0 => 1
  | j + 1 => (1 - δ * f * R j) * tangentRhoProd δ f R j

/-- Exact induction proving `K_m - K_eq = ρ_m (K_0 - K_eq)` for ANY step size `δ`, slope `f`,
    equilibrium target `K_eq`, and arbitrary state-dependent mobility sequence `R : ℕ → ℝ`. -/
theorem tangentSubstepIter_sub_eq_rhoProd
    (δ f K_eq : ℝ) (R : ℕ → ℝ) (K0 : ℝ) (m : ℕ) :
    tangentSubstepIter δ f K_eq R K0 m - K_eq = tangentRhoProd δ f R m * (K0 - K_eq) := by
  induction m with
  | zero => simp [tangentSubstepIter, tangentRhoProd]
  | succ j ih =>
      simp only [tangentSubstepIter, tangentRhoProd]
      have hstep : (tangentSubstepIter δ f K_eq R K0 j +
          δ * R j * (f * (K_eq - tangentSubstepIter δ f K_eq R K0 j))) - K_eq =
          (1 - δ * f * R j) * (tangentSubstepIter δ f K_eq R K0 j - K_eq) := by ring
      rw [hstep, ih]
      ring

/-- **Exact Implemented Finite-Epoch Endpoint Identity:**
    For ANY active unclipped `m`-substep tangent-linear epoch with `ρ := tangentRhoProd δ f R m ≠ 1`,
    `K_post = K_eq - (ρ / (1 - ρ)) * (K_post - K_pre)`. -/
theorem tangentSubstepIter_endpoint_identity
    (δ f K_eq : ℝ) (R : ℕ → ℝ) (K_pre : ℝ) (m : ℕ)
    (hρ : tangentRhoProd δ f R m ≠ 1) :
    let K_post := tangentSubstepIter δ f K_eq R K_pre m
    let ρ := tangentRhoProd δ f R m
    K_post = K_eq - (ρ / (1 - ρ)) * (K_post - K_pre) := by
  intro K_post ρ
  have hsub : K_post - K_eq = ρ * (K_pre - K_eq) :=
    tangentSubstepIter_sub_eq_rhoProd δ f K_eq R K_pre m
  have h1m : 1 - ρ ≠ 0 := sub_ne_zero.mpr (Ne.symm hρ)
  have hdiff : (1 - ρ) * (K_post - K_eq) = -ρ * (K_post - K_pre) := by linarith
  have hdiv : K_post - K_eq = -(ρ / (1 - ρ)) * (K_post - K_pre) := by
    field_simp [h1m]
    linarith
  linarith

/-- Exact telescoping window-averaging identity over `W ≥ 1` consecutive epochs `0, …, W - 1`
    with constant reference contraction factor `ρ ≠ 1`:
    `(1/W) ∑_{e=0}^{W-1} K_{e+1} = (1/W) ∑_{e=0}^{W-1} K_eq(e) - (ρ / ((1 - ρ) W)) (K_W - K_0)`. -/
theorem tangent_window_average_telescoping_identity
    (W : ℕ) (hW : 0 < W) (ρ : ℝ) (hρ : ρ ≠ 1) (K Keq : ℕ → ℝ)
    (hstep : ∀ e < W, K (e + 1) = Keq e - (ρ / (1 - ρ)) * (K (e + 1) - K e)) :
    (∑ e ∈ Finset.range W, K (e + 1)) / (W : ℝ) =
      (∑ e ∈ Finset.range W, Keq e) / (W : ℝ) -
        (ρ / ((1 - ρ) * (W : ℝ))) * (K W - K 0) := by
  have hW_ne : (W : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.pos_iff_ne_zero.mp hW)
  have h1m : 1 - ρ ≠ 0 := sub_ne_zero.mpr (Ne.symm hρ)
  have hsum : ∑ e ∈ Finset.range W, K (e + 1) =
      (∑ e ∈ Finset.range W, Keq e) - (ρ / (1 - ρ)) * (K W - K 0) := by
    have h1 : ∑ e ∈ Finset.range W, K (e + 1) =
        ∑ e ∈ Finset.range W, (Keq e - (ρ / (1 - ρ)) * (K (e + 1) - K e)) := by
      refine Finset.sum_congr rfl ?_
      intro e he
      exact hstep e (Finset.mem_range.mp he)
    rw [h1, Finset.sum_sub_distrib, ← Finset.mul_sum, Finset.sum_range_sub K W]
  rw [hsum]
  field_simp [hW_ne, h1m]

/-- Finite-horizon relaxation compliance `M(D, p, θ) = θ / (D + p θ)` under common slope `f = D + p`
    and displacement fraction `θ ∈ (0, 1]`. -/
def relaxCompliance (D p θ : ℝ) : ℝ :=
  θ / (D + p * θ)

/-- Exact derivative, strict monotonicity in `θ`, conditional common-`(f, p, D)` finite-horizon
    ordering `0 < M(1 - r_-^n) < M(1 - r_+^n) < 1 / f`, `Tendsto` limit `1 / f`, AND explicit
    heterogeneous-`(p, D)` counterexample (`10/11 > 5/8`). -/
theorem relaxCompliance_derivative_ordering_limit_and_counterexample :
    (∀ D p θ : ℝ, 0 < D → 0 < p → 0 < θ →
      HasDerivAt (relaxCompliance D p) (D / (D + p * θ) ^ 2) θ ∧
      0 < D / (D + p * θ) ^ 2) ∧
    (∀ f p r_m r_p : ℝ, 0 < p → p < f → 0 < r_p → r_p < r_m → r_m < 1 →
      ∀ n : ℕ, 0 < n →
        0 < relaxCompliance (f - p) p (1 - r_m ^ n) ∧
        relaxCompliance (f - p) p (1 - r_m ^ n) < relaxCompliance (f - p) p (1 - r_p ^ n) ∧
        relaxCompliance (f - p) p (1 - r_p ^ n) < 1 / f) ∧
    (∀ f p r : ℝ, 0 < p → p < f → 0 < r → r < 1 →
      Tendsto (fun n : ℕ => relaxCompliance (f - p) p (1 - r ^ n)) atTop (nhds (1 / f))) ∧
    (relaxCompliance (1 / 10) (9 / 10) (1 / 2) = 10 / 11 ∧
     relaxCompliance (9 / 10) (1 / 10) (6 / 10) = 5 / 8 ∧
     relaxCompliance (9 / 10) (1 / 10) (6 / 10) < relaxCompliance (1 / 10) (9 / 10) (1 / 2)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro D p θ hD hp hθ
    have hden : D + p * θ ≠ 0 := by nlinarith
    have h1 : HasDerivAt (fun x : ℝ => x) 1 θ := hasDerivAt_id θ
    have h2 : HasDerivAt (fun x : ℝ => D + p * x) p θ := by
      have hm : HasDerivAt (fun x : ℝ => p * x) (p * 1) θ := (hasDerivAt_id θ).const_mul p
      simpa using hm.const_add D
    have hq := h1.div h2 hden
    have hval : (1 * (D + p * θ) - θ * p) / (D + p * θ) ^ 2 = D / (D + p * θ) ^ 2 := by ring
    rw [hval] at hq
    exact ⟨hq, div_pos hD (sq_pos_of_ne_zero hden)⟩
  · intro f p r_m r_p hp hpf hrp hrm_gt hrm_lt n hn
    have hD : 0 < f - p := by linarith
    have hf : 0 < f := by linarith
    have hrm_pos : 0 < r_m := lt_trans hrp hrm_gt
    have hpow_lt : r_p ^ n < r_m ^ n := pow_lt_pow_left₀ hrm_gt hrp.le (Nat.pos_iff_ne_zero.mp hn)
    have hpow_m_lt1 : r_m ^ n < 1 := pow_lt_one₀ hrm_pos.le hrm_lt (Nat.pos_iff_ne_zero.mp hn)
    have hpow_p_pos : 0 < r_p ^ n := pow_pos hrp n
    set θm := 1 - r_m ^ n
    set θp := 1 - r_p ^ n
    have hθm_pos : 0 < θm := by dsimp [θm]; linarith
    have hθ_lt : θm < θp := by dsimp [θm, θp]; linarith
    have hθp_lt1 : θp < 1 := by dsimp [θp]; linarith
    have hden_m : 0 < (f - p) + p * θm := by nlinarith
    have hden_p : 0 < (f - p) + p * θp := by nlinarith
    refine ⟨div_pos hθm_pos hden_m, ?_, ?_⟩
    · unfold relaxCompliance
      rw [div_lt_div_iff₀ hden_m hden_p]
      nlinarith
    · unfold relaxCompliance
      rw [div_lt_div_iff₀ hden_p hf]
      nlinarith
  · intro f p r hp hpf hr0 hr1
    have hf : 0 < f := by linarith
    have hr_lim : Tendsto (fun n : ℕ => r ^ n) atTop (nhds 0) :=
      tendsto_pow_atTop_nhds_zero_of_lt_one hr0.le hr1
    have hθ_lim : Tendsto (fun n : ℕ => (1 : ℝ) - r ^ n) atTop (nhds 1) := by
      simpa using tendsto_const_nhds.sub hr_lim
    have hden_lim : Tendsto (fun n : ℕ => (f - p) + p * (1 - r ^ n)) atTop (nhds f) := by
      have h : Tendsto (fun n : ℕ => (f - p) + p * (1 - r ^ n)) atTop (nhds ((f - p) + p * 1)) :=
        tendsto_const_nhds.add (hθ_lim.const_mul p)
      have hfeq : (f - p) + p * 1 = f := by ring
      rwa [hfeq] at h
    exact hθ_lim.div hden_lim hf.ne'
  · unfold relaxCompliance; norm_num

/-- **Part 2 Headline Theorem (`.mathematics`):**
Exact `m`-substep state-dependent mobility tangent-linear contraction and finite-epoch endpoint
identity, exact `W`-epoch window-averaging telescoping identity, conditional common-`(f, p, D)`
finite-horizon compliance ordering + `1/f` limit, and explicit heterogeneous-`(p, D)` counterexample. -/
theorem discrete_tangent_relaxation_and_endpoint_compliance_bias_law :
    (∀ (δ f K_eq : ℝ) (R : ℕ → ℝ) (K_pre : ℝ) (m : ℕ),
      tangentSubstepIter δ f K_eq R K_pre m - K_eq = tangentRhoProd δ f R m * (K_pre - K_eq) ∧
      (tangentRhoProd δ f R m ≠ 1 →
        tangentSubstepIter δ f K_eq R K_pre m =
          K_eq - (tangentRhoProd δ f R m / (1 - tangentRhoProd δ f R m)) *
            (tangentSubstepIter δ f K_eq R K_pre m - K_pre))) ∧
    (∀ (W : ℕ), 0 < W → ∀ (ρ : ℝ), ρ ≠ 1 → ∀ (K Keq : ℕ → ℝ),
      (∀ e < W, K (e + 1) = Keq e - (ρ / (1 - ρ)) * (K (e + 1) - K e)) →
      (∑ e ∈ Finset.range W, K (e + 1)) / (W : ℝ) =
        (∑ e ∈ Finset.range W, Keq e) / (W : ℝ) -
          (ρ / ((1 - ρ) * (W : ℝ))) * (K W - K 0)) ∧
    (∀ f p r_m r_p : ℝ, 0 < p → p < f → 0 < r_p → r_p < r_m → r_m < 1 →
      ∀ n : ℕ, 0 < n →
        0 < relaxCompliance (f - p) p (1 - r_m ^ n) ∧
        relaxCompliance (f - p) p (1 - r_m ^ n) < relaxCompliance (f - p) p (1 - r_p ^ n) ∧
        relaxCompliance (f - p) p (1 - r_p ^ n) < 1 / f) ∧
    (∀ f p r : ℝ, 0 < p → p < f → 0 < r → r < 1 →
      Tendsto (fun n : ℕ => relaxCompliance (f - p) p (1 - r ^ n)) atTop (nhds (1 / f))) ∧
    (relaxCompliance (9 / 10) (1 / 10) (6 / 10) < relaxCompliance (1 / 10) (9 / 10) (1 / 2)) := by
  have hrc := relaxCompliance_derivative_ordering_limit_and_counterexample
  refine ⟨?_, ?_, hrc.2.1, hrc.2.2.1, hrc.2.2.2.2.2⟩
  · intro δ f K_eq R K_pre m
    exact ⟨tangentSubstepIter_sub_eq_rhoProd δ f K_eq R K_pre m,
      tangentSubstepIter_endpoint_identity δ f K_eq R K_pre m⟩
  · intro W hW ρ hρ K Keq hstep
    exact tangent_window_average_telescoping_identity W hW ρ hρ K Keq hstep

end Part2DiscreteRelaxationAndEndpointIdentity

/-! ##########################################################################################
    PART 3 — EXACT `q`-INDEPENDENT CURVATURE-EXCESS COEFFICIENT & CUBIC CLIFF AMPLIFICATION
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3CurvatureExcessAndCliffAmplification

/-- Positive leading quadratic curvature-excess magnitude `A_exc(f, p, b) = b p² / (f - p)³`
    governing `D_K - D_T = A_exc(f, p, b) h² + o(h²)`. -/
def curvatureExcessAmp (f p b : ℝ) : ℝ :=
  b * p ^ 2 / (f - p) ^ 3

/-- **Part 3 Headline Theorem (`.mathematics`):**
Proves that the living-minus-tangent second-order bond-slope excess
`twoCurvBondSlope f p b q - twoCurvBondSlope f p 0 q` is exact, `q`-independent, and equals
`-curvatureExcessAmp f p b / 2 = -b p² / (2 (f - p)³) < 0` for every `0 < p < f, 0 < b`, with
strict monotonicity in curvature `b`, plaquette slope `p`, and cubic cliff amplification in
`(f - p)⁻¹`, plus exact specialization `-b / f` at `p = f / 2`. -/
theorem curvature_excess_coefficient_and_cliff_amplification_law :
    (∀ f p b q : ℝ, 0 < p → p < f → 0 < b →
      twoCurvBondSlope f p b q - twoCurvBondSlope f p 0 q = -(curvatureExcessAmp f p b) / 2 ∧
      0 < curvatureExcessAmp f p b) ∧
    (∀ f p b1 b2 : ℝ, 0 < p → p < f → 0 < b1 → b1 < b2 →
      curvatureExcessAmp f p b1 < curvatureExcessAmp f p b2) ∧
    (∀ f p1 p2 b : ℝ, 0 < p1 → p1 < p2 → p2 < f → 0 < b →
      curvatureExcessAmp f p1 b < curvatureExcessAmp f p2 b) ∧
    (∀ p b D1 D2 : ℝ, 0 < p → 0 < b → 0 < D2 → D2 < D1 →
      b * p ^ 2 / D1 ^ 3 < b * p ^ 2 / D2 ^ 3) ∧
    (∀ f b q : ℝ, 0 < f → 0 < b →
      twoCurvBondSlope f (f / 2) b q - twoCurvBondSlope f (f / 2) 0 q = -b / f ∧
      curvatureExcessAmp f (f / 2) b = 2 * b / f) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro f p b q hp hpf hb
    have hD : 0 < f - p := by linarith
    have hD_ne : f - p ≠ 0 := hD.ne'
    constructor
    · unfold twoCurvBondSlope curvatureExcessAmp
      dsimp [Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.linBondCoeff,
        Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.linGainCoeff]
      field_simp [hD_ne]
      ring
    · unfold curvatureExcessAmp
      positivity
  · intro f p b1 b2 hp hpf hb1 hlt
    have hD3 : 0 < (f - p) ^ 3 := pow_pos (by linarith) 3
    unfold curvatureExcessAmp
    exact div_lt_div_of_pos_right (mul_lt_mul_of_pos_right hlt (sq_pos_of_pos hp)) hD3
  · intro f p1 p2 b hp1 hp12 hp2f hb
    have hD1 : 0 < f - p1 := by linarith
    have hD2 : 0 < f - p2 := by linarith
    have hD_lt : f - p2 < f - p1 := by linarith
    have hD3_lt : (f - p2) ^ 3 < (f - p1) ^ 3 := pow_lt_pow_left₀ hD_lt hD2.le (by norm_num)
    have hp2_lt : p1 ^ 2 < p2 ^ 2 := pow_lt_pow_left₀ hp12 hp1.le (by norm_num)
    have hnum_lt : b * p1 ^ 2 < b * p2 ^ 2 := mul_lt_mul_of_pos_left hp2_lt hb
    have hnum_pos : 0 < b * p1 ^ 2 := mul_pos hb (sq_pos_of_pos hp1)
    unfold curvatureExcessAmp
    have hstep1 : b * p1 ^ 2 / (f - p1) ^ 3 < b * p2 ^ 2 / (f - p1) ^ 3 :=
      div_lt_div_of_pos_right hnum_lt (pow_pos hD1 3)
    have hstep2 : b * p2 ^ 2 / (f - p1) ^ 3 < b * p2 ^ 2 / (f - p2) ^ 3 :=
      div_lt_div_of_pos_left (lt_trans hnum_pos hnum_lt) (pow_pos hD2 3) hD3_lt
    exact lt_trans hstep1 hstep2
  · intro p b D1 D2 hp hb hD2 hD_lt
    have hD3_lt : D2 ^ 3 < D1 ^ 3 := pow_lt_pow_left₀ hD_lt hD2.le (by norm_num)
    exact div_lt_div_of_pos_left (mul_pos hb (sq_pos_of_pos hp)) (pow_pos hD2 3) hD3_lt
  · intro f b q hf hb
    have hf_ne : f ≠ 0 := hf.ne'
    have hsub : f - f / 2 ≠ 0 := by linarith
    constructor
    · unfold twoCurvBondSlope
      dsimp [Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.linBondCoeff,
        Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.linGainCoeff]
      field_simp [hf_ne, hsub]
      ring
    · unfold curvatureExcessAmp
      field_simp [hf_ne, hsub]
      ring

end Part3CurvatureExcessAndCliffAmplification

/-! ##########################################################################################
    PART 4 — IRREDUCIBLE `.rooted` LIVING-WALL RELAXATION & CURVATURE-EXCESS BRIDGE
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridge

/-- **Part 4 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Reuses Module 103's irreducible `LivingComplianceTwoCurvatureBridgePackage S P` over Module 79's
living unquenched `CliffordCLR` slab `P` (zero new fields, zero dead fields, zero piggybacks),
wiring Rung 0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`) and `P.h_eq_WallU1Unq` directly to:
(1) living wall/bulk/vertical ordering, exact wall alignment `eqAlignmentU1 6 P.KWallU1Unq = cW`,
    and kernel-certified `0 < fW, 0 < bW`;
(2) exact `m`-substep discrete tangent-relaxation endpoint identity anchored at `fW` for any
    active unclipped trajectory (`tangentRhoProd δ fW R m ≠ 1`);
(3) exact confounder-free compliance hierarchy anchored at `(P.KWallU1Unq, cW)` AND exact
    `q`-independent curvature-excess cliff amplification for every conditional local plaquette
    jet `0 < p < fW, q : ℝ`. -/
theorem canonical_living_wall_relaxation_and_curvature_excess_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingComplianceTwoCurvatureBridgePackage S P) :
    let rW : ℝ := (S.r_5D : ℝ) - 1
    let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
    let fW : ℝ := substrateWallSlope S P
    let bW : ℝ := substrateWallCurvature S P
    (P.KWallU1Unq < P.KhBulkU1Unq ∧ P.KhBulkU1Unq < P.KvBulkU1Unq ∧
     eqAlignmentU1 rW P.KWallU1Unq = cW ∧ 0 < fW ∧ 0 < bW) ∧
    (∀ (δ c_in : ℝ) (R : ℕ → ℝ) (K_pre : ℝ) (m : ℕ),
      let K_eq := P.KWallU1Unq + (c_in - cW) / fW
      tangentRhoProd δ fW R m ≠ 1 →
        tangentSubstepIter δ fW K_eq R K_pre m =
          K_eq - (tangentRhoProd δ fW R m / (1 - tangentRhoProd δ fW R m)) *
            (tangentSubstepIter δ fW K_eq R K_pre m - K_pre)) ∧
    (∀ c_neg c_pos c_pos2 : ℝ,
      eqAlignmentU1 rW B.K_neg = c_neg →
      eqAlignmentU1 rW B.K_pos = c_pos →
      eqAlignmentU1 rW B.K_pos2 = c_pos2 →
      0 < directBondCompliance P.KWallU1Unq B.K_pos2 cW c_pos2 ∧
      directBondCompliance P.KWallU1Unq B.K_pos2 cW c_pos2 <
        directBondCompliance P.KWallU1Unq B.K_pos cW c_pos ∧
      directBondCompliance P.KWallU1Unq B.K_pos cW c_pos < fW⁻¹ ∧
      fW⁻¹ < directBondCompliance P.KWallU1Unq B.K_neg cW c_neg) ∧
    (∀ p q : ℝ, 0 < p → p < fW →
      twoCurvBondSlope fW p bW q - twoCurvBondSlope fW p 0 q = -(curvatureExcessAmp fW p bW) / 2 ∧
      0 < curvatureExcessAmp fW p bW ∧
      twoCurvBondSlope fW p bW q - twoCurvBondSlope fW p 0 q < 0) := by
  intro rW cW fW bW
  have h103 := canonical_living_direct_ps_compliance_two_curvature_bridge S hr4 hr5 P B
  dsimp only at h103
  have hfW : 0 < fW := h103.2.2.1.2.2.1
  have hbW : 0 < bW := h103.2.2.1.2.2.2
  refine ⟨⟨h103.1.1, h103.1.2.1, h103.2.1, hfW, hbW⟩, ?_, h103.2.2.2.1, ?_⟩
  · intro δ c_in R K_pre m K_eq hρ
    exact tangentSubstepIter_endpoint_identity δ fW K_eq R K_pre m hρ
  · intro p q hp hpf
    have hex := curvature_excess_coefficient_and_cliff_amplification_law.1 fW p bW q hp hpf hbW
    exact ⟨hex.1, hex.2, by linarith⟩

end Part4RootedBridge

/-! ##########################################################################################
    PART 5 — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT WITNESS & WALL CURVATURE EXCESS
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part5PhysicalAlignmentWitness

/-- Strict monotonicity of `eqAlignmentU1 r` on `(0, ∞)` for `r > 0`, derived directly from
    Module 102's `hasDerivAt_eqAlignmentU1` and `hasDerivAt_invResponseU1_and_bounds`. -/
private lemma eqAlignmentU1_strictMonoOn {r : ℝ} (hr : 0 < r) :
    StrictMonoOn (eqAlignmentU1 r) (Set.Ioi 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ioi (0 : ℝ))
  · exact fun x hx => (hasDerivAt_eqAlignmentU1 (r := r) hx).continuousAt.continuousWithinAt
  · intro x hx
    have hx' : 0 < x := by simpa [interior_Ioi] using hx
    have hd := hasDerivAt_eqAlignmentU1 (r := r) hx'
    rw [hd.deriv]
    exact mul_pos (div_pos two_pos hr) (hasDerivAt_invResponseU1_and_bounds hx').2.1

/-- **Part 5 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructive non-vacuous witness instantiating Part 4 on Module 79's canonical unquenched
5D living slab (`r_4D = 5, r_5D = 7, P4Unq = 75/100, P5Unq = 95/100, cW = 199/260`) with
displaced wall couplings `(K_*/2, 3K_*/2, 7K_*/4)`:
proves **strictly in the Lean 4 kernel** via Module 72's Amos sandwich
(`K_*² < 86009/67600`, `(7K_*/4)² < 4214441/1081600 < 4 < K_{c=1,r=6}²`) that ALL FOUR
equilibrium alignments lie strictly inside the physical normalized plaquette interval `(0, 1)`,
together with the exact confounder-free compliance hierarchy and exact wall curvature-excess
identity `-bW / fW < 0` at `p = fW / 2` for all `q : ℝ`. -/
theorem canonical_physical_alignment_witness_and_wall_curvature_excess :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingComplianceTwoCurvatureBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      cHorizWall P.P4Unq P.P5Unq = 199 / 260 ∧
      B.K_neg = P.KWallU1Unq / 2 ∧
      B.K_pos = (3 / 2) * P.KWallU1Unq ∧
      B.K_pos2 = (7 / 4) * P.KWallU1Unq ∧
      (let rW : ℝ := (S.r_5D : ℝ) - 1
       let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
       let fW : ℝ := substrateWallSlope S P
       let bW : ℝ := substrateWallCurvature S P
       0 < eqAlignmentU1 rW B.K_neg ∧
       eqAlignmentU1 rW B.K_neg < cW ∧
       cW < eqAlignmentU1 rW B.K_pos ∧
       eqAlignmentU1 rW B.K_pos < eqAlignmentU1 rW B.K_pos2 ∧
       eqAlignmentU1 rW B.K_pos2 < 1 ∧
       0 < directBondCompliance P.KWallU1Unq B.K_pos2 cW (eqAlignmentU1 rW B.K_pos2) ∧
       directBondCompliance P.KWallU1Unq B.K_pos2 cW (eqAlignmentU1 rW B.K_pos2) <
         directBondCompliance P.KWallU1Unq B.K_pos cW (eqAlignmentU1 rW B.K_pos) ∧
       directBondCompliance P.KWallU1Unq B.K_pos cW (eqAlignmentU1 rW B.K_pos) < fW⁻¹ ∧
       fW⁻¹ < directBondCompliance P.KWallU1Unq B.K_neg cW (eqAlignmentU1 rW B.K_neg) ∧
       (∀ q : ℝ, twoCurvBondSlope fW (fW / 2) bW q - twoCurvBondSlope fW (fW / 2) 0 q = -bW / fW) ∧
       -bW / fW < 0) := by
  obtain ⟨S, P, hr4, hr5, _, hP4, hP5, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _, _⟩ :=
    canonical_two_stage_living_unquenched_slab_instantiation
  have hrW_eq : ((S.r_5D : ℝ) - 1) = 6 := by rw [hr5]; norm_num
  have hrW_pos : (0 : ℝ) < (S.r_5D : ℝ) - 1 := by rw [hrW_eq]; norm_num
  have hcW_eq : cHorizWall P.P4Unq P.P5Unq = 199 / 260 := by
    rw [hP4, hP5]; unfold cHorizWall; norm_num
  have hKw : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  let B : LivingComplianceTwoCurvatureBridgePackage S P :=
    { K_neg := P.KWallU1Unq / 2
      K_pos := (3 / 2) * P.KWallU1Unq
      K_pos2 := (7 / 4) * P.KWallU1Unq
      h_Kneg_pos := by linarith
      h_Kneg_lt_Kw := by linarith
      h_Kw_lt_Kpos := by linarith
      h_Kpos_lt_Kpos2 := by linarith }
  have hbr := canonical_living_wall_relaxation_and_curvature_excess_bridge S hr4 hr5 P B
  dsimp only at hbr
  have heq_cW : eqAlignmentU1 ((S.r_5D : ℝ) - 1) P.KWallU1Unq = cHorizWall P.P4Unq P.P5Unq := hbr.1.2.2.1
  have hfW : 0 < substrateWallSlope S P := hbr.1.2.2.2.1
  have hbW : 0 < substrateWallCurvature S P := hbr.1.2.2.2.2
  -- Amos upper bound on P.KWallU1Unq at cW = 199/260, rW = 6 => (7/4 * K_*)^2 < 4 => 7/4 * K_* < 2
  have hamos_w := (alignedCliffordCLR_U1_amos_sandwich S.h_η_pos
    (by rw [hcW_eq]; norm_num) (by rw [hcW_eq, hrW_eq]; norm_num) hKw P.h_eq_WallU1Unq).2
  have hKw2_lt : P.KWallU1Unq ^ 2 < 86009 / 67600 := by
    rw [hcW_eq, hrW_eq] at hamos_w
    norm_num at hamos_w
    linarith
  have hKpos2_lt2 : B.K_pos2 < 2 := by
    have hsq : B.K_pos2 ^ 2 < 2 ^ 2 := by
      change ((7 / 4) * P.KWallU1Unq) ^ 2 < 2 ^ 2
      nlinarith
    have hpos : 0 < B.K_pos2 := by change 0 < (7 / 4) * P.KWallU1Unq; linarith
    nlinarith
  -- Existence and Amos lower bound for c = 1, rW = 6 equilibrium: 2 < K_max and eqAlignmentU1 rW K_max = 1
  have hex_max : ∃! K, 0 < K ∧ alignedCliffordCLR_U1 S.η ((S.r_5D : ℝ) - 1) 1 K = 0 :=
    (alignedCliffordCLR_U1_existsUnique_iff S.h_η_pos hrW_pos one_pos).mpr (by rw [hrW_eq]; norm_num)
  obtain ⟨K_max, ⟨hKmax_pos, hKmax_eq⟩, _⟩ := hex_max
  have hamos_max := (alignedCliffordCLR_U1_amos_sandwich S.h_η_pos one_pos
    (by rw [hrW_eq]; norm_num) hKmax_pos hKmax_eq).1
  have h2_lt_Kmax : 2 < K_max := by
    rw [hrW_eq] at hamos_max
    norm_num at hamos_max
    nlinarith
  have heq_max1 : eqAlignmentU1 ((S.r_5D : ℝ) - 1) K_max = 1 := by
    unfold alignedCliffordCLR_U1 at hKmax_eq
    have hinner : 1 * R_U1 K_max - 2 * K_max / ((S.r_5D : ℝ) - 1) = 0 :=
      (mul_eq_zero.mp hKmax_eq).resolve_left S.h_η_pos.ne'
    have hR : R_U1 K_max = 2 * K_max / ((S.r_5D : ℝ) - 1) := by linarith
    have hR_pos : 0 < R_U1 K_max := R_U1_pos_of_pos hKmax_pos
    unfold eqAlignmentU1
    rw [hR]
    field_simp [hrW_pos.ne', hKmax_pos.ne']
  -- Strict monotonicity of eqAlignmentU1 rW places ALL four alignments strictly inside (0, 1)
  have hmono := eqAlignmentU1_strictMonoOn hrW_pos
  have hc_neg_pos : 0 < eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_neg := by
    unfold eqAlignmentU1
    exact div_pos (by linarith [B.h_Kneg_pos]) (mul_pos hrW_pos (R_U1_pos_of_pos B.h_Kneg_pos))
  have hc_neg_lt_cW : eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_neg < cHorizWall P.P4Unq P.P5Unq := by
    rw [← heq_cW]
    exact hmono B.h_Kneg_pos hKw B.h_Kneg_lt_Kw
  have hcW_lt_pos : cHorizWall P.P4Unq P.P5Unq < eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_pos := by
    rw [← heq_cW]
    exact hmono hKw (lt_trans hKw B.h_Kw_lt_Kpos) B.h_Kw_lt_Kpos
  have hc_pos_lt_pos2 : eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_pos <
      eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_pos2 :=
    hmono (lt_trans hKw B.h_Kw_lt_Kpos) (lt_trans hKw (lt_trans B.h_Kw_lt_Kpos B.h_Kpos_lt_Kpos2))
      B.h_Kpos_lt_Kpos2
  have hc_pos2_lt1 : eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_pos2 < 1 :=
    calc eqAlignmentU1 ((S.r_5D : ℝ) - 1) B.K_pos2
        < eqAlignmentU1 ((S.r_5D : ℝ) - 1) K_max :=
          hmono (lt_trans hKw (lt_trans B.h_Kw_lt_Kpos B.h_Kpos_lt_Kpos2)) hKmax_pos
            (lt_trans hKpos2_lt2 h2_lt_Kmax)
      _ = 1 := heq_max1
  have hcomp := hbr.2.2.1 _ _ _ rfl rfl rfl
  have hex_half : ∀ q : ℝ,
      twoCurvBondSlope (substrateWallSlope S P) (substrateWallSlope S P / 2)
        (substrateWallCurvature S P) q -
      twoCurvBondSlope (substrateWallSlope S P) (substrateWallSlope S P / 2) 0 q =
        -(substrateWallCurvature S P) / substrateWallSlope S P :=
    fun q => (curvature_excess_coefficient_and_cliff_amplification_law.2.2.2.2
      (substrateWallSlope S P) (substrateWallCurvature S P) q hfW hbW).1
  have hneg_half : -(substrateWallCurvature S P) / substrateWallSlope S P < 0 := by
    rw [neg_div]
    exact neg_lt_zero.mpr (div_pos hbW hfW)
  exact ⟨S, P, B, hr4, hr5, hcW_eq, rfl, rfl, rfl,
    hc_neg_pos, hc_neg_lt_cW, hcW_lt_pos, hc_pos_lt_pos2, hc_pos2_lt1,
    hcomp.1, hcomp.2.1, hcomp.2.2.1, hcomp.2.2.2, hex_half, hneg_half⟩

end Part5PhysicalAlignmentWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 104)
    ########################################################################################## -/

section RegisteredNodes

def node_hypercolor_color_rg_monotonicity_and_casimir_sign_inversion_law : NodeMeta :=
  { decl := ``hypercolor_color_rg_monotonicity_and_casimir_sign_inversion_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod103.{shift4DLatticeMSbar}, Mathlib.{field_simp, ring, linarith, nlinarith, norm_num, omega, positivity}",
      "MODEL: exact 1-loop rationalized Direct Pati-Salam color inverse coupling psColorInvAlphaAtMZ, symplectic hypercolor Casimirs/betas spCA/spCF/spBetaH/spWeakBetaLChiR/spWeakBetaRChiR for Sp(d_h), and generic 4D/heavy-KK Casimir shifts",
      "SCOPE: proves directly in the registered headline (1) exact 1-loop running equivalence and strict monotonicity of A_3(M_Z) in A_h, tau_break, and tau_low for 0 < B_3 < B_4, 0 < B_h (with companion reciprocal alpha_s monotonicity in psColorInvAlphaAtMZ_identity_and_monotonicity); (2) exact symplectic betas (-29/3, -40/3, -17) for Sp(4), Sp(6), Sp(8) with Sp(8) hitting b_R = 0 (loss of strict 1-loop SU(2)_R AF), even weak doublet counts (16, 18, 20), and minimal SU(5)_h Witten-parity obstruction (17 odd doublets); and (3) exact same-profile heavy KK identities T_Sp4 = (3/4)T_4 - (1/12)U, T_Sp6 = T_4 - (1/15)U, T_Sp8 = (5/4)T_4 - (1/20)U, proving strict wrong-sign Sp(4) worsening A_3(M_Z; A_Sp4) < A_3(M_Z; A_4) at equal bare coupling when T_4, U < 0, plus the exact Sp(8) sign-inversion biconditional. HARD BOUNDARY: 1-loop directional RG and equal-bare common-spectrum Casimir algebra only; coupled 2-loop RG through hypercolor confinement, 5-flavor matching, and native 5D USp(4) Monte Carlo thicknesses are audited numerically in EXP-LP-104A/B"
    ],
    title := "PART 1 (MOD 104) — HYPERCOLOR–COLOR 1-LOOP RG MONOTONICITY, SYMPLECTIC BETA/WITTEN ACCOUNTING & CASIMIR SIGN INVERSION",
    paper := "Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean (Module 104, Part 1)" }

def node_discrete_tangent_relaxation_and_endpoint_compliance_bias_law : NodeMeta :=
  { decl := ``discrete_tangent_relaxation_and_endpoint_compliance_bias_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_range_sub, Finset.sum_sub_distrib, Filter.Tendsto, tendsto_pow_atTop_nhds_zero_of_lt_one, field_simp, ring, linarith, nlinarith}",
      "MODEL: exact m-substep state-dependent mobility tangent-linear iteration tangentSubstepIter, contraction product tangentRhoProd, and finite-horizon relaxation compliance relaxCompliance D p theta = theta / (D + p theta)",
      "SCOPE: proves directly in the registered headline (1) exact m-substep contraction K_m - K_eq = rho_m (K_0 - K_eq) and exact implemented finite-epoch endpoint identity K_post = K_eq - (rho/(1-rho))(K_post - K_pre) for arbitrary state-dependent mobilities R_j with rho != 1; (2) exact W-epoch window-averaging telescoping identity controlled by K_W - K_0 at constant reference rho != 1; (3) conditional common-(f, p, D) finite-horizon compliance ordering 0 < M(1 - r_-^n) < M(1 - r_+^n) < 1/f for 0 < r_+ < r_- < 1, n >= 1, with Tendsto limit 1/f as n -> infty; and (4) explicit heterogeneous-(p, D) counterexample (5/8 < 10/11) showing ordering fails if (p, D) also vary. HARD BOUNDARY: exact deterministic discrete-substep and scalar linear relaxation algebra; stochastic 5D Monte Carlo endpoint drift and paired living-minus-tangent compliance inference remain empirical obligations in EXP-LP-104B"
    ],
    title := "PART 2 (MOD 104) — EXACT DISCRETE TANGENT-RELAXATION ENDPOINT IDENTITY & CONDITIONAL FINITE-HORIZON COMPLIANCE BIAS",
    paper := "Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean (Module 104, Part 2)" }

def node_curvature_excess_coefficient_and_cliff_amplification_law : NodeMeta :=
  { decl := ``curvature_excess_coefficient_and_cliff_amplification_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod103.{twoCurvBondSlope, linBondCoeff, linGainCoeff}, Mathlib.{field_simp, ring, linarith, nlinarith, positivity}",
      "MODEL: leading quadratic living-minus-tangent curvature-excess magnitude curvatureExcessAmp f p b = b p^2 / (f - p)^3",
      "SCOPE: proves directly in the registered headline (1) exact q-independent second-order slope excess twoCurvBondSlope f p b q - twoCurvBondSlope f p 0 q = -curvatureExcessAmp f p b / 2 with curvatureExcessAmp > 0 for every 0 < p < f, 0 < b; (2) strict monotonicity in curvature b and plaquette slope p; (3) strict cubic cliff amplification in inverse stability gap D^-1 = (f - p)^-1; and (4) exact specialization -b/f (amplitude 2b/f) at p = f/2. HARD BOUNDARY: scalar smooth-branch O(h^2) local mechanism (D_K - D_T = curvatureExcessAmp * h^2 + o(h^2)); finite-h remainders and coupled multi-slice non-Abelian 5D SU(4) response matrices remain empirical obligations audited in EXP-LP-104B"
    ],
    title := "PART 3 (MOD 104) — EXACT `q`-INDEPENDENT CURVATURE-EXCESS COEFFICIENT & CUBIC CLIFF AMPLIFICATION",
    paper := "Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean (Module 104, Part 3)" }

def node_canonical_living_wall_relaxation_and_curvature_excess_bridge : NodeMeta :=
  { decl := ``canonical_living_wall_relaxation_and_curvature_excess_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod79.{TwoStageLivingUnquenchedSlabPackage}, Mod103.{LivingComplianceTwoCurvatureBridgePackage, substrateWallSlope, substrateWallCurvature, canonical_living_direct_ps_compliance_two_curvature_bridge}, Part2, Part3",
      "MODEL: reuses Module 103's irreducible 3-coupling LivingComplianceTwoCurvatureBridgePackage S P over Module 79's living unquenched CliffordCLR slab with zero new fields and zero piggybacks",
      "SCOPE: wires Rung 0 SubstrateSpec S (r_4D = 5, r_5D = 7) and Module 79's living unquenched wall equilibrium P.h_eq_WallU1Unq directly to (1) living wall/bulk/vertical ordering, exact wall alignment cW, and kernel-certified 0 < fW, 0 < bW; (2) exact m-substep discrete tangent-relaxation endpoint identity anchored at (P.KWallU1Unq, cW, fW); and (3) exact confounder-free compliance hierarchy plus q-independent curvature-excess identity -curvatureExcessAmp fW p bW / 2 < 0 for every conditional local plaquette jet 0 < p < fW, q : R. HARD BOUNDARY (eft_interface_bridged): formal bridge over the Abelian U(1) living CLR wall with conditional local plaquette jets (p, q); non-Abelian 5D SU(4) 16-block paired curvature-excess and compliance tests remain empirical obligations in EXP-LP-104B"
    ],
    title := "PART 4 (MOD 104) — IRREDUCIBLE `.rooted` LIVING-WALL DISCRETE RELAXATION & CURVATURE-EXCESS BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean (Module 104, Part 4)" }

def node_canonical_physical_alignment_witness_and_wall_curvature_excess : NodeMeta :=
  { decl := ``canonical_physical_alignment_witness_and_wall_curvature_excess,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod72.{alignedCliffordCLR_U1_existsUnique_iff, alignedCliffordCLR_U1_amos_sandwich}, Mod79.{canonical_two_stage_living_unquenched_slab_instantiation}, Mod102.{hasDerivAt_eqAlignmentU1, hasDerivAt_invResponseU1_and_bounds}, Part3, Part4",
      "MODEL: constructive non-vacuous physical-alignment witness instantiating Part 4 on Module 79's canonical unquenched 5D living slab (P4Unq = 75/100, P5Unq = 95/100, cW = 199/260) at displaced wall couplings (K_*/2, 3K_*/2, 7K_*/4)",
      "SCOPE: certifies strictly inside the Lean 4 kernel via Module 72's Amos sandwich (K_*^2 < 86009/67600, (7K_*/4)^2 < 4 < K_{c=1,r=6}^2) and strict monotonicity of eqAlignmentU1 6 that ALL FOUR witness alignments lie strictly inside the physical normalized plaquette interval (0, 1), together with the exact confounder-free compliance hierarchy and exact q-independent wall curvature-excess identity -bW / fW < 0 at p = fW / 2. HARD BOUNDARY (eft_interface_bridged): constructive witness on Module 79's canonical Abelian U(1) unquenched living slab; non-Abelian 5D USp(4)/SU(4) Monte Carlo calibration and 16-block curvature-excess statistics remain empirical obligations in EXP-LP-104B"
    ],
    title := "PART 5 (MOD 104) — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT `(0, 1)` WITNESS & STRICT WALL CURVATURE EXCESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess.lean (Module 104, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess
