/-
# Edge 27 — Unified Multi-Modal Zero-NN Brain-Manifold Prior, Blind Probe-Polarity
# Randomization & Closed-Loop `CLR` Diffusion Speedup Laws

Pure physics, math, and geometry (zero neural networks, zero backpropagation, zero `MKN-4`,
zero retired `CGAT`, living lattice `dK/dt ≠ 0` via canonical `Foundation.Rung0.clrDrift`).

Directly imports and composes our existing kernel-checked canon with **zero duplication**:
  - `Foundation.Rung0_Substrate.CLR` (`clrDrift`, von Mises `R₀`)
  - `Foundation.Rung0_Substrate.R0Monotone` (`R0_strictMonoOn`, `R0_deriv_pos`)
  - `Foundation.Rung0_Substrate.ZeroNNBrainFieldReconstructionLaws` (`Edge 16c`: `crossHumanShrinkMSE`,
    `cross_human_prior_shrinkage_exact_crossover`)
  - `Foundation.Rung0_Substrate.ZeroNNPhaseSpaceBrainManifoldCouplingLaws` (`bessel_R0_pos_of_pos`)
  - `Foundation.Rung0_Substrate.ZeroNNAnchorGatedRealtimeSyncLaws` (`bhattacharyyaFactor`)
  - `Foundation.Rung0_Substrate.ZeroNNClosedLoopPhaseDiffusionLaws` (`Edge 26`: `cCritAt`,
    `clrStepClamped`, `clrTrajClamped`, `clrTrajClamped_ge_floor`, `clrLiveGain`, `clrAdvanceTraj`,
    `confirmTicksReq`, `clr_crystallization_latch_false_commit_suppression_and_advance`,
    `foldcore_personal_adaptation_vs_stateless_frozen_readout`)

## HARD BOUNDARY (do not round up)
  - **`Edge 27a` (Blind Polarity Randomization & U-Statistic):** Models stationary i.i.d. binary
    trials with fixed class accuracies `(p_+, p_-) ∈ [0, 1]²`. Proves exact finite-sample
    expectation identities over `Fin T → Bool`, NOT finite-sample concentration tail bounds
    (empirical fluctuations at chance `p_bal = 1/2` are bounded empirically in `Pilot K10 / K10b`).
  - **`Edge 27b` (Multi-Modal Precision Fusion & Safe OOD Gating):** Part 1 assumes independent,
    unbiased aligned modality estimators; Part 2 assumes known `(V_n, Δ²)` rather than noisy
    finite-sample Empirical-Bayes plug-in estimates `(V̂_n, Δ̂²)`; Part 3a maps constant / `C = 1`
    vectors to `0` via Lean's `0 / 0 = 0`, while proving exact zero-mean and unit-norm for every
    non-constant vector (`∃ i j, x i ≠ x j`).
  - **`Edge 27c` (Canonical `CLR` Speedup & Bias Immunity):** Analyzes deterministic mean-field
    coherence streams `c_t ≡ E[ĉ_t]` inside `clrTrajClamped` and `clrAdvanceTraj`, NOT stochastic
    fluctuating finite-window U-statistics `ĉ_t = blindSecondMomentStat T ω_t` (which can momentarily
    exceed `4/r` at chance and require finite-horizon latch calibration as in `Pilot K10 / K10b`).
    Moreover, supercritical ascent `cCritAt r K_lock < μ_raw < 1` physically requires effective
    lattice coordination `r > 2 K_lock / (μ_raw * R₀(K_lock)) > 4 / (2 p_raw - 1)²`.

Three kernel-checked theorem groups (`0 sorry`, standard Lean axioms only):
  1. **`Edge 27a` (`blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal`,
     `root := .mathematics`):**
     Derives `rawVoteExpect` and `polRandVoteExpect` directly from an explicit `Bool × Bool`
     asymmetric binary classifier kernel (`classifierHitProb`) and uniform polarity flips `π ∈ Bool`,
     and instantiates the exact `2^T` product-space U-statistic (`expect_blindSecondMomentStat`)
     directly at both `qRaw` and `qPolRand` (proving nonnegative valid PMFs, nonzero raw `b²`
     spurious coherence at chance, and exact `0` polarity-randomized coherence at chance).
  2. **`Edge 27b` (`multimodal_precision_fusion_dominance_and_safe_ood_gating`,
     `root := .mathematics`):**
     Proves (1) multi-modal inverse-variance fusion global optimality, strict dominance for `M ≥ 2`,
     and strict improvement on adding any informative modality; (2) safe negative-transfer guard &
     dual dominance directly composing `Edge 16c` (`crossHumanShrinkMSE`); (3) exact positive-gain
     + DC-offset quotient invariance WITH zero-mean & unit-norm on all non-constant signals, plus
     exact `O(D)` equivariance & norm/inner-product preservation of precision-fused multi-modal prior
     vectors; and (4) the exact closed-form `Edge 26d` multi-axis diffusion speedup ratio
     `confirmTicksReq r p_raw δ / confirmTicksReq r p_prior δ = log(1/B(p_prior)) / log(1/B(p_raw)) > 1`.
  3. **`Edge 27c` (`unified_prior_clr_diffusion_speedup_and_bias_immunity`, `root := .rooted`,
     `spine_law_strict 2/2`):**
     Strictly `Spine.clr` theorem composing `CLR.clrDrift`, `R0Monotone.R0_strictMonoOn`, `Edge 26c`,
     and `Edge 27a`:
     - Part 1 proves strict canonical `clrDrift` lift, **strict** pointwise trajectory dominance
       `K_raw(t) < K_prior(t)` for EVERY `t ≥ 1` (plus weak `≤` for all `t`), actual crossing-time
       dominance `K_lock ≤ K_raw(t) → K_lock ≤ K_prior(t)`, strict minimum-step lift `0 < δ_raw < δ_prior`,
       ceiling tightening `⌈(K_lock - K0)/δ_prior⌉ ≤ ⌈(K_lock - K0)/δ_raw⌉`, and `μ_raw < μ_prior < 1`;
     - Part 2 proves the sharp mean-field `CLR` separation at chance (`p_+ + p_- = 1`, `cCritAt < b²`):
       blind randomized polarity (`c ≡ 0 < 4/r`) commits `0` clauses forever and fails closed
       (`clrLiveGain = 0`) in finite ticks, whereas raw unrandomized biased readout (`c ≡ b² > cCritAt`)
       fires a spurious false commit `(1, K0)` in finite ticks despite zero true brain signal.
-/

import Mathlib
import Foundation.Meta
import Foundation.Rung0_Substrate.CLR
import Foundation.Rung0_Substrate.R0Monotone
import Foundation.Rung0_Substrate.ZeroNNBrainFieldReconstructionLaws
import Foundation.Rung0_Substrate.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
import Foundation.Rung0_Substrate.ZeroNNAnchorGatedRealtimeSyncLaws
import Foundation.Rung0_Substrate.ZeroNNClosedLoopPhaseDiffusionLaws

set_option linter.unusedVariables.analyzeTactics true

namespace Foundation.Rung0.ZeroNNUnifiedBrainPriorAndPolarityRandomizationLaws

open Foundation.Meta
open Foundation.Bessel
open Foundation.Rung0
open Foundation.Rung0.ZeroNNBrainFieldReconstructionLaws
open Foundation.Rung0.ZeroNNPhaseSpaceBrainManifoldCouplingLaws
open Foundation.Rung0.ZeroNNAnchorGatedRealtimeSyncLaws
open Foundation.Rung0.ZeroNNClosedLoopPhaseDiffusionLaws
open scoped BigOperators Matrix

noncomputable section

/-! ## Section 1: `Edge 27a` — Asymmetric Classifier Kernel, Blind Polarity Randomization & U-Statistic -/

/-- Balanced accuracy `p_bal = (p_+ + p_-) / 2` of an asymmetric binary causal EEG classifier. -/
def balancedAcc (p_pos p_neg : ℝ) : ℝ :=
  (p_pos + p_neg) / 2

/-- Classifier threshold offset bias `b = p_+ - p_- = 2 P(ŷ = +1 | y ~ Unif) - 1`. -/
def threshBias (p_pos p_neg : ℝ) : ℝ :=
  p_pos - p_neg

/-- Signed vote `±1` corresponding to Boolean outcome `b`. -/
def boolSignedVote (b : Bool) : ℝ :=
  if b then 1 else -1

/-- Explicit asymmetric binary classifier transition kernel `P(ŷ = y_hat | y = y_true)` with
    `P(true | true) = p_pos` and `P(false | false) = p_neg`. -/
def classifierHitProb (p_pos p_neg : ℝ) (y_true y_hat : Bool) : ℝ :=
  if y_true then (if y_hat then p_pos else 1 - p_pos)
  else (if y_hat then 1 - p_neg else p_neg)

/-- Expected raw unrandomized signed vote `E[ŷ(σ)]` derived directly from `classifierHitProb`. -/
def rawVoteExpect (p_pos p_neg : ℝ) (σ_b : Bool) : ℝ :=
  ∑ y_hat : Bool, classifierHitProb p_pos p_neg σ_b y_hat * boolSignedVote y_hat

/-- Expected blind polarity-randomized signed vote `E_{π ~ Unif, ŷ}[π · ŷ(π · σ)]` derived directly
    from the joint `Bool × Bool` `(π, ŷ)` classifier kernel (`π == σ_b` represents `π · σ`). -/
def polRandVoteExpect (p_pos p_neg : ℝ) (σ_b : Bool) : ℝ :=
  ∑ π : Bool, (1 / 2 : ℝ) *
    ∑ y_hat : Bool,
      classifierHitProb p_pos p_neg (π == σ_b) y_hat *
        (boolSignedVote π * boolSignedVote y_hat)

/-- Marginal single-trial positive-vote probability `P(vote_raw = +1)` under raw readout. -/
def qRaw (p_pos p_neg : ℝ) (σ_b : Bool) : ℝ :=
  classifierHitProb p_pos p_neg σ_b true

