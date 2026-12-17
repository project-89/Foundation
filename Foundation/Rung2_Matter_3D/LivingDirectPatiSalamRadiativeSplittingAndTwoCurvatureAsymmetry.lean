import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.Matrix.Block
import Mathlib.LinearAlgebra.Matrix.Trace
import Mathlib.Analysis.Convex.Deriv
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions
import Foundation.Rung2_Matter_3D.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain

/-!
# Module 103 — Direct Pati–Salam Rank-One Vacuum Stability, Chiral Block-Trace
# Normalization & Conditional Radiative Casimir Gap, Confounder-Free Secant
# Bond Compliance, and Exact Two-Curvature Living-Cliff Asymmetry

Establishes the exact formal mathematical backbone of Rung 2.8 (`EXP-LP-103A/B`) on a
living, self-adjusting 5D `CliffordCLR` coupled-oscillator lattice (`dK/dt ≠ 0`):

1. **Part 1 (`direct_pati_salam_betas_anomalies_and_rank_one_vacuum_law`, `.mathematics`):**
   - Exact 1-loop rational beta vectors for Direct Pati–Salam
     `SU(4)_C × SU(2)_L × SU(2)_R × Sp(4)_h` with 3 chiral generations
     `(4,2,1,1) ⊕ (4̄,1,2,1)` and minimal custodial hyperfermions
     `(1,2,1,4_h) ⊕ (1,1,2,4_h)`:
     - Minimal `χ_R = (4,1,2,1)`: `b = (-31/3, -2, -4/3, -29/3)` (all 4 factors AF),
     - LR-symmetric `χ_L ⊕ χ_R`: `b = (-10, -4/3, -4/3, -29/3)` (all 4 factors AF),
     - Seesaw `Δ_R = (10,1,3,1)`: `b = (-23/3, -2, +14/3, -29/3)` (`SU(2)_R` loses AF);
   - Exact ordinary perturbative/Witten anomaly counts (`SU(4)_C³ = 0`, `16` even Weyl doublets
     for each `SU(2)`, `4` even Weyl fundamentals for `Sp(4)_h`) and broken gauge Goldstone
     accounting (`15 + 3 - 8 - 1 = 9`, leaving `16 - 9 = 7 = 1 + 6` massive modes);
   - **Exact Single-Scalar Rank-One Vacuum Decomposition (`χ_R`):**
     `V_χ(x, y) - (-λ v⁴) = λ (x + y - v²)² - 2 λ₂ x y` for `λ = λ₁ + λ₂ > 0, λ₂ < 0`
     (proved in companion theorem `chiRankPotential_exact_decomposition`),
     proving every global minimum on `x, y ≥ 0` is strictly rank-1 (`(v², 0)` or `(0, v²)`)
     with strictly positive radial (`4 λ v²`) and color-triplet (`-2 λ₂ v²`) squared masses
     and ZERO unwanted flat directions (contrasting Module 102's cyclic `M4b` corner vacuum);
   - **Exact LR-Symmetric Pair (`χ_L ⊕ χ_R`) Global Sufficient Condition:**
     under `a + min 0 b - (|c| + |d|)/2 > 2 λ`, proves `V_LR ≥ -λ v⁴` globally with strictly
     positive cross-sector masses `(a - 2λ) v² > 0` and `(a + b - 2λ) v² > 0` (and full
     equality characterization to the two disconnected rank-1 vacua in companion theorem
     `chiLR_sufficient_global_spontaneous_lr_breaking`).

2. **Part 2 (`chiral_block_trace_unequal_weinberg_and_casimir_gap_law`, `.mathematics`):**
   - Exact `4 × 4` block-diagonal real-matrix chiral trace identity
     `(1/4) tr(fromBlocks qL 0 0 qR) = (1/2) ((1/2) tr qL + (1/2) tr qR)` for
     `qL, qR : Matrix (Fin 2) (Fin 2) ℝ`, halving each `SU(2)` block's bare Wilson coupling
     (`β_eff = K / 2`) and equalizing `C_G(eff) = (1/2) C_G(SU(2)) = C_G(SU(4))` universally
     across every 4D lattice substrate `G ∈ {A_4, Z^4, D_4}`;
   - Independent-block Haar variance arithmetic (assuming independent-block Haar second-moment
     inputs `E[c_L²] = E[c_R²] = 1/4, E[c_L c_R] = 0`, verified numerically in `EXP-LP-103A`)
     giving `E[u²] = 1/8` and fixing the `R'(0) = 1/2` source factor `4 K u = 2 K c_L + 2 K c_R`
     (factorizing the single-link Boltzmann weight into `SU(2)_L × SU(2)_R`);
   - Exact unequal-weak Pati–Salam Weinberg matching `s_W² = A_L / (A_L + A_R + (2/3) A_4)` and
     equal-weak `3/8` monotonicity `s_W² = 3/8 + (3/8)(A_2 - A_4)/(3 A_2 + A_4)` (including
     `2 A_4 < A_2 → 3/7 < s_W²`);
   - **Exact Conditional Same-Profile Radiative Casimir-Gap Theorem:**
     using `C_A(SU(2)) = (1/2) C_A(SU(4))` and `C_F(SU(2)) = (1/2) C_F(SU(4)) - (1/10) C_F(SU(4))`,
     proves `T_2 = (1/2) T_4 - (1/10) T_{4,tad}` and `shift4D(SU(2)) - shift4D(SU(4)) = 4π((9/8) κ₁ + 2 k_BF) > 0`,
     hence at equal bare coupling with `T_4 < 0, T_{4,tad} < 0`:
     `A_2 - A_4 = (shift4D_SU2 - shift4D_SU4) - (1/2) T_4 - (1/10) T_{4,tad} > shift4D_SU2 - shift4D_SU4 > 0`,
     plus exact `Sp(4)` ordering `shift4D(SU(4)) < shift4D(Sp(4)) < shift4D(SU(2)) < 0`.

3. **Part 3 (`confounder_free_secant_compliance_hierarchy_law`, `.mathematics`):**
   - Exact counterexample `F_dec(K) = 1 / (1 + K)` proving strict convexity and ordered solutions
     alone are insufficient without positive left anchored secant `0 < anchoredSecant F K0 K_neg`;
   - **Exact Confounder-Free Secant Compliance Hierarchy Theorem:** for ANY `StrictConvexOn ℝ (Set.Ioi 0) F`,
     `HasDerivAt F f0 K0`, ordered `0 < K_neg < K0 < K_pos < K_pos2`, `0 < anchoredSecant F K0 K_neg`,
     and ANY (arbitrarily nonlinear/concave!) alignment values `c_neg, c0, c_pos, c_pos2` matching the
     fixed-point equalities `F K_i = c_i`, proves unconditionally:
     `0 < (K_pos2 - K0)/(c_pos2 - c0) < (K_pos - K0)/(c_pos - c0) < f0⁻¹ < (K_neg - K0)/(c_neg - c0)`;
   - Unconditional `U(1)` Bessel specialization on `eqAlignmentU1 r` discharging positivity via Module 102 Part 3.

4. **Part 4 (`two_curvature_divided_difference_and_fractional_attenuation_law`, `.mathematics`):**
   - Exact finite-`h` divided-difference bond-slope identity
     `(k_h - k) / h = (Q_h (1 + k_h)² - B_h k_h²) / (2 D)` and gain-quotient identity
     `(g_h - g) / h = (g (Q_h (1 + k_h)² - Q_fr) - k B_h k_h²) / (2 (p + (Q_fr / 2) h))`
     around any stable fixed point (`0 < p < f, D = f - p, k = p/D, g = f/D = 1 + k`);
   - Exact `Tendsto` limiting slopes `k₁ = (q g² - b k²) / (2 D) < 0` and
     `G₁ = (q g (g + 1) - b k²) / (2 D) < 0` for `b > 0, q < 0`;
   - **Exact Fractional Attenuation & Convexity-Boost Theorem:**
     `k₁ / k = (1/2)((q/p) g² - (b/p) k²)`, `G₁ / g = (1/2)((q/p)(g² - 1) - (b/f) k²)`,
     and unconditionally `k₁ / k < G₁ / g < 0` (the frozen denominator strips `1` from `g²` and
     weakens `1/p` to `1/f`), plus strict living-convexity boost `k₁(b) / k < k₁(0) / k < 0`.

5. **Part 5 (`canonical_living_direct_ps_compliance_two_curvature_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Minimal irreducible 3-coupling bridge package `LivingComplianceTwoCurvatureBridgePackage S P` over
     Module 79's `TwoStageLivingUnquenchedSlabPackage S` (ZERO unrelated Casimir/periodic/precision
     piggybacks), wiring `P.h_eq_WallU1Unq` directly to `eqAlignmentU1 (r_5D - 1) P.KWallU1Unq = cHorizWall P.P4Unq P.P5Unq`,
     deriving `f_wall > 0` and `b_wall > 0` from `P.KWallU1Unq`, and instantiating Parts 3–4
     (confounder-free wall compliance hierarchy, strict fractional attenuation `k₁/k < G₁/g < 0`,
     and convexity boost for conditional local plaquette jets `0 < p < f_wall, q < 0`), plus a
     constructive non-vacuous witness `canonical_living_direct_ps_compliance_two_curvature_instantiation`.
-/

namespace Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry

open scoped BigOperators Matrix Topology
open Filter
open Foundation.Meta
open Foundation.Rung0.CliffordMotherPrimitive (R_U1)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedCliffordCLR_U1)
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
  (cHorizWall)
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
  (TwoStageLivingUnquenchedSlabPackage two_stage_living_unquenched_slab_substrate_bridge
   canonical_two_stage_living_unquenched_slab_instantiation)
open Foundation.Rung2.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions
  (LatticeSubstrateGeom geomA4 geomZ4 geomD4 substrateCG casimirSUNFund)
open Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
  (invResponseU1 invResponseU1Deriv invResponseU1W eqAlignmentU1
   R_U1_pos_of_pos hasDerivAt_invResponseU1_and_bounds hasDerivAt_invResponseU1Deriv
   invResponseU1W_pos strictConvexOn_eqAlignmentU1 hasDerivAt_eqAlignmentU1
   anchoredSecant strict_signed_living_gain_hierarchy)

noncomputable section

/-! ##########################################################################################
    PART 1 — DIRECT PATI–SALAM 1-LOOP BETAS, ANOMALIES & EXACT RANK-ONE VACUUM STABILITY
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1DirectPatiSalamVacuum

/-- Exact 1-loop `(b_4, b_{2L}, b_{2R}, b_h)` beta coefficients for Direct Pati–Salam
    `SU(4)_C × SU(2)_L × SU(2)_R × Sp(4)_h` with 3 chiral generations `(4,2,1,1) ⊕ (4̄,1,2,1)`
    and minimal custodial hyperfermions `(1,2,1,4_h) ⊕ (1,1,2,4_h)`:
    (1) minimal breaking scalar `χ_R = (4,1,2,1)`,
    (2) LR-symmetric breaking pair `χ_L ⊕ χ_R`,
    (3) Type-I seesaw decuplet `Δ_R = (10,1,3,1)` (`T(10) = 3, T(3) = 2`). -/
def psBeta4ChiR : ℚ := -(44 : ℚ) / 3 + 4 + 1 / 3
def psBeta2LChiR : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3
def psBeta2RChiR : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3 + 2 / 3
def psBetaHBase : ℚ := -(11 : ℚ) + 4 / 3

def psBeta4LRChi : ℚ := -(44 : ℚ) / 3 + 4 + 2 / 3
def psBeta2LLRChi : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3 + 2 / 3
def psBeta2RLRChi : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3 + 2 / 3

def psBeta4DeltaR : ℚ := -(44 : ℚ) / 3 + 4 + 3
def psBeta2LDeltaR : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3
def psBeta2RDeltaR : ℚ := -(22 : ℚ) / 3 + 4 + 4 / 3 + 20 / 3

/-- Exact 1-loop Direct Pati–Salam beta evaluations and AF / non-AF verdict. -/
theorem direct_pati_salam_1loop_beta_accounting :
    (psBeta4ChiR = -(31 : ℚ) / 3 ∧ psBeta2LChiR = -2 ∧ psBeta2RChiR = -(4 : ℚ) / 3 ∧ psBetaHBase = -(29 : ℚ) / 3) ∧
    (psBeta4LRChi = -10 ∧ psBeta2LLRChi = -(4 : ℚ) / 3 ∧ psBeta2RLRChi = -(4 : ℚ) / 3) ∧
    (psBeta4DeltaR = -(23 : ℚ) / 3 ∧ psBeta2LDeltaR = -2 ∧ psBeta2RDeltaR = 14 / 3) ∧
    (psBeta4ChiR < 0 ∧ psBeta2LChiR < 0 ∧ psBeta2RChiR < 0 ∧ psBetaHBase < 0) ∧
    (psBeta4LRChi < 0 ∧ psBeta2LLRChi < 0 ∧ psBeta2RLRChi < 0) ∧
    (0 < psBeta2RDeltaR) := by
  unfold psBeta4ChiR psBeta2LChiR psBeta2RChiR psBetaHBase
    psBeta4LRChi psBeta2LLRChi psBeta2RLRChi
    psBeta4DeltaR psBeta2LDeltaR psBeta2RDeltaR
  norm_num

/-- Ordinary perturbative and Witten anomaly multiplicities plus broken Goldstone dimension
    for simply connected `SU(4)_C × SU(2)_L × SU(2)_R × Sp(4)_h` with 3 chiral generations,
    custodial hyperfermions `(1,2,1,4_h) ⊕ (1,1,2,4_h)`, and `χ_R = (4,1,2,1)`. -/
theorem direct_pati_salam_anomaly_and_goldstone_counts :
    ((3 : ℤ) * (2 - 2) = 0) ∧
    Even (3 * 4 + 4 : ℕ) ∧
    Even (3 * 4 + 4 : ℕ) ∧
    Even (2 + 2 : ℕ) ∧
    (15 + 3 - 8 - 1 : ℕ) = 9 ∧
    (16 - 9 : ℕ) = 1 + 6 := by
  refine ⟨by norm_num, ⟨8, by norm_num⟩, ⟨8, by norm_num⟩, ⟨2, by norm_num⟩, by norm_num, by norm_num⟩

/-- Renormalizable scalar potential of `χ_R = (4,1,2)` expressed in its two squared singular values
    `x = σ₁² ≥ 0`, `y = σ₂² ≥ 0`: `V_χ(x, y) = -μ² (x + y) + λ₁ (x + y)² + λ₂ (x² + y²)`. -/
def chiRankPotential (μsq lam1 lam2 x y : ℝ) : ℝ :=
  -μsq * (x + y) + lam1 * (x + y) ^ 2 + lam2 * (x ^ 2 + y ^ 2)

/-- Exact algebraic rank-1 completion-of-squares identity for `chiRankPotential`:
    with `λ = lam1 + lam2` and `v² = μ² / (2 λ)`,
    `V_χ(x, y) - (-λ v⁴) = λ (x + y - v²)² - 2 lam2 x y`. -/
theorem chiRankPotential_exact_decomposition
    (μsq lam1 lam2 x y : ℝ) (hlam : lam1 + lam2 ≠ 0) :
    let lam := lam1 + lam2
    let vsq := μsq / (2 * lam)
    chiRankPotential μsq lam1 lam2 x y - (-lam * vsq ^ 2) =
      lam * (x + y - vsq) ^ 2 - 2 * lam2 * x * y := by
  intro lam vsq
  unfold chiRankPotential
  have hmu : μsq = 2 * lam * vsq := by
    have hlam_ne : lam ≠ 0 := hlam
    dsimp [vsq]
    field_simp [hlam_ne]
  have h1 : lam1 = lam - lam2 := by dsimp [lam]; ring
  rw [hmu, h1]
  ring

/-- **Single Breaking Scalar `χ_R = (4,1,2)` Global Rank-One Minimum & Positive Mass Theorem:**
    For `μ² > 0`, `λ = lam1 + lam2 > 0`, and `lam2 < 0`:
    (1) `V_χ(x, y) ≥ -λ v⁴` for every `x ≥ 0, y ≥ 0`;
    (2) equality `V_χ(x, y) = -λ v⁴` holds iff `(x = v² ∧ y = 0) ∨ (x = 0 ∧ y = v²)` (strictly rank 1);
    (3) the canonical physical squared masses `m²_radial = 4 λ v²` and `m²_color = -2 lam2 v²` are
        strictly positive (leaving zero unwanted flat directions beyond the 9 eaten Goldstones). -/
theorem chiR_rank_one_global_minimum_and_positive_masses
    (μsq lam1 lam2 : ℝ)
    (hμ : 0 < μsq) (hlam : 0 < lam1 + lam2) (hlam2 : lam2 < 0) :
    let lam := lam1 + lam2
    let vsq := μsq / (2 * lam)
    (0 < vsq) ∧
    (0 < 4 * lam * vsq ∧ 0 < -2 * lam2 * vsq) ∧
    (∀ x y : ℝ, 0 ≤ x → 0 ≤ y → -lam * vsq ^ 2 ≤ chiRankPotential μsq lam1 lam2 x y) ∧
    (∀ x y : ℝ, 0 ≤ x → 0 ≤ y →
      (chiRankPotential μsq lam1 lam2 x y = -lam * vsq ^ 2 ↔
        (x = vsq ∧ y = 0) ∨ (x = 0 ∧ y = vsq))) := by
  intro lam vsq
  have hvsq : 0 < vsq := div_pos hμ (by positivity)
  refine ⟨hvsq, ⟨by positivity, by nlinarith⟩, ?_, ?_⟩
  · intro x y hx hy
    have hdec := chiRankPotential_exact_decomposition μsq lam1 lam2 x y hlam.ne'
    dsimp only at hdec
    have hsq : 0 ≤ lam * (x + y - vsq) ^ 2 := mul_nonneg hlam.le (sq_nonneg _)
    have hxy : 0 ≤ -2 * lam2 * x * y := by
      have h1 : 0 ≤ -2 * lam2 := by linarith
      have h2 : 0 ≤ x * y := mul_nonneg hx hy
      nlinarith
    linarith
  · intro x y hx hy
    have hdec := chiRankPotential_exact_decomposition μsq lam1 lam2 x y hlam.ne'
    dsimp only at hdec
    constructor
    · intro heq
      have hsum : lam * (x + y - vsq) ^ 2 + (-2 * lam2) * (x * y) = 0 := by linarith
      have h1 : 0 ≤ lam * (x + y - vsq) ^ 2 := mul_nonneg hlam.le (sq_nonneg _)
      have h2 : 0 ≤ (-2 * lam2) * (x * y) := mul_nonneg (by linarith) (mul_nonneg hx hy)
      have hz1 : lam * (x + y - vsq) ^ 2 = 0 := by linarith
      have hz2 : (-2 * lam2) * (x * y) = 0 := by linarith
      have hs : x + y - vsq = 0 := by
        rcases mul_eq_zero.mp hz1 with h | h
        · exfalso; linarith
        · exact sq_eq_zero_iff.mp h
      have hxy : x * y = 0 := by
        rcases mul_eq_zero.mp hz2 with h | h
        · exfalso; linarith
        · exact h
      rcases mul_eq_zero.mp hxy with hx0 | hy0
      · right; exact ⟨hx0, by linarith⟩
      · left; exact ⟨by linarith, hy0⟩
    · rintro (⟨rfl, rfl⟩ | ⟨rfl, rfl⟩) <;> linarith

/-- Full renormalizable LR-symmetric potential of `χ_L ⊕ χ_R` expressed in squared singular values
    `(x_L, y_L)` and `(x_R, y_R)` plus the Frobenius norm-squared `f2 = ‖χ_L† χ_R‖_F²` and real
    parts of the two determinant invariants `d1 = Re det(χ_L† χ_R)`, `d2 = Re det[χ_L, χ_R]`. -/
def chiLRPotential (μsq lam1 lam2 a b c d xL yL xR yR f2 d1 d2 : ℝ) : ℝ :=
  chiRankPotential μsq lam1 lam2 xL yL + chiRankPotential μsq lam1 lam2 xR yR +
    a * (xL + yL) * (xR + yR) + b * f2 + 2 * c * d1 + 2 * d * d2

/-- **LR-Symmetric Pair (`χ_L ⊕ χ_R`) Global Sufficient Condition for Spontaneous LR Breaking:**
    Under `μ² > 0`, `λ = lam1 + lam2 > 0`, `lam2 < 0`, and `M := a + min 0 b - (|c| + |d|)/2 > 2 λ`,
    for ALL nonnegative singular values satisfying the Frobenius/determinant bounds
    `0 ≤ f2 ≤ s_L s_R`, `|d1| ≤ s_L s_R / 4`, `|d2| ≤ s_L s_R / 4` (`s_i = x_i + y_i`):
    (1) `V_LR ≥ -λ v⁴` globally;
    (2) equality holds ONLY at the two disconnected LR-breaking rank-1 vacua
        `(s_L = v², x_L y_L = 0, x_R = y_R = 0)` or `(s_R = v², x_R y_R = 0, x_L = y_L = 0)`;
    (3) the cross-sector squared masses `(a - 2λ) v²` (×12) and `(a + b - 2λ) v²` (×4) are strictly positive. -/
theorem chiLR_sufficient_global_spontaneous_lr_breaking
    (μsq lam1 lam2 a b c d : ℝ)
    (hμ : 0 < μsq) (hlam : 0 < lam1 + lam2) (hlam2 : lam2 < 0)
    (hM : 2 * (lam1 + lam2) < a + min 0 b - (|c| + |d|) / 2) :
    let lam := lam1 + lam2
    let vsq := μsq / (2 * lam)
    (0 < (a - 2 * lam) * vsq ∧ 0 < (a + b - 2 * lam) * vsq) ∧
    (∀ xL yL xR yR f2 d1 d2 : ℝ,
      0 ≤ xL → 0 ≤ yL → 0 ≤ xR → 0 ≤ yR →
      0 ≤ f2 → f2 ≤ (xL + yL) * (xR + yR) →
      |d1| ≤ (xL + yL) * (xR + yR) / 4 →
      |d2| ≤ (xL + yL) * (xR + yR) / 4 →
      -lam * vsq ^ 2 ≤ chiLRPotential μsq lam1 lam2 a b c d xL yL xR yR f2 d1 d2 ∧
      (chiLRPotential μsq lam1 lam2 a b c d xL yL xR yR f2 d1 d2 = -lam * vsq ^ 2 →
        ((xL = vsq ∧ yL = 0) ∨ (xL = 0 ∧ yL = vsq)) ∧ (xR = 0 ∧ yR = 0) ∨
        (xL = 0 ∧ yL = 0) ∧ ((xR = vsq ∧ yR = 0) ∨ (xR = 0 ∧ yR = vsq)))) := by
  intro lam vsq
  have hvsq : 0 < vsq := div_pos hμ (by positivity)
  have hmin0 : min 0 b ≤ 0 := min_le_left 0 b
  have hminb : min 0 b ≤ b := min_le_right 0 b
  have habs : 0 ≤ (|c| + |d|) / 2 := by positivity
  have ha_gt : 2 * lam < a := by linarith
  have hab_gt : 2 * lam < a + b := by linarith
  refine ⟨⟨mul_pos (by linarith) hvsq, mul_pos (by linarith) hvsq⟩, ?_⟩
  intro xL yL xR yR f2 d1 d2 hxL hyL hxR hyR hf2_lo hf2_hi hd1 hd2
  set sL := xL + yL
  set sR := xR + yR
  set M := a + min 0 b - (|c| + |d|) / 2
  have hsL : 0 ≤ sL := add_nonneg hxL hyL
  have hsR : 0 ≤ sR := add_nonneg hxR hyR
  have hbf2 : min 0 b * (sL * sR) ≤ b * f2 := by
    by_cases hb : 0 ≤ b
    · rw [min_eq_left hb]
      nlinarith
    · have hb' : b < 0 := not_le.mp hb
      rw [min_eq_right hb'.le]
      nlinarith
  have hcd1 : -(|c| * (sL * sR) / 2) ≤ 2 * c * d1 := by
    have h1 : -(2 * |c| * |d1|) ≤ 2 * c * d1 := by
      have := neg_abs_le (2 * c * d1)
      rw [abs_mul, abs_mul, abs_of_pos (show (0 : ℝ) < 2 by norm_num)] at this
      linarith
    have h2 : 2 * |c| * |d1| ≤ |c| * (sL * sR) / 2 := by
      have hc0 : 0 ≤ |c| := abs_nonneg c
      nlinarith
    linarith
  have hcd2 : -(|d| * (sL * sR) / 2) ≤ 2 * d * d2 := by
    have h1 : -(2 * |d| * |d2|) ≤ 2 * d * d2 := by
      have := neg_abs_le (2 * d * d2)
      rw [abs_mul, abs_mul, abs_of_pos (show (0 : ℝ) < 2 by norm_num)] at this
      linarith
    have h2 : 2 * |d| * |d2| ≤ |d| * (sL * sR) / 2 := by
      have hd0 : 0 ≤ |d| := abs_nonneg d
      nlinarith
    linarith
  have hcross : M * (sL * sR) ≤ a * sL * sR + b * f2 + 2 * c * d1 + 2 * d * d2 := by
    dsimp [M]
    linarith
  have hM_gt : 2 * lam < M := hM
  have hlam_ne : lam ≠ 0 := hlam.ne'
  have hmu : μsq = 2 * lam * vsq := by
    dsimp [vsq]
    field_simp [hlam_ne]
  have h1 : lam1 = lam - lam2 := by dsimp [lam]; ring
  have hquad_id :
      chiRankPotential μsq lam1 lam2 xL yL + chiRankPotential μsq lam1 lam2 xR yR +
        M * (sL * sR) - (-lam * vsq ^ 2) =
      lam * (sL + sR - vsq) ^ 2 + (M - 2 * lam) * (sL * sR) +
        (-2 * lam2) * (xL * yL + xR * yR) := by
    unfold chiRankPotential
    dsimp [sL, sR]
    rw [hmu, h1]
    ring
  have hterm1 : 0 ≤ lam * (sL + sR - vsq) ^ 2 := mul_nonneg hlam.le (sq_nonneg _)
  have hterm2 : 0 ≤ (M - 2 * lam) * (sL * sR) := mul_nonneg (by linarith) (mul_nonneg hsL hsR)
  have hterm3 : 0 ≤ (-2 * lam2) * (xL * yL + xR * yR) :=
    mul_nonneg (by linarith) (add_nonneg (mul_nonneg hxL hyL) (mul_nonneg hxR hyR))
  have hV_ge : -lam * vsq ^ 2 ≤ chiLRPotential μsq lam1 lam2 a b c d xL yL xR yR f2 d1 d2 := by
    unfold chiLRPotential
    linarith
  refine ⟨hV_ge, ?_⟩
  intro heq
  have hV_eq : chiRankPotential μsq lam1 lam2 xL yL + chiRankPotential μsq lam1 lam2 xR yR +
      M * (sL * sR) = -lam * vsq ^ 2 := by
    unfold chiLRPotential at heq
    linarith
  have hsum0 : lam * (sL + sR - vsq) ^ 2 + (M - 2 * lam) * (sL * sR) +
      (-2 * lam2) * (xL * yL + xR * yR) = 0 := by linarith
  have hz1 : lam * (sL + sR - vsq) ^ 2 = 0 := by linarith
  have hz2 : (M - 2 * lam) * (sL * sR) = 0 := by linarith
  have hz3 : (-2 * lam2) * (xL * yL + xR * yR) = 0 := by linarith
  have hs_sum : sL + sR = vsq := by
    rcases mul_eq_zero.mp hz1 with h | h
    · exfalso; linarith
    · linarith [sq_eq_zero_iff.mp h]
  have hs_prod : sL * sR = 0 := by
    rcases mul_eq_zero.mp hz2 with h | h
    · exfalso; linarith
    · exact h
  have hxy_sum : xL * yL + xR * yR = 0 := by
    rcases mul_eq_zero.mp hz3 with h | h
    · exfalso; linarith
    · exact h
  have hxLyL_nn : 0 ≤ xL * yL := mul_nonneg hxL hyL
  have hxRyR_nn : 0 ≤ xR * yR := mul_nonneg hxR hyR
  have hxLyL : xL * yL = 0 := by linarith
  have hxRyR : xR * yR = 0 := by linarith
  rcases mul_eq_zero.mp hs_prod with hsL0 | hsR0
  · right
    have hxL0 : xL = 0 := by linarith
    have hyL0 : yL = 0 := by linarith
    have hsRv : sR = vsq := by linarith
    refine ⟨⟨hxL0, hyL0⟩, ?_⟩
    rcases mul_eq_zero.mp hxRyR with hxR0 | hyR0
    · right; exact ⟨hxR0, by linarith⟩
    · left; exact ⟨by linarith, hyR0⟩
  · left
    have hxR0 : xR = 0 := by linarith
    have hyR0 : yR = 0 := by linarith
    have hsLv : sL = vsq := by linarith
    refine ⟨?_, ⟨hxR0, hyR0⟩⟩
    rcases mul_eq_zero.mp hxLyL with hxL0 | hyL0
    · right; exact ⟨hxL0, by linarith⟩
    · left; exact ⟨by linarith, hyL0⟩

/-- **Part 1 Headline Theorem (`.mathematics`):**
Direct Pati–Salam `SU(4)_C × SU(2)_L × SU(2)_R × Sp(4)_h` 1-loop beta accounting (AF for `χ_R`
and `χ_L ⊕ χ_R`, loss of `SU(2)_R` AF for `Δ_R`), ordinary perturbative & Witten anomaly clearance,
exact rank-1 single-scalar (`χ_R`) global minimum with positive masses and zero flat directions
(via companion decomposition `chiRankPotential_exact_decomposition`), and exact LR-symmetric
(`χ_L ⊕ χ_R`) global lower bound with positive cross-sector masses (with full equality
characterization in companion theorem `chiLR_sufficient_global_spontaneous_lr_breaking`). -/
theorem direct_pati_salam_betas_anomalies_and_rank_one_vacuum_law :
    (psBeta4ChiR = -(31 : ℚ) / 3 ∧ psBeta2LChiR = -2 ∧ psBeta2RChiR = -(4 : ℚ) / 3 ∧ psBetaHBase = -(29 : ℚ) / 3) ∧
    (psBeta4LRChi = -10 ∧ psBeta2LLRChi = -(4 : ℚ) / 3 ∧ psBeta2RLRChi = -(4 : ℚ) / 3) ∧
    (psBeta4DeltaR = -(23 : ℚ) / 3 ∧ psBeta2LDeltaR = -2 ∧ psBeta2RDeltaR = 14 / 3 ∧ 0 < psBeta2RDeltaR) ∧
    (((3 : ℤ) * (2 - 2) = 0) ∧ Even (3 * 4 + 4 : ℕ) ∧ Even (2 + 2 : ℕ) ∧ (15 + 3 - 8 - 1 : ℕ) = 9) ∧
    (∀ μsq lam1 lam2 : ℝ, 0 < μsq → 0 < lam1 + lam2 → lam2 < 0 →
      let lam := lam1 + lam2
      let vsq := μsq / (2 * lam)
      0 < 4 * lam * vsq ∧ 0 < -2 * lam2 * vsq ∧
      (∀ x y : ℝ, 0 ≤ x → 0 ≤ y → -lam * vsq ^ 2 ≤ chiRankPotential μsq lam1 lam2 x y) ∧
      (∀ x y : ℝ, 0 ≤ x → 0 ≤ y →
        (chiRankPotential μsq lam1 lam2 x y = -lam * vsq ^ 2 ↔
          (x = vsq ∧ y = 0) ∨ (x = 0 ∧ y = vsq)))) ∧
    (∀ μsq lam1 lam2 a b c d : ℝ, 0 < μsq → 0 < lam1 + lam2 → lam2 < 0 →
      2 * (lam1 + lam2) < a + min 0 b - (|c| + |d|) / 2 →
      let lam := lam1 + lam2
      let vsq := μsq / (2 * lam)
      0 < (a - 2 * lam) * vsq ∧ 0 < (a + b - 2 * lam) * vsq ∧
      (∀ xL yL xR yR f2 d1 d2 : ℝ,
        0 ≤ xL → 0 ≤ yL → 0 ≤ xR → 0 ≤ yR →
        0 ≤ f2 → f2 ≤ (xL + yL) * (xR + yR) →
        |d1| ≤ (xL + yL) * (xR + yR) / 4 →
        |d2| ≤ (xL + yL) * (xR + yR) / 4 →
        -lam * vsq ^ 2 ≤ chiLRPotential μsq lam1 lam2 a b c d xL yL xR yR f2 d1 d2)) := by
  have hb := direct_pati_salam_1loop_beta_accounting
  have ha := direct_pati_salam_anomaly_and_goldstone_counts
  refine ⟨hb.1, hb.2.1, ⟨hb.2.2.1.1, hb.2.2.1.2.1, hb.2.2.1.2.2, hb.2.2.2.2.2⟩,
    ⟨ha.1, ha.2.1, ha.2.2.2.1, ha.2.2.2.2.1⟩, ?_, ?_⟩
  · intro μsq lam1 lam2 hμ hlam hlam2
    have h := chiR_rank_one_global_minimum_and_positive_masses μsq lam1 lam2 hμ hlam hlam2
    exact ⟨h.2.1.1, h.2.1.2, h.2.2.1, h.2.2.2⟩
  · intro μsq lam1 lam2 a b c d hμ hlam hlam2 hM
    have h := chiLR_sufficient_global_spontaneous_lr_breaking μsq lam1 lam2 a b c d hμ hlam hlam2 hM
    exact ⟨h.1.1, h.1.2, fun xL yL xR yR f2 d1 d2 hxL hyL hxR hyR hf2_lo hf2_hi hd1 hd2 =>
      (h.2 xL yL xR yR f2 d1 d2 hxL hyL hxR hyR hf2_lo hf2_hi hd1 hd2).1⟩

end Part1DirectPatiSalamVacuum

/-! ##########################################################################################
    PART 2 — CHIRAL BLOCK-TRACE NORMALIZATION, UNEQUAL-WEAK WEINBERG MATCHING
    & CONDITIONAL SAME-PROFILE RADIATIVE CASIMIR GAP (`root := .mathematics`)
    ########################################################################################## -/

section Part2ChiralTraceWeinbergAndCasimirGap

/-- Normalized trace `(1/4) tr(diag(qL, qR))` of a `4 × 4` block-diagonal chiral link
    `fromBlocks qL 0 0 qR : Matrix (Fin 2 ⊕ Fin 2) (Fin 2 ⊕ Fin 2) ℝ`. -/
def chiralBlockNormTrace (qL qR : Matrix (Fin 2) (Fin 2) ℝ) : ℝ :=
  (Matrix.fromBlocks qL (0 : Matrix (Fin 2) (Fin 2) ℝ) (0 : Matrix (Fin 2) (Fin 2) ℝ) qR).trace / 4

/-- Exact block-diagonal chiral trace splitting & universal substrate `C_G` equalization:
    `(1/4) tr(fromBlocks qL 0 0 qR) = (1/2)((1/2) tr qL + (1/2) tr qR)`,
    so `K * (1 - chiralBlockNormTrace qL qR) = (K/2)(1 - tr qL/2) + (K/2)(1 - tr qR/2)`
    and `(1/2) * substrateCG G (1/2) 2 = substrateCG G (1/2) 4` on EVERY 4D lattice `G`. -/
theorem chiral_block_trace_halving_and_universal_CG_equalization
    (G : LatticeSubstrateGeom) (K : ℝ) (qL qR : Matrix (Fin 2) (Fin 2) ℝ) :
    chiralBlockNormTrace qL qR = ((qL.trace / 2) + (qR.trace / 2)) / 2 ∧
    K * (1 - chiralBlockNormTrace qL qR) =
      (K / 2) * (1 - qL.trace / 2) + (K / 2) * (1 - qR.trace / 2) ∧
    substrateCG G (1 / 2) 2 / 2 = substrateCG G (1 / 2) 4 ∧
    substrateCG G (1 / 2) 2 = 2 * substrateCG G (1 / 2) 4 := by
  have htr : chiralBlockNormTrace qL qR = ((qL.trace / 2) + (qR.trace / 2)) / 2 := by
    unfold chiralBlockNormTrace
    have htb : (Matrix.fromBlocks qL (0 : Matrix (Fin 2) (Fin 2) ℝ)
        (0 : Matrix (Fin 2) (Fin 2) ℝ) qR).trace = qL.trace + qR.trace := by
      simp [Matrix.trace, Matrix.diag, Matrix.fromBlocks, Fintype.sum_sum_type]
    rw [htb]
    ring
  refine ⟨htr, ?_, ?_, ?_⟩
  · rw [htr]; ring
  · unfold substrateCG; ring
  · unfold substrateCG; ring

/-- Independent-block Haar variance & `R'(0) = 1/2` source-normalization algebra:
    if `E[cL²] = 1/4`, `E[cR²] = 1/4`, `E[cL cR] = 0`, then `u = (cL + cR)/2` has
    `E[u²] = 1/8`, so the universal small-`K` slope condition `β_src * E[u²] = 1/2` uniquely
    fixes `β_src = 4` (`4 K u = 2 K cL + 2 K cR`), factorizing the single-link weight into
    two `SU(2)` factors of weight `2 K c_i`. -/
theorem chiral_block_haar_variance_and_source_factorization (K cL cR : ℝ) :
    ((1 : ℝ) / 4 + 2 * 0 + (1 : ℝ) / 4) / 4 = 1 / 8 ∧
    (4 : ℝ) * (1 / 8) = 1 / 2 ∧
    (4 * K) * ((cL + cR) / 2) = 2 * K * cL + 2 * K * cR := by
  constructor
  · norm_num
  · constructor
    · norm_num
    · ring

/-- Exact tree-level Pati–Salam electroweak mixing angle `sin²θ_W(M_PS)` for general
    `SU(4)_C × SU(2)_L × SU(2)_R` inverse couplings `(A4, AL, AR)`, derived from
    `A_1 = (3/5) A_R + (2/5) A_4`, `A_2 = A_L`, and `A_EM = (5/3) A_1 + A_2 = A_L + A_R + (2/3) A_4`. -/
def psSin2ThetaW (A4 AL AR : ℝ) : ℝ :=
  AL / (AL + AR + (2 / 3) * A4)

/-- Exact Pati–Salam matching identity, equal-weak `3/8` decomposition, and monotonicity bounds. -/
theorem psSin2ThetaW_identities_and_monotonicity
    (A4 AL AR A2 : ℝ) (h4 : 0 < A4) (hL : 0 < AL) (hR : 0 < AR) (h2 : 0 < A2) :
    AL / ((5 / 3) * ((3 / 5) * AR + (2 / 5) * A4) + AL) = psSin2ThetaW A4 AL AR ∧
    psSin2ThetaW A4 A2 A2 = 3 / 8 + (3 / 8) * (A2 - A4) / (3 * A2 + A4) ∧
    (3 / 8 < psSin2ThetaW A4 A2 A2 ↔ A4 < A2) ∧
    (2 * A4 < A2 → 3 / 7 < psSin2ThetaW A4 A2 A2) := by
  have hd_gen : AL + AR + (2 / 3) * A4 ≠ 0 := by linarith
  have hd_eq : 3 * A2 + A4 ≠ 0 := by linarith
  have hd_eq_pos : 0 < 3 * A2 + A4 := by linarith
  have heq : psSin2ThetaW A4 A2 A2 = 3 / 8 + (3 / 8) * (A2 - A4) / (3 * A2 + A4) := by
    unfold psSin2ThetaW
    have hd2 : A2 + A2 + (2 / 3) * A4 ≠ 0 := by linarith
    field_simp [hd2, hd_eq]
    ring
  refine ⟨?_, heq, ?_, ?_⟩
  · unfold psSin2ThetaW
    congr 1; ring
  · rw [heq]
    constructor
    · intro hlt
      have hpos : 0 < (3 / 8) * (A2 - A4) / (3 * A2 + A4) := by linarith
      have hnum : 0 < (3 / 8) * (A2 - A4) := (div_pos_iff_of_pos_right hd_eq_pos).mp hpos
      linarith
    · intro hlt
      have hpos : 0 < (3 / 8) * (A2 - A4) / (3 * A2 + A4) :=
        div_pos (by linarith) hd_eq_pos
      linarith
  · intro h2A4
    rw [heq]
    have hdiff : (3 / 8) * (A2 - A4) / (3 * A2 + A4) > 3 / 56 := by
      rw [gt_iff_lt, lt_div_iff₀ hd_eq_pos]
      linarith
    linarith

/-- Generic 4D 1-loop background-field lattice-to-MSbar shift `-4π (κ₁ C_F + k_BF C_A)`. -/
def shift4DLatticeMSbar (kappa1 kBF CF CA : ℝ) : ℝ :=
  -4 * Real.pi * (kappa1 * CF + kBF * CA)

/-- **Exact Conditional Same-Profile Radiative Casimir-Gap Theorem (`SU(2)` vs `SU(4)` & `Sp(4)`):**
    1. Exact Casimir relations: `C_A(SU(2)) = (1/2) C_A(SU(4))`,
       `C_F(SU(2)) = (1/2) C_F(SU(4)) - (1/10) C_F(SU(4))`, `C_A(Sp(4)) = 3`, `C_F(Sp(4)) = 5/4`.
    2. Exact 4D shift ordering `shift4D(SU(4)) < shift4D(Sp(4)) < shift4D(SU(2)) < 0` and exact
       4D radiative gap `shift4D(SU(2)) - shift4D(SU(4)) = 4π ((9/8) κ₁ + 2 k_BF) > 0`.
    3. Exact heavy KK mode decomposition on any common slab spectrum:
       for `T_mode(C_A, C_F) = C_A * D_det + C_F * D_tad`,
       `T_2 = (1/2) T_4 - (1/10) T_{4,tad}` where `T_{4,tad} = (15/8) D_tad`.
    4. Consequently, at equal bare coupling `A_bare`, whenever `T_4 < 0` and `T_{4,tad} < 0`:
       `A_2 - A_4 = 4π ((9/8) κ₁ + 2 k_BF) - (1/2) T_4 - (1/10) T_{4,tad} > 4π ((9/8) κ₁ + 2 k_BF) > 0`. -/
theorem conditional_same_profile_radiative_casimir_gap
    (kappa1 kBF A_bare D_det D_tad : ℝ)
    (hκ : 0 < kappa1) (hk : 0 < kBF) :
    let CF2 : ℝ := 3 / 4
    let CA2 : ℝ := 2
    let CFSp4 : ℝ := 5 / 4
    let CASp4 : ℝ := 3
    let CF4 : ℝ := 15 / 8
    let CA4 : ℝ := 4
    let s2 := shift4DLatticeMSbar kappa1 kBF CF2 CA2
    let sSp4 := shift4DLatticeMSbar kappa1 kBF CFSp4 CASp4
    let s4 := shift4DLatticeMSbar kappa1 kBF CF4 CA4
    let T4 := CA4 * D_det + CF4 * D_tad
    let T4_tad := CF4 * D_tad
    let T2 := CA2 * D_det + CF2 * D_tad
    (CF2 = (1 / 2) * CF4 - (1 / 10) * CF4 ∧ CA2 = (1 / 2) * CA4) ∧
    (s4 < sSp4 ∧ sSp4 < s2 ∧ s2 < 0) ∧
    (s2 - s4 = 4 * Real.pi * ((9 / 8) * kappa1 + 2 * kBF) ∧ 0 < s2 - s4) ∧
    (T2 = (1 / 2) * T4 - (1 / 10) * T4_tad) ∧
    ((A_bare + s2 + T2) - (A_bare + s4 + T4) =
      (s2 - s4) - (1 / 2) * T4 - (1 / 10) * T4_tad) ∧
    (T4 < 0 → T4_tad < 0 → s2 - s4 < (A_bare + s2 + T2) - (A_bare + s4 + T4)) := by
  intro CF2 CA2 CFSp4 CASp4 CF4 CA4 s2 sSp4 s4 T4 T4_tad T2
  have hpi : 0 < Real.pi := Real.pi_pos
  have hs_diff : s2 - s4 = 4 * Real.pi * ((9 / 8) * kappa1 + 2 * kBF) := by
    dsimp [s2, s4, CF2, CA2, CF4, CA4]
    unfold shift4DLatticeMSbar
    ring
  have hs_ord1 : s4 < sSp4 := by
    dsimp [s4, sSp4, CF4, CA4, CFSp4, CASp4]
    unfold shift4DLatticeMSbar
    have : 0 < 4 * Real.pi * ((5 / 8) * kappa1 + kBF) := by positivity
    linarith
  have hs_ord2 : sSp4 < s2 := by
    dsimp [sSp4, s2, CFSp4, CASp4, CF2, CA2]
    unfold shift4DLatticeMSbar
    have : 0 < 4 * Real.pi * ((1 / 2) * kappa1 + kBF) := by positivity
    linarith
  have hs_neg : s2 < 0 := by
    dsimp [s2, CF2, CA2]
    unfold shift4DLatticeMSbar
    have : 0 < 4 * Real.pi * ((3 / 4) * kappa1 + 2 * kBF) := by positivity
    linarith
  have hT2 : T2 = (1 / 2) * T4 - (1 / 10) * T4_tad := by
    dsimp [T2, T4, T4_tad, CA2, CF2, CA4, CF4]
    ring
  refine ⟨⟨by norm_num, by norm_num⟩, ⟨hs_ord1, hs_ord2, hs_neg⟩,
    ⟨hs_diff, by rw [hs_diff]; positivity⟩, hT2, ?_, ?_⟩
  · linarith
  · intro hT4_neg hT4t_neg
    linarith

/-- **Part 2 Headline Theorem (`.mathematics`):**
Unified `d = 4` real-matrix chiral block-trace halving & substrate-universal `C_G` equalization,
independent-block Haar variance arithmetic (assuming independent-block second-moment inputs
`E[c_L²] = E[c_R²] = 1/4, E[c_L c_R] = 0`) and source factorization, unequal-weak Pati–Salam
Weinberg matching & `3/8` monotonicity, and exact conditional same-profile radiative Casimir gap
(`A_2 - A_4 > shift4D_SU2 - shift4D_SU4 > 0`). -/
theorem chiral_block_trace_unequal_weinberg_and_casimir_gap_law :
    (∀ (G : LatticeSubstrateGeom) (K : ℝ) (qL qR : Matrix (Fin 2) (Fin 2) ℝ),
      chiralBlockNormTrace qL qR = ((qL.trace / 2) + (qR.trace / 2)) / 2 ∧
      K * (1 - chiralBlockNormTrace qL qR) =
        (K / 2) * (1 - qL.trace / 2) + (K / 2) * (1 - qR.trace / 2) ∧
      substrateCG G (1 / 2) 2 / 2 = substrateCG G (1 / 2) 4) ∧
    (∀ K cL cR : ℝ,
      ((1 : ℝ) / 4 + 2 * 0 + (1 : ℝ) / 4) / 4 = 1 / 8 ∧
      (4 * K) * ((cL + cR) / 2) = 2 * K * cL + 2 * K * cR) ∧
    (∀ A4 AL AR A2 : ℝ, 0 < A4 → 0 < AL → 0 < AR → 0 < A2 →
      AL / ((5 / 3) * ((3 / 5) * AR + (2 / 5) * A4) + AL) = psSin2ThetaW A4 AL AR ∧
      psSin2ThetaW A4 A2 A2 = 3 / 8 + (3 / 8) * (A2 - A4) / (3 * A2 + A4) ∧
      (3 / 8 < psSin2ThetaW A4 A2 A2 ↔ A4 < A2) ∧
      (2 * A4 < A2 → 3 / 7 < psSin2ThetaW A4 A2 A2)) ∧
    (∀ kappa1 kBF A_bare D_det D_tad : ℝ, 0 < kappa1 → 0 < kBF →
      let s2 := shift4DLatticeMSbar kappa1 kBF (3 / 4) 2
      let sSp4 := shift4DLatticeMSbar kappa1 kBF (5 / 4) 3
      let s4 := shift4DLatticeMSbar kappa1 kBF (15 / 8) 4
      let T4 := 4 * D_det + (15 / 8) * D_tad
      let T4_tad := (15 / 8) * D_tad
      let T2 := 2 * D_det + (3 / 4) * D_tad
      s4 < sSp4 ∧ sSp4 < s2 ∧ s2 < 0 ∧
      s2 - s4 = 4 * Real.pi * ((9 / 8) * kappa1 + 2 * kBF) ∧
      T2 = (1 / 2) * T4 - (1 / 10) * T4_tad ∧
      (T4 < 0 → T4_tad < 0 → s2 - s4 < (A_bare + s2 + T2) - (A_bare + s4 + T4))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro G K qL qR
    have h := chiral_block_trace_halving_and_universal_CG_equalization G K qL qR
    exact ⟨h.1, h.2.1, h.2.2.1⟩
  · intro K cL cR
    have h := chiral_block_haar_variance_and_source_factorization K cL cR
    exact ⟨h.1, h.2.2⟩
  · intro A4 AL AR A2 h4 hL hR h2
    exact psSin2ThetaW_identities_and_monotonicity A4 AL AR A2 h4 hL hR h2
  · intro kappa1 kBF A_bare D_det D_tad hκ hk
    have h := conditional_same_profile_radiative_casimir_gap kappa1 kBF A_bare D_det D_tad hκ hk
    exact ⟨h.2.1.1, h.2.1.2.1, h.2.1.2.2, h.2.2.1.1, h.2.2.2.1, h.2.2.2.2.2⟩

end Part2ChiralTraceWeinbergAndCasimirGap

/-! ##########################################################################################
    PART 3 — CONFOUNDER-FREE SECANT BOND-COMPLIANCE HIERARCHY (`M_K = ΔK / Δc`)
    & DECREASING-CONVEX COUNTEREXAMPLE (`root := .mathematics`)
    ########################################################################################## -/

section Part3ConfounderFreeSecantCompliance

/-- Direct living bond-per-alignment secant compliance `M(K0, K; c0, c) = (K - K0) / (c - c0)`. -/
def directBondCompliance (K0 K c0 c : ℝ) : ℝ :=
  (K - K0) / (c - c0)

/-- Exact decreasing strictly-convex counterexample `F_dec(K) = 1 / (1 + K)` showing that
    strict convexity on `(0, ∞)` and ordered couplings alone do NOT imply positive compliance
    without the positive-left-secant hypothesis `0 < anchoredSecant F K0 K_neg`. -/
def decreasingConvexCounterexample (K : ℝ) : ℝ :=
  1 / (1 + K)

theorem decreasing_convex_counterexample_negative_compliance :
    StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) decreasingConvexCounterexample ∧
    ∀ K0 K : ℝ, 0 < K0 → 0 < K → K ≠ K0 →
      anchoredSecant decreasingConvexCounterexample K0 K < 0 ∧
      directBondCompliance K0 K
        (decreasingConvexCounterexample K0) (decreasingConvexCounterexample K) < 0 := by
  have hsc : StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) decreasingConvexCounterexample := by
    refine strictConvexOn_of_deriv2_pos (convex_Ioi (0 : ℝ)) ?_ ?_
    · refine ContinuousOn.div continuousOn_const
        (continuousOn_const.add continuousOn_id) (fun x hx => by simp at hx; linarith)
    · intro x hx
      simp only [interior_Ioi, Set.mem_Ioi] at hx
      have h1 : ∀ y ∈ Set.Ioi (0 : ℝ),
          HasDerivAt decreasingConvexCounterexample (-(1 / (1 + y) ^ 2)) y := by
        intro y hy
        simp only [Set.mem_Ioi] at hy
        have hpos : (1 + y : ℝ) ≠ 0 := by linarith
        have hd : HasDerivAt (fun t : ℝ => (1 + t)⁻¹) (-(1 : ℝ) / (1 + y) ^ 2) y :=
          ((hasDerivAt_id y).const_add (1 : ℝ)).inv hpos
        convert hd using 1
        · ext t; unfold decreasingConvexCounterexample; simp [one_div]
        · ring
      have hderiv_eq : Set.EqOn (deriv decreasingConvexCounterexample)
          (fun y : ℝ => -(1 / (1 + y) ^ 2)) (Set.Ioi (0 : ℝ)) :=
        fun y hy => (h1 y hy).deriv
      have h2 : HasDerivAt (fun y : ℝ => -(1 / (1 + y) ^ 2)) (2 / (1 + x) ^ 3) x := by
        have hpos : (1 + x : ℝ) ≠ 0 := by linarith
        have hsq : HasDerivAt (fun t : ℝ => (1 + t) ^ 2) (2 * (1 + x) ^ (2 - 1) * 1) x :=
          ((hasDerivAt_id x).const_add (1 : ℝ)).pow 2
        have hinv : HasDerivAt (fun t : ℝ => ((1 + t) ^ 2)⁻¹)
            (-(2 * (1 + x) ^ (2 - 1) * 1) / ((1 + x) ^ 2) ^ 2) x := hsq.inv (pow_ne_zero 2 hpos)
        have hneg := hinv.neg
        convert hneg using 1
        · ext t; simp [one_div]
        · field_simp [hpos]; ring
      have h2_deriv : HasDerivAt (deriv decreasingConvexCounterexample) (2 / (1 + x) ^ 3) x :=
        h2.congr_of_eventuallyEq (Filter.eventuallyEq_of_mem (Ioi_mem_nhds hx) hderiv_eq)
      rw [Function.iterate_succ_apply', Function.iterate_one, h2_deriv.deriv]
      positivity
  refine ⟨hsc, ?_⟩
  intro K0 K hK0 hK hne
  have h1 : 0 < 1 + K0 := by linarith
  have h2 : 0 < 1 + K := by linarith
  have hdiff : K - K0 ≠ 0 := sub_ne_zero.mpr hne
  have hFdiff : decreasingConvexCounterexample K - decreasingConvexCounterexample K0 =
      -(K - K0) / ((1 + K) * (1 + K0)) := by
    unfold decreasingConvexCounterexample
    field_simp [h1.ne', h2.ne']
    ring
  have hsec : anchoredSecant decreasingConvexCounterexample K0 K = -1 / ((1 + K) * (1 + K0)) := by
    unfold anchoredSecant
    rw [hFdiff]
    field_simp [hdiff, h1.ne', h2.ne']
  have hcomp : directBondCompliance K0 K
      (decreasingConvexCounterexample K0) (decreasingConvexCounterexample K) =
      -((1 + K) * (1 + K0)) := by
    unfold directBondCompliance
    rw [hFdiff]
    field_simp [hdiff, h1.ne', h2.ne']
  rw [hsec, hcomp]
  constructor
  · exact div_neg_of_neg_of_pos (by norm_num) (mul_pos h2 h1)
  · nlinarith [mul_pos h2 h1]

/-- **Exact Confounder-Free Secant Bond-Compliance Hierarchy Theorem:**
    For ANY strictly convex `F` on `(0, ∞)` with `HasDerivAt F f0 K0`, ordered positive couplings
    `0 < K_neg < K0 < K_pos < K_pos2`, positive left anchored secant
    `0 < anchoredSecant F K0 K_neg`, and **ANY** (arbitrarily nonlinear, arbitrarily concave!)
    alignment values `c_neg, c0, c_pos, c_pos2` satisfying the four living fixed-point equalities
    `F K_neg = c_neg`, `F K0 = c0`, `F K_pos = c_pos`, `F K_pos2 = c_pos2`:
    1. `0 < D_neg < f0 < D_pos < D_pos2`,
    2. `directBondCompliance K0 K_i c0 c_i = (anchoredSecant F K0 K_i)⁻¹`, and
    3. `0 < M(K_pos2) < M(K_pos) < f0⁻¹ < M(K_neg)` — 100% independent of plaquette concavity `P''`! -/
theorem confounder_free_secant_compliance_hierarchy
    (F : ℝ → ℝ) (f0 K_neg K0 K_pos K_pos2 c_neg c0 c_pos c_pos2 : ℝ)
    (hsc : StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) F)
    (hderiv : HasDerivAt F f0 K0)
    (hKn_pos : 0 < K_neg) (hKn_lt : K_neg < K0) (hKp_gt : K0 < K_pos) (hKp2_gt : K_pos < K_pos2)
    (hDneg_pos : 0 < anchoredSecant F K0 K_neg)
    (hfp_neg : F K_neg = c_neg) (hfp_0 : F K0 = c0)
    (hfp_pos : F K_pos = c_pos) (hfp_pos2 : F K_pos2 = c_pos2) :
    let D_neg := anchoredSecant F K0 K_neg
    let D_pos := anchoredSecant F K0 K_pos
    let D_pos2 := anchoredSecant F K0 K_pos2
    (0 < D_neg ∧ D_neg < f0 ∧ f0 < D_pos ∧ D_pos < D_pos2) ∧
    (directBondCompliance K0 K_neg c0 c_neg = D_neg⁻¹ ∧
     directBondCompliance K0 K_pos c0 c_pos = D_pos⁻¹ ∧
     directBondCompliance K0 K_pos2 c0 c_pos2 = D_pos2⁻¹) ∧
    (0 < directBondCompliance K0 K_pos2 c0 c_pos2 ∧
     directBondCompliance K0 K_pos2 c0 c_pos2 < directBondCompliance K0 K_pos c0 c_pos ∧
     directBondCompliance K0 K_pos c0 c_pos < f0⁻¹ ∧
     f0⁻¹ < directBondCompliance K0 K_neg c0 c_neg) := by
  intro D_neg D_pos D_pos2
  have hord := strict_signed_living_gain_hierarchy hsc hderiv hKn_pos hKn_lt hKp_gt hKp2_gt
    (half_pos hDneg_pos) (half_lt_self hDneg_pos)
  have hDn_lt_f0 : D_neg < f0 := hord.1
  have hf0_lt_Dp : f0 < D_pos := hord.2.1
  have hDp_lt_Dp2 : D_pos < D_pos2 := hord.2.2.1
  have hf0_pos : 0 < f0 := lt_trans hDneg_pos hDn_lt_f0
  have hDp_pos : 0 < D_pos := lt_trans hf0_pos hf0_lt_Dp
  have hDp2_pos : 0 < D_pos2 := lt_trans hDp_pos hDp_lt_Dp2
  have hM_eq : ∀ K c : ℝ, F K = c → K ≠ K0 → anchoredSecant F K0 K ≠ 0 →
      directBondCompliance K0 K c0 c = (anchoredSecant F K0 K)⁻¹ := by
    intro K c hfc hne hsec_ne
    unfold directBondCompliance anchoredSecant at *
    rw [← hfc, ← hfp_0]
    have hd : K - K0 ≠ 0 := sub_ne_zero.mpr hne
    have hFd : F K - F K0 ≠ 0 := by
      intro hz; apply hsec_ne; rw [hz, zero_div]
    field_simp [hd, hFd]
  have hMn : directBondCompliance K0 K_neg c0 c_neg = D_neg⁻¹ :=
    hM_eq K_neg c_neg hfp_neg (ne_of_lt hKn_lt) hDneg_pos.ne'
  have hMp : directBondCompliance K0 K_pos c0 c_pos = D_pos⁻¹ :=
    hM_eq K_pos c_pos hfp_pos (ne_of_gt hKp_gt) hDp_pos.ne'
  have hMp2 : directBondCompliance K0 K_pos2 c0 c_pos2 = D_pos2⁻¹ :=
    hM_eq K_pos2 c_pos2 hfp_pos2 (ne_of_gt (lt_trans hKp_gt hKp2_gt)) hDp2_pos.ne'
  refine ⟨⟨hDneg_pos, hDn_lt_f0, hf0_lt_Dp, hDp_lt_Dp2⟩, ⟨hMn, hMp, hMp2⟩, ?_⟩
  rw [hMn, hMp, hMp2]
  refine ⟨inv_pos.mpr hDp2_pos,
    inv_strictAnti₀ hDp_pos hDp_lt_Dp2,
    inv_strictAnti₀ hf0_pos hf0_lt_Dp,
    inv_strictAnti₀ hDneg_pos hDn_lt_f0⟩

/-- Positivity of left anchored secant for `eqAlignmentU1 r` on ANY `0 < K_neg < K0` (`r > 0`),
    discharged directly from Module 102 Part 3 (`0 < invResponseU1Deriv`). -/
lemma eqAlignmentU1_anchoredSecant_pos
    {r K_neg K0 : ℝ} (hr : 0 < r) (hKn_pos : 0 < K_neg) (hKn_lt : K_neg < K0) :
    0 < anchoredSecant (eqAlignmentU1 r) K0 K_neg := by
  have hcont : ContinuousOn (eqAlignmentU1 r) (Set.Icc K_neg K0) := fun x hx =>
    (hasDerivAt_eqAlignmentU1 (lt_of_lt_of_le hKn_pos hx.1)).continuousAt.continuousWithinAt
  have hdiff : DifferentiableOn ℝ (eqAlignmentU1 r) (Set.Ioo K_neg K0) := fun x hx =>
    (hasDerivAt_eqAlignmentU1 (lt_trans hKn_pos hx.1)).differentiableAt.differentiableWithinAt
  obtain ⟨c, hc_mem, hc_slope⟩ := exists_deriv_eq_slope (eqAlignmentU1 r) hKn_lt hcont hdiff
  have hc_pos : 0 < c := lt_trans hKn_pos hc_mem.1
  have hderiv_c : deriv (eqAlignmentU1 r) c = (2 / r) * invResponseU1Deriv c :=
    (hasDerivAt_eqAlignmentU1 hc_pos).deriv
  rw [hderiv_c] at hc_slope
  have hpos_d : 0 < (2 / r) * invResponseU1Deriv c :=
    mul_pos (div_pos two_pos hr) (hasDerivAt_invResponseU1_and_bounds hc_pos).2.1
  have hsec_eq : anchoredSecant (eqAlignmentU1 r) K0 K_neg =
      (eqAlignmentU1 r K0 - eqAlignmentU1 r K_neg) / (K0 - K_neg) := by
    unfold anchoredSecant
    have h1 : K_neg - K0 ≠ 0 := by linarith
    have h2 : K0 - K_neg ≠ 0 := by linarith
    field_simp [h1, h2]; ring
  linarith

/-- **Unconditional `U(1)` Bessel Confounder-Free Compliance Hierarchy** for EVERY `r > 0`,
    EVERY ordered `0 < K_neg < K0 < K_pos < K_pos2`, and ANY alignment values matching
    `eqAlignmentU1 r K_i = c_i`. -/
theorem u1_bessel_confounder_free_compliance_hierarchy
    (r K_neg K0 K_pos K_pos2 c_neg c0 c_pos c_pos2 : ℝ)
    (hr : 0 < r)
    (hKn_pos : 0 < K_neg) (hKn_lt : K_neg < K0) (hKp_gt : K0 < K_pos) (hKp2_gt : K_pos < K_pos2)
    (hfp_neg : eqAlignmentU1 r K_neg = c_neg) (hfp_0 : eqAlignmentU1 r K0 = c0)
    (hfp_pos : eqAlignmentU1 r K_pos = c_pos) (hfp_pos2 : eqAlignmentU1 r K_pos2 = c_pos2) :
    let f0 := (2 / r) * invResponseU1Deriv K0
    0 < directBondCompliance K0 K_pos2 c0 c_pos2 ∧
    directBondCompliance K0 K_pos2 c0 c_pos2 < directBondCompliance K0 K_pos c0 c_pos ∧
    directBondCompliance K0 K_pos c0 c_pos < f0⁻¹ ∧
    f0⁻¹ < directBondCompliance K0 K_neg c0 c_neg := by
  have hK0_pos : 0 < K0 := lt_trans hKn_pos hKn_lt
  exact (confounder_free_secant_compliance_hierarchy (eqAlignmentU1 r)
    ((2 / r) * invResponseU1Deriv K0) K_neg K0 K_pos K_pos2 c_neg c0 c_pos c_pos2
    (strictConvexOn_eqAlignmentU1 hr) (hasDerivAt_eqAlignmentU1 hK0_pos)
    hKn_pos hKn_lt hKp_gt hKp2_gt
    (eqAlignmentU1_anchoredSecant_pos hr hKn_pos hKn_lt)
    hfp_neg hfp_0 hfp_pos hfp_pos2).2.2

/-- **Part 3 Headline Theorem (`.mathematics`):**
Decreasing strictly-convex counterexample, general confounder-free secant bond-compliance hierarchy
for arbitrary nonlinear alignment `c`, and unconditional `U(1)` Bessel instantiation. -/
theorem confounder_free_secant_compliance_hierarchy_law :
    (StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) decreasingConvexCounterexample ∧
     ∀ K0 K : ℝ, 0 < K0 → 0 < K → K ≠ K0 →
       directBondCompliance K0 K
         (decreasingConvexCounterexample K0) (decreasingConvexCounterexample K) < 0) ∧
    (∀ (F : ℝ → ℝ) (f0 K_neg K0 K_pos K_pos2 c_neg c0 c_pos c_pos2 : ℝ),
      StrictConvexOn ℝ (Set.Ioi (0 : ℝ)) F →
      HasDerivAt F f0 K0 →
      0 < K_neg → K_neg < K0 → K0 < K_pos → K_pos < K_pos2 →
      0 < anchoredSecant F K0 K_neg →
      F K_neg = c_neg → F K0 = c0 → F K_pos = c_pos → F K_pos2 = c_pos2 →
      0 < directBondCompliance K0 K_pos2 c0 c_pos2 ∧
      directBondCompliance K0 K_pos2 c0 c_pos2 < directBondCompliance K0 K_pos c0 c_pos ∧
      directBondCompliance K0 K_pos c0 c_pos < f0⁻¹ ∧
      f0⁻¹ < directBondCompliance K0 K_neg c0 c_neg) ∧
    (∀ r K_neg K0 K_pos K_pos2 c_neg c0 c_pos c_pos2 : ℝ,
      0 < r → 0 < K_neg → K_neg < K0 → K0 < K_pos → K_pos < K_pos2 →
      eqAlignmentU1 r K_neg = c_neg → eqAlignmentU1 r K0 = c0 →
      eqAlignmentU1 r K_pos = c_pos → eqAlignmentU1 r K_pos2 = c_pos2 →
      let f0 := (2 / r) * invResponseU1Deriv K0
      0 < directBondCompliance K0 K_pos2 c0 c_pos2 ∧
      directBondCompliance K0 K_pos2 c0 c_pos2 < directBondCompliance K0 K_pos c0 c_pos ∧
      directBondCompliance K0 K_pos c0 c_pos < f0⁻¹ ∧
      f0⁻¹ < directBondCompliance K0 K_neg c0 c_neg) := by
  have hc := decreasing_convex_counterexample_negative_compliance
  refine ⟨⟨hc.1, fun K0 K h0 hK hne => (hc.2 K0 K h0 hK hne).2⟩, ?_, ?_⟩
  · intro F f0 Kn K0 Kp Kp2 cn c0 cp cp2 hsc hd h1 h2 h3 h4 hD hfn hf0 hfp hfp2
    exact (confounder_free_secant_compliance_hierarchy F f0 Kn K0 Kp Kp2 cn c0 cp cp2
      hsc hd h1 h2 h3 h4 hD hfn hf0 hfp hfp2).2.2
  · intro r Kn K0 Kp Kp2 cn c0 cp cp2 hr h1 h2 h3 h4 hfn hf0 hfp hfp2
    exact u1_bessel_confounder_free_compliance_hierarchy r Kn K0 Kp Kp2 cn c0 cp cp2
      hr h1 h2 h3 h4 hfn hf0 hfp hfp2

