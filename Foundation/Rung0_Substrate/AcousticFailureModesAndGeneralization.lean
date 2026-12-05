/-
Rung 0 (substrate) — Mathematical Analysis of Five Structural Acoustic Failure Modes
and Zero-Shot Compositional Generalization in Pure-Physics Speech Synthesis:
1. Two-Cycle Aperiodicity (BAP) Inner-Product Moment Derivation, Correlated-Noise Bias,
   Deterministic Parallelogram `[0, 2]` Range & Legacy Fractional-Delay Low-Pass Attenuation
2. Time-Invariant & Time-Varying Causal FIR Zero Pre-Echo, Unit-Norm Interpolation Power-Dip
   Identity, Non-Causal Pre-Echo Witness & Pitch-Synchronous Glottal Noise Energy Conservation
3. Central-Difference + Second-Difference MLPG Modulation-Spectrum Operator (Exact Threshold
   `8 λ₂ ≥ λ₁`, Nyquist Rebound, Shrunk-Delta Gain), Forward-Difference Reference Model,
   Takamichi Log-Offset Leak & Scalar GV Modulation-Ratio Invariance
4. Line Spectral Frequency (LSF) Open-Simplex Convexity & Linear Gap Averaging vs. Linear-Domain
   and Log-Domain (Geometric-Mean) Shifted Lorentzian Peak Crushing & Bimodal Splitting
5. Zero-Shot Generalization to Unheard Phonemes: Non-Tautological Ridge One-Hot Constant-Bias
   Obstruction vs. Articulatory Parallelogram Cancellation & Transfer-Error Decomposition Bound

WHAT IS PROVEN (kernel-checked; Mathlib + Foundation.Meta only, zero `sorry`):
1. **Two-Cycle BAP Inner-Product Derivation, Correlated-Noise Bias, `[0, 2]` Range & Fractional Delay:**
   - `twoCycle_uncorrelated_powers`, `twoCycle_uncorrelated_bap_exact`, `threePair_uncorrelated_bap_exact`:
     In any real `InnerProductSpace ℝ E`, orthogonality `⟪p, n₁⟫ = ⟪p, n₂⟫ = ⟪n₁, n₂⟫ = 0` with
     `‖n₁‖² = ‖n₂‖² = σ²` derives `‖(2 : ℝ) • p + n₁ + n₂‖² = 4‖p‖² + 2σ²` and `‖n₁ - n₂‖² = 2σ²`,
     yielding exact ratio-of-expectations recovery `2 D / (S + D) = σ² / (‖p‖² + σ²)` (and identically
     across 3 cycle pairs).
   - `twoCycle_correlated_powers` & `twoCycle_correlated_bap_ratio`:
     Under overlapping-window noise correlation `⟪n₁, n₂⟫ = ρ σ² cos(ω T₀)`,
     `‖n₁ - n₂‖² = 2 σ² (1 - ρ cos(ω T₀))` and `‖2 p + n₁ + n₂‖² = 4‖p‖² + 2 σ² (1 + ρ cos(ω T₀))`,
     so the ratio shifts by exact multiplicative factor `(1 - ρ cos(ω T₀))`.
   - `sum_parallelogram_law`, `twoCycle_realized_bap_eq_and_mem_Icc_zero_two`, &
     `twoCycle_realized_bap_attains_two`:
     For arbitrary finite sums in `InnerProductSpace ℝ E`, the realized ratio
     `2 ∑‖a_i - b_i‖² / ∑(‖a_i + b_i‖² + ‖a_i - b_i‖²) = ∑‖a_i - b_i‖² / ∑(‖a_i‖² + ‖b_i‖²)`
     lies in `[0, 2]` and attains `2` on anti-phase inputs (`b_i = -a_i`).
   - `buggyBAP_eq_half_true`, `buggyBAP_le_half`, `buggyBAP_pure_noise`,
     `unbiasedBAP_eq_exact`, `unbiasedBAP_mem_Icc`, `unbiasedBAP_pure_noise`,
     `unbiasedBAP_pure_periodic`:
     Algebraic moment identities showing why the uncorrected two-cycle ratio is bounded above by
     `1/2` (attaining `1/2` on pure noise) whereas the factor-of-2 ratio is ratio-of-expectations
     exact in `[0, 1]` under uncorrelated noise.
   - `linearInterp_transfer_normSq`, `linearInterp_strict_attenuation`,
     `linearInterp_nyquist_midpoint_zero`, `exactPhaseShift_normSq`:
     Legacy linear fractional-delay interpolation `(1 - f) + f e^{-iω}` has squared magnitude
     `1 - 4 f (1 - f) sin²(ω / 2) < 1` on `f ∈ (0, 1), ω ∈ (0, π]` (zero at `f = 1/2, ω = π`),
     whereas exact phase shift `e^{-iωf}` has unit modulus (`‖e^{-iωf}‖² = 1`).
2. **Time-Varying Causal FIR Zero Pre-Echo, Interpolation Power Dip & Glottal Noise Conservation:**
   - `causalFIR_zero_before_onset` & `timeVaryingCausalFIR_zero_before_onset`:
     Both fixed and per-sample time-varying causal `L`-tap FIR convolutions vanish identically for
     all `n < n₀` whenever the input vanishes prior to `n₀`.
   - `nonCausal_preEcho_witness`:
     A two-sided 3-tap filter with `h₋₁ ≠ 0` leaks nonzero amplitude `h₋₁ ≠ 0` at `n₀ - 1` before
     a unit impulse at `n₀`.
   - `unit_norm_interp_normSq`, `inner_lt_one_of_unit_ne`, & `unit_norm_interp_strict_dip`:
     Linearly interpolating two unit-norm impulse responses satisfies
     `‖(1 - α) • h₀ + α • h₁‖² = 1 - 2 α (1 - α) (1 - ⟪h₀, h₁⟫)`, which dips strictly below `1`
     for every `α ∈ (0, 1)` whenever `h₀ ≠ h₁` (`⟪h₀, h₁⟫ < 1`).
   - `glottalNoiseMod_nonneg` & `glottalNoiseMod_mean_square_eq_one`:
     For every `β ∈ ℝ`, `(1 / 2π) ∫₀^{2π} ((1 - β cos φ) / √(1 + β²/2))² dφ = 1`
     (and pointwise nonnegative for `|β| ≤ 1`).
3. **Central-Difference MLPG Operator, Forward-Difference Reference, Takamichi Leak & Scalar GV:**
   - `mlpgModGainForward_*` (`pos`, `zero`, `le_one`, `strictAntiOn`, `high_freq_attenuated`):
     Forward-difference reference model `1 / (1 + 4 λ₁ sin²(ω/2) + 16 λ₂ sin⁴(ω/2))`.
   - `mlpgModGainCentral_pos`, `mlpgModGainCentral_zero`, `mlpgModGainCentral_le_one`,
     `mlpgModGainCentral_denom_eq`, `mlpgModGainCentral_antitone_iff`,
     `mlpgModGainCentral_strictAntiOn`, `mlpgModGainCentral_nyquist_eq_one_of_lam2_zero`:
     For the central-difference + second-difference MLPG operator
     `H_c(ω) = λ₀ / (λ₀ + λ₁ sin² ω + 16 λ₂ sin⁴(ω/2))` (`λ₀ > 0, λ₁, λ₂ ≥ 0`),
     `AntitoneOn H_c [0, π] ↔ λ₁ ≤ 8 λ₂` (strictly decreasing when `λ₁ + λ₂ > 0`), while at
     `λ₂ = 0` the gain rebounds to `H_c(π) = 1` at Nyquist.
   - `mlpgModGainCentralShrunk_zero_deltas`, `mlpgModGainCentralShrunk_unit_deltas`,
     `mlpgModGainCentralShrunk_pos`, `mlpgModGainCentralShrunk_lt_one`:
     Under shrunk delta targets `μ₁ = ρ₁ D₁ μ₀, μ₂ = ρ₂ D₂ μ₀`, the transfer gain is strictly
     `< 1` on `ω ∈ (0, π)` whenever `ρ₁ < 1, ρ₂ < 1, λ₁ + λ₂ > 0` (and at `ω = π` when `λ₂ > 0`).
   - `takamichi_delta_eq` & `takamichi_delta_offset_leak`:
     Any global log-power calibration offset `c` leaks into Takamichi modulation-spectrum gain as
     an additive bias `c * (s - 1)`.
   - `bandEnergy_scalarGVRescale` & `scalarGV_preserves_modulation_ratio`:
     Scalar GV rescaling `x ↦ μ + α (x - μ)` scales every zero-sum band energy by `α²`, leaving
     every high-to-low modulation energy ratio strictly invariant for `α ≠ 0`.
4. **LSF Open-Simplex Convexity vs. Linear-Domain & Log-Domain Lorentzian Peak Crushing:**
   - `lsf_convex_comb_valid`, `lsf_barycenter_gap_eq`, `lsf_barycenter_preserves_bandwidth`:
     Finite convex combinations preserve strict ordering in the open simplex `(0, π)` and average
     pairwise LSF gaps linearly with zero gap widening on constant-gap spectra.
   - `euclidean_shifted_peak_strictly_crushed` & `euclidean_shifted_peak_at_midpoint`:
     Linear-domain shifted Lorentzian average `(L_γ(ω - δ) + L_γ(ω + δ)) / 2 < L_γ(0)` everywhere.
   - `lorentz_shifted_prod_denom_eq`, `logDomain_shifted_peak_strictly_crushed`,
     `logDomain_log_avg_strictly_crushed`, & `logDomain_shifted_peak_bimodal_split`:
     Log-domain (geometric-mean) shifted Lorentzian average `√(L_γ(ω - δ) L_γ(ω + δ)) < L_γ(0)`
     everywhere; when `δ > γ`, the geometric mean splits bimodally with global peaks at
     `±√(δ² - γ²)` of height `1 / (2 γ δ) > 1 / (γ² + δ²) = midpoint`, still strictly `< 1 / γ²`.
5. **Zero-Shot Generalization: Ridge One-Hot Constant Obstruction vs. Articulatory Parallelogram:**
   - `oneHot_inner_eq_zero`, `atomic_onehot_zero_generalization`, `ridgeOneHotObj_hasDerivAt_coord`,
     `ridge_onehot_stationary_unseen_constant`, & `ridge_onehot_minimizer_unseen_constant`:
     Under ridge regression with bias (`lam > 0`) on atomic one-hot features, both first-order
     stationarity and global optimality force `w q = 0` for every unseen phoneme `q`, yielding
     exact constant prediction `w q + b = b` (non-tautological derivation without assuming span).
   - `articulatory_parallelogram_residual_identity`, `articulatory_parallelogram_exact_recovery`,
     `articulatory_parallelogram_error_bound`, `articulatory_parallelogram_exact_and_bounded`,
     `articulatory_parallelogram_transfer_error_bound`, & `voicing_parallelogram_witness`:
     For `f(a) = L(a) + b + r(a)` and `g_hat(a) = L_hat(a) + b_hat + r_hat(a)` on any articulatory
     parallelogram `a_new - a₁ = a₂ - a₃` (such as fricative voicing `/z/ - /s/ = /v/ - /f/`),
     affine parts cancel identically, yielding `≤ 4ε` error when `‖r‖ ≤ ε` and the exact transfer
     decomposition `‖g_hat a_new - f a_new‖ ≤ ∑_{i=1}^3 ‖g_hat a_i - f a_i‖ + ‖alt r_hat‖ + ‖alt r‖`.

HARD BOUNDARY (do not round up):
- Proves exact deterministic algebraic, inner-product, spectral, integral, convex-geometric, and
  variational laws of the idealized signal-processing operators defined below.
- Family 1: `unbiasedBAP_eq_exact` / `twoCycle_uncorrelated_bap_exact` prove exact recovery of the
  *ratio of expectations* under uncorrelated noise (`⟪n₁, n₂⟫ = 0`), NOT unbiasedness of a clipped
  sample ratio or square root. Overlapping Hann windows introduce nonzero correlation `ρ cos(ω T₀)`
  (explicitly modeled in `twoCycle_correlated_powers` / `twoCycle_correlated_bap_ratio`), and
  realized sample ratios lie in `[0, 2]` before clipping. `linearInterp_*` models legacy linear
  fractional delay (distinct from FFT circular phase shift and window-edge wrap error).
- Family 2: `timeVaryingCausalFIR_zero_before_onset` proves strict causality with respect to the
  input waveform `x`, NOT zero parameter look-ahead (interpolating frame parameters across a hop
  uses frame `i₁` parameters up to one hop early, and analysis windows may span `±1.25 T₀`).
  `glottalNoiseMod_mean_square_eq_one` assumes constant `β` and continuous uniform phase `φ`.
- Family 3: `mlpgModGainCentral` and `mlpgModGainForward` analyze infinite-horizon stationary
  constant-weight operators (omitting finite-length boundary rows and per-frame weights); runtime
  GV post-filters may also clip or taper gains near span edges.
- Family 4: `lsf_convex_comb_valid` proves convexity of the open ordering simplex `0 < w₀ < ⋯ < π`
  only; the classical Schur–Cohn / Soong–Juang equivalence between interlaced LSF roots and
  minimum-phase all-pole filter stability is a separate theorem not proved here. Mapping Lorentzian
  peaks to speech formants is an idealized acoustic correspondence.
- Family 5: Whether real human vocal-tract acoustics have small non-additive curvature `‖alt r‖`
  or whether a runtime synthesizer evaluates the four-point parallelogram formula is an empirical /
  implementation property, NOT a Lean-proven claim. Exact voicing parallelograms hold for fricative
  pairs like `(/f/, /v/, /s/, /z/)` that share all other articulatory features, not stops/affricates
  that also differ in aspiration.
- Does NOT claim perceptual MOS scores, intelligibility metrics, or empirical benchmark outcomes.
- `NodeMeta.imports` flags external modelling correspondences honestly on every node whose title or
  acoustic interpretation invokes modelling assumptions beyond pure algebra.
-/
import Mathlib
import Foundation.Meta

namespace Foundation.Rung0.AcousticFailureModesAndGeneralization

open Foundation.Meta Finset

/-! ## 1. Two-Cycle BAP Inner-Product Derivation, Correlated Noise, `[0, 2]` Range & Fractional Delay -/

section TwoCycleBAPAndFractionalDelay

/-- Expected power of the two-cycle sum `x[n] + x[n + T₀]` for periodic signal power `P`
and uncorrelated noise variance `σ²`: `4 P + 2 σ²`. -/
def expectedSumPower (P σ2 : ℝ) : ℝ :=
  4 * P + 2 * σ2

/-- Expected power of the two-cycle difference `x[n] - x[n + T₀]` for uncorrelated noise
variance `σ²`: `2 σ²`. -/
def expectedDifPower (σ2 : ℝ) : ℝ :=
  2 * σ2

/-- Exact ground-truth aperiodic energy fraction `σ² / (P + σ²)`. -/
noncomputable def trueAperiodicFrac (P σ2 : ℝ) : ℝ :=
  σ2 / (P + σ2)

/-- **Two-Cycle BAP Factor-of-2 Bias Obstruction.**
Under `expectedSumPower P σ2 = 4 P + 2 σ2` and `expectedDifPower σ2 = 2 σ2`, the naive ratio
`E[dif²] / (E[sum²] + E[dif²])` equals exactly half the true aperiodic energy fraction
`trueAperiodicFrac P σ2 / 2`. -/
theorem buggyBAP_eq_half_true {P σ2 : ℝ} (_hP : 0 ≤ P) (_hσ : 0 ≤ σ2) (hpos : 0 < P + σ2) :
    expectedDifPower σ2 / (expectedSumPower P σ2 + expectedDifPower σ2) =
      trueAperiodicFrac P σ2 / 2 := by
  unfold expectedDifPower expectedSumPower trueAperiodicFrac
  have hne : P + σ2 ≠ 0 := ne_of_gt hpos
  have hden : 4 * P + 2 * σ2 + 2 * σ2 ≠ 0 := by linarith
  field_simp [hne, hden]
  ring

/-- **Two-Cycle BAP Upper-Cap Obstruction (`≤ 1/2`).**
For any nonnegative periodic power `P ≥ 0` and noise variance `σ2 ≥ 0` with `P + σ2 > 0`,
the naive two-cycle ratio is bounded above by `1 / 2` (attaining `1 / 2` on pure noise, so its
square root caps at `√(1/2) ≈ 0.707`). -/
theorem buggyBAP_le_half {P σ2 : ℝ} (hP : 0 ≤ P) (hσ : 0 ≤ σ2) (hpos : 0 < P + σ2) :
    expectedDifPower σ2 / (expectedSumPower P σ2 + expectedDifPower σ2) ≤ 1 / 2 := by
  rw [buggyBAP_eq_half_true hP hσ hpos]
  unfold trueAperiodicFrac
  have hfrac : σ2 / (P + σ2) ≤ 1 := by
    rw [div_le_one hpos]
    linarith
  linarith

/-- On pure white noise (`P = 0, σ2 > 0`), the naive two-cycle ratio attains `1 / 2`. -/
theorem buggyBAP_pure_noise {σ2 : ℝ} (hσ : 0 < σ2) :
    expectedDifPower σ2 / (expectedSumPower 0 σ2 + expectedDifPower σ2) = 1 / 2 := by
  have h := buggyBAP_eq_half_true (le_refl (0 : ℝ)) (le_of_lt hσ) (by linarith)
  rw [h]
  unfold trueAperiodicFrac
  have hne : σ2 ≠ 0 := ne_of_gt hσ
  field_simp [hne]
  ring

/-- **Ratio-of-Expectations Exact Two-Cycle BAP Recovery (Uncorrelated Noise Model).**
Multiplying the numerator by `2` recovers the exact ground-truth aperiodic energy fraction as a
ratio of expected powers under uncorrelated additive noise:
`(2 * expectedDifPower σ2) / (expectedSumPower P σ2 + expectedDifPower σ2) = trueAperiodicFrac P σ2`. -/
theorem unbiasedBAP_eq_exact {P σ2 : ℝ} (hpos : 0 < P + σ2) :
    (2 * expectedDifPower σ2) / (expectedSumPower P σ2 + expectedDifPower σ2) =
      trueAperiodicFrac P σ2 := by
  unfold expectedDifPower expectedSumPower trueAperiodicFrac
  have hne : P + σ2 ≠ 0 := ne_of_gt hpos
  have hden : 4 * P + 2 * σ2 + 2 * σ2 ≠ 0 := by linarith
  field_simp [hne, hden]
  ring

