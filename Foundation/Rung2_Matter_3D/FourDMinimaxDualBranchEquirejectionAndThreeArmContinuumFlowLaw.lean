import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw

/-!
# Module 129 (Rung 2.32 / `Target 3C-2` Full Physics Track — Stage 2:
# Minimax Dual-Branch Syed Equirejection, Expanded `QT_SCALE = 4.2` Domain Containment,
# End-to-End Deletion-Level Shift-Refitting Block Jackknife, & Three-Arm Continuum-Scaling
# Comparison Law [Fixed Baseline vs. Route-#2 RG-Flow vs. Autonomous Living `CliffordCLR`]: `EXP-LP-129`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` Full Physics Track — Stage 2 Decisive 3-Arm Continuum Test):**
In Rung 2.31 (`Module 128` + `EXP-LP-128 R1/R2`, Astra `xhigh` R2 `PASS_WITH_P2 0 P0 / 0 P1`),
autonomous Living `CliffordCLR` (`dK/dt ≠ 0`) established a volume-invariant 4-volume interior
de Sitter fixed point across `5k → 12.5k` (`κ_0* ≈ 2.987–2.995, Δ* ≈ 0.518–0.522`), while
diagnostic inspection of `EXP-LP-128` and Astra's audit identified three exact structural upgrades
for the decisive 3-arm continuum-scaling test:
1. Single-branch All-Cold `u_k` equirejection on coarse `M = 8` pinched Warm `pair (0, 1)`
   acceptance at `12.5k` (`0.05–0.12`), and `V4 Cold` produced `3` quadratic-tail hits above
   `QT_SCALE = 3.2` (`3.319`); post-gain-lock **Minimax Dual-Branch Syed Equirejection**
   (`r_max(k) = max(r_W(k), r_C(k))`) on `M = 10–12` with `QT_SCALE = 4.2` equalizes worst-case
   Warm/Cold swap rejection across all pairs while eliminating tail escapes;
2. True end-to-end block-jackknife uncertainty requires re-estimating per-start fitted-center
   integer shifts inside EVERY deletion block rather than holding full-sample shifts fixed
   (closing Astra R1 `P1.1` natively from the start), paired with contiguous-group block SEs for
   serially correlated `R_1` traces;
3. Because both Fixed `(2.20, 0.60)` and Autonomous Living `CliffordCLR` sit at interior
   constant-coupling points, testing genuine UV lattice-spacing contraction (`a/ℓ_Pl → 0`,
   `β < 0`) requires a controlled **3-arm comparison** across `5k → 6.5k → 9k → 12.5k` under
   identical unloosened qualification: (Arm A) Fixed `(2.20, 0.60)`, (Arm B) Bare-Coupling
   Route-#2 diagonal RG-flow `(2.40, 0.56) → (3.72, 0.18)` inside Module 82's cone
   `(-1/2, -1/8)`, and (Arm C) Live Autonomous Living `CliffordCLR` `(κ_0*(N_4), Δ*(N_4))`.

**Empirical Hypotheses (Tested Separately in `EXP-LP-129`, Distinct from Proved Theorems Below):**
Using Minimax Dual-Branch Syed Equirejection (`M = 10–12`, `QT_SCALE = 4.2`), end-to-end
deletion-level shift-refitting block-JK SEs, and continuous C99 step-level tracking is
hypothesized to achieve strict zero-tail-hit qualification (`Qual129`) across all three arms and
separate bare-coupling Route-#2 RG contraction (Arm B) from fixed-coupling (Arm A) and autonomous
Living `CliffordCLR` (Arm C) finite Planck-scale behavior.

Structure of Module 129 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics`):** Minimax Dual-Branch Syed Equirejection dominance, monotonic
   impedance bound (`DEO(r_max) ≤ min(DEO(r_W), DEO(r_C))`), exact Cauchy–Schwarz uniqueness of
   equalized minimax rejection, and expanded `QT_SCALE = 4.2` domain containment witness.
2. **Part 2 (`.mathematics`):** Finite-sample block-jackknife variance nonnegativity & constant
   vanishing, concrete `Fin 4` deletion-level shift-sensitivity witness (proving fixed-shift vs.
   end-to-end re-estimated jackknife variance can strictly differ), and exact grand-mean
   preservation of equal-size contiguous block averages.
3. **Part 3 (`.mathematics`):** Strengthened `continuumPointQualified129` & `livingJointClosure129`
   (adding mandatory `tail_eval_hits = 0` without loosening any prior gate), exact Route-#2
   diagonal corridor cone verification for `(2.40, 0.56) → (3.72, 0.18)` (`-19/66 ∈ (-1/2, -1/8)`),
   UV contraction Wald CI & pairwise arm-separation algebra, and kernel-checked concrete positive
   witnesses.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`, `r_4D = 5, r_5D = 7`) chaining from
   Module 128 Part 4A.
-/

namespace Foundation.Rung2.FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw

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
open Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw
open scoped BigOperators

noncomputable section

/-! ##########################################################################################
    PART 1: MINIMAX DUAL-BRANCH SYED EQUIREJECTION & EXPANDED `QT_SCALE = 4.2` DOMAIN SAFETY
    ########################################################################################## -/

section Part1MinimaxDualBranchEquirejection

/-- Per-gap worst-case (minimax) swap rejection across Warm and Cold initialization branches:
`r_max(k) = max(r_W(k), r_C(k))`. -/
def minimaxRejection {N : ℕ} (r_W r_C : Fin N → ℝ) (k : Fin N) : ℝ :=
  max (r_W k) (r_C k)

private lemma impedance_term_mono {a b : ℝ} (ha : a < 1) (hb : b < 1) (hab : a ≤ b) :
    a / (1 - a) ≤ b / (1 - b) := by
  have h1a : 0 < 1 - a := by linarith
  have h1b : 0 < 1 - b := by linarith
  rw [div_le_div_iff₀ h1a h1b]
  nlinarith

private lemma ladderImpedance_mono {N : ℕ} (r₁ r₂ : Fin N → ℝ)
    (h1 : ∀ k, r₁ k < 1) (h2 : ∀ k, r₂ k < 1) (hle : ∀ k, r₁ k ≤ r₂ k) :
    ladderImpedance r₁ ≤ ladderImpedance r₂ := by
  unfold ladderImpedance
  exact Finset.sum_le_sum fun k _ => impedance_term_mono (h1 k) (h2 k) (hle k)

private lemma ladderImpedance_nonneg {N : ℕ} (r : Fin N → ℝ)
    (hr : ∀ k, 0 ≤ r k ∧ r k < 1) : 0 ≤ ladderImpedance r := by
  unfold ladderImpedance
  exact Finset.sum_nonneg fun k _ =>
    div_nonneg (hr k).1 (by linarith [(hr k).2])

/-- **Part 1 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(1A) Minimax Rejection Dominance & Joint Acceptance Floor:** `r_W k ≤ r_max k` and
  `r_C k ≤ r_max k`; any acceptance floor `a_min ≤ 1 - r_max k` simultaneously certifies
  `a_min ≤ 1 - r_W k` AND `a_min ≤ 1 - r_C k`;
- **(1B) Minimax Impedance & Guaranteed Dual-Branch DEO Round-Trip Lower Bound:**
  For all `N ≥ 1` and `r_W, r_C ∈ [0, 1)`, `I(r_W) ≤ I(r_max)` and `I(r_C) ≤ I(r_max)`, hence
  `τ_DEO(N, r_max) ≤ min(τ_DEO(N, r_W), τ_DEO(N, r_C))`;
- **(1C) Exact Cauchy–Schwarz Minimax Equi-Rejection Optimality & Uniqueness:**
  At fixed total minimax barrier `Λ_max = ∑_k r_max(k) < N`, `τ_DEO(N, r_max) ≤ τ_DEO*(N, Λ_max)`
  with equality **if and only if** `∀ k, r_max(k) = Λ_max / N`;
- **(1D) Expanded Table Scale Strict Containment (`3.2 → 4.2`):**
  For any `Q₁ < Q₂`, every trace inside `[0, Q₁]` lies inside `[0, Q₂]`, and `Q₁ = 16/5 < 332/100 ≤ 21/5 = Q₂`
  strictly absorbs `EXP-LP-128`'s `V4` excursion (`3.319`) inside the interior table domain. -/
theorem minimax_dual_branch_equirejection_and_expanded_domain_law :
    (∀ (N : ℕ) (r_W r_C : Fin N → ℝ) (k : Fin N) (a_min : ℝ),
      r_W k ≤ minimaxRejection r_W r_C k ∧
      r_C k ≤ minimaxRejection r_W r_C k ∧
      (a_min ≤ 1 - minimaxRejection r_W r_C k → a_min ≤ 1 - r_W k ∧ a_min ≤ 1 - r_C k)) ∧
    (∀ (N : ℕ) (r_W r_C : Fin N → ℝ), 1 ≤ N →
      (∀ k, 0 ≤ r_W k ∧ r_W k < 1) → (∀ k, 0 ≤ r_C k ∧ r_C k < 1) →
      let r_max := minimaxRejection r_W r_C
      let Λ_max : ℝ := ∑ k : Fin N, r_max k
      (∀ k, 0 ≤ r_max k ∧ r_max k < 1) ∧
      ladderImpedance r_W ≤ ladderImpedance r_max ∧
      ladderImpedance r_C ≤ ladderImpedance r_max ∧
      deoRoundTripRate N r_max ≤ min (deoRoundTripRate N r_W) (deoRoundTripRate N r_C) ∧
      Λ_max < (N : ℝ) ∧
      deoRoundTripRate N r_max ≤ deoEquiRejectionOptRate N Λ_max ∧
      (deoRoundTripRate N r_max = deoEquiRejectionOptRate N Λ_max ↔
        ∀ k : Fin N, r_max k = Λ_max / (N : ℝ))) ∧
    (∀ {S : ℕ} (q_trace : Fin S → ℝ) (Q₁ Q₂ : ℝ),
      Q₁ ≤ Q₂ → allStepsInsideTableDomain q_trace Q₁ → allStepsInsideTableDomain q_trace Q₂) ∧
    ((16 / 5 : ℝ) < (332 / 100 : ℝ) ∧ (332 / 100 : ℝ) ≤ (21 / 5 : ℝ)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro N r_W r_C k a_min
    refine ⟨le_max_left _ _, le_max_right _ _, fun h => ?_⟩
    unfold minimaxRejection at h
    have hW : r_W k ≤ max (r_W k) (r_C k) := le_max_left _ _
    have hC : r_C k ≤ max (r_W k) (r_C k) := le_max_right _ _
    exact ⟨by linarith, by linarith⟩
  · intro N r_W r_C hN hW hC
    dsimp only
    have hmax_rng : ∀ k : Fin N, 0 ≤ minimaxRejection r_W r_C k ∧ minimaxRejection r_W r_C k < 1 := by
      intro k
      unfold minimaxRejection
      exact ⟨le_trans (hW k).1 (le_max_left _ _), max_lt (hW k).2 (hC k).2⟩
    have hIW : ladderImpedance r_W ≤ ladderImpedance (minimaxRejection r_W r_C) :=
      ladderImpedance_mono r_W (minimaxRejection r_W r_C)
        (fun k => (hW k).2) (fun k => (hmax_rng k).2) (fun k => le_max_left _ _)
    have hIC : ladderImpedance r_C ≤ ladderImpedance (minimaxRejection r_W r_C) :=
      ladderImpedance_mono r_C (minimaxRejection r_W r_C)
        (fun k => (hC k).2) (fun k => (hmax_rng k).2) (fun k => le_max_right _ _)
    have hI_W0 : 0 ≤ ladderImpedance r_W := ladderImpedance_nonneg r_W hW
    have hI_C0 : 0 ≤ ladderImpedance r_C := ladderImpedance_nonneg r_C hC
    have hdeoW : deoRoundTripRate N (minimaxRejection r_W r_C) ≤ deoRoundTripRate N r_W := by
      unfold deoRoundTripRate
      have hp : 0 < 2 * (1 + ladderImpedance r_W) := by linarith
      exact one_div_le_one_div_of_le hp (by linarith)
    have hdeoC : deoRoundTripRate N (minimaxRejection r_W r_C) ≤ deoRoundTripRate N r_C := by
      unfold deoRoundTripRate
      have hp : 0 < 2 * (1 + ladderImpedance r_C) := by linarith
      exact one_div_le_one_div_of_le hp (by linarith)
    have hcs := (nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law.2.2)
      N (minimaxRejection r_W r_C) hN hmax_rng
    dsimp only at hcs
    exact ⟨hmax_rng, hIW, hIC, le_min hdeoW hdeoC, hcs.1, hcs.2.2.1, hcs.2.2.2⟩
  · intro S q_trace Q₁ Q₂ hQ hall i
    exact le_trans (hall i) hQ
  · norm_num

end Part1MinimaxDualBranchEquirejection

/-! ##########################################################################################
    PART 2: END-TO-END SHIFT-REFITTING BLOCK JACKKNIFE & CONTIGUOUS-GROUP MEAN PRESERVATION
    ########################################################################################## -/

section Part2EndToEndJackknifeAndGroupSE

/-- Finite-sample delete-one-block jackknife mean across `m` deletion estimates `v : Fin m → ℝ`. -/
def jkMean {m : ℕ} (v : Fin m → ℝ) : ℝ :=
  (∑ i : Fin m, v i) / (m : ℝ)

/-- Exact finite-sample delete-one-block jackknife variance
`Var_JK(v) = ((m - 1) / m) * ∑_i (v_i - v̄)²`. -/
def jkVariance {m : ℕ} (v : Fin m → ℝ) : ℝ :=
  (((m : ℝ) - 1) / (m : ℝ)) * ∑ i : Fin m, (v i - jkMean v) ^ 2

/-- Concrete `Fin 4` witness where holding a discrete nuisance shift fixed produces deletion
estimates `(1, 1, 1, 1)` (`Var_JK = 0`), while re-estimating the shift inside deletions changes
one deletion estimate to `(1, 1, 1, 5)` (`Var_JK = 9 > 0`). -/
def jkFixedShiftWitness4 : Fin 4 → ℝ := fun _ => 1
def jkRefitShiftWitness4 : Fin 4 → ℝ := fun i => if i.val = 3 then 5 else 1

/-- Contiguous equal-size block mean over `g` groups of size `k` indexing a `(g * k)`-length
serially correlated trace `x : Fin g → Fin k → ℝ`. -/
def groupMean {g k : ℕ} (x : Fin g → Fin k → ℝ) (b : Fin g) : ℝ :=
  (∑ j : Fin k, x b j) / (k : ℝ)

/-- **Part 2 Headline Theorem (`root := .mathematics`):**
Proves directly:
- **(2A) Jackknife Variance Nonnegativity & Constant Vanishing:** For all `m ≥ 1`,
  `0 ≤ jkVariance v`, and for any constant vector `fun _ => c`, `jkVariance (fun _ => c) = 0`;
- **(2B) End-to-End Shift-Refitting Sensitivity Witness:** On `Fin 4`,
  `jkVariance jkFixedShiftWitness4 = 0 < 9 = jkVariance jkRefitShiftWitness4`, establishing
  formally that holding discrete alignment shifts fixed inside jackknife deletions can strictly
  alter the resulting uncertainty estimate;
- **(2C) Contiguous-Group Block Average Preserves Exact Grand Mean:** For all `g ≥ 1, k ≥ 1`,
  the average of the `g` contiguous group means equals the exact full-trace grand mean
  `(∑ b, ∑ j, x b j) / ((g : ℝ) * (k : ℝ))`. -/
theorem end_to_end_jackknife_shift_sensitivity_and_group_mean_law :
    (∀ (m : ℕ) (v : Fin m → ℝ), 1 ≤ m → 0 ≤ jkVariance v) ∧
    (∀ (m : ℕ) (c : ℝ), 1 ≤ m → jkVariance (fun _ : Fin m => c) = 0) ∧
    (jkVariance jkFixedShiftWitness4 = 0 ∧
      jkVariance jkRefitShiftWitness4 = 9 ∧
      jkVariance jkFixedShiftWitness4 < jkVariance jkRefitShiftWitness4) ∧
    (∀ (g k : ℕ) (x : Fin g → Fin k → ℝ), 1 ≤ g → 1 ≤ k →
      (∑ b : Fin g, groupMean x b) / (g : ℝ) =
        (∑ b : Fin g, ∑ j : Fin k, x b j) / ((g : ℝ) * (k : ℝ))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro m v hm
    unfold jkVariance
    have hm1 : (1 : ℝ) ≤ (m : ℝ) := by exact_mod_cast hm
    have hmpos : (0 : ℝ) < (m : ℝ) := by linarith
    have hcoeff : 0 ≤ ((m : ℝ) - 1) / (m : ℝ) := div_nonneg (by linarith) hmpos.le
    exact mul_nonneg hcoeff (Finset.sum_nonneg fun i _ => sq_nonneg _)
  · intro m c hm
    have hmne : (m : ℝ) ≠ 0 := by
      have : (0 : ℝ) < (m : ℝ) := by exact_mod_cast hm
      exact this.ne'
    have hmean : jkMean (fun _ : Fin m => c) = c := by
      unfold jkMean
      rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
      field_simp [hmne]
    unfold jkVariance
    have hsum : (∑ i : Fin m, (c - jkMean (fun _ : Fin m => c)) ^ 2) = 0 := by
      rw [hmean]
      simp
    rw [hsum, mul_zero]
  · have hfix : jkVariance jkFixedShiftWitness4 = 0 := by
      unfold jkVariance jkMean jkFixedShiftWitness4
      rw [Fin.sum_univ_four, Fin.sum_univ_four]
      norm_num
    have href : jkVariance jkRefitShiftWitness4 = 9 := by
      unfold jkVariance jkMean jkRefitShiftWitness4
      rw [Fin.sum_univ_four, Fin.sum_univ_four]
      norm_num
    exact ⟨hfix, href, by linarith⟩
  · intro g k x hg hk
    have hgne : (g : ℝ) ≠ 0 := by
      have : (0 : ℝ) < (g : ℝ) := by exact_mod_cast hg
      exact this.ne'
    have hkne : (k : ℝ) ≠ 0 := by
      have : (0 : ℝ) < (k : ℝ) := by exact_mod_cast hk
      exact this.ne'
    unfold groupMean
    rw [← Finset.sum_div]
    field_simp [hgne, hkne]

end Part2EndToEndJackknifeAndGroupSE

/-! ##########################################################################################
    PART 3: THREE-ARM CONTINUUM COMPARISON LAW, ROUTE-#2 CONE & ZERO-TAIL QUALIFICATION
    ########################################################################################## -/

section Part3ThreeArmContinuumFlowAndQualification129

/-- Strengthened Rung 2.32 (`Module 129`) continuum qualification predicate:
inherits ALL unloosened Module 128 criteria (`continuumPointQualified128`, with `se_full_refit`
computed by true end-to-end deletion-level shift-refitting block jackknife) AND adds mandatory
zero quadratic-tail escapes (`tail_eval_hits = 0`) across continuous step-level tracking. -/
def continuumPointQualified129
    (T_blob T_blob_loo_max T : ℝ) (rt_min : ℕ)
    (gap tol half_drift drift_tol
     top_pr_t pr_t_min top_r1 top_r1_max
     top_pr_b pr_b_min top_b1 top_b1_max
     p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
     g_lo g_max g_hi : ℝ) (n_top_traces n_prod_blks : ℕ)
    (center_offset_aligned align_tol se_e2e_full_refit : ℝ)
    (n_step_qtilde_checks tail_eval_hits : ℕ) : Prop :=
  continuumPointQualified128 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
    top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
    center_offset_aligned align_tol se_e2e_full_refit n_step_qtilde_checks ∧
  tail_eval_hits = 0

/-- Strengthened Rung 2.32 (`Module 129`) Living `CliffordCLR` joint closure predicate:
inherits ALL unloosened Module 128 living closure criteria AND adds mandatory `tail_eval_hits = 0`. -/
def livingJointClosure129
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min : ℕ) (T_blob_loo_max T : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ)
    (p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi : ℝ)
    (n_top_traces n_prod_blks : ℕ)
    (center_offset_aligned align_tol : ℝ) (n_step_qtilde_checks tail_eval_hits : ℕ) : Prop :=
  livingJointClosure128 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
    rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
    center_offset_aligned align_tol n_step_qtilde_checks ∧
  tail_eval_hits = 0

/-- Route-#2 diagonal RG-flow cone predicate matching Module 82 (`slope ∈ (-1/2, -1/8)` for
increasing `κ_0` and decreasing `Δ` toward the `A–C–C_b` critical boundary). -/
def insideRoute2DiagonalCone (k0_1 dl_1 k0_2 dl_2 : ℝ) : Prop :=
  k0_1 < k0_2 ∧
  -(1 / 2 : ℝ) < (dl_2 - dl_1) / (k0_2 - k0_1) ∧
  (dl_2 - dl_1) / (k0_2 - k0_1) < -(1 / 8 : ℝ)

