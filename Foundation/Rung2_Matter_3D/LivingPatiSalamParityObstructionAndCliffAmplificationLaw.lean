import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Analysis.Calculus.Deriv.Basic
import Mathlib.Analysis.Convex.Deriv
import Foundation.Meta
import Foundation.Rung0_Substrate.Bessel
import Foundation.Rung0_Substrate.BesselDeriv
import Foundation.Rung0_Substrate.BesselTuran
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
import Foundation.Rung2_Matter_3D.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
import Foundation.Rung2_Matter_3D.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess

/-!
# Module 105 — Pati–Salam Linear Elimination & Robust Parity Obstruction, Global Abelian
# Third-Derivative Negativity (`T''' < 0`), Normalized Cliff-Amplification Law, and
# Multi-Regime Physical-Alignment Living-Wall Witness

Establishes the formal mathematical backbone of Rung 2.10 (`EXP-LP-105A/B`) on a living,
self-adjusting 5D `CliffordCLR` coupled-oscillator lattice (`dK/dt ≠ 0`):

1. **Part 1 (`patisalam_linear_elimination_and_robust_parity_obstruction_law`, `.mathematics`):**
   - Exact 1-loop 3-stage Direct Pati–Salam (`PS_chiR` and `PS_chiL_chiR` → intermediate SM +
     hyperfermions → 6-flavor SM) linear elimination of the electroweak combination
     `E = I_EM(M_Z) - 2 I_L(M_Z)`:
     `E = (A_R - A_L) + (2/3) A_4 + ((2/3) b_4 + b_R - b_L) τ_b + 10 (τ_i + τ_3)`,
     showing exact `A_2` cancellation for equal UV weak couplings (`E_chiR = (2/3) A_4 - (56/9) τ_b + 10(τ_i+τ_3)`,
     `E_LR = (2/3) A_4 - (20/3) τ_b + 10(τ_i+τ_3)`, exact model shift `+(4/9) τ_b`, pure asymmetric
     weak-beta shift `+(2/3) τ_b`), plus the stronger color-subtracted `A_4`-elimination identity
     `E - (2/3) I_3 = (A_R - A_L) + (b_R - b_L) τ_b + (44/3) (τ_i + τ_3)`;
   - Exact integer parity midpoint obstruction on an equal-step `(N_L, N_R)` lattice:
     if `|(a + Δ (l + r)) - (a + Δ s)| < Δ` (`Δ > 0`), then `l + r = s`, `(r - l) % 2 = s % 2`,
     and `Δ ≤ |(d + Δ (r - l)) - (d + Δ (s + 2 j + 1))|`;
   - Robust triangle-inequality affine-error corollary for measured nonuniform MC anchors
     `A_L = a_L + Δ l + ε_L`, `A_R = a_R + Δ r + ε_R` (`|ε_L| ≤ e_L, |ε_R| ≤ e_R`).

2. **Part 2 (`abelian_global_third_derivative_negativity_and_monotone_compliance_law`, `.mathematics`):**
   - **Unconditional Global Third-Derivative Theorem (`T'''(x) < 0` for ALL `x > 0`):**
     Using ONLY existing Module 102 Bessel/Riccati identities and `BesselDeriv.hasDerivAt_I1`,
     defines `B(x) = W(x)/x = T''(x)`, `H(x) = T(x) B(x) + U(x)² - 1`, and integrating factor
     `μ(x) = (x I₁(x))²`; proves `B' = -2 H / x`, `H' = 3 U B - (2 T / x) H`, `μ' = (2 T / x) μ`,
     hence `(μ H)' = 3 μ U B > 0` on `(0, ∞)`. Since `H > -1` and `μ → 0` at `0⁺`, proves
     `μ H > 0 ⇒ H > 0 ⇒ T'''(x) = -2 H(x) / x < 0` globally for every `x > 0`!
   - Proves global strict antitonicity on `(0, ∞)` of `T''(x)`, `eqAlignmentU1Curv r`,
     open-loop compliance `M_0(r, K) = (eqAlignmentU1Slope r K)⁻¹`, and open-loop normalized
     curvature `C_0(r, K) = eqAlignmentU1Curv r K / (2 (eqAlignmentU1Slope r K)³)`, plus the
     general conditional derivative law `C_0'(K) = (f t - 3 b²) / (2 f⁴) < 0` for arbitrary
     non-Abelian constitutive jets (showing `t ≤ 0` suffices).

3. **Part 3 (`normalized_curvature_excess_identity_and_cliff_ordering_law`, `.mathematics`):**
   - Exact algebraic normalization law:
     `curvatureExcessAmp f p b / (2 * (f * linBondCoeff f p)²) = (b / (2 f³)) * linGainCoeff f p = C_0 · Γ`;
   - Exact cross-regime cliff-approach ordering (`M_0`, `Γ`, `C_0`, `C_0 Γ`, and raw `curvatureExcessAmp`)
     under explicit sufficient hypotheses, PLUS the explicit constant-`Γ = 2` counterexample at `p = f / 2`
     proving `0 < p < f` alone does not enforce monotone feedback.

