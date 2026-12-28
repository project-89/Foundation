import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw

/-!
# Module 128 (Rung 2.31 / `Target 3C-2` — Two-Stage `Z_T` Fitted-Center Alignment Erasure,
# Step-Level `q̃` Domain Certification, Asymmetric All-Cold Delayed Gain Calibration, Direct
# Production Swap Detailed Balance, & Multi-Volume Living `CliffordCLR` Flow Closure: `EXP-LP-128`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Full Physics Track — Stage 1 Equilibration, Alignment &
Living-Flow Closure):**
In Rung 2.30 (`Module 127 R2` + `EXP-LP-127 R1/R2`, Astra `xhigh` R2 `PASS_WITH_P2 0 P0 / 0 P1`),
Syed-optimal `M = 8` achieved `4/4` `RT ≥ 2` and `4/4` LOO non-wrapping, while revealing three
sharp mechanical lessons:
1. Initializing upper Stage-2 calibration slots Warm allowed pre-melted replicas to swap into slot
   `M - 1` before Cold droplets melted, letting `g_max` drop below the Cold melting spinodal
   (`V3 Cold` softening `0.551`); All-Cold Stage-2 initialization (`cs_cal = [1]*M`) with delayed
   asymmetric gain feedback (`step_down < step_up`) prevents premature spinodal softening;
2. Per-snapshot circular first-harmonic COM alignment left a `4.344`-slice Warm–Cold center offset
   on `V4_12p5k`, inflating pooled variance via `((μ₁ - μ₂)/2)²` and pulling `a/ℓ_Pl` downward;
   two-stage `Z_T` fitted-center alignment erases that pooling artifact identically without altering
   any single-replica physical observable;
3. Endpoint-only `max_qtilde` logging does not bound intermediate Monte Carlo steps, and `ST3`
   should directly exercise the production swap routine rather than an algebraic energy negation.

**Empirical Hypotheses (Tested Separately in `EXP-LP-128`, Distinct from Proved Theorems Below):**
Using All-Cold delayed asymmetric closed-loop `B_TI` calibration (`cs_cal = [1]*M`), preregistered
two-stage `Z_T` fitted-center alignment with full-refit block-jackknife SEs, continuous C99
step-level `max_qtilde` tracking, direct production-swap `ST3B` auditing, and multi-volume Living
`CliffordCLR` (`5k → 12.5k`) relaxation is hypothesized to close `≥ 3/4` fixed-coupling `(2.20, 0.60)`
volumes under unloosened Module 128 qualification (`H3`, `H4`), close Living `6.5k` (`H2C`), and
measure whether the living lattice flows toward a critical boundary or settles at a volume-invariant
interior de Sitter fixed point.

Structure of Module 128 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics`):** Two-stage `Z_T` cyclic-shift invariance of individual replica
   observables, exact erasure of displaced-start pooling variance inflation when centers align
   (`μ₁ = μ₂ ⟹ Var(pool) = (Var₁ + Var₂)/2`), and step-level vs. endpoint-only `max_qtilde`
   certification with a concrete 3-step interior-excursion counterexample.
2. **Part 2 (`.mathematics`):** Asymmetric closed-loop gain monotonicity (`0 < step_dn < step_up`
   yielding faster upward recovery when under-flattened and gentler downward damping when
   over-flattened) plus non-tautological direct two-state Metropolis swap detailed balance for
   arbitrary general forward/backward action sums `(S_before, S_after)`.
3. **Part 3 (`.mathematics`):** Strengthened `continuumPointQualified128` & `livingJointClosure128`
   (adding preregistered post-alignment center-offset tolerance, full-refit block-jackknife SE
   positivity, and continuous step-level `q̃` audit counts without loosening any prior gate) plus
   `livingVolumeFlowStable` and kernel-checked concrete positive non-vacuous witnesses.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`, `r_4D = 5, r_5D = 7`) chaining from
   Module 127 R2 Part 4A.
-/

namespace Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw
open Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw
open Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw
open Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw
open Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw
open Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw
open Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw

noncomputable section

/-! ##########################################################################################
    PART 1: TWO-STAGE `Z_T` FITTED-CENTER ALIGNMENT ERASURE & STEP-LEVEL `q̃` CERTIFICATION
    ########################################################################################## -/