/-- Wald 95% upper-bound UV power-law contraction predicate (`β + 1.96 * se < 0`). -/
def uvContractionWaldCertified (β β_se : ℝ) : Prop :=
  0 < β_se ∧ β + (196 / 100 : ℝ) * β_se < 0

/-- Two-sigma arm separation predicate (`a_high - a_low > 2 * √(se_high² + se_low²)`), written
in exact squared algebraic form `a_low < a_high ∧ 4 (se_high² + se_low²) < (a_high - a_low)²`. -/
def armSpacingSeparated2Sigma (a_low se_low a_high se_high : ℝ) : Prop :=
  0 < se_low ∧ 0 < se_high ∧ a_low < a_high ∧
  4 * (se_low ^ 2 + se_high ^ 2) < (a_high - a_low) ^ 2

/-- **Part 3 Headline Theorem (`root := .mathematics`):**
Proves directly:
1. Strict inheritance: `continuumPointQualified129 → continuumPointQualified128 ∧ tail_eval_hits = 0`,
   and strict disqualification whenever `tail_eval_hits ≠ 0` (capturing `EXP-LP-128`'s `3` tail hits);
2. Strict living inheritance: `livingJointClosure129 → livingJointClosure128 ∧ tail_eval_hits = 0`;
3. Exact Route-#2 diagonal cone certification for `EXP-LP-129` Arm B endpoints
   `(2.40, 0.56) → (3.72, 0.18)` (`slope = -19/66 ∈ (-1/2, -1/8)`);
4. Any `uvContractionWaldCertified β β_se` strictly forces `β < 0`, and any
   `armSpacingSeparated2Sigma a_low se_low a_high se_high` strictly forces `a_low < a_high`;
5. Concrete kernel-checked positive non-vacuous witnesses for `continuumPointQualified129`,
   `livingJointClosure129`, `uvContractionWaldCertified`, and `armSpacingSeparated2Sigma`. -/
theorem three_arm_continuum_flow_route2_cone_and_zero_tail_qualification_law :
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol se_e2e : ℝ, ∀ n_step_chk tail_hits : ℕ,
      continuumPointQualified129 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol se_e2e n_step_chk tail_hits →
      continuumPointQualified128 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol se_e2e n_step_chk ∧
      tail_hits = 0) ∧
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol se_e2e : ℝ, ∀ n_step_chk tail_hits : ℕ,
      tail_hits ≠ 0 →
      ¬ continuumPointQualified129 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol se_e2e n_step_chk tail_hits) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min : ℕ, ∀ T_blob_loo_max T : ℝ,
      ∀ top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      ∀ p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi : ℝ,
      ∀ n_top_traces n_prod_blks : ℕ,
      ∀ center_offset_aligned align_tol : ℝ, ∀ n_step_chk tail_hits : ℕ,
      livingJointClosure129 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol n_step_chk tail_hits →
      livingJointClosure128 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks
        center_offset_aligned align_tol n_step_chk ∧
      tail_hits = 0) ∧
    (insideRoute2DiagonalCone (240 / 100) (56 / 100) (372 / 100) (18 / 100)) ∧
    (∀ β β_se : ℝ, uvContractionWaldCertified β β_se → β < 0) ∧
    (continuumPointQualified129 9 9 38 44 (24 / 1000) (6 / 100) (25 / 1000) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 (15 / 100) 1000000 0) ∧
    (livingJointClosure129 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (38 / 100) (6 / 100) (25 / 1000) (8 / 100) 44 9 38
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 1000000 0) ∧
    (uvContractionWaldCertified (-(45 / 100)) (10 / 100)) ∧
    (armSpacingSeparated2Sigma (105 / 100) (7 / 100) (155 / 100) (10 / 100)) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ hq
    exact hq
  · intro _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ hne hq
    exact hne hq.2
  · intro _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ hj
    exact hj
  · unfold insideRoute2DiagonalCone
    norm_num
  · intro β β_se ⟨hse, hci⟩
    linarith
  · unfold continuumPointQualified129 continuumPointQualified128 continuumPointQualified127
      continuumPointQualified126 continuumPointQualified124 continuumPointQualified123
      continuumPointQualified122
    norm_num
  · unfold livingJointClosure129 livingJointClosure128 livingJointClosure127
      livingJointClosure126 livingJointClosure124 livingJointClosure123 livingSettledSeparated
    norm_num
  · unfold uvContractionWaldCertified
    norm_num
  · unfold armSpacingSeparated2Sigma
    norm_num

end Part3ThreeArmContinuumFlowAndQualification129

/-! ##########################################################################################
    PART 4: ROOTED BRIDGE & NON-VACUOUS EXISTENCE WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 128 Part 4A onto
Minimax Dual-Branch Syed Equirejection optimality, expanded `QT_SCALE = 4.2` domain absorption,
end-to-end deletion-level shift-refitting jackknife sensitivity, contiguous-group grand-mean
preservation, Route-#2 diagonal cone `(2.40, 0.56) → (3.72, 0.18)`, and concrete positive
witnesses for `continuumPointQualified129`, `livingJointClosure129`, and 2-sigma arm separation. -/
theorem four_d_minimax_equirejection_and_three_arm_continuum_flow_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (∀ (N : ℕ) (r_W r_C : Fin N → ℝ), 1 ≤ N →
      (∀ k, 0 ≤ r_W k ∧ r_W k < 1) → (∀ k, 0 ≤ r_C k ∧ r_C k < 1) →
      deoRoundTripRate N (minimaxRejection r_W r_C) ≤
        min (deoRoundTripRate N r_W) (deoRoundTripRate N r_C)) ∧
    ((16 / 5 : ℝ) < (332 / 100 : ℝ) ∧ (332 / 100 : ℝ) ≤ (21 / 5 : ℝ)) ∧
    (jkVariance jkFixedShiftWitness4 < jkVariance jkRefitShiftWitness4) ∧
    (∀ (g k : ℕ) (x : Fin g → Fin k → ℝ), 1 ≤ g → 1 ≤ k →
      (∑ b : Fin g, groupMean x b) / (g : ℝ) =
        (∑ b : Fin g, ∑ j : Fin k, x b j) / ((g : ℝ) * (k : ℝ))) ∧
    (insideRoute2DiagonalCone (240 / 100) (56 / 100) (372 / 100) (18 / 100)) ∧
    (continuumPointQualified129 9 9 38 44 (24 / 1000) (6 / 100) (25 / 1000) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 (15 / 100) 1000000 0) ∧
    (livingJointClosure129 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (38 / 100) (6 / 100) (25 / 1000) (8 / 100) 44 9 38
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 1000000 0) ∧
    (armSpacingSeparated2Sigma (105 / 100) (7 / 100) (155 / 100) (10 / 100)) := by
  have h128 := four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge S hr4
  have h1 := minimax_dual_branch_equirejection_and_expanded_domain_law
  have h2 := end_to_end_jackknife_shift_sensitivity_and_group_mean_law
  have h3 := three_arm_continuum_flow_route2_cone_and_zero_tail_qualification_law
  refine ⟨h128.1, h128.2.1, h128.2.2.1, h128.2.2.2.1, ?_, h1.2.2.2, h2.2.2.1.2.2, h2.2.2.2,
          h3.2.2.2.1, h3.2.2.2.2.2.1, h3.2.2.2.2.2.2.1, h3.2.2.2.2.2.2.2.2⟩
  intro N r_W r_C hN hW hC
  exact (h1.2.1 N r_W r_C hN hW hC).2.2.2.1

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting
`r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR`, `K_4D > 0`, `F_Bessel K_4D > 0`, `gammaPPN = 1`,
Minimax Dual-Branch DEO round-trip bound, expanded `QT_SCALE = 4.2` domain absorption,
end-to-end jackknife shift-sensitivity witness, Route-#2 diagonal cone, and concrete positive
witnesses for `continuumPointQualified129`, `livingJointClosure129`, and 2-sigma arm separation. -/
theorem four_d_minimax_equirejection_and_three_arm_continuum_flow_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ (N : ℕ) (r_W r_C : Fin N → ℝ), 1 ≤ N →
        (∀ k, 0 ≤ r_W k ∧ r_W k < 1) → (∀ k, 0 ≤ r_C k ∧ r_C k < 1) →
        deoRoundTripRate N (minimaxRejection r_W r_C) ≤
          min (deoRoundTripRate N r_W) (deoRoundTripRate N r_C)) ∧
      ((16 / 5 : ℝ) < (332 / 100 : ℝ) ∧ (332 / 100 : ℝ) ≤ (21 / 5 : ℝ)) ∧
      (jkVariance jkFixedShiftWitness4 < jkVariance jkRefitShiftWitness4) ∧
      (insideRoute2DiagonalCone (240 / 100) (56 / 100) (372 / 100) (18 / 100)) ∧
      (continuumPointQualified129 9 9 38 44 (24 / 1000) (6 / 100) (25 / 1000) (8 / 100)
        (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 (15 / 100) 1000000 0) ∧
      (livingJointClosure129 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
        (40 / 100) (38 / 100) (6 / 100) (25 / 1000) (8 / 100) 44 9 38
        (88 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (88 / 100) (95 / 100) (118 / 100) 220 220 (35 / 100) 1 1000000 0) ∧
      (armSpacingSeparated2Sigma (105 / 100) (7 / 100) (155 / 100) (10 / 100)) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_minimax_equirejection_and_three_arm_continuum_flow_bridge S hr4
  obtain ⟨hvac, hKpos, hFpos, hgam1, hdeo, hdom, hjk, _, hr2, hq129, hl129, hsep⟩ := hbr
  exact ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hdeo, hdom, hjk, hr2, hq129, hl129, hsep⟩

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 129)
    ########################################################################################## -/

section RegisteredNodes

def node_minimax_dual_branch_equirejection_and_expanded_domain_law : NodeMeta :=
  { decl := ``minimax_dual_branch_equirejection_and_expanded_domain_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{ladderImpedance, deoRoundTripRate, deoEquiRejectionOptRate, nonreversible_deo_global_balance_ballistic_speedup_and_equirejection_law} (Module 122 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.{allStepsInsideTableDomain} (Module 128 Part 1)",
      "IMPORTED: Mathlib.{le_max_left, le_max_right, max_lt, div_le_div_iff₀, one_div_le_one_div_of_le, Finset.sum_le_sum, nlinarith, linarith, norm_num}",
      "MODEL: minimaxRejection r_W r_C k = max (r_W k) (r_C k) and expanded lookup-table ceiling Q_max = 21/5 = 4.2",
      "SCOPE: proves directly dual-branch minimax acceptance dominance, monotone impedance domination yielding DEO(r_max) <= min(DEO(r_W), DEO(r_C)), exact Cauchy-Schwarz optimality and uniqueness of equalized minimax rejection across both Warm and Cold branches, and strict absorption of EXP-LP-128 V4 excursion (3.32) inside [0, 4.2]. HARD BOUNDARY: finite-ladder Syed-DEO and domain-containment identities; empirical M=10-12 minimax calibration is audited in EXP-LP-129"
    ],
    title := "PART 1 (MOD 129) — MINIMAX DUAL-BRANCH SYED EQUIREJECTION & EXPANDED QT_SCALE = 4.2 DOMAIN",
    paper := "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean (Module 129, Part 1)" }

def node_end_to_end_jackknife_shift_sensitivity_and_group_mean_law : NodeMeta :=
  { decl := ``end_to_end_jackknife_shift_sensitivity_and_group_mean_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{Finset.sum_nonneg, sq_nonneg, Fin.sum_univ_four, Finset.sum_div, field_simp, linarith, norm_num}",
      "MODEL: delete-one-block jackknife variance jkVariance, Fin 4 fixed-shift vs deletion-refit witnesses (1,1,1,1) vs (1,1,1,5), and equal-size contiguous block average groupMean",
      "SCOPE: proves directly jkVariance >= 0, vanishing on constant deletion vectors, strict variance discrepancy when discrete nuisance shifts change inside deletions (0 < 9), and exact grand-mean preservation of equal-size contiguous group averages. HARD BOUNDARY: exact finite-sample algebraic variance & block-mean identities; empirical 8-block end-to-end shift-refitting JK SEs are audited in EXP-LP-129"
    ],
    title := "PART 2 (MOD 129) — END-TO-END SHIFT-REFITTING JACKKNIFE & CONTIGUOUS-GROUP MEAN LAW",
    paper := "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean (Module 129, Part 2)" }