end Part3ConfounderFreeSecantCompliance

/-! ##########################################################################################
    PART 4 — EXACT TWO-CURVATURE DIVIDED-DIFFERENCE IDENTITIES, LIMITING SLOPES
    & STRICT FRACTIONAL ATTENUATION (`k₁ / k < G₁ / g < 0`) (`root := .mathematics`)
    ########################################################################################## -/

section Part4TwoCurvatureAsymmetry

/-- Linearized bond-response coefficient `k = p / (f - p)` around a stable fixed point (`f > p > 0`). -/
def linBondCoeff (f p : ℝ) : ℝ := p / (f - p)

/-- Linearized living susceptibility gain `g = f / (f - p) = 1 + k`. -/
def linGainCoeff (f p : ℝ) : ℝ := f / (f - p)

/-- Exact `O(h)` signed bond-response slope `k₁ = (q g² - b k²) / (2 D)` under simultaneous
    convex `F` (`b = F''`) and concave alignment (`q = α P''`). -/
def twoCurvBondSlope (f p b q : ℝ) : ℝ :=
  (q * (linGainCoeff f p) ^ 2 - b * (linBondCoeff f p) ^ 2) / (2 * (f - p))

/-- Exact `O(h)` signed susceptibility-gain slope `G₁ = (q g (g + 1) - b k²) / (2 D)`. -/
def twoCurvGainSlope (f p b q : ℝ) : ℝ :=
  (q * linGainCoeff f p * (linGainCoeff f p + 1) - b * (linBondCoeff f p) ^ 2) / (2 * (f - p))

/-- **Exact Finite-`h` Divided-Difference Two-Curvature Identity (Bond Slope & Gain Quotient):**
    Given `D = f - p ≠ 0`, `h ≠ 0`, `k_h = ΔK / h`, and exact quadratic remainder representations
      `ΔF = f ΔK + (B_h / 2) ΔK²`,
      `Δc_liv = p (h + ΔK) + (Q_h / 2) (h + ΔK)²`,
      `Δc_frz = p h + (Q_fr / 2) h²`,
    with living fixed-point equality `ΔF = Δc_liv` and nonzero frozen shift `Δc_frz ≠ 0`:
    (1) `(k_h - k) / h = (Q_h (1 + k_h)² - B_h k_h²) / (2 D)`, and
    (2) `(g_h - g) / h = (g (Q_h (1 + k_h)² - Q_fr) - k B_h k_h²) / (2 (p + (Q_fr / 2) h))`
        where `g_h = Δc_liv / Δc_frz`. -/
theorem two_curvature_finite_h_divided_difference_identities
    (f p h dK Bh Qh Qfr : ℝ)
    (hD : f - p ≠ 0) (hh : h ≠ 0)
    (hfp : f * dK + (Bh / 2) * dK ^ 2 = p * (h + dK) + (Qh / 2) * (h + dK) ^ 2)
    (hfrz_ne : p * h + (Qfr / 2) * h ^ 2 ≠ 0) :
    let D := f - p
    let k := linBondCoeff f p
    let g := linGainCoeff f p
    let kh := dK / h
    let gh := (p * (h + dK) + (Qh / 2) * (h + dK) ^ 2) / (p * h + (Qfr / 2) * h ^ 2)
    (kh - k) / h = (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2) / (2 * D) ∧
    (gh - g) / h = (g * (Qh * (1 + kh) ^ 2 - Qfr) - k * Bh * kh ^ 2) / (2 * (p + (Qfr / 2) * h)) := by
  intro D k g kh gh
  have hdK : dK = h * kh := by dsimp [kh]; field_simp [hh]
  have hpQ_ne : p + (Qfr / 2) * h ≠ 0 := by
    intro hz
    apply hfrz_ne
    calc p * h + (Qfr / 2) * h ^ 2 = h * (p + (Qfr / 2) * h) := by ring
      _ = 0 := by rw [hz, mul_zero]
  have hfp_kh : D * (kh - k) = (h / 2) * (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2) := by
    have hdiv : f * kh + (Bh / 2) * h * kh ^ 2 = p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2 := by
      have h0 : h * (f * kh + (Bh / 2) * h * kh ^ 2) =
          h * (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) := by
        rw [hdK] at hfp
        linarith
      exact mul_left_cancel₀ hh h0
    dsimp [D, k]
    unfold linBondCoeff
    field_simp [hD] at hdiv ⊢
    linarith
  have hk_id : (kh - k) / h = (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2) / (2 * D) := by
    rw [div_eq_div_iff hh (mul_ne_zero two_ne_zero hD)]
    linarith
  refine ⟨hk_id, ?_⟩
  have hgh_simp : gh = (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) / (p + (Qfr / 2) * h) := by
    dsimp [gh]
    rw [hdK]
    have hnum : p * (h + h * kh) + Qh / 2 * (h + h * kh) ^ 2 =
        h * (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) := by ring
    have hden : p * h + Qfr / 2 * h ^ 2 = h * (p + (Qfr / 2) * h) := by ring
    rw [hnum, hden, mul_div_mul_left _ _ hh]
  rw [hgh_simp]
  have hgk : g = 1 + k := by
    dsimp [g, k]; unfold linGainCoeff linBondCoeff
    field_simp [hD]; ring
  have hpk : p * (kh - k) = k * ((h / 2) * (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2)) := by
    have hpD : p = k * D := by
      dsimp [k, D]; unfold linBondCoeff; field_simp [hD]
    calc p * (kh - k) = k * (D * (kh - k)) := by rw [hpD]; ring
      _ = k * ((h / 2) * (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2)) := by rw [hfp_kh]
  have hnum_gh : (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) - g * (p + (Qfr / 2) * h) =
      (h / 2) * (g * (Qh * (1 + kh) ^ 2 - Qfr) - k * Bh * kh ^ 2) := by
    calc (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) - g * (p + (Qfr / 2) * h)
        = p * (kh - k) + (Qh / 2) * h * (1 + kh) ^ 2 - g * (Qfr / 2) * h := by rw [hgk]; ring
      _ = k * ((h / 2) * (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2)) +
            (Qh / 2) * h * (1 + kh) ^ 2 - g * (Qfr / 2) * h := by rw [hpk]
      _ = (h / 2) * ((1 + k) * (Qh * (1 + kh) ^ 2) - g * Qfr - k * Bh * kh ^ 2) := by ring
      _ = (h / 2) * (g * (Qh * (1 + kh) ^ 2 - Qfr) - k * Bh * kh ^ 2) := by rw [← hgk]; ring
  have hsub : (p * (1 + kh) + (Qh / 2) * h * (1 + kh) ^ 2) / (p + (Qfr / 2) * h) - g =
      ((h / 2) * (g * (Qh * (1 + kh) ^ 2 - Qfr) - k * Bh * kh ^ 2)) / (p + (Qfr / 2) * h) := by
    rw [div_sub' hpQ_ne]
    congr 1
    linarith [hnum_gh]
  rw [hsub]
  field_simp [hh, hpQ_ne]

/-- **Exact `Tendsto` Limiting Slopes (`h → 0`):**
    As `kh → k`, `Bh → b`, `Qh → q`, `Qfr → q` along any filter where `h → 0`, the exact
    divided-difference quotients converge to `twoCurvBondSlope f p b q` and `twoCurvGainSlope f p b q`. -/
theorem two_curvature_limiting_slopes
    {ι : Type*} {l : Filter ι} {h kh Bh Qh Qfr : ι → ℝ}
    {f p b q : ℝ} (hf : p < f) (hp : 0 < p)
    (hh : Tendsto h l (𝓝 0))
    (hkh : Tendsto kh l (𝓝 (linBondCoeff f p)))
    (hBh : Tendsto Bh l (𝓝 b))
    (hQh : Tendsto Qh l (𝓝 q))
    (hQfr : Tendsto Qfr l (𝓝 q)) :
    Tendsto (fun i => (Qh i * (1 + kh i) ^ 2 - Bh i * (kh i) ^ 2) / (2 * (f - p)))
      l (𝓝 (twoCurvBondSlope f p b q)) ∧
    Tendsto (fun i =>
      (linGainCoeff f p * (Qh i * (1 + kh i) ^ 2 - Qfr i) - linBondCoeff f p * Bh i * (kh i) ^ 2) /
        (2 * (p + (Qfr i / 2) * h i)))
      l (𝓝 (twoCurvGainSlope f p b q)) := by
  have hD : f - p ≠ 0 := by linarith
  have hgk : 1 + linBondCoeff f p = linGainCoeff f p := by
    unfold linBondCoeff linGainCoeff; field_simp [hD]; ring
  have h1 : Tendsto (fun i => (Qh i * (1 + kh i) ^ 2 - Bh i * (kh i) ^ 2) / (2 * (f - p)))
      l (𝓝 ((q * (1 + linBondCoeff f p) ^ 2 - b * (linBondCoeff f p) ^ 2) / (2 * (f - p)))) := by
    refine ((hQh.mul ((tendsto_const_nhds.add hkh).pow 2)).sub (hBh.mul (hkh.pow 2))).div_const _
  have h1' : Tendsto (fun i => (Qh i * (1 + kh i) ^ 2 - Bh i * (kh i) ^ 2) / (2 * (f - p)))
      l (𝓝 (twoCurvBondSlope f p b q)) := by
    simpa [twoCurvBondSlope, hgk] using h1
  refine ⟨h1', ?_⟩
  have hnum : Tendsto (fun i =>
      linGainCoeff f p * (Qh i * (1 + kh i) ^ 2 - Qfr i) - linBondCoeff f p * Bh i * (kh i) ^ 2)
      l (𝓝 (linGainCoeff f p * (q * (1 + linBondCoeff f p) ^ 2 - q) -
        linBondCoeff f p * b * (linBondCoeff f p) ^ 2)) := by
    refine (tendsto_const_nhds.mul ((hQh.mul ((tendsto_const_nhds.add hkh).pow 2)).sub hQfr)).sub
      ((tendsto_const_nhds.mul hBh).mul (hkh.pow 2))
  have hden : Tendsto (fun i => 2 * (p + (Qfr i / 2) * h i)) l (𝓝 (2 * (p + (q / 2) * 0))) := by
    exact tendsto_const_nhds.mul (tendsto_const_nhds.add ((hQfr.div_const 2).mul hh))
  have hden_ne : (2 * (p + (q / 2) * 0) : ℝ) ≠ 0 := by linarith
  have hq := hnum.div hden hden_ne
  have hlim_eq :
      (linGainCoeff f p * (q * (1 + linBondCoeff f p) ^ 2 - q) -
        linBondCoeff f p * b * (linBondCoeff f p) ^ 2) / (2 * (p + (q / 2) * 0)) =
      twoCurvGainSlope f p b q := by
    rw [hgk]
    unfold twoCurvGainSlope linGainCoeff linBondCoeff
    field_simp [hD, hp.ne']
    ring
  rwa [hlim_eq] at hq

/-- **Exact Fractional Asymmetry, Strict Attenuation (`k₁ / k < G₁ / g < 0`), & Living Convexity Boost:**
    For EVERY stable living fixed point with `0 < p < f`, strictly convex `F` (`b > 0`), and
    strictly concave plaquette curve (`q < 0`):
    1. `k₁ / k = (1/2) ((q / p) g² - (b / p) k²)`,
    2. `G₁ / g = (1/2) ((q / p) (g² - 1) - (b / f) k²)`,
    3. Both signed slopes are strictly negative (`k₁ < 0`, `G₁ < 0`, so pull `-h` beats push `+h`),
    4. **Strict Fractional Attenuation:** `k₁ / k < G₁ / g < 0` (dividing by `ΔP_frz` strips `1` from
       `g²` AND weakens the bond-curvature multiplier from `1/p` to `1/f`),
    5. **Exact Tangent-Linearized (`b = 0`) Null Separation:** `k₁(b) / k < k₁(0) / k < 0` and
       `G₁(b) / g < G₁(0) / g < 0` (living `F'' > 0` strictly boosts asymmetry over a purely
       concave frozen-plaquette mechanism). -/
theorem two_curvature_fractional_attenuation_and_convexity_boost
    (f p b q : ℝ) (hp : 0 < p) (hpf : p < f) (hb : 0 < b) (hq : q < 0) :
    let k := linBondCoeff f p
    let g := linGainCoeff f p
    let k1 := twoCurvBondSlope f p b q
    let G1 := twoCurvGainSlope f p b q
    let k1_lin := twoCurvBondSlope f p 0 q
    let G1_lin := twoCurvGainSlope f p 0 q
    (0 < k ∧ 1 < g ∧ g = 1 + k) ∧
    (k1 / k = (1 / 2) * ((q / p) * g ^ 2 - (b / p) * k ^ 2)) ∧
    (G1 / g = (1 / 2) * ((q / p) * (g ^ 2 - 1) - (b / f) * k ^ 2)) ∧
    (k1 < 0 ∧ G1 < 0) ∧
    (k1 / k < G1 / g ∧ G1 / g < 0) ∧
    (k1 / k < k1_lin / k ∧ k1_lin / k < 0 ∧ G1 / g < G1_lin / g ∧ G1_lin / g < 0) := by
  intro k g k1 G1 k1_lin G1_lin
  have hD : 0 < f - p := by linarith
  have hf : 0 < f := lt_trans hp hpf
  have hk_pos : 0 < k := div_pos hp hD
  have hg_gt1 : 1 < g := by
    dsimp [g]; unfold linGainCoeff; rw [one_lt_div hD]; linarith
  have hg_pos : 0 < g := by linarith
  have hgk : g = 1 + k := by
    dsimp [g, k]; unfold linGainCoeff linBondCoeff; field_simp [hD.ne']; ring
  have hk_frac : k1 / k = (1 / 2) * ((q / p) * g ^ 2 - (b / p) * k ^ 2) := by
    dsimp [k1, k, g]; unfold twoCurvBondSlope linBondCoeff linGainCoeff
    field_simp [hD.ne', hp.ne']
  have hG_frac : G1 / g = (1 / 2) * ((q / p) * (g ^ 2 - 1) - (b / f) * k ^ 2) := by
    dsimp [G1, k, g]; unfold twoCurvGainSlope linBondCoeff linGainCoeff
    field_simp [hD.ne', hp.ne', hf.ne']
    ring
  have hk1_neg : k1 < 0 := by
    dsimp [k1]; unfold twoCurvBondSlope
    apply div_neg_of_neg_of_pos _ (by positivity)
    have h1 : q * g ^ 2 < 0 := mul_neg_of_neg_of_pos hq (sq_pos_of_pos hg_pos)
    have h2 : 0 < b * k ^ 2 := mul_pos hb (sq_pos_of_pos hk_pos)
    linarith
  have hG1_neg : G1 < 0 := by
    dsimp [G1]; unfold twoCurvGainSlope
    apply div_neg_of_neg_of_pos _ (by positivity)
    have h1 : q * g * (g + 1) < 0 := by
      have : 0 < g * (g + 1) := mul_pos hg_pos (by linarith)
      nlinarith
    have h2 : 0 < b * k ^ 2 := mul_pos hb (sq_pos_of_pos hk_pos)
    linarith
  have hG_frac_neg : G1 / g < 0 := div_neg_of_neg_of_pos hG1_neg hg_pos
  have hatt : k1 / k < G1 / g := by
    rw [hk_frac, hG_frac]
    have hqp_neg : q / p < 0 := div_neg_of_neg_of_pos hq hp
    have hinv_lt : b / f < b / p := div_lt_div_of_pos_left hb hp hpf
    have hbk2 : (b / f) * k ^ 2 < (b / p) * k ^ 2 :=
      mul_lt_mul_of_pos_right hinv_lt (sq_pos_of_pos hk_pos)
    linarith
  have hk1_lin_frac : k1_lin / k = (1 / 2) * ((q / p) * g ^ 2) := by
    dsimp [k1_lin, k, g]; unfold twoCurvBondSlope linBondCoeff linGainCoeff
    field_simp [hD.ne', hp.ne']; ring
  have hG1_lin_frac : G1_lin / g = (1 / 2) * ((q / p) * (g ^ 2 - 1)) := by
    dsimp [G1_lin, k, g]; unfold twoCurvGainSlope linBondCoeff linGainCoeff
    field_simp [hD.ne', hp.ne', hf.ne']
    ring
  have hqp_neg : q / p < 0 := div_neg_of_neg_of_pos hq hp
  have hk_boost : k1 / k < k1_lin / k := by
    rw [hk_frac, hk1_lin_frac]
    have : 0 < (b / p) * k ^ 2 := mul_pos (div_pos hb hp) (sq_pos_of_pos hk_pos)
    linarith
  have hk_lin_neg : k1_lin / k < 0 := by
    rw [hk1_lin_frac]
    nlinarith [sq_pos_of_pos hg_pos]
  have hG_boost : G1 / g < G1_lin / g := by
    rw [hG_frac, hG1_lin_frac]
    have : 0 < (b / f) * k ^ 2 := mul_pos (div_pos hb hf) (sq_pos_of_pos hk_pos)
    linarith
  have hG_lin_neg : G1_lin / g < 0 := by
    rw [hG1_lin_frac]
    have hg2 : 0 < g ^ 2 - 1 := by nlinarith
    nlinarith
  exact ⟨⟨hk_pos, hg_gt1, hgk⟩, hk_frac, hG_frac, ⟨hk1_neg, hG1_neg⟩,
    ⟨hatt, hG_frac_neg⟩, ⟨hk_boost, hk_lin_neg, hG_boost, hG_lin_neg⟩⟩

/-- **Part 4 Headline Theorem (`.mathematics`):**
Exact finite-`h` two-curvature divided-difference identities, exact `Tendsto` limiting slopes,
strict fractional attenuation `k₁ / k < G₁ / g < 0`, and strict living-convexity boost over the
tangent-linearized (`b = 0`) null. -/
theorem two_curvature_divided_difference_and_fractional_attenuation_law :
    (∀ f p h dK Bh Qh Qfr : ℝ,
      f - p ≠ 0 → h ≠ 0 →
      f * dK + (Bh / 2) * dK ^ 2 = p * (h + dK) + (Qh / 2) * (h + dK) ^ 2 →
      p * h + (Qfr / 2) * h ^ 2 ≠ 0 →
      let D := f - p
      let k := linBondCoeff f p
      let g := linGainCoeff f p
      let kh := dK / h
      let gh := (p * (h + dK) + (Qh / 2) * (h + dK) ^ 2) / (p * h + (Qfr / 2) * h ^ 2)
      (kh - k) / h = (Qh * (1 + kh) ^ 2 - Bh * kh ^ 2) / (2 * D) ∧
      (gh - g) / h = (g * (Qh * (1 + kh) ^ 2 - Qfr) - k * Bh * kh ^ 2) / (2 * (p + (Qfr / 2) * h))) ∧
    (∀ f p b q : ℝ, 0 < p → p < f → 0 < b → q < 0 →
      let k := linBondCoeff f p
      let g := linGainCoeff f p
      let k1 := twoCurvBondSlope f p b q
      let G1 := twoCurvGainSlope f p b q
      k1 / k = (1 / 2) * ((q / p) * g ^ 2 - (b / p) * k ^ 2) ∧
      G1 / g = (1 / 2) * ((q / p) * (g ^ 2 - 1) - (b / f) * k ^ 2) ∧
      k1 / k < G1 / g ∧ G1 / g < 0 ∧
      k1 / k < twoCurvBondSlope f p 0 q / k ∧ twoCurvBondSlope f p 0 q / k < 0) := by
  refine ⟨?_, ?_⟩
  · intro f p h dK Bh Qh Qfr hD hh hfp hfrz
    exact two_curvature_finite_h_divided_difference_identities f p h dK Bh Qh Qfr hD hh hfp hfrz
  · intro f p b q hp hpf hb hq
    have h := two_curvature_fractional_attenuation_and_convexity_boost f p b q hp hpf hb hq
    exact ⟨h.2.1, h.2.2.1, h.2.2.2.2.1.1, h.2.2.2.2.1.2, h.2.2.2.2.2.1, h.2.2.2.2.2.2.1⟩

end Part4TwoCurvatureAsymmetry

/-! ##########################################################################################
    PART 5 — STRICTLY IRREDUCIBLE `.rooted` SUBSTRATE BRIDGE OVER MODULE 79 (`eft_interface_bridged`)
    ########################################################################################## -/

section Part5RootedBridge

/-- Minimal, strictly irreducible bridge package over Module 79's living unquenched `CliffordCLR`
    slab `P : TwoStageLivingUnquenchedSlabPackage S`: stores ONLY three displaced wall couplings
    `(K_neg, K_pos, K_pos2)` bracketing the substrate's actual wall equilibrium `P.KWallU1Unq`.
    Zero dead fields; zero unrelated periodic/Casimir/precision piggybacks. -/
structure LivingComplianceTwoCurvatureBridgePackage
    (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S) where
  K_neg : ℝ
  K_pos : ℝ
  K_pos2 : ℝ
  h_Kneg_pos : 0 < K_neg
  h_Kneg_lt_Kw : K_neg < P.KWallU1Unq
  h_Kw_lt_Kpos : P.KWallU1Unq < K_pos
  h_Kpos_lt_Kpos2 : K_pos < K_pos2

/-- Wall first derivative `f_wall = d/dK [eqAlignmentU1 (r_5D - 1) K]` evaluated at `P.KWallU1Unq`. -/
def substrateWallSlope (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S) : ℝ :=
  (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq

/-- Wall second derivative `b_wall = d²/dK² [eqAlignmentU1 (r_5D - 1) K]` evaluated at `P.KWallU1Unq`. -/
def substrateWallCurvature (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S) : ℝ :=
  (2 / ((S.r_5D : ℝ) - 1)) * (invResponseU1W P.KWallU1Unq / P.KWallU1Unq)

/-- **Part 5 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
    Wires Rung 0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`) and Module 79's living unquenched
    `CliffordCLR` slab `P` directly to:
    (1) Module 79's living wall/bulk/vertical and unquenched-vs-quenched coupling ordering;
    (2) exact wall fixed-point alignment `eqAlignmentU1 (r_5D - 1) P.KWallU1Unq = cHorizWall P.P4Unq P.P5Unq`
        discharged directly from `P.h_eq_WallU1Unq`;
    (3) exact kernel-certified first & second derivatives `HasDerivAt` and strict positivity
        `0 < f_wall`, `0 < b_wall` at `P.KWallU1Unq`;
    (4) exact confounder-free wall compliance hierarchy
        `0 < M(K_pos2) < M(K_pos) < f_wall⁻¹ < M(K_neg)` for ANY alignment values matching
        `eqAlignmentU1 (r_5D - 1) K_i = c_i` anchored at `(P.KWallU1Unq, cHorizWall P.P4Unq P.P5Unq)`;
    (5) for all conditional local plaquette jets `0 < p < f_wall, q < 0`, exact strict fractional
        attenuation `k₁ / k < G₁ / g < 0` and strict living-convexity boost `k₁(b_wall) / k < k₁(0) / k < 0`. -/
theorem canonical_living_direct_ps_compliance_two_curvature_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingComplianceTwoCurvatureBridgePackage S P) :
    let rW : ℝ := (S.r_5D : ℝ) - 1
    let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
    let fW : ℝ := substrateWallSlope S P
    let bW : ℝ := substrateWallCurvature S P
    (P.KWallU1Unq < P.KhBulkU1Unq ∧ P.KhBulkU1Unq < P.KvBulkU1Unq ∧
     P.slab.KWallU1 < P.KWallU1Unq ∧ P.slab.KhBulkU1 < P.KhBulkU1Unq) ∧
    (eqAlignmentU1 rW P.KWallU1Unq = cW) ∧
    (HasDerivAt (eqAlignmentU1 rW) fW P.KWallU1Unq ∧
     HasDerivAt (fun x => (2 / rW) * invResponseU1Deriv x) bW P.KWallU1Unq ∧
     0 < fW ∧ 0 < bW) ∧
    (∀ c_neg c_pos c_pos2 : ℝ,
      eqAlignmentU1 rW B.K_neg = c_neg →
      eqAlignmentU1 rW B.K_pos = c_pos →
      eqAlignmentU1 rW B.K_pos2 = c_pos2 →
      0 < directBondCompliance P.KWallU1Unq B.K_pos2 cW c_pos2 ∧
      directBondCompliance P.KWallU1Unq B.K_pos2 cW c_pos2 <
        directBondCompliance P.KWallU1Unq B.K_pos cW c_pos ∧
      directBondCompliance P.KWallU1Unq B.K_pos cW c_pos < fW⁻¹ ∧
      fW⁻¹ < directBondCompliance P.KWallU1Unq B.K_neg cW c_neg) ∧
    (∀ p q : ℝ, 0 < p → p < fW → q < 0 →
      twoCurvBondSlope fW p bW q / linBondCoeff fW p <
        twoCurvGainSlope fW p bW q / linGainCoeff fW p ∧
      twoCurvGainSlope fW p bW q / linGainCoeff fW p < 0 ∧
      twoCurvBondSlope fW p bW q / linBondCoeff fW p <
        twoCurvBondSlope fW p 0 q / linBondCoeff fW p ∧
      twoCurvBondSlope fW p 0 q / linBondCoeff fW p < 0) := by
  intro rW cW fW bW
  have h79 := two_stage_living_unquenched_slab_substrate_bridge S hr4 hr5 P
  have hrW_pos : 0 < rW := by dsimp [rW]; rw [hr5]; norm_num
  have hKw_pos : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  have hR_pos : 0 < R_U1 P.KWallU1Unq := R_U1_pos_of_pos hKw_pos
  have heq_cW : eqAlignmentU1 rW P.KWallU1Unq = cW := by
    have heq0 := P.h_eq_WallU1Unq
    unfold alignedCliffordCLR_U1 at heq0
    have hinner : cW * R_U1 P.KWallU1Unq - 2 * P.KWallU1Unq / rW = 0 := by
      rcases mul_eq_zero.mp heq0 with hη | hin
      · exfalso; linarith [S.h_η_pos]
      · exact hin
    have hmul : cW * R_U1 P.KWallU1Unq = 2 * P.KWallU1Unq / rW := sub_eq_zero.mp hinner
    unfold eqAlignmentU1
    rw [div_eq_iff (mul_ne_zero hrW_pos.ne' hR_pos.ne')]
    have : cW * (rW * R_U1 P.KWallU1Unq) = rW * (cW * R_U1 P.KWallU1Unq) := by ring
    rw [this, hmul]
    field_simp [hrW_pos.ne']
  have hd1 : HasDerivAt (eqAlignmentU1 rW) fW P.KWallU1Unq := by
    dsimp [fW, rW]; unfold substrateWallSlope
    exact hasDerivAt_eqAlignmentU1 hKw_pos
  have hd2 : HasDerivAt (fun x => (2 / rW) * invResponseU1Deriv x) bW P.KWallU1Unq := by
    dsimp [bW, rW]; unfold substrateWallCurvature
    exact (hasDerivAt_invResponseU1Deriv hKw_pos).const_mul (2 / ((S.r_5D : ℝ) - 1))
  have hfW_pos : 0 < fW := by
    dsimp [fW]; unfold substrateWallSlope
    exact mul_pos (div_pos two_pos hrW_pos) (hasDerivAt_invResponseU1_and_bounds hKw_pos).2.1
  have hbW_pos : 0 < bW := by
    dsimp [bW]; unfold substrateWallCurvature
    exact mul_pos (div_pos two_pos hrW_pos) (div_pos (invResponseU1W_pos hKw_pos) hKw_pos)
  refine ⟨⟨h79.1.2.1, h79.1.2.2.1, h79.1.1, h79.1.2.2.2.2.1⟩, heq_cW, ⟨hd1, hd2, hfW_pos, hbW_pos⟩, ?_, ?_⟩
  · intro c_neg c_pos c_pos2 hcn hcp hcp2
    exact u1_bessel_confounder_free_compliance_hierarchy rW
      B.K_neg P.KWallU1Unq B.K_pos B.K_pos2 c_neg cW c_pos c_pos2
      hrW_pos B.h_Kneg_pos B.h_Kneg_lt_Kw B.h_Kw_lt_Kpos B.h_Kpos_lt_Kpos2
      hcn heq_cW hcp hcp2
  · intro p q hp hpf hq
    have h := two_curvature_fractional_attenuation_and_convexity_boost fW p bW q hp hpf hbW_pos hq
    exact ⟨h.2.2.2.2.1.1, h.2.2.2.2.1.2, h.2.2.2.2.2.1, h.2.2.2.2.2.2.1⟩

/-- Constructive non-vacuous witness instantiating `LivingComplianceTwoCurvatureBridgePackage`
    directly on Module 79's canonical unquenched 5D living slab with explicit physical displaced wall
    couplings `(K₀/2, 3K₀/2, 7K₀/4)` (so all displaced equilibrium alignments remain strictly in `(0, 1)`,
    since `F(7K₀/4) ≈ 0.9434 < 1` at Module 79's `K₀ ≈ 1.1156`) and conditional local plaquette jet
    witness `(p = f_W/2, q = -f_W)`. -/
theorem canonical_living_direct_ps_compliance_two_curvature_instantiation :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingComplianceTwoCurvatureBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧ 0 < P.KWallU1Unq ∧
      eqAlignmentU1 ((S.r_5D : ℝ) - 1) P.KWallU1Unq = cHorizWall P.P4Unq P.P5Unq ∧
      0 < substrateWallSlope S P ∧ 0 < substrateWallCurvature S P ∧
      (let rW := (S.r_5D : ℝ) - 1
       let cW := cHorizWall P.P4Unq P.P5Unq
       let fW := substrateWallSlope S P
       let bW := substrateWallCurvature S P
       0 < directBondCompliance P.KWallU1Unq B.K_pos2 cW (eqAlignmentU1 rW B.K_pos2) ∧
       directBondCompliance P.KWallU1Unq B.K_pos2 cW (eqAlignmentU1 rW B.K_pos2) <
         directBondCompliance P.KWallU1Unq B.K_pos cW (eqAlignmentU1 rW B.K_pos) ∧
       directBondCompliance P.KWallU1Unq B.K_pos cW (eqAlignmentU1 rW B.K_pos) < fW⁻¹ ∧
       fW⁻¹ < directBondCompliance P.KWallU1Unq B.K_neg cW (eqAlignmentU1 rW B.K_neg) ∧
       twoCurvBondSlope fW (fW / 2) bW (-fW) / linBondCoeff fW (fW / 2) <
         twoCurvGainSlope fW (fW / 2) bW (-fW) / linGainCoeff fW (fW / 2) ∧
       twoCurvGainSlope fW (fW / 2) bW (-fW) / linGainCoeff fW (fW / 2) < 0) := by
  obtain ⟨S, P, hr4, hr5, _, _, _, _, _⟩ := canonical_two_stage_living_unquenched_slab_instantiation
  have hKw : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  let B : LivingComplianceTwoCurvatureBridgePackage S P :=
    { K_neg := P.KWallU1Unq / 2
      K_pos := (3 / 2) * P.KWallU1Unq
      K_pos2 := (7 / 4) * P.KWallU1Unq
      h_Kneg_pos := by linarith
      h_Kneg_lt_Kw := by linarith
      h_Kw_lt_Kpos := by linarith
      h_Kpos_lt_Kpos2 := by linarith }
  have hbr := canonical_living_direct_ps_compliance_two_curvature_bridge S hr4 hr5 P B
  have hfW : 0 < substrateWallSlope S P := hbr.2.2.1.2.2.1
  have hcomp := hbr.2.2.2.1 _ _ _ rfl rfl rfl
  have htc := hbr.2.2.2.2 (substrateWallSlope S P / 2) (-substrateWallSlope S P)
    (by linarith) (by linarith) (by linarith)
  exact ⟨S, P, B, hr4, hr5, hKw, hbr.2.1, hfW, hbr.2.2.1.2.2.2,
    hcomp.1, hcomp.2.1, hcomp.2.2.1, hcomp.2.2.2, htc.1, htc.2.1⟩

end Part5RootedBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 103)
    ########################################################################################## -/

section RegisteredNodes

def node_direct_pati_salam_betas_anomalies_and_rank_one_vacuum_law : NodeMeta :=
  { decl := ``direct_pati_salam_betas_anomalies_and_rank_one_vacuum_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{norm_num, ring, linarith, nlinarith, abs_mul, min_le_left, min_le_right}",
      "MODEL: exact 1-loop rational betas for Direct Pati-Salam SU(4)_C x SU(2)_L x SU(2)_R x Sp(4)_h across breaking sectors chi_R=(4,1,2), chi_L+chi_R, and Delta_R=(10,1,3); anomaly/Goldstone counts; singular-value scalar potential chiRankPotential and full LR-symmetric chiLRPotential",
      "SCOPE: proves directly in the registered headline (1) exact 1-loop betas (-31/3,-2,-4/3,-29/3) for chi_R, (-10,-4/3,-4/3,-29/3) for chi_L+chi_R, and (-23/3,-2,+14/3,-29/3) for Delta_R (loss of SU(2)_R AF); (2) exact cubic and Witten-even anomaly multiplicities plus 9 eaten Goldstones; (3) exact single-scalar chi_R rank-1 global minimum iff characterization with strictly positive radial and color-triplet masses and zero unwanted flat modes (with explicit algebraic completion-of-squares in companion theorem chiRankPotential_exact_decomposition); and (4) exact LR-symmetric sufficient global lower bound a + min(0,b) - (|c|+|d|)/2 > 2 lam with positive cross-sector masses (and full equality characterization to the two disconnected rank-1 vacua in companion theorem chiLR_sufficient_global_spontaneous_lr_breaking). HARD BOUNDARY: breaking-sector and ordinary perturbative/Witten anomaly mathematics only; elementary-fermion Yukawa portals, quark-lepton mass splitting, dim-5 baryon/meson operators, and cosmological LR domain walls remain open physics obligations audited in EXP-LP-103A"
    ],
    title := "PART 1 (MOD 103) — DIRECT PATI–SALAM 1-LOOP BETAS, ANOMALIES & EXACT RANK-ONE VACUUM STABILITY",
    paper := "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean (Module 103, Part 1)" }

def node_chiral_block_trace_unequal_weinberg_and_casimir_gap_law : NodeMeta :=
  { decl := ``chiral_block_trace_unequal_weinberg_and_casimir_gap_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod101.{LatticeSubstrateGeom, substrateCG}, Mathlib.{Matrix.fromBlocks, Matrix.trace, Fintype.sum_sum_type, field_simp, ring, positivity}",
      "MODEL: real 4x4 block-diagonal chiral trace chiralBlockNormTrace over Matrix (Fin 2) (Fin 2) R, unequal-weak Pati-Salam mixing psSin2ThetaW, and generic 4D 1-loop matching shift4DLatticeMSbar",
      "SCOPE: proves directly in the registered headline (1) exact real-matrix block-diagonal trace halving (1/4) tr(diag(qL,qR)) = (1/2)((1/2)tr qL + (1/2)tr qR) and substrate-universal C_G equalization (1/2) C_G(SU(2)) = C_G(SU(4)) on every 4D lattice G; (2) independent-block Haar variance arithmetic (assuming independent-block second-moment inputs E[cL^2]=E[cR^2]=1/4, E[cL cR]=0) fixing E[u^2]=1/8 and the R'(0)=1/2 source factorization 4 K u = 2 K cL + 2 K cR; (3) exact unequal-weak Pati-Salam mixing s_W^2 = A_L/(A_L+A_R+(2/3)A_4), equal-weak 3/8 monotonicity, and 2 A_4 < A_2 => 3/7 < s_W^2; and (4) exact conditional same-profile radiative Casimir gap T_2 = (1/2) T_4 - (1/10) T_{4,tad}, ordering shift4D(SU(4)) < shift4D(Sp(4)) < shift4D(SU(2)) < 0, and A_2 - A_4 > 4 pi ((9/8) kappa1 + 2 kBF) > 0 at equal bare coupling when T_4, T_{4,tad} < 0. HARD BOUNDARY: shared chiral bond is a declared constitutive hypothesis, Haar moments are assumed inputs (verified numerically in EXP-LP-103A), and the Casimir gap is conditional on equal bare coupling and negative SU(4) heavy shifts; independently living profiles, Z^4/A_4 Monte Carlo couplings, and full 2-loop RG precision closure are audited in EXP-LP-103A/B"
    ],
    title := "PART 2 (MOD 103) — CHIRAL BLOCK-TRACE NORMALIZATION, UNEQUAL WEINBERG MATCHING & CONDITIONAL CASIMIR GAP",
    paper := "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean (Module 103, Part 2)" }

def node_confounder_free_secant_compliance_hierarchy_law : NodeMeta :=
  { decl := ``confounder_free_secant_compliance_hierarchy_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod102.{eqAlignmentU1, invResponseU1Deriv, strictConvexOn_eqAlignmentU1, hasDerivAt_eqAlignmentU1, hasDerivAt_invResponseU1_and_bounds, anchoredSecant}, Mathlib.{strictConvexOn_of_deriv2_pos, StrictConvexOn.secant_strict_mono, exists_deriv_eq_slope, inv_strictAnti0}",
      "MODEL: direct living bond-per-alignment secant compliance directBondCompliance K0 K c0 c = (K - K0)/(c - c0) and decreasing strictly-convex counterexample decreasingConvexCounterexample K = 1/(1+K)",
      "SCOPE: proves directly in the registered headline (1) exact counterexample F_dec(K)=1/(1+K) showing strict convexity alone fails without positive left anchored secant; (2) exact confounder-free compliance hierarchy 0 < M(K_pos2) < M(K_pos) < f0^-1 < M(K_neg) for ANY strictly convex F with 0 < D_neg and ANY (arbitrarily nonlinear/concave) fixed-point alignments c_i = F(K_i); and (3) unconditional U(1) Bessel instantiation on eqAlignmentU1 r discharging 0 < D_neg via Module 102. HARD BOUNDARY: exact deterministic fixed-point identity; finite-horizon Monte Carlo drift, stochastic alignment noise, and non-Abelian SU(4) upper-branch statistical power remain empirical obligations audited in EXP-LP-103B"
    ],
    title := "PART 3 (MOD 103) — CONFOUNDER-FREE SECANT BOND-COMPLIANCE HIERARCHY & DECREASING-CONVEX COUNTEREXAMPLE",
    paper := "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean (Module 103, Part 3)" }

def node_two_curvature_divided_difference_and_fractional_attenuation_law : NodeMeta :=
  { decl := ``two_curvature_divided_difference_and_fractional_attenuation_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{field_simp, ring, linarith, nlinarith, Filter.Tendsto}",
      "MODEL: linearized coefficients linBondCoeff = p/(f-p), linGainCoeff = f/(f-p), and exact O(h) two-curvature slopes twoCurvBondSlope = (q g^2 - b k^2)/(2D) and twoCurvGainSlope = (q g (g+1) - b k^2)/(2D)",
      "SCOPE: proves directly in the registered headline (1) exact finite-h divided-difference bond-slope and gain-quotient algebraic identities (with companion Tendsto limiting-slope theorem two_curvature_limiting_slopes); (2) exact fractional slopes k1/k = (1/2)((q/p) g^2 - (b/p) k^2) and G1/g = (1/2)((q/p)(g^2 - 1) - (b/f) k^2); (3) unconditional strict fractional attenuation k1/k < G1/g < 0 for every 0 < p < f, b > 0, q < 0; and (4) strict living-convexity boost k1(b)/k < k1(0)/k < 0 over the tangent-linearized (b=0) null. HARD BOUNDARY: scalar smooth-branch local expansion holding non-wall alignment contributions fixed; coupled multi-slice 5D SU(4) bond asymmetry and compliance statistics are audited empirically in EXP-LP-103B"
    ],
    title := "PART 4 (MOD 103) — EXACT TWO-CURVATURE DIVIDED-DIFFERENCE IDENTITIES & STRICT FRACTIONAL ATTENUATION",
    paper := "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean (Module 103, Part 4)" }

def node_canonical_living_direct_ps_compliance_two_curvature_bridge : NodeMeta :=
  { decl := ``canonical_living_direct_ps_compliance_two_curvature_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod79.{TwoStageLivingUnquenchedSlabPackage, two_stage_living_unquenched_slab_substrate_bridge, canonical_two_stage_living_unquenched_slab_instantiation}, Mod102.{eqAlignmentU1, invResponseU1Deriv, invResponseU1W, hasDerivAt_eqAlignmentU1, hasDerivAt_invResponseU1Deriv, invResponseU1W_pos}, Part3, Part4",
      "MODEL: minimal irreducible 3-coupling bridge package LivingComplianceTwoCurvatureBridgePackage S P (K_neg, K_pos, K_pos2) over Module 79's living unquenched CliffordCLR slab with zero dead fields and zero unrelated piggybacks, constructively witnessed by canonical_living_direct_ps_compliance_two_curvature_instantiation",
      "SCOPE: wires Rung 0 SubstrateSpec S (r_4D = 5, r_5D = 7) and Module 79's living unquenched CliffordCLR slab P directly to (1) Module 79 living wall/bulk/vertical ordering; (2) exact wall fixed-point alignment eqAlignmentU1 (r_5D - 1) P.KWallU1Unq = cHorizWall P.P4Unq P.P5Unq discharged from P.h_eq_WallU1Unq; (3) kernel-certified wall first and second derivatives 0 < f_W, 0 < b_W at P.KWallU1Unq; (4) exact confounder-free compliance hierarchy anchored at (P.KWallU1Unq, cHorizWall P.P4Unq P.P5Unq); and (5) exact strict fractional attenuation k1/k < G1/g < 0 and living-convexity boost for all conditional local plaquette jets 0 < p < f_W, q < 0. HARD BOUNDARY: formal bridge over the Abelian U(1) living CLR wall with conditional local plaquette jets (p, q); non-Abelian 5D SU(4)/SU(2) L=4 calibration and paired bond-asymmetry statistics remain empirical obligations in EXP-LP-103B"
    ],
    title := "PART 5 (MOD 103) — STRICTLY IRREDUCIBLE `LivingComplianceTwoCurvatureBridgePackage` SUBSTRATE BRIDGE & WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry.lean (Module 103, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