/-- The ratio-of-expectations two-cycle aperiodic fraction always lies in `[0, 1]`. -/
theorem unbiasedBAP_mem_Icc {P σ2 : ℝ} (hP : 0 ≤ P) (hσ : 0 ≤ σ2) (hpos : 0 < P + σ2) :
    (2 * expectedDifPower σ2) / (expectedSumPower P σ2 + expectedDifPower σ2) ∈
      Set.Icc (0 : ℝ) 1 := by
  rw [unbiasedBAP_eq_exact hpos]
  unfold trueAperiodicFrac
  refine ⟨div_nonneg hσ (le_of_lt hpos), ?_⟩
  rw [div_le_one hpos]
  linarith

/-- On pure uncorrelated noise (`P = 0, σ2 > 0`), the ratio-of-expectations two-cycle BAP equals `1`. -/
theorem unbiasedBAP_pure_noise {σ2 : ℝ} (hσ : 0 < σ2) :
    (2 * expectedDifPower σ2) / (expectedSumPower 0 σ2 + expectedDifPower σ2) = 1 := by
  rw [unbiasedBAP_eq_exact (by linarith)]
  unfold trueAperiodicFrac
  have hne : σ2 ≠ 0 := ne_of_gt hσ
  field_simp [hne]
  ring

/-- On a purely periodic signal (`σ2 = 0, P > 0`), the ratio-of-expectations two-cycle BAP equals `0`. -/
theorem unbiasedBAP_pure_periodic {P : ℝ} (hP : 0 < P) :
    (2 * expectedDifPower 0) / (expectedSumPower P 0 + expectedDifPower 0) = 0 := by
  rw [unbiasedBAP_eq_exact (by linarith)]
  unfold trueAperiodicFrac
  simp

section InnerProductBAP

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Inner-Product (`L²`) Derivation of Two-Cycle Sum and Difference Powers (Uncorrelated Noise).**
In any real inner-product space (instantiating to `L²(Ω)` for zero-mean second-order random
variables), if periodic component `p` and cycle noises `n₁, n₂` are pairwise orthogonal with
`‖n₁‖² = ‖n₂‖² = σ²`, then:
  `‖(2 : ℝ) • p + n₁ + n₂‖² = 4‖p‖² + 2σ²`  and  `‖n₁ - n₂‖² = 2σ²`. -/
theorem twoCycle_uncorrelated_powers
    {p n₁ n₂ : E} {σ2 : ℝ}
    (hp1 : inner ℝ p n₁ = 0) (hp2 : inner ℝ p n₂ = 0) (h12 : inner ℝ n₁ n₂ = 0)
    (hn1 : ‖n₁‖ ^ 2 = σ2) (hn2 : ‖n₂‖ ^ 2 = σ2) :
    ‖(2 : ℝ) • p + n₁ + n₂‖ ^ 2 = 4 * ‖p‖ ^ 2 + 2 * σ2 ∧
    ‖n₁ - n₂‖ ^ 2 = 2 * σ2 := by
  have hdif : ‖n₁ - n₂‖ ^ 2 = 2 * σ2 := by
    rw [norm_sub_sq_real, h12, hn1, hn2]
    ring
  have hsum : ‖(2 : ℝ) • p + n₁ + n₂‖ ^ 2 = 4 * ‖p‖ ^ 2 + 2 * σ2 := by
    have hrearr : (2 : ℝ) • p + n₁ + n₂ = (2 : ℝ) • p + (n₁ + n₂) := by abel
    rw [hrearr, norm_add_sq_real, norm_smul, Real.norm_eq_abs, abs_of_pos two_pos, mul_pow,
        inner_smul_left, inner_add_right, hp1, hp2, norm_add_sq_real, h12, hn1, hn2]
    simp
    ring
  exact ⟨hsum, hdif⟩

/-- **Non-Vacuous Inner-Product Recovery of the Aperiodic Energy Fraction.**
Directly from pairwise orthogonality of `p, n₁, n₂` in `InnerProductSpace ℝ E`, the factor-of-2
ratio on `x₁ = p + n₁, x₂ = p + n₂` equals `σ² / (‖p‖² + σ²)`. -/
theorem twoCycle_uncorrelated_bap_exact
    {p n₁ n₂ : E} {σ2 : ℝ}
    (hp1 : inner ℝ p n₁ = 0) (hp2 : inner ℝ p n₂ = 0) (h12 : inner ℝ n₁ n₂ = 0)
    (hn1 : ‖n₁‖ ^ 2 = σ2) (hn2 : ‖n₂‖ ^ 2 = σ2)
    (hpos : 0 < ‖p‖ ^ 2 + σ2) :
    (2 * ‖(p + n₁) - (p + n₂)‖ ^ 2) /
      (‖(p + n₁) + (p + n₂)‖ ^ 2 + ‖(p + n₁) - (p + n₂)‖ ^ 2) =
      σ2 / (‖p‖ ^ 2 + σ2) := by
  have hadd : (p + n₁) + (p + n₂) = (2 : ℝ) • p + n₁ + n₂ := by
    rw [two_smul]; abel
  have hsub : (p + n₁) - (p + n₂) = n₁ - n₂ := by abel
  obtain ⟨hS, hD⟩ := twoCycle_uncorrelated_powers hp1 hp2 h12 hn1 hn2
  rw [hadd, hsub, hS, hD]
  exact unbiasedBAP_eq_exact hpos

/-- **Inner-Product (`L²`) Derivation of Two-Cycle Powers Under Correlated Overlapping-Window Noise.**
When overlapping Hann windows induce noise cross-correlation `⟪n₁, n₂⟫ = ρ σ² cos(ω T₀)` while
periodic signal and noise remain orthogonal (`⟪p, n₁⟫ = ⟪p, n₂⟫ = 0`),
  `‖n₁ - n₂‖² = 2 σ² (1 - ρ cos(ω T₀))` and
  `‖(2 : ℝ) • p + n₁ + n₂‖² = 4‖p‖² + 2 σ² (1 + ρ cos(ω T₀))`. -/
theorem twoCycle_correlated_powers
    {p n₁ n₂ : E} {σ2 ρ ω T0 : ℝ}
    (hp1 : inner ℝ p n₁ = 0) (hp2 : inner ℝ p n₂ = 0)
    (h12 : inner ℝ n₁ n₂ = ρ * σ2 * Real.cos (ω * T0))
    (hn1 : ‖n₁‖ ^ 2 = σ2) (hn2 : ‖n₂‖ ^ 2 = σ2) :
    ‖n₁ - n₂‖ ^ 2 = 2 * σ2 * (1 - ρ * Real.cos (ω * T0)) ∧
    ‖(2 : ℝ) • p + n₁ + n₂‖ ^ 2 = 4 * ‖p‖ ^ 2 + 2 * σ2 * (1 + ρ * Real.cos (ω * T0)) := by
  have hdif : ‖n₁ - n₂‖ ^ 2 = 2 * σ2 * (1 - ρ * Real.cos (ω * T0)) := by
    rw [norm_sub_sq_real, h12, hn1, hn2]
    ring
  have hsum : ‖(2 : ℝ) • p + n₁ + n₂‖ ^ 2 =
      4 * ‖p‖ ^ 2 + 2 * σ2 * (1 + ρ * Real.cos (ω * T0)) := by
    have hrearr : (2 : ℝ) • p + n₁ + n₂ = (2 : ℝ) • p + (n₁ + n₂) := by abel
    rw [hrearr, norm_add_sq_real, norm_smul, Real.norm_eq_abs, abs_of_pos two_pos, mul_pow,
        inner_smul_left, inner_add_right, hp1, hp2, norm_add_sq_real, h12, hn1, hn2]
    simp
    ring
  exact ⟨hdif, hsum⟩

/-- **Exact Correlated-Noise Bias Factor of the Two-Cycle BAP Ratio.**
In the denominator `S + D`, the `±2 ρ σ² cos(ω T₀)` correlation terms cancel identically, so the
per-bin correlated-noise ratio shifts by the exact multiplicative factor `(1 - ρ cos(ω T₀))`. -/
theorem twoCycle_correlated_bap_ratio
    {p n₁ n₂ : E} {σ2 ρ ω T0 : ℝ}
    (hp1 : inner ℝ p n₁ = 0) (hp2 : inner ℝ p n₂ = 0)
    (h12 : inner ℝ n₁ n₂ = ρ * σ2 * Real.cos (ω * T0))
    (hn1 : ‖n₁‖ ^ 2 = σ2) (hn2 : ‖n₂‖ ^ 2 = σ2)
    (hpos : 0 < ‖p‖ ^ 2 + σ2) :
    (2 * ‖(p + n₁) - (p + n₂)‖ ^ 2) /
      (‖(p + n₁) + (p + n₂)‖ ^ 2 + ‖(p + n₁) - (p + n₂)‖ ^ 2) =
      (σ2 / (‖p‖ ^ 2 + σ2)) * (1 - ρ * Real.cos (ω * T0)) := by
  have hadd : (p + n₁) + (p + n₂) = (2 : ℝ) • p + n₁ + n₂ := by
    rw [two_smul]; abel
  have hsub : (p + n₁) - (p + n₂) = n₁ - n₂ := by abel
  obtain ⟨hD, hS⟩ := twoCycle_correlated_powers hp1 hp2 h12 hn1 hn2
  rw [hadd, hsub, hS, hD]
  have hden : 4 * ‖p‖ ^ 2 + 2 * σ2 * (1 + ρ * Real.cos (ω * T0)) +
      2 * σ2 * (1 - ρ * Real.cos (ω * T0)) = 4 * (‖p‖ ^ 2 + σ2) := by ring
  rw [hden]
  have hne : ‖p‖ ^ 2 + σ2 ≠ 0 := ne_of_gt hpos
  field_simp [hne]
  ring

/-- **Summed Parallelogram Identity in `InnerProductSpace ℝ E`.** -/
theorem sum_parallelogram_law {ι : Type*} (S : Finset ι) (a b : ι → E) :
    (∑ i ∈ S, ‖a i + b i‖ ^ 2) + (∑ i ∈ S, ‖a i - b i‖ ^ 2) =
      2 * ∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2) := by
  rw [← Finset.sum_add_distrib, Finset.mul_sum]
  refine Finset.sum_congr rfl fun i _ => ?_
  rw [norm_add_sq_real, norm_sub_sq_real]
  ring

/-- **Deterministic Parallelogram-Law Range Bound `[0, 2]` of the Realized Two-Cycle Estimator.**
For ANY finite family of pairs `(a_i, b_i)` with positive total energy `∑ (‖a_i‖² + ‖b_i‖²) > 0`,
the unclipped realized ratio `2 ∑‖a_i - b_i‖² / (∑‖a_i + b_i‖² + ∑‖a_i - b_i‖²)` equals
`∑‖a_i - b_i‖² / ∑(‖a_i‖² + ‖b_i‖²)` and lies in `[0, 2]` (explaining why sample realizations
can exceed `1` and require clipping). -/
theorem twoCycle_realized_bap_eq_and_mem_Icc_zero_two {ι : Type*} (S : Finset ι) (a b : ι → E)
    (hpos : 0 < ∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2)) :
    ((2 * ∑ i ∈ S, ‖a i - b i‖ ^ 2) /
      ((∑ i ∈ S, ‖a i + b i‖ ^ 2) + (∑ i ∈ S, ‖a i - b i‖ ^ 2)) =
      (∑ i ∈ S, ‖a i - b i‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2))) ∧
    ((∑ i ∈ S, ‖a i - b i‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2)) ∈ Set.Icc (0 : ℝ) 2) := by
  have hpara := sum_parallelogram_law S a b
  have heq : (2 * ∑ i ∈ S, ‖a i - b i‖ ^ 2) /
      ((∑ i ∈ S, ‖a i + b i‖ ^ 2) + (∑ i ∈ S, ‖a i - b i‖ ^ 2)) =
      (∑ i ∈ S, ‖a i - b i‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2)) := by
    rw [hpara, mul_div_mul_left _ _ (by norm_num : (2 : ℝ) ≠ 0)]
  have hnn : 0 ≤ (∑ i ∈ S, ‖a i - b i‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2)) :=
    div_nonneg (Finset.sum_nonneg fun i _ => sq_nonneg _) (le_of_lt hpos)
  have hle2 : (∑ i ∈ S, ‖a i - b i‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖b i‖ ^ 2)) ≤ 2 := by
    rw [div_le_iff₀ hpos]
    have hsum_nn : 0 ≤ ∑ i ∈ S, ‖a i + b i‖ ^ 2 := Finset.sum_nonneg fun i _ => sq_nonneg _
    linarith
  exact ⟨heq, ⟨hnn, hle2⟩⟩

/-- **Exact Attainment of Upper Endpoint `2` on Anti-Phase Inputs (`b_i = -a_i`).** -/
theorem twoCycle_realized_bap_attains_two {ι : Type*} (S : Finset ι) (a : ι → E)
    (hpos : 0 < ∑ i ∈ S, ‖a i‖ ^ 2) :
    (∑ i ∈ S, ‖a i - (-a i)‖ ^ 2) / (∑ i ∈ S, (‖a i‖ ^ 2 + ‖-a i‖ ^ 2)) = 2 := by
  have hnum : ∑ i ∈ S, ‖a i - (-a i)‖ ^ 2 = 4 * ∑ i ∈ S, ‖a i‖ ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    have h1 : a i - (-a i) = (2 : ℝ) • a i := by rw [sub_neg_eq_add, two_smul]
    rw [h1, norm_smul, Real.norm_eq_abs, abs_of_pos two_pos, mul_pow]
    ring
  have hden : ∑ i ∈ S, (‖a i‖ ^ 2 + ‖-a i‖ ^ 2) = 2 * ∑ i ∈ S, ‖a i‖ ^ 2 := by
    rw [Finset.mul_sum]
    refine Finset.sum_congr rfl fun i _ => ?_
    rw [norm_neg]
    ring
  rw [hnum, hden]
  have hne : ∑ i ∈ S, ‖a i‖ ^ 2 ≠ 0 := ne_of_gt hpos
  field_simp [hne]
  ring

/-- **Three-Pair Aggregate Linearity Under Uncorrelated Equal-Moment Cycle Pairs.**
Summing sum and difference powers across 3 cycle pairs (`(S₀, S₊)`, `(S₋, S₀)`, `(S₋, S₊)`)
preserves the exact ratio-of-expectations identity when each pair satisfies the uncorrelated
second-moment powers `(4 P + 2 σ², 2 σ²)`. -/
theorem threePair_uncorrelated_bap_exact {P σ2 S₁ S₂ S₃ D₁ D₂ D₃ : ℝ}
    (_hpos : 0 < P + σ2)
    (hS₁ : S₁ = expectedSumPower P σ2) (hS₂ : S₂ = expectedSumPower P σ2)
    (hS₃ : S₃ = expectedSumPower P σ2)
    (hD₁ : D₁ = expectedDifPower σ2) (hD₂ : D₂ = expectedDifPower σ2)
    (hD₃ : D₃ = expectedDifPower σ2) :
    (2 * (D₁ + D₂ + D₃)) / ((S₁ + S₂ + S₃) + (D₁ + D₂ + D₃)) = trueAperiodicFrac P σ2 := by
  rw [hS₁, hS₂, hS₃, hD₁, hD₂, hD₃]
  unfold expectedSumPower expectedDifPower trueAperiodicFrac
  have hlhs :
      (2 * (2 * σ2 + 2 * σ2 + 2 * σ2)) /
        ((4 * P + 2 * σ2 + (4 * P + 2 * σ2) + (4 * P + 2 * σ2)) +
          (2 * σ2 + 2 * σ2 + 2 * σ2)) =
      (12 * σ2) / (12 * (P + σ2)) := by
    have hnum : 2 * (2 * σ2 + 2 * σ2 + 2 * σ2) = 12 * σ2 := by ring
    have hden : (4 * P + 2 * σ2 + (4 * P + 2 * σ2) + (4 * P + 2 * σ2)) +
        (2 * σ2 + 2 * σ2 + 2 * σ2) = 12 * (P + σ2) := by ring
    rw [hnum, hden]
  rw [hlhs, mul_div_mul_left _ _ (by norm_num : (12 : ℝ) ≠ 0)]

end InnerProductBAP

/-- **Exact Squared Transfer Magnitude of Legacy Linear Fractional-Delay Interpolation.**
For any fractional delay `f ∈ ℝ` and normalized radian frequency `ω ∈ ℝ`:
  `‖(1 - f) + f e^{-iω}‖² = 1 - 4 f (1 - f) sin²(ω / 2)`.