4. **Part 4 (`canonical_living_wall_cliff_approach_monotone_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Reuses Module 103's irreducible `LivingComplianceTwoCurvatureBridgePackage S P` over Module 79's
     `TwoStageLivingUnquenchedSlabPackage S` (zero new fields, zero dead fields), wiring
     `P.h_eq_WallU1Unq` directly to the exact 3-step cliff-approach chain across
     `B.K_neg < P.KWallU1Unq < B.K_pos < B.K_pos2` for every conditional feedback `0 < p < f(B.K_neg)`.

5. **Part 5 (`canonical_physical_alignment_multiregime_cliff_witness`, `.rooted`, `eft_interface_bridged`):**
   - Constructive non-vacuous witness instantiating Part 4 on Module 79's canonical unquenched 5D
     living slab (`r_4D = 5, r_5D = 7, cW = 199/260`) at `(K_W/2, K_W, 3K_W/2, 7K_W/4)` with
     `p = f(K_W/2) / 2`, certifying via Module 72's Amos sandwich that ALL FOUR alignments lie
     strictly in `(0, 1)` AND satisfy the full 3-step strict cliff-approach ordering chain.
-/

namespace Foundation.Rung2.LivingPatiSalamParityObstructionAndCliffAmplificationLaw

open scoped BigOperators Topology
open Filter
open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
open Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
open Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
open Foundation.Rung2.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess

noncomputable section

/-! ##########################################################################################
    PART 1 — PATI–SALAM LINEAR ELIMINATION & ROBUST INTEGER PARITY OBSTRUCTION
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1PatiSalamEliminationAndParity

/-- 1-loop 3-stage downward RG evolution (`τ = ln(μ_hi / μ_lo) / (2π) ≥ 0`) of the
    6-flavor SM inverse couplings `(I_1_GUT, I_2_L, I_3_c)` at `M_Z` from Pati–Salam UV
    couplings `(A_4, A_L, A_R)` with Pati–Salam betas `(b_4, b_L, b_R)`, intermediate
    SM+hyperfermion betas `(24/5, -2, -7)`, and low-energy SM betas `(41/10, -19/6, -7)`. -/
def ps1LoopA1AtMZ (A4 AR b4 bR τb τi τ3 : ℝ) : ℝ :=
  (3 / 5) * (AR + bR * τb) + (2 / 5) * (A4 + b4 * τb) + (24 / 5) * τi + (41 / 10) * τ3

def ps1LoopA2AtMZ (AL bL τb τi τ3 : ℝ) : ℝ :=
  (AL + bL * τb) + (-2 : ℝ) * τi + (-(19 / 6 : ℝ)) * τ3

def ps1LoopA3AtMZ (A4 b4 τb τi τ3 : ℝ) : ℝ :=
  (A4 + b4 * τb) + (-7 : ℝ) * τi + (-7 : ℝ) * τ3

/-- Electromagnetic inverse coupling `I_EM = (5/3) I_1_GUT + I_2_L` at `M_Z`. -/
def ps1LoopIEMAtMZ (A4 AL AR b4 bL bR τb τi τ3 : ℝ) : ℝ :=
  (5 / 3) * ps1LoopA1AtMZ A4 AR b4 bR τb τi τ3 + ps1LoopA2AtMZ AL bL τb τi τ3

/-- Electroweak linear elimination invariant `E = I_EM(M_Z) - 2 I_L(M_Z) = (5/3) I_1 - I_2`. -/
def ps1LoopElimAtMZ (A4 AL AR b4 bL bR τb τi τ3 : ℝ) : ℝ :=
  ps1LoopIEMAtMZ A4 AL AR b4 bL bR τb τi τ3 - 2 * ps1LoopA2AtMZ AL bL τb τi τ3

/-- Exact integer parity midpoint obstruction on an equal-step `(N_L, N_R)` lattice. -/
theorem integer_parity_midpoint_obstruction (l r s j : ℤ) (Δ a d : ℝ) (hΔ : 0 < Δ)
    (hs : |(a + Δ * ((l + r : ℤ) : ℝ)) - (a + Δ * (s : ℝ))| < Δ) :
    l + r = s ∧
    (r - l) % 2 = s % 2 ∧
    Δ ≤ |(d + Δ * ((r - l : ℤ) : ℝ)) - (d + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| := by
  have hlr_eq : l + r = s := by
    have hdiff : |(a + Δ * ((l + r : ℤ) : ℝ)) - (a + Δ * (s : ℝ))| =
        Δ * |(((l + r - s : ℤ) : ℝ))| := by
      have hfac : (a + Δ * ((l + r : ℤ) : ℝ)) - (a + Δ * (s : ℝ)) =
          Δ * (((l + r - s : ℤ) : ℝ)) := by
        push_cast; ring
      rw [hfac, abs_mul, abs_of_pos hΔ]
    rw [hdiff] at hs
    have habs_lt1 : |(((l + r - s : ℤ) : ℝ))| < 1 := by nlinarith
    have hcast_lt : ((|l + r - s| : ℤ) : ℝ) < (1 : ℤ) := by
      simpa [Int.cast_abs] using habs_lt1
    have hint_lt : |l + r - s| < 1 := by exact_mod_cast hcast_lt
    have hbounds := abs_lt.mp hint_lt
    omega
  have hpar : (r - l) % 2 = s % 2 := by omega
  have hmid : Δ ≤ |(d + Δ * ((r - l : ℤ) : ℝ)) - (d + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| := by
    have hfac : (d + Δ * ((r - l : ℤ) : ℝ)) - (d + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)) =
        Δ * ((((r - l) - (s + 2 * j + 1) : ℤ) : ℝ)) := by
      push_cast; ring
    rw [hfac, abs_mul, abs_of_pos hΔ]
    have hne : (r - l) - (s + 2 * j + 1) ≠ 0 := by omega
    have habs_ge1_int : (1 : ℤ) ≤ |(r - l) - (s + 2 * j + 1)| := by
      rcases lt_or_gt_of_ne hne with hneg | hpos
      · rw [abs_of_neg hneg]; omega
      · rw [abs_of_pos hpos]; omega
    have habs_ge1 : (1 : ℝ) ≤ |(((r - l) - (s + 2 * j + 1) : ℤ) : ℝ)| := by
      have hcast : ((1 : ℤ) : ℝ) ≤ ((|(r - l) - (s + 2 * j + 1)| : ℤ) : ℝ) := by
        exact_mod_cast habs_ge1_int
      simpa [Int.cast_abs] using hcast
    nlinarith
  exact ⟨hlr_eq, hpar, hmid⟩

/-- Robust triangle-inequality affine-error corollary for nonuniform measured MC anchors
    `A_L = a_L + Δ l + ε_L`, `A_R = a_R + Δ r + ε_R` (`|ε_L| ≤ e_L, |ε_R| ≤ e_R`). -/
theorem robust_affine_parity_exclusion
    (l r s j : ℤ) (Δ aL aR εL εR eL eR S_targ D_targ wS wD : ℝ) (hΔ : 0 < Δ)
    (hεL : |εL| ≤ eL) (hεR : |εR| ≤ eR)
    (hsum_band : wS + |S_targ - ((aL + aR) + Δ * (s : ℝ))| + (eL + eR) < Δ)
    (hdiff_band : wD + |D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| + (eL + eR) < Δ)
    (hAL_AR_sum : |(aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - S_targ| ≤ wS)
    (hAL_AR_diff : |(aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ| ≤ wD) : False := by
  have hS_aff : |((aL + aR) + Δ * ((l + r : ℤ) : ℝ)) - ((aL + aR) + Δ * (s : ℝ))| < Δ := by
    have hsplit : ((aL + aR) + Δ * ((l + r : ℤ) : ℝ)) - ((aL + aR) + Δ * (s : ℝ)) =
        (((aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - S_targ) +
          (S_targ - ((aL + aR) + Δ * (s : ℝ)))) - (εL + εR) := by
      push_cast; ring
    rw [hsplit]
    have h1 := abs_sub_le
      (((aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - S_targ) +
        (S_targ - ((aL + aR) + Δ * (s : ℝ)))) 0 (εL + εR)
    have h2 := abs_add_le
      ((aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - S_targ)
      (S_targ - ((aL + aR) + Δ * (s : ℝ)))
    have h3 := abs_add_le εL εR
    simp only [sub_zero, zero_sub, abs_neg] at h1
    linarith
  have hpar := integer_parity_midpoint_obstruction l r s j Δ (aL + aR) (aR - aL) hΔ hS_aff
  have hD_aff : |((aR - aL) + Δ * ((r - l : ℤ) : ℝ)) -
      ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| < Δ := by
    have hsplit : ((aR - aL) + Δ * ((r - l : ℤ) : ℝ)) -
        ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)) =
        (((aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ) +
          (D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)))) - (εR - εL) := by
      push_cast; ring
    rw [hsplit]
    have h1 := abs_sub_le
      (((aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ) +
        (D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)))) 0 (εR - εL)
    have h2 := abs_add_le
      ((aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ)
      (D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)))
    have h3 := abs_sub εR εL
    simp only [sub_zero, zero_sub, abs_neg] at h1
    linarith
  linarith [hpar.2.2]

/-- **Part 1 Headline Theorem (`.mathematics`):**
Proves (1) exact 1-loop 3-stage Pati–Salam elimination identity for `I_EM(M_Z) - 2 I_L(M_Z)`
and the stronger `A_4`-eliminating color-subtracted identity `E - (2/3) I_3`; (2) exact equal-weak
specializations for `PS_chiR` (`b = (-31/3, -2, -4/3)`) and `PS_chiL_chiR` (`b = (-10, -4/3, -4/3)`),
including the exact `+(4/9) τ_b` model shift and `+(2/3) τ_b` asymmetric weak-beta shift;
(3) exact integer parity midpoint obstruction; and (4) robust affine-error exclusion corollary for
measured nonuniform MC anchors. -/
theorem patisalam_linear_elimination_and_robust_parity_obstruction_law :
    (∀ A4 AL AR b4 bL bR τb τi τ3 : ℝ,
      ps1LoopElimAtMZ A4 AL AR b4 bL bR τb τi τ3 =
        (AR - AL) + (2 / 3) * A4 + ((2 / 3) * b4 + bR - bL) * τb + 10 * (τi + τ3) ∧
      ps1LoopElimAtMZ A4 AL AR b4 bL bR τb τi τ3 - (2 / 3) * ps1LoopA3AtMZ A4 b4 τb τi τ3 =
        (AR - AL) + (bR - bL) * τb + (44 / 3) * (τi + τ3)) ∧
    (∀ A4 A2 τb τi τ3 : ℝ,
      ps1LoopElimAtMZ A4 A2 A2 (-(31 / 3)) (-2) (-(4 / 3)) τb τi τ3 =
        (2 / 3) * A4 - (56 / 9) * τb + 10 * (τi + τ3) ∧
      ps1LoopElimAtMZ A4 A2 A2 (-10) (-(4 / 3)) (-(4 / 3)) τb τi τ3 =
        (2 / 3) * A4 - (20 / 3) * τb + 10 * (τi + τ3) ∧
      ps1LoopElimAtMZ A4 A2 A2 (-(31 / 3)) (-2) (-(4 / 3)) τb τi τ3 -
        ps1LoopElimAtMZ A4 A2 A2 (-10) (-(4 / 3)) (-(4 / 3)) τb τi τ3 = (4 / 9) * τb ∧
      ps1LoopElimAtMZ A4 A2 A2 (-(31 / 3)) (-2) (-(4 / 3)) τb τi τ3 -
        ps1LoopElimAtMZ A4 A2 A2 (-(31 / 3)) (-2) (-2) τb τi τ3 = (2 / 3) * τb) ∧
    (∀ (l r s j : ℤ) (Δ a d : ℝ), 0 < Δ →
      |(a + Δ * ((l + r : ℤ) : ℝ)) - (a + Δ * (s : ℝ))| < Δ →
      l + r = s ∧ (r - l) % 2 = s % 2 ∧
        Δ ≤ |(d + Δ * ((r - l : ℤ) : ℝ)) - (d + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))|) ∧
    (∀ (l r s j : ℤ) (Δ aL aR εL εR eL eR S_targ D_targ wS wD : ℝ), 0 < Δ →
      |εL| ≤ eL → |εR| ≤ eR →
      wS + |S_targ - ((aL + aR) + Δ * (s : ℝ))| + (eL + eR) < Δ →
      wD + |D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| + (eL + eR) < Δ →
      |(aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - S_targ| ≤ wS →
      |(aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ| ≤ wD → False) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro A4 AL AR b4 bL bR τb τi τ3
    unfold ps1LoopElimAtMZ ps1LoopIEMAtMZ ps1LoopA1AtMZ ps1LoopA2AtMZ ps1LoopA3AtMZ
    constructor <;> ring
  · intro A4 A2 τb τi τ3
    unfold ps1LoopElimAtMZ ps1LoopIEMAtMZ ps1LoopA1AtMZ ps1LoopA2AtMZ
    refine ⟨by ring, by ring, by ring, by ring⟩
  · intro l r s j Δ a d hΔ hs
    exact integer_parity_midpoint_obstruction l r s j Δ a d hΔ hs
  · intro l r s j Δ aL aR εL εR eL eR S_targ D_targ wS wD hΔ hεL hεR hs hd h1 h2
    exact robust_affine_parity_exclusion l r s j Δ aL aR εL εR eL eR S_targ D_targ wS wD
      hΔ hεL hεR hs hd h1 h2

end Part1PatiSalamEliminationAndParity

/-! ##########################################################################################
    PART 2 — GLOBAL ABELIAN THIRD-DERIVATIVE NEGATIVITY (`T''' < 0`) & MONOTONE COMPLIANCE
    (`root := .mathematics`)
    ########################################################################################## -/

section Part2AbelianThirdDerivativeAndMonotonicity

/-- Exact second derivative `B(x) = T''(x) = W(x) / x` of `T(x) = x / R_U1(x)`. -/
def invResponseU1B (x : ℝ) : ℝ := invResponseU1W x / x

/-- Auxiliary Riccati invariant `H(x) = T(x) B(x) + U(x)² - 1`, satisfying `T'''(x) = -2 H(x) / x`. -/
def invResponseU1H (x : ℝ) : ℝ :=
  invResponseU1 x * invResponseU1B x + invResponseU1Deriv x ^ 2 - 1

/-- Exact third derivative `T'''(x) = -2 H(x) / x`. -/
def invResponseU1ThirdDeriv (x : ℝ) : ℝ := -2 * invResponseU1H x / x

/-- Integrating factor `μ(x) = (x I₁(x))²`, satisfying `μ'(x) = (2 T(x) / x) μ(x)` and `μ(0) = 0`. -/
def invResponseU1Mu (x : ℝ) : ℝ := (x * I1 x) ^ 2

/-- Equilibrium-alignment slope `f_U1(r, K) = (2 / r) U(K)` and curvature `b_U1(r, K) = (2 / r) B(K)`. -/
def eqAlignmentU1Slope (r K : ℝ) : ℝ := (2 / r) * invResponseU1Deriv K
def eqAlignmentU1Curv (r K : ℝ) : ℝ := (2 / r) * invResponseU1B K
def eqAlignmentU1ThirdDeriv (r K : ℝ) : ℝ := (2 / r) * invResponseU1ThirdDeriv K

/-- Open-loop compliance `M_0(r, K) = 1 / f_U1(r, K)` and open-loop normalized curvature
    `C_0(r, K) = b_U1(r, K) / (2 f_U1(r, K)³)`. -/
def openLoopComplianceU1 (r K : ℝ) : ℝ := (eqAlignmentU1Slope r K)⁻¹
def openLoopNormCurvU1 (r K : ℝ) : ℝ :=
  eqAlignmentU1Curv r K / (2 * eqAlignmentU1Slope r K ^ 3)

/-- Exact derivative `HasDerivAt invResponseU1B (invResponseU1ThirdDeriv x) x` for `x > 0`. -/
theorem hasDerivAt_invResponseU1B {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1B (invResponseU1ThirdDeriv x) x := by
  have hW := hasDerivAt_invResponseU1W hx
  have hdiv := hW.div (hasDerivAt_id x) hx.ne'
  convert hdiv using 1
  unfold invResponseU1ThirdDeriv invResponseU1H invResponseU1B
  simp only [id_eq]
  field_simp [hx.ne']
  ring

/-- Exact derivative `HasDerivAt invResponseU1H (3 U B - (2 T / x) H) x` for `x > 0`. -/
theorem hasDerivAt_invResponseU1H {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1H
      (3 * invResponseU1Deriv x * invResponseU1B x -
        (2 * invResponseU1 x / x) * invResponseU1H x) x := by
  have hT := (hasDerivAt_invResponseU1_and_bounds hx).1
  have hU := hasDerivAt_invResponseU1Deriv hx
  have hB := hasDerivAt_invResponseU1B hx
  have hTB := hT.mul hB
  have hU2 : HasDerivAt (fun t => invResponseU1Deriv t ^ 2)
      (2 * invResponseU1Deriv x * invResponseU1B x) x := by
    have hp := hU.pow 2
    convert hp using 1
    unfold invResponseU1B
    ring
  have hsum := (hTB.add hU2).sub_const 1
  convert hsum using 1
  unfold invResponseU1ThirdDeriv
  field_simp [hx.ne']
  ring

/-- Exact derivative `HasDerivAt invResponseU1Mu ((2 T / x) * μ) x` for `x > 0`. -/
theorem hasDerivAt_invResponseU1Mu {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1Mu ((2 * invResponseU1 x / x) * invResponseU1Mu x) x := by
  have hI1 := hasDerivAt_I1 x hx.ne'
  have hxI1 : HasDerivAt (fun t => t * I1 t) (x * I0 x) x := by
    have hmul := (hasDerivAt_id x).mul hI1
    convert hmul using 1
    simp only [id_eq]
    field_simp [hx.ne']
    ring
  have hsq : HasDerivAt invResponseU1Mu (2 * (x * I1 x) * (x * I0 x)) x := by
    have hp := hxI1.pow 2
    convert hp using 1
    ring
  convert hsq using 1
  have hI1pos : 0 < I1 x := I1_pos x hx
  have hI0pos : 0 < I0 x := I0_pos x
  unfold invResponseU1 invResponseU1Mu
  rw [R_U1_eq_R0]
  unfold R0
  field_simp [hx.ne', hI1pos.ne', hI0pos.ne']

/-- Exact integrating-factor derivative `(μ H)' = 3 μ U B > 0` for all `x > 0`. -/
theorem hasDerivAt_mu_mul_H {x : ℝ} (hx : 0 < x) :
    HasDerivAt (fun t => invResponseU1Mu t * invResponseU1H t)
      (3 * invResponseU1Mu x * invResponseU1Deriv x * invResponseU1B x) x := by
  have hmul := (hasDerivAt_invResponseU1Mu hx).mul (hasDerivAt_invResponseU1H hx)
  convert hmul using 1
  ring

/-- **Global Kernel-Certified Positivity `H(x) > 0` for ALL `x > 0`:**
    `(μ H)' = 3 μ U B > 0` on `(0, ∞)`, `H > -1` everywhere on `(0, ∞)`, and `μ(t) → 0` as `t → 0⁺`,
    so `μ(x) H(x) > 0` and hence `H(x) > 0` for every `x > 0`. -/
theorem invResponseU1H_pos {x : ℝ} (hx : 0 < x) : 0 < invResponseU1H x := by
  have hmu_pos : ∀ t, 0 < t → 0 < invResponseU1Mu t := fun t ht =>
    sq_pos_of_pos (mul_pos ht (I1_pos t ht))
  have hH_gt_neg1 : ∀ t, 0 < t → -1 < invResponseU1H t := by
    intro t ht
    have hTpos : 0 < invResponseU1 t := by linarith [invResponseU1_gt_two ht]
    have hBpos : 0 < invResponseU1B t := div_pos (invResponseU1W_pos ht) ht
    have hU2 : 0 ≤ invResponseU1Deriv t ^ 2 := sq_nonneg _
    unfold invResponseU1H
    nlinarith
  have hmono : StrictMonoOn (fun t => invResponseU1Mu t * invResponseU1H t) (Set.Ioi 0) := by
    apply strictMonoOn_of_deriv_pos (convex_Ioi (0 : ℝ))
    · exact fun t ht => (hasDerivAt_mu_mul_H ht).continuousAt.continuousWithinAt
    · intro t ht
      have ht' : 0 < t := by simpa [interior_Ioi] using ht
      rw [(hasDerivAt_mu_mul_H ht').deriv]
      have hUpos : 0 < invResponseU1Deriv t := (hasDerivAt_invResponseU1_and_bounds ht').2.1
      have hBpos : 0 < invResponseU1B t := div_pos (invResponseU1W_pos ht') ht'
      exact mul_pos (mul_pos (mul_pos (by norm_num) (hmu_pos t ht')) hUpos) hBpos
  have hmuH_pos : 0 < invResponseU1Mu x * invResponseU1H x := by
    by_contra hle
    push Not at hle
    set c : ℝ := x / 2
    have hc_pos : 0 < c := by dsimp [c]; linarith
    have hc_lt : c < x := by dsimp [c]; linarith
    have hmc_lt : invResponseU1Mu c * invResponseU1H c < invResponseU1Mu x * invResponseU1H x :=
      hmono hc_pos hx hc_lt
    set δ : ℝ := -(invResponseU1Mu c * invResponseU1H c)
    have hδ_pos : 0 < δ := by dsimp [δ]; linarith
    -- Continuity of μ at 0 gives μ(t) → 0 as t → 0⁺
    have hmu_cont : Continuous invResponseU1Mu := by
      unfold invResponseU1Mu
      exact (continuous_id.mul continuous_I1).pow 2
    have hmu_zero : invResponseU1Mu 0 = 0 := by
      unfold invResponseU1Mu; simp
    have hmu_tend : Tendsto invResponseU1Mu (𝓝[>] (0 : ℝ)) (𝓝 0) := by
      have h0 : Tendsto invResponseU1Mu (𝓝[>] (0 : ℝ)) (𝓝 (invResponseU1Mu 0)) :=
        hmu_cont.continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      rwa [hmu_zero] at h0
    have hev_small : ∀ᶠ t in 𝓝[>] (0 : ℝ), invResponseU1Mu t < δ :=
      hmu_tend.eventually (Iio_mem_nhds hδ_pos)
    have hev_Ioo : ∀ᶠ t in 𝓝[>] (0 : ℝ), t ∈ Set.Ioo (0 : ℝ) c :=
      Ioo_mem_nhdsGT hc_pos
    obtain ⟨t, ht_small, ht_Ioo⟩ := (hev_small.and hev_Ioo).exists
    have ht_pos : 0 < t := ht_Ioo.1
    have ht_lt_c : t < c := ht_Ioo.2
    have hle_mc : invResponseU1Mu t * invResponseU1H t < -δ := by
      have := hmono ht_pos hc_pos ht_lt_c
      dsimp [δ]; linarith
    have hgt_negmu : -invResponseU1Mu t < invResponseU1Mu t * invResponseU1H t := by
      have h1 := hH_gt_neg1 t ht_pos
      have h2 := hmu_pos t ht_pos
      nlinarith
    linarith
  have hmx : 0 < invResponseU1Mu x := hmu_pos x hx
  nlinarith

/-- **Global Third-Derivative Negativity `T'''(x) < 0` for ALL `x > 0`.** -/
theorem invResponseU1ThirdDeriv_neg {x : ℝ} (hx : 0 < x) : invResponseU1ThirdDeriv x < 0 := by
  unfold invResponseU1ThirdDeriv
  have hH := invResponseU1H_pos hx
  exact div_neg_of_neg_of_pos (by linarith) hx

/-- `B(x) = T''(x)` is globally strictly decreasing on `(0, ∞)`. -/
theorem invResponseU1B_strictAntiOn : StrictAntiOn invResponseU1B (Set.Ioi 0) := by
  apply strictAntiOn_of_deriv_neg (convex_Ioi (0 : ℝ))
  · exact fun t ht => (hasDerivAt_invResponseU1B ht).continuousAt.continuousWithinAt
  · intro t ht
    have ht' : 0 < t := by simpa [interior_Ioi] using ht
    rw [(hasDerivAt_invResponseU1B ht').deriv]
    exact invResponseU1ThirdDeriv_neg ht'

/-- `U(x) = T'(x)` is globally strictly increasing on `(0, ∞)`. -/
theorem invResponseU1Deriv_strictMonoOn : StrictMonoOn invResponseU1Deriv (Set.Ioi 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ioi (0 : ℝ))
  · exact fun t ht => (hasDerivAt_invResponseU1Deriv ht).continuousAt.continuousWithinAt
  · intro t ht
    have ht' : 0 < t := by simpa [interior_Ioi] using ht
    rw [(hasDerivAt_invResponseU1Deriv ht').deriv]
    exact div_pos (invResponseU1W_pos ht') ht'

/-- **Part 2 Headline Theorem (`.mathematics`):**
Proves globally for all `x > 0` and `r > 0`:
(1) `HasDerivAt invResponseU1B (invResponseU1ThirdDeriv x) x`, `invResponseU1ThirdDeriv x < 0`,
    and `eqAlignmentU1ThirdDeriv r x < 0`;
(2) global strict monotonicity of `eqAlignmentU1Slope r` and global strict antitonicity of
    `invResponseU1B`, `eqAlignmentU1Curv r`, open-loop compliance `openLoopComplianceU1 r`, and
    open-loop normalized curvature `openLoopNormCurvU1 r` on `(0, ∞)`;
(3) general conditional derivative law for arbitrary smooth constitutive jets
    `HasDerivAt (fun x => b x / (2 f x ^ 3)) ((f x * t x - 3 * b x ^ 2) / (2 * f x ^ 4)) x`,
    strictly negative whenever `f x > 0` and `f x * t x < 3 * b x ^ 2` (in particular whenever
    `f x > 0, b x > 0, t x ≤ 0`). -/
theorem abelian_global_third_derivative_negativity_and_monotone_compliance_law :
    (∀ x : ℝ, 0 < x →
      HasDerivAt invResponseU1B (invResponseU1ThirdDeriv x) x ∧
      0 < invResponseU1H x ∧
      invResponseU1ThirdDeriv x < 0) ∧
    (StrictAntiOn invResponseU1B (Set.Ioi 0) ∧
      StrictMonoOn invResponseU1Deriv (Set.Ioi 0)) ∧
    (∀ r : ℝ, 0 < r →
      (∀ x : ℝ, 0 < x → eqAlignmentU1ThirdDeriv r x < 0) ∧
      StrictMonoOn (eqAlignmentU1Slope r) (Set.Ioi 0) ∧
      StrictAntiOn (eqAlignmentU1Curv r) (Set.Ioi 0) ∧
      StrictAntiOn (openLoopComplianceU1 r) (Set.Ioi 0) ∧
      StrictAntiOn (openLoopNormCurvU1 r) (Set.Ioi 0)) ∧
    (∀ (f b t : ℝ → ℝ) (x : ℝ),
      HasDerivAt f (b x) x → HasDerivAt b (t x) x → 0 < f x →
      HasDerivAt (fun y => b y / (2 * f y ^ 3))
        ((f x * t x - 3 * b x ^ 2) / (2 * f x ^ 4)) x ∧
      (f x * t x < 3 * b x ^ 2 → (f x * t x - 3 * b x ^ 2) / (2 * f x ^ 4) < 0) ∧
      (0 < b x → t x ≤ 0 → (f x * t x - 3 * b x ^ 2) / (2 * f x ^ 4) < 0)) := by
  refine ⟨?_, ⟨invResponseU1B_strictAntiOn, invResponseU1Deriv_strictMonoOn⟩, ?_, ?_⟩
  · intro x hx
    exact ⟨hasDerivAt_invResponseU1B hx, invResponseU1H_pos hx, invResponseU1ThirdDeriv_neg hx⟩
  · intro r hr
    have h2r : 0 < 2 / r := div_pos two_pos hr
    refine ⟨?_, ?_, ?_, ?_, ?_⟩
    · intro x hx
      unfold eqAlignmentU1ThirdDeriv
      exact mul_neg_of_pos_of_neg h2r (invResponseU1ThirdDeriv_neg hx)
    · intro x hx y hy hxy
      unfold eqAlignmentU1Slope
      exact mul_lt_mul_of_pos_left (invResponseU1Deriv_strictMonoOn hx hy hxy) h2r
    · intro x hx y hy hxy
      unfold eqAlignmentU1Curv
      exact mul_lt_mul_of_pos_left (invResponseU1B_strictAntiOn hx hy hxy) h2r
    · intro x hx y hy hxy
      unfold openLoopComplianceU1 eqAlignmentU1Slope
      have hfx : 0 < (2 / r) * invResponseU1Deriv x :=
        mul_pos h2r (hasDerivAt_invResponseU1_and_bounds hx).2.1
      have hlt : (2 / r) * invResponseU1Deriv x < (2 / r) * invResponseU1Deriv y :=
        mul_lt_mul_of_pos_left (invResponseU1Deriv_strictMonoOn hx hy hxy) h2r
      exact inv_strictAnti₀ hfx hlt
    · intro x hx y hy hxy
      unfold openLoopNormCurvU1 eqAlignmentU1Curv eqAlignmentU1Slope
      have hfx : 0 < (2 / r) * invResponseU1Deriv x :=
        mul_pos h2r (hasDerivAt_invResponseU1_and_bounds hx).2.1
      have hfy : 0 < (2 / r) * invResponseU1Deriv y :=
        mul_pos h2r (hasDerivAt_invResponseU1_and_bounds hy).2.1
      have hby : 0 < (2 / r) * invResponseU1B y :=
        mul_pos h2r (div_pos (invResponseU1W_pos hy) hy)
      have hf_lt : (2 / r) * invResponseU1Deriv x < (2 / r) * invResponseU1Deriv y :=
        mul_lt_mul_of_pos_left (invResponseU1Deriv_strictMonoOn hx hy hxy) h2r
      have hb_lt : (2 / r) * invResponseU1B y < (2 / r) * invResponseU1B x :=
        mul_lt_mul_of_pos_left (invResponseU1B_strictAntiOn hx hy hxy) h2r
      have hf3_lt : ((2 / r) * invResponseU1Deriv x) ^ 3 < ((2 / r) * invResponseU1Deriv y) ^ 3 :=
        pow_lt_pow_left₀ hf_lt hfx.le (by norm_num)
      have hden_x : 0 < 2 * ((2 / r) * invResponseU1Deriv x) ^ 3 := by positivity
      have hden_y : 0 < 2 * ((2 / r) * invResponseU1Deriv y) ^ 3 := by positivity
      rw [div_lt_div_iff₀ hden_y hden_x]
      nlinarith
  · intro f b t x hdf hdb hf
    have hden_ne : 2 * f x ^ 3 ≠ 0 := by positivity
    have hden_d : HasDerivAt (fun y => 2 * f y ^ 3) (6 * f x ^ 2 * b x) x := by
      have hp := (hdf.pow 3).const_mul 2
      convert hp using 1; ring
    have hquot : HasDerivAt (fun y => b y / (2 * f y ^ 3))
        ((f x * t x - 3 * b x ^ 2) / (2 * f x ^ 4)) x := by
      have hd := hdb.div hden_d hden_ne
      convert hd using 1
      field_simp [hf.ne']
      ring
    refine ⟨hquot, ?_, ?_⟩
    · intro hcond
      exact div_neg_of_neg_of_pos (by linarith) (by positivity)
    · intro hb ht
      have hft : f x * t x ≤ 0 := mul_nonpos_of_nonneg_of_nonpos hf.le ht
      have hb2 : 0 < b x ^ 2 := sq_pos_of_pos hb
      exact div_neg_of_neg_of_pos (by linarith) (by positivity)

end Part2AbelianThirdDerivativeAndMonotonicity

/-! ##########################################################################################
    PART 3 — NORMALIZED CURVATURE-EXCESS IDENTITY & CROSS-REGIME CLIFF ORDERING
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3NormalizedCurvatureExcessAndCliffOrdering

/-- Open-loop normalized curvature coefficient `C_0(f, b) = b / (2 f³)`. -/
def normCurvCoeff (f b : ℝ) : ℝ := b / (2 * f ^ 3)

/-- Closed-loop normalized curvature-excess factor `N(f, p, b) = C_0(f, b) * Γ(f, p)`. -/
def closedNormExcess (f p b : ℝ) : ℝ := normCurvCoeff f b * linGainCoeff f p

/-- **Part 3 Headline Theorem (`.mathematics`):**
Proves:
(1) exact leading-order normalization identity
    `curvatureExcessAmp f p b / (2 * (f * linBondCoeff f p)²) = C_0(f, b) * Γ(f, p)` for `0 < p < f`;
(2) exact cross-regime cliff-approach ordering under `0 < p_n < f_n < f_f`, `0 < p_f < f_f`,
    `0 < b_f ≤ b_n`, `p_f f_n ≤ p_n f_f`:
    `M_{0,f} < M_{0,n}`, `Γ_f ≤ Γ_n`, `C_{0,f} < C_{0,n}`, `(C_0 Γ)_f < (C_0 Γ)_n`,
    with strict `Γ_f < Γ_n` when `p_f f_n < p_n f_f` and strict raw excess
    `curvatureExcessAmp f_f p_f b_f < curvatureExcessAmp f_n p_n b_n` when `p_f ≤ p_n`;
(3) explicit constant-`Γ = 2` counterexample (`p = f / 2`) proving `0 < p < f` alone does not
    guarantee monotone feedback gain. -/
theorem normalized_curvature_excess_identity_and_cliff_ordering_law :
    (∀ f p b : ℝ, 0 < p → p < f →
      curvatureExcessAmp f p b / (2 * (f * linBondCoeff f p) ^ 2) = closedNormExcess f p b) ∧
    (∀ fn ff pn pf bn bf : ℝ,
      0 < pn → pn < fn → fn < ff → 0 < pf → pf < ff →
      0 < bf → bf ≤ bn → pf * fn ≤ pn * ff →
      ff⁻¹ < fn⁻¹ ∧
      linGainCoeff ff pf ≤ linGainCoeff fn pn ∧
      normCurvCoeff ff bf < normCurvCoeff fn bn ∧
      closedNormExcess ff pf bf < closedNormExcess fn pn bn ∧
      (pf * fn < pn * ff → linGainCoeff ff pf < linGainCoeff fn pn) ∧
      (pf ≤ pn → curvatureExcessAmp ff pf bf < curvatureExcessAmp fn pn bn)) ∧
    (∀ f1 f2 : ℝ, 0 < f1 → 0 < f2 →
      linGainCoeff f1 (f1 / 2) = 2 ∧ linGainCoeff f2 (f2 / 2) = 2) := by
  refine ⟨?_, ?_, ?_⟩
  · intro f p b hp hpf
    have hf : 0 < f := lt_trans hp hpf
    have hD : 0 < f - p := by linarith
    unfold curvatureExcessAmp closedNormExcess normCurvCoeff linBondCoeff linGainCoeff
    field_simp [hf.ne', hp.ne', hD.ne']
  · intro fn ff pn pf bn bf hpn hpn_fn hfn_ff hpf hpf_ff hbf hbf_bn hcross
    have hfn : 0 < fn := lt_trans hpn hpn_fn
    have hff : 0 < ff := lt_trans hfn hfn_ff
    have hDn : 0 < fn - pn := by linarith
    have hDf : 0 < ff - pf := by linarith
    have hM_lt : ff⁻¹ < fn⁻¹ := inv_strictAnti₀ hfn hfn_ff
    have hG_le : linGainCoeff ff pf ≤ linGainCoeff fn pn := by
      unfold linGainCoeff
      rw [div_le_div_iff₀ hDf hDn]
      nlinarith
    have hG_pos_f : 0 < linGainCoeff ff pf := div_pos hff hDf
    have hC_lt : normCurvCoeff ff bf < normCurvCoeff fn bn := by
      unfold normCurvCoeff
      have hfn3_lt : fn ^ 3 < ff ^ 3 := pow_lt_pow_left₀ hfn_ff hfn.le (by norm_num)
      have hden_n : 0 < 2 * fn ^ 3 := by positivity
      have hden_f : 0 < 2 * ff ^ 3 := by positivity
      rw [div_lt_div_iff₀ hden_f hden_n]
      nlinarith
    have hN_lt : closedNormExcess ff pf bf < closedNormExcess fn pn bn := by
      unfold closedNormExcess
      have hC_pos_n : 0 < normCurvCoeff fn bn := div_pos (lt_of_lt_of_le hbf hbf_bn) (by positivity)
      exact lt_of_lt_of_le (mul_lt_mul_of_pos_right hC_lt hG_pos_f)
        (mul_le_mul_of_nonneg_left hG_le hC_pos_n.le)
    refine ⟨hM_lt, hG_le, hC_lt, hN_lt, ?_, ?_⟩
    · intro hstrict
      unfold linGainCoeff
      rw [div_lt_div_iff₀ hDf hDn]
      nlinarith
    · intro hpf_le_pn
      unfold curvatureExcessAmp
      have hDn_lt_Df : fn - pn < ff - pf := by linarith
      have hD3_lt : (fn - pn) ^ 3 < (ff - pf) ^ 3 := pow_lt_pow_left₀ hDn_lt_Df hDn.le (by norm_num)
      have hp2_le : pf ^ 2 ≤ pn ^ 2 := by nlinarith
      have hnum_le : bf * pf ^ 2 ≤ bn * pn ^ 2 := by nlinarith
      have hnum_pos : 0 < bf * pf ^ 2 := mul_pos hbf (sq_pos_of_pos hpf)
      rw [div_lt_div_iff₀ (pow_pos hDf 3) (pow_pos hDn 3)]
      exact lt_of_le_of_lt
        (mul_le_mul_of_nonneg_right hnum_le (pow_pos hDn 3).le)
        (mul_lt_mul_of_pos_left hD3_lt (lt_of_lt_of_le hnum_pos hnum_le))
  · intro f1 f2 hf1 hf2
    have h1 : f1 - f1 / 2 ≠ 0 := by linarith
    have h2 : f2 - f2 / 2 ≠ 0 := by linarith
    unfold linGainCoeff
    constructor
    · field_simp [h1]; ring
    · field_simp [h2]; ring

end Part3NormalizedCurvatureExcessAndCliffOrdering

/-! ##########################################################################################
    PART 4 — IRREDUCIBLE `.rooted` MULTI-REGIME CLIFF-APPROACH BRIDGE (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedMultiRegimeCliffBridge

/-- Exact cliff-approach step predicate from `x < y` (where `x` is nearer the cliff `0⁺` than `y`)
    at fixed coordination `r > 0` and common conditional feedback `p > 0`: certifies strict ordering
    of slope `f`, curvature `b`, open-loop compliance `M_0`, feedback gain `Γ`, open-loop normalized
    curvature `C_0`, closed-loop normalized excess `C_0 Γ`, and raw quadratic excess `A_exc`. -/
def cliffStep (r p x y : ℝ) : Prop :=
  let fx := eqAlignmentU1Slope r x
  let fy := eqAlignmentU1Slope r y
  let bx := eqAlignmentU1Curv r x
  let by_ := eqAlignmentU1Curv r y
  0 < p ∧ p < fx ∧ fx < fy ∧ 0 < by_ ∧ by_ < bx ∧
  openLoopComplianceU1 r y < openLoopComplianceU1 r x ∧
  linGainCoeff fy p < linGainCoeff fx p ∧
  openLoopNormCurvU1 r y < openLoopNormCurvU1 r x ∧
  closedNormExcess fy p by_ < closedNormExcess fx p bx ∧
  curvatureExcessAmp fy p by_ < curvatureExcessAmp fx p bx

private lemma cliffStep_of_lt {r p x y : ℝ} (hr : 0 < r) (hx : 0 < x) (hxy : x < y)
    (hp : 0 < p) (hpx : p < eqAlignmentU1Slope r x) : cliffStep r p x y := by
  have hy : 0 < y := lt_trans hx hxy
  have h2 := abelian_global_third_derivative_negativity_and_monotone_compliance_law.2.2.1 r hr
  have hf_lt : eqAlignmentU1Slope r x < eqAlignmentU1Slope r y := h2.2.1 hx hy hxy
  have hb_lt : eqAlignmentU1Curv r y < eqAlignmentU1Curv r x := h2.2.2.1 hx hy hxy
  have hby_pos : 0 < eqAlignmentU1Curv r y :=
    mul_pos (div_pos two_pos hr) (div_pos (invResponseU1W_pos hy) hy)
  have hM_lt : openLoopComplianceU1 r y < openLoopComplianceU1 r x := h2.2.2.2.1 hx hy hxy
  have hC_lt : openLoopNormCurvU1 r y < openLoopNormCurvU1 r x := h2.2.2.2.2 hx hy hxy
  have hcross_strict : p * eqAlignmentU1Slope r x < p * eqAlignmentU1Slope r y :=
    mul_lt_mul_of_pos_left hf_lt hp
  have hord := normalized_curvature_excess_identity_and_cliff_ordering_law.2.1
    (eqAlignmentU1Slope r x) (eqAlignmentU1Slope r y) p p
    (eqAlignmentU1Curv r x) (eqAlignmentU1Curv r y)
    hp hpx hf_lt hp (lt_trans hpx hf_lt) hby_pos hb_lt.le hcross_strict.le
  exact ⟨hp, hpx, hf_lt, hby_pos, hb_lt, hM_lt, hord.2.2.2.2.1 hcross_strict,
    hC_lt, hord.2.2.2.1, hord.2.2.2.2.2 le_rfl⟩

/-- **Part 4 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Reuses Module 103's irreducible `LivingComplianceTwoCurvatureBridgePackage S P` over Module 79's
living unquenched `CliffordCLR` slab `P` (zero new fields, zero dead fields), wiring
Rung 0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`) and `P.h_eq_WallU1Unq` directly to:
(1) living wall/bulk/vertical ordering and exact equilibrium alignment `eqAlignmentU1 rW P.KWallU1Unq = cW`;
(2) exact 3-step multi-regime cliff-approach ordering chain
    `cliffStep rW p B.K_neg P.KWallU1Unq ∧ cliffStep rW p P.KWallU1Unq B.K_pos ∧ cliffStep rW p B.K_pos B.K_pos2`
    for every conditional local feedback `0 < p < eqAlignmentU1Slope rW B.K_neg`;
(3) exact normalized curvature-excess identity at every operating point in the chain. -/
theorem canonical_living_wall_cliff_approach_monotone_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingComplianceTwoCurvatureBridgePackage S P) :
    let rW : ℝ := (S.r_5D : ℝ) - 1
    let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
    (P.KWallU1Unq < P.KhBulkU1Unq ∧ P.KhBulkU1Unq < P.KvBulkU1Unq ∧
      eqAlignmentU1 rW P.KWallU1Unq = cW) ∧
    (∀ p : ℝ, 0 < p → p < eqAlignmentU1Slope rW B.K_neg →
      cliffStep rW p B.K_neg P.KWallU1Unq ∧
      cliffStep rW p P.KWallU1Unq B.K_pos ∧
      cliffStep rW p B.K_pos B.K_pos2 ∧
      curvatureExcessAmp (eqAlignmentU1Slope rW P.KWallU1Unq) p (eqAlignmentU1Curv rW P.KWallU1Unq) /
        (2 * (eqAlignmentU1Slope rW P.KWallU1Unq * linBondCoeff (eqAlignmentU1Slope rW P.KWallU1Unq) p) ^ 2) =
        closedNormExcess (eqAlignmentU1Slope rW P.KWallU1Unq) p (eqAlignmentU1Curv rW P.KWallU1Unq)) := by
  intro rW cW
  have h104 := canonical_living_wall_relaxation_and_curvature_excess_bridge S hr4 hr5 P B
  dsimp only at h104
  have hrW_pos : 0 < rW := by dsimp [rW]; rw [hr5]; norm_num
  refine ⟨⟨h104.1.1, h104.1.2.1, h104.1.2.2.1⟩, ?_⟩
  intro p hp hpn
  have hs1 := cliffStep_of_lt hrW_pos B.h_Kneg_pos B.h_Kneg_lt_Kw hp hpn
  have hpw : p < eqAlignmentU1Slope rW P.KWallU1Unq := lt_trans hpn hs1.2.2.1
  have hs2 := cliffStep_of_lt hrW_pos P.h_KWallU1Unq_pos B.h_Kw_lt_Kpos hp hpw
  have hpp : p < eqAlignmentU1Slope rW B.K_pos := lt_trans hpw hs2.2.2.1
  have hs3 := cliffStep_of_lt hrW_pos (lt_trans P.h_KWallU1Unq_pos B.h_Kw_lt_Kpos) B.h_Kpos_lt_Kpos2 hp hpp
  have hnid := normalized_curvature_excess_identity_and_cliff_ordering_law.1
    (eqAlignmentU1Slope rW P.KWallU1Unq) p (eqAlignmentU1Curv rW P.KWallU1Unq) hp hpw
  exact ⟨hs1, hs2, hs3, hnid⟩

end Part4RootedMultiRegimeCliffBridge

/-! ##########################################################################################
    PART 5 — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT MULTI-REGIME CLIFF WITNESS
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part5PhysicalAlignmentMultiRegimeWitness

/-- **Part 5 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructive non-vacuous witness instantiating Part 4 on Module 79's canonical unquenched
5D living slab (`r_4D = 5, r_5D = 7, cW = 199/260`) at `(K_W/2, K_W, 3K_W/2, 7K_W/4)` with
common conditional feedback `p = eqAlignmentU1Slope 6 (K_W/2) / 2`:
certifies strictly inside the Lean 4 kernel via Module 104's Amos-sandwich witness that
ALL FOUR equilibrium alignments lie strictly inside `(0, 1)` AND satisfy the full 3-step
strict cliff-approach ordering chain (`cliffStep`) across all four physical operating points. -/
theorem canonical_physical_alignment_multiregime_cliff_witness :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingComplianceTwoCurvatureBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      cHorizWall P.P4Unq P.P5Unq = 199 / 260 ∧
      B.K_neg = P.KWallU1Unq / 2 ∧
      B.K_pos = (3 / 2) * P.KWallU1Unq ∧
      B.K_pos2 = (7 / 4) * P.KWallU1Unq ∧
      (let rW : ℝ := (S.r_5D : ℝ) - 1
       let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
       let p : ℝ := eqAlignmentU1Slope rW B.K_neg / 2
       0 < eqAlignmentU1 rW B.K_neg ∧
       eqAlignmentU1 rW B.K_neg < cW ∧
       cW < eqAlignmentU1 rW B.K_pos ∧
       eqAlignmentU1 rW B.K_pos < eqAlignmentU1 rW B.K_pos2 ∧
       eqAlignmentU1 rW B.K_pos2 < 1 ∧
       cliffStep rW p B.K_neg P.KWallU1Unq ∧
       cliffStep rW p P.KWallU1Unq B.K_pos ∧
       cliffStep rW p B.K_pos B.K_pos2) := by
  obtain ⟨S, P, B, hr4, hr5, hcW, hKn, hKp, hKp2, hc0, hc1, hc2, hc3, hc4, _⟩ :=
    canonical_physical_alignment_witness_and_wall_curvature_excess
  have hrW_pos : (0 : ℝ) < (S.r_5D : ℝ) - 1 := by rw [hr5]; norm_num
  have hfn_pos : 0 < eqAlignmentU1Slope ((S.r_5D : ℝ) - 1) B.K_neg := by
    unfold eqAlignmentU1Slope
    exact mul_pos (div_pos two_pos hrW_pos) (hasDerivAt_invResponseU1_and_bounds B.h_Kneg_pos).2.1
  have hp_pos : 0 < eqAlignmentU1Slope ((S.r_5D : ℝ) - 1) B.K_neg / 2 := by linarith
  have hp_lt : eqAlignmentU1Slope ((S.r_5D : ℝ) - 1) B.K_neg / 2 <
      eqAlignmentU1Slope ((S.r_5D : ℝ) - 1) B.K_neg := by linarith
  have hbr := canonical_living_wall_cliff_approach_monotone_bridge S hr4 hr5 P B
  dsimp only at hbr
  have hch := hbr.2 (eqAlignmentU1Slope ((S.r_5D : ℝ) - 1) B.K_neg / 2) hp_pos hp_lt
  exact ⟨S, P, B, hr4, hr5, hcW, hKn, hKp, hKp2, hc0, hc1, hc2, hc3, hc4, hch.1, hch.2.1, hch.2.2.1⟩

end Part5PhysicalAlignmentMultiRegimeWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 105)
    ########################################################################################## -/

section RegisteredNodes

def node_patisalam_linear_elimination_and_robust_parity_obstruction_law : NodeMeta :=
  { decl := ``patisalam_linear_elimination_and_robust_parity_obstruction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{ring, omega, linarith, nlinarith, abs_sub_le, abs_add_le, exact_mod_cast}",
      "MODEL: exact 1-loop 3-stage Direct Pati-Salam inverse-coupling running ps1LoopA1AtMZ/A2/A3/IEM/Elim and equal-step / bounded-error affine weak-sector lattice (a_L + Delta*l + eps_L, a_R + Delta*r + eps_R)",
      "SCOPE: proves directly in the registered headline (1) exact 1-loop electroweak elimination I_EM(M_Z) - 2 I_L(M_Z) = (A_R - A_L) + (2/3) A_4 + ((2/3) b_4 + b_R - b_L) tau_b + 10 (tau_i + tau_3) and stronger A_4-eliminating color-subtracted identity E - (2/3) I_3 = (A_R - A_L) + (b_R - b_L) tau_b + (44/3) (tau_i + tau_3); (2) exact equal-weak PS_chiR and PS_chiL_chiR specializations with +(4/9) tau_b model shift and +(2/3) tau_b asymmetric weak-beta shift; (3) exact integer parity midpoint obstruction (l+r=s, (r-l)%2=s%2, Delta <= |(d+Delta(r-l)) - (d+Delta(s+2j+1))|); and (4) robust triangle-inequality affine-error exclusion corollary for measured nonuniform MC anchors. HARD BOUNDARY: exact 1-loop running and affine-lattice parity geometry only; 2-loop coupled running, 5-flavor thresholds, and native 5D multi-thickness MC enumeration remain empirical obligations in EXP-LP-105A/B"
    ],
    title := "PART 1 (MOD 105) — PATI–SALAM LINEAR ELIMINATION & ROBUST INTEGER PARITY OBSTRUCTION",
    paper := "Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean (Module 105, Part 1)" }

def node_abelian_global_third_derivative_negativity_and_monotone_compliance_law : NodeMeta :=
  { decl := ``abelian_global_third_derivative_negativity_and_monotone_compliance_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Rung0.{Bessel, BesselDeriv.hasDerivAt_I1, BesselTuran.continuous_I1, I1_zero}, Mod102.{invResponseU1, invResponseU1Deriv, invResponseU1W, hasDerivAt_invResponseU1_and_bounds, hasDerivAt_invResponseU1Deriv, hasDerivAt_invResponseU1W, invResponseU1W_pos}, Mathlib.{strictMonoOn_of_deriv_pos, strictAntiOn_of_deriv_neg, Tendsto}",
      "MODEL: U(1) inverse Bessel response second derivative B = W/x, Riccati invariant H = T B + U^2 - 1, integrating factor mu = (x I_1(x))^2, and open-loop compliance M_0 / normalized curvature C_0 = b / (2 f^3)",
      "SCOPE: proves unconditionally in the Lean 4 kernel (1) exact third derivative T'''(x) = -2 H(x) / x, (mu H)' = 3 mu U B > 0, global positivity H(x) > 0, and global third-derivative negativity T'''(x) < 0 and F'''_U1(r, x) < 0 for EVERY x > 0, r > 0; (2) global strict antitonicity on (0, infty) of T'', eqAlignmentU1Curv r, open-loop compliance M_0(r, K), and open-loop normalized curvature C_0(r, K); and (3) general conditional derivative law C_0'(K) = (f t - 3 b^2) / (2 f^4) < 0 for arbitrary non-Abelian constitutive jets (t <= 0 suffices). HARD BOUNDARY: global unconditional proof is for the Abelian U(1) Bessel response; non-Abelian SU(4) third-derivative negativity and saddle-node K_* > 0 remain numerically audited in EXP-LP-105A/B"
    ],
    title := "PART 2 (MOD 105) — GLOBAL ABELIAN THIRD-DERIVATIVE NEGATIVITY (`T''' < 0`) & MONOTONE COMPLIANCE/CURVATURE LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean (Module 105, Part 2)" }

def node_normalized_curvature_excess_identity_and_cliff_ordering_law : NodeMeta :=
  { decl := ``normalized_curvature_excess_identity_and_cliff_ordering_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod103.{linBondCoeff, linGainCoeff}, Mod104.{curvatureExcessAmp}, Mathlib.{field_simp, ring, linarith, nlinarith, inv_strictAnti₀}",
      "MODEL: open-loop normalized curvature normCurvCoeff f b = b / (2 f^3) and closed-loop normalized excess closedNormExcess f p b = C_0 * Gamma",
      "SCOPE: proves directly in the registered headline (1) exact leading-order normalization identity curvatureExcessAmp f p b / (2 * (f * linBondCoeff f p)^2) = C_0 * Gamma for 0 < p < f; (2) cross-regime cliff-approach ordering (M_0, Gamma, C_0, C_0*Gamma, and raw curvatureExcessAmp) under explicit sufficient hypotheses (0 < p_n < f_n < f_f, 0 < b_f <= b_n, p_f f_n <= p_n f_f, with strict cross-product for strict Gamma and p_f <= p_n for raw excess); and (3) explicit constant-Gamma = 2 counterexample at p = f/2 proving 0 < p < f alone does not enforce monotone feedback. HARD BOUNDARY: scalar local leading-order O(h^2) mechanism; collective multi-slice non-Abelian 5D SU(4) response matrices remain empirically audited in EXP-LP-105B"
    ],
    title := "PART 3 (MOD 105) — NORMALIZED CURVATURE-EXCESS IDENTITY (`C_0 · Γ`) & CROSS-REGIME CLIFF ORDERING",
    paper := "Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean (Module 105, Part 3)" }

def node_canonical_living_wall_cliff_approach_monotone_bridge : NodeMeta :=
  { decl := ``canonical_living_wall_cliff_approach_monotone_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod79.{TwoStageLivingUnquenchedSlabPackage}, Mod103.{LivingComplianceTwoCurvatureBridgePackage}, Mod104.{canonical_living_wall_relaxation_and_curvature_excess_bridge}, Part2, Part3",
      "MODEL: reuses Module 103's irreducible 3-coupling LivingComplianceTwoCurvatureBridgePackage S P over Module 79's living unquenched CliffordCLR slab with zero new fields and zero dead fields",
      "SCOPE: wires Rung 0 SubstrateSpec S (r_4D = 5, r_5D = 7) and Module 79's living unquenched wall equilibrium P.h_eq_WallU1Unq directly to (1) living wall/bulk/vertical ordering and exact eqAlignmentU1 rW P.KWallU1Unq = cW; (2) full 3-step multi-regime cliff-approach ordering chain cliffStep across B.K_neg < P.KWallU1Unq < B.K_pos < B.K_pos2 for every conditional feedback 0 < p < eqAlignmentU1Slope rW B.K_neg (certifying strict monotone ordering of f, b, M_0, Gamma, C_0, C_0*Gamma, and raw curvatureExcessAmp); and (3) exact normalized curvature-excess identity at P.KWallU1Unq. HARD BOUNDARY (eft_interface_bridged): formal bridge over the Abelian U(1) living CLR wall with common conditional feedback p; non-Abelian 5D SU(4) 3-regime stress-loaded paired Monte Carlo remains an empirical obligation in EXP-LP-105B"
    ],
    title := "PART 4 (MOD 105) — IRREDUCIBLE `.rooted` MULTI-REGIME LIVING-WALL CLIFF-APPROACH BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean (Module 105, Part 4)" }

def node_canonical_physical_alignment_multiregime_cliff_witness : NodeMeta :=
  { decl := ``canonical_physical_alignment_multiregime_cliff_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod104.{canonical_physical_alignment_witness_and_wall_curvature_excess}, Part4",
      "MODEL: constructive non-vacuous physical-alignment witness instantiating Part 4 on Module 79's canonical unquenched 5D living slab (cW = 199/260) at (K_W/2, K_W, 3K_W/2, 7K_W/4) with common conditional feedback p = eqAlignmentU1Slope 6 (K_W/2) / 2",
      "SCOPE: certifies strictly inside the Lean 4 kernel via Module 104's Amos-sandwich witness that ALL FOUR operating alignments lie strictly inside the physical normalized plaquette interval (0, 1) AND satisfy the full 3-step strict cliff-approach ordering chain cliffStep across all four physical operating points. HARD BOUNDARY (eft_interface_bridged): constructive witness on Module 79's canonical Abelian U(1) unquenched living slab; non-Abelian 5D SU(4) 3-regime stress-loaded paired Monte Carlo and native L=4 Pati-Salam court remain empirical obligations in EXP-LP-105A/B"
    ],
    title := "PART 5 (MOD 105) — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT `(0, 1)` MULTI-REGIME CLIFF WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingPatiSalamParityObstructionAndCliffAmplificationLaw.lean (Module 105, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingPatiSalamParityObstructionAndCliffAmplificationLaw