section Part1FittedCenterAlignmentAndStepLevelQtilde

/-- Continuous step-level table-domain certification: EVERY evaluated step `t : Fin N`
(not merely block endpoints) satisfies `q_trace t ≤ Q_max`. -/
def allStepsInsideTableDomain {N : ℕ} (q_trace : Fin N → ℝ) (Q_max : ℝ) : Prop :=
  ∀ t : Fin N, q_trace t ≤ Q_max

/-- Concrete 3-step trajectory `(1, 4, 1)` whose endpoints (`t = 0, 2`) both lie below
`Q_max = 16/5 = 3.2` while its interior step (`t = 1`) exceeds `Q_max`. -/
def endpointBlindTrace3 : Fin 3 → ℝ :=
  fun i => if i = 1 then 4 else 1

private lemma pooledProfile_variance_erasure_when_aligned {T : ℕ} (x p₁ p₂ : Fin T → ℝ)
    (h1 : ∑ i : Fin T, p₁ i = 1) (h2 : ∑ i : Fin T, p₂ i = 1)
    (hμ : profileMean x p₁ = profileMean x p₂) :
    profileVar x (pooledProfile p₁ p₂) = (profileVar x p₁ + profileVar x p₂) / 2 := by
  have h127 := (closed_loop_top_pr_controller_and_bti_quad_tail_law.2.2.2.2.2.2.2.2.2.2.2 x p₁ p₂ h1 h2).2.2
  rw [h127, hμ]
  ring

private lemma pooledProfile_variance_strict_when_displaced {T : ℕ} (x p₁ p₂ : Fin T → ℝ)
    (h1 : ∑ i : Fin T, p₁ i = 1) (h2 : ∑ i : Fin T, p₂ i = 1)
    (hne : profileMean x p₁ ≠ profileMean x p₂) :
    (profileVar x p₁ + profileVar x p₂) / 2 < profileVar x (pooledProfile p₁ p₂) := by
  have h127 := (closed_loop_top_pr_controller_and_bti_quad_tail_law.2.2.2.2.2.2.2.2.2.2.2 x p₁ p₂ h1 h2).2.2
  rw [h127]
  have hd : (profileMean x p₁ - profileMean x p₂) / 2 ≠ 0 := by
    intro h0
    apply hne
    linarith
  have hsq : 0 < ((profileMean x p₁ - profileMean x p₂) / 2) ^ 2 := sq_pos_of_ne_zero hd
  linarith

private lemma endpointBlindTrace3_counterexample :
    endpointBlindTrace3 0 ≤ (16 / 5 : ℝ) ∧
    endpointBlindTrace3 2 ≤ (16 / 5 : ℝ) ∧
    (16 / 5 : ℝ) < endpointBlindTrace3 1 ∧
    ¬ allStepsInsideTableDomain endpointBlindTrace3 (16 / 5 : ℝ) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · simp [endpointBlindTrace3]; norm_num
  · simp [endpointBlindTrace3]; norm_num
  · simp [endpointBlindTrace3]; norm_num
  · intro hall
    have h1 := hall 1
    simp [endpointBlindTrace3] at h1
    norm_num at h1