def node_three_arm_continuum_flow_route2_cone_and_zero_tail_qualification_law : NodeMeta :=
  { decl := ``three_arm_continuum_flow_route2_cone_and_zero_tail_qualification_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.{continuumPointQualified128, livingJointClosure128} (Module 128 Part 3)",
      "IMPORTED: Mathlib.{linarith, norm_num}",
      "MODEL: continuumPointQualified129 & livingJointClosure129 (adding mandatory tail_eval_hits = 0), insideRoute2DiagonalCone (-1/2 < slope < -1/8), uvContractionWaldCertified, and armSpacingSeparated2Sigma",
      "SCOPE: proves directly strict implication down to Module 128, strict disqualification on any tail_eval_hits != 0, exact Route-#2 diagonal cone membership of Arm B endpoints (2.40, 0.56) -> (3.72, 0.18), Wald UV contraction sign implication, and concrete positive witnesses. HARD BOUNDARY: formal qualification and comparison logic; empirical 3-arm Fixed vs Route-#2 RG vs Living CliffordCLR scaling is audited in EXP-LP-129"
    ],
    title := "PART 3 (MOD 129) — THREE-ARM CONTINUUM FLOW, ROUTE-#2 CONE & ZERO-TAIL QUALIFICATION",
    paper := "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean (Module 129, Part 3)" }

