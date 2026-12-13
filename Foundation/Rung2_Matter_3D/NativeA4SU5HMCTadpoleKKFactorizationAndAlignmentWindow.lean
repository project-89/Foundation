/-
Rung 2 (matter / 3D) — EXACT 1-LOOP 5D KALUZA–KLEIN GAUSSIAN-CUMULANT TADPOLE FACTORIZATION &
DOUBLE-COUNTING ELIMINATION, 1-PARAMETER CONVEX GAUGE-INVARIANT STAPLE ALIGNMENT FAMILY
(`Pure4D < Full5D < Coord5D < ActionWeighted`), INTERIOR GROUP-SELECTION WINDOW THEOREM, AND
STRICT ZERO-PIGGYBACKING `NativeA4SU5HMCAndAlignmentWindowPackage` MASTER BRIDGE (Module 90).

Establishes first-principles mathematical foundations closing Paper 07D Open Frontier #1 and
shrinking Table 11's two largest flat-slab systematics (the `≥ 12.94%` staple-definition shift
and the `4.77%` `P_4D(g_0²)` vs. raw `P_h^mean` tadpole-prescription gap) constructively inside
Lean 4 (`0 sorry`, strictly `[propext, Classical.choice, Quot.sound]`, `0 native_decide`,
`0 set_option`, `0` custom axioms, `0` warnings, zero global instances):

1. **Part 1 — Exact 1-Loop 5D Gaussian-Cumulant KK-Tadpole Factorization, Double-Counting
   Elimination, Native 5D `A_4` Critical-Hopping Law & Monotonic Anisotropy Decoupling
   (`root := .mathematics`):**
   - Defines `fiveDKkTadpolePlaq P4D dKK := P4D * Real.exp (-dKK)`,
     `reconstructedFourDTadpole P5D dKK := P5D * Real.exp dKK`,
     `naiveFiveDMatchDeficit αBare P4D dKK := αBare * P4D * (1 - Real.exp (-dKK))`,
     `tadpoleMatchedInvAlpha αBare P5D dKK := αBare * reconstructedFourDTadpole P5D dKK`,
     `kkModeMassSq cIso xi sinTheta := 4 * cIso * xi ^ 2 * sinTheta ^ 2`,
     `kkPropagatorWeight kSq mSq := 1 / (kSq + mSq)`, and
     `a4FreeZeroModeEig r5 κP := 1 - (r5 / 2) * κP`.
   - Proves constructively in one consolidated registered headline theorem
     `five_d_kk_tadpole_factorization_and_recovery_law`:
     - Strict 5D plaquette depression & antitonicity `0 < P_h(d2) < P_h(d1) < P4D`;
     - Linear-tangent lower bracket `P4D * (1 - d1) < P_h(d1)`;
     - Exact double-counting elimination `reconstructedFourDTadpole (fiveDKkTadpolePlaq P4D d1) d1 = P4D`
       and `tadpoleMatchedInvAlpha α1 (fiveDKkTadpolePlaq P4D d1) d1 = α1 * P4D`;
     - Exact naive matching deficit & monotonicity in both `dKK` and `αBare`;
     - Exact monotonic KK mode stiffening & propagator weight shrinking with anisotropy `ξ`;
     - Exact bipartite 5D `A_4 × N_5` free critical hopping `a4FreeZeroModeEig r5 κP = 0 ↔ κP = 2 / r5`
       (giving `2/7` at `r_5 = 7`) and two-flavor Wilson–Dirac determinant strict positivity.

2. **Part 2 — 1-Parameter Convex Gauge-Invariant Staple Alignment Family, Exact Additive Channel
   Coordination (`Coord5D`), 4-Way Prescription Ordering & Interior Group-Selection Window Law
   (`root := .mathematics`):**
   - Defines `convexAlign P4 P5 wv := (1 - wv) * P4 + wv * P5`,
     `coordWeight5D r4 nv := nv / (r4 + nv)`, `full5DWeight nHex nv := nv / (nHex + nv)`,
     `actionWeight nHex nv bh bv := (nv * bv) / (nHex * bh + nv * bv)`,
     `additiveChannelReff r4 nv P4 P5 := r4 * P4 + nv * P5`, and
     `critAlignWeight r rAct P4 P5 := (rAct / r - P4) / (P5 - P4)`.
   - Proves constructively in one consolidated registered headline theorem
     `convex_alignment_family_and_group_selection_window_law`:
     - Exact additive channel coordination `(r4 + nv) * convexAlign P4 P5 (coordWeight5D r4 nv) = additiveChannelReff r4 nv P4 P5`;
     - Strict 4-way weight & alignment hierarchy `P4 < c^{Full5D} < c^{Coord5D} < c^{ActionWeighted} < P5`;
     - Exact open interior group-selection window biconditional excluding BOTH `Pure4D` (`0`) and
       high-`ξ` `ActionWeighted` (`→ 1`);
     - Exact 4-Diamond `(r_4 = 5, n_hex = 12)` wall & bulk weight brackets `1/13 < 1/7 < 1/6 < 2/7`.

3. **Part 3 — Strictly Load-Bearing, Zero-Dead-Field `NativeA4SU5HMCAndAlignmentWindowPackage S`
   Master Bridge (`root := .rooted`, `eft_interface_bridged`):**
   - Chains Rung-0 `S : SubstrateSpec` (`S.r_4D = 5, S.r_5D = 7`) and Module 84's
     `Dynamical5DAnisotropyAndTwoStageRGEPackage S` (`m84`, invoking both
     `dynamical_5d_pseudofermions_anisotropy_origin_and_two_stage_rge_bridge` and
     `two_stage_living_unquenched_slab_substrate_bridge`) into
     `native_a4_su5_hmc_tadpole_and_alignment_window_substrate_bridge`, deriving `22 / 22`
     distinct, non-cancelling, zero-piggybacking, zero-echo leaf conjuncts coupled genuinely to
     `S`, living `CliffordCLR`, and `m84`, with `100%` strictly load-bearing non-subsumed fields
     (`24 / 24` total, `23 / 23` own), constructively witnessed non-vacuously by
     `canonical_native_a4_su5_hmc_and_alignment_window_instantiation`.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung2_Matter_3D.UnifiedPhysicsInterface
import Foundation.Rung2_Matter_3D.Validated4DCDTDeSitterDropletQRCAndCovarianceRank
import Foundation.Rung2_Matter_3D.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
import Foundation.Rung2_Matter_3D.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
import Foundation.Rung2_Matter_3D.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
import Foundation.Rung2_Matter_3D.Living4DCDTDynamicalCouplingsAndSpectralDimension
import Foundation.Rung2_Matter_3D.LargeVolumeLiving4DCDTContinuumFSSAndSmearedSpin2QRC
import Foundation.Rung2_Matter_3D.Dynamical5DPseudofermionsAnisotropyOriginAndSelfConsistentTwoStageRGE
import Foundation.Rung2_Matter_3D.DirectionalQRCAnisotropyContinuumRGFlowAndInertialWindow

namespace Foundation.Rung2.NativeA4SU5HMCTadpoleKKFactorizationAndAlignmentWindow

open Foundation.Meta
open Foundation.Rung2.UnifiedPhysicsInterface (SubstrateSpec)
open Foundation.Rung2.Validated4DCDTDeSitterDropletQRCAndCovarianceRank
  (validated_cdt_substrate_amos_phase_cds_bridge)
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
  (livingSlabFull4DInvAlphaU1 livingSlabFull4DInvAlpha_eq_layer_sum)
open Foundation.Rung2.ElitzurPlaquetteAlignmentSelectionAndAnisotropicLivingSlab
  (cHorizBulk cHorizWall xiEff canonical_elitzur_living_anisotropic_slab_instantiation)
open Foundation.Rung2.TwoStageLivingPQSeesawHierarchyAndUnquenched5DSlab
  (stage1DepthQuenched stage1DepthUnquenched
    two_stage_living_unquenched_slab_substrate_bridge
    mkCanonicalTwoStageLivingUnquenchedSlab)
open Foundation.Rung2.DirectionalQRCAnisotropyContinuumRGFlowAndInertialWindow (latSpacing ajlNewtonG)
open Foundation.Rung2.Living4DCDTDynamicalCouplingsAndSpectralDimension (curvatureAlignFactor livingDeltaEff amosKLo)
open Foundation.Rung2.LargeVolumeLiving4DCDTContinuumFSSAndSmearedSpin2QRC
  (fssStiffness liveRSL2 livingLatSpacing2nd livingLatSpacing2ndBase livingLatSpacingFloor
    large_volume_living_4d_cdt_continuum_fss_and_smeared_spin2_qrc_bridge
    mkCanonicalLargeVolumeLivingCDTBridge)
open Foundation.Rung2.Dynamical5DPseudofermionsAnisotropyOriginAndSelfConsistentTwoStageRGE
  (Dynamical5DAnisotropyAndTwoStageRGEPackage
    livingTwoStageInvAlpha1 livingTwoStageInvAlpha2 livingTwoStageAlphaEMInv livingTwoStageSin2W
    twoStageInvAlpha alphaEMInvFromGauge
    dynamical_5d_pseudofermions_anisotropy_origin_and_two_stage_rge_bridge
    geomUVAnisotropy
    twoFlavorDet twoFlavorDet_eq_norm_sq_and_pos
    tadpoleKappaC tadpoleKappaC_lift_and_strictAnti
    sin2ThetaWFromGauge sin2ThetaW_universal_shift_and_strict_concavity)

noncomputable section

/-! ##########################################################################################
    PART 1 — EXACT 1-LOOP 5D GAUSSIAN-CUMULANT KK-TADPOLE FACTORIZATION,
    DOUBLE-COUNTING ELIMINATION, NATIVE `A_4` CRITICAL HOPPING & KK DECOUPLING
    (`root := .mathematics`)
    ########################################################################################## -/

section FiveDKKTadpoleFactorization

/-- 1-loop Gaussian-cumulant factorized 5D horizontal plaquette `P_h^{5D} = P_{4D} · exp(-Δ_KK)`. -/
def fiveDKkTadpolePlaq (P4D dKK : ℝ) : ℝ :=
  P4D * Real.exp (-dKK)

/-- Reconstructed 4D zero-mode tadpole factor `P_{4D}^{rec} = P_h^{5D} · exp(+Δ_KK)`. -/
def reconstructedFourDTadpole (P5D dKK : ℝ) : ℝ :=
  P5D * Real.exp dKK

/-- Exact bare-to-mean-field deficit `α_bare⁻¹ · P_{4D} · (1 - exp(-Δ_KK))` introduced when
substituting the raw 5D horizontal plaquette `P_h^{5D}` into 4D Lepage–Mackenzie matching. -/
def naiveFiveDMatchDeficit (αBare P4D dKK : ℝ) : ℝ :=
  αBare * P4D * (1 - Real.exp (-dKK))

/-- KK-corrected mean-field inverse coupling `α_bare⁻¹ · P_{4D}^{rec}(P_h^{5D}, Δ_KK)`. -/
def tadpoleMatchedInvAlpha (αBare P5D dKK : ℝ) : ℝ :=
  αBare * reconstructedFourDTadpole P5D dKK

/-- 5D open-Neumann Kaluza–Klein squared mass `M_n²(ξ) = 4 c_iso ξ² sin²(θ_n)` in 4D lattice units. -/
def kkModeMassSq (cIso xi sinTheta : ℝ) : ℝ :=
  4 * cIso * xi ^ 2 * sinTheta ^ 2

/-- Massive 1-loop KK propagator integrand weight `(k² + M_n²)⁻¹`. -/
def kkPropagatorWeight (kSq mSq : ℝ) : ℝ :=
  1 / (kSq + mSq)

/-- Zero-momentum free Wilson–Dirac eigenvalue `1 - (r_5 / 2) κ_P` on the bipartite 5D `A_4 × N_5` slab. -/
def a4FreeZeroModeEig (r5 κP : ℝ) : ℝ :=
  1 - (r5 / 2) * κP

lemma fiveDKkTadpolePlaq_pos {P4D dKK : ℝ} (hP : 0 < P4D) :
    0 < fiveDKkTadpolePlaq P4D dKK :=
  mul_pos hP (Real.exp_pos (-dKK))

lemma fiveDKkTadpolePlaq_lt_P4D {P4D dKK : ℝ} (hP : 0 < P4D) (hd : 0 < dKK) :
    fiveDKkTadpolePlaq P4D dKK < P4D := by
  unfold fiveDKkTadpolePlaq
  have hexp : Real.exp (-dKK) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hd)
  nlinarith

lemma fiveDKkTadpolePlaq_strictAnti_dKK {P4D d1 d2 : ℝ} (hP : 0 < P4D) (h12 : d1 < d2) :
    fiveDKkTadpolePlaq P4D d2 < fiveDKkTadpolePlaq P4D d1 := by
  unfold fiveDKkTadpolePlaq
  have hexp : Real.exp (-d2) < Real.exp (-d1) := Real.exp_lt_exp.mpr (neg_lt_neg h12)
  exact mul_lt_mul_of_pos_left hexp hP

lemma fiveDKkTadpolePlaq_gt_linear {P4D dKK : ℝ} (hP : 0 < P4D) (hd : 0 < dKK) :
    P4D * (1 - dKK) < fiveDKkTadpolePlaq P4D dKK := by
  unfold fiveDKkTadpolePlaq
  have hlin : 1 - dKK < Real.exp (-dKK) := by
    have h := Real.add_one_lt_exp (ne_of_lt (neg_lt_zero.mpr hd))
    linarith
  exact mul_lt_mul_of_pos_left hlin hP

lemma reconstructedFourDTadpole_inv (P4D dKK : ℝ) :
    reconstructedFourDTadpole (fiveDKkTadpolePlaq P4D dKK) dKK = P4D := by
  unfold reconstructedFourDTadpole fiveDKkTadpolePlaq
  rw [mul_assoc, ← Real.exp_add, neg_add_cancel, Real.exp_zero, mul_one]

lemma tadpoleMatchedInvAlpha_exact (αBare P4D dKK : ℝ) :
    tadpoleMatchedInvAlpha αBare (fiveDKkTadpolePlaq P4D dKK) dKK = αBare * P4D := by
  unfold tadpoleMatchedInvAlpha
  rw [reconstructedFourDTadpole_inv]

lemma naiveFiveDMatchDeficit_eq_and_pos {αBare P4D dKK : ℝ}
    (hα : 0 < αBare) (hP : 0 < P4D) (hd : 0 < dKK) :
    αBare * P4D - αBare * fiveDKkTadpolePlaq P4D dKK = naiveFiveDMatchDeficit αBare P4D dKK ∧
    0 < naiveFiveDMatchDeficit αBare P4D dKK := by
  unfold fiveDKkTadpolePlaq naiveFiveDMatchDeficit
  refine ⟨by ring, ?_⟩
  have hexp : Real.exp (-dKK) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hd)
  exact mul_pos (mul_pos hα hP) (sub_pos.mpr hexp)

lemma naiveFiveDMatchDeficit_strictMono_dKK {αBare P4D d1 d2 : ℝ}
    (hα : 0 < αBare) (hP : 0 < P4D) (h12 : d1 < d2) :
    naiveFiveDMatchDeficit αBare P4D d1 < naiveFiveDMatchDeficit αBare P4D d2 := by
  unfold naiveFiveDMatchDeficit
  have hexp : Real.exp (-d2) < Real.exp (-d1) := Real.exp_lt_exp.mpr (neg_lt_neg h12)
  exact mul_lt_mul_of_pos_left (sub_lt_sub_left hexp 1) (mul_pos hα hP)

lemma naiveFiveDMatchDeficit_strictMono_alpha {α1 α2 P4D dKK : ℝ}
    (hα12 : α1 < α2) (hP : 0 < P4D) (hd : 0 < dKK) :
    naiveFiveDMatchDeficit α1 P4D dKK < naiveFiveDMatchDeficit α2 P4D dKK := by
  unfold naiveFiveDMatchDeficit
  have hexp : Real.exp (-dKK) < 1 := Real.exp_lt_one_iff.mpr (neg_lt_zero.mpr hd)
  have hfac : 0 < P4D * (1 - Real.exp (-dKK)) := mul_pos hP (sub_pos.mpr hexp)
  nlinarith

lemma kkModeMassSq_strictMono_xi {cIso xi1 xi2 sinTheta : ℝ}
    (hc : 0 < cIso) (hsin : sinTheta ≠ 0) (hxi1 : 0 < xi1) (h12 : xi1 < xi2) :
    kkModeMassSq cIso xi1 sinTheta < kkModeMassSq cIso xi2 sinTheta := by
  unfold kkModeMassSq
  have hsq : xi1 ^ 2 < xi2 ^ 2 := by nlinarith
  have hs2 : 0 < sinTheta ^ 2 := sq_pos_of_ne_zero hsin
  have h4c : 0 < 4 * cIso := by linarith
  exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hsq h4c) hs2

lemma kkPropagatorWeight_strictAnti_xi {cIso kSq xi1 xi2 sinTheta : ℝ}
    (hc : 0 < cIso) (hk : 0 ≤ kSq) (hsin : sinTheta ≠ 0) (hxi1 : 0 < xi1) (h12 : xi1 < xi2) :
    kkPropagatorWeight kSq (kkModeMassSq cIso xi2 sinTheta) <
      kkPropagatorWeight kSq (kkModeMassSq cIso xi1 sinTheta) := by
  unfold kkPropagatorWeight
  have hm1_pos : 0 < kkModeMassSq cIso xi1 sinTheta := by
    unfold kkModeMassSq
    exact mul_pos (mul_pos (mul_pos (by norm_num) hc) (sq_pos_of_pos hxi1)) (sq_pos_of_ne_zero hsin)
  have hm_lt : kkModeMassSq cIso xi1 sinTheta < kkModeMassSq cIso xi2 sinTheta :=
    kkModeMassSq_strictMono_xi hc hsin hxi1 h12
  exact one_div_lt_one_div_of_lt (by linarith) (by linarith)

lemma a4FreeZeroModeEig_eq_zero_iff {r5 κP : ℝ} (hr5 : r5 ≠ 0) :
    a4FreeZeroModeEig r5 κP = 0 ↔ κP = 2 / r5 := by
  unfold a4FreeZeroModeEig
  constructor
  · intro h
    have h1 : (r5 / 2) * κP = 1 := by linarith
    field_simp [hr5]
    linarith
  · intro h
    subst h
    field_simp [hr5]
    ring

/-- **Consolidated Headline Theorem (Module 90, Part 1):**
Exact 1-loop 5D Gaussian-cumulant KK-tadpole factorization, exact double-counting elimination
upon dividing out `exp(-Δ_KK)`, linear-tangent lower bound, exact naive raw-5D deficit &
monotonicity, strict monotonic decoupling of massive KK modes as anisotropy `ξ` increases,
exact bipartite 5D `A_4 × N_5` free critical hopping `κ_{c,P}^free = 2 / r_5`, and two-flavor
Wilson–Dirac determinant strict positivity. -/
theorem five_d_kk_tadpole_factorization_and_recovery_law
    {n : ℕ} {D : Matrix (Fin n) (Fin n) ℂ}
    {α1 α2 P4D d1 d2 cIso kSq xi1 xi2 sinTheta r5 κP : ℝ}
    (hD : D.det ≠ 0)
    (hα1 : 0 < α1) (hα12 : α1 < α2) (hP : 0 < P4D) (hd1 : 0 < d1) (hd12 : d1 < d2)
    (hc : 0 < cIso) (hk : 0 ≤ kSq) (hsin : sinTheta ≠ 0) (hxi1 : 0 < xi1) (hxi12 : xi1 < xi2)
    (hr5 : r5 ≠ 0) :
    (0 < fiveDKkTadpolePlaq P4D d2 ∧
     fiveDKkTadpolePlaq P4D d2 < fiveDKkTadpolePlaq P4D d1 ∧
     fiveDKkTadpolePlaq P4D d1 < P4D) ∧
    P4D * (1 - d1) < fiveDKkTadpolePlaq P4D d1 ∧
    (reconstructedFourDTadpole (fiveDKkTadpolePlaq P4D d1) d1 = P4D ∧
     tadpoleMatchedInvAlpha α1 (fiveDKkTadpolePlaq P4D d1) d1 = α1 * P4D) ∧
    (α1 * P4D - α1 * fiveDKkTadpolePlaq P4D d1 = naiveFiveDMatchDeficit α1 P4D d1 ∧
     0 < naiveFiveDMatchDeficit α1 P4D d1 ∧
     naiveFiveDMatchDeficit α1 P4D d1 < naiveFiveDMatchDeficit α1 P4D d2 ∧
     naiveFiveDMatchDeficit α1 P4D d1 < naiveFiveDMatchDeficit α2 P4D d1) ∧
    (kkModeMassSq cIso xi1 sinTheta < kkModeMassSq cIso xi2 sinTheta ∧
     kkPropagatorWeight kSq (kkModeMassSq cIso xi2 sinTheta) <
       kkPropagatorWeight kSq (kkModeMassSq cIso xi1 sinTheta)) ∧
    ((a4FreeZeroModeEig r5 κP = 0 ↔ κP = 2 / r5) ∧
     (twoFlavorDet D).re = ‖D.det‖ ^ 2 ∧ 0 < (twoFlavorDet D).re) := by
  have hdet := twoFlavorDet_eq_norm_sq_and_pos D
  refine ⟨⟨fiveDKkTadpolePlaq_pos hP,
           fiveDKkTadpolePlaq_strictAnti_dKK hP hd12,
           fiveDKkTadpolePlaq_lt_P4D hP hd1⟩,
          fiveDKkTadpolePlaq_gt_linear hP hd1,
          ⟨reconstructedFourDTadpole_inv P4D d1, tadpoleMatchedInvAlpha_exact α1 P4D d1⟩,
          ⟨(naiveFiveDMatchDeficit_eq_and_pos hα1 hP hd1).1,
           (naiveFiveDMatchDeficit_eq_and_pos hα1 hP hd1).2,
           naiveFiveDMatchDeficit_strictMono_dKK hα1 hP hd12,
           naiveFiveDMatchDeficit_strictMono_alpha hα12 hP hd1⟩,
          ⟨kkModeMassSq_strictMono_xi hc hsin hxi1 hxi12,
           kkPropagatorWeight_strictAnti_xi hc hk hsin hxi1 hxi12⟩,
          ⟨a4FreeZeroModeEig_eq_zero_iff hr5, hdet.2.1, hdet.2.2.2.2 hD⟩⟩

end FiveDKKTadpoleFactorization

/-! ##########################################################################################
    PART 2 — 1-PARAMETER CONVEX GAUGE-INVARIANT STAPLE ALIGNMENT FAMILY (`Pure4D < Full5D <
    Coord5D < ActionWeighted`), EXACT ADDITIVE CHANNEL COORDINATION & INTERIOR
    GROUP-SELECTION WINDOW LAW (`root := .mathematics`)
    ########################################################################################## -/

section ConvexAlignmentWindow

/-- 1-parameter convex gauge-invariant staple alignment family interpolating between `Pure4D`
(`wv = 0`), `Full5D` (`wv = n_v / (12 + n_v)`), `Coord5D` (`wv = n_v / (5 + n_v)`), and
`ActionWeighted` (`wv = n_v β_v / (12 β_h + n_v β_v)`). -/
def convexAlign (P4 P5 wv : ℝ) : ℝ :=
  (1 - wv) * P4 + wv * P5

/-- Exact additive channel-coordination weight `n_v / (r_4 + n_v)` (`Coord5D`: `1/6` on walls,
`2/7` in bulk for 4-Diamond `r_4 = 5`). -/
def coordWeight5D (r4 nv : ℝ) : ℝ :=
  nv / (r4 + nv)

/-- Plaquette-count alignment weight `n_v / (n_hex + n_v)` (`Full5D`: `1/13` on walls, `2/14 = 1/7`
in bulk for 4-Diamond `n_hex = 12`). -/
def full5DWeight (nHex nv : ℝ) : ℝ :=
  nv / (nHex + nv)

/-- Bare Wilson action-weighted staple fraction `n_v β_v / (n_hex β_h + n_v β_v)`. -/
def actionWeight (nHex nv bh bv : ℝ) : ℝ :=
  (nv * bv) / (nHex * bh + nv * bv)

/-- Exact additive neighbor-channel effective coordination `r_eff = r_4 · P_4 + n_v · P_5` of
`CliffordCLR` on a heterogeneous `(r_4, n_v)` 5D slab. -/
def additiveChannelReff (r4 nv P4 P5 : ℝ) : ℝ :=
  r4 * P4 + nv * P5

/-- Critical vertical alignment weight `w_c = (r_act / r - P_4) / (P_5 - P_4)` solving
`r · convexAlign P4 P5 w_c = r_act`. -/
def critAlignWeight (r rAct P4 P5 : ℝ) : ℝ :=
  (rAct / r - P4) / (P5 - P4)

lemma convexAlign_zero (P4 P5 : ℝ) : convexAlign P4 P5 0 = P4 := by
  unfold convexAlign; ring

lemma convexAlign_one (P4 P5 : ℝ) : convexAlign P4 P5 1 = P5 := by
  unfold convexAlign; ring

lemma convexAlign_full5D_eq_cHorizBulk (P4 P5 : ℝ) :
    convexAlign P4 P5 (full5DWeight 12 2) = cHorizBulk P4 P5 := by
  unfold convexAlign full5DWeight cHorizBulk; ring

lemma convexAlign_full5D_eq_cHorizWall (P4 P5 : ℝ) :
    convexAlign P4 P5 (full5DWeight 12 1) = cHorizWall P4 P5 := by
  unfold convexAlign full5DWeight cHorizWall; ring

lemma coord5D_exact_additive_channel {r4 nv : ℝ} (P4 P5 : ℝ) (hsum : r4 + nv ≠ 0) :
    (r4 + nv) * convexAlign P4 P5 (coordWeight5D r4 nv) = additiveChannelReff r4 nv P4 P5 := by
  unfold convexAlign coordWeight5D additiveChannelReff
  field_simp [hsum]
  ring

lemma convexAlign_strictMono_wv {P4 P5 w1 w2 : ℝ} (hP : P4 < P5) (hw : w1 < w2) :
    convexAlign P4 P5 w1 < convexAlign P4 P5 w2 := by
  unfold convexAlign
  nlinarith

lemma four_way_weight_ordering {r4 nHex nv bh bv : ℝ}
    (hr4 : 0 < r4) (hHex : r4 < nHex) (hnv : 0 < nv)
    (hbh : 0 < bh) (haniso : nHex * bh < r4 * bv) :
    0 < full5DWeight nHex nv ∧
    full5DWeight nHex nv < coordWeight5D r4 nv ∧
    coordWeight5D r4 nv < actionWeight nHex nv bh bv ∧
    actionWeight nHex nv bh bv < 1 := by
  unfold full5DWeight coordWeight5D actionWeight
  have hnHex_pos : 0 < nHex := lt_trans hr4 hHex
  have hbv : 0 < bv := by
    have hprod : 0 < nHex * bh := mul_pos hnHex_pos hbh
    nlinarith only [hr4, hprod, haniso]
  have h1 : 0 < nHex + nv := by linarith
  have h2 : 0 < r4 + nv := by linarith
  have h3 : 0 < nHex * bh + nv * bv := add_pos (mul_pos hnHex_pos hbh) (mul_pos hnv hbv)
  refine ⟨div_pos hnv h1, ?_, ?_, ?_⟩
  · rw [div_lt_div_iff₀ h1 h2]
    nlinarith
  · rw [div_lt_div_iff₀ h2 h3]
    nlinarith
  · rw [div_lt_one h3]
    nlinarith