/-- **Part 1 Headline Theorem (`.mathematics`):**
(1A) Applying arbitrary per-start `Z_T` cyclic center-alignment shifts `s : Fin T` preserves every
single-replica physical shape observable (`totalSliceVolume`, `profileVarianceQ`,
`participationRatioT`, `scaleInvariantQ`, `firstHarmonicNorm`) identically;
(1B) Aligning two unit-mass start profiles to a common center (`μ₁ = μ₂`) erases the pooling
displacement penalty `((μ₁ - μ₂)/2)²` identically (`Var(pool) = (Var₁ + Var₂)/2`), whereas any
residual displacement `μ₁ ≠ μ₂` strictly inflates pooled variance;
(1C) Continuous step-level `q̃ ≤ Q_max` certification covers every intermediate step, whereas
endpoint-only checks admit interior excursions (`endpointBlindTrace3`). -/
theorem fitted_center_alignment_erasure_and_step_level_qtilde_law :
    (∀ {T : ℕ} (s : Fin T) (V : Fin T → ℝ),
      totalSliceVolume (cyclicShiftProfile s V) = totalSliceVolume V ∧
      profileVarianceQ (cyclicShiftProfile s V) = profileVarianceQ V ∧
      participationRatioT (cyclicShiftProfile s V) = participationRatioT V ∧
      scaleInvariantQ (cyclicShiftProfile s V) = scaleInvariantQ V ∧
      firstHarmonicNorm (cyclicShiftProfile s V) = firstHarmonicNorm V) ∧
    (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
      (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
      profileMean x p₁ = profileMean x p₂ →
      profileVar x (pooledProfile p₁ p₂) = (profileVar x p₁ + profileVar x p₂) / 2) ∧
    (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
      (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
      profileMean x p₁ ≠ profileMean x p₂ →
      (profileVar x p₁ + profileVar x p₂) / 2 < profileVar x (pooledProfile p₁ p₂)) ∧
    (∀ {N : ℕ} (q_trace : Fin N → ℝ) (Q_max : ℝ),
      allStepsInsideTableDomain q_trace Q_max → ∀ t : Fin N, q_trace t ≤ Q_max) ∧
    (endpointBlindTrace3 0 ≤ (16 / 5 : ℝ) ∧
     endpointBlindTrace3 2 ≤ (16 / 5 : ℝ) ∧
     (16 / 5 : ℝ) < endpointBlindTrace3 1 ∧
     ¬ allStepsInsideTableDomain endpointBlindTrace3 (16 / 5 : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_, endpointBlindTrace3_counterexample⟩
  · intro T s V
    have h125 := cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law
    have hinv := h125.2.2.1 T (0 : ℝ) s V V
    have hh1 := (h125.2.2.2.1 T s V).2.2.2
    exact ⟨hinv.1, hinv.2.1, hinv.2.2.1, hinv.2.2.2.1, hh1⟩
  · intro T x p₁ p₂ h1 h2 hμ
    exact pooledProfile_variance_erasure_when_aligned x p₁ p₂ h1 h2 hμ
  · intro T x p₁ p₂ h1 h2 hne
    exact pooledProfile_variance_strict_when_displaced x p₁ p₂ h1 h2 hne
  · intro N q_trace Q_max hall t
    exact hall t

end Part1FittedCenterAlignmentAndStepLevelQtilde

/-! ##########################################################################################
    PART 2: ASYMMETRIC ALL-COLD GAIN CALIBRATION & DIRECT PRODUCTION SWAP DETAILED BALANCE
    ########################################################################################## -/

section Part2AsymmetricAllColdGainAndDirectSwapDB

/-- Direct two-state Metropolis swap acceptance probability for general total action before swap
`S_before` and after swap `S_after`: `P_acc(before → after) = min 1 (exp(-(S_after - S_before)))`. -/
def directSwapMetropolis (S_before S_after : ℝ) : ℝ :=
  min 1 (Real.exp (-(S_after - S_before)))

private lemma asymmetric_gain_underflat_ordering
    (g q_obs q_tgt step_dn step_up : ℝ)
    (hg : 0 < g) (hq : 0 < q_tgt) (hgt : q_tgt < q_obs)
    (hdn : 0 < step_dn) (hlt : step_dn < step_up) :
    g < closedLoopGainUpdate g q_obs q_tgt step_dn ∧
    closedLoopGainUpdate g q_obs q_tgt step_dn < closedLoopGainUpdate g q_obs q_tgt step_up := by
  unfold closedLoopGainUpdate
  have hr : 1 < q_obs / q_tgt := (one_lt_div hq).2 hgt
  have hp1 : 1 < (q_obs / q_tgt) ^ step_dn := Real.one_lt_rpow hr hdn
  have hp2 : (q_obs / q_tgt) ^ step_dn < (q_obs / q_tgt) ^ step_up :=
    Real.rpow_lt_rpow_of_exponent_lt hr hlt
  exact ⟨by nlinarith, by nlinarith⟩

private lemma asymmetric_gain_overflat_ordering
    (g q_obs q_tgt step_dn step_up : ℝ)
    (hg : 0 < g) (hobs : 0 < q_obs) (hltq : q_obs < q_tgt)
    (hdn : 0 < step_dn) (hlt : step_dn < step_up) :
    closedLoopGainUpdate g q_obs q_tgt step_up < closedLoopGainUpdate g q_obs q_tgt step_dn ∧
    closedLoopGainUpdate g q_obs q_tgt step_dn < g := by
  unfold closedLoopGainUpdate
  have hq : 0 < q_tgt := lt_trans hobs hltq
  have hr0 : 0 < q_obs / q_tgt := div_pos hobs hq
  have hr1 : q_obs / q_tgt < 1 := (div_lt_one hq).2 hltq
  have hp1 : (q_obs / q_tgt) ^ step_dn < 1 := Real.rpow_lt_one (le_of_lt hr0) hr1 hdn
  have hp2 : (q_obs / q_tgt) ^ step_up < (q_obs / q_tgt) ^ step_dn :=
    Real.rpow_lt_rpow_of_exponent_gt hr0 hr1 hlt
  exact ⟨by nlinarith, by nlinarith⟩

private lemma directSwapMetropolis_bounds (S_before S_after : ℝ) :
    0 < directSwapMetropolis S_before S_after ∧ directSwapMetropolis S_before S_after ≤ 1 := by
  unfold directSwapMetropolis
  constructor
  · exact lt_min (by norm_num) (Real.exp_pos _)
  · exact min_le_left _ _

private lemma directSwapMetropolis_detailed_balance (S_before S_after : ℝ) :
    Real.exp (-S_before) * directSwapMetropolis S_before S_after =
      Real.exp (-S_after) * directSwapMetropolis S_after S_before := by
  unfold directSwapMetropolis
  by_cases h : S_after ≤ S_before
  · have hge : 1 ≤ Real.exp (-(S_after - S_before)) :=
      Real.one_le_exp (by linarith)
    have hle : Real.exp (-(S_before - S_after)) ≤ 1 :=
      Real.exp_le_one_iff.mpr (by linarith)
    rw [min_eq_left hge, min_eq_right hle, mul_one, ← Real.exp_add]
    congr 1
    ring
  · have hlt : S_before < S_after := lt_of_not_ge h
    have hle : Real.exp (-(S_after - S_before)) ≤ 1 :=
      Real.exp_le_one_iff.mpr (by linarith)
    have hge : 1 ≤ Real.exp (-(S_before - S_after)) :=
      Real.one_le_exp (by linarith)
    rw [min_eq_right hle, min_eq_left hge, mul_one, ← Real.exp_add]
    congr 1
    ring

/-- **Part 2 Headline Theorem (`.mathematics`):**
(2A) Exact asymmetric closed-loop gain ordering (`0 < step_dn < step_up`): stronger upward gain
recovery when under-flattened (preventing Cold spinodal stall) and gentler downward damping when
over-flattened (preventing premature top softening), plus bounded clamp preservation;
(2B) Non-tautological direct two-state Metropolis swap detailed balance for arbitrary general
forward/backward total actions `(S_before, S_after)` matching live `ST3B` production-swap audits. -/
theorem asymmetric_allcold_gain_update_and_direct_swap_db_law :
    (∀ g q_obs q_tgt step_dn step_up : ℝ,
      0 < g → 0 < q_tgt → q_tgt < q_obs → 0 < step_dn → step_dn < step_up →
      g < closedLoopGainUpdate g q_obs q_tgt step_dn ∧
      closedLoopGainUpdate g q_obs q_tgt step_dn < closedLoopGainUpdate g q_obs q_tgt step_up) ∧
    (∀ g q_obs q_tgt step_dn step_up : ℝ,
      0 < g → 0 < q_obs → q_obs < q_tgt → 0 < step_dn → step_dn < step_up →
      closedLoopGainUpdate g q_obs q_tgt step_up < closedLoopGainUpdate g q_obs q_tgt step_dn ∧
      closedLoopGainUpdate g q_obs q_tgt step_dn < g) ∧
    (∀ g_lo g_hi x : ℝ, 0 < g_lo → g_lo ≤ g_hi →
      0 < clampGain g_lo g_hi x ∧ g_lo ≤ clampGain g_lo g_hi x ∧ clampGain g_lo g_hi x ≤ g_hi) ∧
    (∀ S_before S_after : ℝ,
      0 < directSwapMetropolis S_before S_after ∧ directSwapMetropolis S_before S_after ≤ 1) ∧
    (∀ S_before S_after : ℝ,
      Real.exp (-S_before) * directSwapMetropolis S_before S_after =
        Real.exp (-S_after) * directSwapMetropolis S_after S_before) := by
  refine ⟨asymmetric_gain_underflat_ordering, asymmetric_gain_overflat_ordering, ?_,
          directSwapMetropolis_bounds, directSwapMetropolis_detailed_balance⟩
  intro g_lo g_hi x hpos hle
  have hb := closed_loop_top_pr_controller_and_bti_quad_tail_law.2.2.2.2.2.1 g_lo g_hi x hle
  exact ⟨lt_of_lt_of_le hpos hb.1, hb.1, hb.2⟩

end Part2AsymmetricAllColdGainAndDirectSwapDB

/-! ##########################################################################################
    PART 3: ALIGNED FULL-REFIT CONTINUUM QUALIFICATION & LIVING VOLUME-FLOW STABILITY (MOD 128)
    ########################################################################################## -/

section Part3AlignedFullRefitQualificationAndLivingFlow

/-- Strengthened Rung 2.31 continuum point qualification (`continuumPointQualified128`):
strictly extends Module 127's unloosened `continuumPointQualified127` with:
  - preregistered post-alignment cross-start center-offset bound (`0 ≤ center_offset_aligned ≤ align_tol`, `0 < align_tol`),
  - positive full-refit block-jackknife SE (`0 < se_full_refit`),
  - continuous C99 step-level `max_qtilde` tracking audited (`0 < n_step_qtilde_checks`). -/
def continuumPointQualified128
    (T_blob T_blob_loo_max T : ℝ) (rt_min : ℕ)
    (gap tol half_drift drift_tol : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max : ℝ)
    (top_pr_b pr_b_min top_b1 top_b1_max : ℝ)
    (p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ)
    (g_lo g_max g_hi : ℝ) (n_top_traces n_prod_blks : ℕ)
    (center_offset_aligned align_tol se_full_refit : ℝ)
    (n_step_qtilde_checks : ℕ) : Prop :=
  continuumPointQualified127 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
    top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks ∧
  0 < align_tol ∧ 0 ≤ center_offset_aligned ∧ center_offset_aligned ≤ align_tol ∧
  0 < se_full_refit ∧ 0 < n_step_qtilde_checks

/-- Strengthened Rung 2.31 Living `CliffordCLR` joint closure (`livingJointClosure128`). -/
def livingJointClosure128
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min : ℕ) (T_blob_loo_max T : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ)
    (p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ)
    (g_lo g_max g_hi : ℝ) (n_top_traces n_prod_blks : ℕ)
    (center_offset_aligned align_tol : ℝ) (n_step_qtilde_checks : ℕ) : Prop :=
  livingJointClosure127 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
    rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks ∧
  0 < align_tol ∧ 0 ≤ center_offset_aligned ∧ center_offset_aligned ≤ align_tol ∧
  0 < n_step_qtilde_checks

/-- Multi-volume Living `CliffordCLR` interior de Sitter fixed-point stability predicate:
across a multi-volume ladder, settled `(κ₀*(N₄), Δ*(N₄))` stay strictly inside the interior
4D de Sitter window `(2, 4) × (1/4, 1)` with bounded total volume-flow spans. -/
def livingVolumeFlowStable
    (k0_min k0_max dl_min dl_max span_k0_tol span_dl_tol : ℝ) : Prop :=
  2 < k0_min ∧ k0_min ≤ k0_max ∧ k0_max < 4 ∧ k0_max - k0_min ≤ span_k0_tol ∧
  (1 / 4 : ℝ) < dl_min ∧ dl_min ≤ dl_max ∧ dl_max < 1 ∧ dl_max - dl_min ≤ span_dl_tol

/-- **Part 3 Headline Theorem (`.mathematics`):**
Strict hierarchy down to Modules 127 & 126, strict disqualification on post-alignment center
mismatch, non-positive full-refit SE, or missing step-level `q̃` audits, plus kernel-checked
concrete positive non-vacuous witnesses for `continuumPointQualified128`, `livingJointClosure128`,
and `livingVolumeFlowStable`. -/
theorem aligned_full_refit_continuum_and_living_volume_flow_law :
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol se_full_refit : ℝ, ∀ n_step_qtilde_checks : ℕ,
      continuumPointQualified128 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol se_full_refit n_step_qtilde_checks →
      continuumPointQualified127 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks ∧
      continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys ∧
      center_offset_aligned ≤ align_tol ∧ 0 < se_full_refit ∧ 0 < n_step_qtilde_checks) ∧
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol se_full_refit : ℝ, ∀ n_step_qtilde_checks : ℕ,
      (align_tol < center_offset_aligned ∨ se_full_refit ≤ 0 ∨ n_step_qtilde_checks = 0) →
      ¬ continuumPointQualified128 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol se_full_refit n_step_qtilde_checks) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min : ℕ, ∀ T_blob_loo_max T : ℝ,
      ∀ top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      ∀ p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi : ℝ,
      ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol : ℝ, ∀ n_step_qtilde_checks : ℕ,
      livingJointClosure128 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol n_step_qtilde_checks →
      livingJointClosure127 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks ∧
      center_offset_aligned ≤ align_tol ∧ 0 < n_step_qtilde_checks) ∧
    (continuumPointQualified128 9 9 38 10 (15 / 1000) (6 / 100) (36 / 1000) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (90 / 100) (100 / 100) (125 / 100) 160 160 (34 / 100) 1 (8 / 100) 1000000) ∧
    (livingJointClosure128 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (42 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
      (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (100 / 100) (115 / 100) 140 140 (38 / 100) 1 1000000) ∧
    (livingVolumeFlowStable (299 / 100) (300 / 100) (517 / 1000) (522 / 1000) (1 / 10) (5 / 100)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod
          coff atol se_fr n_st hq
    exact ⟨hq.1, hq.1.1, hq.2.2.2.1, hq.2.2.2.2.1, hq.2.2.2.2.2⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod
          coff atol se_fr n_st hbad hq
    rcases hbad with h1 | h2 | h3
    · linarith [hq.2.2.2.1]
    · linarith [hq.2.2.2.2.1]
    · have hpos := hq.2.2.2.2.2; omega
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod
          coff atol n_st hj
    exact ⟨hj.1, hj.2.2.2.1, hj.2.2.2.2⟩
  · unfold continuumPointQualified128 continuumPointQualified127 continuumPointQualified126
      continuumPointQualified124 continuumPointQualified123 continuumPointQualified122
    norm_num
  · unfold livingJointClosure128 livingJointClosure127 livingJointClosure126
      livingJointClosure124 livingJointClosure123 livingSettledSeparated
    norm_num
  · unfold livingVolumeFlowStable
    norm_num

end Part3AlignedFullRefitQualificationAndLivingFlow

/-! ##########################################################################################
    PART 4: ROOTED BRIDGE & NON-VACUOUS EXISTENCE WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 127 R2 Part 4A onto
two-stage `Z_T` center-alignment variance erasure, step-level `q̃` excursion counterexample,
asymmetric all-Cold gain calibration, non-tautological direct Metropolis swap detailed balance,
and concrete positive witnesses for `continuumPointQualified128`, `livingJointClosure128`, and
`livingVolumeFlowStable`. -/
theorem four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
      (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
      profileMean x p₁ = profileMean x p₂ →
      profileVar x (pooledProfile p₁ p₂) = (profileVar x p₁ + profileVar x p₂) / 2) ∧
    (¬ allStepsInsideTableDomain endpointBlindTrace3 (16 / 5 : ℝ)) ∧
    (∀ g q_obs q_tgt step_dn step_up : ℝ,
      0 < g → 0 < q_tgt → q_tgt < q_obs → 0 < step_dn → step_dn < step_up →
      closedLoopGainUpdate g q_obs q_tgt step_dn < closedLoopGainUpdate g q_obs q_tgt step_up) ∧
    (∀ g q_obs q_tgt step_dn step_up : ℝ,
      0 < g → 0 < q_obs → q_obs < q_tgt → 0 < step_dn → step_dn < step_up →
      closedLoopGainUpdate g q_obs q_tgt step_up < closedLoopGainUpdate g q_obs q_tgt step_dn) ∧
    (∀ S_before S_after : ℝ,
      Real.exp (-S_before) * directSwapMetropolis S_before S_after =
        Real.exp (-S_after) * directSwapMetropolis S_after S_before) ∧
    (continuumPointQualified128 9 9 38 10 (15 / 1000) (6 / 100) (36 / 1000) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (90 / 100) (100 / 100) (125 / 100) 160 160 (34 / 100) 1 (8 / 100) 1000000) ∧
    (livingJointClosure128 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (42 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
      (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (100 / 100) (115 / 100) 140 140 (38 / 100) 1 1000000) ∧
    (livingVolumeFlowStable (299 / 100) (300 / 100) (517 / 1000) (522 / 1000) (1 / 10) (5 / 100)) := by
  have h127 := four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge S hr4
  have h1 := fitted_center_alignment_erasure_and_step_level_qtilde_law
  have h2 := asymmetric_allcold_gain_update_and_direct_swap_db_law
  have h3 := aligned_full_refit_continuum_and_living_volume_flow_law
  refine ⟨h127.1, h127.2.1, h127.2.2.1, h127.2.2.2.1,
          h1.2.1, h1.2.2.2.2.2.2.2, ?_, ?_, h2.2.2.2.2,
          h3.2.2.2.1, h3.2.2.2.2.1, h3.2.2.2.2.2⟩
  · intro g q_obs q_tgt step_dn step_up hg hq hgt hdn hlt
    exact (h2.1 g q_obs q_tgt step_dn step_up hg hq hgt hdn hlt).2
  · intro g q_obs q_tgt step_dn step_up hg hobs hltq hdn hlt
    exact (h2.2.1 g q_obs q_tgt step_dn step_up hg hobs hltq hdn hlt).1

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting
`r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR`, `K_4D > 0`, `F_Bessel K_4D > 0`, `gammaPPN = 1`,
center-aligned pooling variance erasure, interior step-level excursion counterexample,
asymmetric all-Cold gain monotonicity, direct Metropolis swap detailed balance, and concrete
positive witnesses for `continuumPointQualified128`, `livingJointClosure128`, and
`livingVolumeFlowStable`. -/
theorem four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
        (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
        profileMean x p₁ = profileMean x p₂ →
        profileVar x (pooledProfile p₁ p₂) = (profileVar x p₁ + profileVar x p₂) / 2) ∧
      (¬ allStepsInsideTableDomain endpointBlindTrace3 (16 / 5 : ℝ)) ∧
      (∀ S_before S_after : ℝ,
        Real.exp (-S_before) * directSwapMetropolis S_before S_after =
          Real.exp (-S_after) * directSwapMetropolis S_after S_before) ∧
      (continuumPointQualified128 9 9 38 10 (15 / 1000) (6 / 100) (36 / 1000) (8 / 100)
        (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (90 / 100) (100 / 100) (125 / 100) 160 160 (34 / 100) 1 (8 / 100) 1000000) ∧
      (livingJointClosure128 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
        (40 / 100) (42 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
        (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (88 / 100) (100 / 100) (115 / 100) 140 140 (38 / 100) 1 1000000) ∧
      (livingVolumeFlowStable (299 / 100) (300 / 100) (517 / 1000) (522 / 1000) (1 / 10) (5 / 100)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge S hr4
  obtain ⟨hvac, hKpos, hFpos, hgam1, herase, hblind, _, _, hswap, hq128, hl128, hflow⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, herase, hblind, hswap, hq128, hl128, hflow⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 128)
    ########################################################################################## -/

section RegisteredNodes

def node_fitted_center_alignment_erasure_and_step_level_qtilde_law : NodeMeta :=
  { decl := ``fitted_center_alignment_erasure_and_step_level_qtilde_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.{cyclicShiftProfile, cyclic_time_shift_invariance_first_harmonic_rotation_and_phase_cancellation_law} (Module 125 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.{pooledProfile, profileMean, profileVar, closed_loop_top_pr_controller_and_bti_quad_tail_law} (Module 127 R2 Part 2)",
      "IMPORTED: Mathlib.{sq_pos_of_ne_zero, linarith, ring, norm_num}",
      "MODEL: two-stage Z_T center-aligned pooling (profileMean x p1 = profileMean x p2) and continuous step-level table-domain predicate allStepsInsideTableDomain q_trace Q_max with 3-step endpoint-blind counterexample ![1, 4, 1]",
      "SCOPE: proves directly exact Z_T invariance of single-replica observables under arbitrary center-alignment shifts, exact erasure of displaced-start pooling variance inflation when centers align (and strict inflation whenever mu1 != mu2), and step-level vs endpoint-only q_tilde table-domain certification. HARD BOUNDARY: finite-profile alignment and trajectory-bound identities; empirical 4D CDT fitted-center alignment and C99 step-level max_qtilde are audited in EXP-LP-128"
    ],
    title := "PART 1 (MOD 128) — TWO-STAGE Z_T FITTED-CENTER ALIGNMENT ERASURE & STEP-LEVEL Q_TILDE",
    paper := "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean (Module 128, Part 1)" }

def node_asymmetric_allcold_gain_update_and_direct_swap_db_law : NodeMeta :=
  { decl := ``asymmetric_allcold_gain_update_and_direct_swap_db_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.{closedLoopGainUpdate, clampGain} (Module 127 R2 Part 2)",
      "IMPORTED: Mathlib.{Real.one_lt_rpow, Real.rpow_lt_one, Real.rpow_lt_rpow_of_exponent_lt, Real.rpow_lt_rpow_of_exponent_gt, Real.one_le_exp, Real.exp_le_one_iff, Real.exp_add, nlinarith}",
      "MODEL: asymmetric closedLoopGainUpdate exponents 0 < step_dn < step_up and direct two-state Metropolis swap acceptance directSwapMetropolis S_before S_after = min 1 (exp(-(S_after - S_before)))",
      "SCOPE: proves directly faster upward gain recovery when under-flattened, gentler downward damping when over-flattened, positive bounded clamp preservation, and non-tautological exact Metropolis detailed balance for arbitrary general forward/backward swap actions. HARD BOUNDARY: deterministic real-analytic controller & swap-kernel identities; empirical All-Cold calibration and live ST3B production-swap tests are audited in EXP-LP-128"
    ],
    title := "PART 2 (MOD 128) — ASYMMETRIC ALL-COLD GAIN CALIBRATION & DIRECT PRODUCTION SWAP DB",
    paper := "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean (Module 128, Part 2)" }

def node_aligned_full_refit_continuum_and_living_volume_flow_law : NodeMeta :=
  { decl := ``aligned_full_refit_continuum_and_living_volume_flow_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.{continuumPointQualified127, livingJointClosure127} (Module 127 R2 Part 3)",
      "IMPORTED: Mathlib.{linarith, norm_num, omega}",
      "MODEL: continuumPointQualified128, livingJointClosure128 (adding post-alignment center-offset bound, positive full-refit block-JK SE, and continuous step-level q_tilde audit count), and livingVolumeFlowStable",
      "SCOPE: proves directly strict implication down to Modules 127 and 126, strict disqualification on alignment exceedance, non-positive full-refit SE, or zero step-level checks, and kernel-checked concrete positive witnesses for all three predicates. HARD BOUNDARY: formal qualification logic; empirical 4-volume alignment-checked closure and Living CliffordCLR volume flow are audited in EXP-LP-128"
    ],
    title := "PART 3 (MOD 128) — ALIGNED FULL-REFIT CONTINUUM QUALIFICATION & LIVING VOLUME FLOW",
    paper := "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean (Module 128, Part 3)" }

def node_four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge : NodeMeta :=
  { decl := ``four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge (Module 127 R2 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, center-aligned pooling variance erasure, 3-step interior excursion counterexample, asymmetric all-Cold upward/downward gain monotonicity, direct general-action Metropolis swap DB, and concrete positive witnesses for continuumPointQualified128, livingJointClosure128, and livingVolumeFlowStable). Empirical 4D CDT equilibration, alignment-checked fixed-coupling scaling, and multi-volume Living flow are audited in EXP-LP-128"
    ],
    title := "PART 4A (MOD 128) — ROOTED ALL-COLD GAIN, FITTED ALIGNMENT & LIVING FLOW 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean (Module 128, Part 4A)" }

def node_four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_witness : NodeMeta :=
  { decl := ``four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge (Module 128 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, center-aligned pooling variance erasure, 3-step interior excursion counterexample, direct general-action Metropolis swap DB, and concrete positive witnesses for continuumPointQualified128, livingJointClosure128, and livingVolumeFlowStable"
    ],
    title := "PART 4B (MOD 128) — NON-VACUOUS ALL-COLD GAIN, FITTED ALIGNMENT & LIVING FLOW 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.lean (Module 128, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw
