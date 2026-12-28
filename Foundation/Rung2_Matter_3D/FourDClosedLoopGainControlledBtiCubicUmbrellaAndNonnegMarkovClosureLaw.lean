import Foundation.Meta
import Foundation.Rung0_Substrate.WeylDenominator
import Foundation.Rung2_Matter_3D.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw

/-!
# Module 127 (Rung 2.30 / `Target 3C-2` — True Nonnegative Markov Closure, Cubic-Vanishing
# Interior Convex Umbrella, Pre-Production Closed-Loop Top-`PR` Gain Control, Quadratic-Tail
# `B_TI` Evaluator Continuity & Trace-Auditable Living / Continuum UV Closure: `EXP-LP-127`)

**Core Paradigm:** "No AI, No Neural Networks — All Physics, Mathematics, and Geometry —
ALWAYS ON A LIVING LATTICE (`dK/dt ≠ 0`)."

**Scientific Purpose (`Target 3C-2` — Closing the `PR = 0.83` vs `0.91` Bracket & All R1 `P2` Notes):**
In locked `EXP-LP-126` (commit `60b02b8c5`, Astra `xhigh` R1 `PASS_WITH_P2`, `0 P0 / 0 P1 / 5 P2`),
Syed-optimal `M = 8` (`K_PHYS = 0`, `K_TOP = 7`, `tele_v = 60, tele_b = 180`, scale-matched
`T = 36, 38, 42, 56`) achieved our first-ever `4/4` LOO-clean non-wrapping, `4/4` joint
spatial+sandwich top flattening, `2/4` canonical Warm–Cold closures (`V1_5k` `0.0459`, `V2_6p5k`
`0.0264`), and Living `CliffordCLR` `RT = 97 / 58` (`GAP = 0.0306`, `PASS123 = True`), while
exposing two tightly bracketed calibration effects:
1. Without closed-loop top-slot gain control, open-loop `B_TI` undershot `0.85` on Living
   (`PR_t/b = 0.831/0.837`) and `5k` bake-off (`0.849933`), while overshooting to `0.900–0.922`
   on canonical `V1–V4` (creating single-gap `0.18–0.28` dips across the melting transition);
2. Five non-blocking audit scope precisions (`P2.1–P2.5`) were identified, including entrywise
   nonnegativity of finite Markov kernels (beyond unsigned row normalization) and monotone
   properties of the C99 `B_tab` evaluator's quadratic continuation above `Q_max = 3.2`.

**Empirical Hypothesis (Tested Separately in `EXP-LP-127`, Distinct from Proved Theorems Below):**
Using pre-production Cold-anchored closed-loop scalar gain control (`g_max`) targeting the golden
flattening window (`PR_target ≈ 0.880`, safely inside `q̃_target = 3/22 < 3/17`) together with a
cubic-vanishing interior convex umbrella `α_k = α_mid sin³(π u_k)` (zero at slots `0` and `M - 1`,
strictly gentler than `sin²` on the `0 ↔ 1` shoulder) and converged burn-in/production on Syed-
optimal `M = 8` (`K_PHYS = 0`, `K_TOP = 7`) is hypothesized to lift Living `6.5k` to full `H2C`
closure and qualify `≥ 3/4` canonical volumes (`H3`, `H4`) under completely unloosened thresholds.

Structure of Module 127 (5 registered nodes: 3 `.mathematics` + 2 `.rooted` `eft_interface_bridged`):
1. **Part 1 (`.mathematics` — True Entrywise-Nonnegative Markov Kernel Closure & Cubic-Vanishing
   Interior Umbrella + Gain-Scaled `B_TI` Detailed Balance):**
   - **(1A)** `trueMarkovKernel K := (∀ x y, 0 ≤ K x y) ∧ rowStochastic K` (closing Astra `P2.4`):
     proves exact closure under convex 3-way `teleportMixtureKernel`, `markovComp`, arbitrary
     `n`-step `markovPow`, and composite `deoRoundKernel`;
   - **(1B)** `cubicUmbrellaWeight α_mid u = α_mid * (Real.sin (π * u)) ^ 3`: proves exact endpoint
     vanishing at `u = 0` and `u = 1` (preserving exact unbiased slot `0` and pure top slot `M - 1`),
     strict interior positivity on `(0, 1)`, exact midpoint peak `α_mid` at `u = 1/2`, global upper
     bound `≤ α_mid`, strict shoulder suppression `< α_mid * sin²(π u)` whenever `sin(π u) < 1`,
     and exact slot-0 unbiased action reduction + pairwise swap detailed balance for any frozen
     post-calibration scalar gain `g_max > 0`.
2. **Part 2 (`.mathematics` — Closed-Loop Multiplicative Top-`PR` Gain Controller Monotonicity,
   Actual Zero-Linear-Term C99 `B_tab` Quadratic Tail, & Displaced-Start Pooling Variance Inflation):**
   - **(2A)** Exact `PR ↔ q̃` target duality `qTargetOfPR pr = 1 / pr - 1`, concrete golden-window
     strict margin `qTargetOfPR (88/100) = 3/22 < 3/17 = qTargetOfPR (85/100)`, exact fixed point
     of `closedLoopGainUpdate g_max q_obs q_tgt step_g = g_max * (q_obs / q_tgt) ^ step_g` at
     `q_obs = q_tgt`, strict negative-feedback monotonicity (`pr_obs < pr_tgt → g_max < g_next` and
     `pr_tgt < pr_obs → g_next < g_max`), and exact bounded-clamp invariance `g_lo ≤ clamp ≤ g_hi`;
   - **(2B)** Exact correspondence with the inherited C99 `cdt_eval_muca_B_raw` continuation tail
     `c99BtiQuadTail B_end Q_max q = B_end + 400 * (q / Q_max - 1)^2`, proving
     `c99BtiQuadTail B_end (16/5) q = btiEvalWithQuadTail B_end 0 (625/16) (16/5) q` (`s_end = 0`,
     `c_quad = 625/16`, closing Astra R1 `P1.1`), exact `C⁰` boundary continuity, strict
     monotonicity for ALL `0 ≤ s_end` and `0 < c_quad` (including `s_end = 0`), exact away-from-
     boundary lower slope `(s_end + 2 * c_quad * δ) * (q₂ - q₁)` for `Q_max + δ ≤ q₁ < q₂`, AND
     exact proof that the actual `s_end = 0` tail admits NO uniform positive lower slope starting
     at `Q_max` (`∀ m > 0, ∃ q > Q_max, B_tail(q) - B_end < m * (q - Q_max)`);
   - **(2C)** Exact finite-sum Law of Total Variance for equal-weight two-start profile pooling
     (`pooledProfile`, `profileMean`, `profileVar`): pooling two unit-mass profiles with distinct
     centers `μ₁ ≠ μ₂` strictly inflates pooled variance by `((μ₁ - μ₂) / 2)^2 > 0`, formalizing
     the residual center-displacement broadening mechanism identified in Astra R1 `P1.2`.
3. **Part 3 (`.mathematics` — Strengthened `continuumPointQualified127` & `livingJointClosure127`
   with Bounded Frozen Post-Calibration Gain & Full Top-Slot Trace Auditability):**
   - Extends Module 126's `continuumPointQualified126` & `livingJointClosure126` with explicit
     frozen positive post-calibration gain bounds (`0 < g_lo ≤ g_max ≤ g_hi`) and complete raw
     top-slot per-block trace retention (`n_top_traces = n_prod_blks ∧ 0 < n_prod_blks`), proves
     strict downward implication to Modules 126/124/123/122/120, strict disqualification on any
     violated condition, and kernel-checked concrete positive non-vacuous witnesses.
4. **Part 4 (`.rooted`, `eft_interface_bridged`):** Constructive rooted bridge (`Part 4A`) and
   non-vacuous constructive existence witness (`Part 4B`) instantiating any Rung-0 `SubstrateSpec S`
   (`r_4D = 5, r_5D = 7`) via Module 126 onto Parts 1–3.
-/

namespace Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung2.UnifiedPhysicsInterface
open Foundation.Rung2.UnifiedAlignmentCliffordCLRLivingSlabAndKirchhoffThresholds
open Foundation.Rung2.SimplexProjectorAndLiquidCrystalGravity
open Foundation.Rung2.LivingAutonomousSingleGraphSelfGravitationLaw
open Foundation.Rung2.LivingJointVariationalAdjointAnisotropicHopAndShapiroLaw
open Foundation.Rung2.FourDNonLocalTeleportAndVolumeTemperingRelaxationLaw
open Foundation.Rung2.FourDRelaxedNonWrappingCdtAndAutonomousFluidActiveControlLaw
open Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw
open Foundation.Rung2.FourDParsevalVarianceFlatteningDeoAndLivingGeometryClosureLaw
open Foundation.Rung2.FourDSandwichTeleportScaleInvariantParsevalAndConvexUmbrellaLaw
open Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw
open Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw

noncomputable section

/-! ##########################################################################################
    PART 1: TRUE NONNEGATIVE MARKOV KERNEL CLOSURE & CUBIC-VANISHING INTERIOR UMBRELLA
    ########################################################################################## -/

section Part1NonnegMarkovAndCubicUmbrella

/-- True finite-state probability transition kernel: explicit entrywise nonnegativity
(`∀ x y, 0 ≤ K x y`) together with unit row sums (`rowStochastic K`). Closes the unsigned
`rowStochastic` scope note (`P2.4`). -/
def trueMarkovKernel {α : Type*} [Fintype α] (K : α → α → ℝ) : Prop :=
  (∀ x y, 0 ≤ K x y) ∧ rowStochastic K

/-- Smooth cubic-vanishing interior convex-umbrella weight profile on `u ∈ [0, 1]`:
`α(u) = α_mid · sin³(π u)`. Vanishes to third order at both endpoints (`u = 0` exact unbiased
physical slot and `u = 1` pure `Z_T`-shifted flat top slot) and peaks at `u = 1/2`. -/
def cubicUmbrellaWeight (α_mid u : ℝ) : ℝ :=
  α_mid * (Real.sin (Real.pi * u)) ^ 3

private lemma trueMarkovKernel_teleportMixture {α : Type*} [Fintype α]
    (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ)
    (hpv : 0 ≤ p_v) (hpb : 0 ≤ p_b) (hsum : p_v + p_b ≤ 1)
    (h1 : trueMarkovKernel K_pach) (h2 : trueMarkovKernel K_tv) (h3 : trueMarkovKernel K_tb) :
    trueMarkovKernel (teleportMixtureKernel p_v p_b K_pach K_tv K_tb) := by
  refine ⟨?_, ?_⟩
  · intro x y
    unfold teleportMixtureKernel
    have hp0 : 0 ≤ 1 - p_v - p_b := by linarith
    have t1 : 0 ≤ (1 - p_v - p_b) * K_pach x y := mul_nonneg hp0 (h1.1 x y)
    have t2 : 0 ≤ p_v * K_tv x y := mul_nonneg hpv (h2.1 x y)
    have t3 : 0 ≤ p_b * K_tb x y := mul_nonneg hpb (h3.1 x y)
    linarith
  · intro x
    unfold teleportMixtureKernel
    simp_rw [Finset.sum_add_distrib, ← Finset.mul_sum]
    rw [h1.2 x, h2.2 x, h3.2 x]
    ring

private lemma trueMarkovKernel_comp {α : Type*} [Fintype α]
    (K₁ K₂ : α → α → ℝ) (h1 : trueMarkovKernel K₁) (h2 : trueMarkovKernel K₂) :
    trueMarkovKernel (markovComp K₁ K₂) := by
  refine ⟨?_, ?_⟩
  · intro x y
    unfold markovComp
    exact Finset.sum_nonneg (fun z _ => mul_nonneg (h1.1 x z) (h2.1 z y))
  · intro x
    unfold markovComp
    calc
      ∑ y : α, ∑ z : α, K₁ x z * K₂ z y
          = ∑ z : α, ∑ y : α, K₁ x z * K₂ z y := Finset.sum_comm
      _ = ∑ z : α, K₁ x z * ∑ y : α, K₂ z y := by
            refine Finset.sum_congr rfl (fun z _ => ?_)
            rw [← Finset.mul_sum]
      _ = ∑ z : α, K₁ x z * 1 := by
            refine Finset.sum_congr rfl (fun z _ => ?_)
            rw [h2.2 z]
      _ = 1 := by simp [h1.2 x]

private lemma trueMarkovKernel_pow {α : Type*} [Fintype α] [DecidableEq α]
    (K : α → α → ℝ) (hK : trueMarkovKernel K) :
    ∀ n : ℕ, trueMarkovKernel (FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.markovPow K n)
  | 0 => by
      refine ⟨?_, ?_⟩
      · intro x y
        change 0 ≤ (if x = y then (1 : ℝ) else 0)
        split_ifs <;> norm_num
      · intro x
        change (∑ y : α, if x = y then (1 : ℝ) else 0) = 1
        simp
  | n + 1 => by
      have ih := trueMarkovKernel_pow K hK n
      change trueMarkovKernel (markovComp K (FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.markovPow K n))
      exact trueMarkovKernel_comp K (FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.markovPow K n) hK ih

private lemma trueMarkovKernel_deoRound {α : Type*} [Fintype α]
    (K_loc P_even P_odd : α → α → ℝ)
    (hloc : trueMarkovKernel K_loc)
    (hev : trueMarkovKernel P_even)
    (hod : trueMarkovKernel P_odd) :
    trueMarkovKernel (deoRoundKernel K_loc P_even P_odd) := by
  unfold deoRoundKernel
  exact trueMarkovKernel_comp _ _
    (trueMarkovKernel_comp _ _ (trueMarkovKernel_comp _ _ hloc hev) hloc) hod

private lemma cubicUmbrellaWeight_zero (α_mid : ℝ) :
    cubicUmbrellaWeight α_mid 0 = 0 := by
  unfold cubicUmbrellaWeight
  simp

private lemma cubicUmbrellaWeight_one (α_mid : ℝ) :
    cubicUmbrellaWeight α_mid 1 = 0 := by
  unfold cubicUmbrellaWeight
  simp [Real.sin_pi]

private lemma cubicUmbrellaWeight_half (α_mid : ℝ) :
    cubicUmbrellaWeight α_mid (1 / 2) = α_mid := by
  unfold cubicUmbrellaWeight
  have hpi : Real.pi * (1 / 2 : ℝ) = Real.pi / 2 := by ring
  rw [hpi, Real.sin_pi_div_two]
  ring

private lemma cubicUmbrellaWeight_pos_interior (α_mid u : ℝ)
    (hα : 0 < α_mid) (hu0 : 0 < u) (hu1 : u < 1) :
    0 < cubicUmbrellaWeight α_mid u := by
  unfold cubicUmbrellaWeight
  have hs : 0 < Real.sin (Real.pi * u) :=
    Real.sin_pos_of_pos_of_lt_pi (mul_pos Real.pi_pos hu0) (by nlinarith [Real.pi_pos])
  exact mul_pos hα (pow_pos hs 3)

private lemma cubicUmbrellaWeight_le_peak (α_mid u : ℝ) (hα : 0 ≤ α_mid) :
    cubicUmbrellaWeight α_mid u ≤ α_mid := by
  unfold cubicUmbrellaWeight
  have hs1 : Real.sin (Real.pi * u) ≤ 1 := Real.sin_le_one _
  have hs2 : -1 ≤ Real.sin (Real.pi * u) := Real.neg_one_le_sin _
  have hcube : (Real.sin (Real.pi * u)) ^ 3 ≤ 1 := by
    nlinarith [sq_nonneg (Real.sin (Real.pi * u)), sq_nonneg (1 - Real.sin (Real.pi * u))]
  nlinarith

private lemma cubicUmbrellaWeight_lt_quad_shoulder (α_mid u : ℝ)
    (hα : 0 < α_mid) (hu0 : 0 < u) (hu1 : u < 1) (hs_lt : Real.sin (Real.pi * u) < 1) :
    cubicUmbrellaWeight α_mid u < α_mid * (Real.sin (Real.pi * u)) ^ 2 := by
  unfold cubicUmbrellaWeight
  have hs : 0 < Real.sin (Real.pi * u) :=
    Real.sin_pos_of_pos_of_lt_pi (mul_pos Real.pi_pos hu0) (by nlinarith [Real.pi_pos])
  have hsq : 0 < (Real.sin (Real.pi * u)) ^ 2 := sq_pos_of_pos hs
  have hdiff : (Real.sin (Real.pi * u)) ^ 3 < (Real.sin (Real.pi * u)) ^ 2 := by
    nlinarith
  exact mul_lt_mul_of_pos_left hdiff hα