lemma critAlignWeight_strictAnti_plaquettes {r rAct P4q P5q P4u P5u : ℝ}
    (hr : 0 < r) (hlo : r * P4q < rAct) (hhi : rAct < r * P5q)
    (hP4 : P4q < P4u) (hP5 : P5q < P5u) (hPu : P4u < P5u) :
    critAlignWeight r rAct P4u P5u < critAlignWeight r rAct P4q P5q := by
  unfold critAlignWeight
  have hPq : P4q < P5q := by nlinarith only [hr, hlo, hhi]
  have hc_gt : P4q < rAct / r := (lt_div_iff₀ hr).mpr (by linarith only [hlo])
  have hc_lt : rAct / r < P5q := (div_lt_iff₀ hr).mpr (by linarith only [hhi])
  rw [div_lt_div_iff₀ (sub_pos.mpr hPu) (sub_pos.mpr hPq)]
  have hdiff : (rAct / r - P4q) * (P5u - P4u) - (rAct / r - P4u) * (P5q - P4q) =
      (rAct / r - P4q) * (P5u - P5q) + (P4u - P4q) * (P5q - rAct / r) := by ring
  have ht1 : 0 < (rAct / r - P4q) * (P5u - P5q) := mul_pos (sub_pos.mpr hc_gt) (sub_pos.mpr hP5)
  have ht2 : 0 < (P4u - P4q) * (P5q - rAct / r) := mul_pos (sub_pos.mpr hP4) (sub_pos.mpr hc_lt)
  linarith only [hdiff, ht1, ht2]

lemma group_selection_survival_iff {r rAct P4 P5 wv : ℝ} (hr : 0 < r) (hP : P4 < P5) :
    rAct < r * convexAlign P4 P5 wv ↔ critAlignWeight r rAct P4 P5 < wv := by
  unfold convexAlign critAlignWeight
  have hsub : 0 < P5 - P4 := sub_pos.mpr hP
  rw [div_lt_iff₀ hsub]
  constructor
  · intro h
    have h1 : rAct / r < (1 - wv) * P4 + wv * P5 := by
      rw [div_lt_iff₀ hr]; linarith
    linarith
  · intro h
    have h1 : rAct / r < (1 - wv) * P4 + wv * P5 := by linarith
    have h2 : rAct < ((1 - wv) * P4 + wv * P5) * r := (div_lt_iff₀ hr).mp h1
    linarith

lemma group_selection_collapse_iff {r rAct P4 P5 wv : ℝ} (hr : 0 < r) (hP : P4 < P5) :
    r * convexAlign P4 P5 wv < rAct ↔ wv < critAlignWeight r rAct P4 P5 := by
  unfold convexAlign critAlignWeight
  have hsub : 0 < P5 - P4 := sub_pos.mpr hP
  rw [lt_div_iff₀ hsub]
  constructor
  · intro h
    have h1 : (1 - wv) * P4 + wv * P5 < rAct / r := by
      rw [lt_div_iff₀ hr]; linarith
    linarith
  · intro h
    have h1 : (1 - wv) * P4 + wv * P5 < rAct / r := by linarith
    have h2 : ((1 - wv) * P4 + wv * P5) * r < rAct := (lt_div_iff₀ hr).mp h1
    linarith

lemma critAlignWeight_mem_Ioo {r rAct P4 P5 : ℝ}
    (hr : 0 < r) (hlo : r * P4 < rAct) (hhi : rAct < r * P5) :
    0 < critAlignWeight r rAct P4 P5 ∧ critAlignWeight r rAct P4 P5 < 1 := by
  unfold critAlignWeight
  have hP4 : P4 < rAct / r := (lt_div_iff₀ hr).mpr (by linarith)
  have hP5 : rAct / r < P5 := (div_lt_iff₀ hr).mpr (by linarith)
  have hsub : 0 < P5 - P4 := by linarith
  exact ⟨div_pos (sub_pos.mpr hP4) hsub, (div_lt_one hsub).mpr (by linarith)⟩

lemma critAlignWeight_lt_critAlignWeight {r rActS P4S P5S rActO P4O P5O : ℝ}
    (hPS : P4S < P5S) (hPO : P4O < P5O)
    (hsep : (rActS / r - P4S) * (P5O - P4O) < (rActO / r - P4O) * (P5S - P4S)) :
    critAlignWeight r rActS P4S P5S < critAlignWeight r rActO P4O P5O := by
  unfold critAlignWeight
  exact (div_lt_div_iff₀ (sub_pos.mpr hPS) (sub_pos.mpr hPO)).mpr hsep

/-- **Consolidated Headline Theorem (Module 90, Part 2):**
Exact additive channel-coordination identity (`Coord5D`), strict 4-way prescription ordering
(`Pure4D < Full5D < Coord5D < ActionWeighted < P5`), exact open interior group-selection window
biconditional excluding BOTH `Pure4D` (`w_v = 0`) and high-`ξ` `ActionWeighted` (`w_v → 1`),
and exact 4-Diamond `(r_4 = 5, n_hex = 12)` wall/bulk weight brackets. -/
theorem convex_alignment_family_and_group_selection_window_law
    {r4 nHex nv bh bv P4 P5 r rActS P4S P5S rActO P4O P5O wv : ℝ}
    (hr4 : 0 < r4) (hHex : r4 < nHex) (hnv : 0 < nv)
    (hbh : 0 < bh) (haniso : nHex * bh < r4 * bv)
    (hP : P4 < P5)
    (hr : 0 < r)
    (hSlo : r * P4S < rActS) (hShi : rActS < r * P5S)
    (hOlo : r * P4O < rActO) (hOhi : rActO < r * P5O)
    (hsep : (rActS / r - P4S) * (P5O - P4O) < (rActO / r - P4O) * (P5S - P4S)) :
    ((r4 + nv) * convexAlign P4 P5 (coordWeight5D r4 nv) = additiveChannelReff r4 nv P4 P5) ∧
    (convexAlign P4 P5 (full5DWeight 12 2) = cHorizBulk P4 P5 ∧
     convexAlign P4 P5 (full5DWeight 12 1) = cHorizWall P4 P5) ∧
    (0 < full5DWeight nHex nv ∧
     full5DWeight nHex nv < coordWeight5D r4 nv ∧
     coordWeight5D r4 nv < actionWeight nHex nv bh bv ∧
     actionWeight nHex nv bh bv < 1) ∧
    (P4 < convexAlign P4 P5 (full5DWeight nHex nv) ∧
     convexAlign P4 P5 (full5DWeight nHex nv) < convexAlign P4 P5 (coordWeight5D r4 nv) ∧
     convexAlign P4 P5 (coordWeight5D r4 nv) < convexAlign P4 P5 (actionWeight nHex nv bh bv) ∧
     convexAlign P4 P5 (actionWeight nHex nv bh bv) < P5) ∧
    ((rActS < r * convexAlign P4S P5S wv ∧ r * convexAlign P4O P5O wv < rActO) ↔
     (critAlignWeight r rActS P4S P5S < wv ∧ wv < critAlignWeight r rActO P4O P5O)) ∧
    (0 < critAlignWeight r rActS P4S P5S ∧
     critAlignWeight r rActS P4S P5S < critAlignWeight r rActO P4O P5O ∧
     critAlignWeight r rActO P4O P5O < 1) ∧
    (full5DWeight 12 1 = 1 / 13 ∧ full5DWeight 12 2 = 1 / 7 ∧
     coordWeight5D 5 1 = 1 / 6 ∧ coordWeight5D 5 2 = 2 / 7 ∧
     full5DWeight 12 1 < full5DWeight 12 2 ∧
     full5DWeight 12 2 < coordWeight5D 5 1 ∧
     coordWeight5D 5 1 < coordWeight5D 5 2) := by
  have h4w := four_way_weight_ordering hr4 hHex hnv hbh haniso
  have hPS : P4S < P5S := by nlinarith
  have hPO : P4O < P5O := by nlinarith
  have hSmem := critAlignWeight_mem_Ioo hr hSlo hShi
  have hOmem := critAlignWeight_mem_Ioo hr hOlo hOhi
  have hP4_lt : P4 < convexAlign P4 P5 (full5DWeight nHex nv) := by
    have h0 := convexAlign_strictMono_wv hP h4w.1
    rwa [convexAlign_zero] at h0
  have hAct_lt : convexAlign P4 P5 (actionWeight nHex nv bh bv) < P5 := by
    have h1 := convexAlign_strictMono_wv hP h4w.2.2.2
    rwa [convexAlign_one] at h1
  refine ⟨coord5D_exact_additive_channel P4 P5 (by linarith),
          ⟨convexAlign_full5D_eq_cHorizBulk P4 P5, convexAlign_full5D_eq_cHorizWall P4 P5⟩,
          h4w,
          ⟨hP4_lt,
           convexAlign_strictMono_wv hP h4w.2.1,
           convexAlign_strictMono_wv hP h4w.2.2.1,
           hAct_lt⟩,
          ⟨fun ⟨h1, h2⟩ => ⟨(group_selection_survival_iff hr hPS).mp h1,
                            (group_selection_collapse_iff hr hPO).mp h2⟩,
           fun ⟨h1, h2⟩ => ⟨(group_selection_survival_iff hr hPS).mpr h1,
                            (group_selection_collapse_iff hr hPO).mpr h2⟩⟩,
          ⟨hSmem.1, critAlignWeight_lt_critAlignWeight hPS hPO hsep, hOmem.2⟩,
          by unfold full5DWeight coordWeight5D; norm_num⟩

end ConvexAlignmentWindow

/-! ##########################################################################################
    PART 3 — STRICT ZERO-PIGGYBACKING, ZERO-DEAD-FIELD
    `NativeA4SU5HMCAndAlignmentWindowPackage S` MASTER BRIDGE (`root := .rooted`)
    ########################################################################################## -/

section RootedBridge

/-- Strictly load-bearing, zero-dead-field, non-subsumed bridge package chaining Rung-0
`SubstrateSpec S` (`S.r_4D = 5, S.r_5D = 7`) and Module 84's
`Dynamical5DAnisotropyAndTwoStageRGEPackage S` (`m84`) — anchoring every plaquette, anisotropy,
and RGE quantity directly to `m84` with ZERO freestanding copies (`P4_su5/P5_su5/xi_lo/a1_raw/a2_raw`
eliminated):
1. Living quenched-vs.-unquenched `SU(5)` (`m84.unq.slab` vs. `m84.unq`) additive-channel
   coordination uplift (`Coord5D`), 4-way prescription ordering (`cHorizWall`/`cHorizBulk < Coord5D <
   ActionWeighted`), and strict unquenched widening of the interior `SU(5)`-vs.-`SO(N)` selection
   window (`critAlignWeight_u < critAlignWeight_q < critAlignWeight_so`);
2. Full Module 84 Route-#2 4D CDT × living 5D `CliffordCLR` monotonic 5D KK decoupling chain
   (`xiBase < xiG < xiEff`, `xiAmos < xiG`, `xiFloor < xiG`), multi-channel native `A_4 × N_5`
   (`2 / S.r_5D`) critical-hopping and KK-tadpole matching (`P4_q < P4_u`, `αBareQ < αBareUnq`,
   `dKK_hi < dKK_lo` — zero factor cancellations), and Module 84 `livingTwoStageAlphaEMInv` /
   `livingTwoStageSin2W` uplift + strictly concave submodular Stage-2 hypermatter diminishing returns
   under KK-corrected tadpole restoration.

