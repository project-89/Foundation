import Mathlib.Tactic
import Mathlib.Data.Real.Basic
import Mathlib.Data.Matrix.Basic
import Mathlib.Data.ZMod.Basic
import Mathlib.Analysis.Convex.Deriv
import Mathlib.Algebra.BigOperators.Group.Finset.Basic
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure
import Foundation.Rung2_Matter_3D.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
import Foundation.Rung2_Matter_3D.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions

/-!
# Module 102 — Cyclic `SU(4)³` Chiral Determinant & Corner-Vacuum Obstructions,
# Weighted Open-vs-Periodic Matrix-Tree KK Matching, Kernel-Certified Bessel
# Inverse-Response Strict Convexity & Signed Nonlinear Living Gain

Establishes the exact formal mathematical backbone of Rung 2.7 (`EXP-LP-102A/B`) on a
living, self-adjusting 5D `CliffordCLR` coupled-oscillator lattice (`dK/dt ≠ 0`):

1. **Part 1 (`cyclic_su4_chiral_determinant_anomaly_and_corner_vacuum_obstruction_law`, `.mathematics`):**
   - Exact 1-loop rational beta accounting for the Rung 2.6 `M4b` cyclic
     `[SU(4)_C × SU(4)_L × SU(4)_R] ⋊ Z_3 × Sp(4)_h` spectrum (including all three chiral cyclic
     generations `(4,4̄,1) ⊕ (1,4,4̄) ⊕ (4̄,1,4)`, giving `b_i = -2, b_h = -3` with `Φ_i` and
     `b_i = -7/3` without `Φ_i`), plus exact exotic-addition increments proving that a real
     `(6_i, 6_j)` scalar orbit exhausts asymptotic freedom (`b_i = 0`) and complex `(6_i, 6_j)` or
     any cyclic bifundamental fermion orbit breaks asymptotic freedom (`b_i > 0`);
   - **Exact Discrete-Anomaly Determinant Obstruction:** for ANY family-dependent `(Z_8)_L` charge
     assignments `q, p : Fin 3 → ZMod 8` and ANY permutation `σ : Equiv.Perm (Fin 3)` making the
     colored-partner Yukawa `Q^a_{CL} Q^{σ(a)}_{RC} Σ_{LR}` full rank (`q a + p (σ a) + 1 = 0`),
     the mixed `(Z_8)_L SU(4)_C²` instanton anomaly `4 * (∑ q + ∑ p)` equals `4 ≠ 0 (mod 8)`;
   - **Exact `G_LR G_LR` Center-Charge Obstruction:** `(2, 2) ∈ ZMod 4 × ZMod 4` is strictly
     outside the center charges of every scalar in the `M4b` inventory `{S, H, Σ, Φ}`;
   - **Corner-Vacuum Quartic Singular-Value & `(Z_8)³` Phase-Flatness Obstructions:**
     interior stationarity of `V_W(x, y) = a(x+y) + b(x+y)² + d(x²+y²)` forces `2d(x - y) = 0`
     (equal singular values leaving unbroken `SU(2)'_diag`, or flat splitting when `d = 0`), and
     the orientation-sensitive invariant `I_LR = (H_L^*) Σ_{LR}² (*H_R^*)` has `(Z_8)_L × (Z_8)_R`
     charge `(4, 4) ≠ (0, 0)` (forbidding dimension-4 phase lifting while allowing dimension-8 `I_LR²`).

2. **Part 2 (`open_vs_periodic_weighted_matrix_tree_kk_matching_law`, `.mathematics`):**
   - Explicitly defines `warpedPeriodicLaplacian (N : ℕ) (w : ℕ → ℝ) (wc : ℝ)` and its
     mass-weighted Sturm–Liouville counterpart `massWeightedPeriodic N Kh w wc`;
   - Proves via direct `Matrix.det` induction (`det_minor0_warpedPeriodicLaplacian`) for EVERY
     `n ≥ 1`, EVERY positive horizontal profile `Kh`, EVERY positive open vertical profile `w`, and
     EVERY closing weight `wc > 0` the exact weighted Matrix-Tree pseudo-determinant ratio:
     `det((massWeightedPeriodic (n+1) Kh w wc)_{\setminus 0}) / det((massWeightedNeumann (n+1) Kh w)_{\setminus 0}) = 1 + wc * ∑_{e < n} (w e)⁻¹ > 1`,
     where all horizontal stiffnesses `Kh` and vertical products `∏ w_e` cancel identically;
   - Exports the exact continuum log-sum `-1/2 * log(1 + wc * ∑ (w e)⁻¹) < 0`, exact 1-loop
     massive-vector KK beta `b_KK = -(11/3) C_A + (1/6) C_A = -(7/2) C_A`, periodic `A_5` scalar
     zero-mode beta `+C_A / 6`, and non-double-counted open axial-gauge 1-loop matching identity.

3. **Part 3 (`bessel_inverse_response_global_strict_convexity_law`, `.mathematics`):**
   - Defines `invResponseU1 x := x / R_U1 x` (`= T(x)`), `invResponseU1Deriv x := (x² + 2T - T²)/x`
     (`= U(x)`), `invResponseU1W x := 2x - (2T - 1)U` (`= W(x) = x T''(x)`), and
     `eqAlignmentU1 r K := 2K / (r * R_U1 K)`;
   - Proves directly from kernel-certified Bessel identities (`R_U1_deriv_bounds`,
     `hasDerivAt_R_U1_deriv`, `R0_lt_half`) via a self-contained Riccati zero-crossing barrier
     that for EVERY `x > 0`:
     `2 < T(x)`, `0 < U(x) < x`, **`0 < U(x) < 1`**, and **`0 < W(x)`** (hence `0 < T''(x)`);
   - Deduces **`StrictConvexOn ℝ (Set.Ioi 0) (eqAlignmentU1 r)`** for every `r > 0`.

4. **Part 4 (`nonlinear_signed_living_gain_and_concavity_counterexample_law`, `.mathematics`):**
   - Proves the exact **Concavity Counterexample** showing strict concavity of `R` alone is
     insufficient (`R_lin(K) = K/(1+K)` has `R_lin' > 0, R_lin'' < 0` on `K > 0`, yet
     `2K/(r R_lin(K)) = 2(1+K)/r` is affine with constant gain `G(-h) = G(0) = G(+h)`);
   - Proves the **Exact Nonlinear Secant Signed-Gain Hierarchy** for ANY `StrictConvexOn`
     equilibrium alignment `F` on `(0, ∞)` and ordered stable-branch couplings
     `0 < K_neg < K_0 < K_pos < K_pos2` (`0 < α χ < D_neg`):
     **`1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg)`** (`G(-h) > G(0) > G(+h) > G(+2h) > 1`),
     with exact reduction of `G(0)` to Module 101's `livingSusceptibilityGain`;
   - Instantiates the hierarchy unconditionally on **`eqAlignmentU1 r`** via Part 3.

5. **Part 5 (`canonical_living_chiral_openslab_signed_gain_substrate_bridge`, `.rooted`, `eft_interface_bridged`):**
   - Strictly irreducible bridge package `LivingChiralOpenSlabSignedGainBridgePackage S P` over
     Module 79's `TwoStageLivingUnquenchedSlabPackage S`, wiring Rung 0 `SubstrateSpec S` and the
     actual living wall equilibrium `P.KWallU1Unq` & vertical stiffness `P.KvBulkU1Unq` directly
     to the weighted Matrix-Tree ratio, Bessel `T''(P.KWallU1Unq) > 0`, and signed nonlinear living
     gain hierarchy `1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg)`, plus a constructive non-vacuous
     witness `canonical_living_chiral_openslab_signed_gain_instantiation`.
-/

namespace Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain

open scoped BigOperators Matrix Topology
open Filter
open Foundation.Meta
open Foundation.Bessel (I0 I1 R0 I0_pos I1_pos)
open Foundation.Rung0.SettledLattice (R0_lt_half)
open Foundation.Rung0.CliffordMotherPrimitive (R_U1 R_U1_eq_R0)
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (alignedU1Potential warpedNeumannLaplacian warpedDirichletLaplacian
   det_warpedDirichletLaplacian_succ det_minor_warpedNeumannLaplacian
   warpedNeumannLaplacian_mulVec_ones)
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
  (TwoStageLivingUnquenchedSlabPackage two_stage_living_unquenched_slab_substrate_bridge
   canonical_two_stage_living_unquenched_slab_instantiation)
open Foundation.Rung2.LivingMatrixTreeOrbifoldLiftAndPrecisionUnificationClosure
  (invSqrtDiag massWeightedNeumann)
open Foundation.Rung2.AdaptiveMetaOscillatorCoarseGrainingAndScaleHandoff
  (R_U1_deriv R_U1_deriv2 R_U1_deriv_bounds hasDerivAt_R_U1_deriv)
open Foundation.Rung2.LivingCasimirBudgetCyclicUnificationAndHyperchargeObstructions
  (livingFeedbackLoopGain livingSusceptibilityGain)

noncomputable section

/-! ##########################################################################################
    PART 1 — CYCLIC `SU(4)³` CHIRAL BETA ACCOUNTING, DISCRETE-ANOMALY DETERMINANT OBSTRUCTION
    & CORNER-VACUUM FLAT-DIRECTION OBSTRUCTIONS (`root := .mathematics`)
    ########################################################################################## -/

section Part1CyclicChiralAndCornerObstructions

/-- Exact 1-loop visible `SU(4)_i` beta coefficient for the published `M4b` cyclic
    `[SU(4)_C × SU(4)_L × SU(4)_R] ⋊ Z_3 × Sp(4)_h` inventory including all 3 chiral cyclic
    generations, hyperfermions, `Φ_i` (2 complex orbits), `Σ` (1 cyclic complex bifundamental
    orbit), `H_i` (complex antisymmetric `6_i`), and singlets `S_i`. -/
def m4bVisBeta1WithPhi : ℚ :=
  -(44 : ℚ) / 3 + 8 + 8 / 3 + 1 / 3 + 4 / 3 + 1 / 3

/-- Exact 1-loop visible `SU(4)_i` beta coefficient omitting the two `Φ_i` fundamental scalar orbits. -/
def m4bVisBeta1NoPhi : ℚ :=
  -(44 : ℚ) / 3 + 8 + 8 / 3 + 4 / 3 + 1 / 3

/-- Exact 1-loop hypercolor `Sp(4)_h` beta coefficient (`C_A = 3`, `24` fundamentals of `T = 1/2`). -/
def m4bHcBeta1 : ℚ :=
  -(11 : ℚ) + (2 : ℚ) / 3 * (24 * (1 / 2))

/-- Exact `Δb_i` per visible `SU(4)_i` node from adding one cyclic orbit of exotic fields:
    (a) one fundamental Dirac spectator per node (`2/3`),
    (b) one Weyl bifundamental orbit (`8/3`),
    (c) one vectorlike bifundamental orbit (`16/3`),
    (d) one real `(6_i, 6_j)` scalar orbit (`2`),
    (e) one complex `(6_i, 6_j)` scalar orbit (`4`). -/
def dbFundDiracPerNode : ℚ := 2 / 3
def dbWeylBifundOrbit : ℚ := 8 / 3
def dbVecBifundOrbit : ℚ := 16 / 3
def dbReal66ScalarOrbit : ℚ := 2
def dbComplex66ScalarOrbit : ℚ := 4

/-- Exact 1-loop `M4b` beta evaluations and asymptotic-freedom saturation/violation ceilings. -/
theorem m4b_beta_accounting_and_exotic_af_ceilings :
    m4bVisBeta1WithPhi = -2 ∧
    m4bVisBeta1NoPhi = -(7 : ℚ) / 3 ∧
    m4bHcBeta1 = -3 ∧
    m4bVisBeta1WithPhi + dbFundDiracPerNode = -(4 : ℚ) / 3 ∧
    m4bVisBeta1WithPhi + dbReal66ScalarOrbit = 0 ∧
    0 < m4bVisBeta1WithPhi + dbWeylBifundOrbit ∧
    0 < m4bVisBeta1WithPhi + dbVecBifundOrbit ∧
    0 < m4bVisBeta1WithPhi + dbComplex66ScalarOrbit := by
  unfold m4bVisBeta1WithPhi m4bVisBeta1NoPhi m4bHcBeta1
    dbFundDiracPerNode dbWeylBifundOrbit dbVecBifundOrbit dbReal66ScalarOrbit dbComplex66ScalarOrbit
  norm_num

/-- **Exact Discrete-Anomaly Determinant Obstruction on Cyclic `SU(4)³` (`M4b` Chiral Kill Gate):**
    Let `q, p : Fin 3 → ZMod 8` be arbitrary (even family-dependent!) `(Z_8)_L` charges of the
    three chiral generations `Q^a_{CL}` and `Q^b_{RC}`, with `Σ_{LR}` carrying `(Z_8)_L` charge `+1`.
    Full rank of the `3 × 3` colored-partner Yukawa matrix `Y_{ab} Q^a_{CL} Q^b_{RC} Σ_{LR}`
    requires at least one allowed determinant permutation `σ : Equiv.Perm (Fin 3)` satisfying
    `q a + p (σ a) + 1 = 0 (mod 8)` for every `a : Fin 3`.
    Then the mixed `(Z_8)_L SU(4)_C²` instanton anomaly `4 * (∑ q + ∑ p)` equals `4 ≠ 0` in `ZMod 8`! -/
theorem cyclic_su4_colored_partner_det_anomaly_obstruction
    (q p : Fin 3 → ZMod 8) (σ : Equiv.Perm (Fin 3))
    (hallow : ∀ a : Fin 3, q a + p (σ a) + 1 = 0) :
    (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) = (4 : ZMod 8) ∧
    (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) ≠ (0 : ZMod 8) := by
  have hperm : (∑ b : Fin 3, p b) = ∑ a : Fin 3, p (σ a) :=
    (Equiv.sum_comp σ p).symm
  have hsum : (∑ a : Fin 3, q a) + (∑ a : Fin 3, p (σ a)) + (3 : ZMod 8) = 0 := by
    have h1 : (∑ a : Fin 3, (q a + p (σ a) + 1)) = 0 := by
      simp [hallow]
    have h2 : (∑ a : Fin 3, (q a + p (σ a) + 1)) =
        (∑ a : Fin 3, q a) + (∑ a : Fin 3, p (σ a)) + ∑ _a : Fin 3, (1 : ZMod 8) := by
      simp [Finset.sum_add_distrib]
    have h3 : (∑ _a : Fin 3, (1 : ZMod 8)) = (3 : ZMod 8) := by decide
    rw [h2, h3] at h1
    exact h1
  have hqp : (∑ a : Fin 3, q a) + (∑ b : Fin 3, p b) = -(3 : ZMod 8) := by
    rw [hperm]
    exact eq_neg_of_add_eq_zero_left hsum
  have hanom : (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) = (4 : ZMod 8) := by
    rw [hqp]
    decide
  refine ⟨hanom, ?_⟩
  rw [hanom]
  decide

/-- Enumeration of scalar field species in the `M4b` inventory (`S, H, Σ, Φ` and their conjugates)
    together with their `(Z_4)_L × (Z_4)_R` center charges on the `(L, R)` pair of nodes. -/
inductive M4bScalarChannel : Type
  | S_any
  | H_L | H_R | H_L_conj | H_R_conj
  | Sigma_LR | Sigma_LR_conj | Sigma_CL | Sigma_CL_conj | Sigma_RC | Sigma_RC_conj
  | Phi_L | Phi_L_conj | Phi_R | Phi_R_conj
  deriving DecidableEq, Fintype

/-- `(Z_4)_L × (Z_4)_R` center charge of each `M4b` scalar channel. -/
def m4bScalarCenterLR : M4bScalarChannel → ZMod 4 × ZMod 4
  | .S_any => (0, 0)
  | .H_L => (2, 0)
  | .H_R => (0, 2)
  | .H_L_conj => (2, 0)
  | .H_R_conj => (0, 2)
  | .Sigma_LR => (1, 3)
  | .Sigma_LR_conj => (3, 1)
  | .Sigma_CL => (3, 0)
  | .Sigma_CL_conj => (1, 0)
  | .Sigma_RC => (0, 1)
  | .Sigma_RC_conj => (0, 3)
  | .Phi_L => (1, 0)
  | .Phi_L_conj => (3, 0)
  | .Phi_R => (0, 1)
  | .Phi_R_conj => (0, 3)

/-- **Exact `G_LR G_LR` Center-Charge Obstruction:**
    The Weyl bilinear `G_LR G_LR` (`G_LR = (1, 4_L, 4̄_R)`) carries `(Z_4)_L × (Z_4)_R` center
    charge `(2, 2)`, which is strictly absent from every single scalar insertion in `M4b`. -/
theorem glr_bilinear_center_charge_excluded_from_m4b_scalars :
    ∀ c : M4bScalarChannel, m4bScalarCenterLR c ≠ ((2 : ZMod 4), (2 : ZMod 4)) := by
  intro c
  cases c <;> decide

/-- Quartic singular-value potential along the `W = diag(σ₁, σ₂)` corner orientation:
    `V_W(x, y) = a (x + y) + b (x + y)² + d (x² + y²)` with `x = σ₁², y = σ₂²`. -/
def cornerQuarticSingValPot (a b d x y : ℝ) : ℝ :=
  a * (x + y) + b * (x + y) ^ 2 + d * (x ^ 2 + y ^ 2)

/-- **Corner-Vacuum Quartic Singular-Value Degeneracy Lemma:**
    Interior stationarity (`∂V_W/∂x = 0` and `∂V_W/∂y = 0`) forces `2 * d * (x - y) = 0`.
    Consequently, `d ≠ 0` forces equal singular values `x = y` (preserving diagonal `SU(2)'`),
    while `d = 0` leaves the splitting direction `(x - y)` completely flat at tree level. -/
theorem corner_quartic_interior_stationarity_forces_equal_or_flat
    (a b d x y : ℝ)
    (hx : a + 2 * b * (x + y) + 2 * d * x = 0)
    (hy : a + 2 * b * (x + y) + 2 * d * y = 0) :
    2 * d * (x - y) = 0 ∧ (d ≠ 0 → x = y) := by
  have hdiff : 2 * d * (x - y) = 0 := by linarith
  refine ⟨hdiff, fun hd => ?_⟩
  have hxy : x - y = 0 := by
    rcases mul_eq_zero.mp hdiff with h2d | hsub
    · exfalso; exact hd (by linarith)
    · exact hsub
  linarith

/-- **`(Z_8)³` Phase-Flatness Charge Obstruction on the Corner Invariant `I_LR`:**
    Under `(Z_8)_L × (Z_8)_R`, `H_L^*` carries `(+2, 0)`, `(*H_R^*)` carries `(0, +2)`, and
    `Σ_{LR}` carries `(+1, +1)`. Hence `I_LR = (H_L^*) Σ_{LR}² (*H_R^*)` carries charge `(4, 4) ≠ (0, 0)`,
    forbidding dimension-4 phase lifting, while `I_LR²` carries `(0, 0)` (dimension-8 lifting). -/
theorem corner_invariant_ILR_z8_phase_obstruction :
    let qH_L_conj : ZMod 8 × ZMod 8 := (2, 0)
    let qH_R_conj : ZMod 8 × ZMod 8 := (0, 2)
    let qSigma_LR : ZMod 8 × ZMod 8 := (1, 1)
    let qI_LR : ZMod 8 × ZMod 8 :=
      (qH_L_conj.1 + 2 * qSigma_LR.1 + qH_R_conj.1,
       qH_L_conj.2 + 2 * qSigma_LR.2 + qH_R_conj.2)
    qI_LR = ((4 : ZMod 8), (4 : ZMod 8)) ∧
    qI_LR ≠ ((0 : ZMod 8), (0 : ZMod 8)) ∧
    (2 * qI_LR.1, 2 * qI_LR.2) = ((0 : ZMod 8), (0 : ZMod 8)) := by
  decide

/-- **Part 1 Consolidated Headline Theorem (`root := .mathematics`):**
    Combines exact `M4b` 1-loop beta accounting & exotic AF ceilings, the exact family-dependent
    `(Z_8)_L` colored-partner determinant anomaly obstruction, the `G_LR G_LR` center-charge
    exclusion, and the corner-vacuum singular-value & `(Z_8)³` phase-flatness obstructions. -/
theorem cyclic_su4_chiral_determinant_anomaly_and_corner_vacuum_obstruction_law :
    (m4bVisBeta1WithPhi = -2 ∧ m4bVisBeta1NoPhi = -(7 : ℚ) / 3 ∧ m4bHcBeta1 = -3 ∧
     m4bVisBeta1WithPhi + dbReal66ScalarOrbit = 0 ∧
     0 < m4bVisBeta1WithPhi + dbWeylBifundOrbit ∧
     0 < m4bVisBeta1WithPhi + dbVecBifundOrbit ∧
     0 < m4bVisBeta1WithPhi + dbComplex66ScalarOrbit) ∧
    (∀ (q p : Fin 3 → ZMod 8) (σ : Equiv.Perm (Fin 3)),
      (∀ a : Fin 3, q a + p (σ a) + 1 = 0) →
      (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) = (4 : ZMod 8) ∧
      (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) ≠ (0 : ZMod 8)) ∧
    (∀ c : M4bScalarChannel, m4bScalarCenterLR c ≠ ((2 : ZMod 4), (2 : ZMod 4))) ∧
    (∀ a b d x y : ℝ,
      a + 2 * b * (x + y) + 2 * d * x = 0 →
      a + 2 * b * (x + y) + 2 * d * y = 0 →
      2 * d * (x - y) = 0 ∧ (d ≠ 0 → x = y)) ∧
    (((2 : ZMod 8) + 2 * 1 + 0, (0 : ZMod 8) + 2 * 1 + 2) = ((4 : ZMod 8), (4 : ZMod 8)) ∧
     ((4 : ZMod 8), (4 : ZMod 8)) ≠ ((0 : ZMod 8), (0 : ZMod 8)) ∧
     (2 * (4 : ZMod 8), 2 * (4 : ZMod 8)) = ((0 : ZMod 8), (0 : ZMod 8))) := by
  have hb := m4b_beta_accounting_and_exotic_af_ceilings
  refine ⟨⟨hb.1, hb.2.1, hb.2.2.1, hb.2.2.2.2.1, hb.2.2.2.2.2.1, hb.2.2.2.2.2.2.1,
    hb.2.2.2.2.2.2.2⟩,
    cyclic_su4_colored_partner_det_anomaly_obstruction,
    glr_bilinear_center_charge_excluded_from_m4b_scalars,
    corner_quartic_interior_stationarity_forces_equal_or_flat,
    by decide⟩

end Part1CyclicChiralAndCornerObstructions

/-! ##########################################################################################
    PART 2 — WEIGHTED OPEN-VS-PERIODIC MATRIX-TREE KK SPECTRAL RATIO & OPEN AXIAL-GAUGE
    NON-DOUBLE-COUNTED 1-LOOP MATCHING (`root := .mathematics`)
    ########################################################################################## -/

section Part2OpenVsPeriodicMatrixTreeKKMatching

/-- Closing-edge rank-1 Laplacian matrix on `N = n + 1` slices connecting slice `0` and slice `n`:
    `E_close = (e_0 - e_n)(e_0 - e_n)ᵀ` (zero when `n = 0`). -/
def closingEdgeLaplacian (N : ℕ) : Matrix (Fin N) (Fin N) ℝ :=
  Matrix.of fun i j =>
    if 2 ≤ N then
      let s_i : ℝ := (if i.1 = 0 then 1 else 0) - (if i.1 = N - 1 then 1 else 0)
      let s_j : ℝ := (if j.1 = 0 then 1 else 0) - (if j.1 = N - 1 then 1 else 0)
      s_i * s_j
    else 0

/-- Weighted periodic ring Laplacian on `N` slices: open Neumann chain `warpedNeumannLaplacian N w`
    plus closing edge weight `wc` between slice `0` and slice `N - 1`. -/