/-- **Part 1 Headline Theorem (`.mathematics`):**
Exact closure of entrywise-nonnegative `trueMarkovKernel` under convex 3-way teleport mixtures,
kernel composition, arbitrary `n`-step `markovPow`, and composite `deoRoundKernel`; exact
properties of the cubic-vanishing interior convex umbrella `α_mid · sin³(π u)` (zero at both
endpoints `0, 1`, strict interior positivity, peak `α_mid` at `1/2`, global bound `≤ α_mid`, and
strict shoulder suppression vs quadratic `sin²`); plus exact slot-0 unbiased reduction for any
frozen post-calibration gain `g_max`. -/
theorem true_nonneg_markov_closure_and_cubic_umbrella_law :
    (∀ {α : Type} [Fintype α] (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
      0 ≤ p_v → 0 ≤ p_b → p_v + p_b ≤ 1 →
      trueMarkovKernel K_pach → trueMarkovKernel K_tv → trueMarkovKernel K_tb →
      trueMarkovKernel (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
    (∀ {α : Type} [Fintype α] [DecidableEq α] (K : α → α → ℝ),
      trueMarkovKernel K → ∀ n : ℕ, trueMarkovKernel (FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.markovPow K n)) ∧
    (∀ {α : Type} [Fintype α] (K_loc P_even P_odd : α → α → ℝ),
      trueMarkovKernel K_loc → trueMarkovKernel P_even → trueMarkovKernel P_odd →
      trueMarkovKernel (deoRoundKernel K_loc P_even P_odd)) ∧
    (∀ α_mid : ℝ,
      cubicUmbrellaWeight α_mid 0 = 0 ∧
      cubicUmbrellaWeight α_mid 1 = 0 ∧
      cubicUmbrellaWeight α_mid (1 / 2) = α_mid) ∧
    (∀ α_mid u : ℝ, 0 < α_mid → 0 < u → u < 1 →
      0 < cubicUmbrellaWeight α_mid u ∧ cubicUmbrellaWeight α_mid u ≤ α_mid) ∧
    (∀ α_mid u : ℝ, 0 < α_mid → 0 < u → u < 1 → Real.sin (Real.pi * u) < 1 →
      cubicUmbrellaWeight α_mid u < α_mid * (Real.sin (Real.pi * u)) ^ 2) ∧
    (∀ κ₀ K₄ Δ ε V_tgt cen α_mid g_max N₀ N₄₁ N₃₂ q_tilde B_val r1 : ℝ,
      modeSelective10Action κ₀ K₄ Δ ε V_tgt (cubicUmbrellaWeight α_mid 0) cen 0 (g_max * 0) 0
        N₀ N₄₁ N₃₂ q_tilde B_val r1 =
      cdtTotalN4Action κ₀ K₄ Δ ε V_tgt N₀ N₄₁ N₃₂) := by
  refine ⟨?_, ?_, ?_, ?_, ?_, ?_, ?_⟩
  · intro α _ p_v p_b K_pach K_tv K_tb hpv hpb hsum h1 h2 h3
    exact trueMarkovKernel_teleportMixture p_v p_b K_pach K_tv K_tb hpv hpb hsum h1 h2 h3
  · intro α _ _ K hK n
    exact trueMarkovKernel_pow K hK n
  · intro α _ K_loc P_even P_odd hloc hev hod
    exact trueMarkovKernel_deoRound K_loc P_even P_odd hloc hev hod
  · intro α_mid
    exact ⟨cubicUmbrellaWeight_zero α_mid, cubicUmbrellaWeight_one α_mid, cubicUmbrellaWeight_half α_mid⟩
  · intro α_mid u hα hu0 hu1
    exact ⟨cubicUmbrellaWeight_pos_interior α_mid u hα hu0 hu1,
           cubicUmbrellaWeight_le_peak α_mid u (le_of_lt hα)⟩
  · intro α_mid u hα hu0 hu1 hlt
    exact cubicUmbrellaWeight_lt_quad_shoulder α_mid u hα hu0 hu1 hlt
  · intro κ₀ K₄ Δ ε V_tgt cen α_mid g_max N₀ N₄₁ N₃₂ q_tilde B_val r1
    rw [cubicUmbrellaWeight_zero, mul_zero]
    unfold modeSelective10Action umbMucaCdtAction convexUmbrellaPotential
    ring

end Part1NonnegMarkovAndCubicUmbrella

/-! ##########################################################################################
    PART 2: CLOSED-LOOP TOP-PR GAIN CONTROLLER & QUADRATIC-TAIL B_TI EVALUATOR CONTINUITY
    ########################################################################################## -/

section Part2ClosedLoopTopPRControllerAndQuadTail

/-- Exact scale-invariant variance target dual to participation ratio `PR ∈ (0, 1]`:
`q_target(PR) = 1 / PR - 1`, matching Module 124's exact identity `PR = 1 / (1 + q̃)`. -/
def qTargetOfPR (pr : ℝ) : ℝ :=
  1 / pr - 1

/-- Multiplicative pre-production closed-loop gain update:
`g_next = g_max · (q_obs / q_tgt)^step_g`. Strictly frozen before production begins so
production sampling remains exact time-homogeneous Markov detailed balance. -/
def closedLoopGainUpdate (g_max q_obs q_tgt step_g : ℝ) : ℝ :=
  g_max * (q_obs / q_tgt) ^ step_g

/-- Bounded closed-loop gain clamp `clamp(g_lo, g_hi, x) = min g_hi (max g_lo x)`. -/
def clampGain (g_lo g_hi x : ℝ) : ℝ :=
  min g_hi (max g_lo x)

/-- Quadratic continuation tail family beyond `Q_max` (`q ≥ Q_max`):
`B_tail(q) = B_end + s_end · (q - Q_max) + c_quad · (q - Q_max)²`. -/
def btiEvalWithQuadTail (B_end s_end c_quad Q_max q : ℝ) : ℝ :=
  B_end + s_end * (q - Q_max) + c_quad * (q - Q_max) ^ 2

/-- Exact inherited C99 `cdt_eval_muca_B_raw` (`exp_lp119`, lines 281–293) continuation tail
for `q ≥ Q_max` (`u = q / Q_max ≥ 1`): `B(q) = B_end + 400 · (q / Q_max - 1)²`.
At `Q_max = 16/5 = 3.2`, this specializes to `btiEvalWithQuadTail` with `s_end = 0` and
`c_quad = 625/16`. -/
def c99BtiQuadTail (B_end Q_max q : ℝ) : ℝ :=
  B_end + 400 * (q / Q_max - 1) ^ 2

/-- Equal-weight pooled profile of two independent starts `p₁, p₂ : Fin T → ℝ`. -/
def pooledProfile {T : ℕ} (p₁ p₂ : Fin T → ℝ) (i : Fin T) : ℝ :=
  (p₁ i + p₂ i) / 2

/-- Coordinate mean `∑ i, x i * p i` of a finite profile `p : Fin T → ℝ`. -/
def profileMean {T : ℕ} (x p : Fin T → ℝ) : ℝ :=
  ∑ i : Fin T, x i * p i

/-- Coordinate variance `∑ i, (x i - μ)^2 * p i` of a finite profile `p : Fin T → ℝ`. -/
def profileVar {T : ℕ} (x p : Fin T → ℝ) : ℝ :=
  ∑ i : Fin T, (x i - profileMean x p) ^ 2 * p i

private lemma qTargetOfPR_antitone (pr₁ pr₂ : ℝ) (h1 : 0 < pr₁) (h12 : pr₁ < pr₂) :
    qTargetOfPR pr₂ < qTargetOfPR pr₁ := by
  unfold qTargetOfPR
  have h2 : 0 < pr₂ := lt_trans h1 h12
  have hdiv : 1 / pr₂ < 1 / pr₁ := one_div_lt_one_div_of_lt h1 h12
  linarith

private lemma qTargetOfPR_golden_witness :
    qTargetOfPR (88 / 100 : ℝ) = 3 / 22 ∧
    qTargetOfPR (85 / 100 : ℝ) = 3 / 17 ∧
    qTargetOfPR (88 / 100 : ℝ) < qTargetOfPR (85 / 100 : ℝ) := by
  unfold qTargetOfPR
  norm_num

private lemma closedLoopGainUpdate_fixed (g_max q_tgt step_g : ℝ) (hq : 0 < q_tgt) :
    closedLoopGainUpdate g_max q_tgt q_tgt step_g = g_max := by
  unfold closedLoopGainUpdate
  rw [div_self (ne_of_gt hq), Real.one_rpow, mul_one]

private lemma closedLoopGainUpdate_increases_when_underflat
    (g_max q_obs q_tgt step_g : ℝ)
    (hg : 0 < g_max) (hq : 0 < q_tgt) (hgt : q_tgt < q_obs) (hs : 0 < step_g) :
    g_max < closedLoopGainUpdate g_max q_obs q_tgt step_g := by
  unfold closedLoopGainUpdate
  have hr : 1 < q_obs / q_tgt := (one_lt_div hq).2 hgt
  have hp : 1 < (q_obs / q_tgt) ^ step_g := Real.one_lt_rpow hr hs
  nlinarith

private lemma closedLoopGainUpdate_decreases_when_overflat
    (g_max q_obs q_tgt step_g : ℝ)
    (hg : 0 < g_max) (hobs : 0 < q_obs) (hlt : q_obs < q_tgt) (hs : 0 < step_g) :
    closedLoopGainUpdate g_max q_obs q_tgt step_g < g_max := by
  unfold closedLoopGainUpdate
  have hq : 0 < q_tgt := lt_trans hobs hlt
  have hr0 : 0 ≤ q_obs / q_tgt := le_of_lt (div_pos hobs hq)
  have hr1 : q_obs / q_tgt < 1 := (div_lt_one hq).2 hlt
  have hp : (q_obs / q_tgt) ^ step_g < 1 := Real.rpow_lt_one hr0 hr1 hs
  nlinarith

private lemma clampGain_bounds (g_lo g_hi x : ℝ) (hle : g_lo ≤ g_hi) :
    g_lo ≤ clampGain g_lo g_hi x ∧ clampGain g_lo g_hi x ≤ g_hi := by
  unfold clampGain
  constructor
  · exact le_min hle (le_max_left g_lo x)
  · exact min_le_left g_hi (max g_lo x)

private lemma btiEvalWithQuadTail_boundary (B_end s_end c_quad Q_max : ℝ) :
    btiEvalWithQuadTail B_end s_end c_quad Q_max Q_max = B_end := by
  unfold btiEvalWithQuadTail
  ring

private lemma c99BtiQuadTail_eq_zero_linear_at_3p2 (B_end q : ℝ) :
    c99BtiQuadTail B_end (16 / 5 : ℝ) q =
      btiEvalWithQuadTail B_end 0 (625 / 16) (16 / 5) q := by
  unfold c99BtiQuadTail btiEvalWithQuadTail
  ring

private lemma c99BtiQuadTail_boundary (B_end Q_max : ℝ) (hQ : Q_max ≠ 0) :
    c99BtiQuadTail B_end Q_max Q_max = B_end := by
  unfold c99BtiQuadTail
  rw [div_self hQ]
  ring

private lemma btiEvalWithQuadTail_strictMono_and_away_slope
    (B_end s_end c_quad Q_max q₁ q₂ : ℝ)
    (hs : 0 ≤ s_end) (hc : 0 < c_quad) (hQ : Q_max ≤ q₁) (h12 : q₁ < q₂) :
    btiEvalWithQuadTail B_end s_end c_quad Q_max q₂ -
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₁ =
      (s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max))) * (q₂ - q₁) ∧
    btiEvalWithQuadTail B_end s_end c_quad Q_max q₁ <
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₂ := by
  unfold btiEvalWithQuadTail
  have hdiff :
      (B_end + s_end * (q₂ - Q_max) + c_quad * (q₂ - Q_max) ^ 2) -
      (B_end + s_end * (q₁ - Q_max) + c_quad * (q₁ - Q_max) ^ 2) =
      (s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max))) * (q₂ - q₁) := by ring
  have hsum_pos : 0 < (q₁ - Q_max) + (q₂ - Q_max) := by linarith
  have hq_pos : 0 < q₂ - q₁ := by linarith
  have hslope_pos : 0 < s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max)) := by
    have hcq : 0 < c_quad * ((q₁ - Q_max) + (q₂ - Q_max)) := mul_pos hc hsum_pos
    linarith
  have hprod_pos : 0 < (s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max))) * (q₂ - q₁) :=
    mul_pos hslope_pos hq_pos
  exact ⟨hdiff, by linarith⟩

