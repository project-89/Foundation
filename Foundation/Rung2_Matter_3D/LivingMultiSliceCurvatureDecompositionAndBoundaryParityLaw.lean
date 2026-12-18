import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Mul
import Mathlib.Data.Fintype.BigOperators
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
import Foundation.Rung2_Matter_3D.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
import Foundation.Rung2_Matter_3D.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess
import Foundation.Rung2_Matter_3D.LivingPatiSalamParityObstructionAndCliffAmplificationLaw

/-!
# Module 106 — Multi-Slice Living Curvature Decomposition (`L / W / B / T`),
# Collective Schur-Complement Feedback Isolation (`Q_W / C_0 = Γ_w`),
# Boundary-Wall Parity Conservation/Flip, and `S¹/ℤ₂` Half-Step Representability

Establishes the formal mathematical backbone of Rung 2.11 (`EXP-LP-106A/B`) on a living,
self-adjusting 5D `CliffordCLR` coupled-oscillator lattice (`dK/dt ≠ 0`):

1. **Part 1 (`two_node_living_curvature_decomposition_and_gain_monotonicity_law`, `.mathematics`):**
   - Exact 2-node (Wall + Interior Bulk) coupled living equilibrium Jacobian
     `J = [[fw - pww, -pwb], [-pbw, fb - pbb]]` with explicit positivity hypotheses
     (`fw, fb > 0`, `pww, pwb, pbw, pbb ≥ 0`, `d = fb - pbb > 0`, `det J > 0`), Schur complement
     `s_w = det J / d > 0`, closed-loop wall gain `Γ_w = fw / s_w ≥ 1`, and bulk-to-wall
     transmission `τ = pwb / d ≥ 0`.
   - Proves exact `O(h²)` quadratic-coefficient identities across the `2×2` curvature factorial
     `L = (bw, bb)`, `W = (bw, 0)`, `B = (0, bb)`, `T = (0, 0)` under arbitrary shared gauge
     nonlinearity `(qw, qb)`:
     - Gauge nonlinearity cancels identically in `X_L, X_W, X_B`;
     - Exact leading-order additivity `X_L = X_W + X_B` and zero synergy `X_syn = 0`;
     - Exact wall-channel isolation of collective feedback gain (`bw > 0, uw ≠ 0`):
       `X_W / (2 (fw uw)²) = C_{0,w} · Γ_w`, hence `Q_W / C_{0,w} = Γ_w` and
       `Q_W - C_{0,w} = C_{0,w} (Γ_w - 1) ≥ 0`;
     - Nonlocal interior curvature transmission `X_B = (τ / s_w) bb ub² ≥ 0` (`> 0` when
       `pwb > 0, bb > 0, ub ≠ 0`);
     - Exact finite-displacement affine-wall calibration null: for any three points on an affine
       wall law `c_0 + fw (K - K_0) = c`, `(K_0 - K_-)/(c_0 - c_-) - (K_+ - K_0)/(c_+ - c_0) = 0`
       even when `K_0 - K_- ≠ K_+ - K_0`;
     - Exact fixed-feedback gain monotonicity: decreasing `fw` strictly raises `Γ_w` when
       `pww > 0 ∨ (pwb > 0 ∧ pbw > 0)`, and decreasing `fb` strictly raises `Γ_w` when
       `pwb * pbw > 0`.

2. **Part 2 (`finite_multislice_living_curvature_decomposition_law`, `.mathematics`):**
   - Exact `Fintype ι` multi-slice matrix generalization using `G * J = 1`, `J = diagonal f - P`,
     `G_{ij} ≥ 0`, `P_{ij} ≥ 0`, `b_j ≥ 0`: proves via `Matrix.mulVec_mulVec` the exact inversion
     of `J * k2 = q - m ⊙ u²`, exact subset split `X_L = X_W + X_B` (`X_syn = 0`, `X_B ≥ 0`) for
     any wall subset `W : Finset ι`, exact M-matrix gain identity `f w * G w w = 1 + (G * P) w w ≥ 1`,
     singleton reflection-reduced isolation `Q_W / C_{0,w} = f w * G w w`, and unreduced
     symmetric 2-wall pair reflection average (`W = {w1, w2}`).

3. **Part 3 (`boundary_wall_parity_conservation_flip_and_orbifold_law`, `.mathematics`):**
   - Corrected open-wall removal law (`k = 2 - w` removed open walls per weak sector, `|2 δ - Δ| ≤ η`):
     `S_w - S_2 = 2 k δ`, `|S_w - S_2 - k Δ| ≤ k η`, `D_w - D_2 = 0`.
   - Reuses Module 105's `robust_affine_parity_exclusion` under the full combined band
     `wS + |S_targ - ((aL+aR) + Δ s)| + (eL+eR) + k η < Δ`:
     - `k = 2` (Open → Periodic `S¹`): parity `(s - 2) % 2 = s % 2` conserved, midpoint excluded;
     - `k = 1` (Open → 1-Wall, conditional on fixed `(S_targ, D_targ)` and `2 δ = Δ`): parity flips
       and integer `(l, r) = (-j - 1, s + j)` achieves exact zero affine error;
     - Static/frozen bare invariance (`δ = 0`): `S_w = S_2` and `D_w = D_2` identically;
     - Half-step `S¹/ℤ₂` orbifold (`step = Δ / 2`): for `kD = s + 2 j + 1`, `(M_L, M_R) = (s - kD, s + kD)`
       achieves exact zero affine error at the original forbidden midpoint, with BOTH `M_L, M_R` odd
       whenever `s` is even (site-link covering-circle representability).