(Note: describes linear sample interpolation; modern vocoders using FFT circular phase shifts
avoid this low-pass roll-off while introducing distinct circular-window boundary error.) -/
theorem linearInterp_transfer_normSq (f ω : ℝ) :
    ‖((1 - f : ℝ) : ℂ) + (f : ℂ) * Complex.exp (-(ω : ℂ) * Complex.I)‖ ^ 2 =
      1 - 4 * f * (1 - f) * (Real.sin (ω / 2)) ^ 2 := by
  rw [← Complex.normSq_eq_norm_sq, Complex.normSq_apply]
  have hexp : Complex.exp (-(ω : ℂ) * Complex.I) =
      (Real.cos ω : ℂ) - (Real.sin ω : ℂ) * Complex.I := by
    have harg : -(ω : ℂ) * Complex.I = ((-ω : ℝ) : ℂ) * Complex.I := by push_cast; ring
    rw [harg, Complex.exp_mul_I, ← Complex.ofReal_cos, ← Complex.ofReal_sin,
        Real.cos_neg, Real.sin_neg]
    push_cast
    ring
  have hre : (((1 - f : ℝ) : ℂ) + (f : ℂ) * Complex.exp (-(ω : ℂ) * Complex.I)).re =
      (1 - f) + f * Real.cos ω := by
    rw [hexp]
    simp only [Complex.add_re, Complex.sub_re, Complex.mul_re, Complex.ofReal_re,
      Complex.ofReal_im, Complex.I_re, Complex.I_im]
    ring
  have him : (((1 - f : ℝ) : ℂ) + (f : ℂ) * Complex.exp (-(ω : ℂ) * Complex.I)).im =
      -(f * Real.sin ω) := by
    rw [hexp]
    simp only [Complex.add_im, Complex.sub_im, Complex.mul_im, Complex.ofReal_re,
      Complex.ofReal_im, Complex.I_re, Complex.I_im]
    ring
  rw [hre, him]
  have htrig : Real.cos ω ^ 2 + Real.sin ω ^ 2 = 1 := Real.cos_sq_add_sin_sq ω
  have hhalf : Real.cos ω = 1 - 2 * Real.sin (ω / 2) ^ 2 := by
    have h1 : Real.cos (2 * (ω / 2)) = 2 * Real.cos (ω / 2) ^ 2 - 1 := Real.cos_two_mul (ω / 2)
    have h2 : Real.cos (ω / 2) ^ 2 + Real.sin (ω / 2) ^ 2 = 1 := Real.cos_sq_add_sin_sq (ω / 2)
    have h3 : 2 * (ω / 2) = ω := by ring
    rw [h3] at h1
    linarith
  calc (1 - f + f * Real.cos ω) * (1 - f + f * Real.cos ω) +
        -(f * Real.sin ω) * -(f * Real.sin ω)
      = (1 - f) ^ 2 + 2 * f * (1 - f) * Real.cos ω +
          f ^ 2 * (Real.cos ω ^ 2 + Real.sin ω ^ 2) := by ring
    _ = (1 - f) ^ 2 + 2 * f * (1 - f) * (1 - 2 * Real.sin (ω / 2) ^ 2) + f ^ 2 * 1 := by
          rw [htrig, hhalf]
    _ = 1 - 4 * f * (1 - f) * (Real.sin (ω / 2)) ^ 2 := by ring

/-- **Strict High-Frequency Attenuation Bias of Legacy Linear Fractional-Delay Interpolation.**
For any interior fractional delay `f ∈ (0, 1)` and nonzero frequency `ω ∈ (0, π]`,
linear interpolation strictly attenuates harmonic magnitude (`‖H_lin(ω)‖² < 1`). -/
theorem linearInterp_strict_attenuation {f ω : ℝ}
    (hf0 : 0 < f) (hf1 : f < 1) (hω0 : 0 < ω) (hωpi : ω ≤ Real.pi) :
    ‖((1 - f : ℝ) : ℂ) + (f : ℂ) * Complex.exp (-(ω : ℂ) * Complex.I)‖ ^ 2 < 1 := by
  rw [linearInterp_transfer_normSq]
  have hsin_pos : 0 < Real.sin (ω / 2) :=
    Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
  have hterm : 0 < 4 * f * (1 - f) * (Real.sin (ω / 2)) ^ 2 :=
    mul_pos (mul_pos (mul_pos (by norm_num) hf0) (by linarith)) (sq_pos_of_pos hsin_pos)
  linarith

/-- At half-sample delay `f = 1/2` and Nyquist `ω = π`, linear interpolation completely nulls
the harmonic (`‖H_lin(π)‖² = 0`). -/
theorem linearInterp_nyquist_midpoint_zero :
    ‖((1 - (1 / 2 : ℝ) : ℝ) : ℂ) +
      ((1 / 2 : ℝ) : ℂ) * Complex.exp (-(Real.pi : ℂ) * Complex.I)‖ ^ 2 = 0 := by
  rw [linearInterp_transfer_normSq, Real.sin_pi_div_two]
  norm_num

/-- **All-Pass Unit Gain of Exact Fractional Phase Shift.**
For every `f, ω : ℝ`, the exact phase-shift operator `e^{-iωf}` has exact squared magnitude `1`. -/
theorem exactPhaseShift_normSq (f ω : ℝ) :
    ‖Complex.exp (-((ω * f : ℝ) : ℂ) * Complex.I)‖ ^ 2 = 1 := by
  have harg : -((ω * f : ℝ) : ℂ) * Complex.I = ((-(ω * f) : ℝ) : ℂ) * Complex.I := by
    push_cast; ring
  rw [harg, Complex.norm_exp_ofReal_mul_I]
  norm_num

end TwoCycleBAPAndFractionalDelay

/-! ## 2. Time-Varying Causal FIR, Interpolation Power Dip & Glottal Noise Energy Conservation -/

section CausalFIRAndGlottalNoise

/-- Time-invariant causal `L`-tap FIR filter: `y[n] = ∑_{m=0}^{L-1} h_m x[n - m]`. -/
def causalFIR {L : ℕ} (h : Fin L → ℝ) (x : ℤ → ℝ) (n : ℤ) : ℝ :=
  ∑ m : Fin L, h m * x (n - (m.val : ℤ))

/-- Time-varying causal `L`-tap FIR filter: `y[n] = ∑_{m=0}^{L-1} h_n(m) x[n - m]`.
Models per-sample interpolated impulse responses in streaming synthesis kernels.
(Note: causality holds with respect to the input waveform `x`; if `h_n` itself interpolates
between frame `i₀` and frame `i₁`, parameter look-ahead of up to one hop can still occur.) -/
def timeVaryingCausalFIR {L : ℕ} (h : ℤ → Fin L → ℝ) (x : ℤ → ℝ) (n : ℤ) : ℝ :=
  ∑ m : Fin L, h n m * x (n - (m.val : ℤ))

/-- **Strict Zero Pre-Echo of Time-Varying Causal FIR Filtering (Input-Causality).**
Whenever the input `x` vanishes prior to onset `n₀` (`∀ k < n₀, x k = 0`), the time-varying
causal FIR output vanishes identically for every sample `n < n₀` (regardless of how `h n` varies). -/
theorem timeVaryingCausalFIR_zero_before_onset {L : ℕ} (h : ℤ → Fin L → ℝ) (x : ℤ → ℝ) (n₀ : ℤ)
    (hx : ∀ k : ℤ, k < n₀ → x k = 0) :
    ∀ n : ℤ, n < n₀ → timeVaryingCausalFIR h x n = 0 := by
  intro n hn
  unfold timeVaryingCausalFIR
  refine Finset.sum_eq_zero fun m _ => ?_
  have hlt : n - (m.val : ℤ) < n₀ := by omega
  rw [hx (n - (m.val : ℤ)) hlt, mul_zero]

/-- **Strict Zero Pre-Echo of Time-Invariant Causal FIR Filtering.**
Specialization of `timeVaryingCausalFIR_zero_before_onset` to a constant tap vector `h`. -/
theorem causalFIR_zero_before_onset {L : ℕ} (h : Fin L → ℝ) (x : ℤ → ℝ) (n₀ : ℤ)
    (hx : ∀ k : ℤ, k < n₀ → x k = 0) :
    ∀ n : ℤ, n < n₀ → causalFIR h x n = 0 :=
  timeVaryingCausalFIR_zero_before_onset (fun _ => h) x n₀ hx

/-- Two-sided 3-tap non-causal filter `h₋₁ x[n + 1] + h₀ x[n] + h₁ x[n - 1]`. -/
def threeTapNonCausal (h_neg1 h_0 h_1 : ℝ) (x : ℤ → ℝ) (n : ℤ) : ℝ :=
  h_neg1 * x (n + 1) + h_0 * x n + h_1 * x (n - 1)

/-- **Non-Causal Pre-Echo Obstruction Witness.**
On a unit impulse at `n₀` (strictly zero before `n₀`), any two-sided 3-tap filter with nonzero
anti-causal tap `h₋₁ ≠ 0` leaks nonzero amplitude `h₋₁ ≠ 0` at sample `n₀ - 1` strictly before
the impulse arrives. -/
theorem nonCausal_preEcho_witness (h_neg1 h_0 h_1 : ℝ) (n₀ : ℤ) (hh : h_neg1 ≠ 0) :
    let x : ℤ → ℝ := fun k => if k = n₀ then 1 else 0
    (∀ k : ℤ, k < n₀ → x k = 0) ∧
    threeTapNonCausal h_neg1 h_0 h_1 x (n₀ - 1) = h_neg1 ∧
    threeTapNonCausal h_neg1 h_0 h_1 x (n₀ - 1) ≠ 0 := by
  intro x
  have hzero : ∀ k : ℤ, k < n₀ → x k = 0 := by
    intro k hk
    have hne : k ≠ n₀ := ne_of_lt hk
    simp [x, hne]
  have hout : threeTapNonCausal h_neg1 h_0 h_1 x (n₀ - 1) = h_neg1 := by
    unfold threeTapNonCausal
    have h1 : n₀ - 1 + 1 = n₀ := by omega
    have h2 : n₀ - 1 ≠ n₀ := by omega
    have h3 : n₀ - 1 - 1 ≠ n₀ := by omega
    simp [x, h1, h2, h3]
  exact ⟨hzero, hout, by rw [hout]; exact hh⟩

section UnitNormInterpDip

variable {E : Type*} [NormedAddCommGroup E] [InnerProductSpace ℝ E]

/-- **Exact Unit-Norm Impulse-Response Interpolation Power-Dip Identity.**
Linearly interpolating two unit-norm impulse responses `h₀, h₁` (`‖h₀‖ = ‖h₁‖ = 1`) yields exact
squared norm (white-noise output power gain):
  `‖(1 - α) • h₀ + α • h₁‖² = 1 - 2 α (1 - α) (1 - ⟪h₀, h₁⟫)`. -/
theorem unit_norm_interp_normSq {h₀ h₁ : E} (hh₀ : ‖h₀‖ = 1) (hh₁ : ‖h₁‖ = 1) (α : ℝ) :
    ‖(1 - α) • h₀ + α • h₁‖ ^ 2 = 1 - 2 * α * (1 - α) * (1 - inner ℝ h₀ h₁) := by
  rw [norm_add_sq_real, norm_smul, norm_smul, Real.norm_eq_abs, Real.norm_eq_abs,
      mul_pow, mul_pow, sq_abs, sq_abs, hh₀, hh₁, inner_smul_left, inner_smul_right]
  simp
  ring

/-- Any two distinct unit-norm vectors satisfy `⟪h₀, h₁⟫ < 1`. -/
theorem inner_lt_one_of_unit_ne {h₀ h₁ : E}
    (hh₀ : ‖h₀‖ = 1) (hh₁ : ‖h₁‖ = 1) (hne : h₀ ≠ h₁) :
    inner ℝ h₀ h₁ < 1 := by
  have hpos : 0 < ‖h₀ - h₁‖ ^ 2 := sq_pos_of_pos (norm_sub_pos_iff.mpr hne)
  rw [norm_sub_sq_real, hh₀, hh₁] at hpos
  linarith

/-- **Strict Mid-Hop Power Dip Under Linear Interpolation of Unit-Norm Impulse Responses.**
Whenever `‖h₀‖ = ‖h₁‖ = 1`, `⟪h₀, h₁⟫ < 1` (in particular for any `h₀ ≠ h₁`), and `α ∈ (0, 1)`,
the linearly interpolated filter has strictly sub-unit squared norm `‖(1 - α) • h₀ + α • h₁‖² < 1`,
so unrenormalized linear FIR interpolation dips noise power mid-hop whenever spectral shape changes. -/
theorem unit_norm_interp_strict_dip {h₀ h₁ : E}
    (hh₀ : ‖h₀‖ = 1) (hh₁ : ‖h₁‖ = 1) (hinner : inner ℝ h₀ h₁ < 1)
    {α : ℝ} (hα0 : 0 < α) (hα1 : α < 1) :
    ‖(1 - α) • h₀ + α • h₁‖ ^ 2 < 1 := by
  rw [unit_norm_interp_normSq hh₀ hh₁ α]
  have hdip : 0 < 2 * α * (1 - α) * (1 - inner ℝ h₀ h₁) :=
    mul_pos (mul_pos (mul_pos two_pos hα0) (by linarith)) (by linarith)
  linarith

end UnitNormInterpDip

/-- Pitch-synchronous glottal noise modulation envelope with modulation depth `β`:
`g(φ) = (1 - β cos φ) / √(1 + β² / 2)`. -/
noncomputable def glottalNoiseMod (β φ : ℝ) : ℝ :=
  (1 - β * Real.cos φ) / Real.sqrt (1 + β ^ 2 / 2)

/-- For modulation depth `|β| ≤ 1`, the glottal noise envelope is pointwise nonnegative. -/
theorem glottalNoiseMod_nonneg {β : ℝ} (hβ : |β| ≤ 1) (φ : ℝ) :
    0 ≤ glottalNoiseMod β φ := by
  unfold glottalNoiseMod
  have hnum : 0 ≤ 1 - β * Real.cos φ := by
    have h1 : |β * Real.cos φ| ≤ 1 := by
      rw [abs_mul]
      calc |β| * |Real.cos φ| ≤ 1 * 1 :=
            mul_le_mul hβ (Real.abs_cos_le_one φ) (abs_nonneg _) zero_le_one
        _ = 1 := one_mul 1
    linarith [(abs_le.mp h1).2]
  exact div_nonneg hnum (Real.sqrt_nonneg _)

/-- **Exact Pitch-Synchronous Glottal Noise Energy Conservation.**
For EVERY modulation depth `β ∈ ℝ`, the normalized glottal noise modulator `glottalNoiseMod β`
has exact unit mean-square energy over one glottal cycle `[0, 2π]`:
  `(∫ φ in 0..(2π), (glottalNoiseMod β φ)²) / (2π) = 1`. -/
theorem glottalNoiseMod_mean_square_eq_one (β : ℝ) :
    (∫ φ in (0 : ℝ)..(2 * Real.pi), (glottalNoiseMod β φ) ^ 2) / (2 * Real.pi) = 1 := by
  have hden_pos : 0 < 1 + β ^ 2 / 2 := by nlinarith [sq_nonneg β]
  have hden_ne : 1 + β ^ 2 / 2 ≠ 0 := ne_of_gt hden_pos
  have hpi_ne : 2 * Real.pi ≠ 0 := ne_of_gt (mul_pos two_pos Real.pi_pos)
  have hsq : ∀ φ : ℝ,
      (glottalNoiseMod β φ) ^ 2 = (1 - β * Real.cos φ) ^ 2 / (1 + β ^ 2 / 2) := by
    intro φ
    unfold glottalNoiseMod
    rw [div_pow, Real.sq_sqrt (le_of_lt hden_pos)]
  simp_rw [hsq, intervalIntegral.integral_div]
  let F : ℝ → ℝ := fun φ =>
    (1 + β ^ 2 / 2) * φ - 2 * β * Real.sin φ + (β ^ 2 / 4) * Real.sin (2 * φ)
  have hderiv : ∀ φ ∈ Set.uIcc (0 : ℝ) (2 * Real.pi),
      HasDerivAt F ((1 - β * Real.cos φ) ^ 2) φ := by
    intro φ _
    have h1 : HasDerivAt (fun x => (1 + β ^ 2 / 2) * x) (1 + β ^ 2 / 2) φ := by
      simpa using (hasDerivAt_id φ).const_mul (1 + β ^ 2 / 2)
    have h2 : HasDerivAt (fun x => 2 * β * Real.sin x) (2 * β * Real.cos φ) φ :=
      (Real.hasDerivAt_sin φ).const_mul (2 * β)
    have h3 : HasDerivAt (fun x => (β ^ 2 / 4) * Real.sin (2 * x))
        ((β ^ 2 / 4) * (Real.cos (2 * φ) * 2)) φ := by
      have h2x : HasDerivAt (fun x => (2 : ℝ) * x) 2 φ := by
        simpa using (hasDerivAt_id φ).const_mul (2 : ℝ)
      exact ((Real.hasDerivAt_sin (2 * φ)).comp φ h2x).const_mul (β ^ 2 / 4)
    have hsum := (h1.sub h2).add h3
    have hval : (1 + β ^ 2 / 2) - 2 * β * Real.cos φ + (β ^ 2 / 4) * (Real.cos (2 * φ) * 2) =
        (1 - β * Real.cos φ) ^ 2 := by
      rw [Real.cos_two_mul φ]
      ring
    rwa [hval] at hsum
  have hint_cont : IntervalIntegrable (fun φ => (1 - β * Real.cos φ) ^ 2)
      MeasureTheory.volume 0 (2 * Real.pi) :=
    ((continuous_const.sub (continuous_const.mul Real.continuous_cos)).pow 2).intervalIntegrable _ _
  have hint_eq : ∫ φ in (0 : ℝ)..(2 * Real.pi), (1 - β * Real.cos φ) ^ 2 =
      F (2 * Real.pi) - F 0 :=
    intervalIntegral.integral_eq_sub_of_hasDerivAt hderiv hint_cont
  rw [hint_eq]
  have hF0 : F 0 = 0 := by simp [F]
  have hsin4 : Real.sin (2 * (2 * Real.pi)) = 0 := by
    have h4 : 2 * (2 * Real.pi) = 2 * Real.pi + 2 * Real.pi := by ring
    rw [h4, Real.sin_add_two_pi, Real.sin_two_pi]
  have hF2pi : F (2 * Real.pi) = (1 + β ^ 2 / 2) * (2 * Real.pi) := by
    dsimp only [F]
    rw [Real.sin_two_pi, hsin4]
    ring
  rw [hF2pi, hF0, sub_zero, mul_div_cancel_left₀ _ hden_ne, div_self hpi_ne]

end CausalFIRAndGlottalNoise

/-! ## 3. Central-Difference & Forward-Difference MLPG Modulation Spectrum, Takamichi Leak & Scalar GV -/

section MLPGModulationAndScalarGV

/-- **Forward-Difference Reference Model** of second-order MLPG modulation-spectrum transfer gain
(using forward difference `D₁ = [−1, 1]` with `|D₁(ω)|² = 4 sin²(ω/2)` and `D₂ = [1, −2, 1]`
with `|D₂(ω)|² = 16 sin⁴(ω/2)`). Note: production `solve_euler_lagrange_mlpg` uses the central
difference `0.5(x_{t+1} - x_{t-1})`, formalized separately in `mlpgModGainCentral`. -/
noncomputable def mlpgModGainForward (lam1 lam2 ω : ℝ) : ℝ :=
  1 / (1 + 4 * lam1 * (Real.sin (ω / 2)) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4)

/-- The forward-difference MLPG modulation gain is strictly positive for `lam1, lam2 ≥ 0`. -/
theorem mlpgModGainForward_pos {lam1 lam2 : ℝ} (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (ω : ℝ) :
    0 < mlpgModGainForward lam1 lam2 ω := by
  unfold mlpgModGainForward
  have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 2 := sq_nonneg _
  have hs4 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
  have hden : 0 < 1 + 4 * lam1 * (Real.sin (ω / 2)) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    nlinarith
  exact div_pos one_pos hden

/-- At DC (`ω = 0`), the forward-difference MLPG modulation gain equals `1`. -/
theorem mlpgModGainForward_zero (lam1 lam2 : ℝ) :
    mlpgModGainForward lam1 lam2 0 = 1 := by
  unfold mlpgModGainForward
  simp

/-- The forward-difference MLPG modulation gain never exceeds `1` for `lam1, lam2 ≥ 0`. -/
theorem mlpgModGainForward_le_one {lam1 lam2 : ℝ} (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (ω : ℝ) :
    mlpgModGainForward lam1 lam2 ω ≤ 1 := by
  unfold mlpgModGainForward
  have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 2 := sq_nonneg _
  have hs4 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
  have hden : 1 ≤ 1 + 4 * lam1 * (Real.sin (ω / 2)) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    nlinarith
  exact (div_le_one (by linarith)).mpr hden

/-- Strict monotonicity of the forward-difference reference MLPG gain on `[0, π]`. -/
theorem mlpgModGainForward_strictAntiOn {lam1 lam2 : ℝ}
    (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (hpos : 0 < lam1 + lam2) :
    StrictAntiOn (mlpgModGainForward lam1 lam2) (Set.Icc 0 Real.pi) := by
  intro ω₁ hω₁ ω₂ hω₂ hlt
  have hmem₁ : ω₁ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
    ⟨by linarith [hω₁.1, Real.pi_pos], by linarith [hω₁.2]⟩
  have hmem₂ : ω₂ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
    ⟨by linarith [hω₂.1, Real.pi_pos], by linarith [hω₂.2]⟩
  have hsin_lt : Real.sin (ω₁ / 2) < Real.sin (ω₂ / 2) :=
    Real.strictMonoOn_sin hmem₁ hmem₂ (by linarith)
  have hsin₁_nn : 0 ≤ Real.sin (ω₁ / 2) :=
    Real.sin_nonneg_of_nonneg_of_le_pi (by linarith [hω₁.1]) (by linarith [hω₁.2, Real.pi_pos])
  set s₁ := Real.sin (ω₁ / 2)
  set s₂ := Real.sin (ω₂ / 2)
  have hsq_lt : s₁ ^ 2 < s₂ ^ 2 := by nlinarith
  have hfour_lt : s₁ ^ 4 < s₂ ^ 4 := by
    have h1eq : s₁ ^ 4 = (s₁ ^ 2) ^ 2 := by ring
    have h2eq : s₂ ^ 4 = (s₂ ^ 2) ^ 2 := by ring
    rw [h1eq, h2eq]
    nlinarith [sq_nonneg s₁]
  have hden₁_pos : 0 < 1 + 4 * lam1 * s₁ ^ 2 + 16 * lam2 * s₁ ^ 4 := by
    nlinarith [sq_nonneg s₁, sq_nonneg (s₁ ^ 2)]
  have hden_lt :
      1 + 4 * lam1 * s₁ ^ 2 + 16 * lam2 * s₁ ^ 4 <
      1 + 4 * lam1 * s₂ ^ 2 + 16 * lam2 * s₂ ^ 4 := by
    have hdiff1 : 0 ≤ 4 * lam1 * (s₂ ^ 2 - s₁ ^ 2) := by nlinarith
    have hdiff2 : 0 ≤ 16 * lam2 * (s₂ ^ 4 - s₁ ^ 4) := by nlinarith
    rcases lt_or_eq_of_le h1 with h1pos | rfl
    · have : 0 < 4 * lam1 * (s₂ ^ 2 - s₁ ^ 2) := by nlinarith
      linarith
    · have h2pos : 0 < lam2 := by linarith
      have : 0 < 16 * lam2 * (s₂ ^ 4 - s₁ ^ 4) := by nlinarith
      linarith
  unfold mlpgModGainForward
  rw [one_div, one_div]
  exact inv_strictAnti₀ hden₁_pos hden_lt

/-- High-modulation-frequency attenuation for the forward-difference reference model on `[π/4, π]`. -/
theorem mlpgModGainForward_high_freq_attenuated {lam1 lam2 ω : ℝ}
    (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (hpos : 0 < lam1 + lam2)
    (hω_lo : Real.pi / 4 ≤ ω) (hω_hi : ω ≤ Real.pi) :
    mlpgModGainForward lam1 lam2 ω ≤ mlpgModGainForward lam1 lam2 (Real.pi / 4) ∧
    mlpgModGainForward lam1 lam2 (Real.pi / 4) < 1 := by
  have hanti := mlpgModGainForward_strictAntiOn h1 h2 hpos
  have hpi4_mem : Real.pi / 4 ∈ Set.Icc 0 Real.pi :=
    ⟨by linarith [Real.pi_pos], by linarith [Real.pi_pos]⟩
  have hω_mem : ω ∈ Set.Icc 0 Real.pi :=
    ⟨by linarith [Real.pi_pos], hω_hi⟩
  have h0_mem : (0 : ℝ) ∈ Set.Icc 0 Real.pi := ⟨le_refl 0, le_of_lt Real.pi_pos⟩
  have hle : mlpgModGainForward lam1 lam2 ω ≤ mlpgModGainForward lam1 lam2 (Real.pi / 4) := by
    rcases eq_or_lt_of_le hω_lo with rfl | hlt
    · exact le_refl _
    · exact le_of_lt (hanti hpi4_mem hω_mem hlt)
  have hlt1 : mlpgModGainForward lam1 lam2 (Real.pi / 4) < 1 := by
    rw [← mlpgModGainForward_zero lam1 lam2]
    exact hanti h0_mem hpi4_mem (by linarith [Real.pi_pos])
  exact ⟨hle, hlt1⟩

/-- **Central-Difference + Second-Difference MLPG Modulation-Spectrum Transfer Gain**
(matching `solve_euler_lagrange_mlpg` with central difference `D₁ = [−1/2, 0, 1/2]`,
`|D₁(ω)|² = sin² ω`, and second difference `D₂ = [1, −2, 1]`, `|D₂(ω)|² = 16 sin⁴(ω/2)`):
  `H_c(ω) = lam0 / (lam0 + lam1 * sin² ω + 16 * lam2 * sin⁴(ω / 2))`. -/
noncomputable def mlpgModGainCentral (lam0 lam1 lam2 ω : ℝ) : ℝ :=
  lam0 / (lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4)

/-- Exact polynomial form of the central-difference MLPG denominator in `s = sin²(ω / 2)`. -/
theorem mlpgModGainCentral_denom_eq (lam0 lam1 lam2 ω : ℝ) :
    lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 =
      lam0 + 4 * lam1 * (Real.sin (ω / 2)) ^ 2 * (1 - (Real.sin (ω / 2)) ^ 2) +
        16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
  have hsin : Real.sin ω = 2 * Real.sin (ω / 2) * Real.cos (ω / 2) := by
    have h2 : 2 * (ω / 2) = ω := by ring
    conv_lhs => rw [← h2]
    exact Real.sin_two_mul (ω / 2)
  have hcos2 : Real.cos (ω / 2) ^ 2 = 1 - Real.sin (ω / 2) ^ 2 := by
    linarith [Real.sin_sq_add_cos_sq (ω / 2)]
  rw [hsin]
  calc lam0 + lam1 * (2 * Real.sin (ω / 2) * Real.cos (ω / 2)) ^ 2 +
        16 * lam2 * Real.sin (ω / 2) ^ 4
      = lam0 + 4 * lam1 * Real.sin (ω / 2) ^ 2 * Real.cos (ω / 2) ^ 2 +
          16 * lam2 * Real.sin (ω / 2) ^ 4 := by ring
    _ = lam0 + 4 * lam1 * Real.sin (ω / 2) ^ 2 * (1 - Real.sin (ω / 2) ^ 2) +
          16 * lam2 * Real.sin (ω / 2) ^ 4 := by rw [hcos2]

/-- The central-difference MLPG gain is strictly positive for `lam0 > 0, lam1 ≥ 0, lam2 ≥ 0`. -/
theorem mlpgModGainCentral_pos {lam0 lam1 lam2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (ω : ℝ) :
    0 < mlpgModGainCentral lam0 lam1 lam2 ω := by
  unfold mlpgModGainCentral
  have hden : 0 < lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    have hs1 : 0 ≤ (Real.sin ω) ^ 2 := sq_nonneg _
    have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
    nlinarith
  exact div_pos h0 hden

/-- At DC (`ω = 0`), the central-difference MLPG gain equals `1` (for `lam0 > 0`). -/
theorem mlpgModGainCentral_zero {lam0 : ℝ} (h0 : 0 < lam0) (lam1 lam2 : ℝ) :
    mlpgModGainCentral lam0 lam1 lam2 0 = 1 := by
  unfold mlpgModGainCentral
  simp [div_self (ne_of_gt h0)]

/-- The central-difference MLPG gain never exceeds `1` for `lam0 > 0, lam1 ≥ 0, lam2 ≥ 0`. -/
theorem mlpgModGainCentral_le_one {lam0 lam1 lam2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (ω : ℝ) :
    mlpgModGainCentral lam0 lam1 lam2 ω ≤ 1 := by
  unfold mlpgModGainCentral
  have hden : lam0 ≤ lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    have hs1 : 0 ≤ (Real.sin ω) ^ 2 := sq_nonneg _
    have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
    nlinarith
  exact (div_le_one (by linarith)).mpr hden

/-- **Nyquist Rebound of Central-Difference MLPG Without Second-Difference Penalty (`lam2 = 0`).**
Because `sin π = 0`, setting `lam2 = 0` makes the central-difference MLPG gain return to `1` at
Nyquist (`ω = π`), refuting unconditional high-frequency attenuation in that regime. -/
theorem mlpgModGainCentral_nyquist_eq_one_of_lam2_zero {lam0 : ℝ} (h0 : 0 < lam0) (lam1 : ℝ) :
    mlpgModGainCentral lam0 lam1 0 Real.pi = 1 := by
  unfold mlpgModGainCentral
  simp [Real.sin_pi, div_self (ne_of_gt h0)]

/-- Helper algebraic factorization of the denominator increment in `s = sin²(ω / 2)`. -/
private lemma central_denom_diff (lam0 lam1 lam2 s₁ s₂ : ℝ) :
    (lam0 + 4 * lam1 * s₂ * (1 - s₂) + 16 * lam2 * s₂ ^ 2) -
    (lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2) =
      4 * (s₂ - s₁) * (lam1 * (1 - (s₁ + s₂) / 2) + (8 * lam2 - lam1) * ((s₁ + s₂) / 2)) := by
  ring

/-- **Exact Monotonicity Threshold Characterization for Central-Difference MLPG (`8 lam2 ≥ lam1`).**
For `lam0 > 0`, `lam1 ≥ 0`, `lam2 ≥ 0`:
  `AntitoneOn (mlpgModGainCentral lam0 lam1 lam2) (Set.Icc 0 Real.pi) ↔ 8 * lam2 ≥ lam1`. -/
theorem mlpgModGainCentral_antitone_iff {lam0 lam1 lam2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) :
    AntitoneOn (mlpgModGainCentral lam0 lam1 lam2) (Set.Icc 0 Real.pi) ↔ 8 * lam2 ≥ lam1 := by
  constructor
  · intro hanti
    by_contra hlt
    push Not at hlt
    have hlam1_pos : 0 < lam1 := by linarith
    let δ : ℝ := min ((lam1 - 8 * lam2) / (2 * lam1)) (1 / 2)
    have hδ_pos : 0 < δ := lt_min (div_pos (by linarith) (by linarith)) (by norm_num)
    have hδ_le_half : δ ≤ 1 / 2 := min_le_right _ _
    have hδ_le_ratio : δ ≤ (lam1 - 8 * lam2) / (2 * lam1) := min_le_left _ _
    let s₁ : ℝ := 1 - δ
    have hs₁_pos : 0 < s₁ := by dsimp only [s₁]; linarith
    have hs₁_lt1 : s₁ < 1 := by dsimp only [s₁]; linarith
    have hsqrt_pos : 0 < Real.sqrt s₁ := Real.sqrt_pos.mpr hs₁_pos
    have hsqrt_lt1 : Real.sqrt s₁ < 1 := by
      rw [Real.sqrt_lt' one_pos]; linarith
    let ω₁ : ℝ := 2 * Real.arcsin (Real.sqrt s₁)
    have harcsin_pos : 0 < Real.arcsin (Real.sqrt s₁) :=
      Real.arcsin_pos.mpr hsqrt_pos
    have harcsin_lt : Real.arcsin (Real.sqrt s₁) < Real.pi / 2 :=
      Real.arcsin_lt_pi_div_two.mpr hsqrt_lt1
    have hω₁_mem : ω₁ ∈ Set.Icc 0 Real.pi :=
      ⟨by dsimp only [ω₁]; linarith, by dsimp only [ω₁]; linarith⟩
    have hpi_mem : Real.pi ∈ Set.Icc 0 Real.pi := ⟨le_of_lt Real.pi_pos, le_refl _⟩
    have hω₁_le_pi : ω₁ ≤ Real.pi := hω₁_mem.2
    have hgain_le : mlpgModGainCentral lam0 lam1 lam2 Real.pi ≤
        mlpgModGainCentral lam0 lam1 lam2 ω₁ := hanti hω₁_mem hpi_mem hω₁_le_pi
    have hsin_half : Real.sin (ω₁ / 2) ^ 2 = s₁ := by
      have hdiv : ω₁ / 2 = Real.arcsin (Real.sqrt s₁) := by dsimp only [ω₁]; ring
      rw [hdiv, Real.sin_arcsin (by linarith) (le_of_lt hsqrt_lt1), Real.sq_sqrt (le_of_lt hs₁_pos)]
    have hsin_pi_half : Real.sin (Real.pi / 2) ^ 2 = 1 := by
      rw [Real.sin_pi_div_two]; norm_num
    have hden_ω₁ : lam0 + lam1 * Real.sin ω₁ ^ 2 + 16 * lam2 * Real.sin (ω₁ / 2) ^ 4 =
        lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 := by
      rw [mlpgModGainCentral_denom_eq]
      have h4 : Real.sin (ω₁ / 2) ^ 4 = (Real.sin (ω₁ / 2) ^ 2) ^ 2 := by ring
      rw [h4, hsin_half]
    have hden_pi : lam0 + lam1 * Real.sin Real.pi ^ 2 + 16 * lam2 * Real.sin (Real.pi / 2) ^ 4 =
        lam0 + 4 * lam1 * 1 * (1 - 1) + 16 * lam2 * 1 ^ 2 := by
      rw [mlpgModGainCentral_denom_eq]
      have h4 : Real.sin (Real.pi / 2) ^ 4 = (Real.sin (Real.pi / 2) ^ 2) ^ 2 := by ring
      rw [h4, hsin_pi_half]
    have hdiff := central_denom_diff lam0 lam1 lam2 s₁ 1
    have hlam1_δ : lam1 * δ ≤ (lam1 - 8 * lam2) / 2 := by
      have hmul := (le_div_iff₀ (by linarith : (0 : ℝ) < 2 * lam1)).mp hδ_le_ratio
      linarith
    have hbrack_neg :
        lam1 * (1 - (s₁ + 1) / 2) + (8 * lam2 - lam1) * ((s₁ + 1) / 2) < 0 := by
      have h1s : 1 - (s₁ + 1) / 2 = δ / 2 := by dsimp only [s₁]; ring
      have h2s : (s₁ + 1) / 2 = 1 - δ / 2 := by dsimp only [s₁]; ring
      rw [h1s, h2s]
      nlinarith
    have hden_lt :
        lam0 + 4 * lam1 * 1 * (1 - 1) + 16 * lam2 * 1 ^ 2 <
        lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 := by
      have hprod_neg :
          4 * (1 - s₁) * (lam1 * (1 - (s₁ + 1) / 2) + (8 * lam2 - lam1) * ((s₁ + 1) / 2)) < 0 :=
        mul_neg_of_pos_of_neg (by linarith) hbrack_neg
      linarith
    have hden_pi_pos : 0 < lam0 + 4 * lam1 * 1 * (1 - 1) + 16 * lam2 * 1 ^ 2 := by linarith
    have hgain_gt : mlpgModGainCentral lam0 lam1 lam2 ω₁ <
        mlpgModGainCentral lam0 lam1 lam2 Real.pi := by
      unfold mlpgModGainCentral
      rw [hden_ω₁, hden_pi]
      exact div_lt_div_of_pos_left h0 hden_pi_pos hden_lt
    linarith
  · intro hcond ω₁ hω₁ ω₂ hω₂ hle
    rcases eq_or_lt_of_le hle with rfl | hlt
    · exact le_refl _
    · have hmem₁ : ω₁ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
        ⟨by linarith [hω₁.1, Real.pi_pos], by linarith [hω₁.2]⟩
      have hmem₂ : ω₂ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
        ⟨by linarith [hω₂.1, Real.pi_pos], by linarith [hω₂.2]⟩
      have hsin_lt : Real.sin (ω₁ / 2) < Real.sin (ω₂ / 2) :=
        Real.strictMonoOn_sin hmem₁ hmem₂ (by linarith)
      have hsin₁_nn : 0 ≤ Real.sin (ω₁ / 2) :=
        Real.sin_nonneg_of_nonneg_of_le_pi (by linarith [hω₁.1]) (by linarith [hω₁.2, Real.pi_pos])
      have hsin₂_le1 : Real.sin (ω₂ / 2) ≤ 1 := Real.sin_le_one _
      set s₁ := Real.sin (ω₁ / 2) ^ 2
      set s₂ := Real.sin (ω₂ / 2) ^ 2
      have hs₁_nn : 0 ≤ s₁ := sq_nonneg _
      have hs₂_le1 : s₂ ≤ 1 := by
        dsimp only [s₂]; nlinarith
      have hs_lt : s₁ < s₂ := by dsimp only [s₁, s₂]; nlinarith
      have hden₁_pos : 0 < lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 := by
        have ht1 : 0 ≤ 4 * lam1 * s₁ * (1 - s₁) :=
          mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) h1) hs₁_nn) (by linarith)
        have ht2 : 0 ≤ 16 * lam2 * s₁ ^ 2 := by nlinarith [sq_nonneg s₁]
        linarith
      have hdiff := central_denom_diff lam0 lam1 lam2 s₁ s₂
      have hbrack_nn :
          0 ≤ lam1 * (1 - (s₁ + s₂) / 2) + (8 * lam2 - lam1) * ((s₁ + s₂) / 2) := by
        have ht1 : 0 ≤ lam1 * (1 - (s₁ + s₂) / 2) := by nlinarith
        have ht2 : 0 ≤ (8 * lam2 - lam1) * ((s₁ + s₂) / 2) := by nlinarith
        linarith
      have hden_le :
          lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 ≤
          lam0 + 4 * lam1 * s₂ * (1 - s₂) + 16 * lam2 * s₂ ^ 2 := by
        have : 0 ≤ 4 * (s₂ - s₁) *
            (lam1 * (1 - (s₁ + s₂) / 2) + (8 * lam2 - lam1) * ((s₁ + s₂) / 2)) :=
          mul_nonneg (by linarith) hbrack_nn
        linarith
      unfold mlpgModGainCentral
      rw [mlpgModGainCentral_denom_eq, mlpgModGainCentral_denom_eq]
      have h4₁ : Real.sin (ω₁ / 2) ^ 4 = s₁ ^ 2 := by dsimp only [s₁]; ring
      have h4₂ : Real.sin (ω₂ / 2) ^ 4 = s₂ ^ 2 := by dsimp only [s₂]; ring
      rw [h4₁, h4₂]
      exact div_le_div_of_nonneg_left (le_of_lt h0) hden₁_pos hden_le

/-- **Strict Monotonicity of Central-Difference MLPG on `[0, π]` When `8 lam2 ≥ lam1` and `lam1 + lam2 > 0`.** -/
theorem mlpgModGainCentral_strictAntiOn {lam0 lam1 lam2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2)
    (hpos : 0 < lam1 + lam2) (hcond : 8 * lam2 ≥ lam1) :
    StrictAntiOn (mlpgModGainCentral lam0 lam1 lam2) (Set.Icc 0 Real.pi) := by
  intro ω₁ hω₁ ω₂ hω₂ hlt
  have hmem₁ : ω₁ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
    ⟨by linarith [hω₁.1, Real.pi_pos], by linarith [hω₁.2]⟩
  have hmem₂ : ω₂ / 2 ∈ Set.Icc (-(Real.pi / 2)) (Real.pi / 2) :=
    ⟨by linarith [hω₂.1, Real.pi_pos], by linarith [hω₂.2]⟩
  have hsin_lt : Real.sin (ω₁ / 2) < Real.sin (ω₂ / 2) :=
    Real.strictMonoOn_sin hmem₁ hmem₂ (by linarith)
  have hsin₁_nn : 0 ≤ Real.sin (ω₁ / 2) :=
    Real.sin_nonneg_of_nonneg_of_le_pi (by linarith [hω₁.1]) (by linarith [hω₁.2, Real.pi_pos])
  have hsin₂_le1 : Real.sin (ω₂ / 2) ≤ 1 := Real.sin_le_one _
  set s₁ := Real.sin (ω₁ / 2) ^ 2
  set s₂ := Real.sin (ω₂ / 2) ^ 2
  have hs₁_nn : 0 ≤ s₁ := sq_nonneg _
  have hs₂_le1 : s₂ ≤ 1 := by
    dsimp only [s₂]; nlinarith
  have hs_lt : s₁ < s₂ := by dsimp only [s₁, s₂]; nlinarith
  have hden₁_pos : 0 < lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 := by
    have ht1 : 0 ≤ 4 * lam1 * s₁ * (1 - s₁) :=
      mul_nonneg (mul_nonneg (mul_nonneg (by norm_num) h1) hs₁_nn) (by linarith)
    have ht2 : 0 ≤ 16 * lam2 * s₁ ^ 2 := by nlinarith [sq_nonneg s₁]
    linarith
  have hdiff := central_denom_diff lam0 lam1 lam2 s₁ s₂
  have hbrack_pos :
      0 < lam1 * (1 - (s₁ + s₂) / 2) + (8 * lam2 - lam1) * ((s₁ + s₂) / 2) := by
    have hhalf_pos : 0 < (s₁ + s₂) / 2 := by linarith
    have h1m_pos : 0 < 1 - (s₁ + s₂) / 2 := by linarith
    rcases lt_or_eq_of_le h1 with h1pos | rfl
    · have ht1 : 0 < lam1 * (1 - (s₁ + s₂) / 2) := mul_pos h1pos h1m_pos
      have ht2 : 0 ≤ (8 * lam2 - lam1) * ((s₁ + s₂) / 2) := by nlinarith
      linarith
    · have h2pos : 0 < lam2 := by linarith
      have ht2 : 0 < (8 * lam2 - 0) * ((s₁ + s₂) / 2) := mul_pos (by linarith) hhalf_pos
      linarith
  have hden_lt :
      lam0 + 4 * lam1 * s₁ * (1 - s₁) + 16 * lam2 * s₁ ^ 2 <
      lam0 + 4 * lam1 * s₂ * (1 - s₂) + 16 * lam2 * s₂ ^ 2 := by
    have : 0 < 4 * (s₂ - s₁) *
        (lam1 * (1 - (s₁ + s₂) / 2) + (8 * lam2 - lam1) * ((s₁ + s₂) / 2)) :=
      mul_pos (by linarith) hbrack_pos
    linarith
  unfold mlpgModGainCentral
  rw [mlpgModGainCentral_denom_eq, mlpgModGainCentral_denom_eq]
  have h4₁ : Real.sin (ω₁ / 2) ^ 4 = s₁ ^ 2 := by dsimp only [s₁]; ring
  have h4₂ : Real.sin (ω₂ / 2) ^ 4 = s₂ ^ 2 := by dsimp only [s₂]; ring
  rw [h4₁, h4₂]
  exact div_lt_div_of_pos_left h0 hden₁_pos hden_lt

/-- **Central-Difference MLPG Modulation Gain Under Shrunk Delta Targets (`μ₁ = ρ₁ D₁ μ₀, μ₂ = ρ₂ D₂ μ₀`).**
Models nonzero attenuated dynamic targets with shrinkage factors `ρ₁, ρ₂`:
  `H_shrunk(ω) = (lam0 + ρ1 * lam1 * sin² ω + ρ2 * 16 * lam2 * sin⁴(ω/2)) /
                 (lam0 + lam1 * sin² ω + 16 * lam2 * sin⁴(ω/2))`. -/
noncomputable def mlpgModGainCentralShrunk (lam0 lam1 lam2 ρ1 ρ2 ω : ℝ) : ℝ :=
  (lam0 + ρ1 * lam1 * (Real.sin ω) ^ 2 + ρ2 * (16 * lam2 * (Real.sin (ω / 2)) ^ 4)) /
  (lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4)

/-- At `ρ1 = 0, ρ2 = 0`, `mlpgModGainCentralShrunk` reduces identically to `mlpgModGainCentral`. -/
theorem mlpgModGainCentralShrunk_zero_deltas (lam0 lam1 lam2 ω : ℝ) :
    mlpgModGainCentralShrunk lam0 lam1 lam2 0 0 ω = mlpgModGainCentral lam0 lam1 lam2 ω := by
  unfold mlpgModGainCentralShrunk mlpgModGainCentral
  simp

/-- At unshrunk deltas (`ρ1 = 1, ρ2 = 1`), the transfer gain equals `1` identically. -/
theorem mlpgModGainCentralShrunk_unit_deltas {lam0 lam1 lam2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (ω : ℝ) :
    mlpgModGainCentralShrunk lam0 lam1 lam2 1 1 ω = 1 := by
  unfold mlpgModGainCentralShrunk
  have hden : 0 < lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    have hs1 : 0 ≤ (Real.sin ω) ^ 2 := sq_nonneg _
    have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
    nlinarith
  simp only [one_mul]
  exact div_self (ne_of_gt hden)

/-- Positivity of `mlpgModGainCentralShrunk` for `lam0 > 0, lam1, lam2, ρ1, ρ2 ≥ 0`. -/
theorem mlpgModGainCentralShrunk_pos {lam0 lam1 lam2 ρ1 ρ2 : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2) (hρ1 : 0 ≤ ρ1) (hρ2 : 0 ≤ ρ2) (ω : ℝ) :
    0 < mlpgModGainCentralShrunk lam0 lam1 lam2 ρ1 ρ2 ω := by
  unfold mlpgModGainCentralShrunk
  have hs1 : 0 ≤ (Real.sin ω) ^ 2 := sq_nonneg _
  have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
  have hnum : 0 < lam0 + ρ1 * lam1 * (Real.sin ω) ^ 2 +
      ρ2 * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) := by
    have ht1 : 0 ≤ ρ1 * lam1 * (Real.sin ω) ^ 2 := mul_nonneg (mul_nonneg hρ1 h1) hs1
    have ht2 : 0 ≤ ρ2 * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) :=
      mul_nonneg hρ2 (mul_nonneg (by linarith) hs2)
    linarith
  have hden : 0 < lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    nlinarith
  exact div_pos hnum hden

/-- **Strict Attenuation Under Shrunk Delta Targets (`0 ≤ ρ1 < 1, 0 ≤ ρ2 < 1`).**
For any non-DC frequency `ω ∈ (0, π)` with `lam1 + lam2 > 0` (and at Nyquist `ω = π` whenever
`lam2 > 0`), shrunk delta targets strictly attenuate modulation gain below `1`. -/
theorem mlpgModGainCentralShrunk_lt_one {lam0 lam1 lam2 ρ1 ρ2 ω : ℝ}
    (h0 : 0 < lam0) (h1 : 0 ≤ lam1) (h2 : 0 ≤ lam2)
    (hρ1 : ρ1 < 1) (hρ2 : ρ2 < 1)
    (hfreq : (0 < ω ∧ ω < Real.pi ∧ 0 < lam1 + lam2) ∨ (ω = Real.pi ∧ 0 < lam2)) :
    mlpgModGainCentralShrunk lam0 lam1 lam2 ρ1 ρ2 ω < 1 := by
  unfold mlpgModGainCentralShrunk
  have hs1 : 0 ≤ (Real.sin ω) ^ 2 := sq_nonneg _
  have hs2 : 0 ≤ (Real.sin (ω / 2)) ^ 4 := by positivity
  have hden : 0 < lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4 := by
    nlinarith
  rw [div_lt_one hden]
  have hgap :
      (lam0 + lam1 * (Real.sin ω) ^ 2 + 16 * lam2 * (Real.sin (ω / 2)) ^ 4) -
      (lam0 + ρ1 * lam1 * (Real.sin ω) ^ 2 + ρ2 * (16 * lam2 * (Real.sin (ω / 2)) ^ 4)) =
      (1 - ρ1) * lam1 * (Real.sin ω) ^ 2 +
        (1 - ρ2) * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) := by ring
  have hgap_pos :
      0 < (1 - ρ1) * lam1 * (Real.sin ω) ^ 2 +
        (1 - ρ2) * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) := by
    rcases hfreq with ⟨hω0, hωpi, hsum⟩ | ⟨rfl, h2pos⟩
    · have hsinω : 0 < Real.sin ω := Real.sin_pos_of_pos_of_lt_pi hω0 hωpi
      have hsinhalf : 0 < Real.sin (ω / 2) :=
        Real.sin_pos_of_pos_of_lt_pi (by linarith) (by linarith [Real.pi_pos])
      have hs1_pos : 0 < (Real.sin ω) ^ 2 := sq_pos_of_pos hsinω
      have hs2_pos : 0 < (Real.sin (ω / 2)) ^ 4 := by positivity
      rcases lt_or_eq_of_le h1 with h1pos | rfl
      · have ht1 : 0 < (1 - ρ1) * lam1 * (Real.sin ω) ^ 2 :=
          mul_pos (mul_pos (by linarith) h1pos) hs1_pos
        have ht2 : 0 ≤ (1 - ρ2) * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) :=
          mul_nonneg (by linarith) (mul_nonneg (by linarith) hs2)
        linarith
      · have h2pos : 0 < lam2 := by linarith
        have ht2 : 0 < (1 - ρ2) * (16 * lam2 * (Real.sin (ω / 2)) ^ 4) :=
          mul_pos (by linarith) (mul_pos (by linarith) hs2_pos)
        linarith
    · rw [Real.sin_pi, Real.sin_pi_div_two]
      have ht2 : 0 < (1 - ρ2) * (16 * lam2 * (1 : ℝ) ^ 4) :=
        mul_pos (by linarith) (by linarith)
      linarith
  linarith