/-- Marginal single-trial positive-vote probability `P(π · ŷ(π σ) = +1)` under uniform blind
    polarity randomization `π ∈ Bool`. -/
def qPolRand (p_pos p_neg : ℝ) (σ_b : Bool) : ℝ :=
  ∑ π : Bool, (1 / 2 : ℝ) * classifierHitProb p_pos p_neg (π == σ_b) π

/-- Single-trial Bernoulli probability `P(B = b)` with `P(true) = q`, `P(false) = 1 - q`. -/
def bernTrialProb (q : ℝ) (b : Bool) : ℝ :=
  if b then q else 1 - q

/-- Exact product-space PMF over `T` i.i.d. binary trials `ω : Fin T → Bool`. -/
def seqVoteProb (T : ℕ) (q : ℝ) (ω : Fin T → Bool) : ℝ :=
  ∏ t : Fin T, bernTrialProb q (ω t)

/-- Unbiased second-moment blind `CLR` U-statistic `(S_T(ω)² - T) / (T (T - 1))` evaluated on
    outcome `ω : Fin T → Bool`. -/
def blindSecondMomentStat (T : ℕ) (ω : Fin T → Bool) : ℝ :=
  ((∑ t : Fin T, boolSignedVote (ω t)) ^ 2 - (T : ℝ)) / ((T : ℝ) * ((T : ℝ) - 1))

/-- Closed-form link: `2 * qRaw - 1 = rawVoteExpect`. -/
private lemma two_mul_qRaw_sub_one (p_pos p_neg : ℝ) (σ_b : Bool) :
    2 * qRaw p_pos p_neg σ_b - 1 = rawVoteExpect p_pos p_neg σ_b := by
  cases σ_b <;> simp [qRaw, rawVoteExpect, classifierHitProb, boolSignedVote] <;> ring

/-- Closed-form link: `2 * qPolRand - 1 = polRandVoteExpect`. -/
private lemma two_mul_qPolRand_sub_one (p_pos p_neg : ℝ) (σ_b : Bool) :
    2 * qPolRand p_pos p_neg σ_b - 1 = polRandVoteExpect p_pos p_neg σ_b := by
  cases σ_b <;> simp [qPolRand, polRandVoteExpect, classifierHitProb, boolSignedVote] <;> ring

/-- Nonnegativity of `seqVoteProb T q` whenever `q ∈ [0, 1]`. -/
private lemma seqVoteProb_nonneg (T : ℕ) {q : ℝ} (hq0 : 0 ≤ q) (hq1 : q ≤ 1)
    (ω : Fin T → Bool) : 0 ≤ seqVoteProb T q ω := by
  unfold seqVoteProb
  refine Finset.prod_nonneg fun t _ => ?_
  cases ω t <;> simp [bernTrialProb] <;> linarith

/-- Exact mean of `boolSignedVote` under `bernTrialProb q` is `2 q - 1`. -/
private lemma sum_bernTrialProb_mul_vote (q : ℝ) :
    (∑ b : Bool, bernTrialProb q b * boolSignedVote b) = 2 * q - 1 := by
  simp [bernTrialProb, boolSignedVote]
  ring

/-- Product PMF `seqVoteProb T q` sums to `1` over all `2^T` outcomes `Fin T → Bool`. -/
lemma seqVoteProb_sum_eq_one (T : ℕ) (q : ℝ) :
    (∑ ω : Fin T → Bool, seqVoteProb T q ω) = 1 := by
  unfold seqVoteProb
  rw [← Fintype.prod_sum (fun (_ : Fin T) (b : Bool) => bernTrialProb q b)]
  simp [bernTrialProb]

/-- Exact product-space cross-moment: for any distinct ticks `i ≠ j`,
    `E[V_i V_j] = (2 q - 1)²`. -/
lemma seqVoteProb_expect_cross_ne {T : ℕ} (q : ℝ) {i j : Fin T} (hij : i ≠ j) :
    (∑ ω : Fin T → Bool, seqVoteProb T q ω * (boolSignedVote (ω i) * boolSignedVote (ω j))) =
      (2 * q - 1) ^ 2 := by
  have hterm : ∀ ω : Fin T → Bool,
      seqVoteProb T q ω * (boolSignedVote (ω i) * boolSignedVote (ω j)) =
      ∏ t : Fin T, (bernTrialProb q (ω t) * (if t = i ∨ t = j then boolSignedVote (ω t) else 1)) := by
    intro ω
    unfold seqVoteProb
    rw [Finset.prod_mul_distrib]
    congr 1
    have hmem : j ∈ (Finset.univ : Finset (Fin T)).erase i := Finset.mem_erase.mpr ⟨hij.symm, Finset.mem_univ j⟩
    rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i)]
    rw [← Finset.mul_prod_erase (Finset.univ.erase i) _ hmem]
    have hrest :
        ∏ x ∈ (Finset.univ.erase i).erase j,
          (if x = i ∨ x = j then boolSignedVote (ω x) else (1 : ℝ)) = 1 := by
      refine Finset.prod_eq_one fun x hx => ?_
      have hxj : x ≠ j := (Finset.mem_erase.mp hx).1
      have hxi : x ≠ i := (Finset.mem_erase.mp (Finset.mem_erase.mp hx).2).1
      simp [hxi, hxj]
    rw [hrest]
    simp
  simp_rw [hterm]
  rw [← Fintype.prod_sum (fun (t : Fin T) (b : Bool) =>
      bernTrialProb q b * (if t = i ∨ t = j then boolSignedVote b else 1))]
  have hmem : j ∈ (Finset.univ : Finset (Fin T)).erase i := Finset.mem_erase.mpr ⟨hij.symm, Finset.mem_univ j⟩
  rw [← Finset.mul_prod_erase Finset.univ _ (Finset.mem_univ i)]
  rw [← Finset.mul_prod_erase (Finset.univ.erase i) _ hmem]
  have hrest :
      ∏ x ∈ (Finset.univ.erase i).erase j,
        (∑ b : Bool, bernTrialProb q b * (if x = i ∨ x = j then boolSignedVote b else (1 : ℝ))) = 1 := by
    refine Finset.prod_eq_one fun x hx => ?_
    have hxj : x ≠ j := (Finset.mem_erase.mp hx).1
    have hxi : x ≠ i := (Finset.mem_erase.mp (Finset.mem_erase.mp hx).2).1
    simp [hxi, hxj, bernTrialProb]
  rw [hrest]
  simp only [true_or, or_true, ↓reduceIte, mul_one, sum_bernTrialProb_mul_vote]
  ring