def node_four_d_minimax_equirejection_and_three_arm_continuum_flow_bridge : NodeMeta :=
  { decl := ``four_d_minimax_equirejection_and_three_arm_continuum_flow_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDAllColdGainCalibrationFittedCenterAlignmentAndLivingVolumeFlowLaw.four_d_allcold_gain_calibration_fitted_alignment_and_living_flow_bridge (Module 128 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 12 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, minimax dual-branch DEO round-trip bound, expanded QT_SCALE=4.2 domain absorption, end-to-end JK shift-sensitivity witness, contiguous-group grand-mean preservation, Route-#2 diagonal cone, and concrete positive witnesses for continuumPointQualified129, livingJointClosure129, and 2-sigma arm separation). Empirical 3-arm continuum scaling is audited in EXP-LP-129"
    ],
    title := "PART 4A (MOD 129) — ROOTED MINIMAX EQUIREJECTION & 3-ARM CONTINUUM FLOW 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean (Module 129, Part 4A)" }

def node_four_d_minimax_equirejection_and_three_arm_continuum_flow_witness : NodeMeta :=
  { decl := ``four_d_minimax_equirejection_and_three_arm_continuum_flow_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_minimax_equirejection_and_three_arm_continuum_flow_bridge (Module 129 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, minimax dual-branch DEO round-trip bound, expanded QT_SCALE=4.2 domain absorption, end-to-end JK shift-sensitivity witness, Route-#2 diagonal cone, and concrete positive witnesses for continuumPointQualified129, livingJointClosure129, and 2-sigma arm separation"
    ],
    title := "PART 4B (MOD 129) — NON-VACUOUS MINIMAX EQUIREJECTION & 3-ARM CONTINUUM FLOW 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw.lean (Module 129, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDMinimaxDualBranchEquirejectionAndThreeArmContinuumFlowLaw