/-- Baseline algebraic form of the Takamichi modulation-spectrum log-gain delta. -/
theorem takamichi_delta_eq (ℓ m_g m_n s : ℝ) :
    (ℓ - m_g) * s + m_n - ℓ = (ℓ - m_g) * (s - 1) + (m_n - m_g) := by
  ring

/-- **Takamichi Modulation-Spectrum Post-Filter Global Log-Offset Leak.**
Adding an uncalibrated global log-power offset `c` (such as mismatched Welch vs. unwindowed FFT
normalization) shifts `ℓ ↦ ℓ + c` and leaks an exact spurious bias `c * (s - 1)` into the applied
log-spectral gain:
  `((ℓ + c) - m_g) * s + m_n - (ℓ + c) = (ℓ - m_g) * (s - 1) + (m_n - m_g) + c * (s - 1)`. -/
theorem takamichi_delta_offset_leak (ℓ c m_g m_n s : ℝ) :
    ((ℓ + c) - m_g) * s + m_n - (ℓ + c) =
      (ℓ - m_g) * (s - 1) + (m_n - m_g) + c * (s - 1) := by
  ring

/-- Scalar global-variance (GV) rescaling around mean `μ` by factor `α`. -/
def scalarGVRescale {T : ℕ} (μ α : ℝ) (x : Fin T → ℝ) (t : Fin T) : ℝ :=
  μ + α * (x t - μ)

/-- Centered linear band-energy functional for a filter/basis matrix `B : Fin K → Fin T → ℝ`:
`bandEnergy B x = ∑ k, (∑ t, B k t * x t)²`. -/
def bandEnergy {K T : ℕ} (B : Fin K → Fin T → ℝ) (x : Fin T → ℝ) : ℝ :=
  ∑ k : Fin K, (∑ t : Fin T, B k t * x t) ^ 2

/-- **Quadratic Homogeneity of Zero-Sum Band Energy Under Scalar GV Rescaling.**
For any zero-sum filter bank (`∀ k, ∑ t, B k t = 0`), scalar GV rescaling multiplies band energy
by exactly `α²`. -/
theorem bandEnergy_scalarGVRescale {K T : ℕ}
    (B : Fin K → Fin T → ℝ) (hB : ∀ k : Fin K, ∑ t : Fin T, B k t = 0)
    (μ α : ℝ) (x : Fin T → ℝ) :
    bandEnergy B (scalarGVRescale μ α x) = α ^ 2 * bandEnergy B x := by
  unfold bandEnergy scalarGVRescale
  have hinner : ∀ k : Fin K,
      ∑ t : Fin T, B k t * (μ + α * (x t - μ)) = α * ∑ t : Fin T, B k t * x t := by
    intro k
    have hpt : ∀ t : Fin T,
        B k t * (μ + α * (x t - μ)) = ((1 - α) * μ) * B k t + α * (B k t * x t) := by
      intro t; ring
    simp_rw [hpt, Finset.sum_add_distrib, ← Finset.mul_sum, hB k, mul_zero, zero_add]
  simp_rw [hinner, mul_pow, ← Finset.mul_sum]

/-- **Scalar GV Modulation-Ratio Invariance Obstruction.**
For ANY two zero-sum band filters `B_hi, B_lo` (`bandEnergy B_lo x ≠ 0`) and ANY nonzero GV scale
`α ≠ 0`, scalar GV rescaling leaves the high-to-low modulation energy ratio strictly unchanged:
it can rescale static variance, yet CANNOT repair relative modulation-spectrum attenuation. -/
theorem scalarGV_preserves_modulation_ratio {K_hi K_lo T : ℕ}
    (B_hi : Fin K_hi → Fin T → ℝ) (B_lo : Fin K_lo → Fin T → ℝ)
    (hB_hi : ∀ k : Fin K_hi, ∑ t : Fin T, B_hi k t = 0)
    (hB_lo : ∀ k : Fin K_lo, ∑ t : Fin T, B_lo k t = 0)
    (μ α : ℝ) (hα : α ≠ 0) (x : Fin T → ℝ) (_hlo : bandEnergy B_lo x ≠ 0) :
    bandEnergy B_hi (scalarGVRescale μ α x) / bandEnergy B_lo (scalarGVRescale μ α x) =
      bandEnergy B_hi x / bandEnergy B_lo x := by
  rw [bandEnergy_scalarGVRescale B_hi hB_hi μ α x,
      bandEnergy_scalarGVRescale B_lo hB_lo μ α x]
  exact mul_div_mul_left _ _ (pow_ne_zero 2 hα)

end MLPGModulationAndScalarGV

/-! ## 4. LSF Open-Simplex Convexity vs. Linear-Domain & Log-Domain Lorentzian Crushing -/

section LSFSimplexAndLorentzianCrushing

/-- Open ordering simplex of Line Spectral Frequency (LSF) vectors:
`0 < w₀ < w₁ < ⋯ < w_{P-1} < π`.
(Note: this predicate captures strict ordering in `(0, π)`; the Schur–Cohn / Soong–Juang
interlacing theorem linking LSF ordering to minimum-phase all-pole filter stability is an
external classical result not formalized here.) -/
def IsValidLSF {P : ℕ} (w : Fin P → ℝ) : Prop :=
  (∀ i : Fin P, 0 < w i ∧ w i < Real.pi) ∧ StrictMono w