/-- Pointwise U-statistic numerator decomposition: `(∑_t V_t)² - T = ∑_{i ≠ j} V_i V_j`. -/
private lemma sq_sum_boolSignedVote_sub (T : ℕ) (ω : Fin T → Bool) :
    (∑ t : Fin T, boolSignedVote (ω t)) ^ 2 - (T : ℝ) =
      ∑ i : Fin T, ∑ j : Fin T, if i = j then (0 : ℝ) else boolSignedVote (ω i) * boolSignedVote (ω j) := by
  have hsq : (∑ t : Fin T, boolSignedVote (ω t)) ^ 2 =
      ∑ i : Fin T, ∑ j : Fin T, boolSignedVote (ω i) * boolSignedVote (ω j) := by
    rw [sq, Finset.sum_mul]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [Finset.mul_sum]
  have hdiag : (T : ℝ) = ∑ i : Fin T, ∑ j : Fin T, if i = j then boolSignedVote (ω i) * boolSignedVote (ω j) else (0 : ℝ) := by
    have h1 : ∀ i : Fin T,
        (∑ j : Fin T, if i = j then boolSignedVote (ω i) * boolSignedVote (ω j) else (0 : ℝ)) = 1 := by
      intro i
      rw [Finset.sum_ite_eq Finset.univ i]
      simp only [Finset.mem_univ, ↓reduceIte]
      cases ω i <;> norm_num [boolSignedVote]
    simp_rw [h1]
    simp
  rw [hsq, hdiag, ← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun j _ => ?_
  by_cases hij : i = j <;> simp [hij]

/-- Count of off-diagonal pairs `(i, j) : Fin T × Fin T` with `i ≠ j` equals `T (T - 1)`. -/
private lemma sum_offdiag_const (T : ℕ) (c : ℝ) :
    (∑ i : Fin T, ∑ j : Fin T, if i = j then (0 : ℝ) else c) = (T : ℝ) * ((T : ℝ) - 1) * c := by
  have hinner : ∀ i : Fin T,
      (∑ j : Fin T, if i = j then (0 : ℝ) else c) = ((T : ℝ) - 1) * c := by
    intro i
    have hsplit : (∑ j : Fin T, if i = j then (0 : ℝ) else c) +
        (∑ j : Fin T, if i = j then c else (0 : ℝ)) = ∑ _j : Fin T, c := by
      rw [← Finset.sum_add_distrib]
      refine Finset.sum_congr rfl fun j _ => by by_cases hij : i = j <;> simp [hij]
    have hdiag : (∑ j : Fin T, if i = j then c else (0 : ℝ)) = c := by
      rw [Finset.sum_ite_eq Finset.univ i]
      simp
    have htot : (∑ _j : Fin T, c) = (T : ℝ) * c := by simp
    linarith
  simp_rw [hinner]
  rw [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  ring

/-- Exact finite product-space U-statistic expectation: for EVERY `T ≥ 2` and `q ∈ ℝ`,
    `E_ω[blindSecondMomentStat T ω] = (2 q - 1)²`. -/
lemma expect_blindSecondMomentStat {T : ℕ} (hT : 2 ≤ T) (q : ℝ) :
    (∑ ω : Fin T → Bool, seqVoteProb T q ω * blindSecondMomentStat T ω) = (2 * q - 1) ^ 2 := by
  have hT_pos : (0 : ℝ) < (T : ℝ) := by exact_mod_cast (by omega : 0 < T)
  have hTm1_pos : (0 : ℝ) < (T : ℝ) - 1 := by
    have : (2 : ℝ) ≤ (T : ℝ) := by exact_mod_cast hT
    linarith
  have hden_ne : (T : ℝ) * ((T : ℝ) - 1) ≠ 0 := ne_of_gt (mul_pos hT_pos hTm1_pos)
  unfold blindSecondMomentStat
  simp_rw [sq_sum_boolSignedVote_sub, ← mul_div_assoc, ← Finset.sum_div]
  have hnum :
      (∑ ω : Fin T → Bool, seqVoteProb T q ω *
        ∑ i : Fin T, ∑ j : Fin T, if i = j then (0 : ℝ) else boolSignedVote (ω i) * boolSignedVote (ω j)) =
      (T : ℝ) * ((T : ℝ) - 1) * (2 * q - 1) ^ 2 := by
    simp_rw [Finset.mul_sum]
    rw [Finset.sum_comm]
    have hswap : ∀ i : Fin T,
        (∑ ω : Fin T → Bool, ∑ j : Fin T,
          seqVoteProb T q ω * (if i = j then (0 : ℝ) else boolSignedVote (ω i) * boolSignedVote (ω j))) =
        ∑ j : Fin T, if i = j then (0 : ℝ) else (2 * q - 1) ^ 2 := by
      intro i
      rw [Finset.sum_comm]
      refine Finset.sum_congr rfl fun j _ => ?_
      by_cases hij : i = j
      · simp [hij]
      · simp only [hij, ↓reduceIte]
        exact seqVoteProb_expect_cross_ne q hij
    simp_rw [hswap]
    exact sum_offdiag_const T ((2 * q - 1) ^ 2)
  rw [hnum]
  field_simp [hden_ne]

/-- **EDGE 27A (`blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal`)**:
    Proves the exact mechanism behind `Pilot K10`'s R1→R2 hardware breakthrough directly from
    the explicit asymmetric binary classifier kernel `classifierHitProb`:
    (1) **Raw Unrandomized Bias Trap:** At true chance (`p_+ + p_- = 1`), any asymmetric causal
        classifier threshold (`b = p_+ - p_- ≠ 0`) forces nonzero raw vote expectation `b` and
        strictly positive spurious squared coherence `b² > 0` for every target `σ_b : Bool`;
    (2) **Blind Polarity-Randomization Bias Annihilation:** Averaging the joint `(π, ŷ)` classifier
        kernel uniformly over blind probe polarity `π ∈ Bool` eliminates `threshBias` identically:
        `polRandVoteExpect p_+ p_- σ_b = boolSignedVote σ_b * (2 p_bal - 1)`;
    (3) **Exact Zero Coherence at Chance & Signal Preservation:** At `p_bal = 1/2`, randomized
        expected vote and squared coherence vanish identically (`0`) for ALL biases `b`, while
        `(polRandVoteExpect p_+ p_- σ_b)² = (2 p_bal - 1)² > 0` iff `p_bal ≠ 1/2`;
    (4) **Direct Product-Space U-Statistic Instantiation on `qRaw` and `qPolRand`:** For all `T ≥ 2`
        and valid probabilities `p_+, p_- ∈ [0, 1]`, both `seqVoteProb T (qRaw ...)` and
        `seqVoteProb T (qPolRand ...)` are genuine nonnegative PMFs summing to `1`, and:
        - `E_{qRaw}[blindSecondMomentStat T] = (rawVoteExpect)²` (`= b² > 0` at chance when `p_+ ≠ p_-`),
        - `E_{qPolRand}[blindSecondMomentStat T] = (2 p_bal - 1)²` (`= 0` identically at chance!). -/
theorem blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal :
    -- Part 1: Raw unrandomized kernel at chance suffers strictly positive bias² coherence when p_+ ≠ p_-
    (∀ (p_pos p_neg : ℝ) (σ_b : Bool), p_pos + p_neg = 1 →
      rawVoteExpect p_pos p_neg σ_b = threshBias p_pos p_neg ∧
      (rawVoteExpect p_pos p_neg σ_b) ^ 2 = (threshBias p_pos p_neg) ^ 2 ∧
      (p_pos ≠ p_neg → 0 < (rawVoteExpect p_pos p_neg σ_b) ^ 2)) ∧
    -- Part 2: Joint (π, ŷ) uniform polarity randomization annihilates threshold bias identically
    (∀ (p_pos p_neg : ℝ) (σ_b : Bool),
      polRandVoteExpect p_pos p_neg σ_b = boolSignedVote σ_b * (2 * balancedAcc p_pos p_neg - 1)) ∧
    -- Part 3: Zero coherence at chance regardless of bias, and exact balanced-signal preservation
    (∀ (p_pos p_neg : ℝ) (σ_b : Bool),
      (p_pos + p_neg = 1 → polRandVoteExpect p_pos p_neg σ_b = 0 ∧ (polRandVoteExpect p_pos p_neg σ_b) ^ 2 = 0) ∧
      ((polRandVoteExpect p_pos p_neg σ_b) ^ 2 = (2 * balancedAcc p_pos p_neg - 1) ^ 2 ∧
       (balancedAcc p_pos p_neg ≠ 1 / 2 → 0 < (polRandVoteExpect p_pos p_neg σ_b) ^ 2))) ∧
    -- Part 4: Genuine Fin T → Bool product-space U-statistic linked directly to qRaw and qPolRand
    (∀ (T : ℕ), 2 ≤ T → ∀ (p_pos p_neg : ℝ) (σ_b : Bool),
      0 ≤ p_pos → p_pos ≤ 1 → 0 ≤ p_neg → p_neg ≤ 1 →
      (∀ ω : Fin T → Bool, 0 ≤ seqVoteProb T (qRaw p_pos p_neg σ_b) ω ∧
        0 ≤ seqVoteProb T (qPolRand p_pos p_neg σ_b) ω) ∧
      (∑ ω : Fin T → Bool, seqVoteProb T (qRaw p_pos p_neg σ_b) ω) = 1 ∧
      (∑ ω : Fin T → Bool, seqVoteProb T (qPolRand p_pos p_neg σ_b) ω) = 1 ∧
      (∑ ω : Fin T → Bool, seqVoteProb T (qRaw p_pos p_neg σ_b) ω * blindSecondMomentStat T ω) =
        (rawVoteExpect p_pos p_neg σ_b) ^ 2 ∧
      (∑ ω : Fin T → Bool, seqVoteProb T (qPolRand p_pos p_neg σ_b) ω * blindSecondMomentStat T ω) =
        (2 * balancedAcc p_pos p_neg - 1) ^ 2 ∧
      (p_pos + p_neg = 1 →
        (∑ ω : Fin T → Bool, seqVoteProb T (qPolRand p_pos p_neg σ_b) ω * blindSecondMomentStat T ω) = 0 ∧
        (p_pos ≠ p_neg →
          0 < ∑ ω : Fin T → Bool, seqVoteProb T (qRaw p_pos p_neg σ_b) ω * blindSecondMomentStat T ω))) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · intro p_pos p_neg σ_b hch
    have hr : rawVoteExpect p_pos p_neg σ_b = threshBias p_pos p_neg := by
      cases σ_b <;> simp [rawVoteExpect, classifierHitProb, boolSignedVote, threshBias] <;> linarith
    refine ⟨hr, by rw [hr], fun hne => ?_⟩
    rw [hr]
    unfold threshBias
    exact sq_pos_of_ne_zero (sub_ne_zero.mpr hne)
  · intro p_pos p_neg σ_b
    cases σ_b <;> simp [polRandVoteExpect, classifierHitProb, boolSignedVote, balancedAcc] <;> ring
  · intro p_pos p_neg σ_b
    have hpol : polRandVoteExpect p_pos p_neg σ_b =
        boolSignedVote σ_b * (2 * balancedAcc p_pos p_neg - 1) := by
      cases σ_b <;> simp [polRandVoteExpect, classifierHitProb, boolSignedVote, balancedAcc] <;> ring
    have hσsq : (boolSignedVote σ_b) ^ 2 = 1 := by
      cases σ_b <;> norm_num [boolSignedVote]
    have hsq : (polRandVoteExpect p_pos p_neg σ_b) ^ 2 = (2 * balancedAcc p_pos p_neg - 1) ^ 2 := by
      rw [hpol, mul_pow, hσsq, one_mul]
    refine ⟨fun hch => ?_, hsq, fun hne => ?_⟩
    · have hzero : polRandVoteExpect p_pos p_neg σ_b = 0 := by
        rw [hpol]
        unfold balancedAcc
        rw [hch]
        ring
      exact ⟨hzero, by rw [hzero]; norm_num⟩
    · rw [hsq]
      exact sq_pos_of_ne_zero (by intro hz; apply hne; linarith)
  · intro T hT p_pos p_neg σ_b hp0 hp1 hn0 hn1
    have hqR_mem : 0 ≤ qRaw p_pos p_neg σ_b ∧ qRaw p_pos p_neg σ_b ≤ 1 := by
      cases σ_b <;> simp [qRaw, classifierHitProb] <;> constructor <;> linarith
    have hqP_mem : 0 ≤ qPolRand p_pos p_neg σ_b ∧ qPolRand p_pos p_neg σ_b ≤ 1 := by
      cases σ_b <;> simp [qPolRand, classifierHitProb] <;> constructor <;> linarith
    have hER : (∑ ω : Fin T → Bool, seqVoteProb T (qRaw p_pos p_neg σ_b) ω * blindSecondMomentStat T ω) =
        (rawVoteExpect p_pos p_neg σ_b) ^ 2 := by
      rw [expect_blindSecondMomentStat hT, two_mul_qRaw_sub_one]
    have hEP : (∑ ω : Fin T → Bool, seqVoteProb T (qPolRand p_pos p_neg σ_b) ω * blindSecondMomentStat T ω) =
        (2 * balancedAcc p_pos p_neg - 1) ^ 2 := by
      rw [expect_blindSecondMomentStat hT, two_mul_qPolRand_sub_one]
      cases σ_b <;> simp [polRandVoteExpect, classifierHitProb, boolSignedVote, balancedAcc] <;> ring
    refine ⟨fun ω => ⟨seqVoteProb_nonneg T hqR_mem.1 hqR_mem.2 ω,
        seqVoteProb_nonneg T hqP_mem.1 hqP_mem.2 ω⟩,
      seqVoteProb_sum_eq_one T _, seqVoteProb_sum_eq_one T _, hER, hEP, fun hch => ?_⟩
    refine ⟨?_, fun hne => ?_⟩
    · rw [hEP]; unfold balancedAcc; rw [hch]; ring
    · rw [hER]
      have hr : rawVoteExpect p_pos p_neg σ_b = threshBias p_pos p_neg := by
        cases σ_b <;> simp [rawVoteExpect, classifierHitProb, boolSignedVote, threshBias] <;> linarith
      rw [hr]; unfold threshBias; exact sq_pos_of_ne_zero (sub_ne_zero.mpr hne)

/-! ## Section 2: `Edge 27b` — Multi-Modal Precision Fusion, `Edge 16c` Dual Dominance, Gain/DC/`O(D)` Invariance & Diffusion Speedup Ratio -/

/-- Total inverse-variance precision `∑_m v_m⁻¹` across `M` independent aligned brain modalities. -/
def totalPrecision {M : ℕ} (v : Fin M → ℝ) : ℝ :=
  ∑ m : Fin M, (v m)⁻¹

/-- Inverse-variance optimal fusion weight `w_m* = v_m⁻¹ / ∑_j v_j⁻¹`. -/
def invVarWeight {M : ℕ} (v : Fin M → ℝ) (m : Fin M) : ℝ :=
  (v m)⁻¹ / totalPrecision v

/-- Fused error variance `V_fused = (∑_m v_m⁻¹)⁻¹`. -/
def fusedVariance {M : ℕ} (v : Fin M → ℝ) : ℝ :=
  (totalPrecision v)⁻¹

/-- Variance `∑_m w_m² v_m` of an arbitrary linear combination of independent estimators. -/
def comboVariance {M : ℕ} (w v : Fin M → ℝ) : ℝ :=
  ∑ m : Fin M, (w m) ^ 2 * v m

/-- Precision-fused multi-modal prior vector `u_fused = ∑_m w_m* · u_m ∈ ℝ^D`. -/
def fusedPriorVec {M D : ℕ} (v : Fin M → ℝ) (u : Fin M → Fin D → ℝ) : Fin D → ℝ :=
  fun d => ∑ m : Fin M, invVarWeight v m * u m d

/-- Mean of a finite sensor vector `x : Fin C → ℝ`. -/
def vecMean {C : ℕ} (x : Fin C → ℝ) : ℝ :=
  (∑ i : Fin C, x i) / (C : ℝ)

/-- Centered sensor vector `x - mean(x) · 1` (eliminates arbitrary DC offset `d ∈ ℝ`). -/
def vecCenter {C : ℕ} (x : Fin C → ℝ) (i : Fin C) : ℝ :=
  x i - vecMean x

/-- Hardware gain (`g > 0`) & DC-offset (`d ∈ ℝ`) quotient standardization
    `(x - mean(x)·1) / ‖x - mean(x)·1‖₂`. -/
def scaleDCQuotient {C : ℕ} (x : Fin C → ℝ) (i : Fin C) : ℝ :=
  vecCenter x i / Real.sqrt (∑ j : Fin C, (vecCenter x j) ^ 2)

/-- Exact positive-gain + DC-offset invariance of `vecCenter`. -/
private lemma vecCenter_affine {C : ℕ} (hC : 0 < C) (g d : ℝ) (x : Fin C → ℝ) (i : Fin C) :
    vecCenter (fun j => g * x j + d) i = g * vecCenter x i := by
  have hCne : (C : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hC)
  unfold vecCenter vecMean
  rw [Finset.sum_add_distrib, ← Finset.mul_sum]
  simp only [Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp [hCne]
  ring

/-- Centered vector always sums to `0` (`C > 0`). -/
private lemma sum_vecCenter {C : ℕ} (hC : 0 < C) (x : Fin C → ℝ) :
    (∑ i : Fin C, vecCenter x i) = 0 := by
  have hCne : (C : ℝ) ≠ 0 := Nat.cast_ne_zero.mpr (Nat.ne_of_gt hC)
  unfold vecCenter vecMean
  rw [Finset.sum_sub_distrib, Finset.sum_const, Finset.card_univ, Fintype.card_fin, nsmul_eq_mul]
  field_simp [hCne]
  ring

/-- **EDGE 27B (`multimodal_precision_fusion_dominance_and_safe_ood_gating`)**:
    Proves the four mathematical laws of compiling a single prebuilt multi-modal Zero-NN Brain
    Manifold Prior (`PhysioNet 64ch/4ch` + `Broderick 128ch` + `Tang fMRI` + `Kunz` + `Muse 2` +
    `Pilot L2` 4D chiral gauge):
    (1) **Multi-Modal Inverse-Variance Dominance (`M ≥ 1`, strict dominance for `M ≥ 2`):**
        `invVarWeight` sums to `1`, achieves `comboVariance = fusedVariance`, globally minimizes
        `comboVariance` over ALL affine combinations `∑ w_m = 1` (strictly whenever `w ≠ invVarWeight`),
        strictly beats every single modality (`fusedVariance v < v m` when `M ≥ 2`), and strictly
        improves whenever any informative new modality (`v_new > 0`) is fused;
    (2) **Safe Negative-Transfer Guard & Dual Dominance (directly composing `Edge 16c`
        `crossHumanShrinkMSE`):** Adaptive Empirical-Bayes weight `α* = V_n / (V_n + Δ²) ∈ (0, 1)`
        strictly beats BOTH pure within-subject (`α = 0`, risk `V_n`) AND pure zero-shot population
        prior (`α = 1`, risk `Δ²`), equals harmonic precision `(V_n⁻¹ + Δ²⁻¹)⁻¹`, strictly decreases
        as personal calibration variance `V_n` shrinks, whereas any fixed `α ∈ (0, 1)` suffers strict
        negative transfer (`V_n < crossHumanShrinkMSE V_n Δ² α`) once `V_n < α Δ² / (2 - α)`;
    (3) **Exact Hardware-Gain (`g > 0`) + DC-Offset (`d ∈ ℝ`) Quotient Invariance (with non-degenerate
        zero-mean & unit-norm) & Precision-Fused `Gate 18` `O(D)` Equivariance:**
        `scaleDCQuotient` is identically invariant under arbitrary gain `g > 0` and DC offset `d ∈ ℝ`,
        has exact zero mean, and has exact unit `ℓ²` norm for EVERY non-constant signal (`∃ i j, x i ≠ x j`);
        for any `Q ∈ O(D)` (`Qᵀ Q = 1`, including improper reflections `det Q = -1`), `Q` commutes
        identically with `fusedPriorVec` and preserves fused norms and retrieval inner products;
    (4) **Closed-Form Multi-Axis Diffusion Speedup Ratio (`Edge 26d`):** Any prior-induced reliability
        lift `1/2 < p_raw < p_prior < 1` strictly shrinks `bhattacharyyaFactor`, strictly cuts
        `confirmTicksReq r p δ`, and achieves exact speedup factor
        `log(1/B(p_prior)) / log(1/B(p_raw)) > 1`. -/
theorem multimodal_precision_fusion_dominance_and_safe_ood_gating :
    -- Part 1: Multi-modal inverse-variance precision fusion global optimality & strict dominance
    (∀ {M : ℕ} (v : Fin M → ℝ), 0 < M → (∀ m, 0 < v m) →
      0 < totalPrecision v ∧
      (∑ m : Fin M, invVarWeight v m) = 1 ∧
      (∀ m : Fin M, 0 < invVarWeight v m) ∧
      comboVariance (invVarWeight v) v = fusedVariance v ∧
      (∀ w : Fin M → ℝ, (∑ m : Fin M, w m) = 1 →
        fusedVariance v ≤ comboVariance w v ∧
        (w ≠ invVarWeight v → fusedVariance v < comboVariance w v)) ∧
      (2 ≤ M → ∀ m : Fin M, fusedVariance v < v m) ∧
      (∀ v_new : ℝ, 0 < v_new → (totalPrecision v + v_new⁻¹)⁻¹ < fusedVariance v)) ∧
    -- Part 2: Safe negative-transfer guard & dual dominance directly composing Edge 16c `crossHumanShrinkMSE`
    (∀ (V_n Δ2 : ℝ), 0 < V_n → 0 < Δ2 →
      let α_star : ℝ := V_n / (V_n + Δ2)
      0 < α_star ∧ α_star < 1 ∧
      crossHumanShrinkMSE V_n Δ2 α_star < V_n ∧
      crossHumanShrinkMSE V_n Δ2 α_star < Δ2 ∧
      crossHumanShrinkMSE V_n Δ2 α_star = (V_n⁻¹ + Δ2⁻¹)⁻¹ ∧
      (∀ α : ℝ, 0 < α → α < 1 → V_n < α * Δ2 / (2 - α) →
        V_n < crossHumanShrinkMSE V_n Δ2 α) ∧
      (∀ V_n2 : ℝ, 0 < V_n2 → V_n2 < V_n →
        V_n2 / (V_n2 + Δ2) < α_star)) ∧
    -- Part 3: Gain/DC quotient invariance (with zero-mean & unit-norm) + O(D) precision-fused equivariance
    ((∀ {C : ℕ}, 0 < C → ∀ (g d : ℝ), 0 < g → ∀ (x : Fin C → ℝ),
        scaleDCQuotient (fun i => g * x i + d) = scaleDCQuotient x ∧
        (∑ i : Fin C, scaleDCQuotient x i) = 0 ∧
        ((∃ i j : Fin C, x i ≠ x j) → (∑ i : Fin C, (scaleDCQuotient x i) ^ 2) = 1)) ∧
     (∀ {M D : ℕ} (Q : Matrix (Fin D) (Fin D) ℝ) (v : Fin M → ℝ) (u : Fin M → Fin D → ℝ) (q : Fin D → ℝ),
        Qᵀ * Q = 1 →
        Q.mulVec (fusedPriorVec v u) = fusedPriorVec v (fun m => Q.mulVec (u m)) ∧
        dotProduct (Q.mulVec (fusedPriorVec v u)) (Q.mulVec (fusedPriorVec v u)) =
          dotProduct (fusedPriorVec v u) (fusedPriorVec v u) ∧
        dotProduct (Q.mulVec (fusedPriorVec v u)) (Q.mulVec q) =
          dotProduct (fusedPriorVec v u) q)) ∧
    -- Part 4: Closed-form multi-axis diffusion speedup ratio from prior reliability lift (Edge 26d)
    (∀ (r : ℕ) (p_raw p_prior δ : ℝ),
      1 ≤ r → 0 < δ → δ < 1 →
      1 / 2 < p_raw → p_raw < p_prior → p_prior < 1 →
      bhattacharyyaFactor p_prior < bhattacharyyaFactor p_raw ∧
      confirmTicksReq r p_prior δ < confirmTicksReq r p_raw δ ∧
      confirmTicksReq r p_raw δ / confirmTicksReq r p_prior δ =
        Real.log (1 / bhattacharyyaFactor p_prior) / Real.log (1 / bhattacharyyaFactor p_raw) ∧
      1 < Real.log (1 / bhattacharyyaFactor p_prior) / Real.log (1 / bhattacharyyaFactor p_raw)) := by
  refine ⟨?_, ?_, ?_, ?_⟩
  · -- Part 1: Multi-modal precision fusion
    intro M v hM hv
    have hNonempty : (Finset.univ : Finset (Fin M)).Nonempty :=
      ⟨⟨0, hM⟩, Finset.mem_univ _⟩
    have hP_pos : 0 < totalPrecision v :=
      Finset.sum_pos (fun m _ => inv_pos.mpr (hv m)) hNonempty
    have hP_ne : totalPrecision v ≠ 0 := ne_of_gt hP_pos
    have hsum_w : (∑ m : Fin M, invVarWeight v m) = 1 := by
      unfold invVarWeight
      rw [← Finset.sum_div]
      exact div_self hP_ne
    have hw_pos : ∀ m : Fin M, 0 < invVarWeight v m := fun m =>
      div_pos (inv_pos.mpr (hv m)) hP_pos
    have hach : comboVariance (invVarWeight v) v = fusedVariance v := by
      unfold comboVariance invVarWeight fusedVariance
      have hterm : ∀ m : Fin M, ((v m)⁻¹ / totalPrecision v) ^ 2 * v m =
          (v m)⁻¹ / (totalPrecision v) ^ 2 := by
        intro m
        have hvm : v m ≠ 0 := ne_of_gt (hv m)
        field_simp [hvm, hP_ne]
      simp_rw [hterm, ← Finset.sum_div]
      change totalPrecision v / (totalPrecision v) ^ 2 = (totalPrecision v)⁻¹
      field_simp [hP_ne]
    have hopt : ∀ w : Fin M → ℝ, (∑ m : Fin M, w m) = 1 →
        fusedVariance v ≤ comboVariance w v ∧
        (w ≠ invVarWeight v → fusedVariance v < comboVariance w v) := by
      intro w hw1
      have hcomp : comboVariance w v - fusedVariance v =
          ∑ m : Fin M, v m * (w m - invVarWeight v m) ^ 2 := by
        have hexp :
            ∑ m : Fin M, v m * (w m - invVarWeight v m) ^ 2 =
            ∑ m : Fin M, ((w m) ^ 2 * v m - 2 * w m * (v m * invVarWeight v m) +
              (invVarWeight v m) ^ 2 * v m) := by
          refine Finset.sum_congr rfl fun m _ => by ring
        rw [hexp]
        simp_rw [Finset.sum_add_distrib, Finset.sum_sub_distrib]
        have hmid : ∀ m : Fin M, v m * invVarWeight v m = fusedVariance v := by
          intro m
          unfold invVarWeight fusedVariance
          have hvm : v m ≠ 0 := ne_of_gt (hv m)
          field_simp [hvm, hP_ne]
        simp_rw [hmid]
        have hcross : (∑ m : Fin M, 2 * w m * fusedVariance v) = 2 * fusedVariance v := by
          have : ∀ m : Fin M, 2 * w m * fusedVariance v = (2 * fusedVariance v) * w m := fun m => by ring
          simp_rw [this, ← Finset.mul_sum, hw1, mul_one]
        rw [hcross]
        change comboVariance w v - fusedVariance v =
          comboVariance w v - 2 * fusedVariance v + comboVariance (invVarWeight v) v
        rw [hach]
        ring
      have hnn : 0 ≤ ∑ m : Fin M, v m * (w m - invVarWeight v m) ^ 2 :=
        Finset.sum_nonneg fun m _ => mul_nonneg (hv m).le (sq_nonneg _)
      refine ⟨by linarith, fun hne => ?_⟩
      have hex : ∃ m0 : Fin M, w m0 ≠ invVarWeight v m0 := by
        by_contra hall
        push Not at hall
        exact hne (funext hall)
      rcases hex with ⟨m0, hm0⟩
      have hpos_m0 : 0 < v m0 * (w m0 - invVarWeight v m0) ^ 2 :=
        mul_pos (hv m0) (sq_pos_of_ne_zero (sub_ne_zero.mpr hm0))
      have hsum_pos : 0 < ∑ m : Fin M, v m * (w m - invVarWeight v m) ^ 2 :=
        lt_of_lt_of_le hpos_m0
          (Finset.single_le_sum (f := fun m : Fin M => v m * (w m - invVarWeight v m) ^ 2)
            (fun m _ => mul_nonneg (hv m).le (sq_nonneg _)) (Finset.mem_univ m0))
      linarith
    have hdom : 2 ≤ M → ∀ m : Fin M, fusedVariance v < v m := by
      intro hM2 m
      unfold fusedVariance
      have hother : ∃ m' : Fin M, m' ≠ m := by
        by_cases hm0 : m.val = 0
        · exact ⟨⟨1, by omega⟩, fun h => by have := congrArg Fin.val h; simp at this; omega⟩
        · exact ⟨⟨0, by omega⟩, fun h => by have := congrArg Fin.val h; simp at this; exact hm0 this.symm⟩
      rcases hother with ⟨m', hm'⟩
      have hm'_mem : m' ∈ (Finset.univ : Finset (Fin M)).erase m :=
        Finset.mem_erase.mpr ⟨hm', Finset.mem_univ m'⟩
      have hsplit : totalPrecision v = (v m)⁻¹ + ∑ j ∈ Finset.univ.erase m, (v j)⁻¹ := by
        unfold totalPrecision
        rw [← Finset.add_sum_erase Finset.univ (fun j => (v j)⁻¹) (Finset.mem_univ m)]
      have hrest_pos : 0 < ∑ j ∈ Finset.univ.erase m, (v j)⁻¹ :=
        lt_of_lt_of_le (inv_pos.mpr (hv m'))
          (Finset.single_le_sum (fun j _ => (inv_pos.mpr (hv j)).le) hm'_mem)
      have hlt_inv : (v m)⁻¹ < totalPrecision v := by linarith
      have hinv := inv_strictAnti₀ (inv_pos.mpr (hv m)) hlt_inv
      simpa using hinv
    have hadd : ∀ v_new : ℝ, 0 < v_new → (totalPrecision v + v_new⁻¹)⁻¹ < fusedVariance v := by
      intro v_new hvnew
      unfold fusedVariance
      exact inv_strictAnti₀ hP_pos (by linarith [inv_pos.mpr hvnew])
    exact ⟨hP_pos, hsum_w, hw_pos, hach, hopt, hdom, hadd⟩
  · -- Part 2: Safe negative-transfer guard & dual dominance composing Edge 16c
    intro V_n Δ2 hV hΔ α_star
    have h16c := cross_human_prior_shrinkage_exact_crossover V_n Δ2 hV (le_of_lt hΔ)
    have hden : 0 < V_n + Δ2 := by linarith
    have hden_ne : V_n + Δ2 ≠ 0 := ne_of_gt hden
    have hV_ne : V_n ≠ 0 := ne_of_gt hV
    have hΔ_ne : Δ2 ≠ 0 := ne_of_gt hΔ
    have hα_pos : 0 < α_star := div_pos hV hden
    have hα_lt1 : α_star < 1 := (div_lt_one hden).mpr (by linarith)
    have hlt_V : crossHumanShrinkMSE V_n Δ2 α_star < V_n := h16c.2.2.1
    have hharm : crossHumanShrinkMSE V_n Δ2 α_star = (V_n⁻¹ + Δ2⁻¹)⁻¹ := by
      dsimp only [crossHumanShrinkMSE, α_star]
      have hinv_sum : V_n⁻¹ + Δ2⁻¹ = (V_n + Δ2) / (V_n * Δ2) := by
        field_simp [hV_ne, hΔ_ne]
        ring
      rw [hinv_sum, inv_div]
      field_simp [hden_ne, hV_ne, hΔ_ne]
      ring
    have hlt_Δ : crossHumanShrinkMSE V_n Δ2 α_star < Δ2 := by
      rw [hharm]
      have hinv_lt : Δ2⁻¹ < V_n⁻¹ + Δ2⁻¹ := by linarith [inv_pos.mpr hV]
      simpa using inv_strictAnti₀ (inv_pos.mpr hΔ) hinv_lt
    have hneg_trans : ∀ α : ℝ, 0 < α → α < 1 → V_n < α * Δ2 / (2 - α) →
        V_n < crossHumanShrinkMSE V_n Δ2 α := by
      intro α hα0 _ hlt
      have h2m : 0 < 2 - α := by linarith
      have hmul : V_n * (2 - α) < α * Δ2 := (lt_div_iff₀ h2m).mp hlt
      have hdiff : crossHumanShrinkMSE V_n Δ2 α - V_n = α * (α * Δ2 - (2 - α) * V_n) := by
        unfold crossHumanShrinkMSE; ring
      have hpos : 0 < α * (α * Δ2 - (2 - α) * V_n) := mul_pos hα0 (by linarith)
      linarith
    have hdec : ∀ V_n2 : ℝ, 0 < V_n2 → V_n2 < V_n → V_n2 / (V_n2 + Δ2) < α_star := by
      intro V_n2 hV2 hlt
      dsimp only [α_star]
      rw [div_lt_div_iff₀ (by linarith : 0 < V_n2 + Δ2) hden]
      nlinarith
    exact ⟨hα_pos, hα_lt1, hlt_V, hlt_Δ, hharm, hneg_trans, hdec⟩
  · -- Part 3: Gain/DC quotient invariance (with zero-mean & unit-norm) + O(D) precision-fused equivariance
    refine ⟨?_, ?_⟩
    · intro C hC g d hg x
      refine ⟨?_, ?_, ?_⟩
      · ext i
        unfold scaleDCQuotient
        simp_rw [vecCenter_affine hC g d x]
        have hsum : (∑ j : Fin C, (g * vecCenter x j) ^ 2) =
            g ^ 2 * ∑ j : Fin C, (vecCenter x j) ^ 2 := by
          simp_rw [mul_pow]
          rw [← Finset.mul_sum]
        rw [hsum, Real.sqrt_mul (sq_nonneg g), Real.sqrt_sq hg.le]
        have hg_ne : g ≠ 0 := ne_of_gt hg
        by_cases hrt : Real.sqrt (∑ j : Fin C, (vecCenter x j) ^ 2) = 0
        · simp [hrt]
        · field_simp [hg_ne, hrt]
      · unfold scaleDCQuotient
        rw [← Finset.sum_div, sum_vecCenter hC x, zero_div]
      · rintro ⟨i, j, hij⟩
        have hnz : ∃ k : Fin C, vecCenter x k ≠ 0 := by
          by_contra hall
          push Not at hall
          have hi : x i = vecMean x := sub_eq_zero.mp (hall i)
          have hj : x j = vecMean x := sub_eq_zero.mp (hall j)
          exact hij (hi.trans hj.symm)
        rcases hnz with ⟨k, hk⟩
        have hsum_pos : 0 < ∑ t : Fin C, (vecCenter x t) ^ 2 :=
          lt_of_lt_of_le (sq_pos_of_ne_zero hk)
            (Finset.single_le_sum (f := fun t : Fin C => (vecCenter x t) ^ 2)
              (fun t _ => sq_nonneg _) (Finset.mem_univ k))
        unfold scaleDCQuotient
        simp_rw [div_pow, Real.sq_sqrt hsum_pos.le, ← Finset.sum_div]
        exact div_self (ne_of_gt hsum_pos)
    · intro M D Q v u q hQ
      have hequiv : Q.mulVec (fusedPriorVec v u) = fusedPriorVec v (fun m => Q.mulVec (u m)) := by
        ext i
        simp only [Matrix.mulVec, dotProduct, fusedPriorVec]
        simp_rw [Finset.mul_sum]
        rw [Finset.sum_comm]
        refine Finset.sum_congr rfl fun m _ => ?_
        refine Finset.sum_congr rfl fun j _ => by ring
      have hdot : ∀ a b : Fin D → ℝ, dotProduct (Q.mulVec a) (Q.mulVec b) = dotProduct a b := by
        intro a b
        rw [Matrix.dotProduct_mulVec, ← Matrix.mulVec_transpose, Matrix.mulVec_mulVec, hQ, Matrix.one_mulVec]
      exact ⟨hequiv, hdot _ _, hdot _ _⟩
  · -- Part 4: Bhattacharyya & confirmTicksReq speedup ratio (directly from Edge 26d)
    intro r p_raw p_prior δ hr hδ0 hδ1 hp_half hp_lt hp_lt1
    have h26d := (foldcore_personal_adaptation_vs_stateless_frozen_readout).2.2.1
      r p_raw p_prior δ hr hp_half hp_lt hp_lt1 hδ0 hδ1
    have hB_pr_pos : 0 < bhattacharyyaFactor p_prior := h26d.1
    have hB_lt : bhattacharyyaFactor p_prior < bhattacharyyaFactor p_raw := h26d.2.1
    have hB_rw_lt1 : bhattacharyyaFactor p_raw < 1 := h26d.2.2.1
    have hT_lt : confirmTicksReq r p_prior δ < confirmTicksReq r p_raw δ := h26d.2.2.2
    have hB_rw_pos : 0 < bhattacharyyaFactor p_raw := lt_trans hB_pr_pos hB_lt
    have hB_pr_lt1 : bhattacharyyaFactor p_prior < 1 := lt_trans hB_lt hB_rw_lt1
    have hlog_rw_pos : 0 < Real.log (1 / bhattacharyyaFactor p_raw) :=
      Real.log_pos ((one_lt_div hB_rw_pos).mpr hB_rw_lt1)
    have hlog_pr_pos : 0 < Real.log (1 / bhattacharyyaFactor p_prior) :=
      Real.log_pos ((one_lt_div hB_pr_pos).mpr hB_pr_lt1)
    have hlog_lt : Real.log (1 / bhattacharyyaFactor p_raw) < Real.log (1 / bhattacharyyaFactor p_prior) := by
      apply Real.log_lt_log (div_pos one_pos hB_rw_pos)
      exact div_lt_div_of_pos_left one_pos hB_pr_pos hB_lt
    have hr_pos : (0 : ℝ) < (r : ℝ) := by exact_mod_cast (by omega : 0 < r)
    have hr_ge1 : (1 : ℝ) ≤ (r : ℝ) := by exact_mod_cast hr
    have hlog_rd_pos : 0 < Real.log ((r : ℝ) / δ) :=
      Real.log_pos ((one_lt_div hδ0).mpr (lt_of_lt_of_le hδ1 hr_ge1))
    have hratio : confirmTicksReq r p_raw δ / confirmTicksReq r p_prior δ =
        Real.log (1 / bhattacharyyaFactor p_prior) / Real.log (1 / bhattacharyyaFactor p_raw) := by
      unfold confirmTicksReq
      field_simp [ne_of_gt hr_pos, ne_of_gt hlog_rd_pos, ne_of_gt hlog_rw_pos, ne_of_gt hlog_pr_pos]
    exact ⟨hB_lt, hT_lt, hratio, (one_lt_div hlog_rw_pos).mpr hlog_lt⟩

/-! ## Section 3: `Edge 27c` (`root := .rooted`, `spine_law_strict 2/2`) — Unified Prior `CLR` Speedup & Bias Immunity -/

/-- Unclamped single `CLR` Euler step `K + clrDrift η r c K` is strictly increasing in `K` on `(0, ∞)`
    for `0 < η < r / 2` and `0 ≤ c` (directly via `R0Monotone.R0_strictMonoOn`), and strictly
    increasing in `c` for `K > 0`. -/
private lemma clrUnclamped_strictMono_K {η r c K1 K2 : ℝ}
    (hr : 0 < r) (hη_pos : 0 < η) (hη_lt : η < r / 2) (hc_nn : 0 ≤ c)
    (hK1_pos : 0 < K1) (hK_lt : K1 < K2) :
    K1 + clrDrift η r c K1 < K2 + clrDrift η r c K2 := by
  unfold clrDrift
  have h1m : 0 < 1 - 2 * η / r := by
    have : 2 * η / r < 1 := (div_lt_one hr).mpr (by linarith)
    linarith
  have hR_lt : R0 K1 < R0 K2 := R0_strictMonoOn hK1_pos.le (lt_trans hK1_pos hK_lt).le hK_lt
  have hlin1 : K1 + η * (c * R0 K1 - 2 * K1 / r) = (1 - 2 * η / r) * K1 + η * (c * R0 K1) := by ring
  have hlin2 : K2 + η * (c * R0 K2 - 2 * K2 / r) = (1 - 2 * η / r) * K2 + η * (c * R0 K2) := by ring
  rw [hlin1, hlin2]
  have h1 : (1 - 2 * η / r) * K1 < (1 - 2 * η / r) * K2 := mul_lt_mul_of_pos_left hK_lt h1m
  have h2 : c * R0 K1 ≤ c * R0 K2 := mul_le_mul_of_nonneg_left hR_lt.le hc_nn
  linarith [mul_le_mul_of_nonneg_left h2 hη_pos.le]

/-- Clamped `CLR` step is monotone in `(c, K)` for `0 < η < r/2`, `0 ≤ c1 ≤ c2`, `0 < K1 ≤ K2`. -/
private lemma clrStepClamped_mono {K_floor η r c1 c2 K1 K2 : ℝ}
    (hr : 0 < r) (hη_pos : 0 < η) (hη_lt : η < r / 2)
    (hc1_nn : 0 ≤ c1) (hc_le : c1 ≤ c2)
    (hK1_pos : 0 < K1) (hK_le : K1 ≤ K2) :
    clrStepClamped K_floor η r c1 K1 ≤ clrStepClamped K_floor η r c2 K2 := by
  unfold clrStepClamped
  apply max_le_max_left K_floor
  have hstep1 : K1 + clrDrift η r c1 K1 ≤ K1 + clrDrift η r c2 K1 := by
    unfold clrDrift
    have hR1 : 0 < R0 K1 := bessel_R0_pos_of_pos hK1_pos
    have hmul : c1 * R0 K1 ≤ c2 * R0 K1 := mul_le_mul_of_nonneg_right hc_le hR1.le
    linarith [mul_le_mul_of_nonneg_left (by linarith : c1 * R0 K1 - 2 * K1 / r ≤ c2 * R0 K1 - 2 * K1 / r) hη_pos.le]
  have hstep2 : K1 + clrDrift η r c2 K1 ≤ K2 + clrDrift η r c2 K2 := by
    rcases eq_or_lt_of_le hK_le with rfl | hlt
    · exact le_rfl
    · exact (clrUnclamped_strictMono_K hr hη_pos hη_lt (le_trans hc1_nn hc_le) hK1_pos hlt).le
  exact le_trans hstep1 hstep2

/-- Pointwise dominance of `clrTrajClamped` under higher nonnegative coherence stream (`0 < η < r/2`). -/
lemma clrTrajClamped_mono_c {K_floor η r K0 : ℝ} {c1 c2 : ℕ → ℝ}
    (hr : 0 < r) (hη_pos : 0 < η) (hη_lt : η < r / 2)
    (hKf : 0 < K_floor) (hK0 : K_floor ≤ K0)
    (hc1_nn : ∀ t, 0 ≤ c1 t) (hc_le : ∀ t, c1 t ≤ c2 t) :
    ∀ t : ℕ, clrTrajClamped K_floor η r c1 K0 t ≤ clrTrajClamped K_floor η r c2 K0 t := by
  intro t
  induction t with
  | zero => simp [clrTrajClamped]
  | succ t ih =>
      unfold clrTrajClamped
      have hK1_pos : 0 < clrTrajClamped K_floor η r c1 K0 t :=
        lt_of_lt_of_le hKf (ZeroNNClosedLoopPhaseDiffusionLaws.clrTrajClamped_ge_floor c1 hK0 t)
      exact clrStepClamped_mono hr hη_pos hη_lt (hc1_nn t) (hc_le t) hK1_pos ih

/-- **EDGE 27C (`unified_prior_clr_diffusion_speedup_and_bias_immunity`)**:
    Pure `Spine.clr` (`root := .rooted`, `2/2` top-level conjuncts directly invoking `CLR.clrDrift`,
    `R0Monotone.R0_strictMonoOn`, `Edge 26c`, and `Edge 27a`):
    (1) **Canonical `CLR` Crystallization Speedup & Strict Pointwise Dominance:**
        Whenever the unified brain prior lifts `1/2 < p_raw < p_prior < 1` above `cCritAt r K_lock`
        (`0 < η < r/2`), expected second-moment coherence satisfies `cCritAt r K_lock < μ_raw < μ_prior < 1`,
        canonical `clrDrift` is strictly faster at EVERY `K > 0`, `clrTrajClamped` under `p_prior`
        **strictly** dominates `p_raw` at EVERY `t ≥ 1` (`K_raw(t) < K_prior(t)`), actual crossing
        occurs no later (`K_lock ≤ K_raw(t) → K_lock ≤ K_prior(t)`), guaranteed ascent satisfies
        `0 < δ_raw < δ_prior`, and the Lean commit horizon tightens:
        `⌈(K_lock - K0)/δ_prior⌉ ≤ ⌈(K_lock - K0)/δ_raw⌉`;
    (2) **Sharp Mean-Field `CLR` Separation at True Chance (`p_+ + p_- = 1`, `cCritAt r K_lock < b²`):**
        Blind randomized probe polarity (`c_t ≡ (polRandVoteExpect)² = 0 < 4/r`) commits `0` clauses
        forever and latches fail-closed (`clrLiveGain = 0`) in finite ticks, whereas raw unrandomized
        biased readout (`c_t ≡ (rawVoteExpect)² = b² > cCritAt r K_lock`) fires a spurious false commit
        `(1, K0)` in finite ticks despite zero true brain signal! -/
theorem unified_prior_clr_diffusion_speedup_and_bias_immunity :
    -- Part 1: Canonical CLR drift lift, STRICT pointwise trajectory dominance, actual crossing & horizon tightening
    (∀ (K_floor K0 K_lock η r p_raw p_prior : ℝ),
      0 < r → 0 < η → η < r / 2 →
      0 < K_floor → K_floor ≤ K0 → K0 < K_lock →
      1 / 2 < p_raw → p_raw < p_prior → p_prior < 1 →
      let μ_raw : ℝ := (2 * p_raw - 1) ^ 2
      let μ_prior : ℝ := (2 * p_prior - 1) ^ 2
      cCritAt r K_lock < μ_raw →
      let δ_raw := η * K_floor * (2 / r) * (μ_raw / cCritAt r K_lock - 1)
      let δ_prior := η * K_floor * (2 / r) * (μ_prior / cCritAt r K_lock - 1)
      (μ_raw < μ_prior ∧ μ_prior < 1) ∧
      (∀ K : ℝ, 0 < K → clrDrift η r μ_raw K < clrDrift η r μ_prior K) ∧
      (∀ t : ℕ, clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t ≤
        clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t) ∧
      (∀ t : ℕ, 1 ≤ t → clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t <
        clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t) ∧
      (∀ t : ℕ, K_lock ≤ clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t →
        K_lock ≤ clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t) ∧
      0 < δ_raw ∧ δ_raw < δ_prior ∧
      Nat.ceil ((K_lock - K0) / δ_prior) ≤ Nat.ceil ((K_lock - K0) / δ_raw) ∧
      (∃ T : ℕ, 1 ≤ T ∧ T ≤ Nat.ceil ((K_lock - K0) / δ_prior) ∧
        (clrAdvanceTraj K_floor K0 K_lock η r (fun _ => μ_prior) T).1 = 1 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r (fun _ => μ_prior) T).2 = K0)) ∧
    -- Part 2: Sharp mean-field CLR separation at chance: blind polarity fail-closes vs. raw bias false-commits
    (∀ (K_floor K0 K_lock η r p_pos p_neg : ℝ) (σ_b : Bool),
      0 < r → 0 < η → η < r / 2 →
      0 < K_floor → K_floor ≤ K0 → K0 < K_lock →
      p_pos + p_neg = 1 →
      cCritAt r K_lock < (threshBias p_pos p_neg) ^ 2 →
      let c_rand : ℕ → ℝ := fun _ => (polRandVoteExpect p_pos p_neg σ_b) ^ 2
      let c_raw : ℕ → ℝ := fun _ => (rawVoteExpect p_pos p_neg σ_b) ^ 2
      -- Blind randomized polarity: 0 false commits forever + finite-time fail-closed latch
      ((∀ t : ℕ, clrTrajClamped K_floor η r c_rand K0 t < K_lock ∧
          (clrAdvanceTraj K_floor K0 K_lock η r c_rand t).1 = 0) ∧
        ∃ T_prune : ℕ, ∀ t ≥ T_prune,
          clrTrajClamped K_floor η r c_rand K0 t = K_floor ∧
          clrLiveGain K_floor (clrTrajClamped K_floor η r c_rand K0 t) = 0) ∧
      -- Raw unrandomized biased readout: fires spurious false commit in finite ticks despite zero true signal!
      (∃ T_false : ℕ, 1 ≤ T_false ∧
        (clrAdvanceTraj K_floor K0 K_lock η r c_raw T_false).1 = 1 ∧
        (clrAdvanceTraj K_floor K0 K_lock η r c_raw T_false).2 = K0)) := by
  refine ⟨?_, ?_⟩
  · -- Part 1: Canonical CLR speedup, STRICT dominance, crossing dominance & horizon tightening
    intro K_floor K0 K_lock η r p_raw p_prior hr hη_pos hη_lt hKf hK0_ge hK0_lt hp_half hp_lt hp_lt1
      μ_raw μ_prior hμ_gt δ_raw δ_prior
    have hμ_lt : μ_raw < μ_prior := by
      dsimp only [μ_raw, μ_prior]
      nlinarith
    have hμ_lt1 : μ_prior < 1 := by
      dsimp only [μ_prior]
      nlinarith [hp_half, hp_lt, hp_lt1]
    have hμ_pr_gt : cCritAt r K_lock < μ_prior := lt_trans hμ_gt hμ_lt
    have hKlock_pos : 0 < K_lock := lt_trans (lt_of_lt_of_le hKf hK0_ge) hK0_lt
    have hcc_pos : 0 < cCritAt r K_lock := by
      unfold cCritAt
      exact div_pos (by linarith) (mul_pos hr (bessel_R0_pos_of_pos hKlock_pos))
    have hdrift_lt : ∀ K : ℝ, 0 < K → clrDrift η r μ_raw K < clrDrift η r μ_prior K := by
      intro K hK
      unfold clrDrift
      have hmul : μ_raw * R0 K < μ_prior * R0 K := mul_lt_mul_of_pos_right hμ_lt (bessel_R0_pos_of_pos hK)
      exact mul_lt_mul_of_pos_left (by linarith) hη_pos
    have htraj_le : ∀ t : ℕ, clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t ≤
        clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t :=
      clrTrajClamped_mono_c hr hη_pos hη_lt hKf hK0_ge (fun _ => sq_nonneg _) (fun _ => hμ_lt.le)
    have h26c_raw := (clr_crystallization_latch_false_commit_suppression_and_advance).2.1
      K_floor K0 K_lock η r μ_raw (fun _ => μ_raw) hr hη_pos hKf hK0_ge hK0_lt hμ_gt (fun _ => le_rfl)
    have h26c_pr := (clr_crystallization_latch_false_commit_suppression_and_advance).2.1
      K_floor K0 K_lock η r μ_prior (fun _ => μ_prior) hr hη_pos hKf hK0_ge hK0_lt hμ_pr_gt (fun _ => le_rfl)
    have hδ_raw_pos : 0 < δ_raw := h26c_raw.1
    -- Strict pointwise dominance for ALL t ≥ 1:
    -- Since cCritAt r K_floor < cCritAt r K_lock < μ_raw, at K_floor we have clrDrift η r μ_raw K_floor > 0,
    -- hence by strict monotonicity of `K ↦ K + clrDrift η r μ K` on `(0, ∞)`, for ALL K ≥ K_floor,
    -- `K + clrDrift η r μ_prior K > K + clrDrift η r μ_raw K > K_floor` (never clamped!).
    have hKf_lift_raw : K_floor < K_floor + clrDrift η r μ_raw K_floor := by
      have hKf_lt_Kl : K_floor < K_lock := lt_of_le_of_lt hK0_ge hK0_lt
      have hcc_le : cCritAt r K_floor < cCritAt r K_lock :=
        cCritAt_strictMonoOn_pos hr hKf hKlock_pos hKf_lt_Kl
      have hμ_gt_Kf : cCritAt r K_floor < μ_raw := lt_trans hcc_le hμ_gt
      have hR_Kf : 0 < R0 K_floor := bessel_R0_pos_of_pos hKf
      have hmul_pos : 0 < r * R0 K_floor := mul_pos hr hR_Kf
      unfold cCritAt at hμ_gt_Kf
      have hdiv := (div_lt_iff₀ hmul_pos).mp hμ_gt_Kf
      have hpos_inner : 0 < μ_raw * R0 K_floor - 2 * K_floor / r := by
        have h2 : 2 * K_floor / r < μ_raw * R0 K_floor := by
          rw [div_lt_iff₀ hr]
          linarith
        linarith
      unfold clrDrift
      linarith [mul_pos hη_pos hpos_inner]
    have htraj_lt : ∀ t : ℕ, 1 ≤ t →
        clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t <
          clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t := by
      intro t ht
      obtain ⟨k, rfl⟩ := Nat.exists_eq_succ_of_ne_zero (by omega : t ≠ 0)
      induction k with
      | zero =>
          simp only [clrTrajClamped, clrStepClamped]
          have hK0_pos : 0 < K0 := lt_of_lt_of_le hKf hK0_ge
          have hraw_gt_Kf : K_floor < K0 + clrDrift η r μ_raw K0 := by
            rcases eq_or_lt_of_le hK0_ge with rfl | hlt
            · exact hKf_lift_raw
            · exact lt_trans hKf_lift_raw (clrUnclamped_strictMono_K hr hη_pos hη_lt (sq_nonneg _) hKf hlt)
          have hstep_lt : K0 + clrDrift η r μ_raw K0 < K0 + clrDrift η r μ_prior K0 := by
            linarith [hdrift_lt K0 hK0_pos]
          rw [max_eq_right hraw_gt_Kf.le, max_eq_right (lt_trans hraw_gt_Kf hstep_lt).le]
          exact hstep_lt
      | succ m ih =>
          have hlt_prev := ih (Nat.succ_pos m)
          set Kr := clrTrajClamped K_floor η r (fun _ => μ_raw) K0 (m + 1)
          set Kp := clrTrajClamped K_floor η r (fun _ => μ_prior) K0 (m + 1)
          have hKr_ge : K_floor ≤ Kr :=
            ZeroNNClosedLoopPhaseDiffusionLaws.clrTrajClamped_ge_floor (fun _ => μ_raw) hK0_ge (m + 1)
          have hKr_pos : 0 < Kr := lt_of_lt_of_le hKf hKr_ge
          have hraw_gt_Kf : K_floor < Kr + clrDrift η r μ_raw Kr := by
            rcases eq_or_lt_of_le hKr_ge with hEq | hlt
            · rw [← hEq]; exact hKf_lift_raw
            · exact lt_trans hKf_lift_raw (clrUnclamped_strictMono_K hr hη_pos hη_lt (sq_nonneg _) hKf hlt)
          have h1 : Kr + clrDrift η r μ_raw Kr < Kr + clrDrift η r μ_prior Kr := by
            linarith [hdrift_lt Kr hKr_pos]
          have h2 : Kr + clrDrift η r μ_prior Kr < Kp + clrDrift η r μ_prior Kp :=
            clrUnclamped_strictMono_K hr hη_pos hη_lt (sq_nonneg _) hKr_pos hlt_prev
          have hstep_lt : Kr + clrDrift η r μ_raw Kr < Kp + clrDrift η r μ_prior Kp := lt_trans h1 h2
          change clrStepClamped K_floor η r μ_raw Kr < clrStepClamped K_floor η r μ_prior Kp
          unfold clrStepClamped
          rw [max_eq_right hraw_gt_Kf.le, max_eq_right (lt_trans hraw_gt_Kf hstep_lt).le]
          exact hstep_lt
    have hcross : ∀ t : ℕ, K_lock ≤ clrTrajClamped K_floor η r (fun _ => μ_raw) K0 t →
        K_lock ≤ clrTrajClamped K_floor η r (fun _ => μ_prior) K0 t :=
      fun t hle => le_trans hle (htraj_le t)
    have hδ_lt : δ_raw < δ_prior := by
      dsimp only [δ_raw, δ_prior]
      have hfac : 0 < η * K_floor * (2 / r) := mul_pos (mul_pos hη_pos hKf) (div_pos two_pos hr)
      have hdiv : μ_raw / cCritAt r K_lock < μ_prior / cCritAt r K_lock :=
        div_lt_div_of_pos_right hμ_lt hcc_pos
      exact mul_lt_mul_of_pos_left (by linarith) hfac
    have hceil_le : Nat.ceil ((K_lock - K0) / δ_prior) ≤ Nat.ceil ((K_lock - K0) / δ_raw) := by
      apply Nat.ceil_mono
      exact div_le_div_of_nonneg_left (by linarith) hδ_raw_pos hδ_lt.le
    rcases h26c_pr.2.2.2 with ⟨T, hT1, hTceil, _, hadv1, hadv2⟩
    exact ⟨⟨hμ_lt, hμ_lt1⟩, hdrift_lt, htraj_le, htraj_lt, hcross, hδ_raw_pos, hδ_lt, hceil_le,
      ⟨T, hT1, hTceil, hadv1, hadv2⟩⟩
  · -- Part 2: Sharp mean-field CLR separation at true chance
    intro K_floor K0 K_lock η r p_pos p_neg σ_b hr hη_pos hη_lt hKf hK0_ge hK0_lt hch hbias_gt
      c_rand c_raw
    have h27a := blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal
    have hrand_zero : ∀ t : ℕ, c_rand t = 0 := fun _ => (h27a.2.2.1 p_pos p_neg σ_b).1 hch |>.2
    have hraw_eq : ∀ t : ℕ, c_raw t = (threshBias p_pos p_neg) ^ 2 := fun _ => (h27a.1 p_pos p_neg σ_b hch).2.1
    have hsub := (clr_crystallization_latch_false_commit_suppression_and_advance).1
      K_floor K0 K_lock η r 0 c_rand hr hη_pos hη_lt hKf hK0_ge hK0_lt
      (div_pos (by norm_num) hr) (fun t => by rw [hrand_zero t])
    have hsup := (clr_crystallization_latch_false_commit_suppression_and_advance).2.1
      K_floor K0 K_lock η r ((threshBias p_pos p_neg) ^ 2) c_raw hr hη_pos hKf hK0_ge hK0_lt
      hbias_gt (fun t => by rw [hraw_eq t])
    refine ⟨⟨fun t => ⟨hsub.2.2.2.1 t, (hsub.2.2.2.2.1 t).1⟩, ?_⟩, ?_⟩
    · rcases hsub.2.2.2.2.2.2 with ⟨T_prune, hTp⟩
      exact ⟨T_prune, fun t ht => ⟨(hTp t ht).1, (hTp t ht).2.1⟩⟩
    · rcases hsup.2.2.2 with ⟨T_false, hT1, _, _, hadv1, hadv2⟩
      exact ⟨T_false, hT1, hadv1, hadv2⟩

end

/-! ## Section 4: Computable `NodeMeta` Registry Records (Outside `noncomputable section`) -/

def node_blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal : NodeMeta :=
  { decl := ``blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal,
    rung := 0, kind := .proven, root := .mathematics,
    title := "Edge 27a: Asymmetric classifier kernel blind polarity-randomization bias annihilation & linked U-statistic",
    paper := "platonic-manifolds/experiments/zero_nn_eeg_manifold/ARCHITECTURE_PHASE_SPACE_CLOSED_LOOP_DIFFUSION.md; Pilot K10/K10b" }

def node_multimodal_precision_fusion_dominance_and_safe_ood_gating : NodeMeta :=
  { decl := ``multimodal_precision_fusion_dominance_and_safe_ood_gating,
    rung := 0, kind := .proven, root := .mathematics,
    title := "Edge 27b: Multi-modal precision fusion, Edge 16c dual dominance, gain/DC/O(D) invariance & diffusion speedup ratio",
    paper := "platonic-manifolds/experiments/zero_nn_eeg_manifold/ARCHITECTURE_PHASE_SPACE_CLOSED_LOOP_DIFFUSION.md; Pilot K10b" }

def node_unified_prior_clr_diffusion_speedup_and_bias_immunity : NodeMeta :=
  { decl := ``unified_prior_clr_diffusion_speedup_and_bias_immunity,
    rung := 0, kind := .proven, root := .rooted,
    title := "Edge 27c: Unified brain prior strict CLR trajectory dominance (via R0Monotone) & mean-field polarity safety",
    paper := "platonic-manifolds/experiments/zero_nn_eeg_manifold/ARCHITECTURE_PHASE_SPACE_CLOSED_LOOP_DIFFUSION.md; Pilot K10b" }

def RegisteredNodes_Edge27 : List NodeMeta :=
  [ node_blind_probe_polarity_randomization_bias_annihilation_and_balanced_signal
  , node_multimodal_precision_fusion_dominance_and_safe_ood_gating
  , node_unified_prior_clr_diffusion_speedup_and_bias_immunity
  ]

end Foundation.Rung0.ZeroNNUnifiedBrainPriorAndPolarityRandomizationLaws