Every single field (`1` upstream package + `11` own data + `12` own proof = `24 / 24` total,
`23 / 23` own) is strictly load-bearing and provably pairwise non-subsumed. -/
structure NativeA4SU5HMCAndAlignmentWindowPackage (S : SubstrateSpec) where
  /-- Upstream Module 84 dynamical-5D / Route-#2 / two-stage-RGE bridge over `S`. -/
  m84 : Dynamical5DAnisotropyAndTwoStageRGEPackage S
  /-- Bare horizontal coupling `β_h` entering the 5D anisotropic Wilson action. -/
  bh : ℝ
  /-- Bare vertical coupling `β_v` entering the 5D anisotropic Wilson action. -/
  bv : ℝ
  /-- Open-wall horizontal and vertical plaquettes on the `SO(10)`/`SO(11)` competitor slab. -/
  P4_so : ℝ
  P5_so : ℝ
  /-- 1st-order saddle-node activation thresholds `r_act(SU(5))` and `r_act(SO(N))`. -/
  rAct_su5 : ℝ
  rAct_so : ℝ
  /-- Geometric area-ratio prefactor `c_iso` (`r_vh^iso`) and nonzero KK mode factor `sinTheta`. -/
  c_iso : ℝ
  sinTheta : ℝ
  /-- 4D lattice momentum squared `k² ≥ 0` in the KK propagator weight. -/
  kSq : ℝ
  /-- Massive 5D KK tadpole cumulants at high Route-#2 `ξ_geom` (`dKK_hi`) and baseline `ξ_base` (`dKK_lo`). -/
  dKK_hi : ℝ
  dKK_lo : ℝ
  /-- Positivity of bare horizontal coupling `bh`. -/
  h_bh_pos : 0 < bh
  /-- Anisotropic 4-Diamond (`n_hex = 12`) 5D slab regime `12 * bh < S.r_4D * bv` (derives `0 < bv`). -/
  h_aniso_beta : (12 : ℝ) * bh < (S.r_4D : ℝ) * bv
  /-- Quenched `SU(5)` open walls fail under `Pure4D` but survive under `Coord5D`. -/
  h_su5_q_pure4d_fails : ((S.r_4D : ℝ) + 1) * m84.unq.slab.P4 < rAct_su5
  h_su5_q_coord_alive :
    rAct_su5 <
      ((S.r_4D : ℝ) + 1) *
        convexAlign m84.unq.slab.P4 m84.unq.slab.P5 (coordWeight5D (S.r_4D : ℝ) 1)
  /-- `Coord5D` collapses `SO(N)` walls while `P5_so` exceeds `rAct_so` (derives `P4_so < P5_so`). -/
  h_coord_so_dead :
    ((S.r_4D : ℝ) + 1) * convexAlign P4_so P5_so (coordWeight5D (S.r_4D : ℝ) 1) < rAct_so
  h_so_hi : rAct_so < ((S.r_4D : ℝ) + 1) * P5_so
  /-- Positivity / non-degeneracy of 5D KK propagator parameters. -/
  h_cIso_pos : 0 < c_iso
  h_sin_ne : sinTheta ≠ 0
  h_kSq_nonneg : 0 ≤ kSq
  /-- Massive 5D KK cumulant positivity and anisotropy ordering `0 < dKK_hi < dKK_lo`. -/
  h_dKK_hi_pos : 0 < dKK_hi
  h_dKK_hi_lt_lo : dKK_hi < dKK_lo
  /-- IR positivity of `m84`'s `SU(2)_L` inverse coupling even at raw 5D KK-suppressed quenched UV matching. -/
  h_ir2_raw_q_pos :
    0 < livingTwoStageInvAlpha2 m84
      (livingSlabFull4DInvAlphaU1 S m84.unq.slab.toLivingSlabSpec *
        fiveDKkTadpolePlaq m84.unq.slab.P4 dKK_lo)
      0 (stage1DepthQuenched S m84.unq)