4. **Part 4 (`canonical_living_wall_bulk_two_node_feedback_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Reuses Module 103's `LivingComplianceTwoCurvatureBridgePackage S P` over Module 79's
     `TwoStageLivingUnquenchedSlabPackage S` (zero new dead fields), wiring BOTH `P.h_eq_WallU1Unq`
     and `P.h_eq_BulkU1Unq` to Part 1's 2-node coupled living feedback law with constructive
     conditional couplings `p_ww = p_wb = f_*/4`, `p_bb = p_bw = f_b/4`, proving
     `1 < Γ(B.K_pos2) < Γ(B.K_pos) < Γ(P.KWallU1Unq) < Γ(B.K_neg) = 3/2`, `Q_W / C_0 = Γ_w`,
     `X_B > 0`, and `X_syn = 0`.

5. **Part 5 (`canonical_physical_alignment_two_node_feedback_witness`, `.rooted`, `eft_interface_bridged`):**
   - Constructive non-vacuous witness instantiating Part 4 on Module 105's Amos `(0, 1)` witness
     (`r_4D = 5, r_5D = 7, cW = 199/260`), certifying strictly inside the Lean 4 kernel that ALL
     four wall alignments AND the actual living bulk alignment lie strictly in `(0, 1)` together
     with the full 3-step strict collective-gain cliff ordering `1 < Γ_far2 < Γ_far < Γ_mid < Γ_near = 3/2`.
-/

namespace Foundation.Rung2.LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw

open scoped BigOperators Matrix
open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
open Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
open Foundation.Rung2.LivingDirectPatiSalamRadiativeSplittingAndTwoCurvatureAsymmetry
open Foundation.Rung2.LivingHypercolorRunningDiscreteRelaxationAndCurvatureExcess
open Foundation.Rung2.LivingPatiSalamParityObstructionAndCliffAmplificationLaw

noncomputable section

/-! ##########################################################################################
    PART 1 — EXACT 2-NODE (WALL + INTERIOR) COUPLED LIVING CURVATURE DECOMPOSITION
    (`root := .mathematics`)
    ########################################################################################## -/

section Part1TwoNodeCurvatureDecomposition

/-- Determinant `det J = (fw - pww)(fb - pbb) - pwb * pbw` of the 2-node living stability matrix. -/
def twoNodeDet (fw fb pww pwb pbw pbb : ℝ) : ℝ :=
  (fw - pww) * (fb - pbb) - pwb * pbw

/-- Wall Schur complement `s_w = det J / (fb - pbb) = (fw - pww) - pwb * pbw / (fb - pbb)`. -/
def twoNodeSchur (fw fb pww pwb pbw pbb : ℝ) : ℝ :=
  twoNodeDet fw fb pww pwb pbw pbb / (fb - pbb)

/-- Collective closed-loop wall feedback gain `Γ_w = fw / s_w`. -/
def twoNodeWallGain (fw fb pww pwb pbw pbb : ℝ) : ℝ :=
  fw / twoNodeSchur fw fb pww pwb pbw pbb

/-- Linear bulk-to-wall transmission coefficient `τ = pwb / (fb - pbb)`. -/
def twoNodeBulkTrans (fb pwb pbb : ℝ) : ℝ :=
  pwb / (fb - pbb)

/-- Leading `O(h²)` wall asymmetry coefficient `-K_w''(0) = [J⁻¹ (b ⊙ u² - q)]_w` for retained
    constitutive curvatures `(bw, bb)` and shared gauge nonlinearity `(qw, qb)`. -/
def twoNodeQuadAsym (fw fb pww pwb pbw pbb qw qb bw bb uw ub : ℝ) : ℝ :=
  ((fb - pbb) * (bw * uw ^ 2 - qw) + pwb * (bb * ub ^ 2 - qb)) /
    twoNodeDet fw fb pww pwb pbw pbb

/-- Wall-channel quadratic excess `X_W = D(bw, 0) - D(0, 0)`. -/
def twoNodeWallExcess (fw fb pww pwb pbw pbb qw qb bw uw ub : ℝ) : ℝ :=
  twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb bw 0 uw ub -
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 0 uw ub

/-- Interior-channel quadratic excess `X_B = D(0, bb) - D(0, 0)`. -/
def twoNodeIntExcess (fw fb pww pwb pbw pbb qw qb bb uw ub : ℝ) : ℝ :=
  twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 bb uw ub -
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 0 uw ub

/-- Total living quadratic excess `X_L = D(bw, bb) - D(0, 0)`. -/
def twoNodeTotalExcess (fw fb pww pwb pbw pbb qw qb bw bb uw ub : ℝ) : ℝ :=
  twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb bw bb uw ub -
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 0 uw ub

/-- `O(h²)` factorial synergy `X_syn = D(bw, bb) - D(bw, 0) - D(0, bb) + D(0, 0)`. -/
def twoNodeSynergyExcess (fw fb pww pwb pbw pbb qw qb bw bb uw ub : ℝ) : ℝ :=
  twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb bw bb uw ub -
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb bw 0 uw ub -
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 bb uw ub +
    twoNodeQuadAsym fw fb pww pwb pbw pbb qw qb 0 0 uw ub

lemma twoNodeSchur_eq_sub {fw fb pww pwb pbw pbb : ℝ} (hd : 0 < fb - pbb) :
    twoNodeSchur fw fb pww pwb pbw pbb =
      (fw - pww) - pwb * pbw / (fb - pbb) := by
  unfold twoNodeSchur twoNodeDet
  field_simp [hd.ne']

lemma twoNodeSchur_pos {fw fb pww pwb pbw pbb : ℝ}
    (hd : 0 < fb - pbb) (hdet : 0 < twoNodeDet fw fb pww pwb pbw pbb) :
    0 < twoNodeSchur fw fb pww pwb pbw pbb :=
  div_pos hdet hd

lemma twoNodeSchur_le_fw {fw fb pww pwb pbw pbb : ℝ}
    (hpww : 0 ≤ pww) (hpwb : 0 ≤ pwb) (hpbw : 0 ≤ pbw) (hd : 0 < fb - pbb) :
    twoNodeSchur fw fb pww pwb pbw pbb ≤ fw := by
  rw [twoNodeSchur_eq_sub hd]
  have hterm : 0 ≤ pwb * pbw / (fb - pbb) := div_nonneg (mul_nonneg hpwb hpbw) hd.le
  linarith

lemma twoNodeWallGain_ge_one {fw fb pww pwb pbw pbb : ℝ}
    (hpww : 0 ≤ pww) (hpwb : 0 ≤ pwb) (hpbw : 0 ≤ pbw)
    (hd : 0 < fb - pbb) (hdet : 0 < twoNodeDet fw fb pww pwb pbw pbb) :
    1 ≤ twoNodeWallGain fw fb pww pwb pbw pbb := by
  have hs : 0 < twoNodeSchur fw fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet
  have hle : twoNodeSchur fw fb pww pwb pbw pbb ≤ fw := twoNodeSchur_le_fw hpww hpwb hpbw hd
  unfold twoNodeWallGain
  rw [one_le_div hs]
  exact hle

lemma twoNodeWallGain_gt_one {fw fb pww pwb pbw pbb : ℝ}
    (hpww : 0 ≤ pww) (hpwb : 0 ≤ pwb) (hpbw : 0 ≤ pbw)
    (hd : 0 < fb - pbb) (hdet : 0 < twoNodeDet fw fb pww pwb pbw pbb)
    (hfb_active : 0 < pww ∨ (0 < pwb ∧ 0 < pbw)) :
    1 < twoNodeWallGain fw fb pww pwb pbw pbb := by
  have hs : 0 < twoNodeSchur fw fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet
  unfold twoNodeWallGain
  rw [one_lt_div hs, twoNodeSchur_eq_sub hd]
  rcases hfb_active with h1 | ⟨h2, h3⟩
  · have hterm : 0 ≤ pwb * pbw / (fb - pbb) := div_nonneg (mul_nonneg hpwb hpbw) hd.le
    linarith
  · have hterm : 0 < pwb * pbw / (fb - pbb) := div_pos (mul_pos h2 h3) hd
    linarith

lemma twoNodeWallGain_strictAnti_fw {fw1 fw2 fb pww pwb pbw pbb : ℝ}
    (hfw_lt : fw1 < fw2)
    (hpww : 0 ≤ pww) (hpwb : 0 ≤ pwb) (hpbw : 0 ≤ pbw)
    (hd : 0 < fb - pbb) (hdet1 : 0 < twoNodeDet fw1 fb pww pwb pbw pbb)
    (hfb_active : 0 < pww ∨ (0 < pwb ∧ 0 < pbw)) :
    twoNodeWallGain fw2 fb pww pwb pbw pbb < twoNodeWallGain fw1 fb pww pwb pbw pbb := by
  have hdet2 : 0 < twoNodeDet fw2 fb pww pwb pbw pbb := by
    unfold twoNodeDet at hdet1 ⊢
    nlinarith
  have hs1 : 0 < twoNodeSchur fw1 fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet1
  have hs2 : 0 < twoNodeSchur fw2 fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet2
  unfold twoNodeWallGain
  rw [div_lt_div_iff₀ hs2 hs1, twoNodeSchur_eq_sub hd, twoNodeSchur_eq_sub hd]
  have hload : 0 < pww + pwb * pbw / (fb - pbb) := by
    rcases hfb_active with h1 | ⟨h2, h3⟩
    · have ht : 0 ≤ pwb * pbw / (fb - pbb) := div_nonneg (mul_nonneg hpwb hpbw) hd.le
      linarith
    · have ht : 0 < pwb * pbw / (fb - pbb) := div_pos (mul_pos h2 h3) hd
      linarith
  nlinarith

lemma twoNodeWallGain_strictAnti_fb {fw fb1 fb2 pww pwb pbw pbb : ℝ}
    (hfw : 0 < fw) (hfb_lt : fb1 < fb2)
    (hd1 : 0 < fb1 - pbb) (hdet1 : 0 < twoNodeDet fw fb1 pww pwb pbw pbb)
    (hP : 0 < pwb * pbw) :
    twoNodeWallGain fw fb2 pww pwb pbw pbb < twoNodeWallGain fw fb1 pww pwb pbw pbb := by
  have hd2 : 0 < fb2 - pbb := by linarith
  have hs1_lt_hs2 : twoNodeSchur fw fb1 pww pwb pbw pbb < twoNodeSchur fw fb2 pww pwb pbw pbb := by
    rw [twoNodeSchur_eq_sub hd1, twoNodeSchur_eq_sub hd2]
    have hdiv : pwb * pbw / (fb2 - pbb) < pwb * pbw / (fb1 - pbb) :=
      div_lt_div_of_pos_left hP hd1 (by linarith)
    linarith
  have hs1 : 0 < twoNodeSchur fw fb1 pww pwb pbw pbb := twoNodeSchur_pos hd1 hdet1
  have hs2 : 0 < twoNodeSchur fw fb2 pww pwb pbw pbb := lt_trans hs1 hs1_lt_hs2
  unfold twoNodeWallGain
  exact div_lt_div_of_pos_left hfw hs1 hs1_lt_hs2

/-- **Part 1 Headline Theorem (`.mathematics`):**
Proves the exact 2-node (wall + interior) coupled living curvature-decomposition law:
1. Exact `O(h²)` gauge-nonlinearity cancellation, telescoping additivity `X_L = X_W + X_B`,
   zero leading-order synergy `X_syn = 0`, wall-channel formula `X_W = bw * uw² / s_w`, and
   interior-channel transmission formula `X_B = (τ / s_w) * bb * ub² ≥ 0` (`> 0` when
   `pwb > 0, bb > 0, ub ≠ 0`);
2. Exact normalized isolation of collective linear feedback gain `Γ_w = fw / s_w ≥ 1`
   (`> 1` when `pww > 0 ∨ (pwb > 0 ∧ pbw > 0)`):
   `X_W / (2 (fw uw)²) = C_{0,w} · Γ_w`, `(X_W / (2 (fw uw)²)) / C_{0,w} = Γ_w`, and
   `X_W / (2 (fw uw)²) - C_{0,w} = C_{0,w} (Γ_w - 1) ≥ 0`;
3. Exact finite-displacement affine-wall calibration null: for any three points on an affine wall
   constitutive law `c_0 + fw (K - K_0) = c`, `(K_0 - K_-)/(c_0 - c_-) = 1/fw = (K_+ - K_0)/(c_+ - c_0)`
   hence compliance asymmetry vanishes identically (`m = 0`) even when `K_0 - K_- ≠ K_+ - K_0`;
4. Exact fixed-feedback gain monotonicity: decreasing `fw` strictly increases `Γ_w` when
   `pww > 0 ∨ (pwb > 0 ∧ pbw > 0)`, and decreasing `fb` strictly increases `Γ_w` when
   `pwb * pbw > 0`. -/
theorem two_node_living_curvature_decomposition_and_gain_monotonicity_law :
    (∀ fw fb pww pwb pbw pbb qw qb bw bb uw ub : ℝ,
      0 < fw → 0 < fb → 0 ≤ pww → 0 ≤ pwb → 0 ≤ pbw → 0 ≤ pbb →
      0 < fb - pbb → 0 < twoNodeDet fw fb pww pwb pbw pbb →
      0 ≤ bb →
      let s_w := twoNodeSchur fw fb pww pwb pbw pbb
      let τ := twoNodeBulkTrans fb pwb pbb
      let XW := twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub
      let XB := twoNodeIntExcess fw fb pww pwb pbw pbb qw qb bb uw ub
      let XL := twoNodeTotalExcess fw fb pww pwb pbw pbb qw qb bw bb uw ub
      let XS := twoNodeSynergyExcess fw fb pww pwb pbw pbb qw qb bw bb uw ub
      XW = bw * uw ^ 2 / s_w ∧
      XB = (τ / s_w) * (bb * ub ^ 2) ∧
      XL = XW + XB ∧
      XS = 0 ∧
      0 ≤ XB ∧
      (0 < pwb → 0 < bb → ub ≠ 0 → 0 < XB)) ∧
    (∀ fw fb pww pwb pbw pbb qw qb bw uw ub : ℝ,
      0 < fw → 0 < fb → 0 ≤ pww → 0 ≤ pwb → 0 ≤ pbw → 0 ≤ pbb →
      0 < fb - pbb → 0 < twoNodeDet fw fb pww pwb pbw pbb →
      0 < bw → uw ≠ 0 →
      let QW := twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2)
      let C0 := normCurvCoeff fw bw
      let Γw := twoNodeWallGain fw fb pww pwb pbw pbb
      1 ≤ Γw ∧
      ((0 < pww ∨ (0 < pwb ∧ 0 < pbw)) → 1 < Γw) ∧
      QW = C0 * Γw ∧
      QW / C0 = Γw ∧
      QW - C0 = C0 * (Γw - 1) ∧
      0 ≤ QW - C0) ∧
    (∀ fw K0 Km Kp c0 cm cp : ℝ,
      fw ≠ 0 →
      c0 + fw * (Km - K0) = cm →
      c0 + fw * (Kp - K0) = cp →
      c0 - cm ≠ 0 → cp - c0 ≠ 0 →
      (K0 - Km) / (c0 - cm) = fw⁻¹ ∧
      (Kp - K0) / (cp - c0) = fw⁻¹ ∧
      (K0 - Km) / (c0 - cm) - (Kp - K0) / (cp - c0) = 0) ∧
    (∀ fw1 fw2 fb pww pwb pbw pbb : ℝ,
      0 < fw1 → fw1 < fw2 → 0 ≤ pww → 0 ≤ pwb → 0 ≤ pbw →
      0 < fb - pbb → 0 < twoNodeDet fw1 fb pww pwb pbw pbb →
      (0 < pww ∨ (0 < pwb ∧ 0 < pbw)) →
      twoNodeWallGain fw2 fb pww pwb pbw pbb < twoNodeWallGain fw1 fb pww pwb pbw pbb) ∧
    (∀ fw fb1 fb2 pww pwb pbw pbb : ℝ,
      0 < fw → fb1 < fb2 → 0 < fb1 - pbb →
      0 < twoNodeDet fw fb1 pww pwb pbw pbb → 0 < pwb * pbw →
      twoNodeWallGain fw fb2 pww pwb pbw pbb < twoNodeWallGain fw fb1 pww pwb pbw pbb) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro fw fb pww pwb pbw pbb qw qb bw bb uw ub hfw hfb hpww hpwb hpbw hpbb hd hdet hbb
    dsimp only
    have hs_pos : 0 < twoNodeSchur fw fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet
    have hXW : twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub =
        bw * uw ^ 2 / twoNodeSchur fw fb pww pwb pbw pbb := by
      unfold twoNodeWallExcess twoNodeQuadAsym twoNodeSchur
      field_simp [hdet.ne', hd.ne']
      ring
    have hXB : twoNodeIntExcess fw fb pww pwb pbw pbb qw qb bb uw ub =
        (twoNodeBulkTrans fb pwb pbb / twoNodeSchur fw fb pww pwb pbw pbb) * (bb * ub ^ 2) := by
      unfold twoNodeIntExcess twoNodeQuadAsym twoNodeBulkTrans twoNodeSchur
      field_simp [hdet.ne', hd.ne']
      ring
    have hXL : twoNodeTotalExcess fw fb pww pwb pbw pbb qw qb bw bb uw ub =
        twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub +
        twoNodeIntExcess fw fb pww pwb pbw pbb qw qb bb uw ub := by
      unfold twoNodeTotalExcess twoNodeWallExcess twoNodeIntExcess twoNodeQuadAsym
      field_simp [hdet.ne']
      ring
    have hXS : twoNodeSynergyExcess fw fb pww pwb pbw pbb qw qb bw bb uw ub = 0 := by
      unfold twoNodeSynergyExcess twoNodeQuadAsym
      field_simp [hdet.ne']
      ring
    have hXB_nn : 0 ≤ twoNodeIntExcess fw fb pww pwb pbw pbb qw qb bb uw ub := by
      rw [hXB]
      have htau : 0 ≤ twoNodeBulkTrans fb pwb pbb := div_nonneg hpwb hd.le
      exact mul_nonneg (div_nonneg htau hs_pos.le) (mul_nonneg hbb (sq_nonneg ub))
    refine ⟨hXW, hXB, hXL, hXS, hXB_nn, ?_⟩
    intro hpwb_pos hbb_pos hub_ne
    rw [hXB]
    have htau_pos : 0 < twoNodeBulkTrans fb pwb pbb := div_pos hpwb_pos hd
    exact mul_pos (div_pos htau_pos hs_pos) (mul_pos hbb_pos (sq_pos_of_ne_zero hub_ne))
  · intro fw fb pww pwb pbw pbb qw qb bw uw ub hfw hfb hpww hpwb hpbw hpbb hd hdet hbw huw
    dsimp only
    have hs_pos : 0 < twoNodeSchur fw fb pww pwb pbw pbb := twoNodeSchur_pos hd hdet
    have hG_ge : 1 ≤ twoNodeWallGain fw fb pww pwb pbw pbb :=
      twoNodeWallGain_ge_one hpww hpwb hpbw hd hdet
    have hC0_pos : 0 < normCurvCoeff fw bw := by
      unfold normCurvCoeff; positivity
    have hQW : twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2) =
        normCurvCoeff fw bw * twoNodeWallGain fw fb pww pwb pbw pbb := by
      have hXW : twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub =
          bw * uw ^ 2 / twoNodeSchur fw fb pww pwb pbw pbb := by
        unfold twoNodeWallExcess twoNodeQuadAsym twoNodeSchur
        field_simp [hdet.ne', hd.ne']
        ring
      rw [hXW]
      unfold normCurvCoeff twoNodeWallGain
      have hden : 2 * (fw * uw) ^ 2 ≠ 0 := by positivity
      field_simp [hfw.ne', huw, hs_pos.ne', hden]
    have hdiv : (twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2)) /
        normCurvCoeff fw bw = twoNodeWallGain fw fb pww pwb pbw pbb := by
      rw [hQW, mul_div_cancel_left₀ _ hC0_pos.ne']
    have hsub : twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2) -
        normCurvCoeff fw bw =
        normCurvCoeff fw bw * (twoNodeWallGain fw fb pww pwb pbw pbb - 1) := by
      rw [hQW]; ring
    have hnn : 0 ≤ twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2) -
        normCurvCoeff fw bw := by
      rw [hsub]
      exact mul_nonneg hC0_pos.le (by linarith)
    refine ⟨hG_ge, ?_, hQW, hdiv, hsub, hnn⟩
    intro hact
    exact twoNodeWallGain_gt_one hpww hpwb hpbw hd hdet hact
  · intro fw K0 Km Kp c0 cm cp hfw hm hp hcm hcp
    have h1 : (K0 - Km) / (c0 - cm) = fw⁻¹ := by
      have hdiff : c0 - cm = fw * (K0 - Km) := by linarith
      rw [hdiff]
      have hk : K0 - Km ≠ 0 := by
        intro hz; apply hcm; rw [hdiff, hz, mul_zero]
      field_simp [hfw, hk]
    have h2 : (Kp - K0) / (cp - c0) = fw⁻¹ := by
      have hdiff : cp - c0 = fw * (Kp - K0) := by linarith
      rw [hdiff]
      have hk : Kp - K0 ≠ 0 := by
        intro hz; apply hcp; rw [hdiff, hz, mul_zero]
      field_simp [hfw, hk]
    exact ⟨h1, h2, by rw [h1, h2, sub_self]⟩
  · intro fw1 fw2 fb pww pwb pbw pbb _ hlt hpww hpwb hpbw hd hdet1 hact
    exact twoNodeWallGain_strictAnti_fw hlt hpww hpwb hpbw hd hdet1 hact
  · intro fw fb1 fb2 pww pwb pbw pbb hfw hlt hd1 hdet1 hP
    exact twoNodeWallGain_strictAnti_fb hfw hlt hd1 hdet1 hP

end Part1TwoNodeCurvatureDecomposition

/-! ##########################################################################################
    PART 2 — GENERAL `Fintype ι` MULTI-SLICE COUPLED LIVING CURVATURE DECOMPOSITION
    (`root := .mathematics`)
    ########################################################################################## -/

section Part2MultiSliceCurvatureDecomposition

/-- Leading `O(h²)` asymmetry vector `-K''(0) = G * (m ⊙ u² - q)` for retained curvature mask `m`. -/
def multiQuadAsymVec {ι : Type*} [Fintype ι]
    (G : Matrix ι ι ℝ) (q m u : ι → ℝ) : ι → ℝ :=
  G.mulVec (fun j => m j * u j ^ 2 - q j)

/-- Subset-masked curvature vector retaining `b` on `W : Finset ι`. -/
def maskOn {ι : Type*} [DecidableEq ι] (W : Finset ι) (b : ι → ℝ) : ι → ℝ :=
  fun j => if j ∈ W then b j else 0

/-- Complement-masked curvature vector retaining `b` outside `W : Finset ι`. -/
def maskOff {ι : Type*} [DecidableEq ι] (W : Finset ι) (b : ι → ℝ) : ι → ℝ :=
  fun j => if j ∉ W then b j else 0

/-- **Part 2 Headline Theorem (`.mathematics`):**
Exact `Fintype ι` multi-slice matrix generalization of the `2×2` factorial curvature decomposition
for any finite coupled living lattice (`J = diagonal f - P`, inverse `G` with `G * J = 1`,
`G_{ij} ≥ 0`, `P_{ij} ≥ 0`, `b_j ≥ 0`) and any wall subset `W : Finset ι`:
1. Exact inversion via `Matrix.mulVec_mulVec`: if `J * k2 = q - m ⊙ u²`, then `-k2 = multiQuadAsymVec G q m u`;
2. Exact gauge-nonlinearity cancellation and subset additivity at every bond `w`:
   `X_L w = ∑ j, G w j * (b j * u j ^ 2)`,
   `X_W w = ∑ j ∈ W, G w j * (b j * u j ^ 2)`,
   `X_B w = ∑ j ∈ Wᶜ, G w j * (b j * u j ^ 2)`,
   `X_L w = X_W w + X_B w`, `X_syn w = 0`, `0 ≤ X_B w`, and `0 < X_B w` whenever any interior bond
   `j ∉ W` satisfies `0 < G w j ∧ 0 < b j ∧ u j ≠ 0`;
3. Exact M-matrix collective gain identity: `G * diagonal f = 1 + G * P`, hence
   `f w * G w w = 1 + (G * P) w w ≥ 1` for every bond `w`;
4. Singleton reflection-reduced wall isolation (`W = {w}`): for `0 < f w`, `0 < b w`, `u w ≠ 0`,
   `X_W w / (2 (f w * u w)²) = C_0(f w, b w) * (f w * G w w)`;
5. Unreduced symmetric 2-wall reflection average (`W = {w1, w2}`, `w1 ≠ w2`, equal `fw, bw, uw`):
   `(X_W w1 + X_W w2) / 2 / (2 (fw * uw)²) = C_0(fw, bw) * (fw * (G w1 w1 + G w1 w2 + G w2 w1 + G w2 w2) / 2)`. -/
theorem finite_multislice_living_curvature_decomposition_law
    {ι : Type*} [Fintype ι] [DecidableEq ι]
    (J G P : Matrix ι ι ℝ) (f b u q : ι → ℝ) (W : Finset ι)
    (hGJ : G * J = 1) (hJ : J = Matrix.diagonal f - P)
    (hG_nn : ∀ i j, 0 ≤ G i j) (hP_nn : ∀ i j, 0 ≤ P i j) (hb_nn : ∀ j, 0 ≤ b j) :
    (∀ m k2 : ι → ℝ,
      J.mulVec k2 = (fun j => q j - m j * u j ^ 2) →
      (fun i => -k2 i) = multiQuadAsymVec G q m u) ∧
    (∀ w : ι,
      let DL := multiQuadAsymVec G q b u w
      let DW := multiQuadAsymVec G q (maskOn W b) u w
      let DB := multiQuadAsymVec G q (maskOff W b) u w
      let DT := multiQuadAsymVec G q (fun _ => 0) u w
      DL - DT = ∑ j : ι, G w j * (b j * u j ^ 2) ∧
      DW - DT = ∑ j ∈ W, G w j * (b j * u j ^ 2) ∧
      DB - DT = ∑ j ∈ Wᶜ, G w j * (b j * u j ^ 2) ∧
      (DL - DT) = (DW - DT) + (DB - DT) ∧
      DL - DW - DB + DT = 0 ∧
      0 ≤ DB - DT ∧
      ((∃ j : ι, j ∉ W ∧ 0 < G w j ∧ 0 < b j ∧ u j ≠ 0) → 0 < DB - DT)) ∧
    (G * Matrix.diagonal f = 1 + G * P ∧
      ∀ w : ι, f w * G w w = 1 + (G * P) w w ∧ 1 ≤ f w * G w w) ∧
    (∀ w : ι, 0 < f w → 0 < b w → u w ≠ 0 →
      (multiQuadAsymVec G q (maskOn {w} b) u w - multiQuadAsymVec G q (fun _ => 0) u w) /
          (2 * (f w * u w) ^ 2) =
        normCurvCoeff (f w) (b w) * (f w * G w w)) ∧
    (∀ w1 w2 : ι, w1 ≠ w2 →
      f w1 = f w2 → b w1 = b w2 → u w1 = u w2 →
      0 < f w1 → 0 < b w1 → u w1 ≠ 0 →
      let XW1 := multiQuadAsymVec G q (maskOn {w1, w2} b) u w1 - multiQuadAsymVec G q (fun _ => 0) u w1
      let XW2 := multiQuadAsymVec G q (maskOn {w1, w2} b) u w2 - multiQuadAsymVec G q (fun _ => 0) u w2
      ((XW1 + XW2) / 2) / (2 * (f w1 * u w1) ^ 2) =
        normCurvCoeff (f w1) (b w1) * (f w1 * ((G w1 w1 + G w1 w2 + G w2 w1 + G w2 w2) / 2))) := by
  have hdiff_gen : ∀ (m : ι → ℝ) (w : ι),
      multiQuadAsymVec G q m u w - multiQuadAsymVec G q (fun _ => 0) u w =
        ∑ j : ι, G w j * (m j * u j ^ 2) := by
    intro m w
    unfold multiQuadAsymVec
    simp only [Matrix.mulVec, dotProduct, zero_mul, zero_sub]
    rw [← Finset.sum_sub_distrib]
    refine Finset.sum_congr rfl ?_
    intro j _
    ring
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro m k2 hk2
    have hmul : k2 = G.mulVec (fun j => q j - m j * u j ^ 2) := by
      calc k2 = (1 : Matrix ι ι ℝ).mulVec k2 := by simp
        _ = (G * J).mulVec k2 := by rw [hGJ]
        _ = G.mulVec (J.mulVec k2) := by rw [Matrix.mulVec_mulVec]
        _ = G.mulVec (fun j => q j - m j * u j ^ 2) := by rw [hk2]
    ext i
    rw [hmul]
    unfold multiQuadAsymVec
    simp only [Matrix.mulVec, dotProduct]
    rw [← Finset.sum_neg_distrib]
    refine Finset.sum_congr rfl ?_
    intro j _
    ring
  · intro w
    dsimp only
    have hDL : multiQuadAsymVec G q b u w - multiQuadAsymVec G q (fun _ => 0) u w =
        ∑ j : ι, G w j * (b j * u j ^ 2) := hdiff_gen b w
    have hDW : multiQuadAsymVec G q (maskOn W b) u w - multiQuadAsymVec G q (fun _ => 0) u w =
        ∑ j ∈ W, G w j * (b j * u j ^ 2) := by
      rw [hdiff_gen (maskOn W b) w]
      unfold maskOn
      rw [← Finset.sum_subset (Finset.subset_univ W)]
      · refine Finset.sum_congr rfl ?_
        intro j hj; simp [hj]
      · intro j _ hj; simp [hj]
    have hDB : multiQuadAsymVec G q (maskOff W b) u w - multiQuadAsymVec G q (fun _ => 0) u w =
        ∑ j ∈ Wᶜ, G w j * (b j * u j ^ 2) := by
      rw [hdiff_gen (maskOff W b) w]
      unfold maskOff
      rw [← Finset.sum_subset (Finset.subset_univ Wᶜ)]
      · refine Finset.sum_congr rfl ?_
        intro j hj
        have hnot : j ∉ W := Finset.mem_compl.mp hj
        simp [hnot]
      · intro j _ hj
        have hmem : j ∈ W := by
          by_contra hnot
          exact hj (Finset.mem_compl.mpr hnot)
        simp [hmem]
    have hadd : (multiQuadAsymVec G q b u w - multiQuadAsymVec G q (fun _ => 0) u w) =
        (multiQuadAsymVec G q (maskOn W b) u w - multiQuadAsymVec G q (fun _ => 0) u w) +
        (multiQuadAsymVec G q (maskOff W b) u w - multiQuadAsymVec G q (fun _ => 0) u w) := by
      rw [hDL, hDW, hDB]
      exact (Finset.sum_add_sum_compl W (fun j => G w j * (b j * u j ^ 2))).symm
    have hsyn : multiQuadAsymVec G q b u w - multiQuadAsymVec G q (maskOn W b) u w -
        multiQuadAsymVec G q (maskOff W b) u w + multiQuadAsymVec G q (fun _ => 0) u w = 0 := by
      linarith
    have hDB_nn : 0 ≤ multiQuadAsymVec G q (maskOff W b) u w - multiQuadAsymVec G q (fun _ => 0) u w := by
      rw [hDB]
      exact Finset.sum_nonneg (fun j _ => mul_nonneg (hG_nn w j) (mul_nonneg (hb_nn j) (sq_nonneg (u j))))
    refine ⟨hDL, hDW, hDB, hadd, hsyn, hDB_nn, ?_⟩
    rintro ⟨j0, hj0_not, hGwj, hbj, huj⟩
    rw [hDB]
    have hj0_mem : j0 ∈ Wᶜ := Finset.mem_compl.mpr hj0_not
    have hterm_pos : 0 < G w j0 * (b j0 * u j0 ^ 2) :=
      mul_pos hGwj (mul_pos hbj (sq_pos_of_ne_zero huj))
    have hrest_nn : 0 ≤ ∑ j ∈ Wᶜ.erase j0, G w j * (b j * u j ^ 2) :=
      Finset.sum_nonneg (fun j _ => mul_nonneg (hG_nn w j) (mul_nonneg (hb_nn j) (sq_nonneg (u j))))
    have hsplit := Finset.add_sum_erase Wᶜ (fun j => G w j * (b j * u j ^ 2)) hj0_mem
    linarith
  · have hM : G * Matrix.diagonal f = 1 + G * P := by
      have hsub : G * (Matrix.diagonal f - P) = 1 := by rw [← hJ, hGJ]
      rw [Matrix.mul_sub] at hsub
      exact eq_add_of_sub_eq hsub
    refine ⟨hM, ?_⟩
    intro w
    have hent : (G * Matrix.diagonal f) w w = (1 + G * P) w w := congrFun (congrFun hM w) w
    have hlhs : (G * Matrix.diagonal f) w w = f w * G w w := by
      simp [Matrix.mul_diagonal, mul_comm]
    have hrhs : (1 + G * P) w w = 1 + (G * P) w w := by
      simp [Matrix.add_apply]
    have heq : f w * G w w = 1 + (G * P) w w := by rw [← hlhs, ← hrhs, hent]
    have hGP_nn : 0 ≤ (G * P) w w := by
      simp only [Matrix.mul_apply]
      exact Finset.sum_nonneg (fun k _ => mul_nonneg (hG_nn w k) (hP_nn k w))
    exact ⟨heq, by linarith⟩
  · intro w hfw hbw huw
    have hXW : multiQuadAsymVec G q (maskOn {w} b) u w - multiQuadAsymVec G q (fun _ => 0) u w =
        G w w * (b w * u w ^ 2) := by
      rw [hdiff_gen (maskOn {w} b) w]
      unfold maskOn
      rw [← Finset.sum_subset (Finset.subset_univ ({w} : Finset ι))]
      · simp
      · intro j _ hj; simp [hj]
    rw [hXW]
    unfold normCurvCoeff
    have hden : 2 * (f w * u w) ^ 2 ≠ 0 := by positivity
    field_simp [hfw.ne', huw, hden]
  · intro w1 w2 hne hfeq hbeq hueq hfw1 hbw1 huw1
    dsimp only
    have hX1 : multiQuadAsymVec G q (maskOn {w1, w2} b) u w1 -
        multiQuadAsymVec G q (fun _ => 0) u w1 =
        (G w1 w1 + G w1 w2) * (b w1 * u w1 ^ 2) := by
      rw [hdiff_gen (maskOn {w1, w2} b) w1]
      unfold maskOn
      rw [← Finset.sum_subset (Finset.subset_univ ({w1, w2} : Finset ι))]
      · rw [Finset.sum_pair hne]
        simp [hbeq, hueq]; ring
      · intro j _ hj; simp [hj]
    have hX2 : multiQuadAsymVec G q (maskOn {w1, w2} b) u w2 -
        multiQuadAsymVec G q (fun _ => 0) u w2 =
        (G w2 w1 + G w2 w2) * (b w1 * u w1 ^ 2) := by
      rw [hdiff_gen (maskOn {w1, w2} b) w2]
      unfold maskOn
      rw [← Finset.sum_subset (Finset.subset_univ ({w1, w2} : Finset ι))]
      · rw [Finset.sum_pair hne]
        simp [hbeq, hueq]; ring
      · intro j _ hj; simp [hj]
    rw [hX1, hX2]
    unfold normCurvCoeff
    have hden : 2 * (f w1 * u w1) ^ 2 ≠ 0 := by positivity
    field_simp [hfw1.ne', huw1, hden]
    ring

end Part2MultiSliceCurvatureDecomposition

/-! ##########################################################################################
    PART 3 — BOUNDARY-WALL PARITY CONSERVATION/FLIP & `S¹/ℤ₂` HALF-STEP REPRESENTABILITY
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3BoundaryWallParityAndOrbifold

/-- Affine slab coupling with `w` open walls removed from `2` (`k = 2 - w` walls removed per slab,
    relative to the open 2-wall intercept `a2`): `A_w(n) = a2 + Δ n + (2 - w) δ`. -/
def slabCouplingWithRemovedWalls (a2 Δ δ : ℝ) (k n : ℤ) : ℝ :=
  a2 + Δ * (n : ℝ) + (k : ℝ) * δ

/-- **Part 3 Headline Theorem (`.mathematics`):**
Proves the corrected boundary-wall parity conservation/flip law and `S¹/ℤ₂` half-step representability:
1. Exact wall-removal shift identities: for `k = 2 - w` removed open walls per weak sector with
   `|2 δ - Δ| ≤ η`, `S_w - S_2 = 2 k δ`, `|S_w - S_2 - k Δ| ≤ |k| η`, and `D_w - D_2 = 0`;
2. **Even-wall parity conservation (`k = 2`, Open → Periodic `S¹`)**: reuses Module 105's
   `robust_affine_parity_exclusion` under the full combined band including `2 η`: removing both open
   walls shifts the forced integer sum from `s` to `s - 2` (same parity mod 2!), so the forbidden
   midpoint `D_targ ≈ (aR - aL) + Δ (s + 2j + 1)` remains strictly excluded;
3. **Odd-wall parity flip (`k = 1`, Open → 1-Wall, conditional on fixed `(S_targ, D_targ)` and exact
   living half-slice deficit `2 δ = Δ`)**: the integer pair `(l, r) = (-j - 1, s + j)` satisfies
   `l + r = s - 1` and `r - l = s + 2j + 1`, hitting `(S_targ, D_targ)` with exact zero affine error;
4. **Zero-deficit bare invariance (`δ = 0`, frozen uniform baseline)**: removing walls leaves bare
   sum and difference identically unchanged (`S_w = S_2`, `D_w = D_2`);
5. **`S¹/ℤ₂` orbifold half-step representability (`step = Δ / 2`)**: for every `s, j : ℤ`, setting
   `kD = s + 2 j + 1`, `ML = s - kD` and `MR = s + kD` satisfy `(Δ/2)(ML + MR) = Δ s`,
   `(Δ/2)(MR - ML) = Δ (s + 2 j + 1)`, and when `s % 2 = 0`, BOTH `ML % 2 = 1` and `MR % 2 = 1`
   (exact odd site-link covering-circle indices). -/
theorem boundary_wall_parity_conservation_flip_and_orbifold_law :
    (∀ (aL aR Δ δ η : ℝ) (k l r : ℤ),
      |2 * δ - Δ| ≤ η →
      let SL2 := slabCouplingWithRemovedWalls aL Δ δ 0 l
      let SR2 := slabCouplingWithRemovedWalls aR Δ δ 0 r
      let SLw := slabCouplingWithRemovedWalls aL Δ δ k l
      let SRw := slabCouplingWithRemovedWalls aR Δ δ k r
      (SLw + SRw) - (SL2 + SR2) = 2 * (k : ℝ) * δ ∧
      |(SLw + SRw) - (SL2 + SR2) - (k : ℝ) * Δ| ≤ |(k : ℝ)| * η ∧
      (SRw - SLw) - (SR2 - SL2) = 0) ∧
    (∀ (l r s j : ℤ) (Δ δ η aL aR εL εR eL eR S_targ D_targ wS wD : ℝ),
      0 < Δ → |2 * δ - Δ| ≤ η → |εL| ≤ eL → |εR| ≤ eR →
      wS + |S_targ - ((aL + aR) + Δ * (s : ℝ))| + (eL + eR) + 2 * η < Δ →
      wD + |D_targ - ((aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ))| + (eL + eR) < Δ →
      |(slabCouplingWithRemovedWalls aL Δ δ 2 l + εL) +
          (slabCouplingWithRemovedWalls aR Δ δ 2 r + εR) - S_targ| ≤ wS →
      |(slabCouplingWithRemovedWalls aR Δ δ 2 r + εR) -
          (slabCouplingWithRemovedWalls aL Δ δ 2 l + εL) - D_targ| ≤ wD → False) ∧
    (∀ (s j : ℤ) (Δ δ aL aR : ℝ),
      2 * δ = Δ →
      let l : ℤ := -j - 1
      let r : ℤ := s + j
      l + r = s - 1 ∧
      r - l = s + 2 * j + 1 ∧
      slabCouplingWithRemovedWalls aL Δ δ 1 l + slabCouplingWithRemovedWalls aR Δ δ 1 r =
        (aL + aR) + Δ * (s : ℝ) ∧
      slabCouplingWithRemovedWalls aR Δ δ 1 r - slabCouplingWithRemovedWalls aL Δ δ 1 l =
        (aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ)) ∧
    (∀ (aL aR Δ : ℝ) (k l r : ℤ),
      slabCouplingWithRemovedWalls aL Δ 0 k l + slabCouplingWithRemovedWalls aR Δ 0 k r =
        slabCouplingWithRemovedWalls aL Δ 0 0 l + slabCouplingWithRemovedWalls aR Δ 0 0 r ∧
      slabCouplingWithRemovedWalls aR Δ 0 k r - slabCouplingWithRemovedWalls aL Δ 0 k l =
        slabCouplingWithRemovedWalls aR Δ 0 0 r - slabCouplingWithRemovedWalls aL Δ 0 0 l) ∧
    (∀ (s j : ℤ) (Δ aL aR : ℝ),
      let kD : ℤ := s + 2 * j + 1
      let ML : ℤ := s - kD
      let MR : ℤ := s + kD
      (aL + (Δ / 2) * (ML : ℝ)) + (aR + (Δ / 2) * (MR : ℝ)) = (aL + aR) + Δ * (s : ℝ) ∧
      (aR + (Δ / 2) * (MR : ℝ)) - (aL + (Δ / 2) * (ML : ℝ)) =
        (aR - aL) + Δ * ((s + 2 * j + 1 : ℤ) : ℝ) ∧
      (s % 2 = 0 → ML % 2 = 1 ∧ MR % 2 = 1)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro aL aR Δ δ η k l r heta
    dsimp only
    have hsum : (slabCouplingWithRemovedWalls aL Δ δ k l + slabCouplingWithRemovedWalls aR Δ δ k r) -
        (slabCouplingWithRemovedWalls aL Δ δ 0 l + slabCouplingWithRemovedWalls aR Δ δ 0 r) =
        2 * (k : ℝ) * δ := by
      unfold slabCouplingWithRemovedWalls; push_cast; ring
    have hdiff : (slabCouplingWithRemovedWalls aR Δ δ k r - slabCouplingWithRemovedWalls aL Δ δ k l) -
        (slabCouplingWithRemovedWalls aR Δ δ 0 r - slabCouplingWithRemovedWalls aL Δ δ 0 l) = 0 := by
      unfold slabCouplingWithRemovedWalls; push_cast; ring
    have hbd : |(slabCouplingWithRemovedWalls aL Δ δ k l + slabCouplingWithRemovedWalls aR Δ δ k r) -
        (slabCouplingWithRemovedWalls aL Δ δ 0 l + slabCouplingWithRemovedWalls aR Δ δ 0 r) -
        (k : ℝ) * Δ| ≤ |(k : ℝ)| * η := by
      rw [hsum]
      have hfac : 2 * (k : ℝ) * δ - (k : ℝ) * Δ = (k : ℝ) * (2 * δ - Δ) := by ring
      rw [hfac, abs_mul]
      exact mul_le_mul_of_nonneg_left heta (abs_nonneg _)
    exact ⟨hsum, hbd, hdiff⟩
  · intro l r s j Δ δ η aL aR εL εR eL eR S_targ D_targ wS wD hΔ heta hεL hεR hs_band hd_band hsum hdiff
    -- Rewrite k=2 removed walls as a shift in S_targ by -2Δ with error 2(2δ-Δ) absorbed into wS' = wS + 2η
    have hS_rew : |(aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - (S_targ - 2 * Δ)| ≤
        wS + 2 * η := by
      have hsplit : (aL + Δ * (l : ℝ) + εL) + (aR + Δ * (r : ℝ) + εR) - (S_targ - 2 * Δ) =
          ((slabCouplingWithRemovedWalls aL Δ δ 2 l + εL) +
            (slabCouplingWithRemovedWalls aR Δ δ 2 r + εR) - S_targ) - 2 * (2 * δ - Δ) := by
        unfold slabCouplingWithRemovedWalls; push_cast; ring
      rw [hsplit]
      have htri := abs_sub
        ((slabCouplingWithRemovedWalls aL Δ δ 2 l + εL) +
          (slabCouplingWithRemovedWalls aR Δ δ 2 r + εR) - S_targ)
        (2 * (2 * δ - Δ))
      have habs2 : |2 * (2 * δ - Δ)| = 2 * |2 * δ - Δ| := by
        rw [abs_mul, abs_of_pos two_pos]
      linarith
    have hD_rew : |(aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ| ≤ wD := by
      have heq : (aR + Δ * (r : ℝ) + εR) - (aL + Δ * (l : ℝ) + εL) - D_targ =
          (slabCouplingWithRemovedWalls aR Δ δ 2 r + εR) -
            (slabCouplingWithRemovedWalls aL Δ δ 2 l + εL) - D_targ := by
        unfold slabCouplingWithRemovedWalls; push_cast; ring
      rw [heq]; exact hdiff
    have hs_band' : (wS + 2 * η) + |(S_targ - 2 * Δ) - ((aL + aR) + Δ * ((s - 2 : ℤ) : ℝ))| +
        (eL + eR) < Δ := by
      have heq : (S_targ - 2 * Δ) - ((aL + aR) + Δ * ((s - 2 : ℤ) : ℝ)) =
          S_targ - ((aL + aR) + Δ * (s : ℝ)) := by
        push_cast; ring
      rw [heq]; linarith
    have hd_band' : wD + |D_targ - ((aR - aL) + Δ * (((s - 2) + 2 * (j + 1) + 1 : ℤ) : ℝ))| +
        (eL + eR) < Δ := by
      have heq : ((s - 2) + 2 * (j + 1) + 1 : ℤ) = s + 2 * j + 1 := by ring
      rw [heq]; exact hd_band
    exact robust_affine_parity_exclusion l r (s - 2) (j + 1) Δ aL aR εL εR eL eR
      (S_targ - 2 * Δ) D_targ (wS + 2 * η) wD hΔ hεL hεR hs_band' hd_band' hS_rew hD_rew
  · intro s j Δ δ aL aR h2δ
    dsimp only
    refine ⟨by omega, by omega, ?_, ?_⟩
    · unfold slabCouplingWithRemovedWalls
      push_cast
      linarith
    · unfold slabCouplingWithRemovedWalls
      push_cast
      ring
  · intro aL aR Δ k l r
    unfold slabCouplingWithRemovedWalls
    constructor <;> ring
  · intro s j Δ aL aR
    dsimp only
    refine ⟨?_, ?_, ?_⟩
    · push_cast; ring
    · push_cast; ring
    · intro hseven; constructor <;> omega

end Part3BoundaryWallParityAndOrbifold

/-! ##########################################################################################
    PART 4 — `.rooted` 2-NODE LIVING-WALL + BULK FEEDBACK BRIDGE (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedTwoNodeFeedbackBridge

/-- Constructive 2-node conditional feedback predicate at operating wall coupling `Kw`, bulk
    coupling `Kb`, and near-cliff anchor `Kref` (`0 < Kref ≤ Kw`): sets
    `pww = pwb = f_ref / 4`, `pbb = pbw = f_b / 4` (`f_ref = eqAlignmentU1Slope rW Kref`,
    `f_b = eqAlignmentU1Slope rB Kb`), certifying positive Schur complement `s_w = f_w - f_ref / 3`,
    exact gain `Γ_w = f_w / (f_w - f_ref / 3) > 1`, exact normalized isolation `Q_W / C_0 = Γ_w`,
    strictly positive interior curvature transmission `X_B > 0`, and zero `O(h²)` synergy. -/
def twoNodeFeedbackAt (rW rB Kref Kw Kb : ℝ) : Prop :=
  let fw := eqAlignmentU1Slope rW Kw
  let fb := eqAlignmentU1Slope rB Kb
  let fref := eqAlignmentU1Slope rW Kref
  let bw := eqAlignmentU1Curv rW Kw
  let bb := eqAlignmentU1Curv rB Kb
  let pww := fref / 4
  let pwb := fref / 4
  let pbw := fb / 4
  let pbb := fb / 4
  0 < twoNodeDet fw fb pww pwb pbw pbb ∧
  twoNodeSchur fw fb pww pwb pbw pbb = fw - fref / 3 ∧
  1 < twoNodeWallGain fw fb pww pwb pbw pbb ∧
  twoNodeWallGain fw fb pww pwb pbw pbb = fw / (fw - fref / 3) ∧
  (∀ qw qb uw ub : ℝ, uw ≠ 0 → ub ≠ 0 →
    twoNodeWallExcess fw fb pww pwb pbw pbb qw qb bw uw ub / (2 * (fw * uw) ^ 2) /
      normCurvCoeff fw bw = twoNodeWallGain fw fb pww pwb pbw pbb ∧
    0 < twoNodeIntExcess fw fb pww pwb pbw pbb qw qb bb uw ub ∧
    twoNodeSynergyExcess fw fb pww pwb pbw pbb qw qb bw bb uw ub = 0)

private lemma twoNodeFeedbackAt_of_le {rW rB Kref Kw Kb : ℝ}
    (hrW : 0 < rW) (hrB : 0 < rB) (hKref : 0 < Kref) (hle : Kref ≤ Kw) (hKb : 0 < Kb) :
    twoNodeFeedbackAt rW rB Kref Kw Kb := by
  have hKw : 0 < Kw := lt_of_lt_of_le hKref hle
  have h2W := abelian_global_third_derivative_negativity_and_monotone_compliance_law.2.2.1 rW hrW
  have h2B := abelian_global_third_derivative_negativity_and_monotone_compliance_law.2.2.1 rB hrB
  have hfref_pos : 0 < eqAlignmentU1Slope rW Kref := by
    unfold eqAlignmentU1Slope
    exact mul_pos (div_pos two_pos hrW) (hasDerivAt_invResponseU1_and_bounds hKref).2.1
  have hfw_ge : eqAlignmentU1Slope rW Kref ≤ eqAlignmentU1Slope rW Kw := by
    rcases eq_or_lt_of_le hle with rfl | hlt
    · exact le_rfl
    · exact (h2W.2.1 hKref hKw hlt).le
  have hfw_pos : 0 < eqAlignmentU1Slope rW Kw := lt_of_lt_of_le hfref_pos hfw_ge
  have hfb_pos : 0 < eqAlignmentU1Slope rB Kb := by
    unfold eqAlignmentU1Slope
    exact mul_pos (div_pos two_pos hrB) (hasDerivAt_invResponseU1_and_bounds hKb).2.1
  have hbw_pos : 0 < eqAlignmentU1Curv rW Kw := by
    unfold eqAlignmentU1Curv invResponseU1B
    exact mul_pos (div_pos two_pos hrW) (div_pos (invResponseU1W_pos hKw) hKw)
  have hbb_pos : 0 < eqAlignmentU1Curv rB Kb := by
    unfold eqAlignmentU1Curv invResponseU1B
    exact mul_pos (div_pos two_pos hrB) (div_pos (invResponseU1W_pos hKb) hKb)
  have hd_pos : 0 < eqAlignmentU1Slope rB Kb - eqAlignmentU1Slope rB Kb / 4 := by linarith
  have hdet_pos : 0 < twoNodeDet (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
      (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
      (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4) := by
    unfold twoNodeDet
    have hfac : (eqAlignmentU1Slope rW Kw - eqAlignmentU1Slope rW Kref / 4) *
        (eqAlignmentU1Slope rB Kb - eqAlignmentU1Slope rB Kb / 4) -
        (eqAlignmentU1Slope rW Kref / 4) * (eqAlignmentU1Slope rB Kb / 4) =
        (3 / 4) * eqAlignmentU1Slope rB Kb *
          (eqAlignmentU1Slope rW Kw - eqAlignmentU1Slope rW Kref / 3) := by ring
    rw [hfac]
    have h1 : 0 < (3 / 4 : ℝ) * eqAlignmentU1Slope rB Kb := by linarith
    have h2 : 0 < eqAlignmentU1Slope rW Kw - eqAlignmentU1Slope rW Kref / 3 := by linarith
    exact mul_pos h1 h2
  have hschur : twoNodeSchur (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
      (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
      (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4) =
      eqAlignmentU1Slope rW Kw - eqAlignmentU1Slope rW Kref / 3 := by
    rw [twoNodeSchur_eq_sub hd_pos]
    field_simp [hfb_pos.ne']
    ring
  have hG_gt : 1 < twoNodeWallGain (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
      (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
      (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4) :=
    twoNodeWallGain_gt_one (by linarith) (by linarith) (by linarith) hd_pos hdet_pos
      (Or.inl (by linarith))
  have hG_eq : twoNodeWallGain (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
      (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
      (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4) =
      eqAlignmentU1Slope rW Kw / (eqAlignmentU1Slope rW Kw - eqAlignmentU1Slope rW Kref / 3) := by
    unfold twoNodeWallGain; rw [hschur]
  refine ⟨hdet_pos, hschur, hG_gt, hG_eq, ?_⟩
  intro qw qb uw ub huw hub
  have hP1 := two_node_living_curvature_decomposition_and_gain_monotonicity_law
  have h1a := hP1.1 (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
    (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
    (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4)
    qw qb (eqAlignmentU1Curv rW Kw) (eqAlignmentU1Curv rB Kb) uw ub
    hfw_pos hfb_pos (by linarith) (by linarith) (by linarith) (by linarith) hd_pos hdet_pos hbb_pos.le
  have h1b := hP1.2.1 (eqAlignmentU1Slope rW Kw) (eqAlignmentU1Slope rB Kb)
    (eqAlignmentU1Slope rW Kref / 4) (eqAlignmentU1Slope rW Kref / 4)
    (eqAlignmentU1Slope rB Kb / 4) (eqAlignmentU1Slope rB Kb / 4)
    qw qb (eqAlignmentU1Curv rW Kw) uw ub
    hfw_pos hfb_pos (by linarith) (by linarith) (by linarith) (by linarith) hd_pos hdet_pos hbw_pos huw
  exact ⟨h1b.2.2.2.1, h1a.2.2.2.2.2 (by linarith) hbb_pos hub, h1a.2.2.2.1⟩

/-- **Part 4 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Reuses Module 103's irreducible `LivingComplianceTwoCurvatureBridgePackage S P` over Module 79's
living unquenched `CliffordCLR` slab `P` (zero new dead fields), wiring BOTH `P.h_eq_WallU1Unq`
and `P.h_eq_BulkU1Unq` to Part 1's coupled 2-node wall+bulk feedback decomposition:
1. Certifies living wall/bulk/vertical ordering and exact wall & bulk equilibrium alignments
   `eqAlignmentU1 rW P.KWallU1Unq = cW` and `eqAlignmentU1 rB P.KhBulkU1Unq = cB`;
2. Certifies `twoNodeFeedbackAt rW rB B.K_neg K P.KhBulkU1Unq` at ALL FOUR operating wall couplings
   `B.K_neg < P.KWallU1Unq < B.K_pos < B.K_pos2` (exact `Q_W / C_0 = Γ_w > 1`, `X_B > 0`, `X_syn = 0`);
3. Certifies the strict 3-step collective-feedback cliff-approach chain
   `1 < Γ(B.K_pos2) < Γ(B.K_pos) < Γ(P.KWallU1Unq) < Γ(B.K_neg) = 3/2`. -/
theorem canonical_living_wall_bulk_two_node_feedback_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingComplianceTwoCurvatureBridgePackage S P) :
    let rW : ℝ := (S.r_5D : ℝ) - 1
    let rB : ℝ := (S.r_5D : ℝ)
    let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
    let cB : ℝ := cHorizBulk P.P4Unq P.P5Unq
    let fref := eqAlignmentU1Slope rW B.K_neg
    let fb := eqAlignmentU1Slope rB P.KhBulkU1Unq
    let Γ := fun K : ℝ =>
      twoNodeWallGain (eqAlignmentU1Slope rW K) fb (fref / 4) (fref / 4) (fb / 4) (fb / 4)
    (P.KWallU1Unq < P.KhBulkU1Unq ∧ P.KhBulkU1Unq < P.KvBulkU1Unq ∧
      eqAlignmentU1 rW P.KWallU1Unq = cW ∧ eqAlignmentU1 rB P.KhBulkU1Unq = cB) ∧
    (twoNodeFeedbackAt rW rB B.K_neg B.K_neg P.KhBulkU1Unq ∧
      twoNodeFeedbackAt rW rB B.K_neg P.KWallU1Unq P.KhBulkU1Unq ∧
      twoNodeFeedbackAt rW rB B.K_neg B.K_pos P.KhBulkU1Unq ∧
      twoNodeFeedbackAt rW rB B.K_neg B.K_pos2 P.KhBulkU1Unq) ∧
    (1 < Γ B.K_pos2 ∧
      Γ B.K_pos2 < Γ B.K_pos ∧
      Γ B.K_pos < Γ P.KWallU1Unq ∧
      Γ P.KWallU1Unq < Γ B.K_neg ∧
      Γ B.K_neg = 3 / 2) := by
  intro rW rB cW cB fref fb Γ
  have h105 := canonical_living_wall_cliff_approach_monotone_bridge S hr4 hr5 P B
  dsimp only at h105
  have hrW_pos : 0 < rW := by dsimp [rW]; rw [hr5]; norm_num
  have hrB_pos : 0 < rB := by dsimp [rB]; rw [hr5]; norm_num
  have hbulk_eq : eqAlignmentU1 rB P.KhBulkU1Unq = cB := by
    have hclr := P.h_eq_BulkU1Unq
    unfold alignedCliffordCLR_U1 at hclr
    have hmul : cB * Foundation.Rung0.CliffordMotherPrimitive.R_U1 P.KhBulkU1Unq -
        2 * P.KhBulkU1Unq / rB = 0 := by
      rcases mul_eq_zero.mp hclr with hη0 | hres
      · exfalso; linarith [S.h_η_pos]
      · exact hres
    have hRpos : 0 < Foundation.Rung0.CliffordMotherPrimitive.R_U1 P.KhBulkU1Unq :=
      R_U1_pos_of_pos P.h_KhBulkU1Unq_pos
    have h1 : cB * Foundation.Rung0.CliffordMotherPrimitive.R_U1 P.KhBulkU1Unq =
        2 * P.KhBulkU1Unq / rB := sub_eq_zero.mp hmul
    unfold eqAlignmentU1
    rw [div_eq_iff (mul_ne_zero hrB_pos.ne' hRpos.ne')]
    have hassoc : cB * (rB * Foundation.Rung0.CliffordMotherPrimitive.R_U1 P.KhBulkU1Unq) =
        rB * (cB * Foundation.Rung0.CliffordMotherPrimitive.R_U1 P.KhBulkU1Unq) := by ring
    rw [hassoc, h1]
    field_simp [hrB_pos.ne']
  have hKpos_pos : 0 < B.K_pos := lt_trans P.h_KWallU1Unq_pos B.h_Kw_lt_Kpos
  have hKneg_le_Kw : B.K_neg ≤ P.KWallU1Unq := B.h_Kneg_lt_Kw.le
  have hKneg_le_Kp : B.K_neg ≤ B.K_pos := (lt_trans B.h_Kneg_lt_Kw B.h_Kw_lt_Kpos).le
  have hKneg_le_Kp2 : B.K_neg ≤ B.K_pos2 :=
    (lt_trans (lt_trans B.h_Kneg_lt_Kw B.h_Kw_lt_Kpos) B.h_Kpos_lt_Kpos2).le
  have hF0 := twoNodeFeedbackAt_of_le hrW_pos hrB_pos B.h_Kneg_pos le_rfl P.h_KhBulkU1Unq_pos
  have hF1 := twoNodeFeedbackAt_of_le hrW_pos hrB_pos B.h_Kneg_pos hKneg_le_Kw P.h_KhBulkU1Unq_pos
  have hF2 := twoNodeFeedbackAt_of_le hrW_pos hrB_pos B.h_Kneg_pos hKneg_le_Kp P.h_KhBulkU1Unq_pos
  have hF3 := twoNodeFeedbackAt_of_le hrW_pos hrB_pos B.h_Kneg_pos hKneg_le_Kp2 P.h_KhBulkU1Unq_pos
  have h2W := abelian_global_third_derivative_negativity_and_monotone_compliance_law.2.2.1 rW hrW_pos
  have hfref_pos : 0 < fref := by
    unfold fref eqAlignmentU1Slope
    exact mul_pos (div_pos two_pos hrW_pos) (hasDerivAt_invResponseU1_and_bounds B.h_Kneg_pos).2.1
  have hfb_pos : 0 < fb := by
    unfold fb eqAlignmentU1Slope
    exact mul_pos (div_pos two_pos hrB_pos) (hasDerivAt_invResponseU1_and_bounds P.h_KhBulkU1Unq_pos).2.1
  have hd_pos : 0 < fb - fb / 4 := by linarith
  have hfw0_lt_1 : eqAlignmentU1Slope rW B.K_neg < eqAlignmentU1Slope rW P.KWallU1Unq :=
    h2W.2.1 B.h_Kneg_pos P.h_KWallU1Unq_pos B.h_Kneg_lt_Kw
  have hfw1_lt_2 : eqAlignmentU1Slope rW P.KWallU1Unq < eqAlignmentU1Slope rW B.K_pos :=
    h2W.2.1 P.h_KWallU1Unq_pos hKpos_pos B.h_Kw_lt_Kpos
  have hfw2_lt_3 : eqAlignmentU1Slope rW B.K_pos < eqAlignmentU1Slope rW B.K_pos2 :=
    h2W.2.1 hKpos_pos (lt_trans hKpos_pos B.h_Kpos_lt_Kpos2) B.h_Kpos_lt_Kpos2
  have hG10 : Γ P.KWallU1Unq < Γ B.K_neg :=
    twoNodeWallGain_strictAnti_fw hfw0_lt_1 (by linarith) (by linarith) (by linarith)
      hd_pos hF0.1 (Or.inl (by linarith))
  have hG21 : Γ B.K_pos < Γ P.KWallU1Unq :=
    twoNodeWallGain_strictAnti_fw hfw1_lt_2 (by linarith)
      (by linarith) (by linarith) hd_pos hF1.1 (Or.inl (by linarith))
  have hG32 : Γ B.K_pos2 < Γ B.K_pos :=
    twoNodeWallGain_strictAnti_fw hfw2_lt_3
      (by linarith) (by linarith) (by linarith) hd_pos hF2.1 (Or.inl (by linarith))
  have hG0_val : Γ B.K_neg = 3 / 2 := by
    have hEq := hF0.2.2.2.1
    dsimp only [Γ]
    rw [hEq]
    have hden : eqAlignmentU1Slope rW B.K_neg - eqAlignmentU1Slope rW B.K_neg / 3 ≠ 0 := by
      change fref - fref / 3 ≠ 0; linarith
    rw [div_eq_iff hden]
    ring
  refine ⟨⟨h105.1.1, h105.1.2.1, h105.1.2.2, hbulk_eq⟩, ⟨hF0, hF1, hF2, hF3⟩,
    ⟨hF3.2.2.1, hG32, hG21, hG10, hG0_val⟩⟩

end Part4RootedTwoNodeFeedbackBridge

/-! ##########################################################################################
    PART 5 — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT 2-NODE FEEDBACK WITNESS
    (`root := .rooted`, `eft_interface_bridged`)
    ########################################################################################## -/

section Part5PhysicalAlignmentTwoNodeWitness

/-- **Part 5 Headline Theorem (`.rooted`, `eft_interface_bridged`):**
Constructive non-vacuous witness instantiating Part 4 on Module 105's Amos `(0, 1)` physical
living slab (`r_4D = 5, r_5D = 7, cW = 199/260`, `(K_W/2, K_W, 3K_W/2, 7K_W/4)`):
certifies strictly inside the Lean 4 kernel that ALL four wall alignments AND the actual living
bulk alignment `cB = eqAlignmentU1 rB P.KhBulkU1Unq` lie strictly inside `(0, 1)` AND satisfy
the full 3-step strict collective-feedback cliff ordering
`1 < Γ(7K_W/4) < Γ(3K_W/2) < Γ(K_W) < Γ(K_W/2) = 3/2`, together with `Q_W / C_0 = Γ_w`,
`X_B > 0`, and `X_syn = 0` at every operating point. -/
theorem canonical_physical_alignment_two_node_feedback_witness :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingComplianceTwoCurvatureBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      cHorizWall P.P4Unq P.P5Unq = 199 / 260 ∧
      B.K_neg = P.KWallU1Unq / 2 ∧
      B.K_pos = (3 / 2) * P.KWallU1Unq ∧
      B.K_pos2 = (7 / 4) * P.KWallU1Unq ∧
      (let rW : ℝ := (S.r_5D : ℝ) - 1
       let rB : ℝ := (S.r_5D : ℝ)
       let cW : ℝ := cHorizWall P.P4Unq P.P5Unq
       let cB : ℝ := cHorizBulk P.P4Unq P.P5Unq
       let fref := eqAlignmentU1Slope rW B.K_neg
       let fb := eqAlignmentU1Slope rB P.KhBulkU1Unq
       let Γ := fun K : ℝ =>
         twoNodeWallGain (eqAlignmentU1Slope rW K) fb (fref / 4) (fref / 4) (fb / 4) (fb / 4)
       0 < eqAlignmentU1 rW B.K_neg ∧
       eqAlignmentU1 rW B.K_neg < cW ∧
       cW < eqAlignmentU1 rW B.K_pos ∧
       eqAlignmentU1 rW B.K_pos < eqAlignmentU1 rW B.K_pos2 ∧
       eqAlignmentU1 rW B.K_pos2 < 1 ∧
       0 < cB ∧ cB < 1 ∧ eqAlignmentU1 rB P.KhBulkU1Unq = cB ∧
       twoNodeFeedbackAt rW rB B.K_neg P.KWallU1Unq P.KhBulkU1Unq ∧
       1 < Γ B.K_pos2 ∧
       Γ B.K_pos2 < Γ B.K_pos ∧
       Γ B.K_pos < Γ P.KWallU1Unq ∧
       Γ P.KWallU1Unq < Γ B.K_neg ∧
       Γ B.K_neg = 3 / 2) := by
  obtain ⟨S, P, B, hr4, hr5, hcW, hKn, hKp, hKp2, hc0, hc1, hc2, hc3, hc4, _, _, _⟩ :=
    canonical_physical_alignment_multiregime_cliff_witness
  have hbr := canonical_living_wall_bulk_two_node_feedback_bridge S hr4 hr5 P B
  dsimp only at hbr
  have hP4_pos : 0 < P.P4Unq := lt_trans P.slab.h_P4_pos P.h_P4_lt_P4Unq
  have hP5_pos : 0 < P.P5Unq := lt_trans hP4_pos P.h_P4Unq_lt_P5Unq
  have hcB_pos : 0 < cHorizBulk P.P4Unq P.P5Unq := by
    unfold cHorizBulk; linarith
  have hcB_lt_one : cHorizBulk P.P4Unq P.P5Unq < 1 := by
    unfold cHorizBulk
    have hP4_lt1 : P.P4Unq < 1 := lt_trans P.h_P4Unq_lt_P5Unq P.h_P5Unq_lt_one
    linarith [P.h_P5Unq_lt_one]
  exact ⟨S, P, B, hr4, hr5, hcW, hKn, hKp, hKp2, hc0, hc1, hc2, hc3, hc4,
    hcB_pos, hcB_lt_one, hbr.1.2.2.2, hbr.2.1.2.1,
    hbr.2.2.1, hbr.2.2.2.1, hbr.2.2.2.2.1, hbr.2.2.2.2.2.1, hbr.2.2.2.2.2.2⟩

end Part5PhysicalAlignmentTwoNodeWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 106)
    ########################################################################################## -/

section RegisteredNodes

def node_two_node_living_curvature_decomposition_and_gain_monotonicity_law : NodeMeta :=
  { decl := ``two_node_living_curvature_decomposition_and_gain_monotonicity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod105.{normCurvCoeff}, Mathlib.{field_simp, ring, linarith, nlinarith, div_lt_div_iff₀, div_lt_div_of_pos_left}",
      "MODEL: 2-node (wall + interior bulk) coupled living equilibrium Jacobian J = [[fw - pww, -pwb], [-pbw, fb - pbb]] with Schur complement s_w = det J / (fb - pbb), collective gain Gamma_w = fw / s_w, bulk-to-wall transmission tau = pwb / (fb - pbb), and 2x2 factorial curvature arms L=(bw,bb), W=(bw,0), B=(0,bb), T=(0,0)",
      "SCOPE: proves directly in the registered headline (1) exact O(h^2) gauge-nonlinearity cancellation, telescoping additivity X_L = X_W + X_B, zero leading synergy X_syn = 0, wall excess X_W = bw*uw^2/s_w, and nonnegative nonlocal interior transmission X_B = (tau/s_w)*bb*ub^2 (> 0 when pwb,bb>0 and ub!=0); (2) exact normalized gain isolation Q_W / C_{0,w} = Gamma_w >= 1 (> 1 when pww>0 or pwb,pbw>0); (3) exact finite-displacement affine-wall calibration null (m=0 on any three points satisfying c_0 + fw*(K-K_0) = c); and (4) fixed-feedback strict gain monotonicity as fw decreases (requiring pww>0 or pwb,pbw>0) or fb decreases (requiring pwb*pbw>0). HARD BOUNDARY: exact O(h^2) quadratic coefficients and affine finite-displacement wall compliance; O(h^4) finite-loading residuals, stochastic drift, and local open-loop nonlinear replay are audited empirically in EXP-LP-106B"
    ],
    title := "PART 1 (MOD 106) — 2-NODE COUPLED LIVING CURVATURE DECOMPOSITION (`L/W/B/T`) & GAIN MONOTONICITY",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean (Module 106, Part 1)" }

def node_finite_multislice_living_curvature_decomposition_law : NodeMeta :=
  { decl := ``finite_multislice_living_curvature_decomposition_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod105.{normCurvCoeff}, Mathlib.{Matrix.mulVec_mulVec, Matrix.mul_diagonal, Finset.sum_add_sum_compl, Finset.add_sum_erase, field_simp, ring}",
      "MODEL: general finite-bond coupled living stability matrix J = diagonal f - P with inverse G (G * J = 1, G_{ij} >= 0, P_{ij} >= 0, b_j >= 0) and arbitrary wall subset W : Finset iota",
      "SCOPE: proves directly in the registered headline (1) exact matrix inversion of J * k2 = q - m * u^2 via Matrix.mulVec_mulVec; (2) exact gauge-nonlinearity cancellation, subset additivity X_L = X_W + X_B, zero leading synergy X_syn = 0, and strict interior transmission X_B > 0 whenever any j notin W has G_{wj}, b_j > 0 and u_j != 0; (3) exact M-matrix collective gain identity f_w * G_{ww} = 1 + (G*P)_{ww} >= 1; (4) singleton reflection-reduced wall isolation Q_W / C_0 = f_w * G_{ww}; and (5) unreduced symmetric 2-wall pair reflection average. HARD BOUNDARY: exact O(h^2) linear-algebraic coefficient law on finite bond graphs; live 5D SU(4) 2x2 factorial Monte Carlo remains an empirical obligation in EXP-LP-106B"
    ],
    title := "PART 2 (MOD 106) — GENERAL `Fintype` MULTI-SLICE CURVATURE DECOMPOSITION & M-MATRIX GAIN LAW",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean (Module 106, Part 2)" }

def node_boundary_wall_parity_conservation_flip_and_orbifold_law : NodeMeta :=
  { decl := ``boundary_wall_parity_conservation_flip_and_orbifold_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod105.{robust_affine_parity_exclusion}, Mathlib.{omega, linarith, ring, abs_sub, abs_mul}",
      "MODEL: affine slab family A_w(n) = a_2 + Delta*n + (2-w)*delta for k = 2-w removed open walls per weak sector (|2*delta - Delta| <= eta) and S^1/Z_2 half-step lattice (step Delta/2)",
      "SCOPE: proves directly in the registered headline (1) exact removed-wall shift identities S_w - S_2 = 2*k*delta, |S_w - S_2 - k*Delta| <= |k|*eta, D_w - D_2 = 0; (2) even-wall parity conservation (k=2, Open -> Periodic S^1) reusing Module 105's robust_affine_parity_exclusion with explicit 2*eta band margin; (3) odd-wall parity flip (k=1, Open -> 1-Wall, conditional on fixed (S_targ, D_targ) and 2*delta = Delta) with explicit integer solution (-j-1, s+j); (4) zero-deficit bare invariance (delta = 0); and (5) S^1/Z_2 half-step exact representability at odd covering indices (ML, MR) = (s-kD, s+kD) for even s. HARD BOUNDARY: exact affine-grid parity geometry only; real 5D quotient/periodic actions, boundary-dependent heavy thresholds, 2-loop RG running, cutoff eligibility, and phase-shifted look-elsewhere nulls remain empirical obligations in EXP-LP-106A"
    ],
    title := "PART 3 (MOD 106) — BOUNDARY-WALL PARITY CONSERVATION/FLIP & `S¹/ℤ₂` HALF-STEP REPRESENTABILITY",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean (Module 106, Part 3)" }

def node_canonical_living_wall_bulk_two_node_feedback_bridge : NodeMeta :=
  { decl := ``canonical_living_wall_bulk_two_node_feedback_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod79.{TwoStageLivingUnquenchedSlabPackage}, Mod103.{LivingComplianceTwoCurvatureBridgePackage}, Mod105.{abelian_global_third_derivative_negativity_and_monotone_compliance_law, canonical_living_wall_cliff_approach_monotone_bridge}, Part1",
      "MODEL: reuses Module 103's LivingComplianceTwoCurvatureBridgePackage S P over Module 79's living unquenched CliffordCLR slab (zero new dead fields), wiring BOTH P.h_eq_WallU1Unq and P.h_eq_BulkU1Unq with constructive conditional 2-node couplings p_ww = p_wb = f_ref/4, p_bb = p_bw = f_b/4",
      "SCOPE: wires Rung 0 SubstrateSpec S (r_4D = 5, r_5D = 7) and Module 79's wall and bulk equilibria directly to (1) living wall/bulk/vertical ordering and exact wall & bulk equilibrium alignments; (2) Part 1's 2-node curvature decomposition (Q_W/C_0 = Gamma_w > 1, X_B > 0, X_syn = 0) at all four wall couplings B.K_neg < P.KWallU1Unq < B.K_pos < B.K_pos2; and (3) strict 3-step collective-feedback cliff ordering 1 < Gamma(B.K_pos2) < Gamma(B.K_pos) < Gamma(P.KWallU1Unq) < Gamma(B.K_neg) = 3/2. HARD BOUNDARY (eft_interface_bridged): constructive conditional feedback derivatives over the Abelian U(1) living CLR wall+bulk equilibrium; non-Abelian 5D SU(4) Jacobian and 2x2 factorial Monte Carlo remain empirical obligations in EXP-LP-106B"
    ],
    title := "PART 4 (MOD 106) — `.rooted` 2-NODE LIVING-WALL + BULK FEEDBACK BRIDGE (`eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean (Module 106, Part 4)" }

def node_canonical_physical_alignment_two_node_feedback_witness : NodeMeta :=
  { decl := ``canonical_physical_alignment_two_node_feedback_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod105.{canonical_physical_alignment_multiregime_cliff_witness}, Part4",
      "MODEL: constructive non-vacuous physical-alignment witness instantiating Part 4 on Module 79's canonical unquenched 5D living slab (cW = 199/260) at (K_W/2, K_W, 3K_W/2, 7K_W/4) paired with P.KhBulkU1Unq",
      "SCOPE: certifies strictly inside the Lean 4 kernel that ALL four wall operating alignments AND the actual living bulk alignment cB lie strictly inside (0, 1) AND satisfy the full 3-step strict collective-feedback cliff ordering 1 < Gamma(7K_W/4) < Gamma(3K_W/2) < Gamma(K_W) < Gamma(K_W/2) = 3/2 together with Q_W/C_0 = Gamma_w, X_B > 0, and X_syn = 0. HARD BOUNDARY (eft_interface_bridged): constructive conditional-feedback witness on Module 79's canonical Abelian U(1) unquenched living slab; non-Abelian 5D SU(4) 2x2 factorial Monte Carlo and quotient/orbifold topology courts remain empirical obligations in EXP-LP-106A/B"
    ],
    title := "PART 5 (MOD 106) — KERNEL-CERTIFIED PHYSICAL-ALIGNMENT 2-NODE FEEDBACK WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw.lean (Module 106, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingMultiSliceCurvatureDecompositionAndBoundaryParityLaw