/-- Helper: strict inequality is preserved under any finite convex combination (`α ≥ 0, ∑ α = 1`). -/
private lemma convex_sum_lt_of_forall_lt {M : ℕ}
    {α a b : Fin M → ℝ}
    (hα_nn : ∀ m : Fin M, 0 ≤ α m) (hα_sum : ∑ m : Fin M, α m = 1)
    (hlt : ∀ m : Fin M, a m < b m) :
    ∑ m : Fin M, α m * a m < ∑ m : Fin M, α m * b m := by
  have hex : ∃ m₀ : Fin M, 0 < α m₀ := by
    by_contra hall
    push Not at hall
    have hzero : ∀ m : Fin M, α m = 0 := fun m => le_antisymm (hall m) (hα_nn m)
    have hsum0 : ∑ m : Fin M, α m = 0 := Finset.sum_eq_zero fun m _ => hzero m
    linarith
  obtain ⟨m₀, hm₀⟩ := hex
  have hterm_pos : 0 < α m₀ * (b m₀ - a m₀) := mul_pos hm₀ (sub_pos.mpr (hlt m₀))
  have hdiff_ge : α m₀ * (b m₀ - a m₀) ≤ ∑ m : Fin M, α m * (b m - a m) :=
    Finset.single_le_sum (f := fun m => α m * (b m - a m))
      (fun m _ => mul_nonneg (hα_nn m) (le_of_lt (sub_pos.mpr (hlt m))))
      (Finset.mem_univ m₀)
  have hsub : ∑ m : Fin M, α m * (b m - a m) =
      (∑ m : Fin M, α m * b m) - ∑ m : Fin M, α m * a m := by
    simp_rw [mul_sub, Finset.sum_sub_distrib]
  linarith

/-- **Convexity of the Open LSF Ordering Simplex.**
Any finite convex combination of vectors in the open simplex `0 < w₀ < ⋯ < w_{P-1} < π` remains
strictly ordered inside `(0, π)`. -/
theorem lsf_convex_comb_valid {M P : ℕ}
    (α : Fin M → ℝ) (hα_nn : ∀ m : Fin M, 0 ≤ α m) (hα_sum : ∑ m : Fin M, α m = 1)
    (W : Fin M → Fin P → ℝ) (hW : ∀ m : Fin M, IsValidLSF (W m)) :
    IsValidLSF (fun i => ∑ m : Fin M, α m * W m i) := by
  refine ⟨fun i => ⟨?_, ?_⟩, fun i j hij => ?_⟩
  · have h := convex_sum_lt_of_forall_lt hα_nn hα_sum (fun m => (hW m).1 i |>.1)
    simpa only [mul_zero, Finset.sum_const_zero] using h
  · have h := convex_sum_lt_of_forall_lt hα_nn hα_sum (fun m => (hW m).1 i |>.2)
    have hpi : ∑ m : Fin M, α m * Real.pi = Real.pi := by
      rw [← Finset.sum_mul, hα_sum, one_mul]
    linarith
  · exact convex_sum_lt_of_forall_lt hα_nn hα_sum (fun m => (hW m).2 hij)

/-- Exact linearity of pairwise LSF coordinate gaps under weighted averaging. -/
theorem lsf_barycenter_gap_eq {M P : ℕ}
    (α : Fin M → ℝ) (W : Fin M → Fin P → ℝ) (i j : Fin P) :
    (∑ m : Fin M, α m * W m j) - (∑ m : Fin M, α m * W m i) =
      ∑ m : Fin M, α m * (W m j - W m i) := by
  rw [← Finset.sum_sub_distrib]
  refine Finset.sum_congr rfl fun m _ => ?_
  ring

/-- **Constant Pairwise LSF Gap Preservation Under Affine/Convex Barycentric Averaging.**
If every component LSF vector has pairwise coordinate gap `W m j - W m i = Δ`, then their
unit-sum weighted barycenter preserves the exact same coordinate gap `Δ`. -/
theorem lsf_barycenter_preserves_bandwidth {M P : ℕ}
    (α : Fin M → ℝ) (hα_sum : ∑ m : Fin M, α m = 1)
    (W : Fin M → Fin P → ℝ) (i j : Fin P) (Δ : ℝ)
    (hΔ : ∀ m : Fin M, W m j - W m i = Δ) :
    (∑ m : Fin M, α m * W m j) - (∑ m : Fin M, α m * W m i) = Δ := by
  rw [lsf_barycenter_gap_eq]
  simp_rw [hΔ, ← Finset.sum_mul, hα_sum, one_mul]

/-- Lorentzian formant power peak of half-bandwidth `γ`: `L_γ(ω) = 1 / (γ² + ω²)`. -/
noncomputable def lorentzPeak (γ ω : ℝ) : ℝ :=
  1 / (γ ^ 2 + ω ^ 2)

/-- **Linear-Domain Euclidean Shifted-Formant Peak Crushing Obstruction.**
For any positive half-bandwidth `γ > 0`, any nonzero frequency shift `δ > 0`, and EVERY frequency
`ω ∈ ℝ`, the linear-power average `(L_γ(ω - δ) + L_γ(ω + δ)) / 2` is strictly crushed below the
unshifted peak height `L_γ(0)`. -/
theorem euclidean_shifted_peak_strictly_crushed {γ δ : ℝ}
    (hγ : 0 < γ) (hδ : 0 < δ) (ω : ℝ) :
    (lorentzPeak γ (ω - δ) + lorentzPeak γ (ω + δ)) / 2 < lorentzPeak γ 0 := by
  have hγ2 : 0 < γ ^ 2 := sq_pos_of_pos hγ
  have hle : ∀ x : ℝ, lorentzPeak γ x ≤ lorentzPeak γ 0 := by
    intro x
    unfold lorentzPeak
    rw [one_div, one_div]
    have hden : γ ^ 2 + 0 ^ 2 ≤ γ ^ 2 + x ^ 2 := by nlinarith [sq_nonneg x]
    exact inv_anti₀ (by linarith) hden
  have hlt_of_ne : ∀ x : ℝ, x ≠ 0 → lorentzPeak γ x < lorentzPeak γ 0 := by
    intro x hx
    unfold lorentzPeak
    rw [one_div, one_div]
    have hden : γ ^ 2 + 0 ^ 2 < γ ^ 2 + x ^ 2 := by nlinarith [sq_pos_of_ne_zero hx]
    exact inv_strictAnti₀ (by linarith) hden
  by_cases h1 : ω - δ = 0
  · have h2 : ω + δ ≠ 0 := by linarith
    linarith [hle (ω - δ), hlt_of_ne (ω + δ) h2]
  · linarith [hlt_of_ne (ω - δ) h1, hle (ω + δ)]

/-- Exact midpoint peak attenuation factor for two linear-power Lorentzian peaks shifted by `±δ`. -/
theorem euclidean_shifted_peak_at_midpoint {γ δ : ℝ} (hγ : 0 < γ) :
    (lorentzPeak γ (0 - δ) + lorentzPeak γ (0 + δ)) / 2 =
      lorentzPeak γ 0 * (γ ^ 2 / (γ ^ 2 + δ ^ 2)) := by
  unfold lorentzPeak
  have hγ2 : γ ^ 2 ≠ 0 := ne_of_gt (sq_pos_of_pos hγ)
  have hsum : γ ^ 2 + δ ^ 2 ≠ 0 := ne_of_gt (by nlinarith [sq_pos_of_pos hγ, sq_nonneg δ])
  have hsq : (0 - δ) ^ 2 = δ ^ 2 := by ring
  have hsq2 : (0 + δ) ^ 2 = δ ^ 2 := by ring
  rw [hsq, hsq2]
  field_simp [hγ2, hsum]
  ring

/-- Exact completing-the-square identity for the product of two shifted Lorentzian denominators:
`(γ² + (ω - δ)²)(γ² + (ω + δ)²) = (ω² - (δ² - γ²))² + 4 γ² δ²`. -/
theorem lorentz_shifted_prod_denom_eq (γ δ ω : ℝ) :
    (γ ^ 2 + (ω - δ) ^ 2) * (γ ^ 2 + (ω + δ) ^ 2) =
      (ω ^ 2 - (δ ^ 2 - γ ^ 2)) ^ 2 + 4 * γ ^ 2 * δ ^ 2 := by
  ring

/-- **Log-Domain (Geometric-Mean) Shifted Lorentzian Peak Crushing (Matching MCEP Averaging).**
Averaging two shifted Lorentzian spectra in the log-power domain corresponds to their geometric
mean `√(L_γ(ω - δ) * L_γ(ω + δ))`. For every `γ > 0`, `δ > 0`, and EVERY `ω ∈ ℝ`, this geometric
mean is strictly crushed below `L_γ(0)`. -/
theorem logDomain_shifted_peak_strictly_crushed {γ δ : ℝ}
    (hγ : 0 < γ) (hδ : 0 < δ) (ω : ℝ) :
    Real.sqrt (lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)) < lorentzPeak γ 0 := by
  have hγ2 : 0 < γ ^ 2 := sq_pos_of_pos hγ
  have hpos : ∀ x : ℝ, 0 < lorentzPeak γ x := fun x =>
    div_pos one_pos (by nlinarith [sq_nonneg x])
  have hle : ∀ x : ℝ, lorentzPeak γ x ≤ lorentzPeak γ 0 := by
    intro x
    unfold lorentzPeak
    rw [one_div, one_div]
    exact inv_anti₀ (by linarith) (by nlinarith [sq_nonneg x])
  have hlt_of_ne : ∀ x : ℝ, x ≠ 0 → lorentzPeak γ x < lorentzPeak γ 0 := by
    intro x hx
    unfold lorentzPeak
    rw [one_div, one_div]
    exact inv_strictAnti₀ (by linarith) (by nlinarith [sq_pos_of_ne_zero hx])
  have hprod_lt : lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ) < (lorentzPeak γ 0) ^ 2 := by
    rw [sq]
    by_cases h1 : ω - δ = 0
    · have h2 : ω + δ ≠ 0 := by linarith
      calc lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)
          ≤ lorentzPeak γ 0 * lorentzPeak γ (ω + δ) :=
            mul_le_mul_of_nonneg_right (hle (ω - δ)) (le_of_lt (hpos (ω + δ)))
        _ < lorentzPeak γ 0 * lorentzPeak γ 0 :=
            mul_lt_mul_of_pos_left (hlt_of_ne (ω + δ) h2) (hpos 0)
    · calc lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)
          ≤ lorentzPeak γ (ω - δ) * lorentzPeak γ 0 :=
            mul_le_mul_of_nonneg_left (hle (ω + δ)) (le_of_lt (hpos (ω - δ)))
        _ < lorentzPeak γ 0 * lorentzPeak γ 0 :=
            mul_lt_mul_of_pos_right (hlt_of_ne (ω - δ) h1) (hpos 0)
  rw [Real.sqrt_lt' (hpos 0)]
  exact hprod_lt

/-- Explicit log-power form of geometric-mean Lorentzian peak crushing:
`(log L_γ(ω - δ) + log L_γ(ω + δ)) / 2 < log L_γ(0)`. -/
theorem logDomain_log_avg_strictly_crushed {γ δ : ℝ}
    (hγ : 0 < γ) (hδ : 0 < δ) (ω : ℝ) :
    (Real.log (lorentzPeak γ (ω - δ)) + Real.log (lorentzPeak γ (ω + δ))) / 2 <
      Real.log (lorentzPeak γ 0) := by
  have hγ2 : 0 < γ ^ 2 := sq_pos_of_pos hγ
  have hpos : ∀ x : ℝ, 0 < lorentzPeak γ x := fun x =>
    div_pos one_pos (by nlinarith [sq_nonneg x])
  have hsqrt_pos : 0 < Real.sqrt (lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)) :=
    Real.sqrt_pos.mpr (mul_pos (hpos (ω - δ)) (hpos (ω + δ)))
  have hlt := Real.log_lt_log hsqrt_pos (logDomain_shifted_peak_strictly_crushed hγ hδ ω)
  rw [Real.log_sqrt (le_of_lt (mul_pos (hpos (ω - δ)) (hpos (ω + δ)))),
      Real.log_mul (ne_of_gt (hpos (ω - δ))) (ne_of_gt (hpos (ω + δ)))] at hlt
  exact hlt

/-- **Log-Domain Bimodal Peak-Splitting Theorem (`δ > γ`).**
When the formant shift `δ` exceeds the half-bandwidth `γ` (`0 < γ < δ`), the log-domain
(geometric-mean) average of two shifted Lorentzians splits into TWO symmetric maxima at
`±ω_split = ±√(δ² - γ²)` with height `1 / (2 γ δ)`:
1. exact split-peak height `1 / (2 γ δ)` at `ω_split`,
2. exact midpoint dip `1 / (γ² + δ²)` at `ω = 0`,
3. strict bimodal separation & crushing `1 / (γ² + δ²) < 1 / (2 γ δ) < L_γ(0)`, and
4. global upper bound `√(L_γ(ω - δ) L_γ(ω + δ)) ≤ 1 / (2 γ δ)` for all `ω ∈ ℝ`. -/
theorem logDomain_shifted_peak_bimodal_split {γ δ : ℝ} (hγ : 0 < γ) (hδ : γ < δ) :
    let ω_split := Real.sqrt (δ ^ 2 - γ ^ 2)
    Real.sqrt (lorentzPeak γ (ω_split - δ) * lorentzPeak γ (ω_split + δ)) = 1 / (2 * γ * δ) ∧
    Real.sqrt (lorentzPeak γ (0 - δ) * lorentzPeak γ (0 + δ)) = 1 / (γ ^ 2 + δ ^ 2) ∧
    1 / (γ ^ 2 + δ ^ 2) < 1 / (2 * γ * δ) ∧
    1 / (2 * γ * δ) < lorentzPeak γ 0 ∧
    ∀ ω : ℝ, Real.sqrt (lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)) ≤ 1 / (2 * γ * δ) := by
  intro ω_split
  have hδ_pos : 0 < δ := lt_trans hγ hδ
  have hsub_pos : 0 < δ ^ 2 - γ ^ 2 := by nlinarith
  have hω_sq : ω_split ^ 2 = δ ^ 2 - γ ^ 2 := Real.sq_sqrt (le_of_lt hsub_pos)
  have hprod_eq : ∀ ω : ℝ,
      lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ) =
        1 / ((ω ^ 2 - (δ ^ 2 - γ ^ 2)) ^ 2 + 4 * γ ^ 2 * δ ^ 2) := by
    intro ω
    unfold lorentzPeak
    rw [one_div_mul_one_div, lorentz_shifted_prod_denom_eq]
  have hsplit : Real.sqrt (lorentzPeak γ (ω_split - δ) * lorentzPeak γ (ω_split + δ)) =
      1 / (2 * γ * δ) := by
    rw [hprod_eq ω_split, hω_sq, sub_self, zero_pow (by norm_num : (2 : ℕ) ≠ 0), zero_add]
    have h4 : 4 * γ ^ 2 * δ ^ 2 = (2 * γ * δ) ^ 2 := by ring
    rw [h4, Real.sqrt_div zero_le_one, Real.sqrt_one, Real.sqrt_sq (by positivity)]
  have hmid : Real.sqrt (lorentzPeak γ (0 - δ) * lorentzPeak γ (0 + δ)) =
      1 / (γ ^ 2 + δ ^ 2) := by
    unfold lorentzPeak
    have hsq1 : (0 - δ) ^ 2 = δ ^ 2 := by ring
    have hsq2 : (0 + δ) ^ 2 = δ ^ 2 := by ring
    rw [hsq1, hsq2, ← sq, Real.sqrt_sq (div_nonneg zero_le_one (by positivity))]
  have hgt_mid : 1 / (γ ^ 2 + δ ^ 2) < 1 / (2 * γ * δ) := by
    rw [one_div, one_div]
    exact inv_strictAnti₀ (by positivity) (by nlinarith [sq_pos_of_pos (sub_pos.mpr hδ)])
  have hlt_peak : 1 / (2 * γ * δ) < lorentzPeak γ 0 := by
    unfold lorentzPeak
    rw [one_div, one_div]
    exact inv_strictAnti₀ (by positivity : (0 : ℝ) < γ ^ 2 + 0 ^ 2) (by nlinarith)
  have hmax : ∀ ω : ℝ,
      Real.sqrt (lorentzPeak γ (ω - δ) * lorentzPeak γ (ω + δ)) ≤ 1 / (2 * γ * δ) := by
    intro ω
    rw [hprod_eq ω]
    have hden_ge : (2 * γ * δ) ^ 2 ≤ (ω ^ 2 - (δ ^ 2 - γ ^ 2)) ^ 2 + 4 * γ ^ 2 * δ ^ 2 := by
      nlinarith [sq_nonneg (ω ^ 2 - (δ ^ 2 - γ ^ 2))]
    have hle : 1 / ((ω ^ 2 - (δ ^ 2 - γ ^ 2)) ^ 2 + 4 * γ ^ 2 * δ ^ 2) ≤
        (1 / (2 * γ * δ)) ^ 2 := by
      rw [div_pow, one_pow, one_div, one_div]
      exact inv_anti₀ (by positivity) hden_ge
    calc Real.sqrt (1 / ((ω ^ 2 - (δ ^ 2 - γ ^ 2)) ^ 2 + 4 * γ ^ 2 * δ ^ 2))
        ≤ Real.sqrt ((1 / (2 * γ * δ)) ^ 2) := Real.sqrt_le_sqrt hle
      _ = 1 / (2 * γ * δ) := Real.sqrt_sq (by positivity)
  exact ⟨hsplit, hmid, hgt_mid, hlt_peak, hmax⟩

end LSFSimplexAndLorentzianCrushing

/-! ## 5. Zero-Shot Generalization: Ridge One-Hot Obstruction vs. Articulatory Parallelogram -/

section ZeroShotGeneralization