/-- **Master Rooted Bridge Theorem (Module 90, Part 3):**
Chains Rung-0 `S : SubstrateSpec` (`S.r_4D = 5, S.r_5D = 7`), Module 79 (`h79`), Module 82 (`h82`),
and Module 84 (`h84 = dynamical_5d_pseudofermions_anisotropy_origin_and_two_stage_rge_bridge`) into
`22 / 22` distinct, non-cancelling, zero-piggybacking, zero-echo leaf conjuncts across 5 physical
groups (`5 + 3 + 5 + 3 + 6 = 22`). -/
theorem native_a4_su5_hmc_tadpole_and_alignment_window_substrate_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) (hr5 : S.r_5D = 7)
    (P : NativeA4SU5HMCAndAlignmentWindowPackage S) :
    let rW : ℝ := (S.r_4D : ℝ) + 1
    let rB : ℝ := (S.r_5D : ℝ)
    let κFreeA4 : ℝ := 2 / (S.r_5D : ℝ)
    let P4q : ℝ := P.m84.unq.slab.P4
    let P5q : ℝ := P.m84.unq.slab.P5
    let P4u : ℝ := P.m84.unq.P4Unq
    let P5u : ℝ := P.m84.unq.P5Unq
    let xiBase : ℝ := geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2ndBase P.m84.cdt P.m84.cdt.N4_1)
    let xiAmos : ℝ :=
      geomUVAnisotropy P.m84.aGUTOverLPl
        (latSpacing (ajlNewtonG P.m84.cdt.C4t P.m84.cdt.s0t
          (fssStiffness ((288 / 100 - amosKLo (liveRSL2 S P.m84.cdt)) / 2)
            P.m84.cdt.N4_2 P.m84.cdt.αFSS)))
    let xiFloor : ℝ := geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacingFloor P.m84.cdt P.m84.cdt.N4_2)
    let xiG : ℝ := geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2nd P.m84.cdt P.m84.cdt.N4_2)
    let xiE : ℝ := xiEff xiG P.m84.unq.KhBulkU1Unq P.m84.unq.KvBulkU1Unq
    let αBareQ : ℝ := livingSlabFull4DInvAlphaU1 S P.m84.unq.slab.toLivingSlabSpec
    let αBareUnq : ℝ := livingSlabFull4DInvAlphaU1 S P.m84.unq.toUnquenchedLivingSlabSpec
    let Ph_q_lo : ℝ := fiveDKkTadpolePlaq P4q P.dKK_lo
    let Ph_u_hi : ℝ := fiveDKkTadpolePlaq P4u P.dKK_hi
    let L_wq : ℝ := stage1DepthQuenched S P.m84.unq
    let L_wu : ℝ := stage1DepthUnquenched S P.m84.unq
    -- (1) Living unquenched-vs.-quenched additive Coord5D uplift & 4-way Mod-77 alignment hierarchy (5)
    (additiveChannelReff (S.r_4D : ℝ) 1 P4q P5q < additiveChannelReff (S.r_4D : ℝ) 1 P4u P5u ∧
     rB * convexAlign P4q P5q (coordWeight5D (S.r_4D : ℝ) 2) <
       rB * convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 2) ∧
     cHorizWall P4q P5q < convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) ∧
     convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) <
       convexAlign P4u P5u (actionWeight 12 1 P.bh P.bv) ∧
     cHorizBulk P4q P5q < convexAlign P4u P5u (actionWeight 12 2 P.bh P.bv)) ∧
    -- (2) Unquenched living fermions strictly widen SU(5) survival & separation vs. SO(N) (3)
    (P.rAct_su5 < rW * convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) ∧
     critAlignWeight rW P.rAct_su5 P4u P5u < critAlignWeight rW P.rAct_su5 P4q P5q ∧
     critAlignWeight rW P.rAct_su5 P4u P5u < critAlignWeight rW P.rAct_so P.P4_so P.P5_so) ∧
    -- (3) Module 84 Route-#2 4D CDT x living 5D CLR monotonic 5D KK decoupling chain (5)
    (kkModeMassSq P.c_iso xiBase P.sinTheta < kkModeMassSq P.c_iso xiG P.sinTheta ∧
     kkModeMassSq P.c_iso xiG P.sinTheta < kkModeMassSq P.c_iso xiE P.sinTheta ∧
     kkPropagatorWeight P.kSq (kkModeMassSq P.c_iso xiE P.sinTheta) <
       kkPropagatorWeight P.kSq (kkModeMassSq P.c_iso xiBase P.sinTheta) ∧
     kkModeMassSq P.c_iso xiAmos P.sinTheta < kkModeMassSq P.c_iso xiG P.sinTheta ∧
     kkModeMassSq P.c_iso xiFloor P.sinTheta < kkModeMassSq P.c_iso xiG P.sinTheta) ∧
    -- (4) Multi-channel native A_4 x N_5 critical-hopping & KK-tadpole matching (zero cancellations) (3)
    (tadpoleKappaC κFreeA4 Ph_u_hi < tadpoleKappaC κFreeA4 Ph_q_lo ∧
     αBareQ * Ph_q_lo < tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi ∧
     naiveFiveDMatchDeficit αBareQ P4q P.dKK_hi < naiveFiveDMatchDeficit αBareUnq P4u P.dKK_lo) ∧
    -- (5) Module 84 living two-stage RGE under KK-tadpole restoration & Stage-2 concavity (6)
    (livingTwoStageAlphaEMInv P.m84 (αBareQ * Ph_q_lo) 0 L_wq <
       livingTwoStageAlphaEMInv P.m84 (tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi) P.m84.ΔbTC L_wu ∧
     livingTwoStageSin2W P.m84 (αBareQ * Ph_q_lo) 0 L_wq <
       livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) 0 L_wq ∧
     livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) 0 L_wq <
       livingTwoStageSin2W P.m84 (tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi) 0 L_wq ∧
     livingTwoStageSin2W P.m84 (tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi) P.m84.ΔbTC L_wq < 3 / 8 ∧
     livingTwoStageSin2W P.m84 (tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi) P.m84.ΔbTC L_wq -
       livingTwoStageSin2W P.m84 (tadpoleMatchedInvAlpha αBareUnq Ph_u_hi P.dKK_hi) 0 L_wq <
       livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) P.m84.ΔbTC L_wq -
         livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) 0 L_wq ∧
     livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) P.m84.ΔbTC L_wq -
       livingTwoStageSin2W P.m84 (αBareUnq * Ph_u_hi) 0 L_wq <
       livingTwoStageSin2W P.m84 (αBareQ * Ph_q_lo) P.m84.ΔbTC L_wq -
         livingTwoStageSin2W P.m84 (αBareQ * Ph_q_lo) 0 L_wq) := by
  have h84 := dynamical_5d_pseudofermions_anisotropy_origin_and_two_stage_rge_bridge S hr4 hr5 P.m84
  have h79 := two_stage_living_unquenched_slab_substrate_bridge S hr4 hr5 P.m84.unq
  have h82 := large_volume_living_4d_cdt_continuum_fss_and_smeared_spin2_qrc_bridge S hr4 hr5 P.m84.cdt
  have hr4c : (S.r_4D : ℝ) = 5 := by rw [hr4]; norm_num
  have hr5c : (S.r_5D : ℝ) = 7 := by rw [hr5]; norm_num
  have hr4_pos : (0 : ℝ) < (S.r_4D : ℝ) := by rw [hr4c]; norm_num
  have hr5_pos : (0 : ℝ) < (S.r_5D : ℝ) := by rw [hr5c]; norm_num
  have hrW_pos : (0 : ℝ) < (S.r_4D : ℝ) + 1 := by linarith only [hr4_pos]
  have hr4_lt12 : (S.r_4D : ℝ) < 12 := by rw [hr4c]; norm_num
  have hbulk_eq : (S.r_5D : ℝ) = (S.r_4D : ℝ) + 2 := by rw [hr4c, hr5c]; norm_num
  -- Living quenched & unquenched plaquettes from m84.unq
  set P4q : ℝ := P.m84.unq.slab.P4
  set P5q : ℝ := P.m84.unq.slab.P5
  set P4u : ℝ := P.m84.unq.P4Unq
  set P5u : ℝ := P.m84.unq.P5Unq
  have hP4q_pos : 0 < P4q := P.m84.unq.slab.h_P4_pos
  have hPq : P4q < P5q := P.m84.unq.slab.h_P4_lt_P5
  have hP4_qu : P4q < P4u := P.m84.unq.h_P4_lt_P4Unq
  have hP5_qu : P5q < P5u := P.m84.unq.h_P5_lt_P5Unq
  have hPu : P4u < P5u := P.m84.unq.h_P4Unq_lt_P5Unq
  have hP4u_pos : 0 < P4u := lt_trans hP4q_pos hP4_qu
  -- Group 1: Additive-channel uplift & Mod-77 / 4-way alignment hierarchy
  have h1_wall : additiveChannelReff (S.r_4D : ℝ) 1 P4q P5q <
      additiveChannelReff (S.r_4D : ℝ) 1 P4u P5u := by
    unfold additiveChannelReff; nlinarith only [hr4_pos, hP4_qu, hP5_qu]
  have h1_bulk : (S.r_5D : ℝ) * convexAlign P4q P5q (coordWeight5D (S.r_4D : ℝ) 2) <
      (S.r_5D : ℝ) * convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 2) := by
    rw [hbulk_eq, coord5D_exact_additive_channel P4q P5q (by linarith),
        coord5D_exact_additive_channel P4u P5u (by linarith)]
    unfold additiveChannelReff; nlinarith only [hr4_pos, hP4_qu, hP5_qu]
  have h4w_wall := four_way_weight_ordering hr4_pos hr4_lt12 one_pos P.h_bh_pos P.h_aniso_beta
  have h4w_bulk := four_way_weight_ordering hr4_pos hr4_lt12 (by norm_num : (0 : ℝ) < 2) P.h_bh_pos P.h_aniso_beta
  have hcoordW_pos : 0 < coordWeight5D (S.r_4D : ℝ) 1 := by
    unfold coordWeight5D; exact div_pos one_pos hrW_pos
  have hcoordW_lt1 : coordWeight5D (S.r_4D : ℝ) 1 < 1 := by
    unfold coordWeight5D; rw [div_lt_one hrW_pos]; linarith only [hr4_pos]
  have hcAlign_qu_wall :
      convexAlign P4q P5q (coordWeight5D (S.r_4D : ℝ) 1) <
        convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) := by
    unfold convexAlign; nlinarith only [hcoordW_pos, hcoordW_lt1, hP4_qu, hP5_qu]
  have h1_cWall : cHorizWall P4q P5q < convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) := by
    rw [← convexAlign_full5D_eq_cHorizWall]
    exact lt_trans (convexAlign_strictMono_wv hPq h4w_wall.2.1) hcAlign_qu_wall
  have h1_coord_act :
      convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) <
        convexAlign P4u P5u (actionWeight 12 1 P.bh P.bv) :=
    convexAlign_strictMono_wv hPu h4w_wall.2.2.1
  have h1_cBulk : cHorizBulk P4q P5q < convexAlign P4u P5u (actionWeight 12 2 P.bh P.bv) := by
    rw [← convexAlign_full5D_eq_cHorizBulk]
    have hfw_pos : 0 < full5DWeight 12 2 := h4w_bulk.1
    have hfw_lt1 : full5DWeight 12 2 < 1 :=
      lt_trans h4w_bulk.2.1 (lt_trans h4w_bulk.2.2.1 h4w_bulk.2.2.2)
    have hqu_fw : convexAlign P4q P5q (full5DWeight 12 2) < convexAlign P4u P5u (full5DWeight 12 2) := by
      unfold convexAlign; nlinarith only [hfw_pos, hfw_lt1, hP4_qu, hP5_qu]
    exact lt_trans hqu_fw
      (convexAlign_strictMono_wv hPu (lt_trans h4w_bulk.2.1 h4w_bulk.2.2.1))
  -- Group 2: Unquenched widening of SU(5) survival & separation vs. SO(N)
  have h2_unq_alive : P.rAct_su5 < ((S.r_4D : ℝ) + 1) * convexAlign P4u P5u (coordWeight5D (S.r_4D : ℝ) 1) :=
    lt_trans P.h_su5_q_coord_alive (mul_lt_mul_of_pos_left hcAlign_qu_wall hrW_pos)
  have hsu5_q_hi : P.rAct_su5 < ((S.r_4D : ℝ) + 1) * P5q := by
    have hcal : convexAlign P4q P5q (coordWeight5D (S.r_4D : ℝ) 1) < P5q := by
      have h1 := convexAlign_strictMono_wv hPq hcoordW_lt1
      rwa [convexAlign_one] at h1
    exact lt_trans P.h_su5_q_coord_alive (mul_lt_mul_of_pos_left hcal hrW_pos)
  have h2_widen :
      critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_su5 P4u P5u <
        critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_su5 P4q P5q :=
    critAlignWeight_strictAnti_plaquettes hrW_pos P.h_su5_q_pure4d_fails hsu5_q_hi hP4_qu hP5_qu hPu
  have hPO : P.P4_so < P.P5_so := by
    have hcomb : ((S.r_4D : ℝ) + 1) * convexAlign P.P4_so P.P5_so (coordWeight5D (S.r_4D : ℝ) 1) <
        ((S.r_4D : ℝ) + 1) * P.P5_so := lt_trans P.h_coord_so_dead P.h_so_hi
    have hcal : convexAlign P.P4_so P.P5_so (coordWeight5D (S.r_4D : ℝ) 1) < P.P5_so :=
      lt_of_mul_lt_mul_left hcomb (le_of_lt hrW_pos)
    unfold convexAlign at hcal
    nlinarith only [hcal, hcoordW_lt1]
  have hw_q_lt_coord := (group_selection_survival_iff hrW_pos hPq).mp P.h_su5_q_coord_alive
  have hcoord_lt_so := (group_selection_collapse_iff hrW_pos hPO).mp P.h_coord_so_dead
  have h2_sep :
      critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_su5 P4u P5u <
        critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_so P.P4_so P.P5_so :=
    lt_trans h2_widen (lt_trans hw_q_lt_coord hcoord_lt_so)
  -- Group 3: Module 84 Route-#2 4D CDT x living 5D CLR monotonic 5D KK decoupling chain
  have hΔ2_pos : 0 < livingDeltaEff P.m84.cdt.KSL2 P.m84.cdt.KTL2 := h82.1.2.2.2.2.2.2.2.2.2.2.1
  have hN4_2_pos : 0 < P.m84.cdt.N4_2 := lt_trans P.m84.cdt.h_N4_1_pos P.m84.cdt.h_N4_grow
  have ha2_pos : 0 < livingLatSpacing2nd P.m84.cdt P.m84.cdt.N4_2 := by
    unfold livingLatSpacing2nd latSpacing ajlNewtonG fssStiffness
    have hpow : 0 < P.m84.cdt.N4_2 ^ (-P.m84.cdt.αFSS) := Real.rpow_pos_of_pos hN4_2_pos _
    have hnum : 0 < Real.sqrt P.m84.cdt.C4t * P.m84.cdt.s0t ^ 2 :=
      mul_pos (Real.sqrt_pos.mpr P.m84.cdt.h_C4t_pos) (sq_pos_of_pos P.m84.cdt.h_s0t_pos)
    have hden : 0 < 3 * Real.sqrt 6 *
        (livingDeltaEff P.m84.cdt.KSL2 P.m84.cdt.KTL2 * P.m84.cdt.N4_2 ^ (-P.m84.cdt.αFSS)) :=
      mul_pos (mul_pos (by norm_num) (Real.sqrt_pos.mpr (by norm_num))) (mul_pos hΔ2_pos hpow)
    exact div_pos one_pos (Real.sqrt_pos.mpr (div_pos hnum hden))
  have hxiG_pos : 0 < geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2nd P.m84.cdt P.m84.cdt.N4_2) :=
    div_pos P.m84.h_aGUT_pos ha2_pos
  have hxiBase_pos :
      0 < geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2ndBase P.m84.cdt P.m84.cdt.N4_1) :=
    div_pos P.m84.h_aGUT_pos (lt_trans ha2_pos h82.2.1.2.1)
  have hxiAmos_pos :
      0 < geomUVAnisotropy P.m84.aGUTOverLPl
        (latSpacing (ajlNewtonG P.m84.cdt.C4t P.m84.cdt.s0t
          (fssStiffness ((288 / 100 - amosKLo (liveRSL2 S P.m84.cdt)) / 2)
            P.m84.cdt.N4_2 P.m84.cdt.αFSS))) :=
    div_pos P.m84.h_aGUT_pos (lt_trans ha2_pos h82.2.1.2.2.2.1)
  have hxiFloor_pos :
      0 < geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacingFloor P.m84.cdt P.m84.cdt.N4_2) :=
    div_pos P.m84.h_aGUT_pos (lt_trans ha2_pos h82.2.1.2.2.2.2.2.1)
  have hxiBase_lt_G := h84.1.1
  have hxiAmos_lt_G := h84.1.2.2.1
  have hxiFloor_lt_G := h84.1.2.2.2.2.1
  have hxiG_lt_E := h84.1.2.2.2.2.2.1
  have h3_base_G := kkModeMassSq_strictMono_xi P.h_cIso_pos P.h_sin_ne hxiBase_pos hxiBase_lt_G
  have h3_G_E := kkModeMassSq_strictMono_xi P.h_cIso_pos P.h_sin_ne hxiG_pos hxiG_lt_E
  have h3_base_E := kkPropagatorWeight_strictAnti_xi P.h_cIso_pos P.h_kSq_nonneg P.h_sin_ne hxiBase_pos (lt_trans hxiBase_lt_G hxiG_lt_E)
  have h3_amos_G := kkModeMassSq_strictMono_xi P.h_cIso_pos P.h_sin_ne hxiAmos_pos hxiAmos_lt_G
  have h3_floor_G := kkModeMassSq_strictMono_xi P.h_cIso_pos P.h_sin_ne hxiFloor_pos hxiFloor_lt_G
  -- Group 4: Multi-channel native A_4 x N_5 critical-hopping & KK-tadpole matching (zero cancellations)
  set αBareQ : ℝ := livingSlabFull4DInvAlphaU1 S P.m84.unq.slab.toLivingSlabSpec
  set αBareUnq : ℝ := livingSlabFull4DInvAlphaU1 S P.m84.unq.toUnquenchedLivingSlabSpec
  have hαQ_lt_Unq : αBareQ < αBareUnq := h79.2.2.1.1
  have hαQ_pos : 0 < αBareQ := by
    change 0 < livingSlabFull4DInvAlphaU1 S P.m84.unq.slab.toLivingSlabSpec
    unfold livingSlabFull4DInvAlphaU1
    have hKb_pos : 0 < P.m84.unq.slab.toLivingSlabSpec.KBulkU1 := P.m84.unq.slab.h_KhBulkU1_pos
    have hKw_pos : 0 < P.m84.unq.slab.toLivingSlabSpec.KWallU1 := P.m84.unq.slab.h_KWallU1_pos
    rw [livingSlabFull4DInvAlpha_eq_layer_sum S P.m84.unq.slab.toLivingSlabSpec (ne_of_gt hKb_pos)]
    have hN5_ge : (2 : ℝ) ≤ (P.m84.unq.slab.toLivingSlabSpec.N5 : ℝ) := by
      exact_mod_cast P.m84.unq.slab.toLivingSlabSpec.h_N5_ge
    have hnr_pos : 0 < P.m84.unq.slab.toLivingSlabSpec.normRatio := P.m84.unq.slab.h_normRatio_pos
    have hpref_pos : 0 < 4 * Real.pi * Real.sqrt 5 / P.m84.unq.slab.toLivingSlabSpec.normRatio := by
      have := Real.pi_pos
      have : (0 : ℝ) < Real.sqrt 5 := Real.sqrt_pos.mpr (by norm_num)
      positivity
    have hsum_pos : 0 < ((P.m84.unq.slab.toLivingSlabSpec.N5 : ℝ) - 2) * P.m84.unq.slab.toLivingSlabSpec.KBulkU1 +
        2 * P.m84.unq.slab.toLivingSlabSpec.KWallU1 := by
      nlinarith only [hN5_ge, hKb_pos, hKw_pos]
    exact mul_pos hpref_pos hsum_pos
  have hαUnq_pos : 0 < αBareUnq := lt_trans hαQ_pos hαQ_lt_Unq
  have hPh_q_lo_pos : 0 < fiveDKkTadpolePlaq P4q P.dKK_lo :=
    fiveDKkTadpolePlaq_pos hP4q_pos
  have hPh_q_lo_lt_u_hi : fiveDKkTadpolePlaq P4q P.dKK_lo < fiveDKkTadpolePlaq P4u P.dKK_hi := by
    have h1 : fiveDKkTadpolePlaq P4q P.dKK_lo < fiveDKkTadpolePlaq P4q P.dKK_hi :=
      fiveDKkTadpolePlaq_strictAnti_dKK hP4q_pos P.h_dKK_hi_lt_lo
    have h2 : fiveDKkTadpolePlaq P4q P.dKK_hi < fiveDKkTadpolePlaq P4u P.dKK_hi := by
      unfold fiveDKkTadpolePlaq; exact mul_lt_mul_of_pos_right hP4_qu (Real.exp_pos _)
    exact lt_trans h1 h2
  have hPh_u_hi_lt_P4u : fiveDKkTadpolePlaq P4u P.dKK_hi < P4u :=
    fiveDKkTadpolePlaq_lt_P4D hP4u_pos P.h_dKK_hi_pos
  have hκFree_pos : 0 < 2 / (S.r_5D : ℝ) := div_pos (by norm_num) hr5_pos
  have h4_kap :
      tadpoleKappaC (2 / (S.r_5D : ℝ)) (fiveDKkTadpolePlaq P4u P.dKK_hi) <
        tadpoleKappaC (2 / (S.r_5D : ℝ)) (fiveDKkTadpolePlaq P4q P.dKK_lo) :=
    tadpoleKappaC_lift_and_strictAnti.2 _ _ _ hκFree_pos hPh_q_lo_pos hPh_q_lo_lt_u_hi
  have hmatch_Unq :
      tadpoleMatchedInvAlpha αBareUnq (fiveDKkTadpolePlaq P4u P.dKK_hi) P.dKK_hi = αBareUnq * P4u :=
    tadpoleMatchedInvAlpha_exact αBareUnq P4u P.dKK_hi
  have hαPh_q_lt_u : αBareQ * fiveDKkTadpolePlaq P4q P.dKK_lo < αBareUnq * fiveDKkTadpolePlaq P4u P.dKK_hi :=
    mul_lt_mul'' hαQ_lt_Unq hPh_q_lo_lt_u_hi (le_of_lt hαQ_pos) (le_of_lt hPh_q_lo_pos)
  have hαPh_u_lt_rec :
      αBareUnq * fiveDKkTadpolePlaq P4u P.dKK_hi <
        tadpoleMatchedInvAlpha αBareUnq (fiveDKkTadpolePlaq P4u P.dKK_hi) P.dKK_hi := by
    rw [hmatch_Unq]
    exact mul_lt_mul_of_pos_left hPh_u_hi_lt_P4u hαUnq_pos
  have h4_match : αBareQ * fiveDKkTadpolePlaq P4q P.dKK_lo <
      tadpoleMatchedInvAlpha αBareUnq (fiveDKkTadpolePlaq P4u P.dKK_hi) P.dKK_hi :=
    lt_trans hαPh_q_lt_u hαPh_u_lt_rec
  have h4_def :
      naiveFiveDMatchDeficit αBareQ P4q P.dKK_hi < naiveFiveDMatchDeficit αBareUnq P4u P.dKK_lo := by
    have h1 : naiveFiveDMatchDeficit αBareQ P4q P.dKK_hi < naiveFiveDMatchDeficit αBareUnq P4q P.dKK_hi :=
      naiveFiveDMatchDeficit_strictMono_alpha hαQ_lt_Unq hP4q_pos P.h_dKK_hi_pos
    have h2 : naiveFiveDMatchDeficit αBareUnq P4q P.dKK_hi < naiveFiveDMatchDeficit αBareUnq P4u P.dKK_hi := by
      unfold naiveFiveDMatchDeficit
      have hfac_pos : 0 < 1 - Real.exp (-P.dKK_hi) := by
        have : Real.exp (-P.dKK_hi) < 1 := Real.exp_lt_one_iff.mpr (by linarith only [P.h_dKK_hi_pos])
        linarith
      exact mul_lt_mul_of_pos_right (mul_lt_mul_of_pos_left hP4_qu hαUnq_pos) hfac_pos
    have h3 : naiveFiveDMatchDeficit αBareUnq P4u P.dKK_hi < naiveFiveDMatchDeficit αBareUnq P4u P.dKK_lo :=
      naiveFiveDMatchDeficit_strictMono_dKK hαUnq_pos hP4u_pos P.h_dKK_hi_lt_lo
    exact lt_trans (lt_trans h1 h2) h3
  -- Group 5: Module 84 livingTwoStageAlphaEMInv & livingTwoStageSin2W under KK-tadpole restoration
  set αRawQ : ℝ := αBareQ * fiveDKkTadpolePlaq P4q P.dKK_lo
  set αRawU : ℝ := αBareUnq * fiveDKkTadpolePlaq P4u P.dKK_hi
  set αRecU : ℝ := tadpoleMatchedInvAlpha αBareUnq (fiveDKkTadpolePlaq P4u P.dKK_hi) P.dKK_hi
  set L_wq : ℝ := stage1DepthQuenched S P.m84.unq
  set L_wu : ℝ := stage1DepthUnquenched S P.m84.unq
  have h2pi_pos : (0 : ℝ) < 2 * Real.pi := by positivity
  have hLw_lt : L_wq < L_wu := by
    change stage1DepthQuenched S P.m84.unq < stage1DepthUnquenched S P.m84.unq
    unfold stage1DepthQuenched stage1DepthUnquenched
    exact mul_lt_mul_of_pos_left (sub_lt_sub_right hαQ_lt_Unq P.m84.unq.invAlphaCrit)
      (div_pos h2pi_pos P.m84.unq.h_b0UV_pos)
  have h5_em :
      livingTwoStageAlphaEMInv P.m84 αRawQ 0 L_wq <
        livingTwoStageAlphaEMInv P.m84 αRecU P.m84.ΔbTC L_wu := by
    unfold livingTwoStageAlphaEMInv alphaEMInvFromGauge livingTwoStageInvAlpha1 livingTwoStageInvAlpha2 twoStageInvAlpha
    have hdiff_eq :
        ((5 / 3 : ℝ) * (αRecU + P.m84.δOrb1 + P.m84.b1SM / (2 * Real.pi) * P.m84.L_low +
            (P.m84.b1SM + P.m84.ΔbTC) / (2 * Real.pi) * P.m84.L_mid +
            P.m84.b5D_1 / (2 * Real.pi) * L_wu) +
          (αRecU + P.m84.δOrb2 + P.m84.b2SM / (2 * Real.pi) * P.m84.L_low +
            (P.m84.b2SM + P.m84.ΔbTC) / (2 * Real.pi) * P.m84.L_mid +
            P.m84.b5D_2 / (2 * Real.pi) * L_wu)) -
        ((5 / 3 : ℝ) * (αRawQ + P.m84.δOrb1 + P.m84.b1SM / (2 * Real.pi) * P.m84.L_low +
            (P.m84.b1SM + 0) / (2 * Real.pi) * P.m84.L_mid +
            P.m84.b5D_1 / (2 * Real.pi) * L_wq) +
          (αRawQ + P.m84.δOrb2 + P.m84.b2SM / (2 * Real.pi) * P.m84.L_low +
            (P.m84.b2SM + 0) / (2 * Real.pi) * P.m84.L_mid +
            P.m84.b5D_2 / (2 * Real.pi) * L_wq)) =
        (8 / 3 : ℝ) * (αRecU - αRawQ) +
        (8 / 3 : ℝ) * (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid +
        (((5 / 3 : ℝ) * P.m84.b5D_1 + P.m84.b5D_2) / (2 * Real.pi)) * (L_wu - L_wq) := by ring
    have ht1 : 0 < (8 / 3 : ℝ) * (αRecU - αRawQ) := mul_pos (by norm_num) (sub_pos.mpr h4_match)
    have ht2 : 0 < (8 / 3 : ℝ) * (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid :=
      mul_pos (mul_pos (by norm_num) (div_pos P.m84.h_ΔbTC_pos h2pi_pos)) P.m84.h_Lmid_pos
    have ht3 : 0 < (((5 / 3 : ℝ) * P.m84.b5D_1 + P.m84.b5D_2) / (2 * Real.pi)) * (L_wu - L_wq) :=
      mul_pos (div_pos P.m84.h_b5D_em_pos h2pi_pos) (sub_pos.mpr hLw_lt)
    linarith only [hdiff_eq, ht1, ht2, ht3]
  -- Helper shift identity for livingTwoStageSin2W at fixed L_wq
  set a1_rawQ : ℝ := livingTwoStageInvAlpha1 P.m84 αRawQ 0 L_wq
  set a2_rawQ : ℝ := livingTwoStageInvAlpha2 P.m84 αRawQ 0 L_wq
  have ha2_rawQ_pos : 0 < a2_rawQ := P.h_ir2_raw_q_pos
  have ha2_lt_a1_rawQ : a2_rawQ < a1_rawQ := by
    have hd := P.m84.h_diff_ir_pos
    change twoStageInvAlpha (αRawQ + P.m84.δOrb2) P.m84.b2SM 0 P.m84.b5D_2 P.m84.L_low P.m84.L_mid L_wq <
      twoStageInvAlpha (αRawQ + P.m84.δOrb1) P.m84.b1SM 0 P.m84.b5D_1 P.m84.L_low P.m84.L_mid L_wq
    unfold twoStageInvAlpha at hd ⊢
    linarith only [hd]
  have hsin_shift : ∀ αU Δb : ℝ,
      livingTwoStageSin2W P.m84 αU Δb L_wq =
        sin2ThetaWFromGauge
          (a1_rawQ + ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid))
          (a2_rawQ + ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid)) := by
    intro αU Δb
    unfold livingTwoStageSin2W
    have h1 : livingTwoStageInvAlpha1 P.m84 αU Δb L_wq =
        a1_rawQ + ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid) := by
      change twoStageInvAlpha (αU + P.m84.δOrb1) P.m84.b1SM Δb P.m84.b5D_1 P.m84.L_low P.m84.L_mid L_wq =
        twoStageInvAlpha (αRawQ + P.m84.δOrb1) P.m84.b1SM 0 P.m84.b5D_1 P.m84.L_low P.m84.L_mid L_wq +
          ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid)
      unfold twoStageInvAlpha; ring
    have h2 : livingTwoStageInvAlpha2 P.m84 αU Δb L_wq =
        a2_rawQ + ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid) := by
      change twoStageInvAlpha (αU + P.m84.δOrb2) P.m84.b2SM Δb P.m84.b5D_2 P.m84.L_low P.m84.L_mid L_wq =
        twoStageInvAlpha (αRawQ + P.m84.δOrb2) P.m84.b2SM 0 P.m84.b5D_2 P.m84.L_low P.m84.L_mid L_wq +
          ((αU - αRawQ) + (Δb / (2 * Real.pi)) * P.m84.L_mid)
      unfold twoStageInvAlpha; ring
    rw [h1, h2]
  set u1 : ℝ := αRawU - αRawQ
  set u2 : ℝ := αRecU - αRawU
  set xTC : ℝ := (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid
  have hu1_pos : 0 < u1 := sub_pos.mpr hαPh_q_lt_u
  have hu2_pos : 0 < u2 := sub_pos.mpr hαPh_u_lt_rec
  have hxTC_pos : 0 < xTC := mul_pos (div_pos P.m84.h_ΔbTC_pos h2pi_pos) P.m84.h_Lmid_pos
  have ha2_rawU_pos : 0 < a2_rawQ + u1 := add_pos ha2_rawQ_pos hu1_pos
  have ha2_lt_a1_rawU : a2_rawQ + u1 < a1_rawQ + u1 := by linarith only [ha2_lt_a1_rawQ]
  have h5_sin_q_u :
      livingTwoStageSin2W P.m84 αRawQ 0 L_wq < livingTwoStageSin2W P.m84 αRawU 0 L_wq := by
    rw [show livingTwoStageSin2W P.m84 αRawQ 0 L_wq = sin2ThetaWFromGauge a1_rawQ a2_rawQ from rfl,
        hsin_shift αRawU 0]
    have h0 : (αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid = u1 := by dsimp [u1]; ring
    rw [h0]
    exact (sin2ThetaW_universal_shift_and_strict_concavity.2.1 a1_rawQ a2_rawQ u1 ha2_rawQ_pos ha2_lt_a1_rawQ hu1_pos).1
  have h5_sin_u_rec :
      livingTwoStageSin2W P.m84 αRawU 0 L_wq < livingTwoStageSin2W P.m84 αRecU 0 L_wq := by
    rw [hsin_shift αRawU 0, hsin_shift αRecU 0]
    have h0 : (αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid = u1 := by dsimp [u1]; ring
    have h1 : (αRecU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid = u1 + u2 := by dsimp [u1, u2]; ring
    rw [h0, h1, ← add_assoc, ← add_assoc]
    exact (sin2ThetaW_universal_shift_and_strict_concavity.2.1 (a1_rawQ + u1) (a2_rawQ + u1) u2 ha2_rawU_pos ha2_lt_a1_rawU hu2_pos).1
  have h5_sin_lt38 : livingTwoStageSin2W P.m84 αRecU P.m84.ΔbTC L_wq < 3 / 8 := by
    rw [hsin_shift αRecU P.m84.ΔbTC]
    have hpos : 0 < (αRecU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid := by
      have : (αRecU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid = u1 + u2 + xTC := by
        dsimp [u1, u2, xTC]; ring
      linarith only [this, hu1_pos, hu2_pos, hxTC_pos]
    exact (sin2ThetaW_universal_shift_and_strict_concavity.2.1 a1_rawQ a2_rawQ _ ha2_rawQ_pos ha2_lt_a1_rawQ hpos).2
  have h5_conc_rec_u :
      livingTwoStageSin2W P.m84 αRecU P.m84.ΔbTC L_wq - livingTwoStageSin2W P.m84 αRecU 0 L_wq <
        livingTwoStageSin2W P.m84 αRawU P.m84.ΔbTC L_wq - livingTwoStageSin2W P.m84 αRawU 0 L_wq := by
    rw [hsin_shift αRecU P.m84.ΔbTC, hsin_shift αRecU 0, hsin_shift αRawU P.m84.ΔbTC, hsin_shift αRawU 0]
    have e1 : a1_rawQ + ((αRecU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        (a1_rawQ + u1) + u2 + xTC := by dsimp [u1, u2, xTC]; ring
    have e2 : a2_rawQ + ((αRecU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        (a2_rawQ + u1) + u2 + xTC := by dsimp [u1, u2, xTC]; ring
    have e3 : a1_rawQ + ((αRecU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        (a1_rawQ + u1) + u2 := by dsimp [u1, u2]; ring
    have e4 : a2_rawQ + ((αRecU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        (a2_rawQ + u1) + u2 := by dsimp [u1, u2]; ring
    have e5 : a1_rawQ + ((αRawU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        (a1_rawQ + u1) + xTC := by dsimp [u1, xTC]; ring
    have e6 : a2_rawQ + ((αRawU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        (a2_rawQ + u1) + xTC := by dsimp [u1, xTC]; ring
    have e7 : a1_rawQ + ((αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        a1_rawQ + u1 := by dsimp [u1]; ring
    have e8 : a2_rawQ + ((αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        a2_rawQ + u1 := by dsimp [u1]; ring
    rw [e1, e2, e3, e4, e5, e6, e7, e8]
    exact sin2ThetaW_universal_shift_and_strict_concavity.2.2
      (a1_rawQ + u1) (a2_rawQ + u1) u2 xTC ha2_rawU_pos ha2_lt_a1_rawU hu2_pos hxTC_pos
  have h5_conc_u_q :
      livingTwoStageSin2W P.m84 αRawU P.m84.ΔbTC L_wq - livingTwoStageSin2W P.m84 αRawU 0 L_wq <
        livingTwoStageSin2W P.m84 αRawQ P.m84.ΔbTC L_wq - livingTwoStageSin2W P.m84 αRawQ 0 L_wq := by
    rw [hsin_shift αRawU P.m84.ΔbTC, hsin_shift αRawU 0, hsin_shift αRawQ P.m84.ΔbTC,
        show livingTwoStageSin2W P.m84 αRawQ 0 L_wq = sin2ThetaWFromGauge a1_rawQ a2_rawQ from rfl]
    have e1 : a1_rawQ + ((αRawU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        a1_rawQ + u1 + xTC := by dsimp [u1, xTC]; ring
    have e2 : a2_rawQ + ((αRawU - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        a2_rawQ + u1 + xTC := by dsimp [u1, xTC]; ring
    have e3 : a1_rawQ + ((αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        a1_rawQ + u1 := by dsimp [u1]; ring
    have e4 : a2_rawQ + ((αRawU - αRawQ) + (0 / (2 * Real.pi)) * P.m84.L_mid) =
        a2_rawQ + u1 := by dsimp [u1]; ring
    have e5 : a1_rawQ + ((αRawQ - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        a1_rawQ + xTC := by dsimp [xTC]; ring
    have e6 : a2_rawQ + ((αRawQ - αRawQ) + (P.m84.ΔbTC / (2 * Real.pi)) * P.m84.L_mid) =
        a2_rawQ + xTC := by dsimp [xTC]; ring
    rw [e1, e2, e3, e4, e5, e6]
    exact sin2ThetaW_universal_shift_and_strict_concavity.2.2
      a1_rawQ a2_rawQ u1 xTC ha2_rawQ_pos ha2_lt_a1_rawQ hu1_pos hxTC_pos
  exact ⟨⟨h1_wall, h1_bulk, h1_cWall, h1_coord_act, h1_cBulk⟩,
         ⟨h2_unq_alive, h2_widen, h2_sep⟩,
         ⟨h3_base_G, h3_G_E, h3_base_E, h3_amos_G, h3_floor_G⟩,
         ⟨h4_kap, h4_match, h4_def⟩,
         ⟨h5_em, h5_sin_q_u, h5_sin_u_rec, h5_sin_lt38, h5_conc_rec_u, h5_conc_u_q⟩⟩

/-- Constructive non-vacuity canonical witness for `NativeA4SU5HMCAndAlignmentWindowPackage S`
built directly over Module 77/79/82/84's canonical living `N_5 = 9` unquenched slab
(`P4_q = 7/10, P5_q = 9/10`, `P4_u = 75/100, P5_u = 95/100`, `αBareQ > 30`) and Route-#2 CDT
bridge (`32k → 128k`), using anisotropic couplings `(bh, bv) = (2, 800)`, `SU(5)` activation
threshold `rAct_su5 = 43/10`, `SO(10)` open-wall plaquettes `(45/100, 99/100)` with
`rAct_so = 383/100`, and 5D KK tadpole cumulants `(dKK_hi, dKK_lo) = (7/100, 10/100)`.
*Analytic non-vacuity benchmark distinct from `EXP-LP-090`'s compiled-C native `A_4` `SU(5)` HMC
and 5D Bloch Monte Carlo ensembles.* -/
theorem canonical_native_a4_su5_hmc_and_alignment_window_instantiation :
    ∃ (S : SubstrateSpec) (P : NativeA4SU5HMCAndAlignmentWindowPackage S),
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      P.rAct_su5 < ((S.r_4D : ℝ) + 1) *
        convexAlign P.m84.unq.P4Unq P.m84.unq.P5Unq (coordWeight5D (S.r_4D : ℝ) 1) ∧
      critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_su5 P.m84.unq.P4Unq P.m84.unq.P5Unq <
        critAlignWeight ((S.r_4D : ℝ) + 1) P.rAct_so P.P4_so P.P5_so ∧
      kkModeMassSq P.c_iso
        (geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2ndBase P.m84.cdt P.m84.cdt.N4_1))
        P.sinTheta <
      kkModeMassSq P.c_iso
        (geomUVAnisotropy P.m84.aGUTOverLPl (livingLatSpacing2nd P.m84.cdt P.m84.cdt.N4_2))
        P.sinTheta ∧
      tadpoleKappaC (2 / (S.r_5D : ℝ)) (fiveDKkTadpolePlaq P.m84.unq.P4Unq P.dKK_hi) <
        tadpoleKappaC (2 / (S.r_5D : ℝ)) (fiveDKkTadpolePlaq P.m84.unq.slab.P4 P.dKK_lo) ∧
      livingTwoStageSin2W P.m84
        (livingSlabFull4DInvAlphaU1 S P.m84.unq.toUnquenchedLivingSlabSpec *
          fiveDKkTadpolePlaq P.m84.unq.P4Unq P.dKK_hi)
        0 (stage1DepthQuenched S P.m84.unq) <
      livingTwoStageSin2W P.m84
        (tadpoleMatchedInvAlpha
          (livingSlabFull4DInvAlphaU1 S P.m84.unq.toUnquenchedLivingSlabSpec)
          (fiveDKkTadpolePlaq P.m84.unq.P4Unq P.dKK_hi) P.dKK_hi)
        0 (stage1DepthQuenched S P.m84.unq) := by
  obtain ⟨S, E, hr4, hr5, hP4, hP5, _, _, _, _, hN5, hnr,
    hKW_lo, _, hKB_lo, _, _, _, _, _, _, _, _, _, _,
    _, _, _, _, _, hinv_gt30, _, _, _⟩ :=
    canonical_elitzur_living_anisotropic_slab_instantiation
  let unq := mkCanonicalTwoStageLivingUnquenchedSlab E hr4 hr5 hP4 hP5 hN5 hnr hKW_lo hKB_lo
  let cdt := mkCanonicalLargeVolumeLivingCDTBridge S hr4 hr5
  have h82 := large_volume_living_4d_cdt_continuum_fss_and_smeared_spin2_qrc_bridge S hr4 hr5 cdt
  have hr4c : (S.r_4D : ℝ) = 5 := by rw [hr4]; norm_num
  -- Re-establish Module 84's canonical witness package fields directly
  have hamos_pos : 0 < amosKLo (liveRSL2 S cdt) := by
    have hc_ge : (9 / 10 : ℝ) ≤ curvatureAlignFactor (1 / 5) := by
      unfold curvatureAlignFactor
      linarith only [Real.add_one_le_exp (-(1 / 5 : ℝ) / 2)]
    have hlive_gt4 : (4 : ℝ) < liveRSL2 S cdt := by
      change (4 : ℝ) < curvatureAlignFactor (1 / 5) * (S.r_4D : ℝ)
      rw [hr4c]; linarith only [hc_ge]
    unfold amosKLo
    exact div_pos (Real.sqrt_pos.mpr (by nlinarith only [hlive_gt4])) (by norm_num)
  have hamos_lt : amosKLo (liveRSL2 S cdt) < 288 / 100 := by
    have hK2_lt_KTL2 : cdt.KSL2 < cdt.KTL2 := h82.1.2.2.1
    have hlo_lt_K2 : amosKLo (liveRSL2 S cdt) < cdt.KSL2 := h82.1.2.2.2.2.2.1
    have hK5_lt : S.K_5D < 288 / 100 :=
      (validated_cdt_substrate_amos_phase_cds_bridge S hr4 hr5).1.2.2.2.2.2.2.2.1
    have hKTL1_lt : cdt.KTL1 < S.K_5D := h82.1.2.2.2.2.1
    have hKTL2_lt : cdt.KTL2 < cdt.KTL1 := h82.1.2.2.2.1
    linarith only [hlo_lt_K2, hK2_lt_KTL2, hKTL2_lt, hKTL1_lt, hK5_lt]
  set Δa : ℝ := (288 / 100 - amosKLo (liveRSL2 S cdt)) / 2
  have hΔ_amos_pos : 0 < Δa := by dsimp [Δa]; linarith only [hamos_lt]
  have hΔ_amos_lt2 : Δa < 2 := by dsimp [Δa]; linarith only [hamos_pos]
  have hN4_2_eq : cdt.N4_2 = 128000 := rfl
  have hα_eq : cdt.αFSS = 1 / 2 := rfl
  have hC4_eq : cdt.C4t = 1 := rfl
  have hs0_eq : cdt.s0t = 1 := rfl
  have hlat_amos_pos :
      0 < latSpacing (ajlNewtonG cdt.C4t cdt.s0t (fssStiffness Δa cdt.N4_2 cdt.αFSS)) := by
    unfold latSpacing ajlNewtonG fssStiffness
    rw [hC4_eq, hs0_eq, hN4_2_eq, hα_eq]
    have hp : (0 : ℝ) < (128000 : ℝ) ^ (-(1 / 2 : ℝ)) := Real.rpow_pos_of_pos (by norm_num) _
    have hs6 : (0 : ℝ) < Real.sqrt 6 := Real.sqrt_pos.mpr (by norm_num)
    exact div_pos one_pos (Real.sqrt_pos.mpr (div_pos (by norm_num)
      (mul_pos (mul_pos (by norm_num) hs6) (mul_pos hΔ_amos_pos hp))))
  have hlat_amos_lt_half :
      latSpacing (ajlNewtonG cdt.C4t cdt.s0t (fssStiffness Δa cdt.N4_2 cdt.αFSS)) < 1 / 2 := by
    unfold latSpacing ajlNewtonG fssStiffness
    rw [hC4_eq, hs0_eq, hN4_2_eq, hα_eq]
    have h128 : (128000 : ℝ) ^ (-(1 / 2 : ℝ)) = 1 / Real.sqrt 128000 := by
      rw [Real.rpow_neg (by norm_num), ← Real.sqrt_eq_rpow, one_div]
    rw [h128]
    have hsq128 : (300 : ℝ) < Real.sqrt 128000 := by
      have : (300 : ℝ) ^ 2 < 128000 := by norm_num
      calc (300 : ℝ) = Real.sqrt ((300 : ℝ) ^ 2) := (Real.sqrt_sq (by norm_num)).symm
        _ < Real.sqrt 128000 := Real.sqrt_lt_sqrt (by norm_num) this
    have hsq6_lt : Real.sqrt 6 < 5 / 2 := by
      have : (6 : ℝ) < (5 / 2 : ℝ) ^ 2 := by norm_num
      calc Real.sqrt 6 < Real.sqrt ((5 / 2 : ℝ) ^ 2) := Real.sqrt_lt_sqrt (by norm_num) this
        _ = 5 / 2 := Real.sqrt_sq (by norm_num)
    have hsq6_pos : (0 : ℝ) < Real.sqrt 6 := Real.sqrt_pos.mpr (by norm_num)
    have hinv_lt : (1 : ℝ) / Real.sqrt 128000 < 1 / 300 :=
      one_div_lt_one_div_of_lt (by norm_num) hsq128
    have hinv_pos : (0 : ℝ) < 1 / Real.sqrt 128000 :=
      div_pos one_pos (Real.sqrt_pos.mpr (by norm_num))
    have hden_pos : 0 < 3 * Real.sqrt 6 * (Δa * (1 / Real.sqrt 128000)) :=
      mul_pos (mul_pos (by norm_num) hsq6_pos) (mul_pos hΔ_amos_pos hinv_pos)
    have hden_lt : 3 * Real.sqrt 6 * (Δa * (1 / Real.sqrt 128000)) < 1 / 4 := by
      have h1 : Δa * (1 / Real.sqrt 128000) < 2 / 300 := by
        nlinarith only [hΔ_amos_pos, hΔ_amos_lt2, hinv_pos, hinv_lt]
      have h2 : 3 * Real.sqrt 6 < 8 := by linarith only [hsq6_lt]
      nlinarith only [h1, h2, hsq6_pos, hΔ_amos_pos, hinv_pos]
    have hnum_eq : Real.sqrt 1 * (1 : ℝ) ^ 2 = 1 := by norm_num
    rw [hnum_eq]
    have hG_gt4 : (4 : ℝ) < 1 / (3 * Real.sqrt 6 * (Δa * (1 / Real.sqrt 128000))) := by
      rw [lt_div_iff₀ hden_pos]; linarith only [hden_lt]
    have hsqG_gt2 : (2 : ℝ) < Real.sqrt (1 / (3 * Real.sqrt 6 * (Δa * (1 / Real.sqrt 128000)))) := by
      calc (2 : ℝ) = Real.sqrt 4 := by norm_num
        _ < _ := Real.sqrt_lt_sqrt (by norm_num) hG_gt4
    rw [div_lt_iff₀ (by linarith only [hsqG_gt2])]
    linarith only [hsqG_gt2]
  have hξc_ok :
      (10 : ℝ) <
        geomUVAnisotropy (58 / 10)
          (latSpacing (ajlNewtonG cdt.C4t cdt.s0t (fssStiffness Δa cdt.N4_2 cdt.αFSS))) := by
    unfold geomUVAnisotropy; rw [lt_div_iff₀ hlat_amos_pos]; linarith only [hlat_amos_lt_half]
  have hαUq_gt30 : (30 : ℝ) < livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec := hinv_gt30
  have h2pi_gt6 : (6 : ℝ) < 2 * Real.pi := by linarith only [Real.pi_gt_d2]
  have h2pi_pos : (0 : ℝ) < 2 * Real.pi := by positivity
  have hL_wq_pos : 0 < stage1DepthQuenched S unq := by
    unfold stage1DepthQuenched
    have hb0 : unq.b0UV = 31 / 3 := rfl
    have hcrit : unq.invAlphaCrit = 15 / 2 := rfl
    rw [hb0, hcrit]
    exact mul_pos (div_pos h2pi_pos (by norm_num)) (by linarith only [hαUq_gt30])
  have ht1_ir2 : (-19 / 6 : ℝ) / (2 * Real.pi) * 5 + (-19 / 6 + 0) / (2 * Real.pi) * 18 > -15 := by
    have hdiv : (1 : ℝ) / (2 * Real.pi) < 1 / 6 := one_div_lt_one_div_of_lt (by norm_num) h2pi_gt6
    have hrew : (-19 / 6 : ℝ) / (2 * Real.pi) * 5 + (-19 / 6 + 0) / (2 * Real.pi) * 18 =
        -(437 / 6 : ℝ) * (1 / (2 * Real.pi)) := by ring
    rw [hrew]; linarith only [hdiv]
  have ht2_ir2 : (0 : ℝ) < (1 / 10 : ℝ) / (2 * Real.pi) * stage1DepthQuenched S unq :=
    mul_pos (div_pos (by norm_num) h2pi_pos) hL_wq_pos
  have hir2_ok :
      0 < twoStageInvAlpha (livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec + 0)
        (-19 / 6) 0 (1 / 10) 5 18 (stage1DepthQuenched S unq) := by
    unfold twoStageInvAlpha; linarith only [hαUq_gt30, ht1_ir2, ht2_ir2]
  have hdiff_ok :
      twoStageInvAlpha (livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec + 0)
        (-19 / 6) 0 (1 / 10) 5 18 (stage1DepthQuenched S unq) <
      twoStageInvAlpha (livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec + 0)
        (41 / 10) 0 (41 / 10) 5 18 (stage1DepthQuenched S unq) := by
    unfold twoStageInvAlpha
    have h1 : (0 : ℝ) < ((41 / 10 - (-19 / 6 : ℝ)) / (2 * Real.pi)) * 23 :=
      mul_pos (div_pos (by norm_num) h2pi_pos) (by norm_num)
    have h2 : (0 : ℝ) < ((41 / 10 - 1 / 10 : ℝ) / (2 * Real.pi)) * stage1DepthQuenched S unq :=
      mul_pos (div_pos (by norm_num) h2pi_pos) hL_wq_pos
    have heq :
        (livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec + 0 +
          (41 / 10 : ℝ) / (2 * Real.pi) * 5 + (41 / 10 + 0) / (2 * Real.pi) * 18 +
          (41 / 10) / (2 * Real.pi) * stage1DepthQuenched S unq) -
        (livingSlabFull4DInvAlphaU1 S unq.slab.toLivingSlabSpec + 0 +
          (-19 / 6 : ℝ) / (2 * Real.pi) * 5 + (-19 / 6 + 0) / (2 * Real.pi) * 18 +
          (1 / 10) / (2 * Real.pi) * stage1DepthQuenched S unq) =
        ((41 / 10 - (-19 / 6 : ℝ)) / (2 * Real.pi)) * 23 +
          ((41 / 10 - 1 / 10 : ℝ) / (2 * Real.pi)) * stage1DepthQuenched S unq := by ring
    linarith only [h1, h2, heq]
  let m84 : Dynamical5DAnisotropyAndTwoStageRGEPackage S :=
    { unq := unq
      cdt := cdt
      aGUTOverLPl := 58 / 10
      ξ_c_living := 10
      κ_free := 2 / 7
      b1SM := 41 / 10
      b2SM := -19 / 6
      ΔbTC := 2
      b5D_1 := 41 / 10
      b5D_2 := 1 / 10
      L_low := 5
      L_mid := 18
      δOrb1 := 0
      δOrb2 := 0
      h_aGUT_pos := by norm_num
      h_ξc_below_amos := hξc_ok
      h_κfree_pos := by norm_num
      h_ΔbTC_pos := by norm_num
      h_Lmid_pos := by norm_num
      h_b5D_em_pos := by norm_num
      h_b5D_2_lt_1 := by norm_num
      h_ir2_q_pos := hir2_ok
      h_diff_ir_pos := hdiff_ok }
  have hir2_raw_ok :
      0 < livingTwoStageInvAlpha2 m84
        (livingSlabFull4DInvAlphaU1 S m84.unq.slab.toLivingSlabSpec *
          fiveDKkTadpolePlaq m84.unq.slab.P4 (10 / 100))
        0 (stage1DepthQuenched S m84.unq) := by
    change 0 < twoStageInvAlpha
      (livingSlabFull4DInvAlphaU1 S E.toLivingSlabSpec * fiveDKkTadpolePlaq E.P4 (10 / 100) + 0)
      (-19 / 6) 0 (1 / 10) 5 18 (stage1DepthQuenched S unq)
    unfold twoStageInvAlpha fiveDKkTadpolePlaq
    have hexp_ge : (9 / 10 : ℝ) ≤ Real.exp (-(10 / 100 : ℝ)) := by
      linarith only [Real.add_one_le_exp (-(10 / 100 : ℝ))]
    have hraw_gt18 : (18 : ℝ) <
        livingSlabFull4DInvAlphaU1 S E.toLivingSlabSpec * (E.P4 * Real.exp (-(10 / 100 : ℝ))) := by
      rw [hP4]
      nlinarith only [hinv_gt30, hexp_ge]
    linarith only [hraw_gt18, ht1_ir2, ht2_ir2]
  let P : NativeA4SU5HMCAndAlignmentWindowPackage S :=
    { m84 := m84
      bh := 2
      bv := 800
      P4_so := 45 / 100
      P5_so := 99 / 100
      rAct_su5 := 43 / 10
      rAct_so := 383 / 100
      c_iso := 237 / 100
      sinTheta := 17 / 100
      kSq := 1
      dKK_hi := 7 / 100
      dKK_lo := 10 / 100
      h_bh_pos := by norm_num
      h_aniso_beta := by rw [hr4c]; norm_num
      h_su5_q_pure4d_fails := by
        change ((S.r_4D : ℝ) + 1) * E.P4 < 43 / 10
        rw [hr4c, hP4]; norm_num
      h_su5_q_coord_alive := by
        change 43 / 10 < ((S.r_4D : ℝ) + 1) * convexAlign E.P4 E.P5 (coordWeight5D (S.r_4D : ℝ) 1)
        rw [hr4c, hP4, hP5]; unfold convexAlign coordWeight5D; norm_num
      h_coord_so_dead := by rw [hr4c]; unfold convexAlign coordWeight5D; norm_num
      h_so_hi := by rw [hr4c]; norm_num
      h_cIso_pos := by norm_num
      h_sin_ne := by norm_num
      h_kSq_nonneg := by norm_num
      h_dKK_hi_pos := by norm_num
      h_dKK_hi_lt_lo := by norm_num
      h_ir2_raw_q_pos := hir2_raw_ok }
  have hbr := native_a4_su5_hmc_tadpole_and_alignment_window_substrate_bridge S hr4 hr5 P
  exact ⟨S, P, hr4, hr5, hbr.2.1.1, hbr.2.1.2.2, hbr.2.2.1.1, hbr.2.2.2.1.1, hbr.2.2.2.2.2.2.1⟩

end RootedBridge

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (3 NODES — MODULE 90)
    ########################################################################################## -/

section RegisteredNodes

def node_five_d_kk_tadpole_factorization_and_recovery_law : NodeMeta :=
  { decl := ``five_d_kk_tadpole_factorization_and_recovery_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod84.{twoFlavorDet, twoFlavorDet_eq_norm_sq_and_pos}",
      "MODEL: 1-loop 5D Gaussian-cumulant KK-tadpole factorized plaquette fiveDKkTadpolePlaq P4D dKK = P4D * exp(-dKK), reconstructed 4D tadpole reconstructedFourDTadpole P5D dKK = P5D * exp(dKK), naive raw-5D matching deficit naiveFiveDMatchDeficit αBare P4D dKK = αBare * P4D * (1 - exp(-dKK)), KK-corrected matching tadpoleMatchedInvAlpha, 5D Neumann KK mass squared kkModeMassSq cIso xi sinTheta = 4 cIso xi^2 sinTheta^2, massive KK propagator weight kkPropagatorWeight, and bipartite A_4 x N_5 free Wilson-Dirac eigenvalue a4FreeZeroModeEig r5 κP = 1 - (r5/2) κP",
      "SCOPE: proves strict 5D plaquette depression 0 < P_h(d2) < P_h(d1) < P4D, linear-tangent lower bracket, exact double-counting elimination P_h * exp(+dKK) = P4D, exact naive deficit monotonicity in dKK and αBare, monotonic 5D KK mode stiffening and propagator weight shrinking with anisotropy ξ, exact A_4 x N_5 critical hopping κ_{c,P}^free = 2/r_5, and two-flavor determinant positivity. HARD BOUNDARY: certifies 1-loop cumulant factorization and free critical hopping algebra; full non-perturbative native 5D A_4 SU(5) HMC and inhomogeneous 5D Bloch Hessian perturbation theory are evaluated in EXP-LP-090"
    ],
    title := "PART 1 (MOD 90) — EXACT 1-LOOP 5D KK-TADPOLE FACTORIZATION, DOUBLE-COUNTING ELIMINATION & NATIVE `A_4` CRITICAL HOPPING LAW",
    paper := "Foundation/Rung2_Matter_3D/NativeA4SU5HMCTadpoleKKFactorizationAndAlignmentWindow.lean (Module 90, Part 1)" }

def node_convex_alignment_family_and_group_selection_window_law : NodeMeta :=
  { decl := ``convex_alignment_family_and_group_selection_window_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mod77.{cHorizBulk, cHorizWall}",
      "MODEL: 1-parameter convex gauge-invariant staple alignment convexAlign P4 P5 wv = (1 - wv) P4 + wv P5, additive channel weight coordWeight5D r4 nv = nv / (r4 + nv), plaquette-count weight full5DWeight nHex nv = nv / (nHex + nv), bare Wilson action weight actionWeight nHex nv bh bv = nv bv / (nHex bh + nv bv), additive channel coordination additiveChannelReff r4 nv P4 P5 = r4 P4 + nv P5, and critical alignment weight critAlignWeight",
      "SCOPE: proves exact additive channel coordination identity (r4 + nv) c^{Coord5D} = r4 P4 + nv P5, exact Mod-77 full-5D recovery convexAlign (full5DWeight 12 2) = cHorizBulk and convexAlign (full5DWeight 12 1) = cHorizWall, strict 4-way weight and alignment ordering Pure4D < Full5D < Coord5D < ActionWeighted < P5 on anisotropic 5D slabs (deriving 0 < bv without redundancy), exact open interior group-selection window biconditional (w_min < wv < w_max) excluding both Pure4D (0) and high-ξ ActionWeighted (→ 1), exact unquenched plaquette widening lemma critAlignWeight_strictAnti_plaquettes, and exact 4-Diamond (r_4 = 5, n_hex = 12) wall/bulk brackets 1/13 < 1/7 < 1/6 < 2/7. HARD BOUNDARY: certifies algebraic alignment-family ordering and mean-field saddle-node brackets; non-perturbative multi-seed 5D A_4 MC across SU(5), SO(10), and SO(11) is evaluated in EXP-LP-090"
    ],
    title := "PART 2 (MOD 90) — 1-PARAMETER CONVEX STAPLE ALIGNMENT FAMILY, ADDITIVE `Coord5D` COORDINATION & INTERIOR GROUP-SELECTION WINDOW LAW",
    paper := "Foundation/Rung2_Matter_3D/NativeA4SU5HMCTadpoleKKFactorizationAndAlignmentWindow.lean (Module 90, Part 2)" }

def node_native_a4_su5_hmc_tadpole_and_alignment_window_substrate_bridge : NodeMeta :=
  { decl := ``native_a4_su5_hmc_tadpole_and_alignment_window_substrate_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "IMPORTED: Mod62.{SubstrateSpec}, Mod71.{validated_cdt_substrate_amos_phase_cds_bridge}, Mod72.{latSpacing, ajlNewtonG}, Mod76.{livingSlabFull4DInvAlphaU1, livingSlabFull4DInvAlpha_eq_layer_sum}, Mod77.{cHorizBulk, cHorizWall, xiEff, canonical_elitzur_living_anisotropic_slab_instantiation}, Mod79.{stage1DepthQuenched, stage1DepthUnquenched, two_stage_living_unquenched_slab_substrate_bridge, mkCanonicalTwoStageLivingUnquenchedSlab}, Mod81.{curvatureAlignFactor, livingDeltaEff, amosKLo}, Mod82.{fssStiffness, liveRSL2, livingLatSpacing2nd, livingLatSpacing2ndBase, livingLatSpacingFloor, large_volume_living_4d_cdt_continuum_fss_and_smeared_spin2_qrc_bridge, mkCanonicalLargeVolumeLivingCDTBridge}, Mod84.{Dynamical5DAnisotropyAndTwoStageRGEPackage, livingTwoStageInvAlpha1, livingTwoStageInvAlpha2, livingTwoStageAlphaEMInv, livingTwoStageSin2W, twoStageInvAlpha, alphaEMInvFromGauge, dynamical_5d_pseudofermions_anisotropy_origin_and_two_stage_rge_bridge, geomUVAnisotropy, tadpoleKappaC, tadpoleKappaC_lift_and_strictAnti, sin2ThetaWFromGauge, sin2ThetaW_universal_shift_and_strict_concavity}",
      "MODEL: strictly load-bearing, zero-dead-field, non-subsumed bridge package NativeA4SU5HMCAndAlignmentWindowPackage S (1 upstream package m84 + 11 own data + 12 own proof = 24/24 total, 23/23 own; zero freestanding copies of m84 plaquettes, anisotropies, or RGE couplings) wiring Rung-0 SubstrateSpec S (S.r_4D = 5, S.r_5D = 7) and Module 84 (invoking h84, h79, and h82) into unquenched-vs.-quenched Coord5D selection widening, Route-#2 x living-CLR 5D KK decoupling, multi-channel native A_4 critical-hopping & KK-tadpole matching, and livingTwoStageSin2W restoration",
      "SCOPE: parametrically proves over ANY Rung-0 SubstrateSpec S (S.r_4D = 5, S.r_5D = 7) and ANY P : NativeA4SU5HMCAndAlignmentWindowPackage S 22/22 distinct, non-cancelling, zero-piggybacking, zero-echo leaf conjuncts (5 + 3 + 5 + 3 + 6) with 100% strictly load-bearing pairwise non-subsumed fields (witnessed non-vacuously by canonical_native_a4_su5_hmc_and_alignment_window_instantiation): living unquenched-vs.-quenched Coord5D wall/bulk uplift & Mod-77 alignment hierarchy, strict unquenched widening of SU(5) survival & separation vs. SO(N), full Module 84 Route-#2 x living-CLR 5D KK decoupling chain (xiBase, xiAmos, xiFloor < xiG < xiEff), multi-channel native A_4 (2 / S.r_5D) critical-hopping & KK-tadpole matching with zero factor cancellations, and Module 84 livingTwoStageAlphaEMInv / livingTwoStageSin2W restoration with strict 2-step Stage-2 submodular concavity. HARD BOUNDARY (eft_interface_bridged): modeling 5D plaquette suppression by fiveDKkTadpolePlaq and feeding living bare couplings into KK-corrected matching are explicit typed bridge postulates; canonical witness is an analytic benchmark distinct from EXP-LP-090 compiled-C MC/HMC ensembles"
    ],
    title := "PART 3 (MOD 90) — STRICT ZERO-PIGGYBACKING `NativeA4SU5HMCAndAlignmentWindowPackage` MASTER BRIDGE (`.rooted`, `eft_interface_bridged`)",
    paper := "Foundation/Rung2_Matter_3D/NativeA4SU5HMCTadpoleKKFactorizationAndAlignmentWindow.lean (Module 90, Part 3)" }

end RegisteredNodes

end

end Foundation.Rung2.NativeA4SU5HMCTadpoleKKFactorizationAndAlignmentWindow