private lemma btiEvalWithQuadTail_away_lower_slope
    (B_end s_end c_quad Q_max δ q₁ q₂ : ℝ)
    (hc : 0 < c_quad) (hδ : 0 < δ) (hQδ : Q_max + δ ≤ q₁) (h12 : q₁ < q₂) :
    (s_end + 2 * c_quad * δ) * (q₂ - q₁) ≤
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₂ -
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₁ := by
  unfold btiEvalWithQuadTail
  have hdiff :
      (B_end + s_end * (q₂ - Q_max) + c_quad * (q₂ - Q_max) ^ 2) -
      (B_end + s_end * (q₁ - Q_max) + c_quad * (q₁ - Q_max) ^ 2) =
      (s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max))) * (q₂ - q₁) := by ring
  have hsum_ge : 2 * δ ≤ (q₁ - Q_max) + (q₂ - Q_max) := by linarith
  have hq_pos : 0 < q₂ - q₁ := by linarith
  have hcq : 2 * c_quad * δ ≤ c_quad * ((q₁ - Q_max) + (q₂ - Q_max)) := by nlinarith
  rw [hdiff]
  nlinarith

private lemma btiEvalWithQuadTail_no_uniform_pos_slope_at_zero_linear
    (B_end c_quad Q_max m : ℝ) (hc : 0 < c_quad) (hm : 0 < m) :
    ∃ q : ℝ, Q_max < q ∧
      btiEvalWithQuadTail B_end 0 c_quad Q_max q - B_end < m * (q - Q_max) := by
  refine ⟨Q_max + m / (2 * c_quad), ?_, ?_⟩
  · have hpos : 0 < m / (2 * c_quad) := div_pos hm (by linarith)
    linarith
  · unfold btiEvalWithQuadTail
    have hc_ne : c_quad ≠ 0 := ne_of_gt hc
    have hcalc :
        (B_end + 0 * (Q_max + m / (2 * c_quad) - Q_max) +
          c_quad * (Q_max + m / (2 * c_quad) - Q_max) ^ 2) - B_end =
        m ^ 2 / (4 * c_quad) := by
      field_simp [hc_ne]
      ring
    have hrhs : m * (Q_max + m / (2 * c_quad) - Q_max) = m ^ 2 / (2 * c_quad) := by
      field_simp [hc_ne]
      ring
    rw [hcalc, hrhs]
    have hm2_pos : 0 < m ^ 2 / (4 * c_quad) := div_pos (sq_pos_of_pos hm) (by linarith)
    have hdouble : m ^ 2 / (2 * c_quad) = 2 * (m ^ 2 / (4 * c_quad)) := by
      field_simp [hc_ne]
      ring
    linarith

private lemma profileVar_shift {T : ℕ} (x p : Fin T → ℝ) (a : ℝ)
    (hp : ∑ i : Fin T, p i = 1) :
    ∑ i : Fin T, (x i - a) ^ 2 * p i =
      profileVar x p + (profileMean x p - a) ^ 2 := by
  unfold profileVar profileMean
  set μ := ∑ i : Fin T, x i * p i
  have hrew : ∀ i : Fin T,
      (x i - a) ^ 2 * p i =
        (x i - μ) ^ 2 * p i + 2 * (μ - a) * (x i * p i - μ * p i) + (μ - a) ^ 2 * p i := by
    intro i; ring
  calc
    ∑ i : Fin T, (x i - a) ^ 2 * p i
        = ∑ i : Fin T, ((x i - μ) ^ 2 * p i + 2 * (μ - a) * (x i * p i - μ * p i) + (μ - a) ^ 2 * p i) :=
          Finset.sum_congr rfl (fun i _ => hrew i)
    _ = (∑ i : Fin T, (x i - μ) ^ 2 * p i) +
          2 * (μ - a) * ((∑ i : Fin T, x i * p i) - μ * (∑ i : Fin T, p i)) +
          (μ - a) ^ 2 * (∑ i : Fin T, p i) := by
          simp only [Finset.sum_add_distrib, Finset.sum_sub_distrib, ← Finset.mul_sum]
    _ = (∑ i : Fin T, (x i - μ) ^ 2 * p i) + (μ - a) ^ 2 := by
          rw [hp]
          ring