/-- Atomic one-hot basis vector `e_i ∈ ℝ^N`: `oneHot i j = 1` if `i = j` else `0`. -/
def oneHot {N : ℕ} (i j : Fin N) : ℝ :=
  if i = j then 1 else 0

/-- Distinct atomic one-hot vectors are strictly orthogonal. -/
theorem oneHot_inner_eq_zero {N : ℕ} {p q : Fin N} (hpq : q ≠ p) :
    ∑ j : Fin N, oneHot q j * oneHot p j = 0 := by
  refine Finset.sum_eq_zero fun j _ => ?_
  unfold oneHot
  by_cases hqj : q = j
  · subst hqj
    simp [Ne.symm hpq]
  · simp [hqj]

/-- **Atomic One-Hot Span Orthogonality.**
For any held-out unseen phoneme `p ∉ S_train` and any linear combination
`w = ∑ q ∈ S_train, c q • oneHot q` supported on `S_train`, `∑ j, w j * oneHot p j = 0`. -/
theorem atomic_onehot_zero_generalization {N : ℕ}
    (S_train : Finset (Fin N)) (c : Fin N → ℝ)
    {p : Fin N} (hp : p ∉ S_train) :
    let w : Fin N → ℝ := ∑ q ∈ S_train, c q • oneHot q
    ∑ j : Fin N, w j * oneHot p j = 0 := by
  intro w
  have hdot : ∑ j : Fin N, w j * oneHot p j = w p := by
    rw [Finset.sum_eq_single p]
    · simp [oneHot]
    · intro j _ hjp
      have hpj : p ≠ j := Ne.symm hjp
      simp [oneHot, hpj]
    · intro hp_univ
      exact absurd (Finset.mem_univ p) hp_univ
  rw [hdot]
  dsimp only [w]
  rw [Finset.sum_apply]
  refine Finset.sum_eq_zero fun q hq => ?_
  have hqp : q ≠ p := fun heq => hp (heq ▸ hq)
  simp [oneHot, hqp]

/-- Ridge regression objective on atomic one-hot phoneme features with bias `b` and `L²` penalty
`lam > 0`:
  `J(w, b) = ∑_{i ∈ S} (w(p i) + b - y i)² + lam * ∑_{q : Fin N} (w q)²`. -/
def ridgeOneHotObj {ι : Type*} {N : ℕ}
    (S : Finset ι) (p : ι → Fin N) (y : ι → ℝ) (lam : ℝ)
    (w : Fin N → ℝ) (b : ℝ) : ℝ :=
  (∑ i ∈ S, (w (p i) + b - y i) ^ 2) + lam * ∑ q : Fin N, (w q) ^ 2

/-- **Exact Coordinate Derivative of the One-Hot Ridge Objective w.r.t. Weight `w q`.** -/
theorem ridgeOneHotObj_hasDerivAt_coord {ι : Type*} {N : ℕ}
    (S : Finset ι) (p : ι → Fin N) (y : ι → ℝ) (lam : ℝ)
    (w : Fin N → ℝ) (b : ℝ) (q : Fin N) :
    HasDerivAt (fun t : ℝ => ridgeOneHotObj S p y lam (Function.update w q t) b)
      (2 * ((∑ i ∈ S, if p i = q then (w q + b - y i) else 0) + lam * w q)) (w q) := by
  unfold ridgeOneHotObj
  have hdata : HasDerivAt
      (fun t : ℝ => ∑ i ∈ S, (Function.update w q t (p i) + b - y i) ^ 2)
      (∑ i ∈ S, if p i = q then 2 * (w q + b - y i) else 0) (w q) := by
    refine HasDerivAt.fun_sum fun i _ => ?_
    by_cases hpi : p i = q
    · have hfn : (fun t : ℝ => (Function.update w q t (p i) + b - y i) ^ 2) =
          fun t : ℝ => (t + b - y i) ^ 2 := by
        ext t; simp [hpi]
      rw [hfn]
      simp only [hpi, ↓reduceIte]
      have hlin : HasDerivAt (fun t : ℝ => t + b - y i) 1 (w q) :=
        ((hasDerivAt_id (w q)).add_const b).sub_const (y i)
      simpa using hlin.fun_pow 2
    · have hfn : (fun t : ℝ => (Function.update w q t (p i) + b - y i) ^ 2) =
          fun _ : ℝ => (w (p i) + b - y i) ^ 2 := by
        ext t; simp [Function.update_of_ne hpi]
      rw [hfn]
      simp only [hpi, ↓reduceIte]
      exact hasDerivAt_const (w q) _
  have hreg : HasDerivAt
      (fun t : ℝ => lam * ∑ r : Fin N, (Function.update w q t r) ^ 2)
      (lam * (2 * w q)) (w q) := by
    have hsum : HasDerivAt
        (fun t : ℝ => ∑ r : Fin N, (Function.update w q t r) ^ 2)
        (∑ r : Fin N, if r = q then 2 * w q else 0) (w q) := by
      refine HasDerivAt.fun_sum fun r _ => ?_
      by_cases hrq : r = q
      · subst hrq
        have hfn : (fun t : ℝ => (Function.update w r t r) ^ 2) = fun t : ℝ => t ^ 2 := by
          ext t; simp
        rw [hfn]
        simp only [↓reduceIte]
        simpa using (hasDerivAt_id (w r)).fun_pow 2
      · have hfn : (fun t : ℝ => (Function.update w q t r) ^ 2) = fun _ : ℝ => (w r) ^ 2 := by
          ext t; simp [Function.update_of_ne hrq]
        rw [hfn]
        simp only [hrq, ↓reduceIte]
        exact hasDerivAt_const (w q) _
    have hsum_val : (∑ r : Fin N, if r = q then 2 * w q else 0) = 2 * w q := by simp
    rw [hsum_val] at hsum
    exact hsum.const_mul lam
  have htot := hdata.add hreg
  have hval : (∑ i ∈ S, if p i = q then 2 * (w q + b - y i) else 0) + lam * (2 * w q) =
      2 * ((∑ i ∈ S, if p i = q then w q + b - y i else 0) + lam * w q) := by
    have hpull : (∑ i ∈ S, if p i = q then 2 * (w q + b - y i) else 0) =
        2 * ∑ i ∈ S, if p i = q then w q + b - y i else 0 := by
      rw [Finset.mul_sum]
      refine Finset.sum_congr rfl fun i _ => ?_
      split_ifs <;> ring
    rw [hpull]
    ring
  rwa [hval] at htot

/-- **Non-Tautological Ridge One-Hot Constant Prediction (First-Order Stationarity Form).**
If `(w, b)` is a first-order stationary point of `ridgeOneHotObj` with `lam > 0`, then for every
unseen phoneme `q` not occurring in the training set (`∀ i ∈ S, p i ≠ q`), the weight `w q = 0`,
so the prediction `w q + b` equals the constant global bias `b`. -/
theorem ridge_onehot_stationary_unseen_constant {ι : Type*} {N : ℕ}
    (S : Finset ι) (p : ι → Fin N) (y : ι → ℝ) {lam : ℝ} (hlam : 0 < lam)
    (w : Fin N → ℝ) (b : ℝ) {q : Fin N} (hunseen : ∀ i ∈ S, p i ≠ q)
    (hstat : deriv (fun t : ℝ => ridgeOneHotObj S p y lam (Function.update w q t) b) (w q) = 0) :
    w q = 0 ∧ w q + b = b ∧ (∑ j : Fin N, w j * oneHot q j) + b = b := by
  have hd := (ridgeOneHotObj_hasDerivAt_coord S p y lam w b q).deriv
  rw [hd] at hstat
  have hsum0 : (∑ i ∈ S, if p i = q then w q + b - y i else 0) = 0 := by
    refine Finset.sum_eq_zero fun i hi => ?_
    simp [hunseen i hi]
  rw [hsum0, zero_add] at hstat
  have hwq : w q = 0 := by
    have h2lam : 2 * lam ≠ 0 := ne_of_gt (mul_pos two_pos hlam)
    have hmul : (2 * lam) * w q = 0 := by linarith
    exact (mul_eq_zero.mp hmul).resolve_left h2lam
  have hdot : ∑ j : Fin N, w j * oneHot q j = w q := by
    rw [Finset.sum_eq_single q]
    · simp [oneHot]
    · intro j _ hjq
      simp [oneHot, Ne.symm hjq]
    · intro hq_univ
      exact absurd (Finset.mem_univ q) hq_univ
  refine ⟨hwq, by rw [hwq, zero_add], by rw [hdot, hwq, zero_add]⟩

/-- **Non-Tautological Ridge One-Hot Constant Prediction (Global Minimizer Form).**
For any ridge penalty `lam > 0`, if `(w, b)` minimizes `ridgeOneHotObj` along unseen coordinate `q`
(in particular for any global minimizer of ridge regression), then `w q = 0` and the predicted value
on `q` collapses to the constant bias `b` (derived directly from the objective without assuming `w`
lies in the training span). -/
theorem ridge_onehot_minimizer_unseen_constant {ι : Type*} {N : ℕ}
    (S : Finset ι) (p : ι → Fin N) (y : ι → ℝ) {lam : ℝ} (hlam : 0 < lam)
    (w : Fin N → ℝ) (b : ℝ) {q : Fin N} (hunseen : ∀ i ∈ S, p i ≠ q)
    (hmin : ∀ t : ℝ,
      ridgeOneHotObj S p y lam w b ≤ ridgeOneHotObj S p y lam (Function.update w q t) b) :
    w q = 0 ∧ w q + b = b ∧ (∑ j : Fin N, w j * oneHot q j) + b = b := by
  have h0 := hmin 0
  unfold ridgeOneHotObj at h0
  have hdata_eq :
      ∑ i ∈ S, (Function.update w q 0 (p i) + b - y i) ^ 2 =
      ∑ i ∈ S, (w (p i) + b - y i) ^ 2 := by
    refine Finset.sum_congr rfl fun i hi => ?_
    simp [Function.update_of_ne (hunseen i hi)]
  have hreg_diff :
      (∑ r : Fin N, (w r) ^ 2) - (∑ r : Fin N, (Function.update w q 0 r) ^ 2) = (w q) ^ 2 := by
    rw [← Finset.sum_sub_distrib, Finset.sum_eq_single q]
    · simp
    · intro r _ hrq
      simp [Function.update_of_ne hrq]
    · intro hq_univ
      exact absurd (Finset.mem_univ q) hq_univ
  have hpen_le : lam * (w q) ^ 2 ≤ 0 := by
    rw [hdata_eq] at h0
    have hsub : lam * (∑ r : Fin N, (w r) ^ 2) -
        lam * (∑ r : Fin N, (Function.update w q 0 r) ^ 2) ≤ 0 := by linarith
    rwa [← mul_sub, hreg_diff] at hsub
  have hwq_sq : (w q) ^ 2 ≤ 0 := nonpos_of_mul_nonpos_right hpen_le hlam
  have hwq : w q = 0 := sq_eq_zero_iff.mp (le_antisymm hwq_sq (sq_nonneg _))
  have hdot : ∑ j : Fin N, w j * oneHot q j = w q := by
    rw [Finset.sum_eq_single q]
    · simp [oneHot]
    · intro j _ hjq
      simp [oneHot, Ne.symm hjq]
    · intro hq_univ
      exact absurd (Finset.mem_univ q) hq_univ
  refine ⟨hwq, by rw [hwq, zero_add], by rw [hdot, hwq, zero_add]⟩

/-- Four-point parallelogram alternating sum (mixed second difference / curvature residual):
`parallelogramAlt r a₁ a₂ a₃ a_new = r a₁ + r a₂ - r a₃ - r a_new`. -/
def parallelogramAlt {A V : Type*} [AddCommGroup V]
    (r : A → V) (a_1 a_2 a_3 a_new : A) : V :=
  r a_1 + r a_2 - r a_3 - r a_new

section ArticulatoryParallelogram

variable {A V : Type*}
  [AddCommGroup A] [Module ℝ A]
  [NormedAddCommGroup V] [NormedSpace ℝ V]

/-- **Exact Articulatory Parallelogram Cancellation Identity.**
For any affine-plus-residual acoustic map `f a = L a + b + r a` and any articulatory parallelogram
`a_new - a₁ = a₂ - a₃` (such as fricative voicing `/z/ - /s/ = /v/ - /f/`), both the linear map
`L` and global bias `b` cancel identically, leaving `parallelogramAlt r a₁ a₂ a₃ a_new`. -/
theorem articulatory_parallelogram_residual_identity
    (L : A →ₗ[ℝ] V) (b : V) (r : A → V)
    (a_new a_1 a_2 a_3 : A) (hpara : a_new - a_1 = a_2 - a_3) :
    let f : A → V := fun a => L a + b + r a
    (f a_1 + f a_2 - f a_3) - f a_new = r a_1 + r a_2 - r a_3 - r a_new := by
  intro f
  have hzero : a_1 + a_2 - a_3 - a_new = 0 := by
    have h1 : (a_2 - a_3) - (a_new - a_1) = 0 := sub_eq_zero.mpr hpara.symm
    have h2 : a_1 + a_2 - a_3 - a_new = (a_2 - a_3) - (a_new - a_1) := by abel
    rw [h2, h1]
  have hL : L a_1 + L a_2 - L a_3 - L a_new = 0 := by
    calc L a_1 + L a_2 - L a_3 - L a_new
        = L (a_1 + a_2 - a_3 - a_new) := by simp [map_add, map_sub]
      _ = L 0 := by rw [hzero]
      _ = 0 := map_zero L
  dsimp only [f]
  have hrearr :
      ((L a_1 + b + r a_1) + (L a_2 + b + r a_2) - (L a_3 + b + r a_3)) -
        (L a_new + b + r a_new) =
      (L a_1 + L a_2 - L a_3 - L a_new) + (r a_1 + r a_2 - r a_3 - r a_new) := by
    abel
  rw [hrearr, hL, zero_add]

/-- **Exact Zero-Shot Recovery When Non-Additive Residual Vanishes (`r = 0`).** -/
theorem articulatory_parallelogram_exact_recovery
    (L : A →ₗ[ℝ] V) (b : V)
    (a_new a_1 a_2 a_3 : A) (hpara : a_new - a_1 = a_2 - a_3) :
    let f : A → V := fun a => L a + b
    f a_1 + f a_2 - f a_3 = f a_new := by
  intro f
  have h := articulatory_parallelogram_residual_identity L b (fun _ => (0 : V))
    a_new a_1 a_2 a_3 hpara
  simp only [add_zero, sub_zero] at h
  exact sub_eq_zero.mp h

/-- **Upper Bound (`≤ 4ε`) Under Globally Bounded Non-Additive Residual (`‖r a‖ ≤ ε`).** -/
theorem articulatory_parallelogram_error_bound
    (L : A →ₗ[ℝ] V) (b : V) (r : A → V) (ε : ℝ)
    (hr : ∀ a : A, ‖r a‖ ≤ ε)
    (a_new a_1 a_2 a_3 : A) (hpara : a_new - a_1 = a_2 - a_3) :
    let f : A → V := fun a => L a + b + r a
    ‖(f a_1 + f a_2 - f a_3) - f a_new‖ ≤ 4 * ε := by
  intro f
  rw [articulatory_parallelogram_residual_identity L b r a_new a_1 a_2 a_3 hpara]
  calc ‖r a_1 + r a_2 - r a_3 - r a_new‖
      ≤ ‖r a_1 + r a_2 - r a_3‖ + ‖r a_new‖ := norm_sub_le _ _
    _ ≤ (‖r a_1 + r a_2‖ + ‖r a_3‖) + ‖r a_new‖ := by linarith [norm_sub_le (r a_1 + r a_2) (r a_3)]
    _ ≤ ((‖r a_1‖ + ‖r a_2‖) + ‖r a_3‖) + ‖r a_new‖ := by linarith [norm_add_le (r a_1) (r a_2)]
    _ ≤ ((ε + ε) + ε) + ε := by linarith [hr a_1, hr a_2, hr a_3, hr a_new]
    _ = 4 * ε := by ring

/-- **Combined Compositional Articulatory Parallelogram Theorem (Exact & Bounded).**
Packages:
1. exact cancellation of `L` and `b` leaving `r a₁ + r a₂ - r a₃ - r a_new`,
2. exact zero-shot recovery `f a₁ + f a₂ - f a₃ = f a_new` when `r = 0`, and
3. `≤ 4ε` zero-shot error bound whenever `∀ a, ‖r a‖ ≤ ε`. -/
theorem articulatory_parallelogram_exact_and_bounded
    (L : A →ₗ[ℝ] V) (b : V) (r : A → V)
    (a_new a_1 a_2 a_3 : A) (hpara : a_new - a_1 = a_2 - a_3) :
    let f : A → V := fun a => L a + b + r a
    ((f a_1 + f a_2 - f a_3) - f a_new = r a_1 + r a_2 - r a_3 - r a_new) ∧
    (r = 0 → f a_1 + f a_2 - f a_3 = f a_new) ∧
    (∀ ε : ℝ, (∀ a : A, ‖r a‖ ≤ ε) → ‖(f a_1 + f a_2 - f a_3) - f a_new‖ ≤ 4 * ε) := by
  intro f
  refine ⟨articulatory_parallelogram_residual_identity L b r a_new a_1 a_2 a_3 hpara, ?_, ?_⟩
  · intro hr0
    subst hr0
    have hid := articulatory_parallelogram_residual_identity L b 0 a_new a_1 a_2 a_3 hpara
    simp only [Pi.zero_apply, add_zero, sub_zero] at hid
    exact sub_eq_zero.mp (by simpa [f] using hid)
  · intro ε hε
    exact articulatory_parallelogram_error_bound L b r ε hε a_new a_1 a_2 a_3 hpara

/-- **Compositional Transfer-Error Decomposition Bound on Articulatory Parallelograms.**
For any ground-truth acoustic map `f a = L a + b + r a` and any learned compositional estimator
`g_hat a = L_hat a + b_hat + r_hat a` evaluated on an articulatory parallelogram
`a_new - a₁ = a₂ - a₃` (equivalently `a₁ + a₂ = a₃ + a_new`), the zero-shot prediction error at
the unseen vertex `a_new` is bounded by the three observed training-vertex fit errors plus the
four-point non-additive curvature residuals of both the estimator and the ground truth:
  `‖g_hat a_new - f a_new‖ ≤ ‖g_hat a₁ - f a₁‖ + ‖g_hat a₂ - f a₂‖ + ‖g_hat a₃ - f a₃‖`
                             `+ ‖alt r_hat‖ + ‖alt r‖`. -/