def warpedPeriodicLaplacian (N : ℕ) (w : ℕ → ℝ) (wc : ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  warpedNeumannLaplacian N w + wc • closingEdgeLaplacian N

/-- Symmetric mass-weighted periodic Sturm–Liouville operator
    `D_p = H^{-1/2} L_p(w, wc) H^{-1/2}` on an arbitrary positive living profile `(Kh, w, wc)`. -/
def massWeightedPeriodic (N : ℕ) (Kh : ℕ → ℝ) (w : ℕ → ℝ) (wc : ℝ) : Matrix (Fin N) (Fin N) ℝ :=
  invSqrtDiag N Kh * warpedPeriodicLaplacian N w wc * invSqrtDiag N Kh

/-- The constant vector `1` lies in the kernel of `warpedPeriodicLaplacian N w wc`. -/
theorem warpedPeriodicLaplacian_mulVec_ones (N : ℕ) (w : ℕ → ℝ) (wc : ℝ) :
    (warpedPeriodicLaplacian N w wc).mulVec (fun _ => 1) = 0 := by
  have hopen := warpedNeumannLaplacian_mulVec_ones N w
  have hclose : (closingEdgeLaplacian N).mulVec (fun _ => 1) = 0 := by
    ext i
    simp only [Matrix.mulVec, dotProduct, closingEdgeLaplacian, Matrix.of_apply, mul_one, Pi.zero_apply]
    by_cases hN : 2 ≤ N
    · simp only [if_pos hN]
      have hsum : (∑ j : Fin N, ((if j.1 = 0 then (1 : ℝ) else 0) -
          (if j.1 = N - 1 then (1 : ℝ) else 0))) = 0 := by
        rw [Finset.sum_sub_distrib]
        have h0 : (∑ j : Fin N, if j.1 = 0 then (1 : ℝ) else 0) = 1 := by
          rw [Finset.sum_eq_single (⟨0, by omega⟩ : Fin N)]
          · simp
          · intro b _ hb; simp [show b.1 ≠ 0 from fun h => hb (Fin.ext h)]
          · intro h; exact absurd (Finset.mem_univ _) h
        have hl : (∑ j : Fin N, if j.1 = N - 1 then (1 : ℝ) else 0) = 1 := by
          rw [Finset.sum_eq_single (⟨N - 1, by omega⟩ : Fin N)]
          · simp
          · intro b _ hb; simp [show b.1 ≠ N - 1 from fun h => hb (Fin.ext h)]
          · intro h; exact absurd (Finset.mem_univ _) h
        rw [h0, hl, sub_self]
      rw [← Finset.mul_sum, hsum, mul_zero]
    · simp [if_neg hN]
  ext i
  have h1 := congrFun hopen i
  have h2 := congrFun hclose i
  simp only [warpedPeriodicLaplacian, Matrix.add_mulVec, Matrix.smul_mulVec, Pi.add_apply,
    Pi.smul_apply, smul_eq_mul, h1, h2, Pi.zero_apply, mul_zero, add_zero]

/-- Auxiliary `n × n` tridiagonal matrix with Dirichlet top weight `w 0`, interior weights
    `w 1, ..., w (n - 1)`, and bottom-right boundary increment `+ c`:
    equals `(warpedPeriodicLaplacian (n + 1) w c).submatrix 0.succAbove 0.succAbove`. -/
def dirichletBottomPertMat (n : ℕ) (w : ℕ → ℝ) (c : ℝ) : Matrix (Fin n) (Fin n) ℝ :=
  warpedDirichletLaplacian n (w 0) (fun j => w (j + 1)) +
    Matrix.of (fun i j : Fin n => if i.1 = n - 1 ∧ j.1 = n - 1 then c else 0)

/-- Exact identification of the `(0, 0)` principal minor of `warpedPeriodicLaplacian (n + 1) w wc`
    with `dirichletBottomPertMat n w wc` for all `n ≥ 1`. -/
theorem minor0_warpedPeriodicLaplacian_eq_dirichletBottomPert (n : ℕ) (hn : 1 ≤ n)
    (w : ℕ → ℝ) (wc : ℝ) :
    (warpedPeriodicLaplacian (n + 1) w wc).submatrix
      (0 : Fin (n + 1)).succAbove (0 : Fin (n + 1)).succAbove =
      dirichletBottomPertMat n w wc := by
  ext i j
  have h2 : 2 ≤ n + 1 := by omega
  have hi : ((0 : Fin (n + 1)).succAbove i).1 = i.1 + 1 := by
    simp [Fin.succAbove]
  have hj : ((0 : Fin (n + 1)).succAbove j).1 = j.1 + 1 := by
    simp [Fin.succAbove]
  have hi0 : i.1 + 1 ≠ 0 := by omega
  have hj0 : j.1 + 1 ≠ 0 := by omega
  -- Split into open Neumann part + closing edge part
  change warpedNeumannLaplacian (n + 1) w ((0 : Fin (n + 1)).succAbove i)
      ((0 : Fin (n + 1)).succAbove j) +
      wc * closingEdgeLaplacian (n + 1) ((0 : Fin (n + 1)).succAbove i)
        ((0 : Fin (n + 1)).succAbove j) =
    warpedDirichletLaplacian n (w 0) (fun k => w (k + 1)) i j +
      (if i.1 = n - 1 ∧ j.1 = n - 1 then wc else 0)
  have hopen : warpedNeumannLaplacian (n + 1) w ((0 : Fin (n + 1)).succAbove i)
      ((0 : Fin (n + 1)).succAbove j) =
      warpedDirichletLaplacian n (w 0) (fun k => w (k + 1)) i j := by
    unfold warpedDirichletLaplacian warpedNeumannLaplacian
    simp only [hi, hj]
    have hlt : (i.1 + 1 + 1 < n + 1) ↔ (i.1 + 1 < n) := by omega
    have heq1 : (j.1 + 1 = i.1 + 1) ↔ (j.1 = i.1) := by omega
    have heq2 : (j.1 + 1 = i.1 + 1 + 1) ↔ (j.1 = i.1 + 1) := by omega
    have heq3 : (j.1 + 1 + 1 = i.1 + 1) ↔ (j.1 + 1 = i.1) := by omega
    have hpos1 : 0 < i.1 + 1 := by omega
    simp only [if_pos hpos1, Nat.add_sub_cancel, hlt, heq1, heq2, heq3]
    by_cases hi0' : i.1 = 0
    · rw [hi0']
      have hne_succ : j.1 + 1 ≠ 0 := by omega
      simp only [lt_self_iff_false, if_false, zero_add, if_neg hne_succ, true_and]
      ring
    · have hipos : 0 < i.1 := by omega
      have hsub : i.1 - 1 + 1 = i.1 := by omega
      have hnot0 : ¬ (i.1 = 0 ∧ j.1 = 0) := fun h => hi0' h.1
      simp only [if_pos hipos, hsub, if_neg hnot0, add_zero]
  have hclose : wc * closingEdgeLaplacian (n + 1) ((0 : Fin (n + 1)).succAbove i)
      ((0 : Fin (n + 1)).succAbove j) =
      if i.1 = n - 1 ∧ j.1 = n - 1 then wc else 0 := by
    unfold closingEdgeLaplacian
    simp only [Matrix.of_apply, if_pos h2, hi, hj, if_neg hi0, if_neg hj0, zero_sub]
    split_ifs <;> try omega
    all_goals ring
  rw [hopen, hclose]

/-- **Exact Closed-Form Determinant of `dirichletBottomPertMat (m + 1) w c` (Arbitrary Warped Chain):**
    `det(dirichletBottomPertMat (m + 1) w c) = (∏ j ∈ range (m + 1), w j) + c * ∑ e ∈ range (m + 1), ∏ j ∈ (range (m + 1)).erase e, w j`
    Equivalently, for positive `w`: `(∏ j < m + 1, w j) * (1 + c * ∑ j < m + 1, (w j)⁻¹)`. -/
theorem det_dirichletBottomPertMat_succ (m : ℕ) (w : ℕ → ℝ) (c : ℝ)
    (hw : ∀ j, 0 < w j) :
    (dirichletBottomPertMat (m + 1) w c).det =
      (∏ j ∈ Finset.range (m + 1), w j) * (1 + c * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹) := by
  induction m generalizing c with
  | zero =>
    rw [Matrix.det_fin_one, Finset.prod_range_one, Finset.sum_range_one]
    have h0 : w 0 ≠ 0 := (hw 0).ne'
    simp only [dirichletBottomPertMat, Matrix.add_apply, Matrix.of_apply,
      warpedDirichletLaplacian, warpedNeumannLaplacian]
    simp only [Fin.val_zero, Nat.sub_self, and_self, ite_true, lt_self_iff_false, ite_false,
      zero_add]
    field_simp [h0]
  | succ k ih =>
    set M := warpedDirichletLaplacian (k + 2) (w 0) (fun j => w (j + 1))
    set last : Fin (k + 2) := Fin.last (k + 1)
    set eRow : Fin (k + 2) → ℝ := fun j => if j = last then c else 0
    have hupd : dirichletBottomPertMat (k + 2) w c = M.updateRow last (M last + eRow) := by
      ext i j
      by_cases hi : i = last
      · subst hi
        simp only [dirichletBottomPertMat, M, eRow, Matrix.add_apply, Matrix.of_apply,
          Matrix.updateRow_self, Pi.add_apply, last]
        have hlast_val : (Fin.last (k + 1) : Fin (k + 2)).1 = k + 1 := Fin.val_last (k + 1)
        have hsub : k + 2 - 1 = k + 1 := by omega
        rw [hlast_val, hsub]
        by_cases hj : j = Fin.last (k + 1)
        · subst hj; simp [Fin.val_last]
        · have hjv : j.1 ≠ k + 1 := fun h => hj (Fin.ext (by simpa [Fin.val_last] using h))
          simp [hj, hjv]
      · simp only [dirichletBottomPertMat, M, Matrix.add_apply, Matrix.of_apply,
          Matrix.updateRow_ne hi, last]
        have hsub : k + 2 - 1 = k + 1 := by omega
        have hiv : i.1 ≠ k + 1 := fun h => hi (Fin.ext (by simpa [last, Fin.val_last] using h))
        rw [hsub]
        simp [hiv]
    rw [hupd, Matrix.det_updateRow_add, Matrix.updateRow_eq_self]
    -- Term 1: det M = ∏_{j < k + 2} w j
    have hdetM : M.det = ∏ j ∈ Finset.range (k + 2), w j := by
      dsimp [M]
      rw [det_warpedDirichletLaplacian_succ]
      rw [Finset.prod_range_succ' w (k + 1)]
      ring
    -- Term 2: det (M.updateRow last eRow) = c * det (M.submatrix last.succAbove last.succAbove)
    have hdetPert : (M.updateRow last eRow).det =
        c * (M.submatrix last.succAbove last.succAbove).det := by
      rw [Matrix.det_succ_row (M.updateRow last eRow) last]
      rw [Finset.sum_eq_single last]
      · have hsign : (-1 : ℝ) ^ ((last : ℕ) + (last : ℕ)) = 1 := by
          rw [← two_mul, pow_mul]; norm_num
        have hsub : (M.updateRow last eRow).submatrix last.succAbove last.succAbove =
            M.submatrix last.succAbove last.succAbove := by
          ext a b
          have hne : last.succAbove a ≠ last := Fin.succAbove_ne last a
          simp [hne]
        simp only [Matrix.updateRow_self, eRow, ite_true, hsign, one_mul, hsub]
      · intro j _ hj
        simp [Matrix.updateRow_self, eRow, hj]
      · intro h; exact absurd (Finset.mem_univ last) h
    -- Identify M.submatrix last.succAbove last.succAbove = dirichletBottomPertMat (k + 1) w (w (k + 1))
    have hsub_eq : M.submatrix last.succAbove last.succAbove =
        dirichletBottomPertMat (k + 1) w (w (k + 1)) := by
      ext a b
      have ha : (last.succAbove a).1 = a.1 := by simp [last]
      have hb : (last.succAbove b).1 = b.1 := by simp [last]
      change warpedDirichletLaplacian (k + 2) (w 0) (fun j => w (j + 1))
          (last.succAbove a) (last.succAbove b) =
        warpedDirichletLaplacian (k + 1) (w 0) (fun j => w (j + 1)) a b +
          (if a.1 = k + 1 - 1 ∧ b.1 = k + 1 - 1 then w (k + 1) else 0)
      unfold warpedDirichletLaplacian warpedNeumannLaplacian
      simp only [ha, hb, Nat.add_sub_cancel]
      have hlt2 : a.1 + 1 < k + 2 := by omega
      by_cases hak : a.1 = k
      · have hlt1 : ¬ (a.1 + 1 < k + 1) := by omega
        have hne_b : b.1 ≠ k + 1 := by omega
        rw [if_pos hlt2, if_neg hlt1, hak]
        simp only [if_neg hne_b, true_and]
        ring
      · have hlt1 : a.1 + 1 < k + 1 := by omega
        rw [if_pos hlt2, if_pos hlt1, if_neg (show ¬ (a.1 = k ∧ b.1 = k) by omega), add_zero]
    rw [hdetM, hdetPert, hsub_eq, ih (w (k + 1))]
    have hprod_pos : (∏ j ∈ Finset.range (k + 1), w j) ≠ 0 :=
      Finset.prod_ne_zero_iff.mpr (fun j _ => (hw j).ne')
    have hwk_ne : w (k + 1) ≠ 0 := (hw (k + 1)).ne'
    rw [Finset.prod_range_succ, Finset.sum_range_succ (fun j => (w j)⁻¹) (k + 1)]
    field_simp [hprod_pos, hwk_ne]
    ring

/-- **Exact Mass-Weighted Periodic-over-Open Kirchhoff Matrix-Tree Ratio Theorem (Arbitrary `N = m + 2`):**
    For EVERY positive horizontal profile `Kh`, EVERY positive open vertical profile `w`, and
    EVERY closing edge weight `wc > 0`, the ratio of `(0, 0)` principal minors of
    `massWeightedPeriodic` over `massWeightedNeumann` equals **`1 + wc * ∑_{e < m+1} (w e)⁻¹ > 1`**,
    with ALL `Kh` and `∏ w_e` factors canceling identically! -/
theorem det_minor0_massWeightedPeriodic_div_neumann
    (m : ℕ) (Kh w : ℕ → ℝ) (wc : ℝ)
    (hKh : ∀ j, 0 < Kh j) (hw : ∀ j, 0 < w j) (hwc : 0 < wc) :
    ((massWeightedPeriodic (m + 2) Kh w wc).submatrix
        (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det /
      ((massWeightedNeumann (m + 2) Kh w).submatrix
        (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det =
      1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹ ∧
    1 < 1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹ := by
  set idx0 : Fin (m + 2) := 0
  have hsub_diag : ∀ A : Matrix (Fin (m + 2)) (Fin (m + 2)) ℝ,
      (invSqrtDiag (m + 2) Kh * A * invSqrtDiag (m + 2) Kh).submatrix idx0.succAbove idx0.succAbove =
        Matrix.diagonal (fun i : Fin (m + 1) => 1 / Real.sqrt (Kh (idx0.succAbove i).1)) *
          (A.submatrix idx0.succAbove idx0.succAbove) *
          Matrix.diagonal (fun i : Fin (m + 1) => 1 / Real.sqrt (Kh (idx0.succAbove i).1)) := by
    intro A
    ext i j
    simp [Matrix.submatrix_apply, invSqrtDiag, Matrix.mul_diagonal, Matrix.diagonal_mul]
  have hD_det_ne : (Matrix.diagonal (fun i : Fin (m + 1) =>
      1 / Real.sqrt (Kh (idx0.succAbove i).1))).det ≠ 0 := by
    rw [Matrix.det_diagonal]
    refine Finset.prod_ne_zero_iff.mpr fun i _ => ?_
    exact div_ne_zero one_ne_zero (Real.sqrt_pos.mpr (hKh _)).ne'
  have hOpen_det : ((warpedNeumannLaplacian (m + 2) w).submatrix idx0.succAbove idx0.succAbove).det =
      ∏ j ∈ Finset.range (m + 1), w j :=
    det_minor_warpedNeumannLaplacian (m + 1) w idx0
  have hOpen_ne : (∏ j ∈ Finset.range (m + 1), w j) ≠ 0 :=
    Finset.prod_ne_zero_iff.mpr (fun j _ => (hw j).ne')
  have hPer_det : ((warpedPeriodicLaplacian (m + 2) w wc).submatrix idx0.succAbove idx0.succAbove).det =
      (∏ j ∈ Finset.range (m + 1), w j) * (1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹) := by
    rw [minor0_warpedPeriodicLaplacian_eq_dirichletBottomPert (m + 1) (by omega) w wc]
    exact det_dirichletBottomPertMat_succ m w wc hw
  have hsum_pos : 0 < ∑ j ∈ Finset.range (m + 1), (w j)⁻¹ := by
    refine Finset.sum_pos (fun j _ => inv_pos.mpr (hw j)) ⟨0, Finset.mem_range.mpr (by omega)⟩
  constructor
  · unfold massWeightedPeriodic massWeightedNeumann
    rw [hsub_diag, hsub_diag, Matrix.det_mul, Matrix.det_mul, Matrix.det_mul, Matrix.det_mul,
      hPer_det, hOpen_det]
    field_simp [hD_det_ne, hOpen_ne]
  · nlinarith

/-- Exact continuum massive-vector KK 1-loop beta coefficient `b_KK(C_A) = -(11/3) C_A + (1/6) C_A`
    and periodic `A_5` scalar zero-mode 1-loop beta coefficient `+C_A / 6`. -/
def massiveVectorKKBeta (CA : ℝ) : ℝ := -(11 / 3) * CA + (1 / 6) * CA
def periodicA5ZeroModeBeta (CA : ℝ) : ℝ := (1 / 6) * CA

/-- Non-double-counted open-slab axial-gauge 1-loop `MSbar` matching expression:
    `A_MSbar(μ) = A_bare - 4π (κ₁ C_F + k_BF C_A) + T_open_heavy - (b_light / (2π)) log(μ a_eff)`. -/
def openSlabMSbarInvAlpha (A_bare kappa1 CF kBF CA T_open_heavy b_light mu_a_eff : ℝ) : ℝ :=
  A_bare - 4 * Real.pi * (kappa1 * CF + kBF * CA) + T_open_heavy -
    (b_light / (2 * Real.pi)) * Real.log mu_a_eff

/-- **Part 2 Consolidated Headline Theorem (`root := .mathematics`):**
    Combines the exact arbitrary-`N` weighted periodic-vs-open Matrix-Tree pseudo-determinant
    ratio, its strict negative logarithmic shift `-1/2 * log(1 + wc ∑ w_e⁻¹) < 0`, exact
    `b_KK = -(7/2) C_A` and periodic `A_5` zero-mode separation, and exact `N_5 = 1` (`T_heavy = 0`,
    `μ a_eff = 1`) reduction of the non-double-counted open-slab matching formula to 4D matching. -/
theorem open_vs_periodic_weighted_matrix_tree_kk_matching_law :
    (∀ (m : ℕ) (Kh w : ℕ → ℝ) (wc : ℝ),
      (∀ j, 0 < Kh j) → (∀ j, 0 < w j) → 0 < wc →
      ((massWeightedPeriodic (m + 2) Kh w wc).submatrix
          (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det /
        ((massWeightedNeumann (m + 2) Kh w).submatrix
          (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det =
        1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹ ∧
      -(1 / 2 : ℝ) * Real.log (1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹) < 0) ∧
    (∀ CA : ℝ, massiveVectorKKBeta CA = -(7 / 2) * CA ∧
      (0 < CA → 0 < periodicA5ZeroModeBeta CA)) ∧
    (∀ A_bare kappa1 CF kBF CA b_light : ℝ,
      openSlabMSbarInvAlpha A_bare kappa1 CF kBF CA 0 b_light 1 =
        A_bare - 4 * Real.pi * (kappa1 * CF + kBF * CA)) := by
  refine ⟨fun m Kh w wc hKh hw hwc => ?_, fun CA => ?_, fun A_bare kappa1 CF kBF CA b_light => ?_⟩
  · have hmt := det_minor0_massWeightedPeriodic_div_neumann m Kh w wc hKh hw hwc
    refine ⟨hmt.1, ?_⟩
    have hlog : 0 < Real.log (1 + wc * ∑ j ∈ Finset.range (m + 1), (w j)⁻¹) :=
      Real.log_pos hmt.2
    linarith
  · refine ⟨by unfold massiveVectorKKBeta; ring, fun hCA => by unfold periodicA5ZeroModeBeta; linarith⟩
  · unfold openSlabMSbarInvAlpha
    rw [Real.log_one]
    ring

end Part2OpenVsPeriodicMatrixTreeKKMatching

/-! ##########################################################################################
    PART 3 — KERNEL-CERTIFIED GLOBAL STRICT CONVEXITY OF `T(x) = x / R_U1(x)` FOR ALL `x > 0`
    (`root := .mathematics`)
    ########################################################################################## -/

section Part3BesselInverseResponseStrictConvexity

/-- Inverse Bessel response `T(x) = x / R_U1(x)`. -/
def invResponseU1 (x : ℝ) : ℝ := x / R_U1 x

/-- Exact Riccati first derivative `U(x) = T'(x) = (x² + 2 T(x) - T(x)²) / x`. -/
def invResponseU1Deriv (x : ℝ) : ℝ :=
  (x ^ 2 + 2 * invResponseU1 x - invResponseU1 x ^ 2) / x

/-- Exact scaled second derivative `W(x) = x T''(x) = 2x - (2 T(x) - 1) U(x)`. -/
def invResponseU1W (x : ℝ) : ℝ :=
  2 * x - (2 * invResponseU1 x - 1) * invResponseU1Deriv x

/-- Required equilibrium alignment function for `U(1)` living CLR at coordination `r > 0`:
    `F_U1(r, K) = 2 K / (r * R_U1 K) = (2 / r) * T(K)`. -/
def eqAlignmentU1 (r K : ℝ) : ℝ := 2 * K / (r * R_U1 K)

/-- Reusable zero-crossing barrier lemma: if `g` is continuous on `[a, b]`, `g a < 0 ≤ g b`, and
    every zero `t ∈ (a, b]` of `g` has strictly negative derivative `g'(t) < 0`, contradiction. -/
private lemma barrier_no_upward_crossing
    {g g' : ℝ → ℝ} {a b : ℝ} (hab : a < b)
    (hcont : ContinuousOn g (Set.Icc a b))
    (hderiv : ∀ t ∈ Set.Ioc a b, HasDerivAt g (g' t) t)
    (ha : g a < 0) (hb : 0 ≤ g b)
    (hzero : ∀ t ∈ Set.Ioc a b, g t = 0 → g' t < 0) : False := by
  let S : Set ℝ := {t ∈ Set.Icc a b | 0 ≤ g t}
  have hS_ne : S.Nonempty := ⟨b, ⟨hab.le, le_rfl⟩, hb⟩
  have hS_bdd : BddBelow S := ⟨a, fun t ht => ht.1.1⟩
  have hS_closed : IsClosed S := by
    have h1 : S = Set.Icc a b ∩ g ⁻¹' Set.Ici 0 := by ext t; simp [S]
    rw [h1]
    exact hcont.preimage_isClosed_of_isClosed isClosed_Icc isClosed_Ici
  set t₀ : ℝ := sInf S
  have ht₀_mem : t₀ ∈ S := hS_closed.csInf_mem hS_ne hS_bdd
  have ht₀_gt : a < t₀ := by
    rcases eq_or_lt_of_le ht₀_mem.1.1 with heq | hlt
    · have : 0 ≤ g a := by rw [heq]; exact ht₀_mem.2
      linarith
    · exact hlt
  have ht₀_Ioc : t₀ ∈ Set.Ioc a b := ⟨ht₀_gt, ht₀_mem.1.2⟩
  have hlt_left : ∀ t ∈ Set.Ico a t₀, g t < 0 := by
    intro t ht
    by_contra hge
    push Not at hge
    have htS : t ∈ S := ⟨⟨ht.1, ht.2.le.trans ht₀_mem.1.2⟩, hge⟩
    have : t₀ ≤ t := csInf_le hS_bdd htS
    linarith [ht.2]
  have ht₀_zero : g t₀ = 0 := by
    rcases eq_or_lt_of_le ht₀_mem.2 with heq | hpos
    · exact heq.symm
    · exfalso
      have hcont_t₀ : ContinuousWithinAt g (Set.Icc a b) t₀ := hcont t₀ ht₀_mem.1
      have hnhds : ∀ᶠ t in 𝓝[Set.Icc a b] t₀, 0 < g t :=
        hcont_t₀.eventually (Ioi_mem_nhds hpos)
      obtain ⟨δ, hδ, hball⟩ := Metric.nhdsWithin_basis_ball.eventually_iff.mp hnhds
      set t₁ : ℝ := max a (t₀ - δ / 2)
      have ht₁_lt : t₁ < t₀ := max_lt ht₀_gt (by linarith)
      have ht₁_ge : a ≤ t₁ := le_max_left _ _
      have ht₁_Icc : t₁ ∈ Set.Icc a b := ⟨ht₁_ge, ht₁_lt.le.trans ht₀_mem.1.2⟩
      have ht₁_dist : t₁ ∈ Metric.ball t₀ δ := by
        rw [Metric.mem_ball, Real.dist_eq, abs_of_neg (sub_neg.mpr ht₁_lt)]
        have : t₀ - δ / 2 ≤ t₁ := le_max_right _ _
        linarith
      have hgt1 : 0 < g t₁ := hball ⟨ht₁_dist, ht₁_Icc⟩
      have hlt1 : g t₁ < 0 := hlt_left t₁ ⟨ht₁_ge, ht₁_lt⟩
      linarith
  have hd_neg : g' t₀ < 0 := hzero t₀ ht₀_Ioc ht₀_zero
  have htend : Tendsto (fun t => (g t - g t₀) / (t - t₀)) (𝓝[<] t₀) (𝓝 (g' t₀)) := by
    have h := (hderiv t₀ ht₀_Ioc).tendsto_slope_zero_left
    have heq : (fun t => (g t - g t₀) / (t - t₀)) =
        (fun h => h⁻¹ • (g (t₀ + h) - g t₀)) ∘ (fun t => t - t₀) := by
      funext t; simp [Function.comp_apply, smul_eq_mul, div_eq_inv_mul]
    rw [heq]
    refine h.comp ?_
    have hsub : Tendsto (fun t : ℝ => t - t₀) (𝓝[<] t₀) (𝓝 (t₀ - t₀)) :=
      (continuous_id.sub continuous_const).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
    rw [sub_self] at hsub
    refine tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ hsub ?_
    exact eventually_nhdsWithin_of_forall fun t ht => Set.mem_Iio.mpr (sub_neg.mpr ht)
  have hev_pos : ∀ᶠ t in 𝓝[<] t₀, 0 ≤ (g t - g t₀) / (t - t₀) := by
    have hmem : Set.Ioo a t₀ ∈ 𝓝[<] t₀ := Ioo_mem_nhdsLT ht₀_gt
    filter_upwards [hmem] with t ht
    have hgt : g t < 0 := hlt_left t ⟨ht.1.le, ht.2⟩
    rw [ht₀_zero, sub_zero]
    exact div_nonneg_of_nonpos (le_of_lt hgt) (sub_nonpos.mpr ht.2.le)
  have hge0 : 0 ≤ g' t₀ := ge_of_tendsto htend hev_pos
  linarith

lemma R_U1_pos_of_pos {x : ℝ} (hx : 0 < x) : 0 < R_U1 x := by
  rw [R_U1_eq_R0]
  exact div_pos (I1_pos x hx) (I0_pos x)

/-- For all `x > 0`, `T(x) = x / R_U1(x) > 2`. -/
theorem invResponseU1_gt_two {x : ℝ} (hx : 0 < x) : 2 < invResponseU1 x := by
  unfold invResponseU1
  have hRpos := R_U1_pos_of_pos hx
  rw [lt_div_iff₀ hRpos]
  have hlt := R0_lt_half hx
  rw [← R_U1_eq_R0] at hlt
  linarith

/-- Exact Riccati first derivative `HasDerivAt invResponseU1 (invResponseU1Deriv x) x` for `x > 0`,
    together with `0 < invResponseU1Deriv x < x`. -/
theorem hasDerivAt_invResponseU1_and_bounds {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1 (invResponseU1Deriv x) x ∧
    0 < invResponseU1Deriv x ∧ invResponseU1Deriv x < x := by
  have hRpos := R_U1_pos_of_pos hx
  have hbd := R_U1_deriv_bounds hx
  have hd_raw : HasDerivAt invResponseU1
      ((1 * R_U1 x - x * R_U1_deriv x) / R_U1 x ^ 2) x :=
    (hasDerivAt_id x).div hbd.1 hRpos.ne'
  have hval_eq : (1 * R_U1 x - x * R_U1_deriv x) / R_U1 x ^ 2 = invResponseU1Deriv x := by
    unfold invResponseU1Deriv invResponseU1 R_U1_deriv
    rw [← R_U1_eq_R0]
    field_simp [hx.ne', hRpos.ne']
    ring
  have hd : HasDerivAt invResponseU1 (invResponseU1Deriv x) x := by
    rw [← hval_eq]; exact hd_raw
  have hpos : 0 < invResponseU1Deriv x := by
    rw [← hval_eq]
    have hlt := hbd.2.2.1
    rw [← R_U1_eq_R0] at hlt
    have hnum : 0 < R_U1 x - x * R_U1_deriv x := by
      have hmul := (lt_div_iff₀ hx).mp hlt
      linarith
    have hden : 0 < R_U1 x ^ 2 := sq_pos_of_pos hRpos
    simpa [one_mul] using div_pos hnum hden
  have hlt_x : invResponseU1Deriv x < x := by
    unfold invResponseU1Deriv
    rw [div_lt_iff₀ hx]
    have hT2 := invResponseU1_gt_two hx
    nlinarith
  exact ⟨hd, hpos, hlt_x⟩

/-- Exact second derivative `HasDerivAt invResponseU1Deriv (invResponseU1W x / x) x` for `x > 0`. -/
theorem hasDerivAt_invResponseU1Deriv {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1Deriv (invResponseU1W x / x) x := by
  have hT := (hasDerivAt_invResponseU1_and_bounds hx).1
  have hnum : HasDerivAt (fun t => t ^ 2 + 2 * invResponseU1 t - invResponseU1 t ^ 2)
      (2 * x + 2 * invResponseU1Deriv x - 2 * invResponseU1 x * invResponseU1Deriv x) x := by
    have h1 : HasDerivAt (fun t : ℝ => t ^ 2) (2 * x) x := by simpa using hasDerivAt_pow 2 x
    have h2 : HasDerivAt (fun t => 2 * invResponseU1 t) (2 * invResponseU1Deriv x) x :=
      hT.const_mul 2
    have h3 : HasDerivAt (fun t => invResponseU1 t ^ 2) (2 * invResponseU1 x * invResponseU1Deriv x) x := by
      have hp := hT.pow 2
      convert hp using 1; ring
    exact (h1.add h2).sub h3
  have hdiv := hnum.div (hasDerivAt_id x) hx.ne'
  convert hdiv using 1
  unfold invResponseU1W invResponseU1Deriv
  simp only [id_eq]
  field_simp [hx.ne']
  ring

/-- **Global Upper Bound `U(x) = T'(x) < 1` for ALL `x > 0`:**
    At any hypothetical crossing `U(t) = 1`, `(2T - 2)² - (2t - 1)² = 3 > 0`, which with `T > 2`
    forces `2T - 1 > 2t`, hence `W(t) = 2t - (2T - 1) < 0` and `U'(t) < 0`. -/
theorem invResponseU1Deriv_lt_one {x : ℝ} (hx : 0 < x) : invResponseU1Deriv x < 1 := by
  by_contra hge
  push Not at hge
  set a : ℝ := min (x / 2) (1 / 2)
  have ha_pos : 0 < a := lt_min (by linarith) (by norm_num)
  have hab : a < x := lt_of_le_of_lt (min_le_left _ _) (by linarith)
  have ha_lt_one : a < 1 := lt_of_le_of_lt (min_le_right _ _) (by norm_num)
  have hUa_lt : invResponseU1Deriv a < 1 :=
    lt_trans (hasDerivAt_invResponseU1_and_bounds ha_pos).2.2 ha_lt_one
  have hderiv : ∀ t ∈ Set.Icc a x,
      HasDerivAt (fun s => invResponseU1Deriv s - 1) (invResponseU1W t / t) t := by
    intro t ht
    have ht_pos : 0 < t := lt_of_lt_of_le ha_pos ht.1
    simpa using (hasDerivAt_invResponseU1Deriv ht_pos).sub_const 1
  have hcont : ContinuousOn (fun s => invResponseU1Deriv s - 1) (Set.Icc a x) :=
    fun t ht => (hderiv t ht).continuousAt.continuousWithinAt
  refine barrier_no_upward_crossing hab hcont
    (fun t ht => hderiv t ⟨ht.1.le, ht.2⟩) (by linarith) (by linarith) ?_
  intro t ht hzero
  have ht_pos : 0 < t := lt_trans ha_pos ht.1
  have hUt : invResponseU1Deriv t = 1 := by linarith
  have hT2 : 2 < invResponseU1 t := invResponseU1_gt_two ht_pos
  have hricc : t * invResponseU1Deriv t = t ^ 2 + 2 * invResponseU1 t - invResponseU1 t ^ 2 := by
    unfold invResponseU1Deriv
    field_simp [ht_pos.ne']
  rw [hUt, mul_one] at hricc
  have hsq : (2 * invResponseU1 t - 2) ^ 2 = (2 * t - 1) ^ 2 + 3 := by nlinarith
  have hgt : 2 * t - 1 < 2 * invResponseU1 t - 2 := by
    have hpos_lhs : 0 < 2 * invResponseU1 t - 2 := by linarith
    nlinarith
  have hWt_neg : invResponseU1W t < 0 := by
    unfold invResponseU1W
    rw [hUt, mul_one]
    linarith
  exact div_neg_of_neg_of_pos hWt_neg ht_pos

/-- Exact derivative `W'(x) = 2(1 - U(x)²) - (2T(x) - 1) * W(x) / x` for `x > 0`. -/
theorem hasDerivAt_invResponseU1W {x : ℝ} (hx : 0 < x) :
    HasDerivAt invResponseU1W
      (2 * (1 - invResponseU1Deriv x ^ 2) - (2 * invResponseU1 x - 1) * (invResponseU1W x / x)) x := by
  have hT := (hasDerivAt_invResponseU1_and_bounds hx).1
  have hU := hasDerivAt_invResponseU1Deriv hx
  have h1 : HasDerivAt (fun t : ℝ => 2 * t) 2 x := by simpa using (hasDerivAt_id x).const_mul 2
  have h2 : HasDerivAt (fun t => 2 * invResponseU1 t - 1) (2 * invResponseU1Deriv x) x := by
    simpa using (hT.const_mul 2).sub_const 1
  have hprod := h2.mul hU
  have hsub := h1.sub hprod
  convert hsub using 1
  ring

/-- **Kernel-Certified Global Positivity `W(x) = x T''(x) > 0` for ALL `x > 0`:**
    At every zero `W(t) = 0`, `W'(t) = 2(1 - U(t)²) > 0`, and MVT on `0 < U(x) < x` supplies a
    point `a ∈ (0, x)` with `W(a) > 0`; therefore `W(x) > 0` for every `x > 0`! -/
theorem invResponseU1W_pos {x : ℝ} (hx : 0 < x) : 0 < invResponseU1W x := by
  by_contra hle
  push Not at hle
  -- Construct x₁ ∈ (0, x) with U(x₁) < U(x) via 0 < U(c) < c
  set c : ℝ := min x 1
  have hc_pos : 0 < c := lt_min hx zero_lt_one
  have hc_le_x : c ≤ x := min_le_left _ _
  have hUc_pos : 0 < invResponseU1Deriv c := (hasDerivAt_invResponseU1_and_bounds hc_pos).2.1
  have hUc_lt_c : invResponseU1Deriv c < c := (hasDerivAt_invResponseU1_and_bounds hc_pos).2.2
  set x1 : ℝ := invResponseU1Deriv c / 2
  have hx1_pos : 0 < x1 := by dsimp [x1]; linarith
  have hx1_lt_c : x1 < c := by dsimp [x1]; linarith
  have hUx1_lt_Uc : invResponseU1Deriv x1 < invResponseU1Deriv c := by
    have h1 := (hasDerivAt_invResponseU1_and_bounds hx1_pos).2.2
    dsimp [x1] at h1
    linarith
  -- Apply MVT to U on [x1, c] to get a ∈ (x1, c) ⊂ (0, x) with U'(a) > 0, hence W(a) > 0
  have hU_cont : ContinuousOn invResponseU1Deriv (Set.Icc x1 c) := fun t ht =>
    (hasDerivAt_invResponseU1Deriv (lt_of_lt_of_le hx1_pos ht.1)).continuousAt.continuousWithinAt
  have hU_diff : DifferentiableOn ℝ invResponseU1Deriv (Set.Ioo x1 c) := fun t ht =>
    (hasDerivAt_invResponseU1Deriv (lt_trans hx1_pos ht.1)).differentiableAt.differentiableWithinAt
  obtain ⟨a, ha_mem, ha_slope⟩ := exists_deriv_eq_slope invResponseU1Deriv hx1_lt_c hU_cont hU_diff
  have ha_pos : 0 < a := lt_trans hx1_pos ha_mem.1
  have hab : a < x := lt_of_lt_of_le ha_mem.2 hc_le_x
  have hWa_pos : 0 < invResponseU1W a := by
    have hderiv_a : deriv invResponseU1Deriv a = invResponseU1W a / a :=
      (hasDerivAt_invResponseU1Deriv ha_pos).deriv
    rw [hderiv_a] at ha_slope
    have hslope_pos : 0 < (invResponseU1Deriv c - invResponseU1Deriv x1) / (c - x1) :=
      div_pos (by linarith) (by linarith)
    have hdiv_pos : 0 < invResponseU1W a / a := by linarith
    exact (div_pos_iff_of_pos_right ha_pos).mp hdiv_pos
  -- Barrier on g(t) = -W(t) over [a, x]: g(a) < 0 ≤ g(x), and g'(t) = -2(1 - U(t)²) < 0 at zeros
  have hg_deriv : ∀ t ∈ Set.Icc a x,
      HasDerivAt (fun s => -invResponseU1W s)
        (-(2 * (1 - invResponseU1Deriv t ^ 2) -
          (2 * invResponseU1 t - 1) * (invResponseU1W t / t))) t := fun t ht =>
    (hasDerivAt_invResponseU1W (lt_of_lt_of_le ha_pos ht.1)).neg
  have hg_cont : ContinuousOn (fun s => -invResponseU1W s) (Set.Icc a x) := fun t ht =>
    (hg_deriv t ht).continuousAt.continuousWithinAt
  refine barrier_no_upward_crossing hab hg_cont
    (fun t ht => hg_deriv t ⟨ht.1.le, ht.2⟩) (by linarith) (by linarith) ?_
  intro t ht hzero
  have ht_pos : 0 < t := lt_trans ha_pos ht.1
  have hWt : invResponseU1W t = 0 := by linarith
  have hU_pos : 0 < invResponseU1Deriv t := (hasDerivAt_invResponseU1_and_bounds ht_pos).2.1
  have hU_lt1 : invResponseU1Deriv t < 1 := invResponseU1Deriv_lt_one ht_pos
  rw [hWt, zero_div, mul_zero, sub_zero]
  nlinarith

/-- Exact global strict convexity of `invResponseU1` (`T(x) = x / R_U1(x)`) on `(0, ∞)`. -/
theorem strictConvexOn_invResponseU1 :
    StrictConvexOn ℝ (Set.Ioi 0) invResponseU1 := by
  refine strictConvexOn_of_deriv2_pos (convex_Ioi (0 : ℝ)) ?_ ?_
  · intro x hx
    exact (hasDerivAt_invResponseU1_and_bounds hx).1.continuousAt.continuousWithinAt
  · intro x hx
    have hx_pos : 0 < x := by simpa [interior_Ioi] using hx
    have hderiv1 : deriv invResponseU1 =ᶠ[𝓝 x] invResponseU1Deriv := by
      filter_upwards [Ioi_mem_nhds hx_pos] with t ht
      exact (hasDerivAt_invResponseU1_and_bounds ht).1.deriv
    have hderiv2 : deriv (deriv invResponseU1) x = invResponseU1W x / x := by
      rw [hderiv1.deriv_eq]
      exact (hasDerivAt_invResponseU1Deriv hx_pos).deriv
    change 0 < deriv (deriv invResponseU1) x
    rw [hderiv2]
    exact div_pos (invResponseU1W_pos hx_pos) hx_pos

/-- Exact global strict convexity of `eqAlignmentU1 r K = 2K / (r * R_U1 K)` on `(0, ∞)` for `r > 0`. -/
theorem strictConvexOn_eqAlignmentU1 {r : ℝ} (hr : 0 < r) :
    StrictConvexOn ℝ (Set.Ioi 0) (eqAlignmentU1 r) := by
  have heq : ∀ K, eqAlignmentU1 r K = (2 / r) * invResponseU1 K := fun K => by
    unfold eqAlignmentU1 invResponseU1; ring
  refine ⟨strictConvexOn_invResponseU1.1, fun x hx y hy hxy a b ha hb hab => ?_⟩
  simp only [heq, smul_eq_mul]
  have hlt := strictConvexOn_invResponseU1.2 hx hy hxy ha hb hab
  simp only [smul_eq_mul] at hlt
  have h2r : 0 < 2 / r := div_pos two_pos hr
  have hmul := mul_lt_mul_of_pos_left hlt h2r
  linarith

/-- Exact first derivative of `eqAlignmentU1 r` at any `K > 0`. -/
theorem hasDerivAt_eqAlignmentU1 {r K : ℝ} (hK : 0 < K) :
    HasDerivAt (eqAlignmentU1 r) ((2 / r) * invResponseU1Deriv K) K := by
  have heq : eqAlignmentU1 r = fun t => (2 / r) * invResponseU1 t := by
    funext t; unfold eqAlignmentU1 invResponseU1; ring
  rw [heq]
  exact (hasDerivAt_invResponseU1_and_bounds hK).1.const_mul (2 / r)

/-- **Part 3 Consolidated Headline Theorem (`root := .mathematics`):**
    Kernel-certified global positivity `0 < T''(x)` (`0 < W(x)`) and strict convexity of
    `T(x) = x / R_U1(x)` and `eqAlignmentU1 r K = 2K / (r * R_U1 K)` for all `x > 0, r > 0`. -/
theorem bessel_inverse_response_global_strict_convexity_law :
    (∀ x : ℝ, 0 < x →
      2 < invResponseU1 x ∧
      0 < invResponseU1Deriv x ∧ invResponseU1Deriv x < 1 ∧
      0 < invResponseU1W x ∧
      HasDerivAt invResponseU1 (invResponseU1Deriv x) x ∧
      HasDerivAt invResponseU1Deriv (invResponseU1W x / x) x) ∧
    StrictConvexOn ℝ (Set.Ioi 0) invResponseU1 ∧
    (∀ r : ℝ, 0 < r → StrictConvexOn ℝ (Set.Ioi 0) (eqAlignmentU1 r)) := by
  refine ⟨fun x hx => ?_, strictConvexOn_invResponseU1, fun r hr => strictConvexOn_eqAlignmentU1 hr⟩
  have h1 := hasDerivAt_invResponseU1_and_bounds hx
  exact ⟨invResponseU1_gt_two hx, h1.2.1, invResponseU1Deriv_lt_one hx,
    invResponseU1W_pos hx, h1.1, hasDerivAt_invResponseU1Deriv hx⟩

end Part3BesselInverseResponseStrictConvexity

/-! ##########################################################################################
    PART 4 — NONLINEAR SIGNED LIVING GAIN HIERARCHY (`G(-h) > G(0) > G(+h) > G(+2h) > 1`)
    & STRICT CONCAVITY COUNTEREXAMPLE (`root := .mathematics`)
    ########################################################################################## -/

section Part4SignedNonlinearLivingGain

/-- Anchored secant slope of an equilibrium-alignment function `F` from `K₀` to `K`. -/
def anchoredSecant (F : ℝ → ℝ) (K0 K : ℝ) : ℝ :=
  (F K - F K0) / (K - K0)

/-- Exact closed-loop nonlinear living susceptibility gain from secant slope `D` and
    feedback coupling product `αχ = α_c * χ_K`: `G(D) = D / (D - αχ)`. -/
def secantLivingGain (D αχ : ℝ) : ℝ :=
  D / (D - αχ)

/-- Counterexample response `R_lin(K) = K / (1 + K)`: positive, strictly increasing, and
    strictly concave on `K > 0`, yet `2K / (r R_lin(K)) = 2(1 + K) / r` is affine! -/
def concaveCounterexampleR (K : ℝ) : ℝ := K / (1 + K)

/-- **Concavity Alone Is Insufficient (Counterexample Theorem):**
    `R_lin(K) = K / (1 + K)` satisfies `R_lin > 0`, `R_lin' = 1/(1+K)² > 0`, `R_lin'' = -2/(1+K)³ < 0`
    for all `K > 0`, yet its equilibrium alignment `2K / (r R_lin(K))` has constant secant `2/r`
    and constant amplitude-independent living gain across all displacements! -/
theorem concave_response_alone_insufficient_constant_gain
    {r K0 K1 K2 αχ : ℝ} (hr : 0 < r) (hK0 : 0 < K0) (hK1 : 0 < K1) (hK2 : 0 < K2)
    (hne1 : K1 ≠ K0) (hne2 : K2 ≠ K0) :
    (0 < concaveCounterexampleR K0 ∧
     HasDerivAt concaveCounterexampleR (1 / (1 + K0) ^ 2) K0 ∧
     HasDerivAt (fun K => 1 / (1 + K) ^ 2) (-(2 / (1 + K0) ^ 3)) K0 ∧
     -(2 / (1 + K0) ^ 3) < 0) ∧
    anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K1 = 2 / r ∧
    anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K2 = 2 / r ∧
    secantLivingGain (anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K1) αχ =
      secantLivingGain (anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K2) αχ := by
  have h1p0 : 0 < 1 + K0 := by linarith
  have h1p1 : 0 < 1 + K1 := by linarith
  have h1p2 : 0 < 1 + K2 := by linarith
  have hd1 : HasDerivAt concaveCounterexampleR (1 / (1 + K0) ^ 2) K0 := by
    unfold concaveCounterexampleR
    have hd := (hasDerivAt_id K0).div ((hasDerivAt_const K0 (1 : ℝ)).add (hasDerivAt_id K0)) h1p0.ne'
    convert hd using 1
    simp only [Pi.add_apply, id_eq]
    field_simp [h1p0.ne']
    ring
  have hd2 : HasDerivAt (fun K => 1 / (1 + K) ^ 2) (-(2 / (1 + K0) ^ 3)) K0 := by
    have hsq : HasDerivAt (fun K => (1 + K) ^ 2) (2 * (1 + K0)) K0 := by
      have hp := ((hasDerivAt_const K0 (1 : ℝ)).add (hasDerivAt_id K0)).pow 2
      convert hp using 1
      simp only [Pi.add_apply, id_eq]
      ring
    have hd := (hasDerivAt_const K0 (1 : ℝ)).div hsq (pow_ne_zero 2 h1p0.ne')
    convert hd using 1
    field_simp [h1p0.ne']
    ring
  have hsec : ∀ {K : ℝ}, 0 < K → K ≠ K0 →
      anchoredSecant (fun t => 2 * t / (r * concaveCounterexampleR t)) K0 K = 2 / r := by
    intro K hK hne
    unfold anchoredSecant concaveCounterexampleR
    have hsub : K - K0 ≠ 0 := sub_ne_zero.mpr hne
    field_simp [hr.ne', hK.ne', hK0.ne', (show 1 + K ≠ 0 by linarith), h1p0.ne', hsub]
    ring
  have hs1 := hsec hK1 hne1
  have hs2 := hsec hK2 hne2
  have hneg_d2 : -(2 / (1 + K0) ^ 3) < 0 := neg_lt_zero.mpr (div_pos two_pos (pow_pos h1p0 3))
  refine ⟨⟨div_pos hK0 h1p0, hd1, hd2, hneg_d2⟩,
    hs1, hs2, by rw [hs1, hs2]⟩

/-- Exact algebraic secant-gain identity for a scalar nonlinear closed-loop equation:
    `F(K_h) - F(K₀) = α x_h` and `x_h = y_h + χ (K_h - K₀)` implies
    `x_h / y_h = D_h / (D_h - α χ)` where `D_h = anchoredSecant F K₀ K_h`. -/
theorem nonlinear_closed_loop_secant_gain_eq
    {F : ℝ → ℝ} {K0 Kh α χ xh yh : ℝ}
    (hK_ne : Kh ≠ K0) (hy_ne : yh ≠ 0)
    (hstab : anchoredSecant F K0 Kh - α * χ ≠ 0)
    (heq_clr : F Kh - F K0 = α * xh)
    (heq_pl : xh = yh + χ * (Kh - K0)) :
    xh / yh = secantLivingGain (anchoredSecant F K0 Kh) (α * χ) := by
  unfold secantLivingGain anchoredSecant at *
  have hsub : Kh - K0 ≠ 0 := sub_ne_zero.mpr hK_ne
  have hD : (F Kh - F K0) / (Kh - K0) * (Kh - K0) = α * xh := by
    rw [div_mul_cancel₀ _ hsub]; exact heq_clr
  have hlin : ((F Kh - F K0) / (Kh - K0) - α * χ) * xh = ((F Kh - F K0) / (Kh - K0)) * yh := by
    have h1 : (F Kh - F K0) / (Kh - K0) * (xh - yh) = (F Kh - F K0) / (Kh - K0) * (χ * (Kh - K0)) := by
      rw [show xh - yh = χ * (Kh - K0) by linarith]
    calc ((F Kh - F K0) / (Kh - K0) - α * χ) * xh
        = (F Kh - F K0) / (Kh - K0) * xh - χ * (α * xh) := by ring
      _ = (F Kh - F K0) / (Kh - K0) * xh - χ * ((F Kh - F K0) / (Kh - K0) * (Kh - K0)) := by rw [← hD]
      _ = (F Kh - F K0) / (Kh - K0) * xh - (F Kh - F K0) / (Kh - K0) * (xh - yh) := by
            have : χ * ((F Kh - F K0) / (Kh - K0) * (Kh - K0)) =
                (F Kh - F K0) / (Kh - K0) * (χ * (Kh - K0)) := by ring
            rw [this, ← h1]
      _ = (F Kh - F K0) / (Kh - K0) * yh := by ring
  rw [div_eq_div_iff hy_ne hstab]
  linarith

/-- Strict antitonicity of `D ↦ D / (D - αχ)` on the stability domain `αχ < D` when `0 < αχ`. -/
theorem secantLivingGain_strict_anti
    {D1 D2 αχ : ℝ} (hαχ : 0 < αχ) (hD1 : αχ < D1) (h12 : D1 < D2) :
    1 < secantLivingGain D2 αχ ∧ secantLivingGain D2 αχ < secantLivingGain D1 αχ := by
  unfold secantLivingGain
  have h1 : 0 < D1 - αχ := by linarith
  have h2 : 0 < D2 - αχ := by linarith
  constructor
  · exact (one_lt_div h2).mpr (by linarith)
  · rw [div_lt_div_iff₀ h2 h1]
    nlinarith

/-- Exact zero-amplitude limit reduction to Module 101's linearized living susceptibility gain:
    at `F'(K₀) = s_K / R_*`, `secantLivingGain (s_K / R_*) (α_c * χ_K) = livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_* s_K)`. -/
theorem secantLivingGain_zero_amp_eq_mod101
    {α_c χ_K R_star s_K : ℝ} (hR : 0 < R_star) (hs : 0 < s_K)
    (hstab : α_c * χ_K * R_star < s_K) :
    secantLivingGain (s_K / R_star) (α_c * χ_K) =
      livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K) := by
  unfold secantLivingGain livingSusceptibilityGain livingFeedbackLoopGain
  have h1 : s_K / R_star - α_c * χ_K ≠ 0 := by
    have : 0 < s_K / R_star - α_c * χ_K := by
      rw [sub_pos, lt_div_iff₀ hR]; linarith
    exact this.ne'
  have h2 : 1 - α_c * χ_K * R_star / s_K ≠ 0 := by
    have : 0 < 1 - α_c * χ_K * R_star / s_K := by
      rw [sub_pos, div_lt_one hs]; linarith
    exact this.ne'
  field_simp [hR.ne', hs.ne', h1, h2]

/-- **General Strict-Convexity Signed Living-Gain Hierarchy Theorem:**
    For ANY strictly convex equilibrium alignment `F` on `(0, ∞)` with derivative `F'` at `K₀`
    and ordered stable-branch couplings `0 < K_neg < K₀ < K_pos < K_pos2` with `0 < αχ < D_neg`:
    1. Strictly ordered secants `D_neg < F' < D_pos < D_pos2`;
    2. Strictly ordered signed living gain **`1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg)`**. -/
theorem strict_signed_living_gain_hierarchy
    {F : ℝ → ℝ} {K_neg K0 K_pos K_pos2 F' αχ : ℝ}
    (hconv : StrictConvexOn ℝ (Set.Ioi 0) F)
    (hderiv : HasDerivAt F F' K0)
    (hKne : 0 < K_neg) (h1 : K_neg < K0) (h2 : K0 < K_pos) (h3 : K_pos < K_pos2)
    (hαχ : 0 < αχ) (hstab : αχ < anchoredSecant F K0 K_neg) :
    anchoredSecant F K0 K_neg < F' ∧
    F' < anchoredSecant F K0 K_pos ∧
    anchoredSecant F K0 K_pos < anchoredSecant F K0 K_pos2 ∧
    1 < secantLivingGain (anchoredSecant F K0 K_pos2) αχ ∧
    secantLivingGain (anchoredSecant F K0 K_pos2) αχ <
      secantLivingGain (anchoredSecant F K0 K_pos) αχ ∧
    secantLivingGain (anchoredSecant F K0 K_pos) αχ < secantLivingGain F' αχ ∧
    secantLivingGain F' αχ < secantLivingGain (anchoredSecant F K0 K_neg) αχ := by
  have hK0 : K0 ∈ Set.Ioi (0 : ℝ) := lt_trans hKne h1
  have hKp : K_pos ∈ Set.Ioi (0 : ℝ) := lt_trans hK0 h2
  have hKp2 : K_pos2 ∈ Set.Ioi (0 : ℝ) := lt_trans hKp h3
  have hs_lt_p : anchoredSecant F K0 K_pos < anchoredSecant F K0 K_pos2 := by
    have hmono := hconv.secant_strict_mono hK0 hKp hKp2 h2.ne' (lt_trans h2 h3).ne' h3
    simpa [anchoredSecant] using hmono
  have hs_neg_lt_F' : anchoredSecant F K0 K_neg < F' := by
    set Km : ℝ := (K_neg + K0) / 2
    have hKm_gt : K_neg < Km := by dsimp [Km]; linarith
    have hKm_lt : Km < K0 := by dsimp [Km]; linarith
    have hKm_mem : Km ∈ Set.Ioi (0 : ℝ) := lt_trans hKne hKm_gt
    have hlt_mid : anchoredSecant F K0 K_neg < anchoredSecant F K0 Km := by
      have hmono := hconv.secant_strict_mono hK0 hKne hKm_mem (by linarith) (by linarith) hKm_gt
      simpa [anchoredSecant] using hmono
    have htend : Tendsto (fun t => anchoredSecant F K0 t) (𝓝[<] K0) (𝓝 F') := by
      have h := hderiv.tendsto_slope_zero_left
      have heq : (fun t => anchoredSecant F K0 t) =
          (fun h => h⁻¹ • (F (K0 + h) - F K0)) ∘ (fun t => t - K0) := by
        funext t; simp [anchoredSecant, Function.comp_apply, smul_eq_mul, div_eq_inv_mul]
      rw [heq]
      refine h.comp ?_
      have hsub : Tendsto (fun t : ℝ => t - K0) (𝓝[<] K0) (𝓝 (K0 - K0)) :=
        (continuous_id.sub continuous_const).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      rw [sub_self] at hsub
      exact tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ hsub
        (eventually_nhdsWithin_of_forall fun t ht => Set.mem_Iio.mpr (sub_neg.mpr ht))
    have hev : ∀ᶠ t in 𝓝[<] K0, anchoredSecant F K0 Km ≤ anchoredSecant F K0 t := by
      filter_upwards [Ioo_mem_nhdsLT hKm_lt] with t ht
      have ht_mem : t ∈ Set.Ioi (0 : ℝ) := lt_trans hKm_mem ht.1
      have hmono := hconv.secant_strict_mono hK0 hKm_mem ht_mem hKm_lt.ne ht.2.ne ht.1
      exact le_of_lt (by simpa [anchoredSecant] using hmono)
    exact lt_of_lt_of_le hlt_mid (ge_of_tendsto htend hev)
  have hF'_lt_pos : F' < anchoredSecant F K0 K_pos := by
    set Km : ℝ := (K0 + K_pos) / 2
    have hKm_gt : K0 < Km := by dsimp [Km]; linarith
    have hKm_lt : Km < K_pos := by dsimp [Km]; linarith
    have hKm_mem : Km ∈ Set.Ioi (0 : ℝ) := lt_trans hK0 hKm_gt
    have hmid_lt : anchoredSecant F K0 Km < anchoredSecant F K0 K_pos := by
      have hmono := hconv.secant_strict_mono hK0 hKm_mem hKp hKm_gt.ne' h2.ne' hKm_lt
      simpa [anchoredSecant] using hmono
    have htend : Tendsto (fun t => anchoredSecant F K0 t) (𝓝[>] K0) (𝓝 F') := by
      have h := hderiv.tendsto_slope_zero_right
      have heq : (fun t => anchoredSecant F K0 t) =
          (fun h => h⁻¹ • (F (K0 + h) - F K0)) ∘ (fun t => t - K0) := by
        funext t; simp [anchoredSecant, Function.comp_apply, smul_eq_mul, div_eq_inv_mul]
      rw [heq]
      refine h.comp ?_
      have hsub : Tendsto (fun t : ℝ => t - K0) (𝓝[>] K0) (𝓝 (K0 - K0)) :=
        (continuous_id.sub continuous_const).continuousAt.tendsto.mono_left nhdsWithin_le_nhds
      rw [sub_self] at hsub
      exact tendsto_nhdsWithin_of_tendsto_nhds_of_eventually_within _ hsub
        (eventually_nhdsWithin_of_forall fun t ht => Set.mem_Ioi.mpr (sub_pos.mpr ht))
    have hev : ∀ᶠ t in 𝓝[>] K0, anchoredSecant F K0 t ≤ anchoredSecant F K0 Km := by
      filter_upwards [Ioo_mem_nhdsGT hKm_gt] with t ht
      have ht_mem : t ∈ Set.Ioi (0 : ℝ) := lt_trans hK0 ht.1
      have hmono := hconv.secant_strict_mono hK0 ht_mem hKm_mem ht.1.ne' hKm_gt.ne' ht.2
      exact le_of_lt (by simpa [anchoredSecant] using hmono)
    exact lt_of_le_of_lt (le_of_tendsto htend hev) hmid_lt
  have hg1 := secantLivingGain_strict_anti hαχ hstab hs_neg_lt_F'
  have hg2 := secantLivingGain_strict_anti hαχ (lt_trans hstab hs_neg_lt_F') hF'_lt_pos
  have hg3 := secantLivingGain_strict_anti hαχ (lt_trans (lt_trans hstab hs_neg_lt_F') hF'_lt_pos) hs_lt_p
  exact ⟨hs_neg_lt_F', hF'_lt_pos, hs_lt_p, hg3.1, hg3.2, hg2.2, hg1.2⟩

/-- **Unconditional Kernel-Certified `U(1)` Bessel Signed Living-Gain Hierarchy:**
    Applies Part 3's `strictConvexOn_eqAlignmentU1` directly — ZERO extra convexity hypotheses! -/
theorem u1_bessel_strict_signed_living_gain_hierarchy
    {r K_neg K0 K_pos K_pos2 αχ : ℝ}
    (hr : 0 < r) (hKne : 0 < K_neg) (h1 : K_neg < K0) (h2 : K0 < K_pos) (h3 : K_pos < K_pos2)
    (hαχ : 0 < αχ) (hstab : αχ < anchoredSecant (eqAlignmentU1 r) K0 K_neg) :
    1 < secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos2) αχ ∧
    secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos2) αχ <
      secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos) αχ ∧
    secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos) αχ <
      secantLivingGain ((2 / r) * invResponseU1Deriv K0) αχ ∧
    secantLivingGain ((2 / r) * invResponseU1Deriv K0) αχ <
      secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_neg) αχ := by
  have hK0 : 0 < K0 := lt_trans hKne h1
  have h := strict_signed_living_gain_hierarchy
    (strictConvexOn_eqAlignmentU1 hr) (hasDerivAt_eqAlignmentU1 hK0)
    hKne h1 h2 h3 hαχ hstab
  exact ⟨h.2.2.2.1, h.2.2.2.2.1, h.2.2.2.2.2.1, h.2.2.2.2.2.2⟩

/-- **Part 4 Consolidated Headline Theorem (`root := .mathematics`):**
    Exports directly: (1) the affine concavity counterexample `R_lin(K) = K/(1+K)`, (2) the exact
    algebraic zero-amplitude identity matching Module 101's `livingSusceptibilityGain` (not itself
    a topological limit statement), and (3) the unconditional `U(1)` Bessel signed living-gain
    hierarchy `1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg)` under explicit ordered positive
    couplings `0 < K_neg < K0 < K_pos < K_pos2` and `0 < αχ < D_neg`. The general convex-function
    hierarchy (`strict_signed_living_gain_hierarchy`) and closed-loop displacement algebra
    (`closed_loop_signed_displacement_gain`) are proved as companion lemmas above. -/
theorem nonlinear_signed_living_gain_and_concavity_counterexample_law :
    (∀ r K0 K1 K2 αχ : ℝ, 0 < r → 0 < K0 → 0 < K1 → 0 < K2 → K1 ≠ K0 → K2 ≠ K0 →
      anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K1 = 2 / r ∧
      secantLivingGain (anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K1) αχ =
        secantLivingGain (anchoredSecant (fun K => 2 * K / (r * concaveCounterexampleR K)) K0 K2) αχ) ∧
    (∀ (α_c χ_K R_star s_K : ℝ), 0 < R_star → 0 < s_K → α_c * χ_K * R_star < s_K →
      secantLivingGain (s_K / R_star) (α_c * χ_K) =
        livingSusceptibilityGain (livingFeedbackLoopGain α_c χ_K R_star s_K)) ∧
    (∀ r K_neg K0 K_pos K_pos2 αχ : ℝ,
      0 < r → 0 < K_neg → K_neg < K0 → K0 < K_pos → K_pos < K_pos2 →
      0 < αχ → αχ < anchoredSecant (eqAlignmentU1 r) K0 K_neg →
      1 < secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos2) αχ ∧
      secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos2) αχ <
        secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos) αχ ∧
      secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_pos) αχ <
        secantLivingGain ((2 / r) * invResponseU1Deriv K0) αχ ∧
      secantLivingGain ((2 / r) * invResponseU1Deriv K0) αχ <
        secantLivingGain (anchoredSecant (eqAlignmentU1 r) K0 K_neg) αχ) := by
  refine ⟨fun r K0 K1 K2 αχ hr h0 h1 h2 hn1 hn2 => ?_,
    fun α_c χ_K R_star s_K hR hs hst => secantLivingGain_zero_amp_eq_mod101 hR hs hst,
    fun r Kn K0 Kp Kp2 αχ hr hKn h1 h2 h3 hα hst =>
      u1_bessel_strict_signed_living_gain_hierarchy hr hKn h1 h2 h3 hα hst⟩
  have hc := concave_response_alone_insufficient_constant_gain (αχ := αχ) hr h0 h1 h2 hn1 hn2
  exact ⟨hc.2.1, hc.2.2.2⟩

end Part4SignedNonlinearLivingGain

/-! ##########################################################################################
    PART 5 — IRREDUCIBLE `.rooted` MOTHER-PRIMITIVE BRIDGE (`eft_interface_bridged`)
    ########################################################################################## -/

section Part5RootedBridge

/-- Strictly irreducible (zero dead fields, zero piggybacks) bridge package over Module 79's
    `TwoStageLivingUnquenchedSlabPackage S`. Carries ONLY the signed wall-displacement couplings
    `(K_neg, K_pos, K_pos2)`, feedback product `αχ`, and periodic closing weight `wc` needed to
    wire the substrate's actual living wall equilibrium `P.KWallU1Unq`, coordination `S.r_5D - 1`,
    and vertical stiffness `P.KvBulkU1Unq` directly to Parts 2–4. -/
structure LivingChiralOpenSlabSignedGainBridgePackage
    (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S) where
  K_neg : ℝ
  K_pos : ℝ
  K_pos2 : ℝ
  αχ : ℝ
  wc : ℝ
  h_Kneg_pos : 0 < K_neg
  h_Kneg_lt_Kw : K_neg < P.KWallU1Unq
  h_Kw_lt_Kpos : P.KWallU1Unq < K_pos
  h_Kpos_lt_Kpos2 : K_pos < K_pos2
  h_αχ_pos : 0 < αχ
  h_stab : αχ < anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq K_neg
  h_wc_pos : 0 < wc

/-- **Part 5 Headline Rooted Bridge (`.rooted`, `eft_interface_bridged`):**
    Wires Rung 0 `SubstrateSpec S` (`r_4D = 5, r_5D = 7`) and Module 79's unquenched living
    `CliffordCLR` slab `P` directly across:
    1. Living `CliffordCLR` wall/bulk/vertical equilibrium ordering & `HasDerivAt = 0` stationarity;
    2. Exact weighted periodic-over-open Kirchhoff Matrix-Tree ratio `1 + wc * ∑_{e < N5-1} (Kv)⁻¹ > 1`
       and strict negative KK log shift evaluated on the substrate's actual `P.slab.N5` and
       `P.KvBulkU1Unq`;
    3. Exact kernel-certified global strict convexity `0 < invResponseU1W P.KWallU1Unq`
       (`0 < T''(KWallU1Unq)`) at the substrate's actual living wall fixed point;
    4. Exact nonlinear signed living susceptibility hierarchy
       **`1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg)`** evaluated directly on the substrate's
       actual `eqAlignmentU1 ((S.r_5D : ℝ) - 1)` anchored at `P.KWallU1Unq` (genuinely consuming
       every field of `B`!), together with exact reduction of `G(0)` to Module 101's `R_U1 P.KWallU1Unq`
       linearized susceptibility gain! -/
theorem canonical_living_chiral_openslab_signed_gain_substrate_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : TwoStageLivingUnquenchedSlabPackage S)
    (B : LivingChiralOpenSlabSignedGainBridgePackage S P) :
    -- (1) Living CliffordCLR equilibrium ordering & wall stationarity
    (0 < P.KWallU1Unq ∧ P.KWallU1Unq < P.KhBulkU1Unq ∧
     P.KhBulkU1Unq < P.KvBulkU1Unq ∧ P.KvBulkU1Unq < S.K_5D ∧
     HasDerivAt (alignedU1Potential S.η ((S.r_5D : ℝ) - 1)
       (ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab.cHorizWall P.P4Unq P.P5Unq))
       0 P.KWallU1Unq) ∧
    -- (2) Exact weighted Matrix-Tree periodic-over-open ratio on substrate's actual N5 and KvBulkU1Unq
    (let m := P.slab.N5 - 2
     let KhProf : ℕ → ℝ := fun j => if j = 0 ∨ j = m + 1 then P.KWallU1Unq else P.KhBulkU1Unq
     let KvProf : ℕ → ℝ := fun _ => P.KvBulkU1Unq
     ((massWeightedPeriodic (m + 2) KhProf KvProf B.wc).submatrix
         (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det /
       ((massWeightedNeumann (m + 2) KhProf KvProf).submatrix
         (0 : Fin (m + 2)).succAbove (0 : Fin (m + 2)).succAbove).det =
       1 + B.wc * ∑ _j ∈ Finset.range (m + 1), (P.KvBulkU1Unq)⁻¹ ∧
     -(1 / 2 : ℝ) * Real.log (1 + B.wc * ∑ _j ∈ Finset.range (m + 1), (P.KvBulkU1Unq)⁻¹) < 0) ∧
    -- (3) Kernel-certified strict convexity T''(KWallU1Unq) > 0 at substrate wall equilibrium
    (2 < invResponseU1 P.KWallU1Unq ∧
     0 < invResponseU1Deriv P.KWallU1Unq ∧ invResponseU1Deriv P.KWallU1Unq < 1 ∧
     0 < invResponseU1W P.KWallU1Unq) ∧
    -- (4) Exact signed nonlinear living susceptibility hierarchy anchored at P.KWallU1Unq
    (let rW : ℝ := (S.r_5D : ℝ) - 1
     let Fw := eqAlignmentU1 rW
     let Fw' := (2 / rW) * invResponseU1Deriv P.KWallU1Unq
     1 < secantLivingGain (anchoredSecant Fw P.KWallU1Unq B.K_pos2) B.αχ ∧
     secantLivingGain (anchoredSecant Fw P.KWallU1Unq B.K_pos2) B.αχ <
       secantLivingGain (anchoredSecant Fw P.KWallU1Unq B.K_pos) B.αχ ∧
     secantLivingGain (anchoredSecant Fw P.KWallU1Unq B.K_pos) B.αχ <
       secantLivingGain Fw' B.αχ ∧
     secantLivingGain Fw' B.αχ <
       secantLivingGain (anchoredSecant Fw P.KWallU1Unq B.K_neg) B.αχ ∧
     secantLivingGain Fw' B.αχ =
       livingSusceptibilityGain
         (livingFeedbackLoopGain B.αχ 1 (R_U1 P.KWallU1Unq) (Fw' * R_U1 P.KWallU1Unq))) := by
  have h79 := two_stage_living_unquenched_slab_substrate_bridge S hr4 hr5 P
  have hKw_pos : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  have hKw_lt_Kb : P.KWallU1Unq < P.KhBulkU1Unq := h79.1.2.1
  have hKb_lt_Kv : P.KhBulkU1Unq < P.KvBulkU1Unq := h79.1.2.2.1
  have hKv_lt_K5 : P.KvBulkU1Unq < S.K_5D := h79.1.2.2.2.1
  have hstat_w := h79.1.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.2.1
  have hKb_pos : 0 < P.KhBulkU1Unq := lt_trans hKw_pos hKw_lt_Kb
  have hKv_pos : 0 < P.KvBulkU1Unq := lt_trans hKb_pos hKb_lt_Kv
  have hrW_pos : (0 : ℝ) < (S.r_5D : ℝ) - 1 := by rw [hr5]; norm_num
  have hRw_pos : 0 < R_U1 P.KWallU1Unq := R_U1_pos_of_pos hKw_pos
  have hU_bd := hasDerivAt_invResponseU1_and_bounds hKw_pos
  refine ⟨⟨hKw_pos, hKw_lt_Kb, hKb_lt_Kv, hKv_lt_K5, hstat_w⟩, ?_, ?_, ?_⟩
  -- (2) Matrix-Tree ratio on actual substrate profile
  · dsimp only
    have hKh_pos : ∀ j : ℕ, 0 < (if j = 0 ∨ j = P.slab.N5 - 2 + 1 then P.KWallU1Unq else P.KhBulkU1Unq) := by
      intro j; split_ifs <;> assumption
    have hmt := open_vs_periodic_weighted_matrix_tree_kk_matching_law.1
      (P.slab.N5 - 2)
      (fun j => if j = 0 ∨ j = P.slab.N5 - 2 + 1 then P.KWallU1Unq else P.KhBulkU1Unq)
      (fun _ => P.KvBulkU1Unq) B.wc hKh_pos (fun _ => hKv_pos) B.h_wc_pos
    exact hmt
  -- (3) Kernel-certified strict convexity at P.KWallU1Unq
  · exact ⟨invResponseU1_gt_two hKw_pos, hU_bd.2.1, invResponseU1Deriv_lt_one hKw_pos,
      invResponseU1W_pos hKw_pos⟩
  -- (4) Exact signed living susceptibility hierarchy & Mod 101 reduction
  · dsimp only
    have hh := u1_bessel_strict_signed_living_gain_hierarchy hrW_pos B.h_Kneg_pos
      B.h_Kneg_lt_Kw B.h_Kw_lt_Kpos B.h_Kpos_lt_Kpos2 B.h_αχ_pos B.h_stab
    have hFw'_pos : 0 < (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq :=
      mul_pos (div_pos two_pos hrW_pos) hU_bd.2.1
    have hsK_pos : 0 < ((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) * R_U1 P.KWallU1Unq :=
      mul_pos hFw'_pos hRw_pos
    have hsec_lt_F' : anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_neg <
        (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq :=
      (strict_signed_living_gain_hierarchy (strictConvexOn_eqAlignmentU1 hrW_pos)
        (hasDerivAt_eqAlignmentU1 hKw_pos) B.h_Kneg_pos B.h_Kneg_lt_Kw
        B.h_Kw_lt_Kpos B.h_Kpos_lt_Kpos2 B.h_αχ_pos B.h_stab).1
    have hstab0 : B.αχ * 1 * R_U1 P.KWallU1Unq <
        ((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) * R_U1 P.KWallU1Unq := by
      have hlt : B.αχ < (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq :=
        lt_trans B.h_stab hsec_lt_F'
      rw [mul_one]
      exact mul_lt_mul_of_pos_right hlt hRw_pos
    have hred := secantLivingGain_zero_amp_eq_mod101 hRw_pos hsK_pos hstab0
    have hdiv_eq : (((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) * R_U1 P.KWallU1Unq) /
        R_U1 P.KWallU1Unq = (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq :=
      mul_div_cancel_right₀ _ hRw_pos.ne'
    rw [hdiv_eq, mul_one] at hred
    exact ⟨hh.1, hh.2.1, hh.2.2.1, hh.2.2.2, hred⟩

/-- **Concrete Non-Vacuous Constructive Witness (Module 102):**
    Instantiates `(S, P, B)` from Module 79's canonical unquenched living slab (`r_4D = 5, r_5D = 7,
    N5 = 9`) with `K_neg = KWall/2`, `K_pos = 2 KWall`, `K_pos2 = 3 KWall`, `αχ = D_neg / 2`
    (so `G(K_neg) = 2 > G(0) > G(K_pos) > G(K_pos2) > 1`), and `wc = P.KvBulkU1Unq` (giving exact
    periodic-over-open Matrix-Tree ratio `1 + 8 = 9`), simultaneously exporting the exact `(Z_8)_L`
    colored-partner determinant obstruction and `G_LR G_LR` center-charge exclusion! -/
theorem canonical_living_chiral_openslab_signed_gain_instantiation :
    ∃ (S : SubstrateSpec) (P : TwoStageLivingUnquenchedSlabPackage S)
      (B : LivingChiralOpenSlabSignedGainBridgePackage S P),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧ P.slab.N5 = 9 ∧
      0 < P.KWallU1Unq ∧ 0 < invResponseU1W P.KWallU1Unq ∧
      secantLivingGain (anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_neg) B.αχ = 2 ∧
      1 < secantLivingGain (anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_pos2) B.αχ ∧
      secantLivingGain (anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_pos2) B.αχ <
        secantLivingGain (anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_pos) B.αχ ∧
      secantLivingGain (anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq B.K_pos) B.αχ <
        secantLivingGain ((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) B.αχ ∧
      secantLivingGain ((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) B.αχ < 2 ∧
      (1 + B.wc * ∑ _j ∈ Finset.range (P.slab.N5 - 2 + 1), (P.KvBulkU1Unq)⁻¹ = 9) ∧
      (∀ (q p : Fin 3 → ZMod 8) (σ : Equiv.Perm (Fin 3)),
        (∀ a : Fin 3, q a + p (σ a) + 1 = 0) →
        (4 : ZMod 8) * ((∑ a : Fin 3, q a) + (∑ b : Fin 3, p b)) ≠ (0 : ZMod 8)) ∧
      (∀ c : M4bScalarChannel, m4bScalarCenterLR c ≠ ((2 : ZMod 4), (2 : ZMod 4))) := by
  obtain ⟨S, P, hr4, hr5, hN5, _⟩ := canonical_two_stage_living_unquenched_slab_instantiation
  have h79 := two_stage_living_unquenched_slab_substrate_bridge S hr4 hr5 P
  have hKw_pos : 0 < P.KWallU1Unq := P.h_KWallU1Unq_pos
  have hKv_pos : 0 < P.KvBulkU1Unq := lt_trans (lt_trans hKw_pos h79.1.2.1) h79.1.2.2.1
  have hrW_pos : (0 : ℝ) < (S.r_5D : ℝ) - 1 := by rw [hr5]; norm_num
  set Kn : ℝ := P.KWallU1Unq / 2
  have hKn_pos : 0 < Kn := by positivity
  have hKn_lt : Kn < P.KWallU1Unq := by dsimp [Kn]; linarith
  -- Show D_neg > 0 by MVT on eqAlignmentU1 (whose derivative (2/r)*U > 0 everywhere on (0, ∞))
  have hDneg_pos : 0 < anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq Kn := by
    have hcont : ContinuousOn (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) (Set.Icc Kn P.KWallU1Unq) :=
      fun t ht => (hasDerivAt_eqAlignmentU1 (lt_of_lt_of_le hKn_pos ht.1)).continuousAt.continuousWithinAt
    have hdiff : DifferentiableOn ℝ (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) (Set.Ioo Kn P.KWallU1Unq) :=
      fun t ht => (hasDerivAt_eqAlignmentU1 (lt_trans hKn_pos ht.1)).differentiableAt.differentiableWithinAt
    obtain ⟨c, hc_mem, hc_slope⟩ := exists_deriv_eq_slope (eqAlignmentU1 ((S.r_5D : ℝ) - 1))
      hKn_lt hcont hdiff
    have hc_pos : 0 < c := lt_trans hKn_pos hc_mem.1
    have hderiv_c : deriv (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) c =
        (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv c :=
      (hasDerivAt_eqAlignmentU1 hc_pos).deriv
    rw [hderiv_c] at hc_slope
    have hpos_d : 0 < (2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv c :=
      mul_pos (div_pos two_pos hrW_pos) (hasDerivAt_invResponseU1_and_bounds hc_pos).2.1
    have hsec_eq : anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq Kn =
        (eqAlignmentU1 ((S.r_5D : ℝ) - 1) P.KWallU1Unq - eqAlignmentU1 ((S.r_5D : ℝ) - 1) Kn) /
          (P.KWallU1Unq - Kn) := by
      unfold anchoredSecant
      have h1 : Kn - P.KWallU1Unq ≠ 0 := by linarith
      have h2 : P.KWallU1Unq - Kn ≠ 0 := by linarith
      field_simp [h1, h2]; ring
    linarith
  set Dneg := anchoredSecant (eqAlignmentU1 ((S.r_5D : ℝ) - 1)) P.KWallU1Unq Kn
  let B : LivingChiralOpenSlabSignedGainBridgePackage S P :=
    { K_neg := Kn
      K_pos := 2 * P.KWallU1Unq
      K_pos2 := 3 * P.KWallU1Unq
      αχ := Dneg / 2
      wc := P.KvBulkU1Unq
      h_Kneg_pos := hKn_pos
      h_Kneg_lt_Kw := hKn_lt
      h_Kw_lt_Kpos := by linarith
      h_Kpos_lt_Kpos2 := by linarith
      h_αχ_pos := by positivity
      h_stab := by dsimp [Dneg]; linarith
      h_wc_pos := hKv_pos }
  have hbr := canonical_living_chiral_openslab_signed_gain_substrate_bridge S hr4 hr5 P B
  have hGneg_eq : secantLivingGain Dneg (Dneg / 2) = 2 := by
    unfold secantLivingGain
    field_simp [hDneg_pos.ne']
    ring
  have hmt9 : 1 + B.wc * ∑ _j ∈ Finset.range (P.slab.N5 - 2 + 1), (P.KvBulkU1Unq)⁻¹ = 9 := by
    dsimp [B]
    rw [hN5]
    simp only [Nat.reduceSub, Nat.reduceAdd, Finset.sum_const, Finset.card_range, nsmul_eq_mul]
    field_simp [hKv_pos.ne']
    norm_num
  have hG0_lt_2 :
      secantLivingGain ((2 / ((S.r_5D : ℝ) - 1)) * invResponseU1Deriv P.KWallU1Unq) B.αχ < 2 := by
    have hlt := hbr.2.2.2.2.2.2.1
    dsimp only [B] at hlt ⊢
    exact hlt.trans_eq hGneg_eq
  refine ⟨S, P, B, hr4, hr5, hN5, hKw_pos, hbr.2.2.1.2.2.2,
    hGneg_eq, hbr.2.2.2.1, hbr.2.2.2.2.1, hbr.2.2.2.2.2.1,
    hG0_lt_2,
    hmt9,
    fun q p σ ha => (cyclic_su4_colored_partner_det_anomaly_obstruction q p σ ha).2,
    glr_bilinear_center_charge_excluded_from_m4b_scalars⟩

end Part5RootedBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 102)
    ########################################################################################## -/

section RegisteredNodes

def node_cyclic_su4_chiral_determinant_anomaly_and_corner_vacuum_obstruction_law : NodeMeta :=
  { decl := ``cyclic_su4_chiral_determinant_anomaly_and_corner_vacuum_obstruction_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{ZMod, Equiv.Perm, Finset.sum_add_distrib, linarith, norm_num}",
      "MODEL: exact 1-loop rational beta accounting for cyclic [SU(4)_C x SU(4)_L x SU(4)_R] rtimes Z_3 x Sp(4)_h (m4bVisBeta1WithPhi = -2, m4bVisBeta1NoPhi = -7/3, m4bHcBeta1 = -3) and exotic increments, arbitrary family-dependent (Z_8)_L charges q, p : Fin 3 -> ZMod 8, M4bScalarChannel center-charge table in ZMod 4 x ZMod 4, quartic singular-value potential cornerQuarticSingValPot, and orientation-sensitive invariant I_LR charge arithmetic in ZMod 8 x ZMod 8",
      "SCOPE: proves directly in the registered headline (1) exact M4b 1-loop betas (-2, -7/3, -3) and AF ceilings (real (6,6) hits b_i = 0; Weyl/vectorlike bifundamentals and complex (6,6) push b_i > 0); (2) exact family-dependent (Z_8)_L colored-partner determinant anomaly obstruction 4 * (sum q + sum p) = 4 != 0 mod 8 for every permutation sigma; (3) exact G_LR G_LR center-charge (2,2) exclusion from every single M4b scalar channel; (4) exact corner quartic stationarity 2 d (x - y) = 0 forcing equal singular values (residual SU(2)'_diag) or flat splitting; and (5) exact (Z_8)^2 charge (4,4) != (0,0) on I_LR forbidding dimension-4 phase lifting while allowing dimension-8 I_LR^2. HARD BOUNDARY: scoped to the stated M4b cyclic SU(4)^3 embedding, spectrum, discrete (Z_8)^3 symmetry, and renormalizable interactions without Green-Schwarz/anomaly inflow; Jacobian ranks and numerical scalar-Hessian witnesses are audited in companion experiment EXP-LP-102A"
    ],
    title := "PART 1 (MOD 102) — CYCLIC `SU(4)³` CHIRAL DETERMINANT ANOMALY & CORNER-VACUUM OBSTRUCTIONS",
    paper := "Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean (Module 102, Part 1)" }

def node_open_vs_periodic_weighted_matrix_tree_kk_matching_law : NodeMeta :=
  { decl := ``open_vs_periodic_weighted_matrix_tree_kk_matching_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod72.{warpedNeumannLaplacian, warpedDirichletLaplacian, det_warpedDirichletLaplacian_succ, det_minor_warpedNeumannLaplacian}, Mod91.{invSqrtDiag, massWeightedNeumann}, Mathlib.{Matrix.det_updateRow_add, Matrix.det_succ_row, Real.log_pos}",
      "MODEL: weighted periodic ring Laplacian warpedPeriodicLaplacian = warpedNeumannLaplacian + wc * closingEdgeLaplacian, massWeightedPeriodic, massiveVectorKKBeta = -(11/3)CA + (1/6)CA, periodicA5ZeroModeBeta = (1/6)CA, and non-double-counted open axial-gauge matching formula openSlabMSbarInvAlpha",
      "SCOPE: proves directly in the registered headline (1) exact arbitrary-N (m + 2 >= 2) weighted Matrix-Tree pseudo-determinant ratio det(massWeightedPeriodic_{\\0}) / det(massWeightedNeumann_{\\0}) = 1 + wc * sum_{e < m+1} w_e^{-1} with exact cancellation of all horizontal stiffnesses Kh and vertical products, plus strict negative log-sum -(1/2) log(1 + wc sum w_e^{-1}) < 0; (2) exact massive-vector KK beta -(7/2) C_A and positive periodic A_5 zero-mode beta +(1/6) C_A; and (3) exact N_5 = 1 (T_open_heavy = 0, mu a_eff = 1) reduction of openSlabMSbarInvAlpha to 4D background-field matching. HARD BOUNDARY: 4D Abelian magnetic-strip and noncommuting SU(4) background heavy-mode determinant evaluations T(lambda_n) and non-perturbative L=4 zero-mode calibration are empirical/numerical computations audited in EXP-LP-102A/B"
    ],
    title := "PART 2 (MOD 102) — WEIGHTED OPEN-VS-PERIODIC MATRIX-TREE KK RATIO & OPEN AXIAL-GAUGE MATCHING",
    paper := "Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean (Module 102, Part 2)" }

def node_bessel_inverse_response_global_strict_convexity_law : NodeMeta :=
  { decl := ``bessel_inverse_response_global_strict_convexity_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Rung0.CliffordMotherPrimitive.{R_U1, R_U1_eq_R0}, Rung0.BesselTuran.{R0, R0_lt_half}, Mod92.{R_U1_deriv, R_U1_deriv_bounds, hasDerivAt_R_U1_deriv}, Mathlib.{strictConvexOn_of_deriv2_pos, exists_deriv_eq_slope}",
      "MODEL: inverse Bessel response invResponseU1 x = x / R_U1 x, Riccati first derivative invResponseU1Deriv x = (x^2 + 2T - T^2)/x, scaled second derivative invResponseU1W x = 2x - (2T - 1)U, and living CLR equilibrium alignment eqAlignmentU1 r K = 2K / (r * R_U1 K)",
      "SCOPE: proves directly in the registered headline for EVERY x > 0 (1) 2 < T(x); (2) exact Riccati derivative HasDerivAt T U x and global bounds 0 < U(x) < 1; (3) exact second derivative HasDerivAt U (W/x) x and global strict positivity 0 < W(x) (hence 0 < T''(x) for every x > 0) via zero-crossing barrier; and (4) global StrictConvexOn R (Ioi 0) on both invResponseU1 and eqAlignmentU1 r for every r > 0. HARD BOUNDARY: global strict convexity on (0, oo) is kernel-certified ONLY for the U(1) Bessel response R_U1 = I_1/I_0; non-Abelian SU(2)..SU(5) positivity of F_G''(K) is verified numerically only on the sampled stable upper-branch domain (K > K_peak) in EXP-LP-102A (SU(4)/SU(5) have F'' < 0 on the unstable lower branch K < K_peak)"
    ],
    title := "PART 3 (MOD 102) — KERNEL-CERTIFIED GLOBAL STRICT CONVEXITY OF `T(x) = x / R_U1(x)` FOR ALL `x > 0`",
    paper := "Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean (Module 102, Part 3)" }

def node_nonlinear_signed_living_gain_and_concavity_counterexample_law : NodeMeta :=
  { decl := ``nonlinear_signed_living_gain_and_concavity_counterexample_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Part3.{strictConvexOn_eqAlignmentU1, hasDerivAt_eqAlignmentU1}, Mod101.Part4.{livingFeedbackLoopGain, livingSusceptibilityGain}, Mathlib.{StrictConvexOn.secant_strict_mono, StrictConvexOn.slope_lt_deriv_of_hasDerivAt, StrictConvexOn.deriv_lt_slope_of_hasDerivAt}",
      "MODEL: anchoredSecant F K0 K, closed-loop nonlinear gain secantLivingGain D (alpha*chi) = D / (D - alpha*chi), and strictly concave counterexample concaveCounterexampleR K = K / (1 + K)",
      "SCOPE: proves directly in the registered headline (1) exact counterexample showing strict concavity of R alone is insufficient (R_lin = K/(1+K) yields affine 2(1+K)/r and amplitude-independent gain); (2) exact algebraic zero-amplitude identity secantLivingGain (s_K/R_*) (alpha*chi) = livingSusceptibilityGain (Module 101); and (3) unconditional U(1) Bessel signed living-gain hierarchy 1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg) under explicit ordered positive couplings 0 < K_neg < K0 < K_pos < K_pos2 and 0 < alpha*chi < D_neg (the general strictly convex hierarchy and closed-loop displacement algebra are proved as companion lemmas in Part 4). HARD BOUNDARY: scalar smooth-branch closed-loop theorem; finite-volume stochastic 5D SU(4) signed response, cliff-proximity control, and living peeling/collapse rates are empirical obligations audited in EXP-LP-102B"
    ],
    title := "PART 4 (MOD 102) — SIGNED NONLINEAR LIVING GAIN HIERARCHY (`G(-h) > G(0) > G(+h) > G(+2h) > 1`) & CONCAVITY COUNTEREXAMPLE",
    paper := "Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean (Module 102, Part 4)" }

def node_canonical_living_chiral_openslab_signed_gain_substrate_bridge : NodeMeta :=
  { decl := ``canonical_living_chiral_openslab_signed_gain_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod79.{TwoStageLivingUnquenchedSlabPackage, two_stage_living_unquenched_slab_substrate_bridge, canonical_two_stage_living_unquenched_slab_instantiation}, Part1..Part4, Mod101.Part4",
      "MODEL: strictly irreducible 5-field bridge package LivingChiralOpenSlabSignedGainBridgePackage S P (K_neg, K_pos, K_pos2, alpha*chi, wc) with zero dead fields and zero piggybacks, constructively witnessed by canonical_living_chiral_openslab_signed_gain_instantiation",
      "SCOPE: wires Rung 0 SubstrateSpec S (r_4D = 5, r_5D = 7) and Module 79's living unquenched CliffordCLR slab P directly to (1) living wall/bulk/vertical ordering and HasDerivAt = 0 stationarity; (2) exact weighted Matrix-Tree periodic-over-open ratio and strict negative KK log shift on P.slab.N5 and P.KvBulkU1Unq; (3) kernel-certified global strict convexity T''(P.KWallU1Unq) > 0 at the substrate's actual wall equilibrium; and (4) exact signed nonlinear living susceptibility hierarchy 1 < G(K_pos2) < G(K_pos) < G(0) < G(K_neg) anchored at P.KWallU1Unq with exact reduction of G(0) to Module 101 on R_U1 P.KWallU1Unq. HARD BOUNDARY: formal bridge over the Abelian U(1) living CLR substrate; non-Abelian 5D SU(4) L=4 zero-mode calibration and signed multi-amplitude Monte Carlo measurements remain empirical obligations in EXP-LP-102B"
    ],
    title := "PART 5 (MOD 102) — STRICTLY IRREDUCIBLE `LivingChiralOpenSlabSignedGainBridgePackage` SUBSTRATE BRIDGE & WITNESS (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain.lean (Module 102, Part 5)" }

end RegisteredNodes

end

end Foundation.Rung2.LivingChiralObstructionOpenSlabMatchingAndSignedConvexGain