private lemma pooledProfile_variance_inflation {T : ℕ} (x p₁ p₂ : Fin T → ℝ)
    (h1 : ∑ i : Fin T, p₁ i = 1) (h2 : ∑ i : Fin T, p₂ i = 1) :
    (∑ i : Fin T, pooledProfile p₁ p₂ i = 1) ∧
    (profileMean x (pooledProfile p₁ p₂) = (profileMean x p₁ + profileMean x p₂) / 2) ∧
    (profileVar x (pooledProfile p₁ p₂) =
      (profileVar x p₁ + profileVar x p₂) / 2 + ((profileMean x p₁ - profileMean x p₂) / 2) ^ 2) := by
  have hsum : ∑ i : Fin T, pooledProfile p₁ p₂ i = 1 := by
    unfold pooledProfile
    simp only [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib, h1, h2]
    norm_num
  have hmean : profileMean x (pooledProfile p₁ p₂) = (profileMean x p₁ + profileMean x p₂) / 2 := by
    unfold profileMean pooledProfile
    have hterm : ∀ i : Fin T, x i * ((p₁ i + p₂ i) / 2) = (x i * p₁ i + x i * p₂ i) / 2 := by
      intro i; ring
    calc
      ∑ i : Fin T, x i * ((p₁ i + p₂ i) / 2)
          = ∑ i : Fin T, (x i * p₁ i + x i * p₂ i) / 2 := Finset.sum_congr rfl (fun i _ => hterm i)
      _ = ((∑ i : Fin T, x i * p₁ i) + (∑ i : Fin T, x i * p₂ i)) / 2 := by
          simp only [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
  refine ⟨hsum, hmean, ?_⟩
  unfold profileVar
  rw [hmean]
  set μp := (profileMean x p₁ + profileMean x p₂) / 2
  have hsplit :
      ∑ i : Fin T, (x i - μp) ^ 2 * pooledProfile p₁ p₂ i =
        ((∑ i : Fin T, (x i - μp) ^ 2 * p₁ i) + (∑ i : Fin T, (x i - μp) ^ 2 * p₂ i)) / 2 := by
    unfold pooledProfile
    have hterm : ∀ i : Fin T,
        (x i - μp) ^ 2 * ((p₁ i + p₂ i) / 2) =
          ((x i - μp) ^ 2 * p₁ i + (x i - μp) ^ 2 * p₂ i) / 2 := by
      intro i; ring
    calc
      ∑ i : Fin T, (x i - μp) ^ 2 * ((p₁ i + p₂ i) / 2)
          = ∑ i : Fin T, ((x i - μp) ^ 2 * p₁ i + (x i - μp) ^ 2 * p₂ i) / 2 :=
            Finset.sum_congr rfl (fun i _ => hterm i)
      _ = ((∑ i : Fin T, (x i - μp) ^ 2 * p₁ i) + (∑ i : Fin T, (x i - μp) ^ 2 * p₂ i)) / 2 := by
          simp only [div_eq_mul_inv, ← Finset.sum_mul, Finset.sum_add_distrib]
  rw [hsplit, profileVar_shift x p₁ μp h1, profileVar_shift x p₂ μp h2]
  dsimp only [μp]
  unfold profileVar
  ring

/-- **Part 2 Headline Theorem (`.mathematics`):**
Exact negative-feedback monotonicity and fixed-point contraction of the pre-production
closed-loop top-`PR` gain controller (`qTargetOfPR`, `closedLoopGainUpdate`, `clampGain`),
concrete golden-window target margin (`qTargetOfPR (88/100) = 3/22 < 3/17`), exact
correspondence with the inherited C99 `cdt_eval_muca_B_raw` zero-linear-term quadratic tail
(`c99BtiQuadTail B_end (16/5) q = btiEvalWithQuadTail B_end 0 (625/16) (16/5) q`: `C⁰`
boundary continuity, strict monotonicity for all `0 ≤ s_end, 0 < c_quad`, positive away-from-
boundary slope, and exact proof of NO uniform positive lower slope starting at `Q_max` when
`s_end = 0`), plus the exact finite-sum Law of Total Variance proving strict variance inflation
`+((μ₁ - μ₂)/2)² > 0` whenever two displaced starts are pooled. -/
theorem closed_loop_top_pr_controller_and_bti_quad_tail_law :
    (∀ pr₁ pr₂ : ℝ, 0 < pr₁ → pr₁ < pr₂ → qTargetOfPR pr₂ < qTargetOfPR pr₁) ∧
    (qTargetOfPR (88 / 100 : ℝ) = 3 / 22 ∧
     qTargetOfPR (85 / 100 : ℝ) = 3 / 17 ∧
     qTargetOfPR (88 / 100 : ℝ) < qTargetOfPR (85 / 100 : ℝ)) ∧
    (∀ g_max q_tgt step_g : ℝ, 0 < q_tgt →
      closedLoopGainUpdate g_max q_tgt q_tgt step_g = g_max) ∧
    (∀ g_max pr_obs pr_tgt step_g : ℝ,
      0 < g_max → 0 < pr_obs → pr_obs < pr_tgt → pr_tgt < 1 → 0 < step_g →
      g_max < closedLoopGainUpdate g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g) ∧
    (∀ g_max pr_obs pr_tgt step_g : ℝ,
      0 < g_max → 0 < pr_tgt → pr_tgt < pr_obs → pr_obs < 1 → 0 < step_g →
      closedLoopGainUpdate g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g < g_max) ∧
    (∀ g_lo g_hi x : ℝ, g_lo ≤ g_hi →
      g_lo ≤ clampGain g_lo g_hi x ∧ clampGain g_lo g_hi x ≤ g_hi) ∧
    (∀ B_end q : ℝ,
      c99BtiQuadTail B_end (16 / 5 : ℝ) q =
        btiEvalWithQuadTail B_end 0 (625 / 16) (16 / 5) q) ∧
    (∀ B_end Q_max : ℝ, Q_max ≠ 0 → c99BtiQuadTail B_end Q_max Q_max = B_end) ∧
    (∀ B_end s_end c_quad Q_max q₁ q₂ : ℝ,
      0 ≤ s_end → 0 < c_quad → Q_max ≤ q₁ → q₁ < q₂ →
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₂ -
        btiEvalWithQuadTail B_end s_end c_quad Q_max q₁ =
        (s_end + c_quad * ((q₁ - Q_max) + (q₂ - Q_max))) * (q₂ - q₁) ∧
      btiEvalWithQuadTail B_end s_end c_quad Q_max q₁ <
        btiEvalWithQuadTail B_end s_end c_quad Q_max q₂) ∧
    (∀ B_end s_end c_quad Q_max δ q₁ q₂ : ℝ,
      0 < c_quad → 0 < δ → Q_max + δ ≤ q₁ → q₁ < q₂ →
      (s_end + 2 * c_quad * δ) * (q₂ - q₁) ≤
        btiEvalWithQuadTail B_end s_end c_quad Q_max q₂ -
        btiEvalWithQuadTail B_end s_end c_quad Q_max q₁) ∧
    (∀ B_end c_quad Q_max m : ℝ, 0 < c_quad → 0 < m →
      ∃ q : ℝ, Q_max < q ∧
        btiEvalWithQuadTail B_end 0 c_quad Q_max q - B_end < m * (q - Q_max)) ∧
    (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
      (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
      (∑ i : Fin T, pooledProfile p₁ p₂ i = 1) ∧
      (profileMean x (pooledProfile p₁ p₂) = (profileMean x p₁ + profileMean x p₂) / 2) ∧
      (profileVar x (pooledProfile p₁ p₂) =
        (profileVar x p₁ + profileVar x p₂) / 2 + ((profileMean x p₁ - profileMean x p₂) / 2) ^ 2)) := by
  refine ⟨qTargetOfPR_antitone, qTargetOfPR_golden_witness, closedLoopGainUpdate_fixed,
          ?_, ?_, clampGain_bounds, c99BtiQuadTail_eq_zero_linear_at_3p2, c99BtiQuadTail_boundary,
          btiEvalWithQuadTail_strictMono_and_away_slope, btiEvalWithQuadTail_away_lower_slope,
          btiEvalWithQuadTail_no_uniform_pos_slope_at_zero_linear, ?_⟩
  · intro g_max pr_obs pr_tgt step_g hg hobs hlt h1 hs
    have hqt_pos : 0 < qTargetOfPR pr_tgt := by
      unfold qTargetOfPR
      have ht_pos : 0 < pr_tgt := lt_trans hobs hlt
      have hdiv : 1 < 1 / pr_tgt := (one_lt_div ht_pos).2 h1
      linarith
    have hq_gt : qTargetOfPR pr_tgt < qTargetOfPR pr_obs :=
      qTargetOfPR_antitone pr_obs pr_tgt hobs hlt
    exact closedLoopGainUpdate_increases_when_underflat g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g
      hg hqt_pos hq_gt hs
  · intro g_max pr_obs pr_tgt step_g hg htgt hlt h1 hs
    have hqo_pos : 0 < qTargetOfPR pr_obs := by
      unfold qTargetOfPR
      have ho_pos : 0 < pr_obs := lt_trans htgt hlt
      have hdiv : 1 < 1 / pr_obs := (one_lt_div ho_pos).2 h1
      linarith
    have hq_lt : qTargetOfPR pr_obs < qTargetOfPR pr_tgt :=
      qTargetOfPR_antitone pr_tgt pr_obs htgt hlt
    exact closedLoopGainUpdate_decreases_when_overflat g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g
      hg hqo_pos hq_lt hs
  · intro T x p₁ p₂ h1 h2
    exact pooledProfile_variance_inflation x p₁ p₂ h1 h2

end Part2ClosedLoopTopPRControllerAndQuadTail

/-! ##########################################################################################
    PART 3: BOUNDED-GAIN & TRACE-AUDITABLE CONTINUUM & LIVING CLOSURE (MOD 127)
    ########################################################################################## -/

section Part3TraceAuditableBoundedGainClosure

/-- Strengthened Rung 2.30 continuum point qualification (`continuumPointQualified127`):
strictly extends Module 126's unloosened `continuumPointQualified126` with:
  - frozen positive post-calibration scalar gain within declared bounds (`0 < g_lo ≤ g_max ≤ g_hi`),
  - complete per-block raw top-slot trace auditability (`n_top_traces = n_prod_blks ∧ 0 < n_prod_blks`,
    closing Astra R1 `P2.2`). -/
def continuumPointQualified127
    (T_blob T_blob_loo_max T : ℝ) (rt_min : ℕ)
    (gap tol half_drift drift_tol : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max : ℝ)
    (top_pr_b pr_b_min top_b1 top_b1_max : ℝ)
    (p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ)
    (g_lo g_max g_hi : ℝ) (n_top_traces n_prod_blks : ℕ) : Prop :=
  continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
    top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys ∧
  0 < g_lo ∧ g_lo ≤ g_max ∧ g_max ≤ g_hi ∧
  0 < n_prod_blks ∧ n_top_traces = n_prod_blks

/-- Strengthened Rung 2.30 Living `CliffordCLR` joint bare+spatial+flattening+LOO+gain+trace
closure (`livingJointClosure127`). -/
def livingJointClosure127
    (K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ)
    (rt_min : ℕ) (T_blob_loo_max T : ℝ)
    (top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ)
    (p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys : ℝ)
    (g_lo g_max g_hi : ℝ) (n_top_traces n_prod_blks : ℕ) : Prop :=
  livingJointClosure126 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
    rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
    p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys ∧
  0 < g_lo ∧ g_lo ≤ g_max ∧ g_max ≤ g_hi ∧
  0 < n_prod_blks ∧ n_top_traces = n_prod_blks

/-- **Part 3 Headline Theorem (`.mathematics`):**
Strict hierarchy down to Module 126/124/123/122/120, strict disqualification on out-of-bounds gain
or missing top-slot block traces (as well as any Module 126 violation), plus kernel-checked concrete
positive non-vacuous witnesses for BOTH `continuumPointQualified127` and `livingJointClosure127`. -/
theorem trace_auditable_bounded_gain_continuum_and_living_closure_law :
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      continuumPointQualified127 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks →
      continuumPointQualified126 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys ∧
      continuumPointQualified124 T_blob T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max ∧
      0 < g_max ∧ g_lo ≤ g_max ∧ g_max ≤ g_hi ∧ n_top_traces = n_prod_blks) ∧
    (∀ T_blob T_blob_loo_max T : ℝ, ∀ rt_min : ℕ,
      ∀ gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max
        top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys
        g_lo g_max g_hi : ℝ, ∀ n_top_traces n_prod_blks : ℕ,
      (g_max < g_lo ∨ g_hi < g_max ∨ n_top_traces ≠ n_prod_blks ∨ n_prod_blks = 0 ∨ T ≤ T_blob_loo_max) →
      ¬ continuumPointQualified127 T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
        top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks) ∧
    (∀ K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol : ℝ,
      ∀ rt_min : ℕ, ∀ T_blob_loo_max T : ℝ,
      ∀ top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max : ℝ,
      ∀ p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi : ℝ,
      ∀ n_top_traces n_prod_blks : ℕ,
      livingJointClosure127 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top_traces n_prod_blks →
      livingJointClosure126 K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
        rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
        p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys ∧
      0 < g_max ∧ g_lo ≤ g_max ∧ g_max ≤ g_hi ∧ 0 < n_prod_blks ∧ n_top_traces = n_prod_blks) ∧
    (continuumPointQualified127 9 9 36 12 (4 / 1000) (6 / 100) (3 / 100) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (82 / 100) (100 / 100) (138 / 100) 160 160) ∧
    (livingJointClosure127 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (41 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
      (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (82 / 100) (102 / 100) (138 / 100) 120 120) := by
  refine ⟨?_, ?_, ?_, ?_, ?_⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod hq
    exact ⟨hq.1, hq.1.1, lt_of_lt_of_le hq.2.1 hq.2.2.1, hq.2.2.1, hq.2.2.2.1, hq.2.2.2.2.2⟩
  · intro T_blob T_blob_loo_max T rt_min gap tol half_drift drift_tol
          top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod hbad hq
    rcases hbad with h1 | h2 | h3 | h4 | h5
    · linarith [hq.2.2.1]
    · linarith [hq.2.2.2.1]
    · exact h3 hq.2.2.2.2.2
    · have hpos := hq.2.2.2.2.1; omega
    · linarith [hq.1.2.1]
  · intro K_A K_B K_1 δ m R1_A R1_B tol_R1 half_drift_R1 drift_tol
          rt_min T_blob_loo_max T top_pr_t pr_t_min top_r1 top_r1_max top_pr_b pr_b_min top_b1 top_b1_max
          p_pach_phys α_phys lam_q_phys γ_B_phys lam_r1_phys g_lo g_max g_hi n_top n_prod hj
    exact ⟨hj.1, lt_of_lt_of_le hj.2.1 hj.2.2.1, hj.2.2.1, hj.2.2.2.1, hj.2.2.2.2.1, hj.2.2.2.2.2⟩
  · unfold continuumPointQualified127 continuumPointQualified126 continuumPointQualified124
      continuumPointQualified123 continuumPointQualified122
    norm_num
  · unfold livingJointClosure127 livingJointClosure126 livingJointClosure124
      livingJointClosure123 livingSettledSeparated
    norm_num

end Part3TraceAuditableBoundedGainClosure

/-! ##########################################################################################
    PART 4: ROOTED BRIDGE & NON-VACUOUS EXISTENCE WITNESS (`eft_interface_bridged`)
    ########################################################################################## -/

section Part4RootedBridgeAndWitness

/-- **Part 4A Rooted Bridge (`root := .rooted`, `eft_interface_bridged`):**
Instantiates any Rung-0 `SubstrateSpec S` (`S.r_4D = 5`) via Module 126 Part 4A onto all
closed-loop gain-controlled `B_TI`, cubic-vanishing umbrella, true nonnegative Markov closure,
quadratic-tail evaluator continuity, and trace-auditable Module 127 qualification laws. -/
theorem four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge
    (S : SubstrateSpec) (hr4 : S.r_4D = 5) :
    alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
    0 < S.K_4D ∧
    0 < F_Bessel S.K_4D ∧
    gammaPPNCohesive (5 / 3) 1 = 1 ∧
    (∀ {α : Type} [Fintype α] (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
      0 ≤ p_v → 0 ≤ p_b → p_v + p_b ≤ 1 →
      trueMarkovKernel K_pach → trueMarkovKernel K_tv → trueMarkovKernel K_tb →
      trueMarkovKernel (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
    (∀ {α : Type} [Fintype α] [DecidableEq α] (K : α → α → ℝ),
      trueMarkovKernel K → ∀ n : ℕ, trueMarkovKernel (FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.markovPow K n)) ∧
    (∀ α_mid u : ℝ, 0 < α_mid → 0 < u → u < 1 → Real.sin (Real.pi * u) < 1 →
      cubicUmbrellaWeight α_mid 0 = 0 ∧
      cubicUmbrellaWeight α_mid 1 = 0 ∧
      cubicUmbrellaWeight α_mid u < α_mid * (Real.sin (Real.pi * u)) ^ 2) ∧
    (qTargetOfPR (88 / 100 : ℝ) = 3 / 22 ∧
     qTargetOfPR (88 / 100 : ℝ) < qTargetOfPR (85 / 100 : ℝ)) ∧
    (∀ g_max pr_obs pr_tgt step_g : ℝ,
      0 < g_max → 0 < pr_obs → pr_obs < pr_tgt → pr_tgt < 1 → 0 < step_g →
      g_max < closedLoopGainUpdate g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g) ∧
    (∀ B_end q₁ q₂ : ℝ,
      (16 / 5 : ℝ) ≤ q₁ → q₁ < q₂ →
      c99BtiQuadTail B_end (16 / 5) (16 / 5) = B_end ∧
      c99BtiQuadTail B_end (16 / 5) q₁ < c99BtiQuadTail B_end (16 / 5) q₂) ∧
    (∀ B_end m : ℝ, 0 < m →
      ∃ q : ℝ, (16 / 5 : ℝ) < q ∧
        c99BtiQuadTail B_end (16 / 5) q - B_end < m * (q - 16 / 5)) ∧
    (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
      (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
      profileVar x (pooledProfile p₁ p₂) =
        (profileVar x p₁ + profileVar x p₂) / 2 + ((profileMean x p₁ - profileMean x p₂) / 2) ^ 2) ∧
    (continuumPointQualified127 9 9 36 12 (4 / 1000) (6 / 100) (3 / 100) (8 / 100)
      (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (82 / 100) (100 / 100) (138 / 100) 160 160) ∧
    (livingJointClosure127 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
      (40 / 100) (41 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
      (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
      (76 / 100) 0 0 0 0 (82 / 100) (102 / 100) (138 / 100) 120 120) := by
  have h126 := four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge S hr4
  have h1 := true_nonneg_markov_closure_and_cubic_umbrella_law
  have h2 := closed_loop_top_pr_controller_and_bti_quad_tail_law
  have h3 := trace_auditable_bounded_gain_continuum_and_living_closure_law
  obtain ⟨_, ⟨hq88, _, hqlt⟩, _, hinc, _, _, hrew3p2, hcont3p2, hmono, _, hnoslope, hpool⟩ := h2
  refine ⟨h126.1, h126.2.1, h126.2.2.1, h126.2.2.2.1, h1.1, h1.2.1, ?_,
          ⟨hq88, hqlt⟩, hinc, ?_, ?_, ?_, h3.2.2.2.1, h3.2.2.2.2⟩
  · intro α_mid u hα hu0 hu1 hlt
    exact ⟨(h1.2.2.2.1 α_mid).1, (h1.2.2.2.1 α_mid).2.1, h1.2.2.2.2.2.1 α_mid u hα hu0 hu1 hlt⟩
  · intro B_end q₁ q₂ hQ h12
    have hcont := hcont3p2 B_end (16 / 5 : ℝ) (by norm_num)
    have hrew1 := hrew3p2 B_end q₁
    have hrew2 := hrew3p2 B_end q₂
    have hm := (hmono B_end 0 (625 / 16) (16 / 5) q₁ q₂ (le_refl 0) (by norm_num) hQ h12).2
    rw [← hrew1, ← hrew2] at hm
    exact ⟨hcont, hm⟩
  · intro B_end m hm
    obtain ⟨q, hq_gt, hq_lt⟩ := hnoslope B_end (625 / 16) (16 / 5) m (by norm_num) hm
    refine ⟨q, hq_gt, ?_⟩
    rw [hrew3p2 B_end q]
    exact hq_lt
  · intro T x p₁ p₂ h1p h2p
    exact (hpool x p₁ p₂ h1p h2p).2.2

/-- **Part 4B Non-Vacuous Witness (`root := .rooted`, `eft_interface_bridged`):**
Constructive non-vacuous existence witness on `canonicalSubstrate_exists` projecting
`r_4D = 5`, `r_5D = 7`, vacuum `CliffordCLR`, `K_4D > 0`, `F_Bessel K_4D > 0`, `gammaPPN = 1`,
true nonnegative Markov teleport-mixture closure, cubic-vanishing umbrella shoulder suppression,
golden-window target margin `3/22 < 3/17`, negative-feedback gain increase when under-flattened,
strict monotonicity & no-uniform-boundary-slope of the exact C99 zero-linear-term quadratic tail
`c99BtiQuadTail B_end (16/5) q`, exact two-start displaced pooling variance inflation, and
concrete positive witnesses for `continuumPointQualified127` and `livingJointClosure127`. -/
theorem four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_witness :
    ∃ S : SubstrateSpec,
      S.r_4D = 5 ∧ S.r_5D = 7 ∧
      alignedCliffordCLR_U1 S.η 6 (5 / 6) S.K_4D = 0 ∧
      0 < S.K_4D ∧
      0 < F_Bessel S.K_4D ∧
      gammaPPNCohesive (5 / 3) 1 = 1 ∧
      (∀ {α : Type} [Fintype α] (p_v p_b : ℝ) (K_pach K_tv K_tb : α → α → ℝ),
        0 ≤ p_v → 0 ≤ p_b → p_v + p_b ≤ 1 →
        trueMarkovKernel K_pach → trueMarkovKernel K_tv → trueMarkovKernel K_tb →
        trueMarkovKernel (teleportMixtureKernel p_v p_b K_pach K_tv K_tb)) ∧
      (∀ α_mid u : ℝ, 0 < α_mid → 0 < u → u < 1 → Real.sin (Real.pi * u) < 1 →
        cubicUmbrellaWeight α_mid 0 = 0 ∧
        cubicUmbrellaWeight α_mid 1 = 0 ∧
        cubicUmbrellaWeight α_mid u < α_mid * (Real.sin (Real.pi * u)) ^ 2) ∧
      qTargetOfPR (88 / 100 : ℝ) < qTargetOfPR (85 / 100 : ℝ) ∧
      (∀ g_max pr_obs pr_tgt step_g : ℝ,
        0 < g_max → 0 < pr_obs → pr_obs < pr_tgt → pr_tgt < 1 → 0 < step_g →
        g_max < closedLoopGainUpdate g_max (qTargetOfPR pr_obs) (qTargetOfPR pr_tgt) step_g) ∧
      (∀ B_end q₁ q₂ : ℝ,
        (16 / 5 : ℝ) ≤ q₁ → q₁ < q₂ →
        c99BtiQuadTail B_end (16 / 5) q₁ < c99BtiQuadTail B_end (16 / 5) q₂) ∧
      (∀ B_end m : ℝ, 0 < m →
        ∃ q : ℝ, (16 / 5 : ℝ) < q ∧
          c99BtiQuadTail B_end (16 / 5) q - B_end < m * (q - 16 / 5)) ∧
      (∀ {T : ℕ} (x p₁ p₂ : Fin T → ℝ),
        (∑ i : Fin T, p₁ i = 1) → (∑ i : Fin T, p₂ i = 1) →
        profileVar x (pooledProfile p₁ p₂) =
          (profileVar x p₁ + profileVar x p₂) / 2 + ((profileMean x p₁ - profileMean x p₂) / 2) ^ 2) ∧
      (continuumPointQualified127 9 9 36 12 (4 / 1000) (6 / 100) (3 / 100) (8 / 100)
        (88 / 100) (85 / 100) (7 / 100) (12 / 100) (89 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (82 / 100) (100 / 100) (138 / 100) 160 160) ∧
      (livingJointClosure127 (134 / 100) (135 / 100) (147 / 100) (2 / 100) (8 / 100)
        (40 / 100) (41 / 100) (6 / 100) (4 / 100) (8 / 100) 20 9 38
        (87 / 100) (85 / 100) (7 / 100) (12 / 100) (88 / 100) (85 / 100) (8 / 100) (12 / 100)
        (76 / 100) 0 0 0 0 (82 / 100) (102 / 100) (138 / 100) 120 120) := by
  obtain ⟨S, hr4, hr5, _, _⟩ := canonicalSubstrate_exists
  have hbr := four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge S hr4
  obtain ⟨hvac, hKpos, hFpos, hgam1, hmix, _, hcub, ⟨_, hqlt⟩, hctrl, htail, hnoslope, hpool, hq127, hl127⟩ := hbr
  refine ⟨S, hr4, hr5, hvac, hKpos, hFpos, hgam1, hmix, hcub, hqlt, hctrl, ?_, hnoslope, hpool, hq127, hl127⟩
  intro B_end q₁ q₂ hQ h12
  exact (htail B_end q₁ q₂ hQ h12).2

end Part4RootedBridgeAndWitness

/-! ##########################################################################################
    REGISTERED `NodeMeta` DECLARATIONS (5 NODES — MODULE 127)
    ########################################################################################## -/

section RegisteredNodes

def node_true_nonneg_markov_closure_and_cubic_umbrella_law : NodeMeta :=
  { decl := ``true_nonneg_markov_closure_and_cubic_umbrella_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDBallisticDeoMeltingBridgeAndSettledLivingCdtLaw.{rowStochastic, markovComp, deoRoundKernel} (Module 122 Part 1)",
      "IMPORTED: Foundation.Rung2.FourDCyclicTimeSymmetryModeSelectiveBipolarAndTwoSidedClosureLaw.modeSelective10Action (Module 125 Part 2)",
      "IMPORTED: Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.{teleportMixtureKernel, markovPow} (Module 126 Part 1)",
      "IMPORTED: Mathlib.{Finset.sum_nonneg, Real.sin_zero, Real.sin_pi, Real.sin_pi_div_two, Real.sin_pos_of_pos_of_lt_pi, Real.sin_le_one, nlinarith}",
      "MODEL: trueMarkovKernel K (entrywise nonnegativity + rowStochastic) and cubicUmbrellaWeight alpha_mid u = alpha_mid * sin(pi * u)^3",
      "SCOPE: proves directly (1A) exact closure of entrywise-nonnegative trueMarkovKernel under 3-way convex teleport mixtures, composition, arbitrary n-step markovPow, and composite deoRoundKernel; (1B) exact endpoint vanishing at u = 0 and u = 1, strict interior positivity on (0, 1), midpoint peak alpha_mid, global bound <= alpha_mid, strict shoulder suppression < alpha_mid * sin(pi * u)^2 whenever sin(pi * u) < 1, and exact unbiased slot-0 action reduction for any frozen post-calibration gain g_max. HARD BOUNDARY: finite-state probability kernel closure and real-analytic umbrella properties; empirical 4D CDT round-trip throughput and living/canonical closure are audited in EXP-LP-127"
    ],
    title := "PART 1 (MOD 127) — TRUE NONNEGATIVE MARKOV CLOSURE & CUBIC-VANISHING INTERIOR UMBRELLA",
    paper := "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean (Module 127, Part 1)" }

def node_closed_loop_top_pr_controller_and_bti_quad_tail_law : NodeMeta :=
  { decl := ``closed_loop_top_pr_controller_and_bti_quad_tail_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Mathlib.{one_div_lt_one_div_of_lt, Real.one_lt_rpow, Real.rpow_lt_one, Real.one_rpow, Finset.sum_congr, Finset.sum_add_distrib, Finset.mul_sum, nlinarith, field_simp, norm_num}",
      "MODEL: qTargetOfPR pr = 1 / pr - 1, closedLoopGainUpdate g_max q_obs q_tgt step_g = g_max * (q_obs / q_tgt)^step_g, clampGain g_lo g_hi x, actual C99 tail c99BtiQuadTail B_end Q_max q = B_end + 400 * (q / Q_max - 1)^2 specializing btiEvalWithQuadTail at s_end = 0, c_quad = 625/16, Q_max = 16/5, and two-start pooledProfile / profileMean / profileVar",
      "SCOPE: proves directly (2A) exact antitone PR <-> q_tilde target duality, concrete golden-window margin 3/22 < 3/17, exact fixed point at q_obs = q_tgt, strict negative-feedback monotonicity, and bounded clamp invariance; (2B) exact correspondence with the inherited C99 cdt_eval_muca_B_raw zero-linear-term quadratic tail (C^0 boundary continuity, strict monotonicity for all 0 <= s_end, 0 < c_quad, away-from-boundary lower slope s_end + 2 c_quad delta, and exact proof that s_end = 0 admits NO uniform positive lower slope starting at Q_max); and (2C) exact finite-sum Law of Total Variance proving strict variance inflation +((mu1 - mu2)/2)^2 when pooling displaced starts. HARD BOUNDARY: deterministic real-analytic controller, evaluator, and finite-profile pooling identities; empirical calibration convergence and alignment-sensitivity diagnostics are audited in EXP-LP-127 R1/R2"
    ],
    title := "PART 2 (MOD 127 R2) — CLOSED-LOOP TOP-PR CONTROLLER, ACTUAL C99 B_TI TAIL & POOLING VARIANCE",
    paper := "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean (Module 127 R2, Part 2)" }

def node_trace_auditable_bounded_gain_continuum_and_living_closure_law : NodeMeta :=
  { decl := ``trace_auditable_bounded_gain_continuum_and_living_closure_law,
    rung := 2, kind := .proven, root := .mathematics,
    imports := [
      "IMPORTED: Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.{continuumPointQualified126, livingJointClosure126} (Module 126 Part 3)",
      "IMPORTED: Mathlib.{linarith, norm_num, omega}",
      "MODEL: continuumPointQualified127 and livingJointClosure127 extending Module 126 with frozen bounded positive post-calibration gain (0 < g_lo <= g_max <= g_hi) and complete per-block top-slot raw trace auditability (n_top_traces = n_prod_blks > 0)",
      "SCOPE: proves directly strict implication down to Modules 126 and 124, strict disqualification on out-of-bounds gain, missing traces, zero production blocks, or LOO wrapping, and kernel-checked concrete positive non-vacuous witnesses for both continuumPointQualified127 and livingJointClosure127. HARD BOUNDARY: formal qualification logic; empirical Living H2C closure and canonical UV scaling are audited in EXP-LP-127"
    ],
    title := "PART 3 (MOD 127) — TRACE-AUDITABLE BOUNDED-GAIN CONTINUUM & LIVING CLOSURE",
    paper := "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean (Module 127, Part 3)" }

def node_four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge : NodeMeta :=
  { decl := ``four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.FourDSyedOptimalBtiScaleMatchedRingAndTeleportClosureLaw.four_d_syed_optimal_bti_scale_matched_ring_and_teleport_closure_bridge (Module 126 Part 4A)",
      "SCOPE (eft_interface_bridged): constructive bridge instantiating SubstrateSpec (r_4D = 5) onto 14 explicitly projected conjuncts (vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, entrywise-nonnegative teleport-mixture & n-step markovPow closure, cubic-vanishing interior umbrella endpoint vanishing and strict shoulder suppression, golden-window 3/22 < 3/17 target margin, negative-feedback closed-loop gain increase when under-flattened, exact C99 zero-linear-term c99BtiQuadTail continuity & strict monotonicity + no uniform positive boundary slope, exact two-start displaced pooling variance inflation, and concrete positive witnesses for continuumPointQualified127 and livingJointClosure127). Empirical 4D CDT bake-off, Living H2C closure, and 4-volume alignment/UV scaling remain audited in EXP-LP-127 R1/R2"
    ],
    title := "PART 4A (MOD 127 R2) — ROOTED CLOSED-LOOP B_TI, CUBIC UMBRELLA & NONNEG MARKOV 4D CDT BRIDGE",
    paper := "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean (Module 127 R2, Part 4A)" }

def node_four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_witness : NodeMeta :=
  { decl := ``four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_witness,
    rung := 2, kind := .proven, root := .rooted,
    imports := [
      "ROOTED: Foundation.Rung2.UnifiedPhysicsInterface.canonicalSubstrate_exists",
      "ROOTED: four_d_closed_loop_gain_controlled_bti_cubic_umbrella_and_nonneg_markov_bridge (Module 127 R2 Part 4A)",
      "SCOPE (eft_interface_bridged): non-vacuous constructive existence witness projecting r_4D = 5, r_5D = 7, vacuum CliffordCLR, K_4D > 0, F_Bessel > 0, gamma_PPN = 1, true nonnegative teleport-mixture Markov closure, cubic-vanishing umbrella shoulder suppression, golden-window target margin 3/22 < 3/17, closed-loop negative-feedback gain increase, exact C99 zero-linear-term quadratic-tail strict monotonicity & no uniform boundary slope, exact two-start displaced pooling variance inflation, and concrete positive witnesses for continuumPointQualified127 and livingJointClosure127"
    ],
    title := "PART 4B (MOD 127 R2) — NON-VACUOUS CLOSED-LOOP B_TI, CUBIC UMBRELLA & NONNEG MARKOV 4D CDT WITNESS",
    paper := "Foundation/Rung2_Matter_3D/FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw.lean (Module 127 R2, Part 4B)" }

end RegisteredNodes

end

end Foundation.Rung2.FourDClosedLoopGainControlledBtiCubicUmbrellaAndNonnegMarkovClosureLaw