theorem articulatory_parallelogram_transfer_error_bound
    (L L_hat : A →ₗ[ℝ] V) (b b_hat : V) (r r_hat : A → V)
    (a_new a_1 a_2 a_3 : A) (hpara : a_new - a_1 = a_2 - a_3) :
    let f : A → V := fun a => L a + b + r a
    let g_hat : A → V := fun a => L_hat a + b_hat + r_hat a
    ‖g_hat a_new - f a_new‖ ≤
      ‖g_hat a_1 - f a_1‖ + ‖g_hat a_2 - f a_2‖ + ‖g_hat a_3 - f a_3‖ +
      ‖parallelogramAlt r_hat a_1 a_2 a_3 a_new‖ +
      ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := by
  intro f g_hat
  have hid := articulatory_parallelogram_residual_identity
    (L_hat - L) (b_hat - b) (fun a => r_hat a - r a) a_new a_1 a_2 a_3 hpara
  have hdiff_eq : ∀ a : A, (L_hat - L) a + (b_hat - b) + (r_hat a - r a) = g_hat a - f a := by
    intro a
    simp only [LinearMap.sub_apply, g_hat, f]
    abel
  simp only [hdiff_eq] at hid
  have hrearr :
      g_hat a_new - f a_new =
        ((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3)) -
        parallelogramAlt r_hat a_1 a_2 a_3 a_new +
        parallelogramAlt r a_1 a_2 a_3 a_new := by
    unfold parallelogramAlt
    have h1 : (g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3) -
        (g_hat a_new - f a_new) =
        (r_hat a_1 + r_hat a_2 - r_hat a_3 - r_hat a_new) -
        (r a_1 + r a_2 - r a_3 - r a_new) := by
      rw [hid]
      abel
    have h2 :
        g_hat a_new - f a_new =
          ((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3)) -
          ((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3) -
            (g_hat a_new - f a_new)) := by
      abel
    rw [h2, h1]
    abel
  rw [hrearr]
  calc ‖((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3)) -
          parallelogramAlt r_hat a_1 a_2 a_3 a_new +
          parallelogramAlt r a_1 a_2 a_3 a_new‖
      ≤ ‖((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3)) -
          parallelogramAlt r_hat a_1 a_2 a_3 a_new‖ +
        ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := norm_add_le _ _
    _ ≤ (‖(g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3)‖ +
          ‖parallelogramAlt r_hat a_1 a_2 a_3 a_new‖) +
        ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := by
          linarith [norm_sub_le ((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2) - (g_hat a_3 - f a_3))
            (parallelogramAlt r_hat a_1 a_2 a_3 a_new)]
    _ ≤ ((‖(g_hat a_1 - f a_1) + (g_hat a_2 - f a_2)‖ + ‖g_hat a_3 - f a_3‖) +
          ‖parallelogramAlt r_hat a_1 a_2 a_3 a_new‖) +
        ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := by
          linarith [norm_sub_le ((g_hat a_1 - f a_1) + (g_hat a_2 - f a_2)) (g_hat a_3 - f a_3)]
    _ ≤ (((‖g_hat a_1 - f a_1‖ + ‖g_hat a_2 - f a_2‖) + ‖g_hat a_3 - f a_3‖) +
          ‖parallelogramAlt r_hat a_1 a_2 a_3 a_new‖) +
        ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := by
          linarith [norm_add_le (g_hat a_1 - f a_1) (g_hat a_2 - f a_2)]
    _ = ‖g_hat a_1 - f a_1‖ + ‖g_hat a_2 - f a_2‖ + ‖g_hat a_3 - f a_3‖ +
        ‖parallelogramAlt r_hat a_1 a_2 a_3 a_new‖ +
        ‖parallelogramAlt r a_1 a_2 a_3 a_new‖ := by ring

end ArticulatoryParallelogram

/-- **Concrete Non-Vacuity Witness (Fricative Voicing × Place Parallelogram in `ℝ²`).**
With feature coordinates `(voicing, place)` shared across fricatives: `/f/ = (0, 0)`, `/v/ = (1, 0)`,
`/s/ = (0, 1)`, `/z/ = (1, 1)` satisfy the exact articulatory parallelogram `/z/ - /s/ = /v/ - /f/`,
witnessing exact zero-shot recovery of `/z/` from `(/s/, /v/, /f/)` for every affine acoustic map. -/
theorem voicing_parallelogram_witness {V : Type*}
    [NormedAddCommGroup V] [NormedSpace ℝ V]
    (L : (Fin 2 → ℝ) →ₗ[ℝ] V) (b : V) :
    let a_f : Fin 2 → ℝ := ![0, 0]
    let a_v : Fin 2 → ℝ := ![1, 0]
    let a_s : Fin 2 → ℝ := ![0, 1]
    let a_z : Fin 2 → ℝ := ![1, 1]
    a_z - a_s = a_v - a_f ∧
    (L a_s + b) + (L a_v + b) - (L a_f + b) = L a_z + b := by
  intro a_f a_v a_s a_z
  have hpara : a_z - a_s = a_v - a_f := by
    ext i
    fin_cases i <;> simp [a_f, a_v, a_s, a_z]
  exact ⟨hpara, articulatory_parallelogram_exact_recovery L b a_z a_s a_v a_f hpara⟩

end ZeroShotGeneralization

/-! ## Registered Foundation Nodes -/

section RegisteredNodes

def node_buggyBAP_eq_half_true : Foundation.Meta.NodeMeta :=
  { decl := ``buggyBAP_eq_half_true,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: two-cycle expected power model E[sum²]=4P+2σ², E[dif²]=2σ² assumes uncorrelated additive noise across cycle windows"],
    title := "TWO-CYCLE BAP FACTOR-OF-2 OBSTRUCTION: naive E[dif²]/(E[sum²]+E[dif²]) equals exactly half the true aperiodic fraction",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_buggyBAP_le_half : Foundation.Meta.NodeMeta :=
  { decl := ``buggyBAP_le_half,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: two-cycle expected power model assumes uncorrelated additive noise across cycle windows"],
    title := "TWO-CYCLE BAP UPPER-CAP OBSTRUCTION: naive two-cycle ratio is bounded above by 1/2 (attaining 1/2 on pure noise)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_unbiasedBAP_eq_exact : Foundation.Meta.NodeMeta :=
  { decl := ``unbiasedBAP_eq_exact,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: ratio-of-expectations identity under uncorrelated additive noise; overlapping Hann windows introduce ρ cos(ω T₀) correlation and sample ratios require clipping"],
    title := "RATIO-OF-EXPECTATIONS EXACT TWO-CYCLE BAP RECOVERY: 2 E[dif²]/(E[sum²]+E[dif²]) equals σ²/(P+σ²)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_unbiasedBAP_mem_Icc : Foundation.Meta.NodeMeta :=
  { decl := ``unbiasedBAP_mem_Icc,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: ratio-of-expectations identity under uncorrelated additive noise"],
    title := "TWO-CYCLE BAP EXPECTED RATIO RANGE: for P ≥ 0, σ² ≥ 0, P + σ² > 0, 2 E[dif²]/(E[sum²]+E[dif²]) ∈ [0, 1]",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_twoCycle_uncorrelated_powers : Foundation.Meta.NodeMeta :=
  { decl := ``twoCycle_uncorrelated_powers,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TWO-CYCLE INNER-PRODUCT MOMENT DERIVATION: pairwise orthogonality yields ‖2p+n₁+n₂‖² = 4‖p‖²+2σ² and ‖n₁-n₂‖² = 2σ²",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_twoCycle_correlated_powers : Foundation.Meta.NodeMeta :=
  { decl := ``twoCycle_correlated_powers,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: overlapping Hann window noise correlation ⟪n₁, n₂⟫ = ρ σ² cos(ω T₀)"],
    title := "CORRELATED-NOISE TWO-CYCLE POWERS: ‖n₁-n₂‖² = 2σ²(1 - ρ cos(ωT₀)) and ‖2p+n₁+n₂‖² = 4‖p‖² + 2σ²(1 + ρ cos(ωT₀))",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_twoCycle_realized_bap_eq_and_mem_Icc_zero_two : Foundation.Meta.NodeMeta :=
  { decl := ``twoCycle_realized_bap_eq_and_mem_Icc_zero_two,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "REALIZED TWO-CYCLE PARALLELOGRAM RANGE: finite-sum ratio 2∑‖a_i-b_i‖²/(∑‖a_i+b_i‖²+∑‖a_i-b_i‖²) equals ∑‖a_i-b_i‖²/∑(‖a_i‖²+‖b_i‖²) ∈ [0, 2]",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_linearInterp_transfer_normSq : Foundation.Meta.NodeMeta :=
  { decl := ``linearInterp_transfer_normSq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: legacy linear fractional-delay interpolation transfer function (distinct from FFT circular phase shift)"],
    title := "FRACTIONAL-DELAY LINEAR INTERPOLATION TRANSFER LAW: ‖(1-f) + f e^{-iω}‖² = 1 - 4 f (1-f) sin²(ω/2)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_linearInterp_strict_attenuation : Foundation.Meta.NodeMeta :=
  { decl := ``linearInterp_strict_attenuation,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: legacy linear fractional-delay interpolation"],
    title := "FRACTIONAL-DELAY LINEAR INTERPOLATION ATTENUATION: for f ∈ (0, 1) and ω ∈ (0, π], ‖(1-f) + f e^{-iω}‖² < 1",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_exactPhaseShift_normSq : Foundation.Meta.NodeMeta :=
  { decl := ``exactPhaseShift_normSq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "EXACT PHASE-SHIFT ALL-PASS UNIT GAIN: for all f, ω ∈ ℝ, ‖exp(-i ω f)‖² = 1",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_timeVaryingCausalFIR_zero_before_onset : Foundation.Meta.NodeMeta :=
  { decl := ``timeVaryingCausalFIR_zero_before_onset,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: strict input-causality only; frame-interpolated tap parameters may still exhibit up to one-hop parameter look-ahead"],
    title := "TIME-VARYING CAUSAL FIR ZERO PRE-ECHO: time-varying causal L-tap FIR output vanishes identically prior to input onset n₀",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_nonCausal_preEcho_witness : Foundation.Meta.NodeMeta :=
  { decl := ``nonCausal_preEcho_witness,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "NON-CAUSAL PRE-ECHO OBSTRUCTION: two-sided 3-tap filter with h₋₁ ≠ 0 leaks nonzero amplitude h₋₁ at n₀ - 1 before impulse onset",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_unit_norm_interp_normSq : Foundation.Meta.NodeMeta :=
  { decl := ``unit_norm_interp_normSq,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "UNIT-NORM INTERPOLATION POWER-DIP IDENTITY: for ‖h₀‖ = ‖h₁‖ = 1, ‖(1-α)h₀ + αh₁‖² = 1 - 2α(1-α)(1 - ⟪h₀, h₁⟫)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_glottalNoiseMod_mean_square_eq_one : Foundation.Meta.NodeMeta :=
  { decl := ``glottalNoiseMod_mean_square_eq_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: constant modulation depth β and continuous uniform phase φ ∈ [0, 2π]"],
    title := "PITCH-SYNCHRONOUS GLOTTAL NOISE ENERGY CONSERVATION: (1/2π) ∫₀^{2π} ((1 - β cos φ)/√(1 + β²/2))² dφ = 1 for all β ∈ ℝ",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_mlpgModGainForward_strictAntiOn : Foundation.Meta.NodeMeta :=
  { decl := ``mlpgModGainForward_strictAntiOn,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: infinite-horizon stationary forward-difference MLPG reference model (distinct from central-difference operator in mlpgModGainCentral)"],
    title := "FORWARD-DIFFERENCE MLPG MODULATION GAIN: 1/(1 + 4λ₁ sin²(ω/2) + 16λ₂ sin⁴(ω/2)) is strictly decreasing on [0, π]",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_mlpgModGainCentral_antitone_iff : Foundation.Meta.NodeMeta :=
  { decl := ``mlpgModGainCentral_antitone_iff,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: infinite-horizon stationary central-difference + second-difference MLPG operator (finite boundary rows and per-frame weights omitted)"],
    title := "CENTRAL-DIFFERENCE MLPG MONOTONICITY THRESHOLD: H_c(ω) is antitone on [0, π] iff 8λ₂ ≥ λ₁",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_mlpgModGainCentral_nyquist_eq_one_of_lam2_zero : Foundation.Meta.NodeMeta :=
  { decl := ``mlpgModGainCentral_nyquist_eq_one_of_lam2_zero,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: infinite-horizon stationary central-difference MLPG operator with λ₂ = 0"],
    title := "CENTRAL-DIFFERENCE MLPG NYQUIST REBOUND: when λ₂ = 0 and λ₀ > 0, mlpgModGainCentral λ₀ λ₁ 0 π = 1",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_mlpgModGainCentralShrunk_lt_one : Foundation.Meta.NodeMeta :=
  { decl := ``mlpgModGainCentralShrunk_lt_one,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: infinite-horizon stationary central-difference MLPG with proportional delta shrinkage μ₁ = ρ₁ D₁ μ₀, μ₂ = ρ₂ D₂ μ₀"],
    title := "SHRUNK-DELTA CENTRAL MLPG ATTENUATION: for ρ₁ < 1, ρ₂ < 1, central MLPG gain is strictly < 1 at non-DC frequencies",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_takamichi_delta_offset_leak : Foundation.Meta.NodeMeta :=
  { decl := ``takamichi_delta_offset_leak,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "TAKAMICHI LOG-OFFSET LEAK: global log-power offset c leaks into modulation post-filter gain as c * (s - 1)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_scalarGV_preserves_modulation_ratio : Foundation.Meta.NodeMeta :=
  { decl := ``scalarGV_preserves_modulation_ratio,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: exact scalar GV rescaling across a span (runtime GV may clip or taper near edges)"],
    title := "SCALAR GV DYNAMICS-INVARIANCE OBSTRUCTION: scalar GV rescaling leaves every zero-sum high-to-low modulation band energy ratio strictly invariant",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_lsf_convex_comb_valid : Foundation.Meta.NodeMeta :=
  { decl := ``lsf_convex_comb_valid,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: Schur-Cohn / Soong-Juang interlacing (open-simplex LSF ordering ↔ minimum-phase all-pole filter stability is not formalized here)"],
    title := "LSF OPEN-SIMPLEX CONVEXITY: every finite convex combination of strictly ordered vectors in (0, π) remains strictly ordered in (0, π)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_lsf_barycenter_preserves_bandwidth : Foundation.Meta.NodeMeta :=
  { decl := ``lsf_barycenter_preserves_bandwidth,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: pairwise LSF coordinate gap interpreted as formant bandwidth proxy"],
    title := "LSF BARYCENTER GAP PRESERVATION: pairwise coordinate gaps average linearly with zero widening for constant-gap vectors",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_euclidean_shifted_peak_strictly_crushed : Foundation.Meta.NodeMeta :=
  { decl := ``euclidean_shifted_peak_strictly_crushed,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized Lorentzian formant power peak L_γ(ω) = 1/(γ² + ω²)"],
    title := "LINEAR-DOMAIN EUCLIDEAN SHIFTED-PEAK CRUSHING: for γ > 0, δ > 0 and every ω ∈ ℝ, (L_γ(ω-δ) + L_γ(ω+δ))/2 < L_γ(0)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_logDomain_shifted_peak_strictly_crushed : Foundation.Meta.NodeMeta :=
  { decl := ``logDomain_shifted_peak_strictly_crushed,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized Lorentzian formant power peak averaged in log-power (MCEP) domain"],
    title := "LOG-DOMAIN SHIFTED-PEAK CRUSHING: for γ > 0, δ > 0 and every ω ∈ ℝ, √(L_γ(ω-δ) L_γ(ω+δ)) < L_γ(0)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_logDomain_shifted_peak_bimodal_split : Foundation.Meta.NodeMeta :=
  { decl := ``logDomain_shifted_peak_bimodal_split,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: idealized Lorentzian formant power peak averaged in log-power (MCEP) domain"],
    title := "LOG-DOMAIN BIMODAL PEAK SPLITTING: for δ > γ > 0, geometric-mean Lorentzian splits into two peaks of height 1/(2γδ) > midpoint 1/(γ²+δ²)",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_ridge_onehot_minimizer_unseen_constant : Foundation.Meta.NodeMeta :=
  { decl := ``ridge_onehot_minimizer_unseen_constant,
    rung := 0, kind := .proven, root := .mathematics,
    imports := [],
    title := "RIDGE ONE-HOT UNSEEN CONSTANT PREDICTION: ridge minimizer with lam > 0 sets w q = 0 on every unseen phoneme q, predicting constant bias b",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_articulatory_parallelogram_exact_and_bounded : Foundation.Meta.NodeMeta :=
  { decl := ``articulatory_parallelogram_exact_and_bounded,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: articulatory feature map decomposed as affine + residual r on an exact feature parallelogram"],
    title := "COMPOSITIONAL ARTICULATORY PARALLELOGRAM RECOVERY: exact zero-shot cancellation of affine map and ≤ 4ε bound under ‖r‖ ≤ ε",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

def node_articulatory_parallelogram_transfer_error_bound : Foundation.Meta.NodeMeta :=
  { decl := ``articulatory_parallelogram_transfer_error_bound,
    rung := 0, kind := .proven, root := .mathematics,
    imports := ["modelling-correspondence: target and estimator decomposed as affine + residual on an exact articulatory parallelogram"],
    title := "ARTICULATORY PARALLELOGRAM TRANSFER-ERROR DECOMPOSITION: unseen error ≤ sum of 3 training-vertex fit errors + ‖alt r_hat‖ + ‖alt r‖",
    paper := "Zero-NN Acoustic Failure Modes & Generalization Lean Formalization 2026-12-03" }

end RegisteredNodes

end Foundation.Rung0.AcousticFailureModesAndGeneralization
